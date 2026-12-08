"""Render companies/<ticker>/report.md from record.json alone.

    uv run python -m src.analysis.report --ticker HACK
    uv run python -m src.analysis.report --all

The report states facts from the record: where the gates stopped, the
model's values and the decision price. It contains no recommendation.
Output is deterministic (no timestamps), so it can be versioned in git.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.analysis.schemas.record import CompanyRecord

ROOT = Path(__file__).resolve().parents[2]
COMPANIES = ROOT / "companies"


def num(v: float | int | None, decimals: int = 2) -> str:
    """Plain number: integers without decimals, else `decimals` places."""
    if v is None:
        return "not set"
    v = float(v)
    if v.is_integer() and abs(v) >= 1:
        return str(int(v))
    return f"{v:.{decimals}f}"


def pct(v: float | None, decimals: int = 1) -> str:
    return "not set" if v is None else f"{v * 100:.{decimals}f}%"


def _cell(text: str | None) -> str:
    return (text or "").replace("|", "/").replace("\n", " ")


def _sens_value(s) -> str:
    if s.value is None:
        return "not set"
    if s.unit and s.unit.startswith("%"):
        return pct(s.value, 2)
    return num(s.value)


def render(rec: CompanyRecord) -> str:
    ins, v, ccy = rec.instrument, rec.valuation, rec.price.currency
    out: list[str] = []
    w = out.append
    w(f"# {ins.name} ({ins.ticker})")
    w("")
    w(f"Record `{rec.record_id}` (schema {rec.schema_version}). Analysis date {rec.analysis_date}, "
      f"data cutoff {rec.data_cutoff}.")
    w(f"Price used: {ccy} {num(rec.price.value)} on {rec.price.date}. "
      f"Report currency {ins.report_currency}, price currency {ins.price_currency}.")
    if rec.fx:
        w(f"FX: {rec.fx.pair} {num(rec.fx.rate, 4)} on {rec.fx.date} (source {rec.fx.source_id}).")
    if v and v.model:
        w(f"Model: `{v.model.module}`" + (f", commit `{v.model.git_commit[:10]}`" if v.model.git_commit else "")
          + (f", workbook `{v.model.xlsx_path}`" if v.model.xlsx_path else "") + ".")
    w("")

    w("## Gates")
    w("")
    stops = [(k, g) for k, g in sorted(rec.gates.items(), key=lambda kv: int(kv[0][4:])) if g.status == "stop"]
    if stops:
        w("The run stopped at " + ", ".join(f"Step {k[4:]} ({g.stop_type})" for k, g in stops) + ".")
    else:
        w("No gate stopped the run.")
    w("")
    w("| Step | Status | Reason |")
    w("| --- | --- | --- |")
    for k, g in sorted(rec.gates.items(), key=lambda kv: int(kv[0][4:])):
        status = g.status + (f" ({g.stop_type})" if g.stop_type else "")
        w(f"| {k[4:]} | {status} | {_cell(g.reason)} |")
    w("")

    if rec.scenarios:
        w("## Scenarios")
        w("")
        w(f"| Scenario | Probability | EPS ({ccy}) | Exit | Value per share, PV ({ccy}) |")
        w("| --- | --- | --- | --- | --- |")
        for s in rec.scenarios:
            exit_ = s.exit_metric + (f" {num(s.exit_multiple, 1)}x" if s.exit_multiple is not None else "")
            if s.exit_cap_applied:
                exit_ += f" (capped, was {num(s.exit_multiple_before_cap, 1)}x)"
            w(f"| {s.name} | {pct(s.probability, 0)} | {num(s.outputs.eps)} | {exit_} | {num(s.outputs.value_pv)} |")
        w("")
        if cap := rec.scenarios[0].exit_multiple_cap:
            hit = [s.name for s in rec.scenarios if s.exit_cap_applied]
            w(f"Exit multiples are capped at {num(cap, 1)}x, the lower of the current P/E and the median of the company's own "
              f"history. The cap applied to: {', '.join(hit) or 'no scenario'}.")
            w("")
        drivers = {d.id: d for d in rec.key_drivers}
        w("Scenario inputs:")
        w("")
        names = [s.name for s in rec.scenarios]
        w("| Driver | " + " | ".join(names) + " |")
        w("| --- | " + " | ".join("---" for _ in names) + " |")
        for d in drivers:
            label = drivers[d].name + (f" ({drivers[d].unit})" if drivers[d].unit else "")
            w(f"| {_cell(label)} | " + " | ".join(num(s.inputs.get(d), 4) for s in rec.scenarios) + " |")
        w("")

    if v:
        w("## Valuation")
        w("")
        w(f"- Weighted value: {ccy} {num(v.weighted_value)}")
        if v.net_cash_per_share is not None:
            w(f"- Net cash included in that value: {ccy} {num(v.net_cash_per_share)} per share")
        w(f"- Required return: {pct(v.required_return)}")
        w(f"- Margin of safety: {pct(v.margin_of_safety.value, 0)}")
        w(f"- Decision price: {ccy} {num(v.decision_price)} (rounded to {num(v.rounding_step)})")
        rel = "above" if rec.price.value > v.decision_price else "below" if rec.price.value < v.decision_price else "at"
        w(f"- The price used ({ccy} {num(rec.price.value)}) is {rel} the decision price.")
        if v.margin_of_safety.rationale:
            w(f"- Margin of safety rationale: {v.margin_of_safety.rationale}")
        for k, txt in v.margin_of_safety.drivers.items():
            w(f"  - {k.replace('_', ' ')}: {txt}")
        w("")

    if rec.sensitivities:
        w("## Sensitivities")
        w("")
        w("| Metric | Driver | Value | Unit | Definition |")
        w("| --- | --- | --- | --- | --- |")
        for s in rec.sensitivities:
            w(f"| {s.metric} | {s.driver} | {_sens_value(s)} | {_cell(s.unit)} | {_cell(s.definition)} |")
        w("")

    if rec.macro_binary_flags:
        w("## Macro and binary flags")
        w("")
        for f in rec.macro_binary_flags:
            w(f"- {f.variable} ({f.type}): {f.treatment}")
        w("")

    if rec.facts or rec.claims:
        w("## Key facts and claims")
        w("")
        for f in rec.facts:
            unit = " ".join(x for x in (f.currency, f.unit) if x)
            where = f.source_id + (f" p{f.page}" if f.page else "")
            w(f"- {f.name}, {f.period}: {num(f.value)} {unit} [{where}]".replace("  ", " "))
        for c in rec.claims:
            where = ", ".join(c.source_ids) + (f" p{c.page}" if c.page else "")
            w(f"- {c.tag}: {c.text} [{where}]")
        w("")

    if rec.unknowns:
        w("## Unknowns")
        w("")
        for u in rec.unknowns:
            w(f"- {u.text} How to find out: {u.how_to_find_out}")
        w("")

    rt = rec.red_team
    if rt and rt.challenges:
        w("## Red team (Step 10)")
        w("")
        w(f"Run on {rt.run_date} as a separate call with no shared context (model `{rt.model}`, backend {rt.backend}, "
          f"prompt `{rt.prompt_version}`). It changes no number in this record.")
        w("")
        w(f"Strongest case against: {rt.strongest_case}")
        w("")
        w("Challenges:")
        w("")
        for c in rt.challenges:
            where = ", ".join(c.source_ids) + (f" p{c.page}" if c.page else "")
            w(f"- {c.tag}: {c.text}" + (f" [{where}]" if where else ""))
        w("")
        a, p = rt.weakest_assumption, rt.probabilities
        w(f"- Weakest assumption: {a.assumption} {a.why_weak} How to test it: {a.how_to_test}")
        view = f"should change ({p.direction.replace('_', ' ')})" if p.should_change else "no change suggested"
        w(f"- Scenario probabilities: {view}. {p.reasoning}")
        w("")
        w("What would end the thesis:")
        w("")
        for k in rt.kill_criteria:
            w(f"- {k.criterion} Where to see it: {k.where_to_see_it}")
        w("")
        if rt.numbers_not_in_input:
            w("Numbers in this review that were not found in its input, to be checked by hand: "
              + ", ".join(rt.numbers_not_in_input) + ".")
            w("")

    w("## Monitoring (Step 12)")
    w("")
    if rec.monitoring_note:
        w(rec.monitoring_note)
        w("")
    if rec.qualitative_checks:
        w("| Check | Confirms | Contradicts | Status |")
        w("| --- | --- | --- | --- |")
        for q in rec.qualitative_checks:
            w(f"| {_cell(q.check)} | {_cell(q.confirms)} | {_cell(q.contradicts)} | {q.status} |")
        w("")
    if rec.monitoring_checks:
        w("Numeric checks:")
        w("")
        w("| Metric | Field | Rule | Contradicts | Period | Status | Note |")
        w("| --- | --- | --- | --- | --- | --- | --- |")
        for c in rec.monitoring_checks:
            contra = " ".join(x for x in (
                f"below {num(c.contradicts_below)}" if c.contradicts_below is not None else "",
                f"above {num(c.contradicts_above)}" if c.contradicts_above is not None else "") if x) or "-"
            w(f"| {c.metric} | `{c.source_field}` | {c.operator} {num(c.threshold)} {c.unit} | {contra} | "
              f"{c.period} | {c.status} | {_cell(c.note)} |")
        w("")
    if rec.triggers:
        w("Triggers:")
        w("")
        for t in rec.triggers:
            parts = [t.type]
            if t.date:
                parts.append(str(t.date))
            if t.value is not None:
                parts.append(f"{t.currency or ''} {num(t.value)}".strip())
            if not t.date and t.value is None:
                parts.append("no date given")
            w(f"- {', '.join(parts)}")
        w("")

    if rec.decision:
        w("## Decision for the owner")
        w("")
        w(rec.decision.question_for_owner)
        w("")
        if rec.decision.recorded_decision:
            w(f"Recorded decision ({rec.decision.recorded_on or 'date not set'}): {rec.decision.recorded_decision}")
            w("")

    w("## Sources")
    w("")
    for s in rec.sources:
        w(f"- {s.source_id} ({s.type}): {s.title}" + (f" <{s.url}>" if s.url else ""))
    w("")
    w("---")
    w("Generated from record.json by `src.analysis.report`. Do not edit by hand.")
    return "\n".join(out) + "\n"


def write_report(ticker: str, companies: Path = COMPANIES, run: str | None = None) -> Path:
    d = companies / ticker / "runs" / run if run else companies / ticker
    rec = CompanyRecord.model_validate_json((d / "record.json").read_text(encoding="utf-8"))
    out = d / "report.md"
    out.write_text(render(rec), encoding="utf-8")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--ticker")
    g.add_argument("--all", action="store_true")
    ap.add_argument("--run", help="dated run folder, companies/<ticker>/runs/<run>/")
    args = ap.parse_args(argv)
    tickers = ([args.ticker] if args.ticker else
               sorted(p.name for p in COMPANIES.iterdir() if (p / "record.json").exists()))
    for t in tickers:
        print(write_report(t, run=args.run if args.ticker else None))
    return 0


if __name__ == "__main__":
    sys.exit(main())
