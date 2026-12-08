"""Quant screen v1: Swedish-domiciled non-financials, one-year liquidity floor,
a data consistency gate, and the proposed Q-score (archive/docs/qscore-proposal.md).

Screen inputs are computed from Börsdata yearly and r12 report rows, not
from KPI snapshots. KPIs are used only for the F-Score and as cross-checks.

    uv run python -m src.screen.v1        # live run; writes data/screen/<date>/ and archive/docs/pilot/
    uv run python -m src.screen.v1 --screen v1_1 --saved 2026-11-25    # v1.1 on the raw data saved that day

Ranks are ranks, not a selection.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
import statistics
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

import yaml

from src.screen.screen import percentile_ranks

ROOT = Path(__file__).resolve().parents[2]
CONFIG = Path(__file__).with_name("screen_v1.yaml")
STAGES = ["universe", "domicile", "financials", "liquidity", "consistency", "hard_filters"]


def load_config(path: Path = CONFIG) -> dict:
    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    if "extends" in cfg:
        cfg = {**load_config(path.with_name(cfg.pop("extends"))), **cfg}
    total = sum(cfg["weights"].values())
    if abs(total - 1.0) > 1e-9:
        raise ValueError(f"weights sum to {total}, not 1")
    return cfg


# -- factors (pure functions on normalized report rows) -------------------------

def last_years(years: list[dict], n: int) -> list[dict]:
    return sorted(years, key=lambda r: r["year"])[-n:]


def capital_employed(row: dict) -> float | None:
    """Equity + interest-bearing debt, cash not netted. Börsdata has no
    interest-bearing debt field, so debt = net debt + cash."""
    eq, nd, cash = row.get("total_equity"), row.get("net_debt"), row.get("cash_and_equivalents")
    if eq is None or nd is None or cash is None:
        return None
    return eq + nd + cash


def roic(row: dict) -> float | None:
    """Pre-tax ROIC on capital employed = EBIT / (equity + interest-bearing debt);
    None if capital employed <= 0 or a field is missing. Replaces EBIT / (equity +
    net debt), whose denominator is near zero or negative for net-cash companies."""
    ebit, ce = row.get("operating_income"), capital_employed(row)
    if ebit is None or ce is None:
        return None
    return ebit / ce if ce > 0 else None


def roic_stats(years: list[dict], min_usable: int = 3) -> tuple[float | None, float | None]:
    """Median and lowest ROIC over the years given. Needs ROIC for at least
    min(min_usable, years given) years; years with equity + net debt <= 0
    (often net-cash companies) are not usable."""
    vals = [v for v in (roic(r) for r in years) if v is not None]
    if len(vals) < min(min_usable, len(years)) or not vals:
        return None, None
    return statistics.median(vals), min(vals)


def fcf_conversion(years: list[dict], cap: float) -> float | None:
    fcf = [r.get("free_cash_flow") for r in years]
    ni = [r.get("profit_to_equity_holders") for r in years]
    if any(v is None for v in fcf + ni):
        return None
    s_ni = sum(ni)
    if s_ni <= 0:
        return 0.0   # no cumulative profit to convert: worst
    return min(sum(fcf) / s_ni, cap)


def net_debt_to_ebit(r12: dict) -> float | None:
    """Lower is better; net cash counts as best (clamped to 0)."""
    nd, ebit = r12.get("net_debt"), r12.get("operating_income")
    if nd is None or ebit is None or ebit <= 0:
        return None
    return max(nd / ebit, 0.0)


def required_up_years(n_years: int, share: float) -> int:
    """Revenue increases required among the n_years - 1 year-on-year changes."""
    return math.ceil(share * (n_years - 1) - 1e-9)


def revenue_cagr(years: list[dict], lo: float, hi: float, min_up: int | None = None) -> tuple[float | None, int]:
    revs = [r.get("revenues") for r in years]
    ups = sum(1 for a, b in zip(revs, revs[1:]) if a is not None and b is not None and b > a)
    if len(revs) < 2 or revs[0] is None or revs[-1] is None or revs[0] <= 0 or revs[-1] <= 0:
        return None, ups
    g = (revs[-1] / revs[0]) ** (1 / (len(revs) - 1)) - 1
    return max(lo, min(hi, g)), ups


def average_daily_value(prices: list[dict], window: int) -> tuple[float | None, int]:
    rows = sorted((p for p in prices if p.get("c") is not None and p.get("v") is not None), key=lambda p: p["d"])
    rows = rows[-window:]
    if not rows:
        return None, 0
    return sum(p["c"] * p["v"] for p in rows) / len(rows), len(rows)


def latest_close(prices: list[dict]) -> float | None:
    rows = sorted((p for p in prices if p.get("c") is not None), key=lambda p: p["d"])
    return rows[-1]["c"] if rows else None


_IDENT = ("revenues", "operating_income", "profit_to_equity_holders", "total_assets")


def identical_years(years: list[dict]) -> list[int]:
    ys = sorted(years, key=lambda r: r["year"])
    return [b["year"] for a, b in zip(ys, ys[1:])
            if all(a.get(k) is not None and a.get(k) == b.get(k) for k in _IDENT)]


# -- screen ------------------------------------------------------------------------

@dataclass
class Company:
    ins_id: int
    ticker: str
    name: str
    market_id: int | None
    isin: str | None
    branch_id: int | None
    stage_out: str | None = None      # funnel stage that excluded it
    reason: str | None = None
    adv_sek: float | None = None
    price_days: int = 0
    factors: dict = field(default_factory=dict)
    ranks: dict = field(default_factory=dict)
    score: float | None = None
    rank: int | None = None
    flags: list = field(default_factory=list)


def load_overrides(cfg: dict) -> dict:
    name = cfg.get("domicile", {}).get("overrides_file")
    if not name:
        return {"include": [], "exclude": []}
    data = yaml.safe_load((CONFIG.parent / name).read_text(encoding="utf-8")) or {}
    for kind in ("include", "exclude"):
        for e in data.get(kind) or []:
            if not e.get("reason") or not e.get("source") or not (e.get("ticker") or e.get("ins_id")):
                raise ValueError(f"domicile override {e!r} needs ticker or ins_id, reason and source")
    return {"include": data.get("include") or [], "exclude": data.get("exclude") or []}


def _matches(c, entries: list[dict]) -> dict | None:
    return next((e for e in entries if e.get("ins_id") == c.ins_id or e.get("ticker") == c.ticker), None)


def run_screen(instruments: list[dict], prices: dict[int, list[dict]], years: dict[int, list[dict]],
               r12: dict[int, dict], kpis: dict[str, dict[int, float | None]], cfg: dict,
               overrides: dict | None = None) -> dict:
    u, dom, fin, liq, con, caps = (cfg["universe"], cfg["domicile"], cfg["financials"], cfg["liquidity"],
                                   cfg["consistency"], cfg["caps"])
    base = [i for i in instruments if i.get("countryId") == u["country_id"]
            and i.get("instrument") == u["instrument_type"] and i.get("marketId") in set(u["market_ids"])]
    cos = [Company(i["insId"], i.get("ticker") or "", i.get("name") or "", i.get("marketId"), i.get("isin"),
                   i.get("branchId")) for i in sorted(base, key=lambda i: i["insId"])]
    counts = {"universe": len(cos)}

    def out(c: Company, stage: str, reason: str) -> None:
        c.stage_out, c.reason = stage, reason

    alive = lambda: [c for c in cos if c.stage_out is None]  # noqa: E731
    ov = overrides if overrides is not None else load_overrides(cfg)
    for c in alive():
        inc, exc = _matches(c, ov["include"]), _matches(c, ov["exclude"])
        if exc:
            out(c, "domicile", f"override exclude: {exc['reason']}")
        elif inc:
            c.flags.append(f"domicile override include: {inc['reason']}")
        elif not (c.isin or "").startswith(dom["require_isin_prefix"]):
            out(c, "domicile", f"ISIN country {(c.isin or '??')[:2]}")
        elif dom.get("exclude_sdb") and "SDB" in c.ticker:
            out(c, "domicile", "Swedish depository receipt (foreign-domiciled issuer)")
    counts["after_domicile"] = len(alive())

    excl = set(fin["branch_ids"]) | (set(fin["real_estate_branch_ids"]) if fin.get("exclude_real_estate") else set())
    for c in alive():
        if fin.get("exclude") and c.branch_id in excl:
            out(c, "financials", f"financial branch {c.branch_id}")
    counts["after_financials"] = len(alive())

    for c in alive():
        c.adv_sek, c.price_days = average_daily_value(prices.get(c.ins_id, []), liq["window_trading_days"])
        if c.price_days < liq["min_history_days"]:
            out(c, "liquidity", f"{c.price_days} trading days of history (< {liq['min_history_days']})")
        elif c.adv_sek < liq["min_adv_sek"]:
            out(c, "liquidity", f"average daily value below SEK {liq['min_adv_sek']:,}")
    counts["after_liquidity"] = len(alive())

    for c in alive():
        ys = years.get(c.ins_id, [])
        r = r12.get(c.ins_id)
        if len(ys) < con["min_fiscal_years"]:
            out(c, "consistency", f"{len(ys)} fiscal years (< {con['min_fiscal_years']})")
            continue
        if r is None:
            out(c, "consistency", "no r12 report")
            continue
        five = last_years(ys, con.get("factor_years", 5))
        if len(five) < con.get("factor_years", 5):
            c.flags.append(f"short_history: {len(five)} fiscal year{'s' if len(five) != 1 else ''}")
        same = identical_years(five)
        if same:
            out(c, "consistency", f"identical figures in consecutive years ({', '.join(map(str, same))})")
            continue
        ebit = r.get("operating_income")
        k_roic, k_evebit = kpis.get("roic", {}).get(c.ins_id), kpis.get("ev_ebit", {}).get(c.ins_id)
        if k_roic is not None and k_roic > 0 and ebit is not None and ebit < 0:
            out(c, "consistency", "KPI ROIC positive but r12 EBIT negative")
            continue
        if k_evebit is not None and k_evebit > 0 and ebit is not None and ebit <= 0:
            out(c, "consistency", "KPI EV/EBIT positive but r12 EBIT not positive")
            continue
        close, shares = latest_close(prices.get(c.ins_id, [])), r.get("number_of_shares")
        if close is None or not shares:
            out(c, "consistency", "no price or share count for market cap")
            continue
        mcap = close * shares
        k_mcap = kpis.get("market_cap", {}).get(c.ins_id)
        if k_mcap:
            if abs(mcap / k_mcap - 1) > con["market_cap_tolerance"]:
                out(c, "consistency", "market cap (price x r12 shares) differs from Börsdata KPI by more than "
                                      f"{con['market_cap_tolerance']:.0%}")
                continue
        else:
            c.flags.append("no Börsdata market cap KPI to cross-check")
        med, mn = roic_stats(five)
        cagr, ups = revenue_cagr(five, caps["revenue_cagr_min"], caps["revenue_cagr_max"])
        ev = mcap + (r.get("net_debt") or 0.0)
        c.factors = {
            "roic_median_5y": med, "roic_min_5y": mn,
            "fcf_conversion_5y": fcf_conversion(five, caps["fcf_conversion_max"]),
            "f_score": kpis.get("f_score", {}).get(c.ins_id),
            "net_debt_to_ebit": net_debt_to_ebit(r),
            "ebit_ev_r12": (ebit / ev) if ebit is not None and ev > 0 else None,
            "fcf_yield_r12": (r.get("free_cash_flow") / mcap) if r.get("free_cash_flow") is not None else None,
            "revenue_cagr_5y": cagr, "revenue_up_years": ups, "fiscal_years": len(five),
            "r12_ebit": ebit, "fcf_5y_sum": sum((y.get("free_cash_flow") or 0.0) for y in five),
            "fcf_positive_years": sum((y.get("free_cash_flow") or 0.0) > 0 for y in five),
            "market_cap": mcap, "ev": ev,
        }
    counts["after_consistency"] = len(alive())

    hf = cfg["hard_filters"]
    for c in alive():
        if hf.get("r12_ebit_positive") and not (c.factors["r12_ebit"] or 0) > 0:
            out(c, "hard_filters", "r12 EBIT not positive")
        elif hf.get("fcf_5y_positive") and not c.factors["fcf_5y_sum"] > 0:
            share = hf.get("fcf_positive_year_share")
            if share is not None and c.factors["fcf_positive_years"] >= share * c.factors["fiscal_years"]:
                c.flags.append(f"cumulative FCF not positive; positive in {c.factors['fcf_positive_years']} of "
                               f"{c.factors['fiscal_years']} years")
            else:
                out(c, "hard_filters", "5-year cumulative FCF not positive")
        if c.stage_out is None and not c.factors["ev"] > 0:
            out(c, "hard_filters", "enterprise value not positive")
    eligible = alive()
    counts["after_hard_filters"] = len(eligible)

    # Percentile ranks; a missing factor ranks 0 (worst). Growth scores 0 with
    # too few revenue increases for the years available (min_revenue_up_share);
    # with fewer than min_years_for_growth fiscal years it is neutral (0.5).
    w, d = cfg["weights"], cfg["directions"]
    for f in w:
        vals = {c.ins_id: c.factors[f] for c in eligible if c.factors.get(f) is not None}
        pr = percentile_ranks(vals, d[f] == "higher") if vals else {}
        for c in eligible:
            c.ranks[f] = pr.get(c.ins_id, 0.0)
    for c in eligible:
        n = c.factors["fiscal_years"]
        if n < caps["min_years_for_growth"]:
            c.ranks["revenue_cagr_5y"] = 0.5     # neutral: too few years to judge growth
        elif c.factors["revenue_up_years"] < required_up_years(n, caps["min_revenue_up_share"]):
            c.ranks["revenue_cagr_5y"] = 0.0
        c.score = sum(w[f] * c.ranks[f] for f in w)
    eligible.sort(key=lambda c: (-c.score, c.ins_id))
    for n, c in enumerate(eligible, 1):
        c.rank = n
    k = math.ceil(cfg["top_fraction"] * len(eligible)) if eligible else 0
    counts["decile"] = k
    return {"config_version": cfg["version"], "counts": counts, "companies": cos, "eligible": eligible,
            "decile": eligible[:k], "pilot": eligible[:cfg["pilot_size"]]}


# -- live run --------------------------------------------------------------------

def _fetch_all(client, store, cfg: dict, now: dt.datetime, raw_root: Path) -> tuple:
    from src.ingest.store import normalize_report, save_raw

    today = now.date()

    def fetch(endpoint, name, params=None, **path):
        payload = client.get(endpoint, params, **path)
        save_raw(raw_root, endpoint, name, payload, client.request_path(endpoint, params, **path), now)
        return payload

    instruments = fetch("instruments", "all")["instruments"]
    u = cfg["universe"]
    base = [i for i in instruments if i.get("countryId") == u["country_id"]
            and i.get("instrument") == u["instrument_type"] and i.get("marketId") in set(u["market_ids"])]
    ids = sorted(i["insId"] for i in base)
    start = (today - dt.timedelta(days=400)).isoformat()
    prices: dict[int, list[dict]] = {}
    for n in range(0, len(ids), 50):
        chunk = ids[n:n + 50]
        payload = fetch("stock_prices_array", f"v1_batch{n // 50:03d}",
                        {"instList": ",".join(map(str, chunk)), "from": start})
        for item in payload.get("stockPricesArrayList", []):
            prices[item["instrument"]] = item.get("stockPricesList") or []
    kpis = {}
    for name, k in cfg["kpis"].items():
        payload = fetch("kpi_screener", f"{k['kpi_id']}_{k['calc_group']}_{k['calc']}", kpi_id=k["kpi_id"],
                        calc_group=k["calc_group"], calc=k["calc"])
        kpis[name] = {r["i"]: r.get("n") for r in payload.get("values", []) if r.get("i") in set(ids)}
    years: dict[int, list[dict]] = {}
    r12: dict[int, dict] = {}
    for n in range(0, len(ids), 50):
        chunk = ids[n:n + 50]
        payload = fetch("reports_array", f"batch{n // 50:03d}",
                        {"instList": ",".join(map(str, chunk)), "maxYearCount": 10, "maxR12QCount": 4,
                         "maxQuarterCount": 0})
        for item in payload.get("reportList", []):
            iid = item["instrument"]
            yrows, rrows = item.get("reportsYear") or [], item.get("reportsR12") or []
            store.add_reports(iid, "year", yrows, today, now)
            store.add_reports(iid, "r12", rrows, today, now)
            years[iid] = [normalize_report(x) for x in yrows]
            rn = [normalize_report(x) for x in rrows]
            if rn:
                r12[iid] = max(rn, key=lambda x: (x["year"], x["period"]))
    return instruments, prices, years, r12, kpis


def load_saved_data(raw_root: Path, date: str, cfg: dict) -> tuple:
    """The same tuple as `_fetch_all`, from the last raw snapshot saved on `date`. Makes no calls."""
    from src.ingest.store import normalize_report

    day = raw_root / "borsdata" / date

    def last(endpoint: str, prefix: str) -> list[dict]:
        files: dict[str, Path] = {}
        for f in sorted((day / endpoint).glob(f"{prefix}*.json")):      # <name>_<HHMMSS>.json
            files[f.stem.rsplit("_", 1)[0]] = f
        if not files:
            raise FileNotFoundError(f"no saved {endpoint}/{prefix} for {date}")
        return [json.loads(f.read_text(encoding="utf-8"))["payload"] for f in files.values()]

    instruments = last("instruments", "all")[0]["instruments"]
    prices = {i["instrument"]: i.get("stockPricesList") or [] for p in last("stock_prices_array", "v1_batch")
              for i in p.get("stockPricesArrayList", [])}
    kpis = {n: {r["i"]: r.get("n") for r in last("kpi_screener", f"{k['kpi_id']}_{k['calc_group']}_{k['calc']}")[0]
                .get("values", [])} for n, k in cfg["kpis"].items()}
    years, r12 = {}, {}
    for p in last("reports_array", "batch"):
        for item in p.get("reportList", []):
            years[item["instrument"]] = [normalize_report(x) for x in item.get("reportsYear") or []]
            rn = [normalize_report(x) for x in item.get("reportsR12") or []]
            if rn:
                r12[item["instrument"]] = max(rn, key=lambda x: (x["year"], x["period"]))
    return instruments, prices, years, r12, kpis


def write_outputs(res: dict, date: str, screen: str = "v1") -> tuple[Path, Path]:
    full = ROOT / "data" / "screen" / date / f"screen_{screen}_full.json"
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(json.dumps({"config_version": res["config_version"], "counts": res["counts"],
                                "companies": [asdict(c) for c in res["companies"]]}, indent=1, default=str,
                               ensure_ascii=False))
    short = ROOT / "archive" / "docs" / "pilot" / f"shortlist_{screen}_{date}.csv"
    decile = {c.ins_id for c in res["decile"]}
    rows = {c.ins_id: c for c in [*res["decile"], *res["pilot"]]}
    with short.open("w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["rank", "ins_id", "ticker", "name", "market_id", "in_decile", "in_pilot", "short_history"])
        pilot = {c.ins_id for c in res["pilot"]}
        for c in sorted(rows.values(), key=lambda c: c.rank):
            sh = next((x.split(": ")[1] for x in c.flags if x.startswith("short_history")), "")
            wr.writerow([c.rank, c.ins_id, c.ticker, c.name, c.market_id, c.ins_id in decile, c.ins_id in pilot, sh])
    return full, short


def main(argv: list[str] | None = None) -> int:
    from dotenv import load_dotenv

    from src.ingest import borsdata_client as B
    from src.ingest.store import Store
    from src.pipeline.stages import StageLogger

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "db" / "pipeline.duckdb")
    ap.add_argument("--gate", action="store_true", help="run the validation gate on the pilot")
    ap.add_argument("--screen", choices=("v1", "v1_1"), default="v1")
    ap.add_argument("--saved", help="use the raw data saved on this date instead of calling Börsdata")
    args = ap.parse_args(argv)
    load_dotenv(ROOT / ".env")
    cfg = load_config(CONFIG.with_name(f"screen_{args.screen}.yaml"))
    if args.saved:
        res = run_screen(*load_saved_data(ROOT / "data" / "raw", args.saved, cfg), cfg)
        print(*write_outputs(res, args.saved, args.screen))
        print(json.dumps(res["counts"], indent=1))
        return 0
    now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None, microsecond=0)
    store = Store(args.db)
    stages = StageLogger(store, f"screen-v1-{now:%Y%m%d-%H%M%S}")
    try:
        gate = None
        with B.BorsdataClient() as client:
            with stages.stage("screen_v1_ingest", client=client):
                data = _fetch_all(client, store, cfg, now, ROOT / "data" / "raw")
            with stages.stage("screen_v1"):
                res = run_screen(*data, cfg)
            full, short = write_outputs(res, now.date().isoformat(), args.screen)
            if args.gate:
                from src.screen.gate import run_gate
                gate = run_gate(store, client, res["pilot"], now, stages)
                (full.parent / "gate_v1.json").write_text(json.dumps(gate, indent=1, default=str))
        print(json.dumps(res["counts"], indent=1))
        print(full, short)
        if gate:
            print(json.dumps(gate["summary"], indent=1))
        print(json.dumps(stages.summary(), indent=1, default=str))
    finally:
        store.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
