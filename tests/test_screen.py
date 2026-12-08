import datetime as dt
import math

import pytest

from src.pipeline.stages import StageLogger, cost_usd
from src.screen import screen as S
from src.screen.gate import run_gate  # noqa: F401  (import check)
from src.ingest.store import Store
from src.ingest.universe import select_universe

CFG = S.load_config()


def inst(i, market=3, country=1, kind=0, ticker=None):
    return {"insId": i, "ticker": ticker or f"T{i}", "name": f"Co {i}", "marketId": market, "countryId": country,
            "instrument": kind, "stockPriceCurrency": "SEK"}


def px(close=10.0, vol=1000, days=70):
    return [{"d": (dt.date(2026, 8, 1) + dt.timedelta(days=k)).isoformat(), "c": close, "v": vol} for k in range(days)]


def test_config_is_marked_provisional_and_has_decile():
    assert CFG["version"].endswith("provisional")
    assert CFG["top_fraction"] == 0.10 and CFG["pilot_size"] == 30
    assert {c["kind"] for c in CFG["components"]} == {"quality", "valuation"}
    assert not any("ebitda" in c["name"] for c in CFG["components"])  # never EBITDA-based


def test_select_universe_swedish_shares_excluding_index():
    rows = [inst(1), inst(2, market=7), inst(3, country=2), inst(4, kind=3)]
    assert [r["insId"] for r in select_universe(rows, CFG)] == [1]


def test_average_daily_value_uses_last_window():
    prices = px(10, 100, 10) + [{"d": "2026-12-01", "c": 20.0, "v": 100}]
    assert S.average_daily_value(prices, 2) == pytest.approx((10 * 100 + 20 * 100) / 2)
    assert S.average_daily_value([], 60) is None


def test_percentile_ranks_ties_and_direction():
    pr = S.percentile_ranks({1: 1.0, 2: 2.0, 3: 2.0, 4: 3.0}, higher_is_better=True)
    assert pr[4] == 1.0 and pr[1] == 0.0 and pr[2] == pr[3] == pytest.approx(0.5)
    lo = S.percentile_ranks({1: 1.0, 2: 3.0}, higher_is_better=False)
    assert lo[1] == 1.0 and lo[2] == 0.0
    assert S.percentile_ranks({9: 5.0}, True) == {9: 1.0}


def _kpis(n):
    # Instrument i: f_score i % 10, roic i, ebit_ev n - i (conflicting factors).
    return {"f_score": {i: float(i % 10) for i in range(1, n + 1)},
            "roic": {i: float(i) for i in range(1, n + 1)},
            "ebit_ev": {i: float(n - i) for i in range(1, n + 1)}}


def test_run_screen_scores_ranks_and_decile():
    n = 40
    uni = [inst(i) for i in range(1, n + 1)]
    res = S.run_screen(uni, _kpis(n), {i: px() for i in range(1, n + 1)}, CFG)
    assert len(res.eligible) == n and not res.excluded
    assert len(res.decile) == math.ceil(0.1 * n) == 4
    scores = [r.score for r in res.eligible]
    assert scores == sorted(scores, reverse=True) and [r.rank for r in res.eligible] == list(range(1, n + 1))
    top = res.eligible[0]
    assert top.score == pytest.approx(sum(top.ranks.values()) / 3)
    assert all(0 <= v <= 1 for r in res.eligible for v in r.ranks.values())


def test_run_screen_exclusions_are_explained():
    uni = [inst(1), inst(2), inst(3)]
    k = _kpis(3)
    k["roic"].pop(2)
    res = S.run_screen(uni, k, {1: px(), 2: px()}, CFG)
    assert res.excluded == {2: "missing roic", 3: "no trading in the liquidity window"}
    assert [r.ins_id for r in res.eligible] == [1]


def test_min_adv_floor_applies_when_set():
    cfg = {**CFG, "liquidity": {**CFG["liquidity"], "min_adv": 50_000}}
    res = S.run_screen([inst(1), inst(2)], _kpis(2), {1: px(10, 1000), 2: px(10, 10)}, cfg)
    assert 2 in res.excluded and "below" in res.excluded[2]


def test_pilot_is_capped_at_pilot_size():
    n = 400
    res = S.run_screen([inst(i) for i in range(1, n + 1)], _kpis(n), {i: px() for i in range(1, n + 1)}, CFG)
    assert len(res.decile) == 40 and len(res.pilot) == 30 and res.pilot == res.decile[:30]


def test_screen_is_deterministic():
    n = 25
    args = ([inst(i) for i in range(1, n + 1)], _kpis(n), {i: px() for i in range(1, n + 1)}, CFG)
    a, b = S.run_screen(*args), S.run_screen(*args)
    assert [(r.ins_id, r.score) for r in a.eligible] == [(r.ins_id, r.score) for r in b.eligible]


def test_committed_shortlist_has_no_borsdata_values(tmp_path):
    n = 30
    res = S.run_screen([inst(i) for i in range(1, n + 1)], _kpis(n), {i: px() for i in range(1, n + 1)}, CFG)
    csv_path = tmp_path / "docs" / "shortlist.csv"
    S.write_outputs(res, tmp_path / "data" / "screen", csv_path, dt.date(2026, 11, 24))
    header = csv_path.read_text().splitlines()[0]
    assert header == "rank,ins_id,ticker,name,market_id,in_pilot"
    assert (tmp_path / "data" / "screen" / "screen_full.json").exists()


# -- stage logger ---------------------------------------------------------------

class FakeClient:
    calls = 0


def test_stage_logger_records_duration_calls_and_errors():
    t = iter([0.0, 2.5, 10.0, 11.0])
    store = Store()
    log = StageLogger(store, "run1", clock=lambda: next(t), now=lambda: dt.datetime(2026, 11, 24, 12))
    c = FakeClient()
    with log.stage("screen", client=c):
        c.calls += 7
    with pytest.raises(ValueError):
        with log.stage("triage", ticker="X"):
            raise ValueError("boom")
    rows = store.con.execute("SELECT stage, duration_s, borsdata_calls, status FROM stage_runs ORDER BY stage").fetchall()
    assert rows == [("screen", 2.5, 7, "ok"), ("triage", 1.0, 0, "error")]
    s = log.summary()
    assert s["screen"]["borsdata_calls"] == 7 and s["triage"]["errors"] == 1


def test_cost_needs_a_known_price():
    assert cost_usd("m", 1_000_000, 500_000, {"m": (1.0, 5.0)}) == pytest.approx(3.5)
    assert cost_usd(None, 10, 10) is None
    with pytest.raises(KeyError):
        cost_usd("unpriced-model", 10, 10)
