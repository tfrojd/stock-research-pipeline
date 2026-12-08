"""Quant screen (Phase 2 pilot): liquidity, quality and valuation, scored as
the provisional Q-score in src/screen/screen_v0.yaml.

    uv run python -m src.screen.screen            # live: ingest universe, screen, gate, write outputs

The screen itself (`run_screen`) is a pure function of the universe, KPI
values and prices, so it is tested offline. All arithmetic is here.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import logging
import math
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
CONFIG = Path(__file__).with_name("screen_v0.yaml")
log = logging.getLogger("src.screen.screen")


@dataclass
class ScreenRow:
    ins_id: int
    ticker: str
    name: str
    market_id: int | None
    adv: float | None
    adv_currency: str | None
    values: dict[str, float | None]
    ranks: dict[str, float] = field(default_factory=dict)
    score: float | None = None
    rank: int | None = None


@dataclass
class ScreenResult:
    config_version: str
    universe_size: int
    eligible: list[ScreenRow]
    excluded: dict[int, str]
    decile: list[ScreenRow]
    pilot: list[ScreenRow]


def load_config(path: Path = CONFIG) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def average_daily_value(prices: list[dict], window: int) -> float | None:
    """Mean of close x volume over the last `window` trading days with data."""
    rows = sorted((p for p in prices if p.get("c") is not None and p.get("v") is not None), key=lambda p: p["d"])
    rows = rows[-window:]
    if not rows:
        return None
    return sum(p["c"] * p["v"] for p in rows) / len(rows)


def percentile_ranks(values: dict[int, float], higher_is_better: bool) -> dict[int, float]:
    """0 = worst, 1 = best; ties share the mean rank; one value gets 1."""
    items = sorted(values.items(), key=lambda kv: kv[1], reverse=higher_is_better)  # best first
    n = len(items)
    if n == 1:
        return {items[0][0]: 1.0}
    out: dict[int, float] = {}
    i = 0
    while i < n:
        j = i
        while j + 1 < n and items[j + 1][1] == items[i][1]:
            j += 1
        r = ((i + j) / 2) / (n - 1)
        for k in range(i, j + 1):
            out[items[k][0]] = 1 - r
        i = j + 1
    return out


def run_screen(universe: list[dict], kpis: dict[str, dict[int, float | None]],
               prices: dict[int, list[dict]], cfg: dict) -> ScreenResult:
    comps = cfg["components"]
    liq = cfg["liquidity"]
    excluded: dict[int, str] = {}
    eligible: list[ScreenRow] = []
    for ins in sorted(universe, key=lambda i: i["insId"]):
        iid = ins["insId"]
        adv = average_daily_value(prices.get(iid, []), liq["window_trading_days"])
        vals = {k["name"]: kpis.get(k["name"], {}).get(iid) for k in [*comps, *cfg.get("context_kpis", [])]}
        missing = [c["name"] for c in comps if vals.get(c["name"]) is None
                   or (isinstance(vals[c["name"]], float) and math.isnan(vals[c["name"]]))]
        if not adv:
            excluded[iid] = "no trading in the liquidity window"
        elif liq.get("min_adv") is not None and adv < liq["min_adv"]:
            excluded[iid] = f"average daily value below {liq['min_adv']}"
        elif missing:
            excluded[iid] = "missing " + ", ".join(missing)
        else:
            eligible.append(ScreenRow(iid, ins.get("ticker") or "", ins.get("name") or "", ins.get("marketId"),
                                      adv, ins.get("stockPriceCurrency"), vals))
    if eligible:
        total_w = sum(c["weight"] for c in comps)
        for c in comps:
            pr = percentile_ranks({r.ins_id: r.values[c["name"]] for r in eligible}, c["direction"] == "higher")
            for r in eligible:
                r.ranks[c["name"]] = pr[r.ins_id]
        for r in eligible:
            r.score = sum(c["weight"] * r.ranks[c["name"]] for c in comps) / total_w
        eligible.sort(key=lambda r: (-r.score, r.ins_id))
        for n, r in enumerate(eligible, 1):
            r.rank = n
    k = math.ceil(cfg["top_fraction"] * len(eligible)) if eligible else 0
    decile = eligible[:k]
    return ScreenResult(cfg["version"], len(universe), eligible, excluded, decile, decile[:cfg["pilot_size"]])


def write_outputs(res: ScreenResult, out_dir: Path, shortlist_csv: Path, snapshot_date: dt.date) -> None:
    """Full results with Börsdata values go to data/ (gitignored); the committed
    shortlist holds only rank, ids, ticker, name and market."""
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "screen_full.json").write_text(json.dumps({
        "config_version": res.config_version, "snapshot_date": snapshot_date.isoformat(),
        "universe_size": res.universe_size, "eligible": [asdict(r) for r in res.eligible],
        "excluded": {str(k): v for k, v in res.excluded.items()},
    }, indent=1, ensure_ascii=False, default=str))
    shortlist_csv.parent.mkdir(parents=True, exist_ok=True)
    with shortlist_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["rank", "ins_id", "ticker", "name", "market_id", "in_pilot"])
        pilot = {r.ins_id for r in res.pilot}
        for r in res.decile:
            w.writerow([r.rank, r.ins_id, r.ticker, r.name, r.market_id, r.ins_id in pilot])


def main(argv: list[str] | None = None) -> int:
    from dotenv import load_dotenv

    from src.ingest.borsdata_client import BorsdataClient
    from src.ingest.store import Store
    from src.pipeline.stages import StageLogger

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "db" / "pipeline.duckdb")
    ap.add_argument("--no-gate", action="store_true", help="skip the per-company validation gate")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s %(name)s: %(message)s")
    load_dotenv(ROOT / ".env")
    cfg = load_config()
    now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None, microsecond=0)
    run_id = f"pilot-{now:%Y%m%d-%H%M%S}"
    store = Store(args.db)
    stages = StageLogger(store, run_id)
    try:
        with BorsdataClient() as client:
            from src.ingest.universe import ingest_universe
            with stages.stage("universe_ingest", client=client):
                data = ingest_universe(store, client, cfg, now, ROOT / "data" / "raw")
            with stages.stage("screen"):
                res = run_screen(data["universe"], data["kpis"], data["prices"], cfg)
            write_outputs(res, ROOT / "data" / "screen" / now.date().isoformat(),
                          ROOT / "archive" / "docs" / "pilot" / f"shortlist_{now.date().isoformat()}.csv", now.date())
            gate = None
            if not args.no_gate:
                from src.screen.gate import run_gate
                gate = run_gate(store, client, res.pilot, now, stages)
        print(f"run {run_id}: universe {res.universe_size}, eligible {len(res.eligible)}, "
              f"excluded {len(res.excluded)}, decile {len(res.decile)}, pilot {len(res.pilot)}")
        for r in res.pilot[:10]:
            print(f"  {r.rank:>3} {r.name} ({r.ticker})")
        if gate is not None:
            print(json.dumps(gate["summary"], indent=1))
        print(json.dumps(stages.summary(), indent=1, default=str))
    finally:
        store.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
