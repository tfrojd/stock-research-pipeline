import datetime as dt

import pytest

from src.screen import v1 as V

CFG = V.load_config()
CAPS = CFG["caps"]


def yr(year, rev=100.0, ebit=20.0, ni=15.0, fcf=15.0, eq=100.0, nd=0.0, ta=None, cash=0.0):
    return {"year": year, "period": 5, "revenues": rev, "operating_income": ebit, "profit_to_equity_holders": ni,
            "free_cash_flow": fcf, "total_equity": eq, "net_debt": nd, "total_assets": ta or 200.0 + year,
            "cash_and_equivalents": cash}


def five(**kw):
    return [yr(2021 + k, rev=100.0 * 1.1 ** k, **kw) for k in range(5)]


def r12row(ebit=25.0, fcf=20.0, nd=-10.0, shares=10.0):
    return {"year": 2026, "period": 3, "operating_income": ebit, "free_cash_flow": fcf, "net_debt": nd,
            "number_of_shares": shares, "revenues": 160.0}


def px(close=50.0, vol=100_000, n=260):
    return [{"d": (dt.date(2025, 9, 1) + dt.timedelta(days=k)).isoformat(), "c": close, "v": vol} for k in range(n)]


def inst(i, isin="SE0000000001", ticker=None, market=3, branch=10):
    return {"insId": i, "ticker": ticker or f"T{i}", "name": f"Co {i}", "marketId": market, "countryId": 1,
            "instrument": 0, "isin": isin, "branchId": branch}


# -- config ---------------------------------------------------------------------

def test_weights_sum_to_one_and_match_the_proposal():
    w = CFG["weights"]
    assert sum(w.values()) == pytest.approx(1.0)
    assert w["roic_median_5y"] + w["roic_min_5y"] + w["fcf_conversion_5y"] + w["f_score"] == pytest.approx(0.5)
    assert w["net_debt_to_ebit"] == 0.1 and w["ebit_ev_r12"] + w["fcf_yield_r12"] == pytest.approx(0.3)
    assert w["revenue_cagr_5y"] == 0.1
    assert not any("ebitda" in k for k in w)
    assert CFG["liquidity"]["min_adv_sek"] == 600_000 and CFG["liquidity"]["window_trading_days"] == 250


# -- factors -----------------------------------------------------------------------

def test_roic_is_ebit_over_capital_employed_cash_not_netted():
    # Capital employed = equity + interest-bearing debt = equity + net debt + cash.
    assert V.capital_employed(yr(2025, eq=80, nd=20, cash=30)) == pytest.approx(130)
    assert V.roic(yr(2025, ebit=26, eq=80, nd=20, cash=30)) == pytest.approx(0.2)
    # Net-cash company: equity 100, no debt, cash 90 -> net debt -90. The old
    # denominator (equity + net debt) was 10; capital employed stays 100.
    net_cash = yr(2025, ebit=20, eq=100, nd=-90, cash=90)
    assert V.roic(net_cash) == pytest.approx(0.2)
    assert V.roic(yr(2025, eq=-10, nd=0, cash=0)) is None          # capital employed <= 0
    assert V.roic({**yr(2025), "cash_and_equivalents": None}) is None
    med, mn = V.roic_stats([yr(2021 + k, ebit=e, eq=100) for k, e in enumerate((10, 20, 30, 40, 50))])
    assert (med, mn) == (pytest.approx(0.3), pytest.approx(0.1))
    assert V.roic_stats([yr(2025, ebit=20, eq=100)]) == (pytest.approx(0.2), pytest.approx(0.2))  # one year
    # Five years with only two usable (capital employed <= 0 in three): not enough.
    mixed = [yr(2021 + k, ebit=20, eq=(100 if k < 2 else -50)) for k in range(5)]
    assert V.roic_stats(mixed) == (None, None)
    assert V.roic_stats(mixed[:2]) == (pytest.approx(0.2), pytest.approx(0.2))


def test_fcf_conversion_capped_and_zero_without_profit():
    assert V.fcf_conversion(five(ni=10, fcf=8), 1.5) == pytest.approx(0.8)
    assert V.fcf_conversion(five(ni=10, fcf=30), 1.5) == 1.5
    assert V.fcf_conversion(five(ni=-5, fcf=10), 1.5) == 0.0


def test_net_debt_to_ebit_net_cash_is_best():
    assert V.net_debt_to_ebit(r12row(ebit=20, nd=60)) == pytest.approx(3.0)
    assert V.net_debt_to_ebit(r12row(ebit=20, nd=-60)) == 0.0
    assert V.net_debt_to_ebit(r12row(ebit=0)) is None


def test_revenue_cagr_capped_and_up_years_counted():
    g, ups = V.revenue_cagr(five(), -0.3, 0.3, 3)
    assert g == pytest.approx(0.10) and ups == 4
    g, _ = V.revenue_cagr([yr(2021, rev=100), yr(2025, rev=1000)], -0.3, 0.3, 3)
    assert g == 0.3
    _, ups = V.revenue_cagr([yr(2021 + k, rev=r) for k, r in enumerate((100, 90, 95, 80, 85))], -0.3, 0.3, 3)
    assert ups == 2


def test_liquidity_window_and_history():
    adv, n = V.average_daily_value(px(close=10, vol=1000, n=300), 250)
    assert (adv, n) == (10_000, 250)
    assert V.average_daily_value(px(n=150), 250)[1] == 150


def test_identical_years_detected():
    ys = five()
    ys[2] = {**ys[1], "year": ys[2]["year"]}
    assert V.identical_years(ys) == [2023]
    assert V.identical_years(five()) == []


# -- funnel and consistency gate ---------------------------------------------------

def run(instruments, years=None, r12=None, prices=None, kpis=None):
    ids = [i["insId"] for i in instruments]
    years = years if years is not None else {i: five() for i in ids}
    r12 = r12 if r12 is not None else {i: r12row() for i in ids}
    prices = prices if prices is not None else {i: px() for i in ids}
    kpis = kpis if kpis is not None else {"f_score": {i: 7.0 for i in ids}, "market_cap": {i: 500.0 for i in ids}}
    res = V.run_screen(instruments, prices, years, r12, kpis, CFG)
    return res, {c.ins_id: c for c in res["companies"]}


def test_funnel_exclusions_by_stage():
    ins = [inst(1), inst(2, isin="CA0000000001"), inst(3, ticker="XYZ SDB"), inst(4, branch=73), inst(5),
           inst(6), inst(7), inst(8), inst(9, market=7)]
    prices = {i: px() for i in range(1, 9)}
    prices[5] = px(vol=10)            # illiquid
    years = {i: five() for i in range(1, 9)}
    years[6] = []                     # no fiscal years at all
    r12 = {i: r12row() for i in range(1, 9)}
    r12[7] = r12row(ebit=-5)          # hard filter
    res, by = run(ins, years=years, r12=r12, prices=prices)
    assert res["counts"]["universe"] == 8   # index market excluded
    assert by[2].stage_out == "domicile" and by[3].stage_out == "domicile"
    assert by[4].stage_out == "financials"
    assert by[5].stage_out == "liquidity"
    assert by[6].stage_out == "consistency" and "0 fiscal years" in by[6].reason
    assert by[7].stage_out == "hard_filters"
    assert [c.ins_id for c in res["eligible"]] == [1, 8] or {c.ins_id for c in res["eligible"]} == {1, 8}
    c = res["counts"]
    assert (c["after_domicile"], c["after_financials"], c["after_liquidity"], c["after_consistency"],
            c["after_hard_filters"]) == (6, 5, 4, 3, 2)


def test_consistency_gate_kpi_cross_checks():
    ins = [inst(1), inst(2), inst(3), inst(4)]
    r12 = {1: r12row(ebit=-1), 2: r12row(ebit=0), 3: r12row(), 4: r12row()}
    kpis = {"f_score": {}, "roic": {1: 15.0}, "ev_ebit": {2: 8.0}, "market_cap": {3: 500.0, 4: 1000.0}}
    years = {i: five() for i in range(1, 5)}
    years[4][3] = {**years[4][2], "year": years[4][3]["year"]}  # identical years
    _, by = run(ins, r12=r12, kpis=kpis, years=years)
    assert "ROIC positive but r12 EBIT negative" in by[1].reason
    assert "EV/EBIT positive" in by[2].reason
    assert by[3].stage_out is None
    assert "identical figures" in by[4].reason


def test_market_cap_cross_check():
    ins = [inst(1), inst(2)]
    _, by = run(ins, kpis={"f_score": {}, "market_cap": {1: 500.0, 2: 900.0}})  # computed 50 x 10 = 500
    assert by[1].stage_out is None and "market cap" in by[2].reason


def test_hard_filter_cumulative_fcf():
    ins = [inst(1)]
    _, by = run(ins, years={1: five(fcf=-1)})
    assert by[1].stage_out == "hard_filters" and "FCF" in by[1].reason


def test_scores_ranks_and_growth_zero_rule():
    ins = [inst(i) for i in range(1, 11)]
    years = {i: [yr(2021 + k, rev=100 + i * k, ebit=10 + i, eq=100) for k in range(5)] for i in range(1, 11)}
    years[10] = [yr(2021 + k, rev=r, ebit=20, eq=100) for k, r in enumerate((100, 90, 95, 80, 85))]
    res, by = run(ins, years=years)
    scores = [c.score for c in res["eligible"]]
    assert scores == sorted(scores, reverse=True)
    assert by[10].ranks["revenue_cagr_5y"] == 0.0
    top = res["eligible"][0]
    assert top.score == pytest.approx(sum(CFG["weights"][f] * top.ranks[f] for f in CFG["weights"]))
    assert res["counts"]["decile"] == 1
    assert len(res["pilot"]) == 10 and res["pilot"] == res["eligible"][:30]   # pilot = top 30 by score


# -- short history (owner, 2026-11-25: minimum 1 fiscal year) -------------------------

def test_min_history_is_one_fiscal_year_in_config():
    assert CFG["consistency"]["min_fiscal_years"] == 1 and CFG["consistency"]["factor_years"] == 5


def test_short_history_company_is_eligible_and_flagged():
    ins = [inst(1), inst(2)]
    years = {1: five(), 2: five()[-2:]}
    res, by = run(ins, years=years)
    assert by[2].stage_out is None and by[2].factors["fiscal_years"] == 2
    assert "short_history: 2 fiscal years" in by[2].flags and not by[1].flags


def test_multi_year_factors_use_available_years():
    ins = [inst(1)]
    ys = [yr(2024, ebit=10, eq=100, ni=10, fcf=5), yr(2025, ebit=30, eq=100, ni=10, fcf=25)]
    _, by = run(ins, years={1: ys})
    f = by[1].factors
    assert f["roic_median_5y"] == pytest.approx(0.2) and f["roic_min_5y"] == pytest.approx(0.1)
    assert f["fcf_conversion_5y"] == pytest.approx(1.5)           # 30 / 20 capped
    assert f["fcf_5y_sum"] == pytest.approx(30)


def test_cumulative_fcf_hard_filter_uses_available_years():
    _, by = run([inst(1)], years={1: [yr(2025, fcf=-3)]})
    assert by[1].stage_out == "hard_filters" and "FCF" in by[1].reason


def test_one_year_gets_neutral_growth_rank():
    ins = [inst(1), inst(2), inst(3)]
    years = {1: [yr(2025)], 2: five(), 3: five()}
    res, by = run(ins, years=years)
    assert "short_history: 1 fiscal year" in by[1].flags
    assert by[1].ranks["revenue_cagr_5y"] == 0.5
    assert by[1].factors["revenue_cagr_5y"] is None


def test_up_year_rule_scales_with_available_years():
    assert [V.required_up_years(n, 0.75) for n in (2, 3, 4, 5)] == [1, 2, 3, 3]
    ins = [inst(1), inst(2), inst(3)]
    years = {1: [yr(2024, rev=100), yr(2025, rev=90)],             # 0 of 1 up: growth rank 0
             2: [yr(2023, rev=100), yr(2024, rev=110), yr(2025, rev=105)],  # 1 of 2 up (< 2): 0
             3: [yr(2023, rev=100), yr(2024, rev=110), yr(2025, rev=120)]}  # 2 of 2: ranked
    _, by = run(ins, years=years)
    assert by[1].ranks["revenue_cagr_5y"] == 0.0 and by[2].ranks["revenue_cagr_5y"] == 0.0
    assert by[3].ranks["revenue_cagr_5y"] == 1.0


def test_identical_years_checked_with_two_or_more_years():
    _, by = run([inst(1), inst(2)], years={1: [yr(2024), yr(2025, ta=200.0 + 2024)], 2: [yr(2025)]})
    assert "identical figures" in by[1].reason and by[2].stage_out is None


# -- approved 2026-11-25: real estate, overrides, pilot = top 30 ------------------------

def test_real_estate_excluded_by_flag():
    assert CFG["financials"]["exclude_real_estate"] is True
    _, by = run([inst(1, branch=75), inst(2, branch=76), inst(3)])
    assert by[1].stage_out == by[2].stage_out == "financials" and by[3].stage_out is None


def test_domicile_overrides():
    ins = [inst(1, isin="CH0000000001"), inst(2)]
    ov = {"include": [{"ticker": "T1", "reason": "Swedish domicile per annual report", "source": "x"}],
          "exclude": [{"ins_id": 2, "reason": "foreign domicile", "source": "y"}]}
    res = V.run_screen(ins, {1: px(), 2: px()}, {1: five(), 2: five()}, {1: r12row(), 2: r12row()},
                       {"f_score": {}, "market_cap": {1: 500.0, 2: 500.0}}, CFG, overrides=ov)
    by = {c.ins_id: c for c in res["companies"]}
    assert by[1].stage_out is None and any("override include" in f for f in by[1].flags)
    assert by[2].stage_out == "domicile" and "override exclude" in by[2].reason


def test_committed_overrides_file_has_no_unverified_entries():
    ov = V.load_overrides(CFG)
    assert ov == {"include": [], "exclude": []}      # Fenix Outdoor and Kambi are candidates only
    import yaml
    raw = yaml.safe_load((V.CONFIG.parent / CFG["domicile"]["overrides_file"]).read_text())
    assert {c["ticker"] for c in raw["candidates"]} == {"FOI B", "KAMBI"}
    assert all(c["source"].startswith("https://") and c["status"] == "not included" for c in raw["candidates"])


def test_override_without_source_is_rejected(tmp_path, monkeypatch):
    (tmp_path / "o.yaml").write_text("include:\n  - {ticker: X, reason: r}\nexclude: []\n")
    monkeypatch.setattr(V, "CONFIG", tmp_path / "screen_v1.yaml")
    with pytest.raises(ValueError, match="reason and source"):
        V.load_overrides({"domicile": {"overrides_file": "o.yaml"}})


# -- v1.1: looser cash-flow filter (2026-12-07) -------------------------------------------

def test_v1_1_changes_only_the_cash_flow_filter():
    new = V.load_config(V.CONFIG.with_name("screen_v1_1.yaml"))
    assert {k for k in CFG if new[k] != CFG[k]} == {"version", "hard_filters"} and set(new) == set(CFG)
    assert new["liquidity"]["min_adv_sek"] == 600_000 and new["hard_filters"]["r12_ebit_positive"] is True


def test_v1_1_passes_negative_cumulative_fcf_with_half_the_years_positive():
    new = V.load_config(V.CONFIG.with_name("screen_v1_1.yaml"))
    fcf = {1: (5, 5, 5, -50, -1), 2: (5, 5, -50, -1, -1), 3: (5, 5, 5, 5, 5)}     # 3 of 5, 2 of 5, sum > 0
    years = {i: [yr(2021 + k, rev=100 + k, fcf=x) for k, x in enumerate(v)] for i, v in fcf.items()}
    years[4] = [yr(2024, fcf=-9), yr(2025, fcf=3)]                                  # 1 of 2 is half
    ids = (1, 2, 3, 4)
    args = ([inst(i) for i in ids], {i: px() for i in ids}, years, {i: r12row() for i in ids},
            {"f_score": {}, "market_cap": {i: 500.0 for i in ids}})
    old, res = (V.run_screen(*args, c, overrides={"include": [], "exclude": []}) for c in (CFG, new))
    assert [c.ins_id for c in old["companies"] if c.stage_out is None] == [3]
    by = {c.ins_id: c for c in res["companies"]}
    assert [i for i in ids if by[i].stage_out is None] == [1, 3, 4] and "FCF" in by[2].reason
    assert any("3 of 5 years" in f for f in by[1].flags) and not by[3].flags
