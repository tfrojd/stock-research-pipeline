"""Column, unit and figure reading on invented report pages."""

import pytest

from src.analysis import page_check as C


def periods(*lines):
    return [str(p) for p in C.header_periods(list(lines), len(lines) - 1)]


def test_headers_of_three_report_styles():
    two = ["(Belopp i TSEK)  2026  2025  2026  2025  2025", "Koncern  Kv 2  Kv 2  Kv 1 - Kv 2 Kv 1 - Kv 2  Helår"]
    assert [str(p) for p in C.header_periods(two, 0)] == ["Q2-2026", "Q2-2025", "H1-2026", "H1-2025", "FY2025"]
    assert periods("Amount in KSEK  Jul-Sep 2026  Jan-Sep 2026 Jan-Dec 2025") == ["Q3-2026", "9M-2026", "FY2025"]
    assert periods("  Quarter  Nine months  12 months  Full-year", "SEK m  3-2026  3-2025  2026  2025  Oct-Sep  2025") == [
        "Q3-2026", "Q3-2025", "9M-2026", "9M-2025", "12 months to 2026-09", "FY2025"]


def test_unclear_headers_are_left_undecided():
    assert C.header_periods(["SEK m  3-2026  2026  2025"], 0) == []
    assert C.header_periods(["Sales grew in 2025 after a weak 2024 for the whole group"], 0) is None
    assert C.locate("410", "SEK m  3-2026  2026  2025\nOrders  410  990  870")[0].period is None


PAGE = "Amount in KSEK  Jul-Sep 2026  Jan-Sep 2026\nDividend paid  -108,170  -124,896\nNumber of shares  9,000  9,000\nOther  5,500"


def test_locate_reads_column_and_unit():
    (c,) = C.locate("-108,170", PAGE)
    assert (str(c.period), c.unit) == ("Q3-2026", "thousands")
    assert [x.unit for x in C.locate("9,000", PAGE)] == [None, None]
    assert C.locate("5,500", PAGE)[0].period is None and C.locate("108", PAGE) == []


@pytest.mark.parametrize("a, b, ok", [("Q3-2026", "Q3-2026", True), ("9M-2026", "Q3-2026", False), ("FY2025", "2025-12-31", True),
                                      ("2026-09-30", "9M-2026", True), ("R12-Q3-2026", "9M-2026", False), ("FY2025", "FY2024", False)])
def test_fits(a, b, ok):
    assert C.fits(C.parse_period(a), C.parse_period(b)) is ok


def test_period_lengths_named_in_a_sentence():
    assert C.lengths_named("92.4% in Jul-Sep 2026 against 95.0% in FY2025") == {3, 12}
    assert C.lengths_named("January–September 2026") == {9} and C.lengths_named("Sales rose in May") == set()


def test_figures_in_a_sentence():
    assert C.figures_in("In Q3 2026 sales were 1,210.5 (Q3-2025: 1 000,0), up 21.1% in 12 months to 2026-09-30.") == [
        "1,210.5", "1 000,0", "21.1"]
    assert C.figures_in("Under the 75th percentile.") == []
    assert "1 210,5" in C.variants("1,210.5") and "0,125" in C.variants("0.125") and "42 308" in C.variants("42,308")
