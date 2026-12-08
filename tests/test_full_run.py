"""Offline tests for the full-run runner: fake caller, invented company, no network."""

import datetime as dt
import json
from types import SimpleNamespace

import pytest
import yaml

from src.analysis import full_run as F
from src.analysis import red_team as RT
from src.analysis.schemas.record import CompanyRecord
from src.analysis.triage_compare import Attempt, FatalBackendError
from src.models import scenario as P
from src.models.settings import load_settings
from tests.test_manual_runs import _evaluate_xlsx, _row_of

DATE = dt.date(2026, 12, 8)
SHA = "a" * 64
REF = {"ticker": "TOY", "borsdata_ins_id": 9001, "price_currency": "SEK", "report_currency": "SEK", "facts": [],
       "sources": [{"source_id": "TOY-Q3", "type": "company_pdf", "title": "Toy Q3", "sha256": SHA,
                    "retrieved": dt.date(2026, 12, 1)}]}
PAGES = {"TOY-Q3": ["Nettoomsättning  1 210,5   1 000,0\nUtdelning per aktie 2,50",
                    "Kassa 300,0\nLån 100,0\nAntal aktier efter utspädning 10 000 000\nEBIT 121,0",
                    "(MSEK)  2026  2025  2026  2025  2025\nKoncern  Kv 3  Kv 3  Kv 1 - Kv 3  Kv 1 - Kv 3  Helår\n"
                    "Utbetald utdelning  -108,1  -63,6  -124,8  -63,6  -64,1\nOrderingång  410,0  300,0  990,0  870,0  1 180,0",
                    "Stora order från nya kunder. Priserna sjönk något. En kund har sagt upp sitt avtal."]}
PE = {"basis": "next_year", "current_trailing": 14.0, "trailing": None,
      "next_year": {"p25": 11.0, "median": 13.5, "p75": 15.0, "months": 40, "from": "2022-01", "to": "2025-12",
                    "months_left_out_for_losses": 0}}
YEARS = [{"year": 2024, "revenues": 900.0, "operating_income": 80.0, "currency": "SEK", "number_of_shares": 10.0},
         {"year": 2025, "revenues": 1000.0, "operating_income": 100.0, "currency": "SEK", "number_of_shares": 10.0}]


def gate(blocked=False, years=YEARS):
    return SimpleNamespace(blocked=blocked, corrected_years=years,
                           corrected=[SimpleNamespace(check_id="V1", blocks=blocked, status="fail" if blocked else "warn")])


def company(price=100.0, **kw):
    return F.company_input("Toy", REF, gate(**kw), price, dt.date(2026, 12, 7), dt.date(2027, 2, 10), PE)


def fact(name, printed, unit="millions", period="2026-09-30", page=2):
    return {"name": name, "printed": printed, "unit": unit, "period": period, "source_id": "TOY-Q3", "page": page}


DRIVERS = {"lost customer": "En kund har sagt upp sitt avtal", "lower prices": "Priserna sjönk något",
           "new orders": "Stora order från nya kunder"}


def scen(p, g, m, pe, driver="new orders", where="inside", **kw):
    return {"rationale": "Volume.", "probability": p, "sales_growth_per_year": g, "ebit_margin": m,
            "drivers": [{"name": driver, "effect": "more_likely", "source_id": "TOY-Q3", "page": 4, "quote": DRIVERS[driver]}],
            "probability_reason": f"The report names this as a change that has started: {driver}. It is not yet large.",
            "net_financial_cost_share_of_sales": 0.0, "exit_pe": pe, "exit_pe_vs_history": where,
            "exit_pe_reason": f"{pe} against a median of 13.5 and 14.0 today, because of growth in the {driver} case.",
            "dividend_growth_per_year": 0.1, **kw}


BEAR = scen(0.35, 0.0, 0.08, 10, "lost customer", "below")
BASE = scen(0.5, 0.1, 0.10, 14, "lower prices")
BULL = scen(0.15, 0.15, 0.12, 16, "new orders", "above")
CITE = [{"source_id": "TOY-Q3", "page": 1}]


def reply(**changes):
    d = {"ticker": "TOY", "steps": [{"step": n, "status": "pass", "finding": f"Finding {n}.", "citations": []} for n in range(1, 9)],
         "facts": [fact("shares_diluted", "10 000 000", "units"), fact("cash", "300,0"), fact("interest_bearing_debt", "100,0"),
                   fact("dividend_per_share", "2,50", "units", "FY2025", 1), fact("net_sales", "1 210,5", page=1)],
         "claims": [{"text": "Sales rose.", "tag": "FACT", "citations": CITE},
                    {"text": "Scale helps.", "tag": "INFERENCE", "citations": []},
                    {"text": "Churn is not given.", "tag": "UNKNOWN", "citations": []}],
         "risks": ["One customer", "Prices"], "unknowns": [{"text": "Churn", "how_to_find_out": "Ask the company"}],
         "macro_binary_flags": [], "incremental_margin": 0.2,
         "bear": BEAR, "base": BASE, "bull": BULL,
         "uncertainty": "Moderate", "irreversibility": "Low", "information_asymmetry": "Low",
         "numeric_checks": [{"metric": "EBIT margin", "source_field": "operating_income / revenues", "operator": ">=",
                             "threshold": 10, "unit": "%", "period": "r12"}],
         "word_checks": [{"check": c, "confirms": "Up", "contradicts": "Down"} for c in ("Orders", "Prices")]}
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


def go(tmp_path, call, co=None):
    return F.run_company(co or company(), REF, PAGES, call, DATE, "m", tmp_path / "log", tmp_path / "companies")


def test_numbers_come_from_the_model_not_the_reply(tmp_path):
    assert go(tmp_path, Fake(reply()))[0] == "ok"
    d = tmp_path / "companies" / "TOY" / "runs" / "2026-12-08"
    m = P.load_any(d / "model_inputs.yaml")
    assert (m.required_return, m.margin_of_safety) == (load_settings().required_return, load_settings().margin_of_safety)
    assert (m.exit_date, m.forecast_year, m.shares_m) == (dt.date(2028, 12, 31), 2029, 10.0)
    assert m.scenario("base").net_sales_m == pytest.approx(1000 * 1.1 ** 4, abs=0.05)
    assert [(x.date.year, x.amount_per_share) for x in m.scenario("base").dividends] == [(2027, 2.75), (2028, 3.03)]
    assert m.net_cash_per_share == pytest.approx(20.0)
    rec = CompanyRecord.model_validate_json((d / "record.json").read_text())
    res = P.evaluate(m)
    assert rec.valuation.decision_price == res.decision_price and rec.valuation.weighted_value == pytest.approx(res.weighted_value)
    xl = _evaluate_xlsx(d / "model.xlsx")
    assert xl[("SCENARIOS", f"B{_row_of(xl, 'SCENARIOS', 'Decision price')}")] == pytest.approx(res.decision_price)
    assert rec.gates["step10"].status == "not_run" and rec.gates["step12"].status == "pass"
    assert next(f.value for f in rec.facts if f.name == "net_sales") == 1210.5
    md = (d / "report.md").read_text()
    assert not RT.BANNED.search(md)
    assert RT.targets(tmp_path / "companies") == [("TOY", "2026-12-08")]


def test_net_cash_uses_one_balance_sheet_and_every_debt_line():
    facts = json.loads(reply())["facts"]
    facts[2]["name"] = "interest_bearing_debt_current"
    facts += [fact("interest_bearing_debt_noncurrent", "121,0"), fact("cash", "1 000,0", period="FY2025", page=1)]
    r = F.parse_reply(reply(facts=facts), company(), PAGES)
    nc = F.model_inputs(r, company(), DATE, "x")["net_cash"]
    assert (nc["cash_m"], nc["debt_m"], nc["as_of"]) == (300.0, 221.0, dt.date(2026, 9, 30))


def test_sales_start_from_the_printed_net_sales(tmp_path):
    co = company()
    assert F.sales_base(co) == (1000.0, "BORSDATA-REPORTS")
    co["reference_facts"] = [{"name": "revenues", "period": p, "value": v, "currency": "SEK", "unit": "thousands",
                              "source_id": "TOY-YE"} for p, v in (("Q3-2026", 1), ("FY2025", 900000))]
    assert F.sales_base(co) == (900.0, "TOY-YE")
    inputs = F.model_inputs(F.parse_reply(reply(), co, PAGES), co, DATE, "x")
    assert inputs["scenarios"][0]["net_sales_m"]["value"] == 900.0 and inputs["current_ebit_margin"]["value"] == 0.1111


def test_rebuild_uses_the_saved_reply_and_drops_the_old_red_team(tmp_path):
    go(tmp_path, Fake("bad", reply()))
    d = tmp_path / "companies/TOY/runs/2026-12-08"
    before = (d / "record.json").read_text()
    (d / "red_team.json").write_text("{}")
    assert F.rebuild(company(), REF, PAGES, DATE, tmp_path / "log", tmp_path / "companies") == "ok"
    assert (d / "record.json").read_text() == before and not (d / "red_team.json").exists()


@pytest.mark.parametrize("price, status", [(1000.0, "stop"), (20.0, "pass")])
def test_step_9_is_decided_by_code(tmp_path, price, status):
    go(tmp_path, Fake(reply()), company(price))
    rec = json.loads((tmp_path / "companies/TOY/runs/2026-12-08/record.json").read_text())
    assert rec["gates"]["step9"]["status"] == status
    assert ("Step 9 stopped" if status == "stop" else "at or below") in rec["decision"]["question_for_owner"]


def test_an_early_stop_leads_the_question(tmp_path):
    steps = json.loads(reply())["steps"]
    steps[2].update(status="stop", stop_type="quality")
    go(tmp_path, Fake(reply(steps=steps)), company(20.0))
    rec = json.loads((tmp_path / "companies/TOY/runs/2026-12-08/record.json").read_text())
    assert rec["decision"]["question_for_owner"].startswith("Step 3 stopped (quality)")


def facts_with(i, **change):
    fs = json.loads(reply())["facts"]
    fs[i].update(change)
    return fs


def claim(text, page):
    return {"claims": [{"text": text, "tag": "FACT", "citations": [{"source_id": "TOY-Q3", "page": page}]},
                       *json.loads(reply())["claims"][1:]]}


def default_set(why=None):
    return {"bear": {**BEAR, "probability": 0.3}, "bull": {**BULL, "probability": 0.2}, "default_probabilities_reason": why}


@pytest.mark.parametrize("change, match", [
    ({"decision_price": 5}, "schema"), ({"ticker": "X"}, "expected TOY"),
    ({"facts": facts_with(1, printed="301,0")}, "is not on TOY-Q3 page 2"),
    ({"facts": facts_with(1, printed="00,0")}, "is not on"),                       # part of a longer figure
    ({"facts": facts_with(1, page=9)}, "no page 9"),
    ({"facts": facts_with(1, printed="300,0 MSEK")}, "without currency"),
    ({"facts": facts_with(0, unit="thousands")}, "check the unit"),
    ({"facts": facts_with(0, name="other")}, "no shares_diluted"),
    ({"facts": facts_with(1, period="last quarter")}, "give the period"),
    ({"bear": {**BEAR, "probability": 0.4}}, "sum to 1"),
    ({"claims": [{"text": t, "tag": "FACT", "citations": []} for t in "abc"]}, "without a source"),
    ({"risks": ["Investors may sell", "x"]}, "excluded word"),
    # period and unit, read from the table
    ({"facts": facts_with(4, name="dividends_paid", printed="-108,1", period="9M-2026", page=3)}, "9M-2026: -124,8"),
    ({"facts": facts_with(4, name="order_intake", printed="410,0", unit="thousands", period="Q3-2026", page=3)}, "is in millions"),
    ({"facts": facts_with(3, printed="300,0", page=2)}, "no line about a dividend"),
    ({"facts": facts_with(1, name="cash_in_hand")}, "no fact named cash"),
    # figures in texts
    (claim("Dividends of 108.1 were paid in the nine months.", 3), "not the figure for the period"),
    (claim("Order intake was 410.0.", 1), "it stands on TOY-Q3 page 3"),
    (claim("Order intake grew 36.7%.", 3), "on no page"),
    (claim("Order intake rose (p3).", 3), "put page references in citations"),
    # multiples and probabilities
    ({"base": {**BASE, "exit_pe_vs_history": "below"}}, "is 'inside', not 'below'"),
    ({"base": {**BASE, "exit_pe_reason": "Fair."}}, "schema"),
    ({"base": {k: v for k, v in BASE.items() if k != "probability_reason"}}, "schema"),
    ({"base": {**BASE, "drivers": []}}, "schema"),
    ({"base": {**BASE, "drivers": [{**BASE["drivers"][0], "quote": "Priserna steg"}]}}, "quote is not on"),
    ({"base": {**BASE, "drivers": [{**BASE["drivers"][0], "page": 1}]}}, "it is on TOY-Q3 page 4"),
    ({"base": {**BASE, "drivers": BEAR["drivers"]}}, "same drivers"),
    ({"base": {**BASE, "probability_reason": BEAR["probability_reason"]}}, "same text in two scenarios"),
    (default_set(), "common default"), (default_set("It is the usual split and fits."), "common default"),
    ({"net_cash_use": "leave_out"}, "schema"),
])
def test_bad_replies_fail_three_times_and_write_nothing(tmp_path, change, match):
    bad = reply(**change)
    call = Fake(bad, bad, bad)
    status, attempts, errors = go(tmp_path, call)
    assert status == "failed" and len(attempts) == 3 and match in errors[0]
    again = call.prompts[1]["messages"][0]["content"]
    assert errors[0][:80] in again and again.endswith(bad)
    assert not (tmp_path / "companies").exists() and len(list((tmp_path / "log").rglob("reply_*.json"))) == 3


def test_retry_recovers_and_a_finished_run_is_never_overwritten(tmp_path):
    assert go(tmp_path, Fake("not json", reply()))[0] == "ok"
    call = Fake()
    assert go(tmp_path, call)[0] == "exists" and call.prompts == []


def test_usage_limit_stops_the_run(tmp_path):
    with pytest.raises(FatalBackendError):
        go(tmp_path, Fake(FatalBackendError("usage limit")))


def test_dry_run_writes_the_prompt_with_method_and_call_rules(tmp_path):
    assert go(tmp_path, None)[0] == "dry-run"
    p = json.loads(next((tmp_path / "log").rglob("input.json")).read_text())
    assert "# The steps" in p["system"] and "# This run is a single call" in p["system"]
    assert "=== TOY-Q3, page 2 ===" in p["messages"][0]["content"] and not (tmp_path / "companies").exists()


def test_company_is_not_sent_unless_gate_currency_and_documents_are_in_order():
    with pytest.raises(F.NotReady, match="V1"):
        company(blocked=True)
    with pytest.raises(F.NotReady, match="currency"):
        company(years=[{**YEARS[-1], "currency": "EUR"}])
    with pytest.raises(F.NotReady, match="TOY-Q3"):
        F.load_pages(REF, {})
    assert F.load_pages(REF, {SHA: "x.pdf"}, lambda p: ["page"]) == {"TOY-Q3": ["page"]}


@pytest.mark.parametrize("text, value", [("2 575 561", 2575561), ("2,575.6", 2575.6), ("2.575,6", 2575.6), ("15,51", 15.51),
                                         ("−110,0", -110), ("(3.2)", -3.2), ("1,234", 1234), ("0,125", 0.125), ("7", 7), ("13,8 %", 13.8)])
def test_printed_figures_are_read_in_both_number_formats(text, value):
    assert F.parse_printed(text) == value


def test_long_reports_are_cut_at_a_page_and_say_so(monkeypatch):
    monkeypatch.setattr(F, "MAX_DOC_CHARS", 80)
    text = F.build_prompt(company(), PAGES)["messages"][0]["content"]
    assert "pages 2 to 4 are left out" in text and "=== TOY-Q3, page 2 ===" not in text


def test_reply_schema_has_no_result_fields():
    names = set(json.dumps(F.FullRunReply.model_json_schema()).replace('"', " ").split())
    assert not names & {"value_pv", "weighted_value", "decision_price", "eps", "net_sales_m", "price"}
    assert yaml.safe_load((F.ROOT / "config" / "llm.yaml").read_text())["model"] == "claude-haiku-5-5"


def test_good_figures_pass_in_either_notation_and_code_writes_the_pages(tmp_path):
    ch = claim("Dividends of 124.8 were paid in the nine months, of which 108.1 in Q3. Sales were 1,210.5.", 3)
    ch["claims"][0]["citations"] += CITE
    facts = json.loads(reply())["facts"] + [fact("dividends_paid", "-124,8", period="9M-2026", page=3)]
    flag = {"text": "Cash is set aside for a purchase.", "tag": "INFERENCE", "citations": CITE}
    call = Fake(reply(**ch, facts=facts, cash_committed_to_acquisitions=flag))
    assert go(tmp_path, call)[2] == []
    d = tmp_path / "companies/TOY/runs/2026-12-08"
    rec = CompanyRecord.model_validate_json((d / "record.json").read_text())
    texts = " ".join(c.text for c in rec.claims)
    assert "(TOY-Q3 p3, TOY-Q3 p1)" in texts and "median 13.5, middle half 11.0 to 15.0" in texts
    assert "not deducted in the model: Cash is set aside" in texts and rec.valuation.net_cash_per_share == pytest.approx(20.0)
    assert "new orders (more likely, TOY-Q3 p4)" in rec.scenarios[2].probability_rationale
    pages = {x["page"] for x in RT.source_extracts(rec, {SHA: "x"}, lambda p, n: "text") if x["extract"]}
    assert pages == {1, 2, 3, 4}


def test_a_default_set_passes_when_argued_from_the_drivers():
    ch = default_set("The lost customer and the lower prices are both small against the order book.")
    assert F.parse_reply(reply(**ch), company(), PAGES).bull.probability == 0.2


def test_net_cash_must_match_the_reference_balance_sheet():
    co = company()
    ref = lambda n, p, v: {"name": n, "period": p, "value": v, "currency": "SEK", "unit": "millions", "source_id": "TOY-Q3"}  # noqa: E731
    r = F.parse_reply(reply(), co, PAGES)
    co["reference_facts"] = [ref("cash_and_equivalents", "Q3-2026", 300), ref("interest_bearing_debt_current", "Q3-2026", 100)]
    assert F.net_cash(r, co, DATE)["debt_m"] == 100.0
    co["reference_facts"].append(ref("interest_bearing_debt_noncurrent", "Q3-2026", 50))
    with pytest.raises(F.FullRunError, match="one fact per balance-sheet line"):
        F.net_cash(r, co, DATE)


def test_rebuild_takes_a_rejected_reply_only_if_it_passes_now(tmp_path, monkeypatch):
    args = (company(), REF, PAGES, DATE, tmp_path / "log", tmp_path / "companies")
    with monkeypatch.context() as m:
        m.setattr(F, "check_scenarios", lambda *a: ["too strict"])
        assert go(tmp_path, Fake(reply(), reply(), reply()))[0] == "failed"
        with pytest.raises(F.NotReady, match="no saved reply"):
            F.rebuild(*args)
    assert F.rebuild(*args) == "ok"


@pytest.mark.parametrize("now, median, cap", [(15.7, 35.6, 15.7), (16.1, 11.5, 11.5), (None, 11.5, 11.5), (12.0, None, 12.0),
                                              (None, None, None)])
def test_the_cap_is_the_lower_of_today_and_the_median(now, median, cap):
    h = {"basis": "next_year" if median else None, "current_trailing": now, "next_year": {"median": median}}
    assert F.exit_pe_cap(h) == cap


def test_the_cap_applies_to_every_scenario_and_is_shown(tmp_path):
    assert go(tmp_path, Fake(reply()))[0] == "ok"
    d = tmp_path / "companies/TOY/runs/2026-12-08"
    rec = CompanyRecord.model_validate_json((d / "record.json").read_text())
    assert [(s.exit_multiple_before_cap, s.exit_multiple, s.exit_cap_applied) for s in rec.scenarios] == [
        (10, 10, False), (14, 13.5, True), (16, 13.5, True)]
    assert rec.schema_version == "0.7.0"
    md = (d / "report.md").read_text()
    assert "pe 13.5x (capped, was 16x)" in md and "The cap applied to: base, bull." in md


def test_a_run_without_any_pe_has_no_cap():
    co = F.company_input("Toy", REF, gate(), 100.0, dt.date(2026, 12, 7), None)
    none = {n: {**s, "exit_pe_vs_history": "no_history", "exit_pe_reason": s["probability_reason"]} for n, s in (("bear", BEAR), ("base", BASE), ("bull", BULL))}
    m = F.model_inputs(F.parse_reply(reply(**none), co, PAGES), co, DATE, "x")
    assert [s["exit_multiple"]["value"] for s in m["scenarios"]] == [10, 14, 16]
    assert all("exit_multiple_cap" not in s for s in m["scenarios"])


@pytest.mark.parametrize("extra", [{"exit_multiple_cap": 12}, {"exit_multiple_before_cap": 14},
                                   {"exit_multiple_cap": 12, "exit_multiple_before_cap": 14}])
def test_a_multiple_that_does_not_follow_from_its_cap_is_refused(extra):
    with pytest.raises(ValueError, match="lower of"):
        P.ScenarioInput(name="base", probability=1, net_sales_m=1, ebit_margin=0.1, exit_multiple=14, **extra)


def test_a_business_that_left_is_flagged_and_the_decided_dividend_is_used():
    f = lambda n, v, u: {"name": n, "period": "FY2025", "value": v, "currency": "SEK", "unit": u, "source_id": "TOY-Q3"}  # noqa: E731
    ref = {**REF, "facts": [f("operating_income_continuing", 120000, "thousands"), f("dividend_per_share", 0, "units")],
           "basis_notes": [{"text": "A unit left.", "source_id": "TOY-Q3", "page": 1}]}
    co = F.company_input("Toy", ref, gate(), 100.0, dt.date(2026, 12, 7), None, PE)
    r = F.parse_reply(reply(), co, PAGES)                # the reply still has the 2.50 a share that was only proposed
    inputs = F.model_inputs(r, co, DATE, "x")
    assert inputs["current_ebit_margin"]["value"] == 0.12
    assert {x["amount_per_share"] for s in inputs["scenarios"] for x in s["dividends"]} == {0}
    old = F.model_inputs(r, company(), DATE, "x")
    assert old["current_ebit_margin"]["value"] == 0.1 and old["scenarios"][1]["dividends"][0]["amount_per_share"] == 2.75


def test_quartile_names_are_not_page_references():
    assert F.check_text("x", "Below p25 and p75.", [], PAGES, set()) == []


def test_named_run_gets_its_own_folder_and_log(tmp_path):
    go(tmp_path, Fake(reply()))
    args = (company(), REF, PAGES, Fake(reply()), DATE, "m", tmp_path / "log", tmp_path / "companies")
    assert F.run_company(*args, name="2026-12-08b")[0] == "ok"
    assert {p.name for p in (tmp_path / "companies/TOY/runs").iterdir()} == {"2026-12-08", "2026-12-08b"}
    assert len(list((tmp_path / "log").rglob("reply_1.json"))) == 2


def test_prose_is_sent_in_reading_order_and_tables_in_layout():
    assert F.sent(F.Page("left right\nleft right", "left left\nright right")) == "left left\nright right"
    assert F.sent(F.Page("Sales  1 000  2 000", "Sales\n1 000\n2 000")) == "Sales  1 000  2 000"
