"""Validation gate for screened companies: ingest each company's reports,
prices and report calendar, run V1-V9 (raw and corrected), and summarise.
A company blocked by the corrected run does not go on to triage."""

from __future__ import annotations

import collections
import datetime as dt
from pathlib import Path

from src.ingest.borsdata_client import REPORT_TYPES, BorsdataClient, BorsdataError
from src.ingest.store import Store, save_raw
from src.validate.corrections import CorrectionsError
from src.validate.run import validate

ROOT = Path(__file__).resolve().parents[2]


def ingest_company(store: Store, client: BorsdataClient, ins_id: int, now: dt.datetime, raw_root: Path,
                   price_years: int = 3) -> None:
    today = now.date()

    def fetch(endpoint, name, params=None, **path):
        payload = client.get(endpoint, params, **path)
        save_raw(raw_root, endpoint, name, payload, client.request_path(endpoint, params, **path), now)
        return payload

    for rt in REPORT_TYPES:
        rows = fetch("reports", f"{ins_id}_{rt}", {"maxCount": 20}, ins_id=ins_id, report_type=rt)["reports"]
        store.add_reports(ins_id, rt, rows, today, now)
    start = (today - dt.timedelta(days=365 * price_years)).isoformat()
    store.add_prices(ins_id, fetch("stock_prices", str(ins_id), {"from": start}, ins_id=ins_id)["stockPricesList"],
                     today, now)
    cal = fetch("report_calendar", str(ins_id), {"instList": ins_id})
    for entry in cal.get("list", []):
        store.add_report_calendar(ins_id, entry.get("values", []), today, now)


def run_gate(store: Store, client: BorsdataClient, rows, now: dt.datetime, stages=None,
             raw_root: Path = ROOT / "data" / "raw") -> dict:
    today = now.date()
    # Shared once per run: KPI map and splits.
    store.add_kpi_map(client.get("kpi_metadata")["kpiHistoryMetadatas"], today, now)
    splits = client.get("stock_splits")["stockSplitList"]
    ids = {r.ins_id for r in rows}
    store.add_splits([s for s in splits if s.get("instrumentId") in ids], today, now)

    per: dict[str, dict] = {}
    for r in rows:
        ctx = stages.stage("validation_gate", ticker=r.ticker, ins_id=r.ins_id, client=client) if stages else None
        rec = ctx.__enter__() if ctx else None
        try:
            ingest_company(store, client, r.ins_id, now, raw_root)
            run = validate(store, r.ins_id, r.ticker, today)
            per[r.ticker] = {
                "ins_id": r.ins_id, "blocked": run.blocked, "run_id": run.run_id,
                "failed": [c.check_id for c in run.corrected if c.blocks],
                "warned": [c.check_id for c in run.corrected if c.status == "warn"],
                "v1": next(c.message for c in run.corrected if c.check_id == "V1"),
            }
            if rec:
                rec.status = "blocked" if run.blocked else "ok"
        except (BorsdataError, CorrectionsError) as exc:
            per[r.ticker] = {"ins_id": r.ins_id, "blocked": True, "failed": ["ERROR"], "warned": [], "v1": str(exc)}
            if rec:
                rec.status, rec.note = "error", str(exc)[:300]
        finally:
            if ctx:
                ctx.__exit__(None, None, None)
    fail_counts = collections.Counter(c for p in per.values() for c in p["failed"])
    summary = {"companies": len(per), "blocked": sum(p["blocked"] for p in per.values()),
               "passed": sum(not p["blocked"] for p in per.values()),
               "blocking_checks": dict(sorted(fail_counts.items())),
               "v1_no_reference": sum("No company-reported EPS" in p["v1"] for p in per.values())}
    return {"per_company": per, "summary": summary}
