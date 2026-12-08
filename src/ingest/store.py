"""Raw snapshots on disk plus append-only DuckDB tables.

Nothing is ever overwritten: every fetch writes a new raw file and new rows
tagged with `snapshot_date` and `fetched_at`. `*_latest` views pick the newest
snapshot per key.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
from typing import Any

import duckdb

REPORT_FIELDS = [
    "year", "period", "revenues", "net_sales", "gross_income", "operating_income",
    "profit_before_tax", "profit_to_equity_holders", "earnings_per_share", "number_of_shares",
    "dividend", "intangible_assets", "tangible_assets", "financial_assets", "non_current_assets",
    "cash_and_equivalents", "current_assets", "total_assets", "total_equity",
    "non_current_liabilities", "current_liabilities", "total_liabilities_and_equity", "net_debt",
    "cash_flow_from_operating_activities", "cash_flow_from_investing_activities",
    "cash_flow_from_financing_activities", "cash_flow_for_the_year", "free_cash_flow",
    "stock_price_average", "stock_price_high", "stock_price_low",
    "report_start_date", "report_end_date", "report_date", "broken_fiscal_year",
    "currency", "currency_ratio",
]
_LOOKUP = {f.replace("_", ""): f for f in REPORT_FIELDS}


def canonical(key: str) -> str | None:
    """Map Börsdata spellings (`gross_Income`, `numberOfShares`, ...) to snake_case."""
    return _LOOKUP.get(key.replace("_", "").lower())


def normalize_report(raw: dict) -> dict:
    out: dict[str, Any] = {f: None for f in REPORT_FIELDS}
    for k, v in raw.items():
        c = canonical(k)
        if c:
            out[c] = v
    for d in ("report_start_date", "report_end_date", "report_date"):
        if isinstance(out[d], str):
            out[d] = out[d][:10]
    return out


def save_raw(root: Path, endpoint: str, name: str, payload: Any, request: str,
             fetched_at: dt.datetime, source: str = "borsdata_rest") -> Path:
    """Write payload + provenance. Never overwrites: a second fetch the same
    second gets a numeric suffix."""
    day = fetched_at.date().isoformat()
    folder = root / "borsdata" / day / endpoint
    folder.mkdir(parents=True, exist_ok=True)
    body = json.dumps(payload, ensure_ascii=False, sort_keys=True)
    digest = hashlib.sha256(body.encode()).hexdigest()
    stamp = fetched_at.strftime("%H%M%S")
    path = folder / f"{name}_{stamp}.json"
    n = 1
    while path.exists():
        path = folder / f"{name}_{stamp}_{n}.json"
        n += 1
    meta = {"request": request, "fetched_at": fetched_at.isoformat(), "sha256": digest, "source": source}
    path.write_text(json.dumps({"meta": meta, "payload": payload}, ensure_ascii=False, indent=1))
    return path


SCHEMA_SQL = f"""
CREATE TABLE IF NOT EXISTS instruments (
  ins_id INTEGER, name VARCHAR, ticker VARCHAR, isin VARCHAR, market_id INTEGER,
  country_id INTEGER, sector_id INTEGER, branch_id INTEGER, listing_date DATE,
  snapshot_date DATE, fetched_at TIMESTAMP, raw JSON);
CREATE TABLE IF NOT EXISTS reports (
  ins_id INTEGER, report_type VARCHAR,
  {", ".join(f"{f} {'VARCHAR' if f in ('currency',) else 'DATE' if f.endswith('_date') else 'BOOLEAN' if f == 'broken_fiscal_year' else 'INTEGER' if f in ('year','period') else 'DOUBLE'}" for f in REPORT_FIELDS)},
  source VARCHAR, snapshot_date DATE, fetched_at TIMESTAMP, raw JSON);
CREATE TABLE IF NOT EXISTS prices (
  ins_id INTEGER, date DATE, open DOUBLE, high DOUBLE, low DOUBLE, close DOUBLE, volume DOUBLE,
  source VARCHAR, snapshot_date DATE, fetched_at TIMESTAMP);
CREATE TABLE IF NOT EXISTS splits (
  ins_id INTEGER, split_date DATE, split_type VARCHAR, ratio VARCHAR,
  snapshot_date DATE, fetched_at TIMESTAMP, raw JSON);
CREATE TABLE IF NOT EXISTS report_calendar (
  ins_id INTEGER, release_date DATE, report_type VARCHAR, snapshot_date DATE, fetched_at TIMESTAMP);
CREATE TABLE IF NOT EXISTS insider_holdings (
  ins_id INTEGER, raw JSON, classification VARCHAR, snapshot_date DATE, fetched_at TIMESTAMP);
CREATE TABLE IF NOT EXISTS kpi_map (
  kpi_id INTEGER, name_en VARCHAR, name_sv VARCHAR, format VARCHAR, is_string BOOLEAN,
  snapshot_date DATE, fetched_at TIMESTAMP, raw JSON);
CREATE TABLE IF NOT EXISTS kpi_history (
  ins_id INTEGER, kpi_id INTEGER, report_type VARCHAR, price_type VARCHAR, year INTEGER,
  period INTEGER, value DOUBLE, snapshot_date DATE, fetched_at TIMESTAMP);
CREATE TABLE IF NOT EXISTS validation_results (
  run_id VARCHAR, ins_id INTEGER, ticker VARCHAR, check_id VARCHAR, severity VARCHAR,
  status VARCHAR, message VARCHAR, details JSON, snapshot_date DATE, run_at TIMESTAMP);
ALTER TABLE validation_results ADD COLUMN IF NOT EXISTS run_kind VARCHAR;

CREATE TABLE IF NOT EXISTS universe (
  ins_id INTEGER, ticker VARCHAR, name VARCHAR, isin VARCHAR, market_id INTEGER, market VARCHAR,
  sector_id INTEGER, country_id INTEGER, price_currency VARCHAR, report_currency VARCHAR,
  snapshot_date DATE, fetched_at TIMESTAMP);
CREATE TABLE IF NOT EXISTS kpi_screen (
  kpi_id INTEGER, calc_group VARCHAR, calc VARCHAR, ins_id INTEGER, value DOUBLE, text VARCHAR,
  snapshot_date DATE, fetched_at TIMESTAMP);
CREATE TABLE IF NOT EXISTS stage_runs (
  run_id VARCHAR, stage VARCHAR, ticker VARCHAR, ins_id INTEGER, started_at TIMESTAMP, ended_at TIMESTAMP,
  duration_s DOUBLE, borsdata_calls INTEGER, llm_model VARCHAR, input_tokens INTEGER, output_tokens INTEGER,
  cost_usd DOUBLE, status VARCHAR, note VARCHAR);

CREATE OR REPLACE VIEW reports_latest AS
  SELECT * EXCLUDE (rn) FROM (
    SELECT *, row_number() OVER (PARTITION BY ins_id, report_type, year, period
                                 ORDER BY fetched_at DESC) AS rn FROM reports) WHERE rn = 1;
CREATE OR REPLACE VIEW prices_latest AS
  SELECT * EXCLUDE (rn) FROM (
    SELECT *, row_number() OVER (PARTITION BY ins_id, date ORDER BY fetched_at DESC) AS rn
    FROM prices) WHERE rn = 1;
CREATE OR REPLACE VIEW kpi_map_latest AS
  SELECT * EXCLUDE (rn) FROM (
    SELECT *, row_number() OVER (PARTITION BY kpi_id ORDER BY fetched_at DESC) AS rn
    FROM kpi_map) WHERE rn = 1;
"""


class Store:
    def __init__(self, db_path: Path | str = ":memory:", raw_root: Path | None = None) -> None:
        if db_path != ":memory:":
            Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.con = duckdb.connect(str(db_path))
        self.con.execute(SCHEMA_SQL)
        self.raw_root = raw_root

    def close(self) -> None:
        self.con.close()

    def _many(self, sql: str, rows: list[list]) -> int:
        if rows:
            self.con.executemany(sql, rows)
        return len(rows)

    def add_instrument(self, inst: dict, snapshot_date: dt.date, fetched_at: dt.datetime) -> None:
        self.con.execute(
            "INSERT INTO instruments VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            [inst.get("insId"), inst.get("name"), inst.get("ticker"), inst.get("isin"),
             inst.get("marketId"), inst.get("countryId"), inst.get("sectorId"), inst.get("branchId"),
             (inst.get("listingDate") or "")[:10] or None, snapshot_date, fetched_at, json.dumps(inst)],
        )

    def add_reports(self, ins_id: int, report_type: str, rows: list[dict], snapshot_date: dt.date,
                    fetched_at: dt.datetime, source: str = "borsdata_rest") -> int:
        cols = ["ins_id", "report_type", *REPORT_FIELDS, "source", "snapshot_date", "fetched_at", "raw"]
        sql = f"INSERT INTO reports ({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))})"
        for raw in rows:
            n = normalize_report(raw)
            self.con.execute(sql, [ins_id, report_type, *[n[f] for f in REPORT_FIELDS], source,
                                   snapshot_date, fetched_at, json.dumps(raw)])
        return len(rows)

    def add_prices(self, ins_id: int, rows: list[dict], snapshot_date: dt.date,
                   fetched_at: dt.datetime, source: str = "borsdata_rest") -> int:
        return self._many(
            "INSERT INTO prices VALUES (?,?,?,?,?,?,?,?,?,?)",
            [[ins_id, r["d"][:10], r.get("o"), r.get("h"), r.get("l"), r.get("c"), r.get("v"),
              source, snapshot_date, fetched_at] for r in rows],
        )

    def add_splits(self, rows: list[dict], snapshot_date: dt.date, fetched_at: dt.datetime) -> int:
        return self._many(
            "INSERT INTO splits VALUES (?,?,?,?,?,?,?)",
            [[r.get("instrumentId"), (r.get("splitDate") or "")[:10] or None, r.get("splitType"),
              str(r.get("ratio")), snapshot_date, fetched_at, json.dumps(r)] for r in rows],
        )

    def add_report_calendar(self, ins_id: int, rows: list[dict], snapshot_date: dt.date,
                            fetched_at: dt.datetime) -> int:
        return self._many(
            "INSERT INTO report_calendar VALUES (?,?,?,?,?)",
            [[ins_id, r["releaseDate"][:10], r.get("reportType"), snapshot_date, fetched_at] for r in rows],
        )

    def add_insider_holdings(self, ins_id: int, rows: list[dict], snapshot_date: dt.date,
                             fetched_at: dt.datetime) -> int:
        # Stored as given. Entries are never interpreted; anything without a
        # clear transaction type stays "unclassified" (CLAUDE.md, Duni case).
        return self._many(
            "INSERT INTO insider_holdings VALUES (?,?,?,?,?)",
            [[ins_id, json.dumps(r), "unclassified", snapshot_date, fetched_at] for r in rows],
        )

    def add_kpi_map(self, rows: list[dict], snapshot_date: dt.date, fetched_at: dt.datetime) -> int:
        return self._many(
            "INSERT INTO kpi_map VALUES (?,?,?,?,?,?,?,?)",
            [[r.get("kpiId"), r.get("nameEn"), r.get("nameSv"), r.get("format"), r.get("isString"),
              snapshot_date, fetched_at, json.dumps(r)] for r in rows],
        )

    def add_kpi_history(self, ins_id: int, kpi_id: int, report_type: str, price_type: str,
                        rows: list[dict], snapshot_date: dt.date, fetched_at: dt.datetime) -> int:
        return self._many(
            "INSERT INTO kpi_history VALUES (?,?,?,?,?,?,?,?,?)",
            [[ins_id, kpi_id, report_type, price_type, r.get("y"), r.get("p"), r.get("v"),
              snapshot_date, fetched_at] for r in rows],
        )

    def add_universe(self, rows: list[dict], markets: dict[int, str], snapshot_date: dt.date,
                     fetched_at: dt.datetime) -> int:
        return self._many(
            "INSERT INTO universe VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            [[r["insId"], r.get("ticker"), r.get("name"), r.get("isin"), r.get("marketId"),
              markets.get(r.get("marketId")), r.get("sectorId"), r.get("countryId"),
              r.get("stockPriceCurrency"), r.get("reportCurrency"), snapshot_date, fetched_at] for r in rows],
        )

    def add_kpi_screen(self, kpi_id: int, calc_group: str, calc: str, rows: list[dict],
                       snapshot_date: dt.date, fetched_at: dt.datetime) -> int:
        return self._many(
            "INSERT INTO kpi_screen VALUES (?,?,?,?,?,?,?,?)",
            [[kpi_id, calc_group, calc, r["i"], r.get("n"), r.get("s"), snapshot_date, fetched_at] for r in rows],
        )

    def add_stage_run(self, r: dict) -> None:
        cols = ["run_id", "stage", "ticker", "ins_id", "started_at", "ended_at", "duration_s", "borsdata_calls",
                "llm_model", "input_tokens", "output_tokens", "cost_usd", "status", "note"]
        self.con.execute(f"INSERT INTO stage_runs ({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))})",
                         [r.get(c) for c in cols])

    # -- reads used by validation -------------------------------------------

    def latest_reports(self, ins_id: int, report_type: str) -> list[dict]:
        cur = self.con.execute(
            "SELECT * EXCLUDE (raw) FROM reports_latest WHERE ins_id = ? AND report_type = ? "
            "ORDER BY year, period", [ins_id, report_type])
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]

    def latest_prices(self, ins_id: int) -> list[dict]:
        cur = self.con.execute(
            "SELECT date, close FROM prices_latest WHERE ins_id = ? ORDER BY date", [ins_id])
        return [{"date": d, "close": c} for d, c in cur.fetchall()]

    def splits_for(self, ins_id: int) -> list[dict]:
        cur = self.con.execute(
            "SELECT DISTINCT split_date, split_type, ratio FROM splits WHERE ins_id = ?", [ins_id])
        return [{"date": d, "type": t, "ratio": r} for d, t, r in cur.fetchall()]

    def report_calendar_for(self, ins_id: int) -> list[dict]:
        cur = self.con.execute(
            "SELECT DISTINCT release_date, report_type FROM report_calendar WHERE ins_id = ? "
            "ORDER BY release_date", [ins_id])
        return [{"release_date": d, "report_type": t} for d, t in cur.fetchall()]

    def kpi_ids_used(self, ins_id: int) -> set[int]:
        return {r[0] for r in self.con.execute(
            "SELECT DISTINCT kpi_id FROM kpi_history WHERE ins_id = ?", [ins_id]).fetchall()}

    def kpi_ids_mapped(self) -> set[int]:
        return {r[0] for r in self.con.execute(
            "SELECT kpi_id FROM kpi_map_latest WHERE name_en IS NOT NULL").fetchall()}

    def add_validation_results(self, rows: list[dict]) -> None:
        # run_kind: "raw" or "corrected" (NULL on rows written before it existed).
        return self._many(
            "INSERT INTO validation_results (run_id, ins_id, ticker, check_id, severity, status, "
            "message, details, snapshot_date, run_at, run_kind) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            [[r["run_id"], r["ins_id"], r["ticker"], r["check_id"], r["severity"], r["status"],
              r["message"], json.dumps(r["details"], default=str), r["snapshot_date"], r["run_at"],
              r.get("run_kind")]
             for r in rows],
        )
