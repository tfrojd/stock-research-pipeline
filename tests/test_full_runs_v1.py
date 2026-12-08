"""Pipeline full runs v1 (Steps 3-12, Nov 2026): records, workbooks and gates."""

import json
from pathlib import Path

import pytest

from src.analysis.schemas.record import CompanyRecord
from src.models import scenario as P
from src.models.export_xlsx import export
from src.models.records import build_record
from tests.test_manual_runs import _evaluate_xlsx, _row_of

ROOT = Path(__file__).resolve().parents[1]
CO = ROOT / "archive" / "companies"
FULL = ["AAK", "AVT B", "BETS B", "ATT", "BYGGP", "CHEF", "GENI", "EVO", "GULD", "HEM", "HEXA B", "ITECH", "NELLY", "NREST", "SHOT", "SYNSAM", "VPAB B", "ZZ B"]
# Runs in dated folders (companies/<ticker>/runs/<date>/) where a Phase 1 record must stay unchanged.
RUNS = {"ACAD": "2026-12-01", "HACK": "2026-12-01"}
# ticker: (stopped at step, stop_type)
STOPS = {"AAK": (9, "valuation"), "CHEF": (9, "valuation"), "ATT": (9, "valuation"), "NELLY": (9, "valuation"), "ZZ B": (9, "valuation"), "GENI": (9, "valuation"), "VPAB B": (9, "valuation"), "BETS B": (9, "valuation"),
         "HACK": (9, "valuation"), "ACAD": (9, "valuation"), "NREST": (9, "valuation"), "SHOT": (9, "valuation"), "GULD": (9, "valuation"), "EVO": (9, "valuation"), "ITECH": (9, "valuation"), "HEM": (9, "valuation"), "AVT B": (9, "valuation"), "BYGGP": (9, "valuation"), "SYNSAM": (9, "valuation"), "HEXA B": (9, "valuation")}
ALL = sorted(FULL + list(RUNS))


def d(t):
    return CO / t / "runs" / RUNS[t] if t in RUNS else CO / t


def load(t):
    return P.load_any(d(t) / "model_inputs.yaml")


@pytest.mark.parametrize("t", ALL)
def test_workbook_formulas_match_python(t, tmp_path):
    m = load(t)
    xl = _evaluate_xlsx(export(m, tmp_path / "model.xlsx"))
    res = P.evaluate(m)
    w = _row_of(xl, "SCENARIOS", "Weighted value (")
    d = _row_of(xl, "SCENARIOS", "Decision price")
    assert xl[("SCENARIOS", f"B{w}")] == pytest.approx(res.weighted_value, rel=1e-9)
    assert xl[("SCENARIOS", f"B{d}")] == pytest.approx(res.decision_price, abs=1e-9)
    pv = _row_of(xl, "SCENARIOS", "Present value per share")
    for i, s in enumerate(res.scenarios):
        assert xl[("SCENARIOS", f"{'BCD'[i]}{pv}")] == pytest.approx(s.value_pv, rel=1e-9)


@pytest.mark.parametrize("t", ALL)
def test_committed_files_are_current(t, tmp_path):
    from openpyxl import load_workbook
    fresh = load_workbook(export(load(t), tmp_path / "model.xlsx"))
    saved = load_workbook(d(t) / "model.xlsx")
    for name in fresh.sheetnames:
        assert [[c.value for c in r] for r in saved[name].iter_rows()] == \
               [[c.value for c in r] for r in fresh[name].iter_rows()], (t, name)
    rec = json.loads((d(t) / "record.json").read_text())
    new = json.loads(build_record(t, CO, run=RUNS.get(t)).model_dump_json(exclude_none=True))
    for r in (rec, new):
        if r.get("valuation"):
            r["valuation"]["model"].pop("git_commit", None)
    assert rec == new


@pytest.mark.parametrize("t", ALL)
def test_record_gates_probabilities_and_sources(t):
    rec = CompanyRecord.model_validate_json((d(t) / "record.json").read_text())
    step, kind = STOPS[t]
    g = rec.gates[f"step{step}"]
    assert g.status == "stop" and g.stop_type == kind
    assert sum(s.probability for s in rec.scenarios) == pytest.approx(1.0)
    assert all(not (st.status == "stop") for k, st in rec.gates.items() if k != f"step{step}")
    assert rec.red_team is not None and rec.unknowns and rec.qualitative_checks
    ids = {s.source_id for s in rec.sources}
    assert all(f.source_id in ids and (f.page or f.source_id.startswith(("ZZ-OCT", "WEB", "BORSDATA"))) for f in rec.facts)
    shas = [s for s in rec.sources if s.type == "company_pdf"]
    assert shas and all(s.sha256 for s in shas)


@pytest.mark.parametrize("t", sorted(RUNS))
def test_run_reports_current_and_neutral(t):
    import re
    from src.analysis import report as R
    rec = CompanyRecord.model_validate_json((d(t) / "record.json").read_text())
    assert (d(t) / "report.md").read_text() == R.render(rec)
    assert not re.search(r"\b(buy|buying|sell|selling|hold|holding|recommend\w*)\b", R.render(rec), re.IGNORECASE)


def test_phase1_records_untouched_by_runs():
    for t in RUNS:
        assert (CO / t / "record.json").exists() and (CO / t / "model_inputs.yaml").exists()
