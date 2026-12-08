import datetime as dt
import warnings
from pathlib import Path

import pytest

from src.analysis.schemas.record import CompanyRecord
from src.models import scenario as M
from src.models.export_xlsx import export

ROOT = Path(__file__).resolve().parents[1]
CARE = ROOT / "archive" / "companies" / "CARE" / "model_inputs.yaml"


@pytest.fixture(scope="module")
def care():
    return M.load_inputs(CARE)


# -- a) Careium manual run (2026-11-04) --------------------------------------

# Documented outputs from the Careium run doc: EPS, PV at 10%, annual return.
DOC = {"bear": (1.32, 12.9, -0.23), "base": (3.19, 35.2, 0.22), "bull": (4.67, 59.2, 0.55)}


def test_careium_reproduces_manual_run(care):
    res = M.evaluate(care)
    by = {s.name: s for s in res.scenarios}
    for name, (eps, pv, ret) in DOC.items():
        assert by[name].eps == pytest.approx(eps, abs=0.01), name
        assert by[name].value_pv == pytest.approx(pv, abs=0.5), name
        assert by[name].annual_return == pytest.approx(ret, abs=0.01), name
    assert res.weighted_value == pytest.approx(33.3, abs=0.5)


def test_careium_decision_prices(care):
    # Documented: 25.0 / 28.3 / 26.6 at MoS 25% / 15% / 20%.
    got = {mos: M.evaluate(care, mos).decision_price for mos in (0.25, 0.15, 0.20)}
    assert got == {0.25: 25.0, 0.15: 28.3, 0.20: 26.6}


def test_careium_dividends_discounted_from_payment_dates(care):
    res = {s.name: s for s in M.evaluate(care).scenarios}
    assert res["bear"].value_pv == pytest.approx(12.93, abs=0.01)  # no dividends
    for name, per_payment in (("base", 0.75), ("bull", 1.15)):
        r = res[name]
        t1 = (dt.date(2027, 5, 15) - care.analysis_date).days / 365.25
        t2 = (dt.date(2028, 5, 15) - care.analysis_date).days / 365.25
        div_pv = per_payment / 1.1 ** t1 + per_payment / 1.1 ** t2
        assert r.dividends_pv == pytest.approx(div_pv)
        assert r.value_pv == pytest.approx(r.value_at_exit / 1.1 ** r.horizon_years + div_pv)
        assert r.dividends == pytest.approx(2 * per_payment)
    assert not M.evaluate(care).warnings


def test_bare_cumulative_dividends_paid_at_exit_with_warning(care):
    data = care.model_dump()
    data["scenarios"][1]["dividends"] = []
    res = M.evaluate(M.ModelInput.model_validate(data))
    r = res.scenarios[1]
    assert r.value_pv == pytest.approx((r.value_at_exit + 1.5) / 1.1 ** r.horizon_years)
    assert len(res.warnings) == 1 and "treated as paid at the exit date" in res.warnings[0]


def test_dividend_schedule_checks(care):
    data = care.model_dump()
    data["scenarios"][1]["dividends"][0]["amount_per_share"] = 1.0  # sums to 1.75, not 1.5
    with pytest.raises(ValueError, match="sums to"):
        M.ModelInput.model_validate(data)
    data = care.model_dump()
    data["scenarios"][1]["dividends"][0]["date"] = dt.date(2029, 6, 1)
    with pytest.raises(ValueError, match="outside"):
        M.ModelInput.model_validate(data)


def test_probabilities_must_sum_to_one(care):
    data = care.model_dump()
    data["scenarios"][0]["probability"] = 0.35
    with pytest.raises(ValueError, match="sum to"):
        M.ModelInput.model_validate(data)


def test_other_exit_metrics_not_implemented(care):
    s = care.scenarios[0].model_copy(update={"exit_metric": "ev_ebit"})
    with pytest.raises(NotImplementedError):
        M.evaluate_scenario(care, s)


def test_round_half_up_matches_excel():
    assert M.round_half_up(24.95, 0.1) == 25.0
    assert M.round_half_up(24.94, 0.1) == 24.9
    assert M.round_half_up(26.25, 0.5) == 26.5


# -- b) workbook formulas evaluate to the Python numbers -----------------------

def _evaluate_xlsx(path: Path) -> dict[str, object]:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        import formulas
        sol = formulas.ExcelModel().loads(str(path)).finish().calculate()
    out = {}
    for k, v in sol.items():
        sheet, cell = k.split("]", 1)[1].split("!")
        val = v.value[0][0] if hasattr(v, "value") else v
        out[f"{sheet.strip(chr(39))}!{cell}"] = val
    return out


def _toy(**kw):
    base = dict(ticker="TOY", analysis_date=dt.date(2026, 1, 1), price=20.0, currency="SEK",
                exit_date=dt.date(2029, 1, 1), shares_m=10.0, tax_rate=0.2, margin_of_safety=0.2,
                rounding_step=0.5, incremental_margin=0.40, scenarios=[
                    dict(name="bear", probability=0.25, net_sales_m=800, ebit_margin=0.06, exit_multiple=10),
                    dict(name="base", probability=0.5, net_sales_m=1000, ebit_margin=0.10, exit_multiple=14,
                         dividends=[{"date": dt.date(2027, 5, 15), "amount_per_share": 0.4},
                                    {"date": dt.date(2028, 5, 15), "amount_per_share": 0.6}]),
                    dict(name="bull", probability=0.25, net_sales_m=1200, ebit_margin=0.13, exit_multiple=16,
                         net_financial_cost_m=5, cumulative_dividends_per_share=2.0)])
    base.update(kw)
    return M.ModelInput.model_validate(base)


CASH = {"cash_m": 60, "debt_m": 20, "customer_cash_m": 10, "as_of": dt.date(2025, 12, 31), "source": "Q4"}   # net 30
# Net financial cost: 2 (cost), -4 and -5 (interest income).
INCOME = [dict(name=n, probability=p, net_sales_m=s, ebit_margin=0.1, exit_multiple=12, net_financial_cost_m=f)
          for n, p, s, f in (("bear", 0.25, 800, 2), ("base", 0.5, 1000, -4), ("bull", 0.25, 1200, -5))]


def test_net_cash_is_added_once_without_its_interest_income():
    plain, cash = _toy(scenarios=INCOME), _toy(scenarios=INCOME, net_cash=CASH)
    assert cash.net_cash_per_share == pytest.approx(3.0)                       # 30 / 10 shares
    a, b = M.evaluate(plain).scenarios, M.evaluate(cash).scenarios
    assert b[0].eps == a[0].eps and b[0].value_pv == pytest.approx(a[0].value_pv + 3.0)   # a cost stays in EPS
    assert a[1].eps == pytest.approx(104 * 0.8 / 10) and b[1].eps == pytest.approx(100 * 0.8 / 10)
    frag = M.record_fragments(cash)["valuation"]
    assert frag.net_cash_per_share == pytest.approx(3.0) and frag.net_cash_m == 30
    assert M.record_fragments(plain)["valuation"].net_cash_per_share is None


def test_net_debt_is_not_subtracted():
    debt = _toy(scenarios=INCOME, net_cash={**CASH, "debt_m": 90})
    assert debt.net_cash_per_share == 0
    assert M.evaluate(debt) == M.evaluate(_toy(scenarios=INCOME))
    with pytest.raises(ValueError, match="after analysis_date"):
        _toy(net_cash={**CASH, "as_of": dt.date(2026, 2, 1)})


@pytest.mark.parametrize("which", ["care", "toy", "toy_no_current", "toy_cash", "toy_net_debt"])
def test_workbook_formulas_match_python(which, care, tmp_path):
    m = {"care": care, "toy": _toy(current_ebit_margin=0.08, vega_cases=[
        {"name": "up", "probabilities": [0.1, 0.5, 0.4]}]), "toy_no_current": _toy(),
        "toy_cash": _toy(net_cash=CASH, eps_fx_rate=11.0, report_currency="EUR", scenarios=INCOME),
        "toy_net_debt": _toy(net_cash={**CASH, "debt_m": 90}, scenarios=INCOME)}[which]
    path = export(m, tmp_path / "model.xlsx")
    from openpyxl import load_workbook
    sc = load_workbook(path)["Scenarios"]
    derived = [sc.cell(r, c).value for r in range(3, 11) for c in range(2, 2 + len(m.scenarios))]
    assert all(isinstance(v, str) and v.startswith("=") for v in derived)  # no hard-coded results
    summary = {sc.cell(r, 1).value: r for r in range(1, sc.max_row + 1)}
    srow = lambda prefix: next(r for k, r in summary.items() if k and k.startswith(prefix))  # noqa: E731
    rows = [srow(p) for p in ("Probability sum", "Weighted value (", "Weighted value x", "Decision price")]
    assert all(str(sc.cell(r, 2).value).startswith("=") for r in rows)

    xl = _evaluate_xlsx(path)
    res = M.evaluate(m)
    cols = "BCDEFG"
    for i, s in enumerate(res.scenarios):
        c = cols[i]
        assert xl[f"SCENARIOS!{c}5"] == pytest.approx(s.eps, rel=1e-9)
        assert xl[f"SCENARIOS!{c}8"] == pytest.approx(s.value_pv, rel=1e-9)
        assert xl[f"SCENARIOS!{c}9"] == pytest.approx(s.annual_return, rel=1e-9)
    assert xl[f"SCENARIOS!B{rows[0]}"] == pytest.approx(1.0)
    assert xl[f"SCENARIOS!B{rows[1]}"] == pytest.approx(res.weighted_value, rel=1e-9)
    assert xl[f"SCENARIOS!B{rows[3]}"] == pytest.approx(res.decision_price, abs=1e-9)

    # Sensitivities sheet: match by label.
    labels = {v: k.split("!")[1] for k, v in xl.items() if k.startswith("SENSITIVITIES!A") and isinstance(v, str)}
    val = lambda label: xl[f"SENSITIVITIES!B{labels[label][1:]}"]  # noqa: E731
    sens = {(s.metric, s.driver, s.definition.split(' for ')[0][:25]): s.value for s in M.sensitivities(m)}
    py = M.sensitivities(m)
    get = lambda metric, driver, startswith: next(  # noqa: E731
        s.value for s in py if s.metric == metric and s.driver == driver and s.definition.startswith(startswith))
    assert val("Delta: base EPS per +1% sales") == pytest.approx(get("delta", "net_sales", "% change in base"))
    assert val("Delta: weighted value per +1% sales") == pytest.approx(get("delta", "net_sales", "% change in weighted"))
    assert val("Delta: base EPS per +1 pt EBIT margin") == pytest.approx(get("delta", "ebit_margin", "% change in base"))
    assert val("Delta: weighted value per +1 pt EBIT margin") == pytest.approx(
        get("delta", "ebit_margin", "% change in weighted"))
    assert val("Rho: weighted value per +100 bp required return") == pytest.approx(get("rho", "required_return", "%"))
    assert val("Vega: weighted value, probabilities shifted to tails (SEK)") == pytest.approx(
        get("vega", "scenario_probabilities", "Weighted"))
    if m.incremental_margin is not None:
        assert val("Operating leverage") == pytest.approx(get("delta", "net_sales", "Operating leverage:"))
        assert val("Gamma: operating leverage at +10% sales") == pytest.approx(
            get("gamma", "net_sales", "Operating leverage at +10%"))
        assert val("Gamma: operating leverage at -10% sales") == pytest.approx(
            get("gamma", "net_sales", "Operating leverage at -10%"))
    if m.net_debt_m is not None:
        fin = [s.value for s in py if s.driver == "interest_rate"]
        assert val(f"Rho (financing): EPS change per +100 bp ({m.currency})") == pytest.approx(fin[0])
        assert val("Rho (financing): % of base EPS") == pytest.approx(fin[1])
    for case in m.vega_cases:
        assert val(f"Vega case {case.name}: weighted value ({m.currency})") == pytest.approx(
            get("vega", "scenario_probabilities", f"Weighted value, vega case {case.name!r}"))
    assert sens  # computed


def test_care_model_xlsx_is_current(care, tmp_path):
    # companies/CARE/model.xlsx must be what the exporter writes today.
    from openpyxl import load_workbook
    fresh = export(care, tmp_path / "model.xlsx")
    a, b = load_workbook(ROOT / "archive" / "companies" / "CARE" / "model.xlsx"), load_workbook(fresh)
    for name in b.sheetnames:
        va = [[c.value for c in r] for r in a[name].iter_rows()]
        vb = [[c.value for c in r] for r in b[name].iter_rows()]
        assert va == vb, name


# -- c) sensitivities on a toy company ---------------------------------------

def _sens(m):
    return {(s.metric, s.driver, s.definition[:30]): s.value for s in M.sensitivities(m)}


def test_operating_leverage_and_gamma():
    m = _toy()
    py = M.sensitivities(m)
    ol = next(s for s in py if s.definition.startswith("Operating leverage:"))
    assert ol.value == pytest.approx(4.0)  # 40% incremental on 10% margin
    g = {s.definition.split(" sales")[0][-4:]: s.value for s in py if s.metric == "gamma"}
    assert g["-10%"] == pytest.approx(0.40 / (60 / 900))    # EBIT 100 - 40 on sales 900
    assert g["+10%"] == pytest.approx(0.40 / (140 / 1100))  # EBIT 100 + 40 on sales 1100


def test_delta_eps_uses_incremental_margin():
    py = M.sensitivities(_toy())
    d_sales = next(s for s in py if s.metric == "delta" and s.driver == "net_sales"
                   and s.definition.startswith("% change in base"))
    d_margin = next(s for s in py if s.driver == "ebit_margin" and s.definition.startswith("% change in base"))
    assert d_sales.value == pytest.approx(0.04)   # EBIT +4 on 100, no financial cost
    assert d_margin.value == pytest.approx(0.10)  # 11% vs 10% margin


def test_rho_vega_theta():
    m = _toy(theta=-0.05)
    py = {s.metric: s for s in M.sensitivities(m) if s.metric in ("rho", "vega", "theta")}
    w = M.evaluate(m).weighted_value
    w_r = M.evaluate(m.model_copy(update={"required_return": m.required_return + 0.01})).weighted_value
    assert py["rho"].value == pytest.approx(w_r / w - 1) and py["rho"].value < 0
    pv = [s.value_pv for s in M.evaluate(m).scenarios]
    assert py["vega"].value == pytest.approx(0.30 * pv[0] + 0.40 * pv[1] + 0.30 * pv[2])
    assert py["theta"].value == -0.05 and "Stated input" in py["theta"].definition


def test_vega_shift_larger_than_middle_raises():
    with pytest.raises(ValueError, match="vega_shift"):
        M.sensitivities(_toy(vega_shift=0.6))


def test_no_incremental_margin_skips_operating_leverage(care):
    m = care.model_copy(update={"incremental_margin": None})
    assert not [s for s in M.sensitivities(m) if s.metric == "gamma"]


def test_careium_step7_sensitivities_vs_run_doc(care):
    # Run doc Step 7: OL about 4.6 at 30% incremental on 6.5% current margin;
    # gamma 7.7 at -10% and 3.5 at +10% sales; +1% revenue about +3.5% base
    # 2029 EPS; +1 margin point about +12%; vega 20/55/25 -> SEK 37,
    # 40/45/15 -> SEK 30.
    py = M.sensitivities(care)
    one = lambda pred: next(s.value for s in py if pred(s))  # noqa: E731
    assert one(lambda s: s.definition.startswith("Operating leverage:")) == pytest.approx(4.6, abs=0.05)
    gam = {s.definition.split(" sales")[0][-4:]: s.value for s in py if s.metric == "gamma"}
    assert gam["-10%"] == pytest.approx(7.7, abs=0.05)
    assert gam["+10%"] == pytest.approx(3.5, abs=0.05)
    d = {s.driver: s.value for s in py if s.metric == "delta" and s.definition.startswith("% change in base")}
    assert d["net_sales"] == pytest.approx(0.035, abs=0.005)
    assert d["ebit_margin"] == pytest.approx(0.12, abs=0.005)
    vega = {s.definition.split("'")[1]: s.value for s in py if "vega case" in s.definition}
    assert vega["tilt_up"] == pytest.approx(37, abs=0.5)
    assert vega["tilt_down"] == pytest.approx(30, abs=0.5)


def test_careium_financing_rho_vs_run_doc(care):
    # Run doc Step 7: "+100 bp on about SEK 190m net debt costs about SEK 0.06 of EPS".
    fin = [s for s in M.sensitivities(care) if s.driver == "interest_rate"]
    eps_change, pct = fin[0].value, fin[1].value
    assert eps_change == pytest.approx(-0.06, abs=0.005)
    assert eps_change == pytest.approx(-(190 * 0.01 * 0.78 / 24.7))
    assert pct == pytest.approx(eps_change / 3.1942, rel=1e-3)


def test_financing_rho_scales_with_floating_share():
    full = next(s.value for s in M.sensitivities(_toy(net_debt_m=100)) if s.driver == "interest_rate")
    half = next(s.value for s in M.sensitivities(_toy(net_debt_m=100, floating_rate_share=0.5))
                if s.driver == "interest_rate")
    assert full == pytest.approx(-(100 * 0.01 * 0.8 / 10)) and half == pytest.approx(full / 2)
    assert not [s for s in M.sensitivities(_toy()) if s.driver == "interest_rate"]


def test_vega_case_must_match_scenarios(care):
    data = care.model_dump()
    data["vega_cases"] = [{"name": "x", "probabilities": [0.5, 0.5]}]
    with pytest.raises(ValueError, match="one probability per scenario"):
        M.ModelInput.model_validate(data)


# -- d) record fragments validate ------------------------------------------------

def test_record_fragments_validate_against_company_record(care):
    frag = M.record_fragments(care, xlsx_path="companies/CARE/model.xlsx")
    assert frag["valuation"].model.module == "src.models.scenario"
    commit = frag["valuation"].model.git_commit
    assert len(commit) == 40 if (M.ROOT / ".git").exists() else commit is None      # a copy without git has no commit
    rec = CompanyRecord(
        record_id="CARE-test", analysis_date=care.analysis_date, data_cutoff=care.analysis_date,
        instrument={"ticker": "CARE", "name": "Careium", "report_currency": "SEK", "price_currency": "SEK"},
        price={"value": care.price, "currency": "SEK", "date": care.analysis_date},
        gates={"step9": {"status": "stop", "stop_type": "valuation"}},
        **frag,
    )
    assert rec.valuation.decision_price == 25.0
    assert [s.outputs.eps for s in rec.scenarios] == pytest.approx([1.3232, 3.1942, 4.6737], abs=1e-4)
    CompanyRecord.model_validate_json(rec.model_dump_json())
