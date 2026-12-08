"""Offline tests for the triage comparison runner: fake model caller, no network."""

import json
import re
from pathlib import Path

import pytest

from src.analysis import triage as T
from src.analysis import triage_compare as TC
from src.ingest.store import Store
from src.pipeline.stages import StageLogger

FIX = json.loads((Path(__file__).parent / "fixtures" / "triage" / "sample_reply.json").read_text())


def row(i, rank):
    return {"ins_id": i, "ticker": f"T{i}", "name": f"Co {i}", "market_id": 3, "rank": rank, "score": 0.9,
            "values": {"f_score": 8.0, "roic": 20.0, "ebit_ev": 8.0}}


def reply(ins_id, **step2):
    d = json.loads(json.dumps(FIX))
    d["ins_id"], d["ticker"] = ins_id, f"T{ins_id}"
    d["step2"].update(step2)
    return json.dumps(d)


class FakeCaller:
    """Scripted replies per (ins_id, model); records every call."""

    def __init__(self, script):
        self.script = {k: list(v) for k, v in script.items()}
        self.calls = []

    def __call__(self, model, prompt):
        text = prompt["messages"][0]["content"].split("pipeline):\n", 1)[1]
        ins_id = json.JSONDecoder().raw_decode(text)[0]["ins_id"]     # a retry adds text after the input
        self.calls.append((ins_id, model, prompt))
        text, stop = self.script[(ins_id, model)].pop(0)
        return TC.Attempt(text, 1400, 900, stop, 1.5)


def items(*ids):
    return [(row(i, n), [], {"blocked": False, "failed": [], "warned": []}) for n, i in enumerate(ids, 1)]


H, S = TC.MODELS


def test_same_prompt_to_both_models_and_tokens_cost_logged():
    fake = FakeCaller({(1, H): [(reply(1), "end_turn")], (1, S): [(reply(1), "end_turn")]})
    store = Store()
    res = TC.run_compare(items(1), fake, StageLogger(store, "r"), None)
    prompts = [p for _, _, p in fake.calls]
    assert prompts[0] == prompts[1]  # identical prompt
    o = res[0][1]
    assert o[H].status == o[S].status == "ok"
    assert o[H].cost == pytest.approx((1400 * 0.10 + 900 * 0.50) / 1e6)
    assert o[S].cost == pytest.approx((1400 * 2 + 900 * 10) / 1e6)
    rows = store.con.execute("SELECT llm_model, input_tokens, output_tokens, cost_usd, status FROM stage_runs "
                             "ORDER BY llm_model").fetchall()
    assert rows == [(H, 1400, 900, pytest.approx(o[H].cost), "ok"), (S, 1400, 900, pytest.approx(o[S].cost), "ok")]


def test_one_retry_on_schema_failure_then_give_up():
    fake = FakeCaller({(1, H): [("not json", "end_turn"), (reply(1), "end_turn")],
                       (1, S): [("{}", "end_turn"), ("still bad", "end_turn")]})
    o = TC.run_compare(items(1), fake, None, None)[0][1]
    assert o[H].status == "ok" and len(o[H].attempts) == 2
    assert o[S].status == "schema_error" and len(o[S].attempts) == 2 and len(o[S].errors) == 2
    assert o[S].input_tokens == 2800  # both attempts counted in cost
    sent = [p["messages"][0]["content"] for _, m, p in fake.calls if m == H]
    assert sent[1].startswith(sent[0]) and "failed an automatic check" in sent[1] and "not JSON" in sent[1]


def test_refusal_is_recorded_not_retried():
    fake = FakeCaller({(1, H): [(reply(1), "end_turn")], (1, S): [("", "refusal")]})
    o = TC.run_compare(items(1), fake, None, None)[0][1]
    assert o[S].status == "refusal" and len(o[S].attempts) == 1


def test_api_error_is_recorded():
    def boom(model, prompt):
        raise RuntimeError("network down")
    o = TC.run_one(boom, H, T.build_inputs(row(1, 1), [], {}))
    assert o.status == "error" and "network down" in o.errors[0]


def test_report_agreement_rates_and_neutral_wording(tmp_path):
    fake = FakeCaller({
        (1, H): [(reply(1), "end_turn")], (1, S): [(reply(1), "end_turn")],
        (2, H): [(reply(2), "end_turn")], (2, S): [(reply(2, verdict="stop"), "end_turn")],
        (3, H): [(reply(3), "end_turn")], (3, S): [("bad", "end_turn"), ("bad", "end_turn")],
    })
    res = TC.run_compare(items(1, 2, 3), fake, None, tmp_path / "raw")
    md = TC.render_report(res, "2026-11-24")
    assert "All four fields: 1 of 2 agree (50%)" in md
    assert "Step 2 verdict: 1 of 2 agree (50%)" in md
    assert "differ: step2" in md and "schema_error" in md
    assert "provisional" in md and "not a selection" in md
    assert not re.search(r"\b(buy|sell|hold)\b", md, re.IGNORECASE)
    assert len(list((tmp_path / "raw").glob("*.json"))) == 7  # every attempt saved


def test_main_stops_without_a_key(monkeypatch, capsys):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.delenv("ANTHROPIC_AUTH_TOKEN", raising=False)
    monkeypatch.setattr(TC, "ROOT", Path("/nonexistent"))
    assert TC.main(["--models", H, S, "--date", "2026-11-24"]) == 2
    assert "ANTHROPIC_API_KEY=... to .env" in capsys.readouterr().err


def test_comparison_has_no_default_models():
    with pytest.raises(SystemExit):
        TC.main(["--date", "2026-11-24"])


# -- CLI backend (fake subprocess) -----------------------------------------------

class FakeProc:
    def __init__(self, stdout, returncode=0):
        self.stdout, self.returncode, self.stderr = stdout, returncode, ""


def cli_json(result, is_error=False, cost=0.0123, **extra):
    return json.dumps({"type": "result", "subtype": "success", "is_error": is_error, "result": result,
                       "stop_reason": "end_turn", "duration_ms": 2345, "total_cost_usd": cost,
                       "usage": {"input_tokens": 1500, "cache_creation_input_tokens": 200,
                                 "cache_read_input_tokens": 0, "output_tokens": 800}, **extra})


def test_cli_caller_builds_a_tool_free_isolated_call_and_reads_usage():
    seen = {}

    def run(cmd, **kw):
        seen["cmd"], seen["kw"] = cmd, kw
        return FakeProc(cli_json(reply(1)))

    call = TC.cli_caller(run=run)
    prompt = T.build_prompt(T.build_inputs(row(1, 1), [], {}))
    a = call(H, prompt)
    cmd = seen["cmd"]
    assert cmd[:2] == ["claude", "-p"] and cmd[cmd.index("--model") + 1] == H
    assert cmd[cmd.index("--output-format") + 1] == "json"
    assert cmd[cmd.index("--system-prompt") + 1] == prompt["system"]
    assert cmd[cmd.index("--tools") + 1] == ""   # no tools: cannot read files or browse
    for flag in ("--no-session-persistence", "--strict-mcp-config", "--disable-slash-commands", "--max-budget-usd"):
        assert flag in cmd
    assert seen["kw"]["input"] == prompt["messages"][0]["content"]  # company input on stdin
    assert seen["kw"]["cwd"] != str(TC.ROOT)                       # empty temp folder, not the repo
    assert (a.input_tokens, a.output_tokens, a.latency_s, a.cost_usd) == (1700, 800, 2.345, 0.0123)


def test_cli_sends_the_schema_and_reads_structured_output():
    seen = {}

    def run(cmd, **kw):
        seen["cmd"] = cmd
        return FakeProc(cli_json("free text", structured_output={"ins_id": 1}))

    prompt = T.build_prompt(saved(1)[0])
    assert json.loads(TC.cli_caller(run=run)(H, prompt).text) == {"ins_id": 1}
    assert json.loads(seen["cmd"][seen["cmd"].index("--json-schema") + 1]) == prompt["schema"]


def test_cli_cost_is_the_reported_figure():
    calls = iter([FakeProc(cli_json("bad")), FakeProc(cli_json(reply(1), cost=0.02))])
    o = TC.run_one(TC.cli_caller(run=lambda cmd, **kw: next(calls)), S, T.build_inputs(row(1, 1), [], {}))
    assert o.status == "ok" and len(o.attempts) == 2 and o.cost == pytest.approx(0.0123 + 0.02)


@pytest.mark.parametrize("msg", ["Not logged in · Please run /login", "Claude AI usage limit reached"])
def test_cli_login_or_usage_limit_stops_the_run(msg):
    call = TC.cli_caller(run=lambda cmd, **kw: FakeProc(cli_json(msg, is_error=True, cost=0)))
    with pytest.raises(TC.FatalBackendError):
        TC.run_compare(items(1, 2), call, None, None)


def test_cli_other_error_is_recorded_per_company():
    call = TC.cli_caller(run=lambda cmd, **kw: FakeProc(cli_json("model overloaded", is_error=True)))
    o = TC.run_one(call, H, T.build_inputs(row(1, 1), [], {}))
    assert o.status == "error" and "overloaded" in o.errors[0]


def test_report_notes_cli_cost_and_the_approved_exception():
    fake = FakeCaller({(1, H): [(reply(1), "end_turn")], (1, S): [(reply(1), "end_turn")]})
    md = TC.render_report(TC.run_compare(items(1), fake, None, None), "2026-11-24", include_blocked=True,
                          backend="cli")
    assert "API-equivalent" in md and "not billed per call" in md
    assert "Exception (approved by the owner, 2026-11-24, this comparison only)" in md
    assert "no triage result here feeds a company record" in md


# -- saved inputs, resume and session baseline -------------------------------------

def saved(*ids):
    return [T.build_inputs(row(i, n), [], {"blocked": False, "failed": [], "warned": []}) for n, i in enumerate(ids, 1)]


def test_cli_sets_the_effort_the_report_states():
    seen = {}

    def run(cmd, **kw):
        seen["cmd"] = cmd
        return FakeProc(cli_json(reply(1)))

    TC.cli_caller(run=run)(H, T.build_prompt(saved(1)[0]))
    assert seen["cmd"][seen["cmd"].index("--effort") + 1] == TC.EFFORT


def test_saved_run_stops_on_usage_limit_and_resumes(tmp_path):
    n = {"calls": 0}

    def limited(model, prompt):
        n["calls"] += 1
        if n["calls"] == 3:
            raise TC.FatalBackendError("usage limit")
        ins = json.loads(prompt["messages"][0]["content"].split("pipeline):\n", 1)[1])["ins_id"]
        return TC.Attempt(reply(ins), 10, 5, "end_turn", 1.0, 0.01)

    with pytest.raises(TC.FatalBackendError):
        TC.run_saved(saved(1, 2), limited, tmp_path, workers=1)
    assert len(list(tmp_path.glob("*.json"))) == 2
    res = TC.run_saved(saved(1, 2), limited, tmp_path, StageLogger(Store(), "r"), workers=1)
    assert n["calls"] == 5   # two finished pairs reused, two sent
    assert all(per[m].status == "ok" for _, per in res for m in TC.MODELS)


def test_baseline_counts_missed_and_extra_proceeds(tmp_path):
    def call(model, prompt):
        ins = json.loads(prompt["messages"][0]["content"].split("pipeline):\n", 1)[1])["ins_id"]
        d = json.loads(reply(ins))
        d["proceed_to_full_analysis"] = model == H
        return TC.Attempt(json.dumps(d), 10, 5, "end_turn", 1.0, 0.01)

    res = TC.run_saved(saved(1, 2), call, tmp_path)
    no = json.loads(reply(2))
    no["proceed_to_full_analysis"] = False
    base = {1: T.parse_response(reply(1)), 2: T.parse_response(json.dumps(no))}
    md = TC.render_report(res, "2026-12-07", backend="cli", inputs_label="data/x/", baseline=base)
    assert f"| `{H}` | 2 |" in md and "| 1 of 1 | 1 |" in md and "| 0 of 1 | 0 |" in md
    assert f"`{S}` stops these baseline proceeds: T1." in md and "not a correct answer" in md
