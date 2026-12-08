"""Steps 1-9 and 12 as one model call with no tools.

    uv run python -m src.analysis.full_run --ticker NREST --date 2026-12-08 --dry-run    # write the exact prompt only
    uv run python -m src.analysis.full_run --ticker NREST --date 2026-12-08
    uv run python -m src.analysis.red_team --ticker NREST --run 2026-12-08               # Step 10, its own call
    uv run python -m src.analysis.full_run --ticker NREST --date 2026-12-08 --run-name 2026-12-08b   # a second run that day

Before the call: the company must pass the full validation gate (V1 checked against companies/<ticker>/reference.yaml),
and the reports listed there must be saved in data/raw/documents/. Otherwise nothing is sent.

The model gets the method prompt (full_run_v1.md), the rules for a single call (full_run_call_v3.md), the corrected
history, the company's own P/E history (pe_history.py), the reference facts and the text of the reports. It gives judgments, facts copied as printed, and scenario
assumptions. Code looks up every figure on its cited page, with its period and unit where the table can be read
(page_check.py), caps every exit multiple (exit_pe_cap), and checks that exit multiples and probabilities are argued for. A failed check goes back with the reply
for a new try. Code then computes sales, EPS, dividends, present
values, the weighted value, the decision price and the Step 9 gate. The reply has no field for any of those.

Model, backend and effort come from config/llm.yaml. Output: companies/<ticker>/runs/<date>/. The exact input and every raw
reply are saved in data/full_run/<prompt version>/<ticker>-<date>/ (gitignored).
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Callable, Literal

import yaml
from pydantic import Field, model_validator

from src.analysis import page_check as PC
from src.analysis.llm import load_config
from src.analysis.pe_history import pe_history
from src.analysis.prompts import load_prompt, render_prompt
from src.analysis.red_team import BANNED, COMPANIES, DOCUMENTS, ROOT, cost_of, documents_by_sha
from src.analysis.schemas.record import ClaimTag, Currency, MacroBinaryFlag, Operator, StopType, Strict, Unit, Unknown
from src.analysis.triage import SWEDISH_TAX_RATE
from src.analysis.triage_compare import Attempt, Caller, FatalBackendError, anthropic_caller, cli_caller
from src.models.scenario import ModelInput, evaluate
from src.models.settings import load_settings

PROMPT_VERSION = "full-run-v3"
BUDGET_USD = 2.0
MAX_DOC_CHARS = 250_000
MAX_ATTEMPTS = 3
PROSE_DIGIT_SHARE = 0.12     # a page with fewer digits than this is sent in reading order, see pdf_pages
# Bear, base and bull sets that come up without any thought about the company.
DEFAULT_SETS = {(25, 50, 25), (30, 50, 20), (20, 50, 30), (20, 60, 20), (30, 40, 30), (33, 34, 33), (33, 33, 34), (34, 33, 33)}
HISTORY = ("year", "revenues", "operating_income", "profit_to_equity_holders", "earnings_per_share", "free_cash_flow",
           "net_debt", "number_of_shares", "currency")
SCALE = {"units": 1e-6, "thousands": 1e-3, "millions": 1.0, "billions": 1e3}


class FullRunError(ValueError):
    """The reply failed a check. Its message goes into the retry."""


class NotReady(ValueError):
    """The company cannot be sent: gate, reference facts or documents."""


# -- reply -------------------------------------------------------------------------

class Citation(Strict):
    source_id: str
    page: int = Field(ge=1)


class Step(Strict):
    step: int = Field(ge=1, le=8)
    status: Literal["pass", "conditional", "stop"]
    stop_type: StopType | None = None
    finding: str = Field(min_length=1, max_length=700)
    citations: list[Citation] = Field(max_length=6)

    @model_validator(mode="after")
    def _type(self) -> "Step":
        if (self.status == "stop") != (self.stop_type is not None):
            raise ValueError(f"step {self.step}: stop_type is needed for a stop and only then")
        return self


class PrintedFact(Strict):
    name: str = Field(pattern=r"^[a-z0-9_]+$")
    printed: str = Field(min_length=1, max_length=40)
    currency: Currency | None = None
    unit: Unit
    period: str
    source_id: str
    page: int = Field(ge=1)


class RunClaim(Strict):
    text: str = Field(min_length=1, max_length=600)
    tag: ClaimTag
    citations: list[Citation] = Field(max_length=6)


class Driver(Strict):
    """Something in the reports that makes a scenario more or less likely. `quote` is looked up on the page."""

    name: str = Field(min_length=3, max_length=80)
    effect: Literal["more_likely", "less_likely"]
    source_id: str
    page: int = Field(ge=1)
    quote: str = Field(min_length=8, max_length=160)


class ScenarioView(Strict):
    """Assumptions only."""

    rationale: str = Field(min_length=1, max_length=800)
    drivers: list[Driver] = Field(min_length=1, max_length=4)
    probability_reason: str = Field(min_length=60, max_length=600)
    probability: float = Field(gt=0, lt=1)
    sales_growth_per_year: float = Field(ge=-0.3, le=0.5)
    ebit_margin: float = Field(ge=-0.2, le=0.8)
    net_financial_cost_share_of_sales: float = Field(ge=-0.05, le=0.2)
    exit_pe: float = Field(ge=3, le=40)
    exit_pe_vs_history: Literal["below", "inside", "above", "no_history"]
    exit_pe_reason: str = Field(min_length=60, max_length=600)
    dividend_growth_per_year: float = Field(ge=-1, le=1)


class NumericCheck(Strict):
    metric: str
    source_field: str
    operator: Operator
    threshold: float
    unit: str
    period: Literal["quarter", "r12", "year"]


class WordCheck(Strict):
    check: str
    confirms: str
    contradicts: str


class FullRunReply(Strict):
    ticker: str
    steps: list[Step] = Field(min_length=8, max_length=8)
    facts: list[PrintedFact] = Field(min_length=5, max_length=40)
    claims: list[RunClaim] = Field(min_length=3, max_length=20)
    risks: list[str] = Field(min_length=2, max_length=8)
    unknowns: list[Unknown] = Field(min_length=1, max_length=10)
    macro_binary_flags: list[MacroBinaryFlag] = Field(max_length=5)
    cash_committed_to_acquisitions: RunClaim | None = None
    incremental_margin: float = Field(ge=0, le=1)
    bear: ScenarioView
    base: ScenarioView
    bull: ScenarioView
    default_probabilities_reason: str | None = Field(default=None, max_length=600)
    uncertainty: str = Field(min_length=1, max_length=400)
    irreversibility: str = Field(min_length=1, max_length=400)
    information_asymmetry: str = Field(min_length=1, max_length=400)
    numeric_checks: list[NumericCheck] = Field(min_length=1, max_length=5)
    word_checks: list[WordCheck] = Field(min_length=2, max_length=6)

    @model_validator(mode="after")
    def _check(self) -> "FullRunReply":
        if [s.step for s in self.steps] != list(range(1, 9)):
            raise ValueError("steps must be 1 to 8, in order")
        total = self.bear.probability + self.base.probability + self.bull.probability
        if abs(total - 1) > 1e-6:
            raise ValueError("the three probabilities do not sum to 1")
        return self


# -- input -------------------------------------------------------------------------

class Page(str):
    """Page text with its table layout, which the checks read. `sent` is the text the model gets."""

    sent: str

    def __new__(cls, layout: str, reading_order: str) -> "Page":
        p = super().__new__(cls, layout)
        solid = re.sub(r"\s", "", layout)
        prose = sum(c.isdigit() for c in solid) < PROSE_DIGIT_SHARE * max(len(solid), 1)
        p.sent = reading_order if prose else layout
        return p


def pdf_pages(path: Path) -> list[str]:
    """Layout mode keeps table columns apart but runs the two text columns of a letter into each other, line by line.
    Pages of prose are therefore sent in reading order."""
    def read(*mode: str) -> list[str]:
        p = subprocess.run(["pdftotext", *mode, str(path), "-"], capture_output=True, text=True, check=True, timeout=120)
        return ["\n".join(re.sub(r" {3,}", "  ", x.rstrip()) for x in page.splitlines() if x.strip())
                for page in p.stdout.split("\f")[:-1]]
    return [Page(a, b) for a, b in zip(read("-layout"), read(), strict=True)]


def sent(page: str) -> str:
    return getattr(page, "sent", page)


def load_pages(reference: dict, docs: dict[str, Path], read: Callable[[Path], list[str]] = pdf_pages) -> dict[str, list[str]]:
    """source_id -> page texts. Every company report in reference.yaml must be on disk."""
    out, missing = {}, []
    for s in reference["sources"]:
        if s["type"] != "company_pdf":
            continue
        path = docs.get(s.get("sha256"))
        if path is None:
            missing.append(s["source_id"])
        else:
            out[s["source_id"]] = read(path)
    if missing or not out:
        raise NotReady(f"reports not saved in data/raw/documents: {', '.join(missing) or 'none listed in reference.yaml'}")
    return out


def exit_pe_cap(h: dict) -> float | None:
    """The lower of today's trailing P/E and the median of the company's own history. None if neither exists.
    The model uses min(exit P/E, cap) in every scenario, which never reverses their order."""
    return min((x for x in (h.get("current_trailing"), h[h["basis"]]["median"] if h["basis"] else None) if x), default=None)


def company_input(name: str, reference: dict, run, price: float, price_date: dt.date, next_report: dt.date | None,
                  pe: dict | None = None) -> dict:
    """`run` is a ValidationRun. Raises NotReady unless the gate is clean."""
    if run.blocked:
        raise NotReady("validation gate: " + ", ".join(sorted(c.check_id for c in run.corrected if c.blocks)))
    years = sorted(run.corrected_years, key=lambda y: y["year"])[-5:]
    if not years or not years[-1].get("revenues"):
        raise NotReady("no fiscal year with revenues")
    if years[-1].get("currency") != reference["price_currency"]:
        raise NotReady(f"reports in {years[-1].get('currency')} and price in {reference['price_currency']}: "
                       "currency conversion is not supported here")
    return {"ticker": reference["ticker"], "name": name, "price": price, "price_date": price_date.isoformat(),
            "currency": reference["price_currency"], "next_report": next_report.isoformat() if next_report else None,
            "own_pe_history": pe or {"basis": None}, "exit_pe_cap": exit_pe_cap(pe or {"basis": None}),
            "history_in_millions": [{k: y.get(k) for k in HISTORY} for y in years],
            "validation": {"blocked": False, "warned": sorted(c.check_id for c in run.corrected if c.status == "warn")},
            "reference_facts": reference["facts"], "reference_unknowns": reference.get("unknowns", []),
            "basis_notes": reference.get("basis_notes", [])}


def build_prompt(company: dict, pages: dict[str, list[str]]) -> dict:
    """Deterministic. A report that is too long is cut after a whole page, and the cut is stated."""
    parts = []
    for sid, texts in pages.items():
        used = 0
        for n, text in enumerate(map(sent, texts), 1):
            used += len(text)
            if used > MAX_DOC_CHARS:
                parts.append(f"[{sid}: pages {n} to {len(texts)} are left out for length]")
                break
            parts.append(f"=== {sid}, page {n} ===\n{text}")
    schema = FullRunReply.model_json_schema()
    user = render_prompt("full_run_v2_user", prompt_version=PROMPT_VERSION, schema=json.dumps(schema),
                         company=json.dumps(company, ensure_ascii=False, default=str), pages="\n\n".join(parts))
    return {"system": load_prompt("full_run_v1") + "\n\n" + load_prompt("full_run_call_v3"),
            "messages": [{"role": "user", "content": user}], "schema": schema}


# -- checks ------------------------------------------------------------------------

def parse_printed(s: str) -> float:
    """'2 575 561', '2,575.6', '15,51', '-110,0', '(3.2)' or '13,8%' as a number. An ambiguous '1,234' is a thousands separator."""
    t = s.translate(PC.TRANSLATE).strip().removesuffix("%").strip()
    neg = t.startswith("-") or (t.startswith("(") and t.endswith(")"))
    t = t.strip("()-+ ")
    if not re.fullmatch(r"\d[\d ,.]*", t):
        raise FullRunError(f"printed figure {s!r} is not a plain number")
    t = t.replace(" ", "")
    if "," in t and "." in t:
        dec = max(t.rfind(","), t.rfind("."))
        t = re.sub(r"[,.]", "", t[:dec]) + "." + t[dec + 1:]
    elif re.fullmatch(r"[1-9]\d{0,2}([,.]\d{3})+", t) and not re.fullmatch(r"\d+\.\d{3}", t):
        t = re.sub(r"[,.]", "", t)
    else:
        t = t.replace(",", ".")
    try:
        return -float(t) if neg else float(t)
    except ValueError:
        raise FullRunError(f"printed figure {s!r} cannot be read as a number") from None


def on_page(printed: str, page: str) -> bool:
    """The figure stands on the page as a whole number, not as part of a longer one."""
    pat = PC.figure_pattern(printed)
    return any(pat.search(re.sub(r"\s+", " ", t.translate(PC.TRANSLATE))) for t in (page, sent(page)))


def _where(figure: str, pages: dict[str, list[str]]) -> str:
    """For the retry: the pages that do show the figure."""
    hits = [f"{sid} page {n}" for sid, ps in pages.items() for n, p in enumerate(ps, 1)
            if any(on_page(v, p) for v in PC.variants(figure))]
    return f"it stands on {', '.join(hits[:4])}" if hits else "it is on no page"


def _missing_page(c, pages: dict[str, list[str]]) -> bool:
    return c.source_id not in pages or c.page > len(pages[c.source_id])


def check_fact(f: PrintedFact, pages: dict[str, list[str]]) -> str | None:
    """What is wrong with a fact, or None. Period and unit are checked where the table can be read."""
    at = f"{f.source_id} page {f.page}"
    if _missing_page(f, pages):
        return f"fact {f.name}: no page {f.page} in {f.source_id}"
    page = pages[f.source_id][f.page - 1]
    try:
        parse_printed(f.printed)
    except FullRunError as exc:
        return f"fact {f.name}: {exc}; copy the figure without currency or unit"
    if not on_page(f.printed, page):
        return f"fact {f.name}: {f.printed!r} is not on {at}; {_where(f.printed.strip(' -−–()+'), pages)}"
    want = PC.parse_period(f.period)
    if want is None:
        return f"fact {f.name}: give the period as FY2025, Q3-2026, H1-2026, 9M-2026, R12-Q3-2026 or 2026-09-30, not {f.period!r}"
    cells = PC.locate(f.printed, page)
    if cells and all(c.period and not PC.fits(want, c.period) for c in cells):
        return f"fact {f.name}: {f.printed!r} on {at} is not the figure for {f.period}. Its row reads: {cells[0].row}"
    fit = [c for c in cells if c.period is None or PC.fits(want, c.period)]
    if fit and all(c.unit and c.unit != f.unit for c in fit):
        return f"fact {f.name}: the table on {at} is in {fit[0].unit}, not {f.unit}"
    if f.name.startswith("dividend"):
        if not any(PC.near(f.printed, t, r"dividend|utdelning") for t in (page, sent(page))):
            return f"fact {f.name}: no line about a dividend stands by {f.printed!r} on {at}"
        if f.name == "dividend_per_share" and f.unit != "units":
            return "fact dividend_per_share: give it per share, with unit units"
    return None


def _given(r: FullRunReply, company: dict) -> set[float]:
    """Numbers a text may use without a page: the company input and the reply's own assumptions."""
    out: set[float] = set()

    def walk(x) -> None:
        if isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
        elif isinstance(x, (int, float)) and not isinstance(x, bool):
            out.update({round(abs(x), 6), round(abs(x) * 100, 6)})
    walk(company)
    walk([getattr(r, n).model_dump(exclude={"drivers"}) for n in ("bear", "base", "bull")])
    walk([r.incremental_margin, [c.threshold for c in r.numeric_checks]])
    return out


_PAGE_REF = re.compile(r"\bpages? ?\d+|\bp(?!(?:25|75)\b)\.? ?\d+")          # p25 and p75 are the quartiles in the anchor


def check_text(label: str, text: str, cites: list, pages: dict[str, list[str]], given: set[float]) -> list[str]:
    """Every figure in the text stands on a cited page, and not only in the column of a period of another length than the
    sentence names. Numbers the pipeline supplied need no page."""
    bad = []
    if _PAGE_REF.search(text):
        bad.append(f"{label}: put page references in citations, not in the text")
        text = _PAGE_REF.sub("", text)
    bad += [f"{label}: no page {c.page} in {c.source_id}" for c in cites if _missing_page(c, pages)]
    if any(_missing_page(c, pages) for c in cites):
        return bad
    cited = [pages[c.source_id][c.page - 1] for c in cites]
    for sentence in re.split(r"(?<=[.;]) ", text):
        named = PC.lengths_named(sentence)
        for fig in PC.figures_in(sentence):
            forms = PC.variants(fig)
            if not any(on_page(v, p) for v in forms for p in cited):
                if {abs(parse_printed(v)) for v in (fig, fig.replace(",", ""))} & given:
                    continue
                bad.append(f"{label}: {fig!r} is not on a cited page; {_where(fig, pages)}")
                continue
            # The table may print a minus sign that the sentence leaves out.
            cells = [c for v in forms for p in cited for c in (PC.locate(v, p) or PC.locate("-" + v, p))]
            if named and cells and all(c.period and c.period.months and c.period.months not in named for c in cells):
                bad.append(f"{label}: {fig!r} is not the figure for the period the sentence names. Its row reads: {cells[0].row}")
    return bad


def check_scenarios(r: FullRunReply, company: dict, pages: dict[str, list[str]]) -> list[str]:
    """Each multiple is placed against the company's own history, and each probability rests on quoted drivers of its own."""
    bad, given = [], _given(r, company)
    h = company["own_pe_history"]
    anchor = h[h["basis"]] if h["basis"] else None
    flat = lambda x: re.sub(r"\W+", "", x).lower()  # noqa: E731
    views = {n: getattr(r, n) for n in ("bear", "base", "bull")}
    for name, s in views.items():
        where = ("no_history" if anchor is None else "below" if s.exit_pe < anchor["p25"] else
                 "above" if s.exit_pe > anchor["p75"] else "inside")
        if s.exit_pe_vs_history != where:
            rng = f"the range {anchor['p25']} to {anchor['p75']} ({h['basis']})" if anchor else "an empty history"
            bad.append(f"{name}: exit_pe {s.exit_pe:g} against {rng} is {where!r}, not {s.exit_pe_vs_history!r}; "
                       "correct the field and its reason")
        for d in s.drivers:
            if _missing_page(d, pages):
                bad.append(f"{name} driver {d.name!r}: no page {d.page} in {d.source_id}")
                continue
            p = pages[d.source_id][d.page - 1]
            if flat(d.quote) not in flat(p) and flat(d.quote) not in flat(sent(p)):
                hits = [f"{sid} page {n}" for sid, ps in pages.items() for n, x in enumerate(ps, 1)
                        if flat(d.quote) in flat(x) or flat(d.quote) in flat(sent(x))]
                bad.append(f"{name} driver {d.name!r}: the quote is not on {d.source_id} page {d.page}; "
                           + (f"it is on {hits[0]}" if hits else "copy a short phrase exactly, from one line or paragraph"))
        cites = [d for d in s.drivers if not _missing_page(d, pages)]
        for f in ("rationale", "probability_reason", "exit_pe_reason"):
            bad += check_text(f"{name} {f}", getattr(s, f), cites, pages, given)
    for f in ("probability_reason", "exit_pe_reason"):
        if len({flat(getattr(s, f)) for s in views.values()}) < 3:
            bad.append(f"{f} is the same text in two scenarios; argue for each one")
    if len({frozenset(flat(d.quote) for d in s.drivers) for s in views.values()}) < 3:
        bad.append("two scenarios rest on the same drivers; give each scenario's own")
    probs = tuple(round(s.probability * 100) for s in views.values())
    if probs in DEFAULT_SETS:
        why = r.default_probabilities_reason or ""
        names = {d.name.lower() for s in views.values() for d in s.drivers}
        if sum(n in why.lower() for n in names) < 2:
            bad.append(f"the probabilities {probs[0]}/{probs[1]}/{probs[2]} are a common default. Set them from this company's "
                       "drivers, or explain in default_probabilities_reason why they fit, naming at least two drivers by "
                       "their exact names")
    return bad


def parse_reply(text: str, company: dict, pages: dict[str, list[str]]) -> FullRunReply:
    body = text.strip()
    m = re.fullmatch(r"```(?:json)?\s*\n(.*)\n```", body, re.DOTALL)
    try:
        r = FullRunReply.model_validate(json.loads(m.group(1) if m else body))
    except json.JSONDecodeError as exc:
        raise FullRunError(f"not JSON: {exc}") from None
    except ValueError as exc:
        raise FullRunError(f"schema: {exc}") from None
    if r.ticker != company["ticker"]:
        raise FullRunError(f"reply is for {r.ticker}, expected {company['ticker']}")
    given = _given(r, company)
    bad = [e for f in r.facts if (e := check_fact(f, pages))]
    for st in r.steps:
        bad += check_text(f"step {st.step}", st.finding, st.citations, pages, given)
    flagged = [r.cash_committed_to_acquisitions] if r.cash_committed_to_acquisitions else []
    for c in [*r.claims, *flagged]:
        if c.tag == "FACT" and not c.citations:
            bad.append(f"FACT claim without a source: {c.text[:60]!r}")
        bad += check_text(f"claim {c.text[:40]!r}", c.text, c.citations, pages, given)
    bad += check_scenarios(r, company, pages)
    if not any(f.name == "cash" for f in r.facts):
        bad.append("no fact named cash; the model always needs it")
    if not any(f.name in ("shares_diluted", "shares") for f in r.facts):
        bad.append("no shares_diluted or shares fact; the model needs one")
    words = json.dumps(r.model_dump(), ensure_ascii=False).replace(company["name"], "")
    for sid in pages:
        words = words.replace(sid, "")
    bad += [f"excluded word {m[0]!r} in: {words[max(m.start() - 50, 0):m.end() + 30]}" for m in BANNED.finditer(words)]
    if bad:
        raise FullRunError("\n".join(f"- {b}" for b in dict.fromkeys(bad)))
    return r


# -- model inputs and record -------------------------------------------------------

def _millions(facts: list[PrintedFact]) -> float:
    return sum(abs(parse_printed(f.printed)) * SCALE[f.unit] for f in facts)


def sales_base(company: dict) -> tuple[float, str]:
    """Last fiscal year's net sales in millions and its source. The company's printed net sales come first: Börsdata's
    revenues can be total income, with capitalised work and other income included."""
    f = _reference(company, "revenues")
    return (f["value"] * SCALE[f["unit"]], f["source_id"]) if f else (company["history_in_millions"][-1]["revenues"], "BORSDATA-REPORTS")


def _reference(company: dict, name: str) -> dict | None:
    """The reference fact of that name for the last fiscal year."""
    fy = f"FY{company['history_in_millions'][-1]['year']}"
    return next((f for f in company["reference_facts"] if f["name"] == name and f["period"] == fy
                 and f["currency"] == company["currency"]), None)


def _rationale(s: ScenarioView, company: dict) -> str:
    """The scenario's case, its drivers with their pages, and the multiple against the company's own history."""
    h = company["own_pe_history"]
    drivers = "; ".join(f"{d.name} ({d.effect.replace('_', ' ')}, {d.source_id} p{d.page})" for d in s.drivers)
    place = (f"{s.exit_pe_vs_history} its own range of {h[h['basis']]['p25']} to {h[h['basis']]['p75']}" if h["basis"]
             else "no own history to compare with")
    return (f"{s.rationale} Probability: {s.probability_reason} Drivers: {drivers}. "
            f"Exit P/E {s.exit_pe:g}, {place}: {s.exit_pe_reason}"
            + (f" The model uses the cap of {cap:g} instead." if (cap := company["exit_pe_cap"]) and s.exit_pe > cap else ""))


def _sources(cites: list) -> str:
    """' (TOY-Q3 p2, TOY-YE p4)'. Written by code from checked citations; the red team gets these pages."""
    return f" ({', '.join(dict.fromkeys(f'{c.source_id} p{c.page}' for c in cites))})" if cites else ""


def net_cash(r: FullRunReply, company: dict, date: dt.date) -> dict:
    """Cash, debt and customer cash from the latest balance sheet. Always in the model, which adds only a positive balance."""
    latest = max(_period_end(f.period, date) for f in r.facts if f.name == "cash")
    # One balance sheet only. Debt lines may carry a suffix, such as interest_bearing_debt_current.
    sheet = lambda p: [f for f in r.facts if f.name.startswith(p) and _period_end(f.period, date) == latest]  # noqa: E731
    cash = [f for f in sheet("cash") if f.name == "cash"]
    debt, cust = sheet("interest_bearing_debt"), sheet("customer_cash")
    if len(cash) > 1:
        raise FullRunError("more than one cash fact for the latest balance sheet; give one")
    # The reference facts were checked when they were extracted. The reply may not use an older sheet or drop a debt line.
    ref = [(f, _period_end(str(f["period"]), date)) for f in company["reference_facts"]
           if f["name"].startswith(("cash_and_equivalents", "interest_bearing_debt")) and f["currency"] == company["currency"]]
    if ref:
        newest = max(d for _, d in ref)
        if latest < newest:
            raise FullRunError(f"cash is from {latest}; the latest balance sheet is {newest}")
        for prefix, facts in (("cash_and_equivalents", cash), ("interest_bearing_debt", debt)):
            known = sum(abs(f["value"]) * SCALE[f["unit"]] for f, d in ref if d == latest and f["name"].startswith(prefix))
            if known and abs(_millions(facts) - known) > 0.01 * known:
                raise FullRunError(f"{prefix} at {latest} adds up to {_millions(facts):g} million in the facts and {known:g} "
                                   "million in the reference facts; give one fact per balance-sheet line")
    return {"cash_m": round(_millions(cash), 3), "debt_m": round(_millions(debt), 3), "customer_cash_m": round(_millions(cust), 3),
            "as_of": _period_end(cash[0].period, date), "source": cash[0].source_id,
            "note": "; ".join(f"{f.name} p{f.page}" for f in [*cash, *debt, *cust])}


def model_inputs(r: FullRunReply, company: dict, date: dt.date, run_id: str) -> dict:
    """Everything the scenario model needs. Sales and dividends are computed here from the stated growth rates."""
    named = lambda n: [f for f in r.facts if f.name == n]  # noqa: E731
    last = company["history_in_millions"][-1]
    net_sales, sales_source = sales_base(company)
    settings = load_settings()
    exit_date, forecast_year = dt.date(date.year + 2, 12, 31), date.year + 3
    n = forecast_year - last["year"]
    share = (named("shares_diluted") or named("shares"))[0]
    shares_m = _millions([share])
    known = last.get("number_of_shares")
    if known and not 0.75 <= shares_m / known <= 1.33:
        raise FullRunError(f"{share.name}: {share.printed} {share.unit} does not fit the share count in the history; "
                           "check the unit")
    # A dividend in the reference facts is the one the meeting decided. A report may print only the board's proposal.
    ref_dps, dps = _reference(company, "dividend_per_share"), named("dividend_per_share")
    ref_ebit = _reference(company, "operating_income_continuing")
    cap = company["exit_pe_cap"]
    assume = lambda v, note=None: {"value": v, "source": run_id, "tag": "ASSUMPTION", **({"note": note} if note else {})}  # noqa: E731
    scen = []
    for name in ("bear", "base", "bull"):
        s = getattr(r, name)
        sales = round(net_sales * (1 + s.sales_growth_per_year) ** n, 1)
        d = {"name": name, "probability": assume(s.probability), "probability_rationale": _rationale(s, company),
             "net_sales_m": assume(sales, f"FY{last['year']} net sales {net_sales:,.1f} ({sales_source}) x (1 + {s.sales_growth_per_year:g}) ^ {n}"),
             "ebit_margin": assume(s.ebit_margin),
             "net_financial_cost_m": assume(round(sales * s.net_financial_cost_share_of_sales, 2)),
             "exit_metric": "pe", "exit_multiple": assume(min(s.exit_pe, cap) if cap else s.exit_pe), "dividends": [],
             **({"exit_multiple_before_cap": assume(s.exit_pe), "exit_multiple_cap": {
                 "value": cap, "source": "BORSDATA-PRICE", "note": "lower of the current P/E and the median of its own history"}}
                if cap else {})}
        if dps or ref_dps:
            paid = ref_dps["value"] if ref_dps else parse_printed(dps[0].printed) * SCALE[dps[0].unit] * 1e6
            fy = last["year"] if ref_dps else _period_end(dps[0].period, date).year        # a year's dividend is paid in May of the next year
            pays = [y for y in range(max(fy + 1, date.year), exit_date.year + 1) if dt.date(y, 5, 20) > date]
            d["dividends"] = [{"date": dt.date(y, 5, 20), "tag": "ASSUMPTION", "source": run_id,
                               "amount_per_share": round(paid * (1 + s.dividend_growth_per_year) ** (y - 1 - fy), 2)} for y in pays]
        scen.append(d)
    out = {"meta": {"sources": [{"source_id": run_id, "type": "other", "title": f"{company['name']} full run, {date}",
                                 "tag": "ASSUMPTION"}]},
           "ticker": company["ticker"], "analysis_date": {"value": date, "source": run_id},
           "price": {"value": company["price"], "unit": company["currency"], "source": "BORSDATA-PRICE",
                     "note": f"Börsdata close {company['price_date']}"},
           "currency": company["currency"],
           "required_return": {"value": settings.required_return, "source": run_id, "note": "config/valuation.yaml"},
           "exit_date": {"value": exit_date, "source": run_id}, "forecast_year": forecast_year,
           "shares_m": {"value": round(shares_m, 6), "unit": "millions", "source": share.source_id,
                        "note": f"{share.name}, p{share.page}"},
           "tax_rate": assume(SWEDISH_TAX_RATE, "Swedish corporate rate"),
           "margin_of_safety": {"value": settings.margin_of_safety, "source": run_id, "note": "config/valuation.yaml"},
           "rounding_step": 1 if company["price"] >= 50 else 0.1, "base_scenario": "base",
           "incremental_margin": assume(r.incremental_margin),
           "current_ebit_margin": {
               "value": round((ref_ebit["value"] * SCALE[ref_ebit["unit"]] if ref_ebit else last["operating_income"]) / net_sales, 4),
               "source": ref_ebit["source_id"] if ref_ebit else sales_source,
               "note": f"FY{last['year']}" + (", continuing business" if ref_ebit else "")},
           "scenarios": scen}
    out["net_cash"] = net_cash(r, company, date)
    return out


def _period_end(period: str, date: dt.date) -> dt.date:
    """The last day of 'Q3-2026', 'H1-2026' or 'FY2025', or the balance-sheet date itself (calendar fiscal years)."""
    p = PC.parse_period(period)
    if p is None:
        raise FullRunError(f"give the period as FY2025, Q3-2026 or 2026-09-30, not {period!r}")
    end = dt.date.fromisoformat(period) if p.months == 0 else dt.date(p.year, p.end, 31 if p.end in (3, 12) else 30)
    if end > date:
        raise FullRunError(f"the period {period!r} ends after the analysis date")
    return end


def record_meta(r: FullRunReply, company: dict, reference: dict, inputs: ModelInput, run_id: str, model: str) -> dict:
    date, ccy, name = inputs.analysis_date, inputs.currency, company["name"]
    res = evaluate(inputs)
    over = inputs.price > res.decision_price
    early = next((s for s in r.steps if s.status == "stop"), None)
    finding = (f"Weighted value {ccy} {res.weighted_value:,.2f} and decision price {ccy} {res.decision_price:,.2f} after a "
               f"{inputs.margin_of_safety:.0%} margin, against {ccy} {inputs.price:,.2f}.")
    gates = [[s.step, s.status.capitalize(), s.finding + _sources(s.citations), *([s.stop_type] if s.stop_type else [])] for s in r.steps]
    gates += [[9, "Stop", finding, "valuation"] if over else [9, "Pass", finding],
              [10, "Not run", "The separate red team has not reviewed this run yet."],
              [12, "Set up", "Checks and triggers are listed under monitoring."]]
    nxt = company["next_report"]
    when = f" after the report on {nxt}" if nxt else ""
    if early:
        ask = f"Step {early.step} stopped ({early.stop_type}). Decide whether {name} is dropped or looked at again{when}."
    elif over:
        ask = (f"Step 9 stopped: decision price {ccy} {res.decision_price:,.2f} against {ccy} {inputs.price:,.2f} on "
               f"{company['price_date']}. Decide whether {name} goes on the watchlist with a price trigger and a rerun{when}.")
    else:
        ask = (f"The price of {ccy} {inputs.price:,.2f} on {company['price_date']} is at or below the decision price of "
               f"{ccy} {res.decision_price:,.2f}. Read the red team's challenges, then decide what further checks {name} needs.")
    claims = [{"text": f"The price is {ccy} {inputs.price:g} at the {company['price_date']} close.", "tag": "FACT",
               "source_ids": ["BORSDATA-PRICE"]}]
    said = lambda c: {"text": c.text + (_sources(c.citations) if len(c.citations) > 1 else ""), "tag": c.tag,  # noqa: E731
                      "source_ids": list(dict.fromkeys(x.source_id for x in c.citations)),
                      **({"page": c.citations[0].page} if c.citations else {})}
    claims += [{"text": "Basis of the figures: " + n["text"] + f" ({n['source_id']} p{n['page']})", "tag": "FACT",
                "source_ids": [n["source_id"]], "page": n["page"]} for n in company["basis_notes"]]
    claims += [said(c) for c in r.claims]
    nc, h = inputs.net_cash, company["own_pe_history"]
    claims.append({"text": f"Net cash from the {nc.as_of} balance sheet is {ccy} {nc.net_m:,.1f} million. " + (
        f"{ccy} {inputs.net_cash_per_share:,.2f} a share is added to each scenario." if nc.net_m > 0 else
        "Net debt is not subtracted, because its interest is in EPS."), "tag": "INFERENCE", "source_ids": [nc.source]})
    if r.cash_committed_to_acquisitions:
        c = said(r.cash_committed_to_acquisitions)
        claims.append({**c, "text": "Cash committed to acquisitions, not deducted in the model: " + c["text"]})
    if h["basis"]:
        a = h[h["basis"]]
        basis = "the next four quarters' EPS" if h["basis"] == "next_year" else "trailing EPS"
        now = f" The current trailing P/E is {h['current_trailing']}." if h["current_trailing"] else ""
        claims.append({"text": f"Own P/E history on {basis}, {a['months']} month-ends from {a['from']} to {a['to']}: median "
                               f"{a['median']}, middle half {a['p25']} to {a['p75']}.{now} The model uses no "
                               f"exit P/E above {company['exit_pe_cap']:g}, the lower of the two.",
                       "tag": "INFERENCE", "source_ids": ["BORSDATA-PRICE", "BORSDATA-REPORTS"]})
    if r.default_probabilities_reason:
        claims.append({"text": f"Why the probabilities are a common set: {r.default_probabilities_reason}", "tag": "INFERENCE",
                       "source_ids": [run_id]})
    claims.append({"text": "Scenario growth, margins, multiples, dividends and probabilities are the model's estimates.",
                   "tag": "ASSUMPTION", "source_ids": [run_id]})
    unknowns = [u.model_dump() for u in r.unknowns]
    if not any(f.name == "dividend_per_share" for f in r.facts) and not _reference(company, "dividend_per_share"):
        unknowns.append({"text": "No dividend per share was found in the reports, so the model has no dividends.",
                         "how_to_find_out": "Check the dividend proposal in the year-end report."})
    warned = company["validation"]["warned"]
    return {
        "instrument": {"name": name, "report_currency": ccy, "price_currency": ccy,
                       "borsdata_ins_id": reference["borsdata_ins_id"]},
        "price_date": dt.date.fromisoformat(company["price_date"]), "data_cutoff": date,
        "source": {"source_id": "BORSDATA-PRICE", "type": "borsdata_api", "retrieved": date,
                   "title": f"Börsdata daily price, {name}, close {company['price_date']}"},
        "extra_sources": [
            {"source_id": run_id, "type": "other", "title": f"{name} full run ({model}, {PROMPT_VERSION}), {date}"},
            {"source_id": "BORSDATA-REPORTS", "type": "borsdata_api", "title": f"Börsdata fiscal years, {name}, after corrections",
             "retrieved": date},
            *[s for s in reference["sources"] if s["type"] == "company_pdf"]],
        "gates": gates,
        "margin_of_safety": {"rationale": f"Flat {inputs.margin_of_safety:.0%}, the default in config/valuation.yaml.",
                             "drivers": {k: getattr(r, k) for k in ("uncertainty", "irreversibility", "information_asymmetry")}},
        "macro_binary_flags": [f.model_dump() for f in r.macro_binary_flags], "risks": r.risks,
        "facts": [{"name": f.name, "value": parse_printed(f.printed), "unit": f.unit, "period": f.period,
                   "source_id": f.source_id, "page": f.page, **({"currency": f.currency} if f.currency else {})}
                  for f in r.facts],
        "claims": claims, "unknowns": unknowns,
        "validation": {"status": "warn" if warned else "pass", "failed_checks": []},
        "run_meta": {"models": [model]},
        "monitoring_checks": [c.model_dump() for c in r.numeric_checks],
        "qualitative_checks": [c.model_dump() for c in r.word_checks],
        "triggers": [{"type": t, "date": dt.date.fromisoformat(nxt)} for t in ("report", "rerun")] if nxt else [],
        "decision": {"question_for_owner": ask}}


# -- run ---------------------------------------------------------------------------

def write_run(r: FullRunReply, company: dict, reference: dict, date: dt.date, model: str, companies: Path = COMPANIES,
              replace: bool = False, name: str | None = None) -> Path:
    """Write inputs, workbook, record and report to runs/<name>/ (the date if no name). Overwrites a run only with `replace`."""
    from src.analysis.report import write_report
    from src.models.export_xlsx import export
    from src.models.records import write_record
    from src.models.scenario import load_any

    name = name or date.isoformat()
    ticker, run_id = company["ticker"], f"FULL-RUN-{name}"
    out = companies / ticker / "runs" / name
    inputs = model_inputs(r, company, date, run_id)
    out.mkdir(parents=True, exist_ok=replace)
    (out / "red_team.json").unlink(missing_ok=True)       # it reviewed the earlier numbers
    dump = lambda f, d: (out / f).write_text(  # noqa: E731
        f"# Written by src/analysis/full_run.py ({model}, {PROMPT_VERSION}), {date}.\n"
        + yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=118), encoding="utf-8")
    dump("model_inputs.yaml", inputs)
    m = load_any(out / "model_inputs.yaml")
    dump("record_meta.yaml", {**record_meta(r, company, reference, m, run_id, model), "separate_red_team": True})
    export(m, out / "model.xlsx")
    write_record(ticker, companies, name)
    write_report(ticker, companies, name)
    return out


def run_company(company: dict, reference: dict, pages: dict[str, list[str]], call: Caller | None, date: dt.date, model: str,
                log_dir: Path, companies: Path = COMPANIES, max_attempts: int = MAX_ATTEMPTS,
                name: str | None = None) -> tuple[str, list[Attempt], list[str]]:
    """Returns (ok | failed | exists | dry-run, attempts, errors). `call` None writes the prompt only."""
    ticker, name = company["ticker"], name or date.isoformat()
    if call is not None and (companies / ticker / "runs" / name).exists():
        return "exists", [], []
    prompt = first = build_prompt(company, pages)
    d = log_dir / PROMPT_VERSION / f"{ticker.replace(' ', '_')}-{name}"
    d.mkdir(parents=True, exist_ok=True)
    (d / "input.json").write_text(json.dumps(prompt, ensure_ascii=False, indent=1), encoding="utf-8")
    if call is None:
        return "dry-run", [], []
    attempts, errors = [], []
    for k in range(1, max_attempts + 1):
        a = call(model, prompt)
        attempts.append(a)
        reply = None
        try:
            if a.stop_reason == "refusal":
                raise FullRunError("model declined (stop_reason refusal)")
            reply = parse_reply(a.text, company, pages)
            model_inputs(reply, company, date, "check")       # period and unit errors count as a failed reply
        except FullRunError as exc:
            reply = None
            errors.append(str(exc)[:6000])
        (d / f"reply_{k}.json").write_text(json.dumps(
            {"model": model, "stop_reason": a.stop_reason, "input_tokens": a.input_tokens, "output_tokens": a.output_tokens,
             "latency_s": a.latency_s, "cost_usd": a.cost_usd, "text": a.text, "error": None if reply else errors[-1],
             "prompt_sha256": hashlib.sha256(json.dumps(prompt, sort_keys=True).encode()).hexdigest()},
            ensure_ascii=False, indent=1), encoding="utf-8")
        if reply:
            write_run(reply, company, reference, date, model, companies, name=name)
            return "ok", attempts, errors
        if a.stop_reason == "refusal":
            break
        # The rejected reply goes back with the message, so what was right is kept.
        prompt = {**first, "messages": [{"role": "user", "content": first["messages"][0]["content"] + "\n\n" + render_prompt(
            "full_run_v2_retry", errors=errors[-1], reply=a.text)}]}
    return "failed", attempts, errors


def rebuild(company: dict, reference: dict, pages: dict[str, list[str]], date: dt.date, log_dir: Path,
            companies: Path = COMPANIES, name: str | None = None) -> str:
    """Write a run again from its saved reply, after a change in the code. Calls no model. A reply that was rejected then
    and passes every check now is used if none was accepted."""
    d = log_dir / PROMPT_VERSION / f"{company['ticker'].replace(' ', '_')}-{name or date}"
    replies = [json.loads(f.read_text(encoding="utf-8")) for f in sorted(d.glob("reply_*.json"))]
    for saved in sorted(replies, key=lambda x: x["error"] is not None):
        try:
            reply = parse_reply(saved["text"], company, pages)
            model_inputs(reply, company, date, "check")
        except FullRunError as exc:
            if saved["error"] is None:
                raise NotReady(f"the accepted reply fails a check now: {exc}") from None
            continue
        write_run(reply, company, reference, date, saved["model"], companies, True, name)
        return "ok"
    raise NotReady("no saved reply passes the checks")


def prepare(store, ticker: str, date: dt.date, docs: dict[str, Path], companies: Path = COMPANIES,
            read=pdf_pages) -> tuple[dict, dict, dict[str, list[str]]]:
    from src.models.rerun import latest_price
    from src.validate.run import load_reference, validate

    reference = load_reference(ticker, companies)
    if reference is None:
        raise NotReady("no reference.yaml: the facts from the company's reports must be extracted first")
    ins_id = reference["borsdata_ins_id"]
    run = validate(store, ins_id, ticker, date, reference, companies)
    price, price_date = latest_price(store, ins_id, date)
    row = store.con.execute("SELECT name FROM instruments WHERE ins_id = ? ORDER BY snapshot_date DESC LIMIT 1", [ins_id]).fetchone()
    days = [c["release_date"] for c in store.report_calendar_for(ins_id) if c.get("release_date")]
    days = [x.date() if isinstance(x, dt.datetime) else x for x in days]
    company = company_input(row[0] if row else ticker, reference, run, price, price_date,
                            min((x for x in days if x > date), default=None),
                            pe_history(store.latest_prices(ins_id), run.corrected_quarters, reference["price_currency"], date))
    return company, reference, load_pages(reference, docs, read)


def main(argv: list[str] | None = None) -> int:
    import os

    from dotenv import load_dotenv

    from src.ingest.store import Store
    from src.pipeline.stages import StageLogger

    cfg = load_config("full_run")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ticker", required=True, nargs="+")
    ap.add_argument("--date", type=dt.date.fromisoformat, required=True, help="analysis date; names the run folder")
    ap.add_argument("--run-name", help="run folder, if not the date; for a second run on the same date")
    ap.add_argument("--dry-run", action="store_true", help="write the exact prompt without calling a model")
    ap.add_argument("--rebuild", action="store_true", help="write the run again from its saved reply; calls no model")
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "db" / "pipeline.duckdb")
    args = ap.parse_args(argv)
    load_dotenv(ROOT / ".env")
    if not args.dry_run and cfg["backend"] == "sdk" and not os.environ.get("ANTHROPIC_API_KEY"):
        print("No Anthropic key found in .env. Add ANTHROPIC_API_KEY, or set backend: cli.", file=sys.stderr)
        return 2
    call = None if args.dry_run else (cli_caller(budget_usd=BUDGET_USD, effort=cfg["effort"]) if cfg["backend"] == "cli"
                                      else anthropic_caller(effort=cfg["effort"]))
    docs = documents_by_sha(DOCUMENTS)
    store = Store(args.db)
    stages = StageLogger(store, f"full-run-{dt.datetime.now(dt.timezone.utc):%Y%m%d-%H%M%S}")
    failed = 0
    try:
        for ticker in args.ticker:
            try:
                company, reference, pages = prepare(store, ticker, args.date, docs)
                if args.rebuild:
                    status = rebuild(company, reference, pages, args.date, ROOT / "data" / "full_run",
                                     name=args.run_name)
                elif call is None:
                    status = run_company(company, reference, pages, None, args.date, cfg["model"], ROOT / "data" / "full_run",
                                         name=args.run_name)[0]
                else:
                    with stages.stage("full_run", ticker=ticker, ins_id=reference["borsdata_ins_id"]) as log:
                        status, att, errors = run_company(company, reference, pages, call, args.date, cfg["model"],
                                                          ROOT / "data" / "full_run", name=args.run_name)
                        log.llm_model, log.cost_usd = cfg["model"], cost_of(cfg["model"], att)
                        log.input_tokens, log.output_tokens = sum(a.input_tokens for a in att), sum(a.output_tokens for a in att)
                        log.status, log.note = status, f"attempts={len(att)}" + (f"; {errors[-1][:300]}" if errors else "")
            except FatalBackendError as exc:
                print(f"stopped at {ticker}: {exc}", file=sys.stderr)
                return 3
            except (ValueError, RuntimeError, subprocess.SubprocessError) as exc:
                status = f"{'not ready' if isinstance(exc, NotReady) else 'error'}: {exc}"[:300]
            failed += status not in ("ok", "exists", "dry-run")
            print(ticker, status, flush=True)
    finally:
        store.close()
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
