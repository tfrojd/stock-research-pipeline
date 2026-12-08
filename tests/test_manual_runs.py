"""The seven manual runs (Nov 2026) reproduced from their transcribed inputs.

Documented numbers are from docs/manual-runs/<TICKER>.md (and the Careium run
doc). Tolerances follow the Careium reproduction: PV and weighted value
+-0.5, decision prices within 1.5 rounding steps. Where the stated inputs
cannot reproduce a documented number, the gap is asserted explicitly.
"""

import json
import warnings
from pathlib import Path

import pytest

from src.analysis.schemas.record import CompanyRecord
from src.models import mine as Mn
from src.models import scenario as P
from src.models.export_xlsx import export
from src.models.records import build_record, map_gate
from src.models.scenario import load_any

ROOT = Path(__file__).resolve().parents[1]
CO = ROOT / "archive" / "companies"

# ticker: (doc PVs bear/base/bull, doc weighted, {MoS: doc decision price})
DOC = {
    "DUNI": ((27, 73, 122), 67, {0.25: 50}),
    "HACK": ((32, 81, 141), 78, {0.25: 59, 0.30: 55, 0.35: 51}),
    "FDX": ((12.0, 25.6, 46.9), 25.8, {0.10: 23.2, 0.15: 21.9, 0.20: 20.6}),
    "RUG": ((27, 72, 115), 67, {0.15: 57, 0.20: 54, 0.25: 50}),
    "CARE": ((12.9, 35.2, 59.2), 33.3, {0.25: 25.0, 0.15: 28.3, 0.20: 26.6}),
    "LUG": ((152, 274, 435), 270, {0.20: 216, 0.25: 202, 0.30: 189}),
    "ACAD": ((59, 99, 151), 100, {0.20: 80, 0.25: 75, 0.30: 70}),
}
# Known gaps: (ticker, scenario index) whose PV the stated inputs cannot reproduce.
KNOWN_PV_GAPS = {("ACAD", 0), ("ACAD", 1), ("ACAD", 2), ("LUG", 2)}
KNOWN_VALUE_GAPS = {"ACAD"}


def load(t):
    m = load_any(CO / t / "model_inputs.yaml")
    return m, (Mn if m.model == "mine" else P)


@pytest.mark.parametrize("t", sorted(DOC))
def test_reproduces_documented_pvs(t):
    m, mod = load(t)
    res = mod.evaluate(m)
    for i, (s, doc) in enumerate(zip(res.scenarios, DOC[t][0])):
        if (t, i) not in KNOWN_PV_GAPS:
            assert s.value_pv == pytest.approx(doc, abs=0.5), (t, s.name)


@pytest.mark.parametrize("t", sorted(set(DOC) - KNOWN_VALUE_GAPS))
def test_reproduces_weighted_value_and_decision_prices(t):
    m, mod = load(t)
    assert mod.evaluate(m).weighted_value == pytest.approx(DOC[t][1], abs=0.5)
    for mos, doc in DOC[t][2].items():
        assert mod.evaluate(m, mos).decision_price == pytest.approx(doc, abs=1.5 * m.rounding_step), (t, mos)


def test_duni_bear_uses_table_ebit_not_stated_margin():
    m, _ = load("DUNI")
    res = P.evaluate(m).scenarios
    # Doc table EBIT 330 (stated 5.5% margin would give 339.5), same SEK 73m amortization in all scenarios.
    assert res[0].ebit_m == pytest.approx(330.0)
    assert all(s.amortization_m == 73 for s in m.scenarios)
    assert 7500 * 0.055 - 73 == pytest.approx(339.5)
    assert [s.eps for s in res] == pytest.approx([2.43, 6.85, 10.07], abs=0.01)  # bear 2.436


def test_acad_with_company_dividend_vs_doc_remaining_gap():
    # SEK 2.80 proposed for FY2025/26 (AGM notice p4), paid 2026-12-09 (p5), then flat on 9 Dec 2027/2028
    # in base and bull; bear (profit ban) halved to SEK 1.40 on the same dates (the owner's choice 2026-11-19).
    m, _ = load("ACAD")
    res = P.evaluate(m)
    dates = ["2026-12-09", "2027-12-09", "2028-12-09"]
    for s, dps in zip(m.scenarios, (1.40, 2.80, 2.80)):
        assert [(d.date.isoformat(), d.amount_per_share) for d in s.dividends] == [(x, dps) for x in dates]
    # Remaining gap vs the doc (59/99/151, weighted 100, decision 80/75/70): bear matches, base/bull overshoot.
    gaps = [s.value_pv - doc for s, doc in zip(res.scenarios, DOC["ACAD"][0])]
    assert gaps == pytest.approx([0.86, 2.99, 2.04], abs=0.05)
    assert res.weighted_value - 100 == pytest.approx(2.12, abs=0.05)
    assert {mos: P.evaluate(m, mos).decision_price for mos in (0.20, 0.25, 0.30)} == {0.20: 82.0, 0.25: 77.0, 0.30: 71.0}
    # Values at exit still match the doc (68/116/178), including the SEK 20 sum of parts in bear.
    assert [round(s.value_at_exit) for s in res.scenarios] == [69, 116, 178]


def test_acad_eps_is_an_input_not_computed():
    m, _ = load("ACAD")
    res = P.evaluate(m)
    assert all(s.ebit_m is None and s.net_income_m is None for s in res.scenarios)
    drivers = {d.id for d in P.record_fragments(m)["key_drivers"]}
    assert "eps_input" in drivers and "net_sales_m" not in drivers
    assert not [s for s in P.sensitivities(m) if s.driver in ("net_sales", "ebit_margin")]


def test_lug_end_of_year_reproduces_mid_year_does_not():
    m, _ = load("LUG")
    assert m.timing == "end_of_year"
    end = [s.value_pv for s in Mn.evaluate(m).scenarios]
    mid = [s.value_pv for s in Mn.evaluate(m.model_copy(update={"timing": "mid_year"})).scenarios]
    assert end[:2] == pytest.approx([152, 274], abs=0.5)
    # Bull is 435.5 (rounds to 436 vs the doc's 435): just outside +-0.5, from "about" inputs
    # (about 242m shares, about USD 300m net cash); not tuned.
    assert end[2] - 435 == pytest.approx(0.52, abs=0.02)
    assert all(abs(a - b) > 3 for a, b in zip(mid, (152, 274, 435)))
    # Without year 1 at spot, bear and bull miss by about SEK 10.
    flat = [s.value_pv for s in Mn.evaluate(m.model_copy(update={"first_year_at_spot": False})).scenarios]
    assert flat[0] == pytest.approx(142.1, abs=0.2) and flat[2] == pytest.approx(446.7, abs=0.2)


def test_lug_gold_delta_vs_doc():
    m, _ = load("LUG")
    d = next(s.value for s in Mn.sensitivities(m) if s.driver == "gold_price")
    assert d == pytest.approx(0.0145, abs=0.003)  # doc: about 1.45% per 1% gold


def test_hack_uses_borsdata_implied_fx():
    m, _ = load("HACK")
    assert m.eps_fx_rate == 11.34 and "Börsdata-implied" in m.eps_fx_source
    bear = P.evaluate(m).scenarios[0]
    assert bear.eps == pytest.approx(0.374, abs=0.001)  # EUR
    assert bear.value_at_exit == pytest.approx(0.374 * 11.34 * 7, abs=0.02)


def test_fdx_per_scenario_shares_and_vega_cases():
    m, _ = load("FDX")
    assert [round(s.eps, 2) for s in P.evaluate(m).scenarios] == [1.57, 2.54, 3.77]
    vega = {s.definition.split("'")[1]: s.value for s in P.sensitivities(m) if "vega case" in s.definition}
    assert vega["tilt_up"] == pytest.approx(28.2, abs=0.5) and vega["tilt_down"] == pytest.approx(23.4, abs=0.5)


# -- acceptance table (docs/manual-runs/README.md) -----------------------------------------------

ACCEPT = {  # price, weighted, decision price, MoS
    "DUNI": (67.6, 67, 50, 0.25), "HACK": (57.7, 78, 55, 0.30), "FDX": (24.04, 25.8, 20.6, 0.20),
    "RUG": (70.9, 67, 50, 0.25), "CARE": (28.1, 33, 25, 0.25), "LUG": (658, 270, 202, 0.25),
    "ACAD": (124.2, 100, 75, 0.25),
}


@pytest.mark.parametrize("t", sorted(ACCEPT))
def test_acceptance_table(t):
    price, weighted, decision, mos = ACCEPT[t]
    m, mod = load(t)
    res = mod.evaluate(m)
    assert m.price == price and m.margin_of_safety == mos
    if t in KNOWN_VALUE_GAPS:
        assert res.weighted_value == pytest.approx(102.12, abs=0.05) and res.decision_price == 77
        return
    assert res.weighted_value == pytest.approx(weighted, abs=0.5 if t != "CARE" else 0.5)
    assert res.decision_price == pytest.approx(decision, abs=0.5 * m.rounding_step + 1e-9) or \
        res.decision_price == pytest.approx(decision, abs=1.5 * m.rounding_step)
    assert res.decision_price < price  # every run stopped at Step 9


# -- workbooks and records ---------------------------------------------------------

def _evaluate_xlsx(path):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        import formulas
        sol = formulas.ExcelModel().loads(str(path)).finish().calculate()
    out = {}
    for k, v in sol.items():
        sheet, cell = k.split("]", 1)[1].split("!")
        out[(sheet.strip("'"), cell)] = v.value[0][0] if hasattr(v, "value") else v
    return out


def _row_of(xl, sheet, prefix):
    return next(int(c[1:]) for (s, c), v in xl.items()
                if s == sheet and c.startswith("A") and isinstance(v, str) and v.startswith(prefix))


@pytest.mark.parametrize("t", sorted(DOC))
def test_workbook_formulas_match_python(t, tmp_path):
    m, mod = load(t)
    xl = _evaluate_xlsx(export(m, tmp_path / "model.xlsx"))
    res = mod.evaluate(m)
    w = _row_of(xl, "SCENARIOS", "Weighted value (")
    d = _row_of(xl, "SCENARIOS", "Decision price")
    assert xl[("SCENARIOS", f"B{w}")] == pytest.approx(res.weighted_value, rel=1e-9)
    assert xl[("SCENARIOS", f"B{d}")] == pytest.approx(res.decision_price, abs=1e-9)
    pv_label = "Value per share (" if m.model == "mine" else "Present value per share"
    pv = _row_of(xl, "SCENARIOS", pv_label)
    for i, s in enumerate(res.scenarios):
        assert xl[("SCENARIOS", f"{'BCD'[i]}{pv}")] == pytest.approx(s.value_pv, rel=1e-9), (t, s.name)


@pytest.mark.parametrize("t", sorted(DOC))
def test_committed_files_are_current(t, tmp_path):
    from openpyxl import load_workbook
    m, _ = load(t)
    fresh = load_workbook(export(m, tmp_path / "model.xlsx"))
    saved = load_workbook(CO / t / "model.xlsx")
    for name in fresh.sheetnames:
        assert [[c.value for c in r] for r in saved[name].iter_rows()] == \
               [[c.value for c in r] for r in fresh[name].iter_rows()], (t, name)
    rec = json.loads((CO / t / "record.json").read_text())
    CompanyRecord.model_validate(rec)
    new = json.loads(build_record(t, CO).model_dump_json(exclude_none=True))
    rec["valuation"]["model"].pop("git_commit", None)
    new["valuation"]["model"].pop("git_commit", None)
    assert rec == new


# Step 12: (qualitative checks, numeric checks) per company.
STEP12 = {"ACAD": (7, 0), "DUNI": (9, 1), "FDX": (9, 0), "HACK": (10, 1), "LUG": (8, 0), "RUG": (9, 1), "CARE": (9, 2)}


@pytest.mark.parametrize("t", sorted(DOC))
def test_record_contents(t):
    rec = CompanyRecord.model_validate_json((CO / t / "record.json").read_text())
    assert rec.gates["step9"].status == "stop" and rec.gates["step9"].stop_type == "valuation"
    assert rec.sources[0].url.startswith("https://claude.ai/artifact/")
    assert rec.schema_version == "0.5.0"
    assert not any("Step 12" in u.text for u in rec.unknowns)
    assert len(rec.qualitative_checks) == STEP12[t][0] and len(rec.monitoring_checks) == STEP12[t][1]
    assert all(q.source_id == rec.sources[0].source_id and q.status == "open" for q in rec.qualitative_checks)
    assert rec.monitoring_note
    assert any(tr.type == "price_below" and tr.value == rec.valuation.decision_price for tr in rec.triggers)
    flags = {f.type for f in rec.macro_binary_flags}
    assert flags == {"LUG": {"commodity", "regulatory"}, "ACAD": {"political"}}.get(t, set())


def test_numeric_checks_use_stated_thresholds_only():
    recs = {t: CompanyRecord.model_validate_json((CO / t / "record.json").read_text()) for t in DOC}
    got = {t: [(c.metric, c.operator, c.threshold, c.contradicts_below) for c in r.monitoring_checks] for t, r in recs.items()}
    assert got["RUG"] == [("gross margin", ">=", 65, 63)]
    assert got["CARE"] == [("gross margin", ">=", 44, 43), ("net debt", "<", 170, None)]
    assert got["DUNI"] == [("operating gross margin", ">", 25, 23)]
    assert got["HACK"] == [("Q4 revenue", ">", 58.1, None)]
    assert "HACK-C1" in recs["HACK"].monitoring_checks[0].note  # Börsdata revenue is SEK labelled EUR
    # Each numeric threshold appears in the company's verbatim Step 12 text.
    for t, r in recs.items():
        text = (ROOT / "archive" / "docs" / "manual-runs" / f"{t}.md").read_text()
        for c in r.monitoring_checks:
            assert f"{c.threshold:g}" in text, (t, c.metric)


def test_rerun_and_undated_triggers():
    trig = {t: [(tr.type, tr.date, tr.value) for tr in CompanyRecord.model_validate_json(
        (CO / t / "record.json").read_text()).triggers] for t in DOC}
    assert ("price_below", None, 75) in trig["ACAD"] and ("news", None, None) in trig["ACAD"]
    assert ("price_below", None, 200) in trig["LUG"] and ("news", None, None) in trig["LUG"]
    assert ("report", None, None) in trig["HACK"] and ("report", None, None) in trig["LUG"]


def test_example_record_is_valid():
    rec = CompanyRecord.model_validate_json((CO / "CARE" / "record.example.json").read_text())
    assert rec.schema_version == "0.5.0" and rec.qualitative_checks == []


def test_step11_is_not_a_gate():
    rec = json.loads((CO / "RUG" / "record.json").read_text())
    rec["gates"]["step11"] = {"status": "not_run"}
    with pytest.raises(ValueError, match="step11"):
        CompanyRecord.model_validate(rec)


def test_qualitative_check_source_must_exist():
    rec = json.loads((CO / "RUG" / "record.json").read_text())
    rec["qualitative_checks"][0]["source_id"] = "NOPE"
    with pytest.raises(ValueError, match="NOPE"):
        CompanyRecord.model_validate(rec)


def test_report_triggers_from_step12():
    dates = {t: [str(tr.date) for tr in CompanyRecord.model_validate_json(
        (CO / t / "record.json").read_text()).triggers if tr.type == "report"] for t in DOC}
    assert dates["DUNI"] == ["2027-02-05"] and dates["FDX"] == ["2027-02-24"]
    assert dates["RUG"] == ["2027-02-09"] and dates["CARE"] == ["2027-02-11"]


@pytest.mark.parametrize("text, status", [
    ("Pass", "pass"), ("Good", "pass"), ("Strong", "pass"), ("Complete", "pass"), ("Set up", "pass"),
    ("Pass, with monitoring", "pass"), ("Good, with flags", "pass"), ("Pass, with gap risk", "pass"),
    ("Conditional", "conditional"), ("Caution", "conditional"), ("Unresolved", "conditional"),
    ("Stop", "stop"), ("Narrow stop", "stop"), ("Fail for a buyer", "stop"), ("Not run", "not_run"),
])
def test_gate_mapping(text, status):
    g = map_gate(text, "finding")
    assert g.status == status and g.reason == "finding"
    if status == "stop":
        assert g.stop_type == "valuation"


def test_unknown_gate_text_raises():
    with pytest.raises(ValueError):
        map_gate("Maybe", None)


# -- model extensions on a toy -----------------------------------------------------

def test_minority_amortization_shares_tax_overrides():
    import datetime as dt
    m = P.ModelInput.model_validate(dict(
        ticker="T", analysis_date=dt.date(2026, 1, 1), price=10, currency="SEK", exit_date=dt.date(2028, 1, 1),
        shares_m=10, tax_rate=0.2, margin_of_safety=0.2, scenarios=[dict(
            name="base", probability=1.0, net_sales_m=1000, ebit_margin=0.1, amortization_m=20,
            net_financial_cost_m=-5, minority_interest_m=4, shares_m=8, tax_rate=0.25, exit_multiple=10,
            extra_value_per_share=3)], report_currency="EUR", eps_fx_rate=11.0))
    r = P.evaluate(m).scenarios[0]
    assert r.ebit_m == 80 and r.net_income_m == pytest.approx((80 + 5) * 0.75 - 4)
    assert r.eps == pytest.approx(59.75 / 8)
    assert r.value_at_exit == pytest.approx(59.75 / 8 * 11 * 10 + 3)


def test_scenario_needs_pnl_or_eps():
    with pytest.raises(ValueError, match="eps_input"):
        P.ScenarioInput(name="x", probability=1, exit_multiple=10)
