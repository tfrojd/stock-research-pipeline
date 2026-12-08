"""Checks a quoted figure against the report page it is cited to: is it there, in which period's column, in which unit.

Used by src/analysis/full_run.py. Pages are `pdftotext -layout` text. A column is read only when the code can be sure of
it: a header line with one period per column, and a row with exactly as many cells. Anything else (prose, a row with an
empty cell, an unusual header) is undecided, and an undecided figure is never rejected for its period or unit.

Fiscal years are calendar years. A period is (months, year, end month); a balance-sheet date has 0 months.
"""

from __future__ import annotations

import re
from typing import NamedTuple

MONTHS = {m: i for i, names in enumerate((("jan",), ("feb",), ("mar",), ("apr",), ("may", "maj"), ("jun",), ("jul",), ("aug",),
                                          ("sep",), ("oct", "okt"), ("nov",), ("dec",)), 1) for m in names}
_MON = r"(?:jan|feb|mar|apr|may|maj|jun|jul|aug|sep|oct|okt|nov|dec)[a-zåäö]*\.?"
_YEAR = r"20[0-4]\d"
TRANSLATE = str.maketrans({"−": "-", "–": "-", " ": " ", " ": " ", " ": " "})


class Period(NamedTuple):
    months: int
    year: int
    end: int

    def __str__(self) -> str:
        if self.months == 0:
            return f"{self.year}-{self.end:02d} (balance-sheet date)"
        if self.months == 12 and self.end == 12:
            return f"FY{self.year}"
        if self.months == 3 and self.end % 3 == 0:
            return f"Q{self.end // 3}-{self.year}"
        if (self.months, self.end) in ((6, 6), (9, 9)):
            return f"{'H1' if self.end == 6 else '9M'}-{self.year}"
        return f"{self.months} months to {self.year}-{self.end:02d}"


class Cell(NamedTuple):
    """One place where the figure stands. `period` and `unit` are None when undecided."""

    period: Period | None
    unit: str | None
    row: str


def parse_period(s: str) -> Period | None:
    """FY2025, Q3-2026, H1-2026, 9M-2026, R12-Q3-2026 or 2026-09-30."""
    if m := re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", s):
        return Period(0, int(m[1]), int(m[2])) if 1 <= int(m[2]) <= 12 else None
    if m := re.fullmatch(r"FY ?(\d{4})", s):
        return Period(12, int(m[1]), 12)
    if m := re.fullmatch(r"(R12-)?Q([1-4])[- ](\d{4})", s):
        return Period(12 if m[1] else 3, int(m[3]), 3 * int(m[2]))
    if m := re.fullmatch(r"(H1|9M)[- ](\d{4})", s):
        n = 6 if m[1] == "H1" else 9
        return Period(n, int(m[2]), n)
    return None


# -- column headers ----------------------------------------------------------------

_TOKEN = re.compile(
    rf"(?P<iso>{_YEAR}-\d\d-\d\d)|(?P<day>\d{{1,2}} {_MON} {_YEAR})|(?P<range>{_MON} ?- ?{_MON} {_YEAR})"
    rf"|(?P<q>(?:Q|Kv ?|Kvartal )[1-4][ -]{_YEAR})|(?P<nq>\b[1-4]-{_YEAR})|(?P<fy>(?:Helår|Full[- ]year|FY) ?{_YEAR})"
    rf"|(?P<r12>\boct ?- ?sep\b|\bapr ?- ?mar\b|\bjul ?- ?jun\b)|(?P<year>\b{_YEAR}\b)", re.IGNORECASE)
_SUB = re.compile(r"Kv ?([1-4]) ?- ?Kv ?([1-4])|(?:Kv ?|Q)([1-4])|(Helår|Full[- ]year)", re.IGNORECASE)
_GROUP = re.compile(r"(quarter|three months|kvartal)|(six months|first half|halvår)|(nine months|niomånader)"
                    r"|(12 months|twelve months)|(full[- ]year|helår)", re.IGNORECASE)


def _token_period(m: re.Match) -> Period | str:
    """A Period, or 'r12' or 'year' where other header text must complete it."""
    kind, t = m.lastgroup, m.group(0).lower()
    year = int(re.findall(_YEAR, t)[-1]) if kind != "r12" else 0
    if kind == "iso":
        return Period(0, year, int(t[5:7]))
    if kind == "day":
        return Period(0, year, MONTHS[t.split()[1][:3]])
    if kind == "range":
        a, b = (MONTHS[x.strip()[:3]] for x in re.sub(_YEAR, "", t).split("-"))
        return Period((b - a) % 12 + 1, year, b)
    if kind in ("q", "nq"):
        return Period(3, year, 3 * int(re.search(r"[1-4](?=[ -]20)", t)[0]))
    return Period(12, year, 12) if kind == "fy" else kind


def _is_header(line: str, toks: list[re.Match]) -> bool:
    """Two or more periods and nearly nothing else, so a sentence that names two years does not count."""
    if len(toks) < 2 or toks[0].start() > 120 or len(line[:toks[0].start()].split()) > 8:
        return False
    rest = _TOKEN.sub(" ", line[toks[0].start():])
    return len(re.sub(r"\s", "", rest)) <= 12 and not re.search(r"\d", rest)


def header_periods(lines: list[str], i: int) -> list[Period] | None:
    """The period of each column if line i is a header that can be read in full, [] if it is one that cannot, else None."""
    toks = list(_TOKEN.finditer(lines[i]))
    if not _is_header(lines[i], toks):
        return None
    got = [_token_period(t) for t in toks]
    if all(isinstance(g, Period) for g in got):
        return got
    if all(g == "year" for g in got) and i + 1 < len(lines):          # years above, quarters or Helår below
        subs = list(_SUB.finditer(lines[i + 1]))
        if len(subs) == len(got):
            out = []
            for t, s in zip(toks, subs):
                y = int(t.group(0))
                if s[1]:
                    out.append(Period(3 * (int(s[2]) - int(s[1]) + 1), y, 3 * int(s[2])))
                else:
                    out.append(Period(3, y, 3 * int(s[3])) if s[3] else Period(12, y, 12))
            return out
    groups = [(3, 6, 9, 12, "fy")[g.lastindex - 1] for g in _GROUP.finditer(lines[i - 1])] if i else []
    return _by_group(toks, got, groups)


def _by_group(toks: list[re.Match], got: list, groups: list) -> list[Period]:
    """'Quarter / Nine months / 12 months / Full-year' above '3-2026 3-2025 2026 2025 Oct-Sep 2025'. Inside a group the
    years fall, so a year that does not fall opens the next group."""
    latest = max((g for g in got if isinstance(g, Period) and g.months == 3), key=lambda p: (p.year, p.end), default=None)
    out, left, group, prev = [], list(groups), None, None
    for t, g in zip(toks, got):
        if isinstance(g, Period):
            if g.months == 3 and left and left[0] == 3:
                left.pop(0)
            out.append(g)
            group = prev = None
        elif g == "r12":
            if latest is None or not left or left.pop(0) != 12:
                return []
            out.append(Period(12, latest.year, latest.end))
            group = prev = None
        else:
            y = int(t.group(0))
            if group is None or y >= prev:
                if not left:
                    return []
                group = left.pop(0)
            prev = y
            if group not in (6, 9, "fy"):
                return []
            out.append(Period(12, y, 12) if group == "fy" else Period(group, y, group))
    return [] if left else out


# -- figures -----------------------------------------------------------------------

_CELL = re.compile(r"[-+(]?\d[\d ,.]*\)? ?%?|-|n/?a", re.IGNORECASE)
_UNITS = {"thousands": r"\b[TK]SEK\b|\bSEK (?:k|thousand)\b|\b[TK](?:EUR|USD)\b",
          "millions": r"\bMSEK\b|\bSEK (?:m|million)\b|\bMkr\b|\bM(?:EUR|USD)\b|\b(?:EUR|USD) (?:m|million)\b"}
# Rows whose figures do not follow the unit of the table.
_OWN_UNIT = re.compile(r"aktie|share|antal|number|%|anställ|employee|per |marginal|margin|ratio|grad\b|usd|eur|multipl|days",
                       re.IGNORECASE)


def figure_pattern(printed: str) -> re.Pattern:
    """The figure as a whole, not as part of a longer one."""
    t = re.sub(r"\s+", " ", printed.translate(TRANSLATE)).strip()
    return re.compile(r"(?<![\d.,])" + re.escape(t).replace(r"\ ", r"\s") + r"(?!\d|[.,]\d)")


def page_unit(text: str) -> str | None:
    found = [u for u, pat in _UNITS.items() if re.search(pat, text)]
    return found[0] if len(found) == 1 else None


def _cells(line: str) -> list[str]:
    return [c for c in re.split(r"\s{2,}", line.strip())[1:] if _CELL.fullmatch(c)]


def locate(printed: str, page: str) -> list[Cell]:
    """Every place on the page where the figure stands."""
    text = page.translate(TRANSLATE)
    lines, pat, unit = text.splitlines(), figure_pattern(printed), page_unit(text)
    out, columns = [], None
    for i, line in enumerate(lines):
        h = header_periods(lines, i)
        if h is not None:
            columns = h
            continue
        if not pat.search(line):
            continue
        cells = _cells(line)
        row = re.split(r"\s{2,}", line.strip())[0]
        hits = [k for k, c in enumerate(cells) if pat.search(c)]
        if columns and len(cells) == len(columns) and hits:
            u = None if _OWN_UNIT.search(row) or "%" in line else unit
            out += [Cell(columns[k], u, "; ".join(f"{p}: {c}" for p, c in zip(columns, cells))) for k in hits]
        else:
            out.append(Cell(None, None, line.strip()))
    if not out and pat.search(re.sub(r"\s+", " ", text)):             # broken over two lines
        out.append(Cell(None, None, ""))
    return out


def fits(want: Period, col: Period) -> bool:
    """A balance-sheet date fits any column that ends then, and a period fits the date it ends on."""
    return col[1:] == want[1:] and (col.months == want.months or 0 in (col.months, want.months))


def near(printed: str, page: str, words: str, reach: int = 2) -> bool:
    """One of the words stands within `reach` lines of the figure."""
    lines, pat = page.translate(TRANSLATE).splitlines(), figure_pattern(printed)
    return any(pat.search(x) and re.search(words, " ".join(lines[max(i - reach, 0):i + reach + 1]), re.IGNORECASE)
               for i, x in enumerate(lines))


# -- figures inside a sentence -----------------------------------------------------

_SKIP = re.compile(rf"\b\d+(?:st|nd|rd|th)\b|\b\d{{4}}-\d\d-\d\d\b|\b(?:FY|Q[1-4]|H[12]|9M|R12|Kv ?[1-4])[- ]?(?:{_YEAR})?\b|\b[1-4]-{_YEAR}\b"
                   rf"|\b{_YEAR}(?:[/-]\d{{2,4}})?\b|\b\d{{1,2}} {_MON}(?: {_YEAR})?|\b{_MON} \d{{1,2}}\b", re.IGNORECASE)
_NUMBER = re.compile(r"(?<![\w.,])\d{1,3}(?:[ ,]\d{3})+(?:[.,]\d+)?(?!\d)|(?<![\w.,])\d+(?:[.,]\d+)?")


def figures_in(text: str) -> list[str]:
    """Figures worth checking: not dates, years or whole numbers up to 31."""
    out = [m.group(0) for m in _NUMBER.finditer(_SKIP.sub(" ; ", text.translate(TRANSLATE)))]
    return list(dict.fromkeys(x for x in out if not (x.isdigit() and int(x) <= 31)))


def variants(figure: str) -> list[str]:
    """The same figure in Swedish and English notation: 1,210.5 / 1 210,5 / 1210.5."""
    t = figure.replace(" ", "")
    if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", t) and not t.startswith("0"):
        t = t.replace(",", "")
    whole, dot, dec = t.replace(",", ".").partition(".")
    groups = f"{int(whole):,}"
    return list(dict.fromkeys(w + (d + dec if dot else "") for w, d in (
        (groups, "."), (groups.replace(",", " "), ","), (groups.replace(",", " "), "."), (groups.replace(",", "."), ","),
        (whole, "."), (whole, ","))))


def lengths_named(sentence: str) -> set[int]:
    """Lengths in months of the periods a sentence names: 'H1 2026' gives {6}."""
    pats = {3: r"\bQ[1-4]\b|\bquarter|\bKv ?[1-4]\b", 6: r"\bH1\b|\bfirst half\b|\bsix months\b|\bhalf-year\b",
            9: r"\b9M\b|\bnine[- ]months?\b|\bJan(?:uary)?[- ]Sep", 12: r"\bFY ?\d|\bfull[- ]year\b|\btwelve\b|\b12 months\b|\bR12\b|\bTTM\b|\bOct-Sep\b"}
    out = {n for n, p in pats.items() if re.search(p, sentence, re.IGNORECASE)}
    for a, b in re.findall(rf"\b({_MON}) ?(?:-|to) ?({_MON})", sentence.translate(TRANSLATE), re.IGNORECASE):
        out.add((MONTHS[b[:3].lower()] - MONTHS[a[:3].lower()]) % 12 + 1)
    return out
