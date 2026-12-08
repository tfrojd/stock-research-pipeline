"""Ingest one company from Börsdata, then validate it.

    uv run python -m src.ingest.borsdata --ticker HACK
    uv run python -m src.ingest.borsdata --from-snapshot tests/fixtures/borsdata/hack_made_up.json

The live mode needs BORSDATA_API_KEY in .env and network access to
apiservice.borsdata.se. The snapshot mode loads a saved response (for example one
taken through the Börsdata MCP connector) with the same code path after fetching.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import logging
import sys
from pathlib import Path

from dotenv import load_dotenv

from src.ingest.borsdata_client import REPORT_TYPES, BorsdataClient, BorsdataError
from src.ingest.store import Store, save_raw
from src.validate.corrections import CorrectionsError
from src.validate.run import format_results, validate

ROOT = Path(__file__).resolve().parents[2]
DB_PATH = ROOT / "data" / "db" / "pipeline.duckdb"
RAW_ROOT = ROOT / "data" / "raw"
log = logging.getLogger("src.ingest.borsdata")


def ingest_live(store: Store, client: BorsdataClient, ticker: str, now: dt.datetime) -> tuple[int, str]:
    today = now.date()

    def fetch(endpoint: str, name: str, params: dict | None = None, **path):
        payload = client.get(endpoint, params, **path)
        save_raw(RAW_ROOT, endpoint, name, payload, client.request_path(endpoint, params, **path), now)
        return payload

    instruments = fetch("instruments", "all")["instruments"]
    matches = [i for i in instruments if (i.get("ticker") or "").upper() == ticker.upper()]
    if len(matches) != 1:
        raise BorsdataError(f"ticker {ticker!r} matched {len(matches)} instruments")
    inst = matches[0]
    ins_id = inst["insId"]
    store.add_instrument(inst, today, now)

    store.add_kpi_map(fetch("kpi_metadata", "all")["kpiHistoryMetadatas"], today, now)
    for rt in REPORT_TYPES:
        rows = fetch("reports", f"{ins_id}_{rt}", {"maxCount": 20}, ins_id=ins_id, report_type=rt)["reports"]
        store.add_reports(ins_id, rt, rows, today, now)
    prices = fetch("stock_prices", str(ins_id), {"from": (today - dt.timedelta(days=3650)).isoformat()},
                   ins_id=ins_id)["stockPricesList"]
    store.add_prices(ins_id, prices, today, now)
    splits = fetch("stock_splits", "all")["stockSplitList"]
    store.add_splits([s for s in splits if s.get("instrumentId") == ins_id], today, now)
    cal = fetch("report_calendar", str(ins_id), {"instList": ins_id})
    for entry in cal.get("list", []):
        store.add_report_calendar(ins_id, entry.get("values", []), today, now)
    ins = fetch("insider_holdings", str(ins_id), {"instList": ins_id})
    for entry in ins.get("list", []):
        store.add_insider_holdings(ins_id, entry.get("values", []), today, now)
    return ins_id, inst.get("ticker", ticker)


def ingest_snapshot(store: Store, path: Path) -> tuple[int, str, dt.date]:
    data = json.loads(path.read_text(encoding="utf-8"))
    fetched_at = dt.datetime.fromisoformat(data["meta"]["fetched_at"]).replace(tzinfo=None)
    day = fetched_at.date()
    inst = data["instrument"]
    ins_id, source = inst["insId"], data["meta"].get("source", "snapshot")
    store.add_instrument(inst, day, fetched_at)
    store.add_reports(ins_id, "year", data.get("reportsYear", []), day, fetched_at, source)
    store.add_reports(ins_id, "quarter", data.get("reportsQuarter", []), day, fetched_at, source)
    store.add_prices(ins_id, data.get("stockPrices", []), day, fetched_at, source)
    store.add_report_calendar(ins_id, data.get("reportCalendar", []), day, fetched_at)
    return ins_id, inst["ticker"], day


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--ticker")
    g.add_argument("--from-snapshot", type=Path)
    ap.add_argument("--db", type=Path, default=DB_PATH)
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")

    store = Store(args.db)
    try:
        if args.ticker:
            load_dotenv(ROOT / ".env")
            now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None, microsecond=0)
            with BorsdataClient() as client:
                ins_id, ticker = ingest_live(store, client, args.ticker, now)
            as_of = now.date()
        else:
            ins_id, ticker, as_of = ingest_snapshot(store, args.from_snapshot)
        run = validate(store, ins_id, ticker, as_of)
    except (BorsdataError, CorrectionsError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    finally:
        store.close()
    print(format_results(ticker, run.raw, "raw"))
    print(format_results(ticker, run.corrected, "corrected; decides blocking"))
    print(f"run_id {run.run_id}")
    return 1 if run.blocked else 0


if __name__ == "__main__":
    sys.exit(main())
