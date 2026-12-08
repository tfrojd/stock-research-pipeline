"""Offline tests for the separate red team: fake model caller, no network, copies of real company folders."""

import json
import shutil

import pytest

from src.analysis import red_team as RT
from src.analysis.schemas.record import CompanyRecord
from src.analysis.triage_compare import Attempt, FatalBackendError
from src.models.records import build_record
from tests.test_full_runs_v1 import CO

T = "CHEF"


@pytest.fixture
def co(tmp_path):
    d = tmp_path / "companies"
    shutil.copytree(CO / T, d / T)
    (d / T / "red_team.json").unlink(missing_ok=True)
    return d


def good(rec, **changes):
    sid = rec.facts[0].source_id
    d = {"prompt_version": "red-team-v1", "record_id": rec.record_id, "strongest_case": "Customers leave quickly.",
         "challenges": [{"text": "Active customers fell.", "tag": "FACT", "source_ids": [sid], "page": 1},
                        {"text": "The base margin may be a peak.", "tag": "INFERENCE"},
                        {"text": "Churn by market is not given.", "tag": "UNKNOWN"}],
         "weakest_assumption": {"assumption": "Margin", "why_weak": "Short record", "how_to_test": "Next report"},
         "probabilities": {"should_change": True, "direction": "more_bear", "scenarios": ["bear", "base"],
                           "reasoning": "The bear case is close to the latest quarter."},
         "kill_criteria": [{"criterion": "Customers keep falling", "where_to_see_it": "Interim report"},
                           {"criterion": "Margin below target", "where_to_see_it": "Interim report"}]}
    return json.dumps({**d, **changes})


class Fake:
    def __init__(self, *replies):
        self.replies, self.prompts = list(replies), []

    def __call__(self, model, prompt):
        self.prompts.append(prompt)
        r = self.replies.pop(0)
        if isinstance(r, Exception):
            raise r
        return Attempt(r, 100, 50, "end_turn", 1.0, 0.02)


def go(co, tmp_path, call, **kw):
    return RT.review(T, None, call, "cli", "m", {}, tmp_path / "log", companies=co, page_text=lambda p, n: "x", **kw)


def test_input_has_no_earlier_red_team_text(co):
    rec = build_record(T, co)
    old = rec.red_team.strongest_case
    prompt = RT.build_prompt(rec, RT.source_extracts(rec, {}, None))
    user = prompt["messages"][0]["content"]
    assert old[:60] not in user and rec.gates["step10"].reason not in user and '"step10"' not in user
    assert prompt["schema"]["$defs"]["ProbabilityView"]["properties"]["scenarios"]["items"]["enum"] == [s.name for s in rec.scenarios]
    assert '"red_team"' not in user and "same session" not in user
    assert prompt == RT.build_prompt(rec, RT.source_extracts(rec, {}, None))


def test_extracts_quote_cited_pages_and_list_missing_documents(co):
    rec = build_record(T, co)
    s = next(s for s in rec.sources if s.source_id == "CHEF-Q3-2026")
    ex = RT.source_extracts(rec, {s.sha256: "doc.pdf"}, lambda p, n: f"{p} page {n} " + "y" * 9000)
    pages = {e["page"] for e in ex if e["source_id"] == "CHEF-Q3-2026"}
    assert pages >= {f.page for f in rec.facts if f.source_id == "CHEF-Q3-2026"}
    assert all(e["truncated"] and len(e["extract"]) == RT.MAX_PAGE_CHARS for e in ex if e.get("extract"))
    assert any(e["extract"] is None and e["reason"] for e in ex if e["source_id"] == "CHEF-YE2025")


def test_result_goes_into_record_and_report_without_changing_numbers(co, tmp_path):
    before = build_record(T, co)
    assert before.red_team.fresh_context is False
    call = Fake(good(before))
    assert go(co, tmp_path, call) == "ok"
    rec = CompanyRecord.model_validate_json((co / T / "record.json").read_text())
    r = rec.red_team
    assert r.fresh_context and (r.model, r.backend, r.prompt_version) == ("m", "cli", "red-team-v1")
    assert rec.schema_version == "0.5.0" and "separate call" in rec.gates["step10"].reason
    assert rec.scenarios == before.scenarios and rec.valuation.decision_price == before.valuation.decision_price
    md = (co / T / "report.md").read_text()
    assert "## Red team (Step 10)" in md and "should change (more bear)" in md
    assert len(list((tmp_path / "log").rglob("input.json"))) == len(list((tmp_path / "log").rglob("reply_1.json"))) == 1
    assert go(co, tmp_path, Fake()) == "current"     # finished companies are not sent again


def test_retry_then_success_and_failure_leaves_the_record_alone(co, tmp_path):
    rec = build_record(T, co)
    call = Fake("not json", good(rec))
    assert go(co, tmp_path, call) == "ok"
    assert "not JSON" in call.prompts[1]["messages"][0]["content"] and call.prompts[0]["system"] == call.prompts[1]["system"]
    (co / T / "red_team.json").unlink()
    kept = (co / T / "record.json").read_text()
    assert go(co, tmp_path, Fake("bad", "bad")) == "failed"
    assert (co / T / "record.json").read_text() == kept and not (co / T / "red_team.json").exists()


def test_usage_limit_stops_and_writes_nothing(co, tmp_path):
    with pytest.raises(FatalBackendError):
        go(co, tmp_path, Fake(FatalBackendError("usage limit")))
    assert not (co / T / "red_team.json").exists()


def test_a_red_team_of_an_older_record_is_refused(co, tmp_path):
    go(co, tmp_path, Fake(good(build_record(T, co))))
    f = co / T / "model_inputs.yaml"
    f.write_text(f.read_text().replace("value: 80.5", "value: 81.5"))
    with pytest.raises(ValueError, match="another version"):
        build_record(T, co)
    assert build_record(T, co, red_team=False).price.value == 81.5


@pytest.mark.parametrize("changes, match", [
    ({"record_id": "X"}, "expected"),
    ({"extra": 1}, "schema"),
    ({"strongest_case": "Investors should sell."}, "excluded word"),
    ({"challenges": [{"text": "a", "tag": "FACT"}] * 3}, "needs a source_id"),
    ({"challenges": [{"text": "a", "tag": "FACT", "source_ids": ["NOPE"]}] * 3}, "not in the record"),
    ({"probabilities": {"should_change": True, "direction": "none", "reasoning": "x"}}, "direction"),
])
def test_invalid_replies_are_rejected(co, changes, match):
    rec = build_record(T, co)
    with pytest.raises(RT.RedTeamError, match=match):
        RT.parse_reply(good(rec, **changes), rec)


def test_new_numbers_are_flagged(co):
    rec = build_record(T, co)
    prompt = RT.build_prompt(rec, [])
    ok = RT.parse_reply(good(rec, strongest_case="The margin of 25% and EPS of 6.65."), rec)
    assert RT.numbers_not_in_input(ok, prompt) == []
    new = RT.parse_reply(good(rec, strongest_case="Value could fall to 43217.9."), rec)
    assert RT.numbers_not_in_input(new, prompt) == ["43217.9"]


def test_targets_are_the_twenty_full_runs():
    from tests.test_full_runs_v1 import ALL, RUNS, CO as archive
    later = {(t, r) for t, r in RT.targets(archive) if r and r > "2026-12-01"}        # reruns and runs by full_run.py
    assert set(RT.targets(archive)) - later == {(t, RUNS.get(t)) for t in ALL}
