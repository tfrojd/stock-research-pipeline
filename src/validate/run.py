"""Build a validation snapshot from DuckDB and run the checks."""

from __future__ import annotations

import datetime as dt
import uuid
from dataclasses import dataclass, field, replace
from pathlib import Path

import yaml

from src.ingest.store import Store
from src.validate.checks import CheckResult, Snapshot, implied_fx, is_blocked, run_all
from src.validate.corrections import apply_corrections, apply_downgrades, load_corrections, touched_fields

ROOT = Path(__file__).resolve().parents[2]


def company_file(ticker: str, name: str, companies_dir: Path) -> Path:
    """A company's input file. Companies without a current analysis are kept in archive/companies/."""
    path = companies_dir / ticker / name
    return path if path.exists() or companies_dir != ROOT / "companies" else ROOT / "archive" / "companies" / ticker / name


def load_reference(ticker: str, companies_dir: Path = ROOT / "companies") -> dict | None:
    path = company_file(ticker, "reference.yaml", companies_dir)
    if not path.exists():
        return None
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def build_snapshot(store: Store, ins_id: int, ticker: str, as_of: dt.date,
                   reference: dict | None) -> Snapshot:
    return Snapshot(
        ticker=ticker, ins_id=ins_id, as_of=as_of,
        year_reports=store.latest_reports(ins_id, "year"),
        quarter_reports=store.latest_reports(ins_id, "quarter"),
        prices=store.latest_prices(ins_id),
        splits=store.splits_for(ins_id),
        calendar=store.report_calendar_for(ins_id),
        kpi_ids_used=store.kpi_ids_used(ins_id),
        kpi_ids_mapped=store.kpi_ids_mapped(),
        reference=reference,
        listing_currency=(reference or {}).get("price_currency"),
    )


# Fields each check reads; a correction "explains" a raw failure only if it
# changed one of them. Checks not listed read any report field.
CHECK_FIELDS: dict[str, set[str]] = {
    "V1": {"currency", "earnings_per_share", "profit_to_equity_holders"},
    "V2": {"revenues", "total_assets", "total_equity", "cash_and_equivalents", "number_of_shares"},
    "V3": {"earnings_per_share", "number_of_shares", "profit_to_equity_holders",
           "total_assets", "total_liabilities_and_equity"},
    "V4": {"currency", "net_debt"},
}


@dataclass
class ValidationRun:
    run_id: str
    raw: list[CheckResult]
    corrected: list[CheckResult]
    corrections: list[dict] = field(default_factory=list)
    corrected_years: list[dict] = field(default_factory=list)   # year rows after corrections (for triage inputs)
    corrected_quarters: list[dict] = field(default_factory=list)

    @property
    def blocked(self) -> bool:
        return is_blocked(self.corrected)


def corrections_check(report: list[dict]) -> CheckResult:
    cid, name = "VC", "Corrections"
    if not report:
        return CheckResult(cid, name, "warn", "skip", "No corrections defined")
    applied = [e["id"] for e in report if e["status"] == "applied"]
    other = [e for e in report if e["status"] != "applied"]
    details = {"corrections": report}
    if other:
        msg = "; ".join(f"{'stale correction' if e['status'] == 'stale' else 'not applied'} "
                        f"{e['id']}: {e['why']}" for e in other)
        if applied:
            msg += f". Applied: {', '.join(applied)}"
        return CheckResult(cid, name, "warn", "warn", msg, details)
    return CheckResult(cid, name, "warn", "pass", f"Applied: {', '.join(applied)}", details)


def _merge(raw: CheckResult, corr: CheckResult, touched: dict[str, set[str]]) -> CheckResult:
    """Mark a raw failure that the corrections explain as `corrected`. A check
    downgraded to a warning stays `warn` (it is not resolved), with the row
    corrections that explain its other raw failures listed."""
    if raw.status != "fail" or corr.status not in ("pass", "warn"):
        return corr
    fields = CHECK_FIELDS.get(corr.check_id)
    ids = sorted(i for i, fs in touched.items() if fields is None or fs & fields)
    if corr.details.get("downgraded_by"):
        details = {**corr.details, "correction_ids": sorted(ids + corr.details["downgraded_by"]),
                   "raw_status": raw.status, "raw_message": raw.message}
        msg = corr.message + (f"; other raw failures explained by {', '.join(ids)}" if ids else "")
        return CheckResult(corr.check_id, corr.name, corr.severity, "warn", msg, details)
    if not ids:
        return corr
    details = {**corr.details, "correction_ids": ids, "raw_status": raw.status,
               "raw_message": raw.message, "after_corrections_status": corr.status}
    return CheckResult(corr.check_id, corr.name, corr.severity, "corrected",
                       f"{corr.message} [raw failure explained by {', '.join(ids)}]", details)


def validate(store: Store, ins_id: int, ticker: str, as_of: dt.date,
             reference: dict | None = None, companies_dir: Path = ROOT / "companies") -> ValidationRun:
    """Run the checks on raw data, then on corrected data. Blocking is
    decided by the corrected run. Both runs go to validation_results."""
    if reference is None:
        reference = load_reference(ticker, companies_dir)
    corrections = load_corrections(ticker, reference, company_file(ticker, "corrections.yaml", companies_dir).parents[1])
    raw_snap = build_snapshot(store, ins_id, ticker, as_of, reference)
    raw = run_all(raw_snap)

    rows = {"year": raw_snap.year_reports, "quarter": raw_snap.quarter_reports}
    fixed, report = apply_corrections(rows, corrections, raw[0], implied_fx(raw[0]))
    corr_snap = replace(raw_snap, year_reports=fixed["year"], quarter_reports=fixed["quarter"])
    touched = touched_fields(report)
    by_raw = {r.check_id: r for r in raw}
    downgraded, d_report = apply_downgrades(run_all(corr_snap), corrections)
    corrected = [_merge(by_raw[r.check_id], r, touched) for r in downgraded]
    report = report + d_report
    corrected.append(corrections_check(report))

    run_id = f"{ticker}-{as_of.isoformat()}-{uuid.uuid4().hex[:8]}"
    now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
    store.add_validation_results([
        {"run_id": run_id, "run_kind": kind, "ins_id": ins_id, "ticker": ticker, "check_id": r.check_id,
         "severity": r.severity, "status": r.status, "message": r.message, "details": r.details,
         "snapshot_date": as_of, "run_at": now}
        for kind, results in (("raw", raw), ("corrected", corrected)) for r in results
    ])
    return ValidationRun(run_id, raw, corrected, report, corrected_years=fixed["year"], corrected_quarters=fixed["quarter"])


def format_results(ticker: str, results: list[CheckResult], kind: str | None = None) -> str:
    head = f"Validation for {ticker}" + (f" ({kind})" if kind else "")
    lines = [f"{head}: {'BLOCKED' if is_blocked(results) else 'not blocked'}"]
    for r in results:
        lines.append(f"  {r.check_id:<3} {r.status.upper():<9} [{r.severity}] {r.name}: {r.message}")
    return "\n".join(lines)
