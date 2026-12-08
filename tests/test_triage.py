"""Offline triage tests: synthetic fixture, no model call."""

import json
from pathlib import Path

import pytest

from src.analysis import triage as T

FIX = Path(__file__).parent / "fixtures" / "triage"
ROW = {"ins_id": 9001, "ticker": "TOY", "name": "Toy AB", "market_id": 3, "rank": 1, "score": 0.91234,
       "values": {"f_score": 8.0, "roic": 21.456, "ebit_ev": 9.2, "market_cap": 1500.0}}
HIST = [{"year": y, "revenues": 100.0 + 10 * k, "operating_income": 10.0 + 3 * k, "currency": "SEK"}
        for k, y in enumerate((2023, 2024, 2025))]
VAL = {"blocked": False, "warned": ["V6"]}


def test_implied_growth_is_computed_in_code():
    assert T.implied_perpetual_growth(9.2) == pytest.approx(0.06 - 0.092 * (1 - 0.206))
    assert T.implied_perpetual_growth(None) is None


def test_prompt_is_deterministic_and_carries_inputs_and_schema():
    inputs = T.build_inputs(ROW, HIST, VAL)
    a, b = T.build_prompt(inputs), T.build_prompt(inputs)
    assert a == b
    user = a["messages"][0]["content"]
    assert '"ticker": "TOY"' in user and '"durable_returns"' in user and "loss_years_in_latest_three" in user
    assert inputs["kpis"]["roic"] == 21.46 and inputs["implied_perpetual_growth"]["value"] == pytest.approx(-0.0130, abs=1e-4)
    assert "buy, sell and hold are rejected" in a["system"]


def test_fixture_reply_validates():
    res = T.parse_response((FIX / "sample_reply.json").read_text(), expected_ins_id=9001)
    assert res.step2.verdict == "conditional" and res.proceed_to_full_analysis
    assert {c.tag for c in res.claims} <= {"FACT", "INFERENCE", "ASSUMPTION", "UNKNOWN"}


def _reply(**changes):
    d = json.loads((FIX / "sample_reply.json").read_text())
    d.update(changes)
    return json.dumps(d)


@pytest.mark.parametrize("text, match", [
    ("not json", "not JSON"),
    (_reply(confidence="very"), "schema"),
    (_reply(extra_field=1), "schema"),
    (_reply(ins_id=1), "expected"),
    (_reply(stop_reason="Investors should sell"), "recommendation"),
])
def test_invalid_replies_are_rejected(text, match):
    with pytest.raises(T.TriageError, match=match):
        T.parse_response(text, expected_ins_id=9001)


def test_schema_has_no_numeric_judgement_fields():
    # The model reads and judges; numbers come from code (CLAUDE.md).
    def walk(schema, defs):
        for name, prop in schema.get("properties", {}).items():
            if "$ref" in prop:
                yield from walk(defs[prop["$ref"].split("/")[-1]], defs)
            yield name, prop
    for model in (T.TriageResult, T.TriageReply):
        s = model.model_json_schema()
        assert [n for n, p in walk(s, s.get("$defs", {})) if p.get("type") == "number"] == []
    assert list(T.TriageReply.model_fields)[2:4] == ["evidence_for", "evidence_against"]     # written before the answers


V2 = {"ins_id": 9001, "price_assumes": "Low growth.", "evidence_for": "Operating income rose each year.",
      "evidence_against": "Only three years are shown.", "understandable": "yes", "durable_returns": "yes", "data_ok": "yes",
      "price_gap": "yes", "drivers": ["volume"], "step2_verdict": "conditional", "main_unknown": "Customer mix."}


@pytest.mark.parametrize("change, step1, proceed", [
    ({}, "pass", True), ({"step2_verdict": "pass"}, "pass", True), ({"step2_verdict": "stop"}, "pass", False),
    *[({c: "unclear"}, "unclear", False) for c in T.CRITERIA], *[({c: "no"}, "fail", False) for c in T.CRITERIA],
    ({"data_ok": "unclear", "price_gap": "no"}, "fail", False)])
def test_v2_verdict_and_proceed_are_derived_in_code(change, step1, proceed):
    r = T.parse_response(json.dumps({**V2, **change}), 9001)
    assert (r.step1.verdict, r.proceed_to_full_analysis) == (step1, proceed)
    assert (r.stop_reason is None) == proceed
    assert r.step2.binary_outcome == (change.get("step2_verdict") == "stop")


@pytest.mark.parametrize("change, match", [({"proceed_to_full_analysis": True}, "schema"), ({"price_gap": "maybe"}, "schema"),
                                           ({"main_unknown": "Margins may not hold."}, "recommendation"), ({"ins_id": 2}, "expected")])
def test_v2_bad_replies_are_rejected(change, match):
    with pytest.raises(T.TriageError, match=match):
        T.parse_response(json.dumps({**V2, **change}), 9001)


def test_signals_are_computed_in_code():
    def sig(*ebit, r12=None):
        row = {**ROW, "values": {**ROW["values"], "r12_ebit": r12}}
        return T.signals(T.build_inputs(row, [{"year": 2020 + n, "operating_income": e} for n, e in enumerate(ebit)], VAL))
    s = sig(100.0, 144.0, 130.0, 121.0, r12=72.0)
    assert s["years_in_a_row_operating_income_fell"] == 2 and s["r12_ebit_vs_best_year_pct"] == -50.0
    assert s["operating_income_growth_per_year"] == pytest.approx(1.21 ** (1 / 3) - 1, abs=1e-4)
    s = sig(-5.0, 10.0, 20.0)
    assert s["operating_income_growth_per_year"] is None and s["loss_years_in_latest_three"] == 1
    assert s["latest_year_vs_year_before_pct"] == 100.0 and s["years_in_a_row_operating_income_fell"] == 0
    assert sig()["fiscal_years_shown"] == 0 and sig(5.0)["latest_year_vs_year_before_pct"] is None
