"""Sourced corrections to Börsdata report rows.

Raw data is never changed. `companies/<ticker>/corrections.yaml` lists
corrections; `apply_corrections` returns corrected copies of the report rows
for the corrected validation run, with every changed field tagged with the
correction id in `row["_corrections"]`.

Types:
- relabel_currency: scope {from, to, report_types, periods: all | [labels]}.
  Changes the `currency` label, which covers the money and per-share fields.
- override_value: scope {report_type, period, field, value, currency, unit}.
  The value must equal a reference.yaml fact for that field and period. If
  the row's label (after relabels) differs from the override currency, the
  value is converted with the raw V1 implied rate for that period, and the
  rate is recorded.

A correction is stale, and is not applied, when the raw data no longer needs
it: a relabel whose periods all pass raw V1, or an override whose raw value
already equals the corrected value.
"""

from __future__ import annotations

import copy
import datetime as dt
import re
from pathlib import Path
from typing import Any, Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, model_validator

from src.ingest.store import REPORT_FIELDS

ReportType = Literal["year", "r12", "quarter"]
Unit = Literal["units", "thousands", "millions", "billions"]
UNIT_TO_MILLIONS = {"units": 1e-6, "thousands": 1e-3, "millions": 1.0, "billions": 1e3}
PER_SHARE = {"earnings_per_share", "dividend"}
NON_VALUE_FIELDS = {"year", "period", "currency", "currency_ratio", "broken_fiscal_year",
                    "report_start_date", "report_end_date", "report_date"}
STALE_TOL = 0.001  # raw value within 0.1% of the corrected value: nothing to correct (V3 identity uses 1%)
_PERIOD_RE = {"year": r"FY\d{4}", "quarter": r"Q[1-4]-\d{4}", "r12": r"Q[1-4]-\d{4}"}


class CorrectionsError(ValueError):
    pass


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", populate_by_name=True)


class RelabelScope(_Strict):
    from_: str = Field(alias="from", min_length=3, max_length=3)
    to: str = Field(min_length=3, max_length=3)
    report_types: list[ReportType] = Field(min_length=1)
    periods: Literal["all"] | list[str]


class OverrideScope(_Strict):
    report_type: ReportType
    period: str
    field: str
    value: float
    currency: str | None
    unit: Unit

    @model_validator(mode="after")
    def _check(self) -> "OverrideScope":
        if self.field not in REPORT_FIELDS or self.field in NON_VALUE_FIELDS:
            raise ValueError(f"field {self.field!r} cannot be overridden")
        if not re.fullmatch(_PERIOD_RE[self.report_type], self.period):
            raise ValueError(f"period {self.period!r} does not fit report_type {self.report_type}")
        return self


class DowngradeScope(_Strict):
    """Turn a check's failure for the listed periods into a warning. No data
    values change. Only V3 (per-period failures) is supported."""

    check: Literal["V3"]
    periods: list[str] = Field(min_length=1)


class Correction(_Strict):
    id: str = Field(min_length=1)
    type: Literal["relabel_currency", "override_value", "downgrade_to_warning"]
    scope: RelabelScope | OverrideScope | DowngradeScope
    reason: str = Field(min_length=1)
    source_id: str = Field(min_length=1)
    page: int | None = None
    # Further sources the reason cites; each must exist in reference.yaml.
    also_sources: list[str] = Field(default_factory=list)
    added: dt.date
    added_by: str = Field(min_length=1)
    note: str | None = None

    @model_validator(mode="before")
    @classmethod
    def _scope_by_type(cls, data: Any) -> Any:
        if isinstance(data, dict) and isinstance(data.get("scope"), dict):
            model = {"relabel_currency": RelabelScope, "override_value": OverrideScope,
                     "downgrade_to_warning": DowngradeScope}.get(data.get("type"))
            if model is not None:
                data = {**data, "scope": model.model_validate(data["scope"])}
        return data


def _to_common(value: float, field: str, unit: str) -> float:
    return value if field in PER_SHARE else value * UNIT_TO_MILLIONS[unit]


def label(report_type: str, row: dict) -> str:
    return f"FY{row['year']}" if report_type == "year" else f"Q{row['period']}-{row['year']}"


def load_corrections(ticker: str, reference: dict | None, companies_dir: Path) -> list[Correction]:
    path = companies_dir / ticker / "corrections.yaml"
    if not path.exists():
        return []
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return parse_corrections(data.get("corrections", []), reference, where=str(path))


def parse_corrections(entries: list[dict], reference: dict | None, where: str = "corrections") -> list[Correction]:
    try:
        items = [Correction.model_validate(e) for e in entries]
    except Exception as exc:  # pydantic.ValidationError
        raise CorrectionsError(f"{where}: {exc}") from None
    sources = {s["source_id"] for s in (reference or {}).get("sources", [])}
    facts = (reference or {}).get("facts", [])
    seen: set[str] = set()
    for c in items:
        if c.id in seen:
            raise CorrectionsError(f"{where}: duplicate correction id {c.id}")
        seen.add(c.id)
        for sid in (c.source_id, *c.also_sources):
            if sid not in sources:
                raise CorrectionsError(f"{where}: {c.id} cites source_id {sid!r}, "
                                       "which is not in reference.yaml sources")
        if isinstance(c.scope, OverrideScope):
            s = c.scope
            want = _to_common(s.value, s.field, s.unit)
            match = [f for f in facts
                     if f["name"] == s.field and f.get("period") == s.period
                     and f.get("currency") == s.currency and f.get("value") is not None
                     and abs(_to_common(float(f["value"]), s.field, f["unit"]) - want) <= 1e-9 * max(1.0, abs(want))]
            if not match:
                raise CorrectionsError(f"{where}: {c.id} overrides {s.field} {s.period} with {s.value} "
                                       f"{s.currency}, which does not equal any reference.yaml fact")
    return items


def _v1_period_ok(raw_v1: Any, periods: set[str] | None) -> bool:
    """True if raw V1 has comparisons in these periods (None = all) and all pass."""
    comps = [c for c in (raw_v1.details.get("comparisons") or [])
             if periods is None or c["period"] in periods]
    return bool(comps) and all(c.get("ok") for c in comps)


def apply_corrections(rows: dict[str, list[dict]], corrections: list[Correction], raw_v1: Any,
                      rates: dict[str, float]) -> tuple[dict[str, list[dict]], list[dict]]:
    """Return corrected copies of `rows` ({report_type: [row]}) and a report
    per correction: status applied / stale / not_applied, with the changes."""
    out = {rt: [copy.deepcopy(r) for r in rs] for rt, rs in rows.items()}
    report = []
    # Relabels first; downgrades act on check results, not rows (see apply_downgrades).
    ordered = sorted((c for c in corrections if c.type != "downgrade_to_warning"),
                     key=lambda c: c.type != "relabel_currency")
    for c in ordered:
        entry: dict[str, Any] = {"id": c.id, "type": c.type, "source_id": c.source_id, "changes": []}
        if isinstance(c.scope, RelabelScope):
            s = c.scope
            periods = None if s.periods == "all" else set(s.periods)
            targets = [(rt, r) for rt in s.report_types for r in out.get(rt, [])
                       if r.get("currency") == s.from_ and (periods is None or label(rt, r) in periods)]
            if not targets:
                entry.update(status="stale", why=f"no rows labelled {s.from_} in scope")
            elif _v1_period_ok(raw_v1, periods):
                entry.update(status="stale", why="raw V1 passes for these periods")
            else:
                for rt, r in targets:
                    r["currency"] = s.to
                    r.setdefault("_corrections", {}).setdefault("currency", []).append(c.id)
                    entry["changes"].append({"report_type": rt, "period": label(rt, r), "field": "currency",
                                             "old": s.from_, "new": s.to})
                entry["status"] = "applied"
        else:
            s = c.scope
            row = next((r for r in out.get(s.report_type, []) if label(s.report_type, r) == s.period), None)
            if row is None:
                entry.update(status="stale", why=f"no {s.report_type} row for {s.period}")
                report.append(entry)
                continue
            new = _to_common(s.value, s.field, s.unit)
            rate = None
            if s.currency is not None and row.get("currency") != s.currency:
                rate = rates.get(s.period)
                if rate is None:
                    entry.update(status="not_applied",
                                 why=f"row is labelled {row.get('currency')} and V1 has no implied rate for {s.period}")
                    report.append(entry)
                    continue
                new *= rate
            old = row.get(s.field)
            if old is not None and abs(old - new) <= STALE_TOL * abs(new):
                entry.update(status="stale", why=f"raw value {old} already equals {new:.6g}")
            else:
                row[s.field] = new
                row.setdefault("_corrections", {}).setdefault(s.field, []).append(c.id)
                entry["changes"].append({"report_type": s.report_type, "period": s.period, "field": s.field,
                                         "old": old, "new": new, "company_value": s.value,
                                         "company_currency": s.currency, "rate": rate,
                                         "rate_source": "raw V1 implied_rate_by_period" if rate else None})
                entry["status"] = "applied"
        report.append(entry)
    return out, report


def touched_fields(report: list[dict]) -> dict[str, set[str]]:
    """{correction id: fields it changed} for applied corrections."""
    return {e["id"]: {ch["field"] for ch in e["changes"]} for e in report if e["status"] == "applied"}


def apply_downgrades(results: list[Any], corrections: list[Correction]) -> tuple[list[Any], list[dict]]:
    """Downgrade the scoped periods' failures of a check (in the corrected
    run) to a warning. If only downgraded periods failed, the check becomes a
    warning; other failures still block. A downgrade whose periods no longer
    fail is stale and does nothing."""
    from src.validate.checks import CheckResult

    out = list(results)
    report = []
    for c in (c for c in corrections if c.type == "downgrade_to_warning"):
        s = c.scope
        entry: dict[str, Any] = {"id": c.id, "type": c.type, "source_id": c.source_id, "changes": []}
        i = next((k for k, r in enumerate(out) if r.check_id == s.check), None)
        r = out[i] if i is not None else None
        failures = list((r.details.get("failures") or []) if r is not None and r.status == "fail" else [])
        hit = [f for f in failures if f.split(":")[0] in s.periods]
        if not hit:
            entry.update(status="stale", why=f"{s.check} does not fail for {', '.join(s.periods)}")
            report.append(entry)
            continue
        rest = [f for f in failures if f not in hit]
        details = {**r.details, "failures": rest, "downgraded": hit,
                   "downgraded_by": [*r.details.get("downgraded_by", []), c.id]}
        tag = f"[downgraded to warning by {c.id}]"
        if rest:
            new = CheckResult(r.check_id, r.name, r.severity, "fail",
                              "; ".join(rest[:5]) + f"; warning: {'; '.join(hit)} {tag}", details)
        else:
            new = CheckResult(r.check_id, r.name, "warn", "warn", f"{'; '.join(hit)} {tag}", details)
        out[i] = new
        entry["changes"] = [{"check": s.check, "period": f.split(":")[0], "field": "status",
                             "old": "fail", "new": "warn"} for f in hit]
        entry["status"] = "applied"
        report.append(entry)
    return out, report
