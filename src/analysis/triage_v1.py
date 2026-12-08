"""Triage inputs for the approved screen v1 pilot (Steps 1-2).

Builds the exact runner inputs with `src.analysis.triage.build_inputs`, from:
- the v1 screen output (data/screen/<date>/screen_v1_full.json) and pilot
  shortlist (archive/docs/pilot/shortlist_v1_<date>.csv, which carries the
  short_history flag);
- a fresh validation run per company (raw and corrected, persisted to
  validation_results), whose corrected year rows feed the history, so sourced
  corrections such as a EUR->SEK relabel reach the model.

v1 factors are fractions; the code turns them into percent (suffix _pct) so the
model reads them without doing arithmetic. `ebit_ev` stays in percent under its
v0 name because `implied_perpetual_growth` expects it.

    uv run python -m src.analysis.triage_v1 --screen-date 2026-11-25 --as-of 2026-11-25 --out-date 2026-11-26
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

from src.analysis import triage as T

ROOT = Path(__file__).resolve().parents[2]

PCT = {"roic_median_5y": "roic_median_5y_pct", "roic_min_5y": "roic_min_5y_pct",
       "fcf_conversion_5y": "fcf_conversion_5y_pct", "fcf_yield_r12": "fcf_yield_r12_pct",
       "revenue_cagr_5y": "revenue_cagr_5y_pct"}
KEEP = ("f_score", "net_debt_to_ebit", "revenue_up_years", "fiscal_years", "r12_ebit", "fcf_5y_sum",
        "market_cap", "ev")
KPI_UNITS = ("*_pct and ebit_ev in percent; f_score in points (0-9); net_debt_to_ebit in times; "
             "r12_ebit, fcf_5y_sum, market_cap and ev in millions of the report currency; "
             "revenue_up_years and fiscal_years are counts")


def v1_values(factors: dict) -> dict:
    """Screen v1 factors as triage KPIs (code-side unit conversion only)."""
    out = {new: factors[old] * 100 for old, new in PCT.items() if factors.get(old) is not None}
    if factors.get("ebit_ev_r12") is not None:
        out["ebit_ev"] = factors["ebit_ev_r12"] * 100
    out.update({k: factors[k] for k in KEEP if factors.get(k) is not None})
    return out


def validation_summary(run) -> dict:
    applied = [c for c in run.corrections if c.get("status") == "applied"]
    return {"blocked": run.blocked,
            "failed": sorted(c.check_id for c in run.corrected if c.blocks),
            "warned": sorted(c.check_id for c in run.corrected if c.status == "warn"),
            "corrections_applied": [{"id": c["id"], "type": c["type"], "source_id": c["source_id"]}
                                    for c in applied]}


def build_one(company: dict, short_history: str | None, run, validation: dict | None = None) -> dict:
    row = {"ins_id": company["ins_id"], "ticker": company["ticker"], "name": company["name"],
           "market_id": company.get("market_id"), "rank": company["rank"], "score": company["score"],
           "values": v1_values(company["factors"])}
    hist = sorted(run.corrected_years, key=lambda r: r["year"])[-5:]
    inputs = T.build_inputs(row, hist, validation if validation is not None else validation_summary(run))
    inputs["screen"].update(version="v1", short_history=short_history or None)
    inputs["kpi_units"] = KPI_UNITS
    return inputs


def pilot(screen_date: str) -> list[tuple[dict, str | None]]:
    full = json.loads((ROOT / "data" / "screen" / screen_date / "screen_v1_full.json").read_text(encoding="utf-8"))
    by_id = {c["ins_id"]: c for c in full["companies"]}
    with open(ROOT / "archive" / "docs" / "pilot" / f"shortlist_v1_{screen_date}.csv", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r["in_pilot"] == "True"]
    return [(by_id[int(r["ins_id"])], r["short_history"]) for r in sorted(rows, key=lambda r: int(r["rank"]))]


def main(argv: list[str] | None = None) -> int:
    from src.ingest.store import Store
    from src.validate.run import validate

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--screen-date", required=True)
    ap.add_argument("--as-of", required=True, help="data snapshot date for validation")
    ap.add_argument("--out-date", required=True, help="run date; inputs go to data/triage/inputs/v1_<date>/")
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "db" / "pipeline.duckdb")
    args = ap.parse_args(argv)
    out = ROOT / "data" / "triage" / "inputs" / f"v1_{args.out_date}"
    out.mkdir(parents=True, exist_ok=True)
    store = Store(args.db)
    try:
        for company, sh in pilot(args.screen_date):
            run = validate(store, company["ins_id"], company["ticker"], dt.date.fromisoformat(args.as_of))
            inputs = build_one(company, sh, run)
            (out / f"{company['ins_id']}.json").write_text(
                json.dumps({"inputs": inputs, "prompt": T.build_prompt(inputs)}, ensure_ascii=False, indent=1,
                           default=str), encoding="utf-8")
            v = inputs["validation"]
            print(company["rank"], company["ticker"], "blocked" if v["blocked"] else "passed",
                  ",".join(c["id"] for c in v["corrections_applied"]) or "-")
    finally:
        store.close()
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
