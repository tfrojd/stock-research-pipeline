"""Write docs/results.md and the results table in README.md from the records in companies/.

    uv run python -m src.analysis.results

A company is a "buy candidate" when the price in its record is at or below the decision price and no step stopped it. If a
company has several current runs, all of them must agree. No number is typed in by hand.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import quote

from src.analysis.report import COMPANIES, ROOT, num
from src.analysis.schemas.record import CompanyRecord

CANDIDATE, UNCLEAR, ABOVE = "**Buy candidate**", "Unclear", "Price too high"
MARK = re.compile(r"(<!-- results:start -->\n).*?(<!-- results:end -->)", re.DOTALL)


def load(companies: Path = COMPANIES) -> dict[str, list[tuple[Path, CompanyRecord]]]:
    out: dict[str, list] = {}
    for f in sorted([*companies.glob("*/record.json"), *companies.glob("*/runs/*/record.json")]):
        rec = CompanyRecord.model_validate_json(f.read_text(encoding="utf-8"))
        out.setdefault(rec.instrument.ticker, []).append((f.parent, rec))
    return out


def passes(rec: CompanyRecord) -> bool:
    return rec.price.value <= rec.valuation.decision_price and not any(g.status == "stop" for g in rec.gates.values())


def verdict(runs: list[tuple[Path, CompanyRecord]]) -> str:
    ok = [passes(r) for _, r in runs]
    return CANDIDATE if all(ok) else UNCLEAR if any(ok) else ABOVE


def gap(rec: CompanyRecord) -> float:
    """Decision price against the price. Positive: the price is below it."""
    return rec.valuation.decision_price / rec.price.value - 1


def rows(prefix: str, companies: Path = COMPANIES, short: bool = False) -> list[tuple[str, str]]:
    """(verdict, table line), best first. `short` leaves out the columns that need explaining."""
    out = []
    for runs in load(companies).values():
        v = verdict(runs)
        d, r = min(runs, key=lambda x: x[1].valuation.decision_price)        # several runs: the most cautious one is shown
        link = lambda name: prefix + quote(str((d / name).relative_to(companies.parent)))  # noqa: E731, B023
        cells = [r.instrument.name, v, f"{r.price.value:,.2f}", f"{r.valuation.decision_price:,.2f}", f"{gap(r):+.0%}"]
        if not short:
            cells += [f"{r.valuation.weighted_value:,.2f}", " / ".join(num(s.probability * 100, 0) for s in r.scenarios),
                      str(r.gates["step3"].date)]
        cells.append(f"[report]({link('report.md')}), [workbook]({link('model.xlsx')})")
        out.append(((v != CANDIDATE, v != UNCLEAR, -gap(r)), v, f"| {' | '.join(cells)} |"))
    return [(v, line) for _, v, line in sorted(out)]


def table(lines: list[str], short: bool = False, when: str = "") -> str:
    head = ["Company", "Result", f"Price {when}, SEK" if when else "Price, SEK", "Decision price, SEK", "Difference",
            *([] if short else ["Weighted value, SEK", "Bear / base / bull, %", "Analysed"]), "Files"]
    return "\n".join([f"| {' | '.join(head)} |", "| --- " * len(head) + "|", *lines])


def render(companies: Path = COMPANIES) -> tuple[str, str]:
    """(docs/results.md, the block in README.md)"""
    recs = [r for runs in load(companies).values() for _, r in runs]
    dates = sorted({r.price.date for r in recs})
    when = str(dates[0]) if len(dates) == 1 else f"{dates[0]} to {dates[-1]}"
    note = (f"Prices are the close on {when}, not today's. \"Buy candidate\" means that the saved price is at or below the "
            "method's decision price. It is the output of a research method on dated data, not investment advice.")
    count = {v: sum(verdict(x) == v for x in load(companies).values()) for v in (CANDIDATE, UNCLEAR, ABOVE)}
    s = recs[0].valuation
    if any((r.valuation.required_return, r.valuation.margin_of_safety.value) != (s.required_return, s.margin_of_safety.value) for r in recs):
        raise ValueError("the current runs do not share one required return and margin of safety")
    full = f"""# Results

{sum(count.values())} companies analysed: {count[CANDIDATE]} buy candidates, {count[UNCLEAR]} unclear and {count[ABOVE]} with a price that is too high.

{note}

{table([x for _, x in rows('../', companies)])}

## How to read it

- **Weighted value:** the bear, base and bull values per share, weighted by their probabilities.
- **Decision price:** the weighted value less a {s.margin_of_safety.value:.0%} margin of safety. The required return is {s.required_return:.0%} a year.
- **Difference:** how far the decision price is above (+) or below (-) the price.
- **Unclear:** the company was analysed more than once with the same inputs, and the runs disagree. The table shows
  the run with the lowest decision price.
- **Analysed:** when the business analysis was made. The valuation is newer and uses the same rules for every company.

## What to keep in mind

- **The rules matter.** In the pilot, with a 10% required return and a margin of 20-30%, no company passed. The owner later chose
  the current rules. The earlier results are in [archive/](../archive/README.md).
- **The exit P/E is capped** at today's P/E, or at the median of the company's own history if that is lower. One-off profits can
  make today's P/E misleadingly low. Hexagon's value is too low for that reason.
- **One run is one opinion.** Upsales shows that two runs can disagree. The buy candidates have been analysed only once with
  these inputs.
- **The red team has not reviewed the new valuations.** It reviewed the analyses behind them, and each report quotes its case
  against the company.

Written by `src/analysis/results.py` from the records in `companies/`.
"""
    short = f"{table([x for v, x in rows('', companies, True) if v == CANDIDATE], True, when)}\n\nNo other company clearly passed.\n"
    return full, short


def main() -> int:
    full, short = render()
    (ROOT / "docs" / "results.md").write_text(full, encoding="utf-8")
    readme = ROOT / "README.md"
    text, n = MARK.subn(lambda m: m[1] + short + m[2], readme.read_text(encoding="utf-8"))
    if n != 1:
        raise ValueError("README.md needs one results block")
    readme.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
