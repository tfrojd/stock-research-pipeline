"""P/E history on an invented company: constant EPS, then a doubling."""

import datetime as dt

from src.analysis.pe_history import pe_history

ENDS = {1: (3, 31), 2: (6, 30), 3: (9, 30), 4: (12, 31)}


def quarters(eps):
    out = []
    for i, e in enumerate(eps):
        y, q = 2022 + i // 4, i % 4 + 1
        end = dt.date(y, *ENDS[q])
        out.append({"year": y, "period": q, "earnings_per_share": e, "currency": "SEK", "report_end_date": end,
                    "report_date": end + dt.timedelta(days=30)})
    return out


def prices(n, close=100.0):
    return [{"date": dt.date(2022 + i // 12, i % 12 + 1, 28), "close": close} for i in range(n)]


AS_OF = dt.date(2025, 12, 28)


def test_next_year_looks_ahead_and_trailing_looks_back():
    h = pe_history(prices(48), quarters([1.0] * 8 + [2.0] * 8), "SEK", AS_OF)
    assert h["basis"] == "next_year" and h["current_trailing"] == 12.5
    assert (h["trailing"]["p75"], h["trailing"]["p25"]) == (25.0, 12.5)
    assert h["next_year"]["median"] < h["trailing"]["median"]
    assert (h["next_year"]["from"], h["trailing"]["from"], h["trailing"]["to"]) == ("2022-01", "2023-02", "2025-12")


def test_losses_gaps_and_other_currencies_are_left_out():
    h = pe_history(prices(48), quarters([-1.0] * 16), "SEK", AS_OF)
    assert h["basis"] is None and h["trailing"] is None and h["current_trailing"] is None
    assert pe_history(prices(48), quarters([1.0] * 16), "EUR", AS_OF)["basis"] is None
    qs = quarters([1.0] * 16)
    del qs[8]
    assert pe_history(prices(48), qs, "SEK", AS_OF)["trailing"]["months"] < pe_history(prices(48), quarters([1.0] * 16), "SEK", AS_OF)["trailing"]["months"]


def test_short_history_gives_no_anchor():
    assert pe_history(prices(48)[-6:], quarters([1.0] * 16), "SEK", AS_OF)["basis"] is None
