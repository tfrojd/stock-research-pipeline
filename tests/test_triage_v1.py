import json
import re
from pathlib import Path
from types import SimpleNamespace

from src.analysis import triage as T
from src.analysis import triage_session as TS
from src.analysis import triage_v1 as V

FIX = json.loads((Path(__file__).parent / "fixtures" / "triage" / "sample_reply.json").read_text())


def fake_run(blocked=False):
    checks = [SimpleNamespace(check_id="V1", blocks=blocked, status="fail" if blocked else "pass"),
              SimpleNamespace(check_id="V6", blocks=False, status="warn")]
    return SimpleNamespace(
        blocked=blocked, corrected=checks,
        corrections=[{"id": "X-C1", "type": "relabel_currency", "source_id": "X-YE", "status": "applied"},
                     {"id": "X-C2", "type": "override_value", "source_id": "X-YE", "status": "stale"}],
        corrected_years=[{"year": y, "revenues": 100.0 + y, "operating_income": 10.0, "currency": "SEK"}
                         for y in range(2019, 2026)])


COMPANY = {"ins_id": 9001, "ticker": "T9001", "name": "Co", "market_id": 1, "rank": 1, "score": 0.91234,
           "factors": {"roic_median_5y": 0.5, "roic_min_5y": 0.25, "fcf_conversion_5y": 1.1, "f_score": 7.0,
                       "net_debt_to_ebit": 0.0, "ebit_ev_r12": 0.08, "fcf_yield_r12": 0.05,
                       "revenue_cagr_5y": 0.1, "fiscal_years": 5, "market_cap": 1000.0}}


def test_v1_values_convert_fractions_to_percent_and_keep_ebit_ev_for_implied_growth():
    v = V.v1_values(COMPANY["factors"])
    assert v["roic_median_5y_pct"] == 50.0 and v["ebit_ev"] == 8.0 and v["f_score"] == 7.0
    assert "ebit_ev_r12" not in v and "roic_median_5y" not in v
    inputs = V.build_one(COMPANY, "4 fiscal years", fake_run())
    assert inputs["implied_perpetual_growth"]["value"] == round(T.implied_perpetual_growth(8.0), 4)
    assert inputs["screen"] == {"rank": 1, "score": 0.912, "version": "v1", "short_history": "4 fiscal years"}
    assert "percent" in inputs["kpi_units"]


def test_history_uses_corrected_rows_last_five_and_validation_lists_applied_corrections():
    inputs = V.build_one(COMPANY, "", fake_run())
    assert [h["year"] for h in inputs["history"]] == [2021, 2022, 2023, 2024, 2025]
    assert inputs["screen"]["short_history"] is None
    v = inputs["validation"]
    assert v == {"blocked": False, "failed": [], "warned": ["V6"],
                 "corrections_applied": [{"id": "X-C1", "type": "relabel_currency", "source_id": "X-YE"}]}
    assert V.validation_summary(fake_run(blocked=True))["failed"] == ["V1"]


def test_render_v1_labels_run_and_lists_stops(tmp_path):
    inp, rep = tmp_path / "in", tmp_path / "rep"
    inp.mkdir()
    rep.mkdir()
    inputs = V.build_one(COMPANY, "2 fiscal years", fake_run())
    (inp / "9001.json").write_text(json.dumps({"inputs": inputs, "prompt": T.build_prompt(inputs)}))
    d = json.loads(json.dumps(FIX))
    d.update(ins_id=9001, ticker="T9001", proceed_to_full_analysis=False, stop_reason="no clear mispricing")
    (rep / "9001.json").write_text(json.dumps(d))
    md = TS.render_v1(TS.load(inp, rep), "2026-11-26", "claude-opus-5-5")
    assert "one-model" in md and "approved screen v1" in md and "gated data" in md and "feeds no company record" in md
    assert "Short history (fewer than 5 fiscal years): 1" in md and "X-C1" in md
    assert "Proceed to full analysis: yes 0, no 1" in md and "no clear mispricing" in md
    assert not re.search(r"\b(buy|sell|hold)\b", md, re.IGNORECASE)
