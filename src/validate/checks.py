"""Data-quality checks that run before any screening or AI step.

Each check returns a CheckResult. A failed check with severity "block" marks
the company as blocked. Thresholds are starting values to tune in the pilot.

Börsdata conventions assumed: money amounts in millions of `currency`,
per-share amounts in units, share counts in millions.
"""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass, field
from typing import Any, Literal

Status = Literal["pass", "fail", "warn", "skip", "corrected"]
Severity = Literal["block", "warn"]

# Plausible ranges for "units of X per 1 unit of Y". These are wide sanity
# bands, not exchange rates: they only decide whether a ratio between
# Börsdata's value and the company's value looks like a currency conversion.
FX_BANDS: dict[tuple[str, str], tuple[float, float]] = {
    ("SEK", "EUR"): (9.5, 12.5),
    ("SEK", "USD"): (8.0, 11.5),
    ("SEK", "NOK"): (0.85, 1.15),
    ("SEK", "DKK"): (1.3, 1.65),
    ("NOK", "EUR"): (10.0, 12.5),
    ("NOK", "USD"): (8.5, 11.5),
    ("DKK", "EUR"): (7.40, 7.50),
    ("EUR", "USD"): (0.80, 1.00),
    ("USD", "EUR"): (1.00, 1.25),
    ("SEK", "CAD"): (6.0, 8.5),
}

MATCH_TOL = 0.02          # V1: within 2% counts as the same number
FX_AGREE_TOL = 0.02       # V1: implied rates from different items must agree
NET_DEBT_TOL = 0.10       # V4
UNVERIFIED_DEBT_TOL = 0.05  # V4: implied debt above 5% of company cash, with no company debt figure
EPS_PROFIT_TOL = 0.05     # V3
BS_IDENTITY_TOL = 0.01    # V3
JUMP_LIMITS = {"number_of_shares": 0.20, "revenues": 0.50}  # V6
REPORT_STALE_DAYS = 135   # V7: a quarter plus the 45-day filing window plus slack
PRICE_STALE_DAYS = 5      # V7: calendar days, about 3 trading days

UNIT_TO_MILLIONS = {"units": 1e-6, "thousands": 1e-3, "millions": 1.0, "billions": 1e3}
PER_SHARE = {"earnings_per_share", "dividend"}
BS_FIELDS = ["total_assets", "total_equity", "cash_and_equivalents", "number_of_shares"]
REQUIRED_FIELDS = ["revenues", *BS_FIELDS]


@dataclass
class CheckResult:
    check_id: str
    name: str
    severity: Severity
    status: Status
    message: str
    details: dict[str, Any] = field(default_factory=dict)

    @property
    def blocks(self) -> bool:
        return self.status == "fail" and self.severity == "block"


@dataclass
class Snapshot:
    ticker: str
    ins_id: int
    as_of: dt.date
    year_reports: list[dict]
    quarter_reports: list[dict] = field(default_factory=list)
    prices: list[dict] = field(default_factory=list)
    splits: list[dict] = field(default_factory=list)
    calendar: list[dict] = field(default_factory=list)
    kpi_ids_used: set[int] = field(default_factory=set)
    kpi_ids_mapped: set[int] = field(default_factory=set)
    reference: dict | None = None
    listing_currency: str | None = None


# -- helpers -----------------------------------------------------------------

def _period_key(period: str) -> tuple[str, int, int]:
    m = re.fullmatch(r"FY(\d{4})", period)
    if m:
        return "year", int(m.group(1)), 5
    m = re.fullmatch(r"Q([1-4])-(\d{4})", period)
    if m:
        return "quarter", int(m.group(2)), int(m.group(1))
    raise ValueError(f"unknown period label {period!r}")


def _find(snap: Snapshot, period: str) -> dict | None:
    kind, year, p = _period_key(period)
    rows = snap.year_reports if kind == "year" else snap.quarter_reports
    for r in rows:
        if r["year"] == year and (kind == "year" or r["period"] == p):
            return r
    return None


def _ref_in_borsdata_units(fact: dict) -> float:
    if fact["name"] in PER_SHARE:
        return float(fact["value"])
    return float(fact["value"]) * UNIT_TO_MILLIONS[fact["unit"]]


def _ref_facts(snap: Snapshot, name: str) -> list[dict]:
    if not snap.reference:
        return []
    return [f for f in snap.reference.get("facts", []) if f["name"] == name and f.get("value") is not None]


def _ref_value(snap: Snapshot, name: str, period: str) -> dict | None:
    for f in _ref_facts(snap, name):
        if f.get("period") == period:
            return f
    return None


def _latest(rows: list[dict]) -> dict | None:
    return max(rows, key=lambda r: (r["year"], r["period"])) if rows else None


def _is_zero(v: Any) -> bool:
    return v is None or v == 0


# -- V1 ------------------------------------------------------------------------

def v1_currency_vs_company_eps(snap: Snapshot) -> CheckResult:
    """Compare Börsdata EPS and profit with the company's own figures.

    Each comparison is judged on its label:
    - label equals the company currency: the ratio must be about 1;
    - label differs: the ratio must fall inside the FX band for
      (label, company currency), i.e. a genuine conversion (SEK label,
      EUR company, ratio about 10.8 passes and records the implied rate).
    Within a period, EPS and profit must imply the same rate; if not, the
    EPS share-count basis differs. A ratio far from 1 under the company's own
    currency label is the Hacksaw / Lundin Gold mislabel and fails.
    """
    cid, name = "V1", "Currency vs company-reported EPS"
    comparisons = []
    for fname in ("earnings_per_share", "profit_to_equity_holders"):
        for fact in _ref_facts(snap, fname):
            row = _find(snap, fact["period"])
            if row is None or _is_zero(row.get(fname)):
                continue
            ref = _ref_in_borsdata_units(fact)
            label, ccy = row.get("currency"), fact["currency"]
            ratio = row[fname] / ref
            if label == ccy:
                kind, ok = "same", abs(ratio - 1) <= MATCH_TOL
            else:
                band = FX_BANDS.get((label, ccy))
                kind, ok = "converted", bool(band and band[0] <= ratio <= band[1])
            comparisons.append({
                "field": fname, "period": fact["period"], "borsdata": row[fname],
                "borsdata_label": label, "company": ref, "company_currency": ccy,
                "ratio": ratio, "kind": kind, "ok": ok,
            })
    if not comparisons:
        return CheckResult(cid, name, "block", "fail",
                           "No company-reported EPS or profit to compare with; add reference facts",
                           {"needs": "companies/<ticker>/reference.yaml"})

    # Implied rate per period. Profit is preferred: EPS also depends on which
    # share count was used, and Börsdata may restate history on today's count.
    by_period: dict[str, dict[str, float]] = {}
    for c in comparisons:
        by_period.setdefault(c["period"], {})[c["field"]] = c["ratio"]
    implied = {p: v.get("profit_to_equity_holders", v.get("earnings_per_share")) for p, v in by_period.items()}
    share_basis_differs = sorted(
        p for p, v in by_period.items()
        if len(v) == 2 and abs(v["earnings_per_share"] / v["profit_to_equity_holders"] - 1) > FX_AGREE_TOL
    )
    bad = [c for c in comparisons if not c["ok"]]
    converted = sorted({c["period"] for c in comparisons if c["kind"] == "converted"})
    rates = lambda ps: ", ".join(f"{p} {implied[p]:.2f}" for p in sorted(ps))  # noqa: E731

    if not bad and not share_basis_differs:
        if converted:
            c0 = next(c for c in comparisons if c["kind"] == "converted")
            pair = f"{c0['borsdata_label']} per {c0['company_currency']}"
            return CheckResult(cid, name, "block", "pass",
                               f"{len(comparisons)} values agree with the company; {c0['borsdata_label']} "
                               f"values are a consistent conversion, implied {pair}: {rates(converted)}",
                               {"comparisons": comparisons,
                                "implied_rate_by_period": {p: implied[p] for p in converted},
                                "candidate_currencies": [], "eps_share_basis_differs": [],
                                "rates_valid": True})
        return CheckResult(cid, name, "block", "pass",
                           f"{len(comparisons)} values match the company within {MATCH_TOL:.0%}",
                           {"comparisons": comparisons})
    if not bad:
        msg = "; ".join(
            f"{p}: EPS implies {by_period[p]['earnings_per_share']:.2f} but profit "
            f"{by_period[p]['profit_to_equity_holders']:.2f}" for p in share_basis_differs)
        return CheckResult(cid, name, "block", "fail", f"EPS share-count basis differs from profit: {msg}",
                           {"comparisons": comparisons, "implied_rate_by_period": implied,
                            "candidate_currencies": [], "eps_share_basis_differs": share_basis_differs,
                            "rates_valid": True})
    if all(abs(c["ratio"] - 1) <= MATCH_TOL for c in bad):
        return CheckResult(cid, name, "block", "fail",
                           "Values match the company but the currency label differs",
                           {"comparisons": bad})

    ref_ccy = bad[0]["company_currency"]
    profit_bad = [c["ratio"] for c in bad if c["field"] == "profit_to_equity_holders"]
    ratios = profit_bad or [c["ratio"] for c in bad]
    candidates = [x for (x, y), (lo, hi) in FX_BANDS.items()
                  if y == ref_ccy and all(lo <= r <= hi for r in ratios)]
    # Several currencies can fit one band (SEK and NOK per USD overlap); the
    # currency the stock trades in is the most likely explanation.
    if snap.listing_currency in candidates:
        candidates = [snap.listing_currency]
    details = {"comparisons": comparisons, "implied_rate_by_period": implied,
               "candidate_currencies": candidates, "eps_share_basis_differs": share_basis_differs}
    label = bad[0]["borsdata_label"]
    if candidates:
        msg = (f"Börsdata values labelled {label} look like {'/'.join(candidates)}; "
               f"implied {'/'.join(candidates)} per {ref_ccy}: {rates(implied)}")
        if share_basis_differs:
            msg += f". EPS share-count basis also differs for {', '.join(share_basis_differs)}"
    else:
        msg = (f"Börsdata values differ from company {ref_ccy} figures by ratios "
               f"{min(ratios):.2f}-{max(ratios):.2f}, not explained by a known currency")
    return CheckResult(cid, name, "block", "fail", msg, details)


def implied_fx(v1: CheckResult) -> dict[str, float]:
    """Börsdata-per-company conversion factor per period, from a V1 result:
    either a detected mislabel or a correct conversion."""
    rates = v1.details.get("implied_rate_by_period") or {}
    if not (v1.details.get("rates_valid") or v1.details.get("candidate_currencies")):
        return {}
    return dict(rates)


# -- V2 ------------------------------------------------------------------------

def v2_zero_or_missing(snap: Snapshot) -> CheckResult:
    cid, name = "V2", "Zero or missing fields"
    problems = {}
    for label, rows in (("year", snap.year_reports), ("quarter", snap.quarter_reports)):
        row = _latest(rows)
        if row is None:
            continue
        missing = [f for f in REQUIRED_FIELDS if _is_zero(row.get(f))]
        if missing:
            problems[f"{label} {row['year']}-{row['period']}"] = missing
    if not snap.year_reports:
        problems["year"] = ["no yearly reports"]
    if not problems:
        return CheckResult(cid, name, "block", "pass", "Required fields are present and non-zero")
    fallback = sorted({f for fs in problems.values() for f in fs if _ref_facts(snap, f)})
    msg = "Zero or missing: " + "; ".join(f"{k}: {', '.join(v)}" for k, v in problems.items())
    if fallback:
        msg += f". Company figures available for: {', '.join(fallback)}"
    return CheckResult(cid, name, "block", "fail", msg, {"problems": problems, "fallback_from_reference": fallback})


# -- V3 ------------------------------------------------------------------------

def v3_internal_consistency(snap: Snapshot) -> CheckResult:
    """EPS x shares vs profit, and assets vs liabilities + equity.

    Börsdata's `number_of_shares` is a period-end count, while EPS divides by
    the weighted average, so the Börsdata-only identity fails whenever the
    share count moved during the period. Where the company reports a weighted
    average (`weighted_average_shares` in reference.yaml), the check is
    Börsdata EPS x company shares vs Börsdata profit, which needs no currency
    conversion and blocks if it disagrees. Without a company count the
    Börsdata-only identity still runs, but only warns: its share basis is
    unverified. The balance-sheet identity always blocks.
    """
    cid, name = "V3", "Internal consistency"
    blocking, unverified, checked = [], [], 0
    share_basis: dict[str, dict[str, Any]] = {}
    rows = [("year", r) for r in snap.year_reports] + [("quarter", r) for r in snap.quarter_reports]
    for kind, row in rows:
        label = f"FY{row['year']}" if kind == "year" else f"Q{row['period']}-{row['year']}"
        eps, sh, pte = row.get("earnings_per_share"), row.get("number_of_shares"), row.get("profit_to_equity_holders")
        if not _is_zero(eps) and not _is_zero(pte):
            company = _ref_value(snap, "weighted_average_shares", label)
            if company is not None:
                checked += 1
                w = _ref_in_borsdata_units(company)
                gap = eps * w / pte - 1
                share_basis[label] = {
                    "basis": "company", "company_weighted_shares": w, "source_id": company.get("source_id"),
                    "page": company.get("page"), "borsdata_shares": sh,
                    "borsdata_vs_company_shares": (sh / w - 1) if not _is_zero(sh) else None,
                    "eps_x_company_shares": eps * w, "profit": pte, "gap": gap,
                }
                if abs(gap) > EPS_PROFIT_TOL:
                    blocking.append(f"{label}: EPS x company weighted shares = {eps * w:.1f} vs profit {pte:.1f}")
            elif not _is_zero(sh):
                checked += 1
                gap = eps * sh / pte - 1
                share_basis[label] = {"basis": "borsdata_unverified", "borsdata_shares": sh,
                                      "eps_x_shares": eps * sh, "profit": pte, "gap": gap}
                if abs(gap) > EPS_PROFIT_TOL:
                    unverified.append(f"{label}: EPS x shares = {eps * sh:.1f} vs profit {pte:.1f}")
        ta, tle = row.get("total_assets"), row.get("total_liabilities_and_equity")
        if not _is_zero(ta) and not _is_zero(tle):
            checked += 1
            if abs(ta - tle) > BS_IDENTITY_TOL * abs(ta):
                blocking.append(f"{label}: total assets {ta:.1f} vs liabilities + equity {tle:.1f}")
    details = {"failures": blocking, "unverified_share_basis": unverified, "share_basis": share_basis}
    if checked == 0:
        return CheckResult(cid, name, "block", "skip",
                           "Nothing to check: share count and balance sheet are zero (see V2)")
    note = (f"; {len(unverified)} more period(s) disagree on Börsdata's own share count "
            f"(share basis unverified, add company weighted shares)") if unverified else ""
    if blocking:
        return CheckResult(cid, name, "block", "fail", "; ".join(blocking[:5]) + note, details)
    if unverified:
        return CheckResult(cid, name, "warn", "warn",
                           "Share basis unverified (no company weighted-average shares): "
                           + "; ".join(unverified[:5]), details)
    n_company = sum(1 for v in share_basis.values() if v["basis"] == "company")
    return CheckResult(cid, name, "block", "pass",
                       f"{checked} identities hold ({n_company} on company weighted-average shares)", details)


# -- V4 ------------------------------------------------------------------------

def _ref_facts_prefix(snap: Snapshot, prefix: str) -> list[dict]:
    if not snap.reference:
        return []
    return [f for f in snap.reference.get("facts", []) if f["name"].startswith(prefix) and f.get("value") is not None]


def _lease_total(snap: Snapshot, period: str) -> float | None:
    """Lease liabilities in Börsdata units: a single fact, or current +
    non-current parts as printed (summed here, in code)."""
    one = _ref_value(snap, "lease_liabilities", period)
    if one:
        return _ref_in_borsdata_units(one)
    parts = [_ref_value(snap, f"lease_liabilities_{k}", period) for k in ("noncurrent", "current")]
    if any(p is None for p in parts):
        return None
    return sum(_ref_in_borsdata_units({**p, "name": "lease_liabilities"}) for p in parts)


def v4_net_debt_vs_reported(snap: Snapshot, fx: dict[str, float] | None = None) -> CheckResult:
    """Börsdata net debt vs (company debt + leases - cash).

    If V1 found a currency mislabel, Börsdata's figure is converted back with
    the implied rate first, so this check tests the number, not the label.

    Where the company gives cash but no debt figure, the debt Börsdata implies
    (net debt + cash) cannot be verified: if it exceeds UNVERIFIED_DEBT_TOL of
    cash, the check warns (the Lundin Gold case).
    """
    cid, name = "V4", "Net debt vs reported cash and debt"
    fx = fx or {}
    results, unverified = [], []
    # A net debt or net cash figure the company prints itself takes precedence
    # over cash minus debt for that period (definitions differ between companies).
    printed: set[str] = set()
    for f in [*_ref_facts(snap, "net_debt"), *_ref_facts(snap, "net_cash")]:
        row = _find(snap, f["period"])
        if row is None or row.get("net_debt") is None:
            continue
        ref = _ref_in_borsdata_units({**f, "name": "net_debt"}) * (-1 if f["name"] == "net_cash" else 1)
        bd = row["net_debt"] / fx.get(f["period"], 1.0)
        ok = abs(bd - ref) <= NET_DEBT_TOL * max(abs(bd), abs(ref), 1e-9)
        results.append({"period": f["period"], "borsdata": row["net_debt"], "fx_applied": fx.get(f["period"], 1.0),
                        "borsdata_converted": bd, "company_ex_leases": ref, "company_incl_leases": ref,
                        "company_printed": f["name"], "ok": ok})
        printed.add(f["period"])
    for cash in _ref_facts(snap, "cash_and_equivalents"):
        period = cash["period"]
        if period in printed:
            continue
        debt = _ref_value(snap, "interest_bearing_debt", period)
        if debt is None:
            parts = [f for f in _ref_facts_prefix(snap, "interest_bearing_debt_") if f.get("period") == period]
            if parts:   # printed in parts (e.g. long- and short-term): summed here, in code
                debt = {**parts[0], "name": "interest_bearing_debt",
                        "value": sum(float(f["value"]) for f in parts), "unit": parts[0]["unit"]}
                if any(f["unit"] != parts[0]["unit"] for f in parts):
                    debt = None
        row = _find(snap, period)
        if row is None or row.get("net_debt") is None:
            continue
        if debt is None:
            rate = fx.get(period, 1.0)
            c = _ref_in_borsdata_units(cash)
            implied = row["net_debt"] / rate + c
            leases = _lease_total(snap, period)
            if leases is not None and abs(implied - leases) <= NET_DEBT_TOL * max(abs(leases), 1e-9):
                continue  # Börsdata net debt includes leases; the implied debt is the company's leases
            if implied > UNVERIFIED_DEBT_TOL * c:
                unverified.append({"period": period, "borsdata": row["net_debt"], "fx_applied": rate,
                                   "borsdata_converted": row["net_debt"] / rate, "company_cash": c,
                                   "implied_debt": implied})
            continue
        ref_ex = _ref_in_borsdata_units(debt) - _ref_in_borsdata_units(cash)
        lt = _lease_total(snap, period)
        ref_in = ref_ex + (lt or 0.0)
        rate = fx.get(period, 1.0)
        bd = row["net_debt"] / rate
        ok_any = False
        for ref in {ref_ex, ref_in}:
            same_sign = (bd > 0) == (ref > 0) or abs(ref) < 1e-9
            close = abs(bd - ref) <= NET_DEBT_TOL * max(abs(bd), abs(ref))
            ok_any |= same_sign and close
        results.append({"period": period, "borsdata": row["net_debt"], "fx_applied": rate,
                        "borsdata_converted": bd, "company_ex_leases": ref_ex,
                        "company_incl_leases": ref_in, "ok": ok_any})
    warn_msg = "; ".join(f"{u['period']}: Börsdata net debt {u['borsdata_converted']:.1f} with company cash "
                         f"{u['company_cash']:.1f} implies debt of {u['implied_debt']:.1f}, which the company "
                         "figures do not confirm (no company debt figure)" for u in unverified)
    if not results:
        if unverified:
            return CheckResult(cid, name, "warn", "warn", warn_msg, {"unverified_debt": unverified})
        return CheckResult(cid, name, "block", "skip", "No company cash and debt figures to compare with")
    bad = [r for r in results if not r["ok"]]
    if bad:
        r = bad[0]
        return CheckResult(cid, name, "block", "fail",
                           f"{r['period']}: Börsdata net debt {r['borsdata_converted']:.1f} vs company "
                           f"{r['company_ex_leases']:.1f} (ex leases) / {r['company_incl_leases']:.1f} (incl leases)",
                           {"comparisons": results, "unverified_debt": unverified})
    note = " after converting with the V1 implied rate" if fx else ""
    if unverified:
        return CheckResult(cid, name, "warn", "warn",
                           f"Net debt agrees with company figures{note} where both are given; {warn_msg}",
                           {"comparisons": results, "unverified_debt": unverified})
    return CheckResult(cid, name, "block", "pass", f"Net debt agrees with company figures{note}",
                       {"comparisons": results})


# -- V5 ------------------------------------------------------------------------

def v5_sign_flips(snap: Snapshot) -> CheckResult:
    cid, name = "V5", "Sign flips"
    issues = []
    for row in [*snap.year_reports, *snap.quarter_reports]:
        tag = f"{row['year']}-{row['period']}"
        for f in ("revenues", "total_assets", "number_of_shares"):
            v = row.get(f)
            if v is not None and v < 0:
                issues.append(f"{tag}: {f} is negative ({v})")
        eps, pte = row.get("earnings_per_share"), row.get("profit_to_equity_holders")
        if not _is_zero(eps) and not _is_zero(pte) and (eps > 0) != (pte > 0):
            issues.append(f"{tag}: EPS {eps} and profit {pte} have opposite signs")
    if issues:
        return CheckResult(cid, name, "block", "fail", "; ".join(issues[:5]), {"issues": issues})
    return CheckResult(cid, name, "block", "pass", "No sign problems")


# -- V6 ------------------------------------------------------------------------

def v6_large_jumps(snap: Snapshot) -> CheckResult:
    cid, name = "V6", "Large period-on-period jumps"
    q = sorted(snap.quarter_reports, key=lambda r: (r["year"], r["period"]))
    by_key = {(r["year"], r["period"]): r for r in q}
    split_dates = [s["date"] for s in snap.splits if s.get("date")]
    jumps = []
    for r in q:
        prev = by_key.get((r["year"] - 1, r["period"]))  # same quarter last year
        if prev and not _is_zero(prev.get("revenues")) and r.get("revenues") is not None:
            ch = r["revenues"] / prev["revenues"] - 1
            if abs(ch) > JUMP_LIMITS["revenues"]:
                jumps.append(f"{r['year']}Q{r['period']}: revenue {ch:+.0%} year on year")
    for a, b in zip(q, q[1:]):
        if _is_zero(a.get("number_of_shares")) or _is_zero(b.get("number_of_shares")):
            continue
        ch = b["number_of_shares"] / a["number_of_shares"] - 1
        if abs(ch) > JUMP_LIMITS["number_of_shares"]:
            start, end = a.get("report_end_date"), b.get("report_end_date")
            explained = any(start and end and str(start) < str(d) <= str(end) for d in split_dates)
            if not explained:
                jumps.append(f"{b['year']}Q{b['period']}: share count {ch:+.0%} quarter on quarter, no split")
    if jumps:
        return CheckResult(cid, name, "warn", "warn", "; ".join(jumps), {"jumps": jumps})
    if not q:
        return CheckResult(cid, name, "warn", "skip", "No quarterly reports")
    return CheckResult(cid, name, "warn", "pass", "No jumps above limits")


# -- V7 ------------------------------------------------------------------------

def v7_staleness(snap: Snapshot) -> CheckResult:
    cid, name = "V7", "Staleness"
    issues = []
    latest = _latest(snap.quarter_reports) or _latest(snap.year_reports)
    if latest and latest.get("report_end_date"):
        end = dt.date.fromisoformat(str(latest["report_end_date"])[:10])
        age = (snap.as_of - end).days
        if age > REPORT_STALE_DAYS:
            issues.append(f"latest report ends {end} ({age} days ago)")
        # The first release after the period end is the latest report itself;
        # a second one already published means a newer report is missing.
        released = [d for d in (dt.date.fromisoformat(str(c["release_date"])[:10]) for c in snap.calendar)
                    if end < d <= snap.as_of]
        if len(released) > 1:
            issues.append(f"calendar shows a newer report released {max(released)} that is not loaded")
    if snap.prices:
        last = max(dt.date.fromisoformat(str(p["date"])[:10]) for p in snap.prices)
        if (snap.as_of - last).days > PRICE_STALE_DAYS:
            issues.append(f"latest price is {last}")
    else:
        issues.append("no prices")
    if issues:
        return CheckResult(cid, name, "warn", "warn", "; ".join(issues), {"issues": issues})
    return CheckResult(cid, name, "warn", "pass", "Reports and prices are current")


# -- V8 ------------------------------------------------------------------------

def v8_kpi_map_coverage(snap: Snapshot) -> CheckResult:
    cid, name = "V8", "KPI map coverage"
    if not snap.kpi_ids_used:
        return CheckResult(cid, name, "warn", "skip", "No KPI history loaded")
    missing = sorted(snap.kpi_ids_used - snap.kpi_ids_mapped)
    if missing:
        return CheckResult(cid, name, "warn", "warn", f"KPI IDs without a name: {missing}", {"missing": missing})
    return CheckResult(cid, name, "warn", "pass", f"All {len(snap.kpi_ids_used)} KPI IDs have names")


# -- V9 ------------------------------------------------------------------------

def _parse_ratio(text: str) -> float | None:
    m = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*[:/]\s*(\d+(?:\.\d+)?)\s*", str(text))
    if m:
        return float(m.group(1)) / float(m.group(2))
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def v9_split_adjustment(snap: Snapshot) -> CheckResult:
    """A price series that drops by the split ratio across a split date has not
    been adjusted."""
    cid, name = "V9", "Split adjustment"
    if not snap.splits:
        return CheckResult(cid, name, "warn", "skip", "No splits recorded")
    prices = sorted(((dt.date.fromisoformat(str(p["date"])[:10]), p["close"]) for p in snap.prices))
    issues = []
    for s in snap.splits:
        ratio = _parse_ratio(s.get("ratio"))
        if not ratio or not s.get("date"):
            continue
        d = dt.date.fromisoformat(str(s["date"])[:10])
        before = [c for day, c in prices if day < d][-1:]
        after = [c for day, c in prices if day >= d][:1]
        if before and after:
            move = before[0] / after[0]
            for r in (ratio, 1 / ratio):
                if r != 1 and abs(move / r - 1) < 0.15:
                    issues.append(f"{d}: price moved {move:.2f}x across a {s['ratio']} split")
    if issues:
        return CheckResult(cid, name, "warn", "warn", "; ".join(issues), {"issues": issues})
    return CheckResult(cid, name, "warn", "pass", "Prices look split-adjusted")


def run_all(snap: Snapshot) -> list[CheckResult]:
    v1 = v1_currency_vs_company_eps(snap)
    return [
        v1,
        v2_zero_or_missing(snap),
        v3_internal_consistency(snap),
        v4_net_debt_vs_reported(snap, implied_fx(v1)),
        v5_sign_flips(snap),
        v6_large_jumps(snap),
        v7_staleness(snap),
        v8_kpi_map_coverage(snap),
        v9_split_adjustment(snap),
    ]


def is_blocked(results: list[CheckResult]) -> bool:
    return any(r.blocks for r in results)
