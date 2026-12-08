"""Value finished full runs again with the current rules and the latest saved price. Calls no model.

    uv run python -m src.models.rerun --date 2026-12-08 --ticker NREST     # or --all

Reads config/reruns/<date>.yaml and the earlier run in archive/companies/, and writes companies/<ticker>/. Changed: analysis
date, price, required return, margin of safety, net cash, the cap on exit multiples, and every text that states them. Not
changed: growth, margins, probabilities and the findings of Steps 1-8 and 12, which keep their original date. Step 10 quotes
the red team of the earlier run and stays open until src.analysis.red_team runs.
"""

from __future__ import annotations

import argparse
import copy
import datetime as dt
import json
import sys
from pathlib import Path

import yaml

from src.models.export_xlsx import export
from src.models.records import COMPANIES, ROOT, write_record
from src.models.scenario import ModelInput, evaluate, load_any
from src.models.settings import load_settings

ARCHIVE = ROOT / "archive" / "companies"


def money(x: float) -> str:
    return f"{x:,.2f}" if x < 100 else f"{x:,.1f}"


def _raw(x):
    return x["value"] if isinstance(x, dict) else x


def rerun_inputs(old: dict, spec: dict, date: dt.date, price: float, price_date: dt.date, run_id: str,
                 pe: dict | None = None) -> dict:
    s = load_settings()
    d = copy.deepcopy(old)
    d["analysis_date"] = {"value": date, "source": run_id}
    d["price"] = {"value": price, "unit": d["currency"], "source": "BORSDATA-PRICE", "note": f"Börsdata close {price_date}"}
    for key in ("required_return", "margin_of_safety"):
        d[key] = {"value": getattr(s, key), "source": run_id, "note": "default in config/valuation.yaml"}
    if "net_cash" in spec:
        d["net_cash"] = spec["net_cash"]
    if spec.get("drop_exit_cash"):
        for sc in d["scenarios"]:
            sc.pop("extra_value_per_share", None)
    cap = exit_pe_cap(pe) if pe else None
    for sc in d["scenarios"] if cap else []:
        own = _raw(sc["exit_multiple"])
        sc["exit_multiple_before_cap"] = sc["exit_multiple"]
        sc["exit_multiple_cap"] = {"value": cap, "source": "BORSDATA-PRICE", "note": "lower of the current P/E and the median of its own history"}
        sc["exit_multiple"] = {"value": min(own, cap), "source": run_id}
    d["meta"]["sources"].append({"source_id": run_id, "type": "other", "title": f"Rerun with new defaults, {date}"})
    return d


def rerun_meta(old: dict, spec: dict, m: ModelInput, price_date: dt.date, run_id: str, old_date: dt.date,
               old_price: float, old_mos: float, old_rate: float = 0.10, red_team: dict | None = None,
               pe: dict | None = None, had_net_cash: bool = False) -> dict:
    r = copy.deepcopy(old)
    res, ccy, name = evaluate(m), m.currency, r["instrument"]["name"]
    stop = m.price > res.decision_price
    r["carried_from"], r["price_date"], r["data_cutoff"] = old_date, price_date, m.analysis_date
    r["source"].update(title=f"Börsdata daily price, {name}, close {price_date} (snapshot {m.analysis_date})",
                       retrieved=m.analysis_date)
    r["extra_sources"].append({"source_id": run_id, "type": "other",
                               "title": f"{name} rerun with new valuation defaults, {m.analysis_date} "
                                        "(config/valuation.yaml, src/models/rerun.py)"})
    finding = (f"Weighted value about {ccy} {money(res.weighted_value)} and decision price {ccy} {money(res.decision_price)} "
               f"after a {m.margin_of_safety:.0%} margin, against {ccy} {money(m.price)}.")
    gates = []
    for g in r["gates"]:
        if g[0] == 1:
            g = [1, g[1], f"{g[2]} (Written {old_date}, at {ccy} {money(old_price)} and a {old_rate:.0%} required return.)", *g[3:]]
        elif g[0] == 9:
            g = [9, "Stop", finding, "valuation"] if stop else [9, "Pass", finding]
        elif g[0] == 10:
            g = [10, "Not run", "The separate red team has not reviewed this run yet." if red_team is None else
                 f"Not repeated for this valuation. The red team reviewed the {old_date} analysis, with the same growth, margins and "
                 f"probabilities. Its case against: {red_team['reply']['strongest_case']}"]
        gates.append(g)
    r["gates"] = gates
    r["margin_of_safety"]["rationale"] = (
        f"Flat {m.margin_of_safety:.0%}, the default the owner set on 2026-12-07. The run of {old_date} used "
        f"{old_mos:.0%}.")
    drop = ["The price is ", *spec.get("drop_claims", [])]
    claims = [c for c in r["claims"] if not c["text"].startswith(tuple(drop))]
    if had_net_cash:
        cash_claim = None                                 # the earlier run states it
    elif m.net_cash:
        nc = m.net_cash
        cash = (f"Net cash of {ccy} {money(m.net_cash_per_share)} a share is added to each scenario's present value: cash "
                f"{nc.cash_m:,.1f}m less debt {nc.debt_m:,.1f}m and cash owed to others {nc.customer_cash_m:,.1f}m "
                f"({m.eps_currency}, {nc.as_of}).")
        cash_claim = {"text": cash, "tag": "INFERENCE", "source_ids": [nc.source]}
    else:
        cash_claim = {"text": f"No net cash is added to the value. {spec['no_net_cash']}", "tag": "INFERENCE",
                      "source_ids": [run_id]}
    r["claims"] = [{"text": f"The price is {ccy} {m.price:g} at the {price_date} close.", "tag": "FACT",
                    "source_ids": ["BORSDATA-PRICE"]}, *claims, *([cash_claim] if cash_claim else []), *([cap_claim(pe)] if pe and exit_pe_cap(pe) else []),
                   {"text": f"Scenario sales, margins, dividends and probabilities are those of the {old_date} run, and so are multiples below the cap.",
                    "tag": "ASSUMPTION", "source_ids": [run_id]}]
    r.pop("red_team", None)
    nxt = next((t["date"] for t in r["triggers"] if t["type"] == "report" and t.get("date")), None)
    r["decision"] = {"question_for_owner": (
        f"Step 9 stopped: decision price {ccy} {money(res.decision_price)} against {ccy} {money(m.price)} on {price_date}. "
        f"Decide whether {name} is on the watchlist with a price trigger at {ccy} {money(res.decision_price)}"
        if stop else
        f"The price of {ccy} {money(m.price)} on {price_date} is at or below the decision price of {ccy} "
        f"{money(res.decision_price)}. Read the red team's challenges, then decide what further checks {name} needs")
        + (f" and a rerun after the report on {nxt}." if stop and nxt else f" before the report on {nxt}." if nxt else ".")}
    return r


def exit_pe_cap(pe: dict) -> float | None:
    from src.analysis.full_run import exit_pe_cap as cap
    return cap(pe)


def cap_claim(pe: dict) -> dict:
    median = f"the median of its own history is {pe[pe['basis']]['median']:g}" if pe["basis"] else "its own history is too short for a median"
    return {"text": f"No exit P/E above {exit_pe_cap(pe):g} is used. The current P/E is {pe['current_trailing'] or 'not available'}, and {median}.",
            "tag": "INFERENCE", "source_ids": ["BORSDATA-PRICE"]}


def source_dir(ticker: str, spec: dict, archive: Path = ARCHIVE) -> Path:
    return archive / ticker / "runs" / str(spec["from"]) if spec.get("from") else archive / ticker


def rerun(ticker: str, spec: dict, date: dt.date, price: float, price_date: dt.date, pe: dict | None = None,
          companies: Path = COMPANIES, archive: Path = ARCHIVE) -> Path:
    src, out = source_dir(ticker, spec, archive), companies / ticker
    old_run = out / "record_meta.yaml"
    if old_run.exists() and "carried_from" not in yaml.safe_load(old_run.read_text(encoding="utf-8")):
        raise ValueError(f"{out} holds a full run, not a rerun; move it to the archive first")
    out.mkdir(parents=True, exist_ok=True)
    run_id = f"RERUN-{date}"
    old_in = yaml.safe_load((src / "model_inputs.yaml").read_text(encoding="utf-8"))
    old_meta = yaml.safe_load((src / "record_meta.yaml").read_text(encoding="utf-8"))
    head = f"# {{}} for the {date} rerun, written by src/models/rerun.py from archive/companies/{src.relative_to(archive)}/.\n"

    def dump(name: str, what: str, data: dict) -> None:
        (out / name).write_text(head.format(what) + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=118),
                                encoding="utf-8")

    dump("model_inputs.yaml", "Model inputs", rerun_inputs(old_in, spec, date, price, price_date, run_id, pe))
    m = load_any(out / "model_inputs.yaml")
    dump("record_meta.yaml", "Record metadata", rerun_meta(
        old_meta, spec, m, price_date, run_id, _raw(old_in["analysis_date"]), _raw(old_in["price"]),
        _raw(old_in["margin_of_safety"]), _raw(old_in["required_return"]),
        json.loads((src / "red_team.json").read_text(encoding="utf-8")) if (src / "red_team.json").exists() else None,
        pe, "net_cash" in old_in))
    export(m, out / "model.xlsx")
    write_record(ticker, companies)
    from src.analysis.report import write_report
    write_report(ticker, companies)
    return out


def latest_price(store, ins_id: int, date: dt.date) -> tuple[float, dt.date]:
    row = store.con.execute("SELECT close, date FROM prices_latest WHERE ins_id = ? AND date <= ? AND close IS NOT NULL "
                            "ORDER BY date DESC LIMIT 1", [ins_id, date]).fetchone()
    if row is None or (date - row[1]).days > 7:
        raise ValueError(f"no close within 7 days of {date} for ins_id {ins_id}")
    return row


def main(argv: list[str] | None = None) -> int:
    from src.analysis.pe_history import pe_history
    from src.ingest.store import Store
    from src.validate.run import load_reference, validate

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", type=dt.date.fromisoformat, required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--ticker")
    g.add_argument("--all", action="store_true")
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "db" / "pipeline.duckdb")
    args = ap.parse_args(argv)
    specs = yaml.safe_load((ROOT / "config" / "reruns" / f"{args.date}.yaml").read_text(encoding="utf-8"))
    store = Store(args.db)
    try:
        for t in specs if args.all else [args.ticker]:
            reference = load_reference(t)
            ins_id = reference["borsdata_ins_id"]
            checked = validate(store, ins_id, t, args.date, reference)
            if checked.blocked:
                raise ValueError(f"{t}: the validation gate is not clean")
            pe = pe_history(store.latest_prices(ins_id), checked.corrected_quarters, reference["price_currency"], args.date)
            print(rerun(t, specs[t], args.date, *latest_price(store, ins_id, args.date), pe))
    finally:
        store.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
