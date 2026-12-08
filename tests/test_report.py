import json
import re
from pathlib import Path

import pytest

from src.analysis import report as R
from src.analysis.schemas.record import CompanyRecord

ROOT = Path(__file__).resolve().parents[1]
CO = ROOT / "archive" / "companies"
TICKERS = sorted(p.name for p in CO.iterdir() if (p / "record.json").exists())
BANNED = re.compile(r"\b(buy|buying|sell|selling|hold|holding|recommend\w*|outperform|underperform|overweight|underweight)\b",
                    re.IGNORECASE)
# Verbatim Step 12 text from the run docs, where the word describes the business, not the stock.
ALLOWED_VERBATIM = ["margins hold abroad", "Direct Selling News", "directsellingnews", "Nordrest Holding", "holding.nordrest.se", "nordrest-holding", "Guldbrev Holding", "guldbrev-holding", "Sell first, pay later"]


def rec(t):
    return CompanyRecord.model_validate_json((CO / t / "record.json").read_text())


MANUAL = ["ACAD", "CARE", "DUNI", "FDX", "HACK", "LUG", "RUG"]


def test_all_seven_reports_and_full_runs():
    from tests.test_full_runs_v1 import FULL
    assert TICKERS == sorted(MANUAL + FULL)


@pytest.mark.parametrize("t", TICKERS)
def test_committed_report_is_current_and_deterministic(t):
    r = rec(t)
    assert R.render(r) == R.render(r)
    assert (CO / t / "report.md").read_text() == R.render(r)


@pytest.mark.parametrize("t", TICKERS)
def test_no_recommendation_language(t):
    text = R.render(rec(t))
    for phrase in ALLOWED_VERBATIM:
        text = text.replace(phrase, "")
    assert not BANNED.findall(text)


def _record_strings_and_numbers(obj, strings, numbers):
    if isinstance(obj, dict):
        for v in obj.values():
            _record_strings_and_numbers(v, strings, numbers)
    elif isinstance(obj, list):
        for v in obj:
            _record_strings_and_numbers(v, strings, numbers)
    elif isinstance(obj, bool):
        pass
    elif isinstance(obj, (int, float)):
        numbers.append(float(obj))
    elif isinstance(obj, str):
        strings.append(obj)


@pytest.mark.parametrize("t", TICKERS)
def test_every_number_comes_from_the_record(t):
    r = rec(t)
    raw = json.loads((CO / t / "record.json").read_text())
    strings, numbers = [], []
    _record_strings_and_numbers(raw, strings, numbers)
    allowed = set()
    for x in numbers:
        for d in (0, 1, 2, 4):
            allowed.add(R.num(x, d))
            allowed.add(R.pct(x, d).rstrip("%"))
    blob = " ".join(strings)
    allowed |= {str(i) for i in range(1, 13)}  # step numbers
    text = R.render(r)
    text = re.sub(r"\d{4}-\d{2}-\d{2}", "", text)          # dates
    text = re.sub(r"`[^`]*`", "", text)                      # code spans (ids, commits, paths)
    text = re.sub(r"<[^>]*>", "", text)                      # URLs
    for tok in re.findall(r"-?\d+(?:\.\d+)?", text):
        assert tok in allowed or tok.lstrip("-") in blob, (t, tok)


@pytest.mark.parametrize("t", TICKERS)
def test_report_states_decision_price_and_stop(t):
    r = rec(t)
    text = R.render(r)
    assert f"Decision price: {r.price.currency} {R.num(r.valuation.decision_price)}" in text
    assert "The run stopped at Step 9 (valuation)" in text or "Step 9 (valuation)" in text
    for s in r.scenarios:
        assert R.num(s.outputs.value_pv) in text
    for q in r.qualitative_checks:
        assert f"| {R._cell(q.check)} | {R._cell(q.confirms)} | {R._cell(q.contradicts)} | {q.status} |" in text
