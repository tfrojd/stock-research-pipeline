"""The results page and the README table must follow from the records, and every link in the docs must work."""

import re
from pathlib import Path
from types import SimpleNamespace as NS
from urllib.parse import unquote

import pytest
import yaml

from src.analysis import results as R

ROOT = Path(__file__).resolve().parents[1]


def rec(price, decision, **gates):
    return (Path(), NS(price=NS(value=price), valuation=NS(decision_price=decision),
                       gates={k: NS(status=v) for k, v in gates.items()}))


def test_a_candidate_needs_every_run_and_every_step():
    assert R.verdict([rec(10, 10)]) == R.CANDIDATE
    assert R.verdict([rec(10, 9.9)]) == R.ABOVE
    assert R.verdict([rec(10, 12, step3="stop")]) == R.ABOVE
    assert R.verdict([rec(10, 12), rec(10, 9)]) == R.UNCLEAR


def test_each_company_has_one_row():
    names = [line.split(" | ")[0] for _, line in R.rows("")]
    assert len(names) == len(set(names)) == len(R.load())
    assert "| Upsales | Unclear | 25.40 | 25.00 | -2% |" in R.render()[0]
    assert "Unclear" not in R.render()[1] and R.render()[1].count(R.CANDIDATE) == 2        # the README shows those that passed


def test_stated_counts_match_the_table():
    full = (ROOT / "docs" / "results.md").read_text()
    n = {v: full.count(f" | {v} | ") for v in (R.CANDIDATE, R.UNCLEAR, R.ABOVE)}
    assert (f"{sum(n.values())} companies analysed: {n[R.CANDIDATE]} buy candidates, {n[R.UNCLEAR]} unclear and "
            f"{n[R.ABOVE]} with a price that is too high.") in full
    assert f"| **Result** | The share price is at or below the method's limit, the decision price | **{n[R.CANDIDATE]}** |" in (ROOT / "README.md").read_text()


def test_the_published_results_are_current():
    full, short = R.render()
    assert (ROOT / "docs" / "results.md").read_text() == full
    assert R.MARK.search((ROOT / "README.md").read_text())[0].split("-->\n", 1)[1].rsplit("<!--", 1)[0] == short


@pytest.mark.parametrize("f", [ROOT / "README.md", ROOT / "CLAUDE.md", ROOT / "archive" / "README.md", *sorted((ROOT / "docs").glob("*.md")),
                               *sorted((ROOT / "archive" / "docs").rglob("*.md"))], ids=lambda f: str(f.relative_to(ROOT)))
def test_links_between_files_work(f):
    links = [x.split("#")[0] for x in re.findall(r"\]\(([^)\s]+)\)", f.read_text()) if not re.match(r"https?:|#|mailto:", x)]
    assert [x for x in links if not (f.parent / unquote(x)).exists()] == []


def test_readme_states_the_current_valuation_rules():
    rules = yaml.safe_load((ROOT / "config/valuation.yaml").read_text())
    readme = " ".join((ROOT / "README.md").read_text().split())
    assert f"currently a {rules['required_return'] * 100:g}% required return" in readme
    assert f"a price at least {rules['margin_of_safety'] * 100:g}% below the estimated value" in readme


def test_readme_price_column_shows_the_date_of_the_prices():
    dates = {str(r.price.date) for runs in R.load().values() for _, r in runs}
    assert all(d in R.render()[1].splitlines()[0] for d in (min(dates), max(dates)))
