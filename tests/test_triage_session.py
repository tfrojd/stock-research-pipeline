import datetime as dt
import json
import re
from pathlib import Path

from src.analysis import triage as T
from src.analysis import triage_session as TS
from src.ingest.store import Store

FIX = json.loads((Path(__file__).parent / "fixtures" / "triage" / "sample_reply.json").read_text())


def setup(tmp_path, replies):
    inp, rep = tmp_path / "inputs", tmp_path / "session"
    inp.mkdir()
    rep.mkdir()
    for k, (ins_id, blocked) in enumerate(((9001, False), (9002, True)), 1):
        row = {"ins_id": ins_id, "ticker": f"T{ins_id}", "name": f"Co {ins_id}", "rank": k, "score": 0.9,
               "values": {"ebit_ev": 8.0}}
        inputs = T.build_inputs(row, [], {"blocked": blocked, "failed": ["V1"] if blocked else [], "warned": []})
        (inp / f"{ins_id}.json").write_text(json.dumps({"inputs": inputs, "prompt": T.build_prompt(inputs)}))
    for name, text in replies.items():
        (rep / name).write_text(text)
    return inp, rep


def reply(ins_id, **kw):
    d = json.loads(json.dumps(FIX))
    d.update(ins_id=ins_id, ticker=f"T{ins_id}", **kw)
    return json.dumps(d)


def test_session_replies_validated_retry_recorded_and_report_neutral(tmp_path):
    bad = reply(9002).replace("near today's level", "and margins hold")
    inp, rep = setup(tmp_path, {"9001.json": reply(9001), "9002.attempt1.json": bad,
                                "9002.json": reply(9002, proceed_to_full_analysis=False, stop_reason="weak data")})
    items = TS.load(inp, rep)
    assert [i["result"] is not None for i in items] == [True, True]
    assert items[1]["attempts"] == 2 and "banned word" in items[1]["first_attempt_error"]
    md = TS.render(items, "2026-11-24", "claude-opus-5-5")
    assert "one-model fallback" in md and "provisional" in md and "not a selection" in md
    assert "not the Haiku 5.5 vs Sonnet 5.5 comparison" in md
    assert "Proceed to full analysis: yes 1, no 1" in md and "First-attempt check failures (recovered on retry): 1" in md
    assert "blocked V1" in md and "Exception (approved by the owner" in md
    assert not re.search(r"\b(buy|sell|hold)\b", md, re.IGNORECASE)


def test_mismatched_or_missing_reply_is_a_failure(tmp_path):
    inp, rep = setup(tmp_path, {"9001.json": reply(1234)})
    items = TS.load(inp, rep)
    assert "expected 9001" in items[0]["error"] and items[1]["error"] == "no reply"


def test_stage_rows_have_null_tokens_and_cost_and_relogging_replaces(tmp_path):
    inp, rep = setup(tmp_path, {"9001.json": reply(9001), "9002.json": reply(9002)})
    store = Store()
    items = TS.load(inp, rep)
    for _ in range(2):
        TS.log_stages(store, items, "claude-opus-5-5", "run-x", 5.0, dt.datetime(2026, 11, 25))
    rows = store.con.execute("SELECT llm_model, input_tokens, output_tokens, cost_usd, duration_s, note "
                             "FROM stage_runs").fetchall()
    assert len(rows) == 2
    assert all(r[0] == "claude-opus-5-5" and r[1] is None and r[2] is None and r[3] is None and r[4] == 5.0
               and r[5].startswith("backend=session") for r in rows)
