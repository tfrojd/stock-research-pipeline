"""A company's own P/E history, the anchor for the exit multiples in src/analysis/full_run.py.

One observation per month-end, from saved Börsdata prices and quarterly EPS after corrections:

- trailing: price / EPS of the last four quarters published by that day. It uses only what was known then.
- next_year: price / EPS of the four quarters after the last quarter ended by that day. It uses what the company went on
  to earn. This is the basis of the model's exit multiple: the price at the exit date over next year's EPS.

Months with EPS at or below zero have no meaningful P/E; they are left out and counted.
"""

from __future__ import annotations

import datetime as dt
import statistics

MIN_MONTHS = 12
MAX_YEARS = 10


def _summary(points: list[tuple[dt.date, float]], skipped: int) -> dict | None:
    if not points:
        return None
    values = [v for _, v in points]
    q = statistics.quantiles(values, n=4, method="inclusive") if len(values) > 1 else values * 3
    return {"p25": round(q[0], 1), "median": round(q[1], 1), "p75": round(q[2], 1), "months": len(values),
            "from": f"{points[0][0]:%Y-%m}", "to": f"{points[-1][0]:%Y-%m}",
            "months_left_out_for_losses": skipped}


def _consecutive(rows: list[dict]) -> bool:
    n = [r["year"] * 4 + r["period"] for r in rows]
    return len(rows) == 4 and n == list(range(n[0], n[0] + 4))


def month_ends(prices: list[dict], since: dt.date) -> list[dict]:
    last = {}
    for p in sorted(prices, key=lambda p: p["date"]):
        if p["close"] and p["date"] >= since:
            last[(p["date"].year, p["date"].month)] = p
    return list(last.values())


def pe_history(prices: list[dict], quarters: list[dict], currency: str, as_of: dt.date) -> dict:
    """`basis` names the anchor: next_year if it has at least MIN_MONTHS observations, else trailing, else None."""
    qs = sorted((q for q in quarters if q.get("earnings_per_share") is not None and q.get("currency") == currency
                 and q.get("report_end_date")), key=lambda q: (q["year"], q["period"]))
    prices = [p for p in prices if p["date"] <= as_of]
    points = month_ends(prices, dt.date(as_of.year - MAX_YEARS, as_of.month, 1))
    out: dict[str, list[tuple[dt.date, float]]] = {"trailing": [], "next_year": []}
    losses = {"trailing": 0, "next_year": 0}
    current = None
    for p in points:
        known = [q for q in qs if q.get("report_date") and q["report_date"] <= p["date"]][-4:]
        ahead = [q for q in qs if q["report_end_date"] > p["date"] and (not q.get("report_date") or q["report_date"] <= as_of)][:4]
        # The first quarter ahead must be the one running on that day, or the window has a gap.
        if ahead and (ahead[0]["report_end_date"] - p["date"]).days > 95:
            ahead = []
        for name, window in (("trailing", known), ("next_year", ahead)):
            if not _consecutive(window):
                continue
            eps = sum(q["earnings_per_share"] for q in window)
            if eps <= 0:
                losses[name] += 1
                continue
            out[name].append((p["date"], p["close"] / eps))
            if name == "trailing" and p is points[-1]:
                current = round(p["close"] / eps, 1)
    res = {n: _summary(v, losses[n]) for n, v in out.items()}
    basis = next((n for n in ("next_year", "trailing") if res[n] and res[n]["months"] >= MIN_MONTHS), None)
    return {"basis": basis, "current_trailing": current, **res}
