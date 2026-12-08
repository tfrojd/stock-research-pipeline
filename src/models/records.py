"""Build companies/<ticker>/record.json from model_inputs.yaml + record_meta.yaml.

The model supplies scenarios, valuation and sensitivities (computed, never
typed in). record_meta.yaml supplies what the run doc says in words: gates,
margin-of-safety rationale, macro/binary flags, triggers, claims, unknowns.

    uv run python -m src.models.records            # all companies with both files
    uv run python -m src.models.records DUNI HACK
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

from src.analysis.schemas.record import SCHEMA_VERSION, STEPS, CompanyRecord, Gate
from src.models import mine as mine_model
from src.models import scenario as pe_model
from src.models.scenario import load_any

ROOT = Path(__file__).resolve().parents[2]
COMPANIES = ROOT / "companies"

PASS = {"pass", "good", "complete", "set up", "strong"}
CONDITIONAL = {"conditional", "caution", "unresolved"}
STOP = {"stop", "narrow stop", "fail for a buyer"}


def map_gate(status_text: str, finding: str | None, date=None, stop_type: str | None = None) -> Gate:
    """Run-doc step result -> Gate. 'Pass, with ...' / 'Good, with flags' pass,
    with the finding as the reason. A stop is a valuation stop unless
    `stop_type` says otherwise (pipeline runs give it as a fourth element)."""
    t = status_text.strip().lower()
    head = t.split(",")[0].strip()
    if t == "not run":
        return Gate(status="not_run", reason=finding, date=date)
    if t in STOP:
        return Gate(status="stop", stop_type=stop_type or "valuation", reason=finding, date=date)
    if head in PASS:
        return Gate(status="pass", reason=finding, date=date)
    if head in CONDITIONAL:
        return Gate(status="conditional", reason=finding, date=date)
    raise ValueError(f"unknown step result {status_text!r}")


def build_record(ticker: str, companies: Path = COMPANIES, run: str | None = None,
                 red_team: bool = True) -> CompanyRecord:
    """`red_team` False leaves out a separate red team (red_team.json).
    `run` (e.g. "2026-12-01") reads companies/<ticker>/runs/<run>/ instead of companies/<ticker>/,
    for companies whose Phase 1 record must stay unchanged."""
    d = companies / ticker / "runs" / run if run else companies / ticker
    m = load_any(d / "model_inputs.yaml")
    meta = yaml.safe_load((d / "record_meta.yaml").read_text(encoding="utf-8"))
    mod = mine_model if getattr(m, "model", "pe") == "mine" else pe_model
    frag = mod.record_fragments(m, xlsx_path=f"companies/{ticker}/{'runs/' + run + '/' if run else ''}model.xlsx")
    val = frag["valuation"]
    val.margin_of_safety.rationale = meta["margin_of_safety"]["rationale"]
    val.margin_of_safety.drivers = meta["margin_of_safety"].get("drivers", {})

    gates = {s: Gate(status="not_run", reason="not transcribed") for s in STEPS}
    for step, status, finding, *rest in meta["gates"]:
        # A rerun keeps the original date on every finding it did not redo.
        date = meta["carried_from"] if "carried_from" in meta and step not in (9, 10) else m.analysis_date
        gates[f"step{step}"] = map_gate(status, finding, date, rest[0] if rest else None)

    src_id = meta["source"]["source_id"]
    triggers = [dict(t) for t in meta.get("triggers", [])]
    triggers.append({"type": "price_below", "value": val.decision_price, "currency": val.currency})
    rec = CompanyRecord(
        schema_version="0.7.0" if any(s.exit_multiple_cap for s in frag["scenarios"]) else
        "0.6.0" if val.net_cash_per_share is not None else SCHEMA_VERSION,
        record_id=f"{ticker}-{m.analysis_date.isoformat()}",
        instrument={**meta["instrument"], "ticker": ticker},
        analysis_date=m.analysis_date,
        data_cutoff=meta.get("data_cutoff", m.analysis_date),
        price={"value": m.price, "currency": m.currency, "date": meta["price_date"], "source_id": src_id},
        fx=meta.get("fx"),
        gates=gates,
        macro_binary_flags=meta.get("macro_binary_flags", []),
        risks=meta.get("risks", []),
        triggers=triggers,
        sources=[meta["source"], *meta.get("extra_sources", [])],
        facts=meta.get("facts", []),
        claims=meta.get("claims", []),
        unknowns=meta.get("unknowns", []),
        monitoring_checks=meta.get("monitoring_checks", []),
        qualitative_checks=meta.get("qualitative_checks", []),
        monitoring_note=meta.get("monitoring_note"),
        decision=meta.get("decision"),
        **{k: meta[k] for k in ("red_team", "run_meta", "validation", "snapshot_id") if k in meta},
        **frag,
    )
    rt = d / "red_team.json"
    return with_red_team(rec, json.loads(rt.read_text(encoding="utf-8"))) if red_team and rt.exists() else rec


def with_red_team(rec: CompanyRecord, saved: dict) -> CompanyRecord:
    """Put a separate red-team call (src/analysis/red_team.py) into the record, in place of the same-session one."""
    from src.analysis.red_team import record_sha

    if saved["record_sha256"] != record_sha(rec):
        raise ValueError(f"{rec.record_id}: red_team.json reviewed another version of this record; "
                         f"rerun src.analysis.red_team for {rec.instrument.ticker}")
    reply = {k: v for k, v in saved["reply"].items() if k != "record_id"}
    data = json.loads(rec.model_dump_json())
    data["red_team"] = {**reply, "model": saved["model"], "backend": saved["backend"], "run_date": saved["run_date"],
                        "fresh_context": True, "numbers_not_in_input": saved["numbers_not_in_input"],
                        "changes_made": "None. The scenarios are as they were before this review."}
    data["gates"]["step10"] = {"status": "pass", "date": saved["run_date"], "model": saved["model"],
                               "reason": "Red team complete (separate call, fresh context): " + reply["strongest_case"]}
    return CompanyRecord.model_validate(data)


def write_record(ticker: str, companies: Path = COMPANIES, run: str | None = None) -> Path:
    rec = build_record(ticker, companies, run)
    out = (companies / ticker / "runs" / run if run else companies / ticker) / "record.json"
    out.write_text(json.dumps(json.loads(rec.model_dump_json(exclude_none=True)), indent=2, ensure_ascii=False) + "\n",
                   encoding="utf-8")
    return out


def tickers(companies: Path = COMPANIES) -> list[str]:
    return sorted(p.name for p in companies.iterdir()
                  if (p / "model_inputs.yaml").exists() and (p / "record_meta.yaml").exists())


def main(argv: list[str] | None = None) -> int:
    args = list(argv if argv is not None else sys.argv[1:])
    run = None
    if "--run" in args:
        i = args.index("--run")
        run = args[i + 1]
        del args[i:i + 2]
    for t in args or tickers():
        print(write_record(t, run=run))
    return 0


if __name__ == "__main__":
    sys.exit(main())
