import datetime as dt
from pathlib import Path

import pytest

from src.ingest.borsdata import ingest_snapshot
from src.ingest.store import Store
from src.validate import checks as C
from src.validate.run import load_reference, validate

FIX = Path(__file__).parent / "fixtures" / "borsdata"
AS_OF = dt.date(2026, 11, 18)


def row(year=2025, period=5, **kw):
    base = {"year": year, "period": period, "revenues": 1000.0, "earnings_per_share": 2.0,
            "number_of_shares": 100.0, "profit_to_equity_holders": 200.0, "total_assets": 5000.0,
            "total_liabilities_and_equity": 5000.0, "total_equity": 3000.0,
            "cash_and_equivalents": 400.0, "net_debt": -400.0, "currency": "SEK",
            "report_end_date": f"{year}-12-31"}
    return {**base, **kw}


def ref(*facts, price_currency="SEK"):
    return {"price_currency": price_currency, "facts": list(facts)}


def fact(name, value, currency="SEK", unit="units", period="FY2025"):
    return {"name": name, "value": value, "currency": currency, "unit": unit, "period": period, "source_id": "S"}


def snap(years=None, quarters=None, reference=None, **kw):
    reference = reference or ref(fact("earnings_per_share", 2.0))
    return C.Snapshot("TEST", 1, AS_OF, years if years is not None else [row()], quarters or [],
                      reference=reference, listing_currency=reference.get("price_currency"), **kw)


# -- V1 --

def test_v1_passes_when_values_match():
    assert C.v1_currency_vs_company_eps(snap()).status == "pass"


def test_v1_catches_sek_labelled_as_usd():
    s = snap([row(currency="USD", earnings_per_share=30.4, profit_to_equity_holders=7300.0)],
             reference=ref(fact("earnings_per_share", 3.29, "USD"),
                           fact("profit_to_equity_holders", 792151, "USD", "thousands")))
    r = C.v1_currency_vs_company_eps(s)
    assert r.blocks and r.details["candidate_currencies"] == ["SEK"]


def test_v1_catches_sek_labelled_as_eur():
    s = snap([row(currency="EUR", earnings_per_share=5.36)], reference=ref(fact("earnings_per_share", 0.496, "EUR")))
    r = C.v1_currency_vs_company_eps(s)
    assert r.blocks and "SEK" in r.message


def test_v1_unexplained_ratio_still_fails():
    s = snap([row(earnings_per_share=4.0)])
    r = C.v1_currency_vs_company_eps(s)
    assert r.blocks and r.details["candidate_currencies"] == []


def test_v1_passes_genuine_conversion_and_records_rate():
    # Label SEK, company EUR, ratio 10.8 on both EPS and profit: a correct conversion.
    s = snap([row(currency="SEK", earnings_per_share=5.36, profit_to_equity_holders=1443.6)],
             reference=ref(fact("earnings_per_share", 0.496, "EUR"),
                           fact("profit_to_equity_holders", 133641, "EUR", "thousands")))
    r = C.v1_currency_vs_company_eps(s)
    assert r.status == "pass"
    assert r.details["implied_rate_by_period"]["FY2025"] == pytest.approx(10.80, abs=0.01)
    assert C.implied_fx(r)["FY2025"] == pytest.approx(10.80, abs=0.01)


def test_v1_conversion_fails_when_eps_and_profit_imply_different_rates():
    s = snap([row(currency="SEK", earnings_per_share=4.80, profit_to_equity_holders=1443.6)],
             reference=ref(fact("earnings_per_share", 0.496, "EUR"),
                           fact("profit_to_equity_holders", 133641, "EUR", "thousands")))
    r = C.v1_currency_vs_company_eps(s)
    assert r.blocks and r.details["eps_share_basis_differs"] == ["FY2025"]


def test_v1_conversion_outside_band_fails():
    s = snap([row(currency="SEK", earnings_per_share=2.0)], reference=ref(fact("earnings_per_share", 0.496, "EUR")))
    assert C.v1_currency_vs_company_eps(s).blocks


def test_v1_label_only_mismatch_fails():
    s = snap([row(currency="EUR")])
    assert C.v1_currency_vs_company_eps(s).blocks


def test_v1_without_reference_blocks():
    s = snap(reference={"facts": []})
    assert C.v1_currency_vs_company_eps(s).blocks


# -- V2 --

def test_v2_flags_zero_balance_sheet():
    r = C.v2_zero_or_missing(snap([row(total_assets=0, number_of_shares=0)]))
    assert r.blocks and "total_assets" in r.message and "number_of_shares" in r.message


def test_v2_passes_complete_data():
    assert C.v2_zero_or_missing(snap()).status == "pass"


# -- V3 --

def wavg(value, period="FY2025"):
    return {**fact("weighted_average_shares", value, None, "units", period), "page": 17}


def test_v3_without_company_shares_only_warns_on_unverified_basis():
    r = C.v3_internal_consistency(snap([row(number_of_shares=150.0)]))
    assert not r.blocks
    assert (r.status, r.severity) == ("warn", "warn")
    assert "unverified" in r.message
    assert r.details["share_basis"]["FY2025"]["basis"] == "borsdata_unverified"
    assert r.details["share_basis"]["FY2025"]["gap"] == pytest.approx(0.5)


def test_v3_company_shares_explain_period_end_count():
    # Period-end count 150m, weighted average 100m: EPS 2.0 x 100m = profit 200m.
    s = snap([row(number_of_shares=150.0)],
             reference=ref(fact("earnings_per_share", 2.0), wavg(100_000_000)))
    r = C.v3_internal_consistency(s)
    assert r.status == "pass"
    sb = r.details["share_basis"]["FY2025"]
    assert sb["basis"] == "company" and sb["page"] == 17
    assert sb["company_weighted_shares"] == pytest.approx(100.0)
    assert sb["borsdata_vs_company_shares"] == pytest.approx(0.5)
    assert sb["gap"] == pytest.approx(0.0)


def test_v3_blocks_when_company_shares_still_disagree():
    # EPS 2.0 x 130m = 260m vs profit 200m: 30% off even on the company basis.
    s = snap([row()], reference=ref(fact("earnings_per_share", 2.0), wavg(130_000_000)))
    r = C.v3_internal_consistency(s)
    assert r.blocks
    assert "company weighted shares" in r.message
    assert r.details["share_basis"]["FY2025"]["gap"] == pytest.approx(0.3)


def test_v3_mixed_periods_block_and_mention_unverified():
    s = snap([row()], quarters=[row(period=2, number_of_shares=150.0)],
             reference=ref(fact("earnings_per_share", 2.0), wavg(130_000_000)))
    r = C.v3_internal_consistency(s)
    assert r.blocks
    assert r.details["unverified_share_basis"] == ["Q2-2025: EPS x shares = 300.0 vs profit 200.0"]
    assert "share basis unverified" in r.message


def test_v3_company_shares_on_tolerance_edge():
    ok = snap([row()], reference=ref(fact("earnings_per_share", 2.0), wavg(104_900_000)))
    bad = snap([row()], reference=ref(fact("earnings_per_share", 2.0), wavg(105_100_000)))
    assert C.v3_internal_consistency(ok).status == "pass"
    assert C.v3_internal_consistency(bad).blocks


def test_v3_flags_balance_sheet_identity():
    assert C.v3_internal_consistency(snap([row(total_liabilities_and_equity=4500.0)])).blocks


def test_v3_skips_when_nothing_to_check():
    r = C.v3_internal_consistency(snap([row(number_of_shares=0, total_assets=0)]))
    assert r.status == "skip"


# -- V4 --

def nd_ref(cash, debt, leases=None):
    facts = [fact("earnings_per_share", 2.0), fact("cash_and_equivalents", cash, unit="millions"),
             fact("interest_bearing_debt", debt, unit="millions")]
    if leases is not None:
        facts.append(fact("lease_liabilities", leases, unit="millions"))
    return ref(*facts)


def test_v4_passes_when_net_cash_matches():
    assert C.v4_net_debt_vs_reported(snap(reference=nd_ref(400, 0))).status == "pass"


def test_v4_flags_net_debt_when_company_has_net_cash():
    # Lundin Gold pattern from CLAUDE.md: Börsdata shows net debt, company has cash and no debt.
    r = C.v4_net_debt_vs_reported(snap([row(net_debt=379.5)], reference=nd_ref(574, 0)))
    assert r.blocks


def test_v4_accepts_leases_either_way():
    assert C.v4_net_debt_vs_reported(snap([row(net_debt=-380.0)], reference=nd_ref(400, 0, 20))).status == "pass"


def test_v4_converts_with_implied_fx():
    s = snap([row(net_debt=-4000.0)], reference=nd_ref(400, 0))
    assert C.v4_net_debt_vs_reported(s, {"FY2025": 10.0}).status == "pass"
    assert C.v4_net_debt_vs_reported(s).blocks


# -- V5 --

@pytest.mark.parametrize("kw", [{"revenues": -5.0}, {"total_assets": -1.0}, {"earnings_per_share": -2.0}])
def test_v5_flags_sign_problems(kw):
    assert C.v5_sign_flips(snap([row(**kw)])).blocks


# -- V6 --

def test_v6_flags_revenue_jump_and_unexplained_share_jump():
    q = [row(2025, 1, revenues=100.0), row(2025, 2, number_of_shares=100.0),
         row(2025, 3, number_of_shares=150.0), row(2026, 1, revenues=200.0, number_of_shares=150.0)]
    r = C.v6_large_jumps(snap(quarters=q))
    assert r.status == "warn" and len(r.details["jumps"]) == 2


def test_v6_share_jump_explained_by_split():
    q = [row(2025, 2, number_of_shares=100.0, report_end_date="2025-06-30"),
         row(2025, 3, number_of_shares=200.0, report_end_date="2025-09-30")]
    s = snap(quarters=q, splits=[{"date": "2025-08-01", "ratio": "2:1"}])
    assert C.v6_large_jumps(s).status == "pass"


# -- V7 --

def test_v7_flags_old_report_and_price():
    s = snap([row(2025, 5, report_end_date="2025-12-31")], prices=[{"date": "2026-10-01", "close": 1.0}])
    r = C.v7_staleness(s)
    assert r.status == "warn" and len(r.details["issues"]) == 2


def test_v7_flags_newer_report_in_calendar():
    q = [row(2026, 2, report_end_date="2026-06-30")]
    cal = [{"release_date": "2026-07-20"}, {"release_date": "2026-10-25"}]
    s = snap(quarters=q, calendar=cal, prices=[{"date": "2026-11-17", "close": 1.0}])
    assert "newer report" in C.v7_staleness(s).message


# -- V8, V9 --

def test_v8_flags_unmapped_kpis():
    r = C.v8_kpi_map_coverage(snap(kpi_ids_used={1, 2, 3}, kpi_ids_mapped={1, 2}))
    assert r.status == "warn" and r.details["missing"] == [3]


def test_v9_flags_unadjusted_split():
    prices = [{"date": "2025-07-31", "close": 100.0}, {"date": "2025-08-01", "close": 50.0}]
    s = snap(prices=prices, splits=[{"date": "2025-08-01", "ratio": "2:1"}])
    assert C.v9_split_adjustment(s).status == "warn"


def test_v9_passes_adjusted_series():
    prices = [{"date": "2025-07-31", "close": 50.0}, {"date": "2025-08-01", "close": 51.0}]
    s = snap(prices=prices, splits=[{"date": "2025-08-01", "ratio": "2:1"}])
    assert C.v9_split_adjustment(s).status == "pass"


# -- Phase 1 acceptance: made-up data with the errors found in Börsdata's, company-reported references --

@pytest.mark.parametrize("fixture, ticker, label", [
    ("hack_made_up.json", "HACK", "EUR"),
    ("lug_made_up.json", "LUG", "USD"),
])
def test_acceptance_currency_mislabel_is_caught(fixture, ticker, label):
    store = Store()
    ins_id, t, as_of = ingest_snapshot(store, FIX / fixture)
    assert t == ticker
    run = validate(store, ins_id, ticker, as_of, load_reference(ticker))
    results = run.raw
    by_id = {r.check_id: r for r in results}
    v1 = by_id["V1"]
    assert v1.blocks
    assert v1.details["candidate_currencies"] == ["SEK"]
    assert all(c["borsdata_label"] == label for c in v1.details["comparisons"])
    # Known MCP problem: balance-sheet fields are zero.
    assert by_id["V2"].blocks
    # Once converted back, Börsdata's net debt agrees with company cash.
    assert by_id["V4"].status == "pass"
    assert C.is_blocked(results)
    counts = dict(store.con.execute(
        "SELECT run_kind, count(*) FROM validation_results WHERE ticker = ? GROUP BY 1", [ticker]).fetchall())
    assert counts == {"raw": 9, "corrected": 10}


def test_acceptance_hacksaw_implied_rate_is_consistent():
    store = Store()
    ins_id, _, as_of = ingest_snapshot(store, FIX / "hack_made_up.json")
    rates = validate(store, ins_id, "HACK", as_of, load_reference("HACK")).raw[0].details["implied_rate_by_period"]
    assert rates["FY2025"] == pytest.approx(rates["Q4-2025"], rel=0.01)


def test_acceptance_hacksaw_v3_uses_company_weighted_shares():
    # Börsdata's period-end share count explains the old V3 failures for FY2025
    # and Q2/Q3/Q4-2025; FY2024 and Q4-2024 still disagree on the company basis.
    store = Store()
    ins_id, _, as_of = ingest_snapshot(store, FIX / "hack_made_up.json")
    v3 = validate(store, ins_id, "HACK", as_of, load_reference("HACK")).raw[2]
    sb = v3.details["share_basis"]
    for p in ("FY2025", "Q2-2025", "Q3-2025", "Q4-2025"):
        assert sb[p]["basis"] == "company" and abs(sb[p]["gap"]) <= C.EPS_PROFIT_TOL
    assert v3.blocks
    assert [f.split(":")[0] for f in v3.details["failures"]] == ["FY2024", "Q4-2024", "Q1-2025"]


def test_acceptance_hacksaw_corrected_run_clears_v1_and_v3():
    store = Store()
    ins_id, _, as_of = ingest_snapshot(store, FIX / "hack_made_up.json")
    run = validate(store, ins_id, "HACK", as_of)
    raw, corr = ({r.check_id: r for r in rs} for rs in (run.raw, run.corrected))
    assert raw["V1"].blocks and raw["V3"].blocks
    assert corr["V1"].status == "corrected" and not corr["V1"].blocks
    # FY2024 and Q4-2024 are corrected by overrides; Q1-2025 is downgraded to a warning by HACK-C4
    # (the company's own Q1-2025 figures disagree), so V3 warns and does not block.
    v3 = corr["V3"]
    assert (v3.status, v3.severity) == ("warn", "warn") and not v3.blocks
    assert [f.split(":")[0] for f in v3.details["downgraded"]] == ["Q1-2025"] and v3.details["failures"] == []
    assert v3.details["correction_ids"] == ["HACK-C2", "HACK-C3", "HACK-C4"]
    assert "downgraded to warning by HACK-C4" in v3.message
    assert corr["V1"].details["correction_ids"] == ["HACK-C1", "HACK-C2", "HACK-C3"]
    assert corr["VC"].status == "pass"
    # The MCP snapshot's zero balance sheet is not something a correction hides.
    assert corr["V2"].blocks and run.blocked


def test_v4_warns_on_debt_the_company_does_not_confirm():
    # Company gives cash 500 but no debt figure; Börsdata net debt +100 implies debt of 600.
    s = snap([row(net_debt=100.0)], reference=ref(fact("earnings_per_share", 2.0),
                                                  fact("cash_and_equivalents", 500, unit="millions")))
    r = C.v4_net_debt_vs_reported(s)
    assert (r.status, r.severity) == ("warn", "warn") and not r.blocks
    assert r.details["unverified_debt"][0]["implied_debt"] == pytest.approx(600.0)


def test_v4_no_warning_when_borsdata_net_debt_is_minus_cash():
    s = snap([row(net_debt=-500.0)], reference=ref(fact("earnings_per_share", 2.0),
                                                   fact("cash_and_equivalents", 500, unit="millions")))
    assert C.v4_net_debt_vs_reported(s).status == "skip"


def test_acceptance_lundin_gold_corrected_run_clears_v1():
    store = Store()
    ins_id, _, as_of = ingest_snapshot(store, FIX / "lug_made_up.json")
    run = validate(store, ins_id, "LUG", as_of)
    raw, corr = ({r.check_id: r for r in rs} for rs in (run.raw, run.corrected))
    assert raw["V1"].blocks and raw["V1"].details["candidate_currencies"] == ["SEK"]
    assert corr["V1"].status == "corrected" and corr["V1"].details["correction_ids"] == ["LUG-C1"]
    assert corr["V1"].details["implied_rate_by_period"]["FY2025"] == pytest.approx(9.23, abs=0.01)
    assert corr["VC"].status == "pass"
    # The MCP snapshot's zero balance sheet still blocks; no correction hides it.
    assert corr["V2"].blocks and run.blocked


def test_hacksaw_v3_company_shares_cover_every_quarter_but_q1_2024():
    store = Store()
    ins_id, _, as_of = ingest_snapshot(store, FIX / "hack_made_up.json")
    sb = validate(store, ins_id, "HACK", as_of).corrected[2].details["share_basis"]
    unverified = sorted(p for p, v in sb.items() if v["basis"] != "company")
    assert unverified in ([], ["Q1-2024"])  # Q1-2024: no company report states it
    ref = load_reference("HACK")
    periods = {f["period"] for f in ref["facts"] if f["name"] == "weighted_average_shares"}
    assert {"Q1-2025", "Q1-2026", "Q2-2026", "Q3-2026"} <= periods and "Q1-2024" not in periods


def test_v4_implied_debt_explained_by_printed_lease_parts():
    s = snap([row(net_debt=-442.0)], reference=ref(fact("earnings_per_share", 2.0),
              fact("cash_and_equivalents", 500, unit="millions"),
              fact("lease_liabilities_noncurrent", 30, unit="millions"),
              fact("lease_liabilities_current", 28, unit="millions")))
    assert C.v4_net_debt_vs_reported(s).status == "skip"   # implied debt 58 = leases 58: no warning


def test_v4_sums_printed_debt_parts():
    s = snap([row(net_debt=-50.0)], reference=ref(fact("earnings_per_share", 2.0),
              fact("cash_and_equivalents", 100, unit="millions"),
              fact("interest_bearing_debt_credit_institutions_noncurrent", 30, unit="millions"),
              fact("interest_bearing_debt_credit_institutions_current", 20, unit="millions")))
    r = C.v4_net_debt_vs_reported(s)
    assert r.status == "pass" and r.details["comparisons"][0]["company_ex_leases"] == pytest.approx(-50.0)


def test_v4_uses_printed_net_cash_first():
    s = snap([row(net_debt=-34.8)], reference=ref(fact("earnings_per_share", 2.0),
              fact("cash_and_equivalents", 43.6, unit="millions"), fact("interest_bearing_debt", 0, unit="millions"),
              fact("net_cash", 34.8, unit="millions")))
    r = C.v4_net_debt_vs_reported(s)
    assert r.status == "pass" and r.details["comparisons"][0]["company_printed"] == "net_cash"
