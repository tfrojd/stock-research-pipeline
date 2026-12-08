"""Step 10, red team, as its own model call with no shared context.

The call sees three things only: the fixed system prompt
(src/analysis/prompts/red_team_v1.md), the company record without any earlier
red-team text, and the text of the source pages the record cites. It does not
see the analysis session, the repo or any other company.

    uv run python -m src.analysis.red_team --all
    uv run python -m src.analysis.red_team --ticker HACK --run 2026-12-01
    uv run python -m src.analysis.red_team --all --dry-run     # write the exact inputs, call nothing

Model, backend and effort come from config/llm.yaml. Backends are those of `triage_compare`: `sdk` (ANTHROPIC_API_KEY in .env) or
`cli` (`claude -p`: no tools, empty temporary folder, no saved session).

Output per company: red_team.json next to record.json (validated reply, model,
backend, prompt version, hash of the record it reviewed). `src.models.records`
puts it into record.json with fresh_context true, and refuses a red_team.json
that reviewed a different version of the record. The exact input and every raw
reply are saved in data/red_team/<prompt version>/<company>/ (gitignored).

The reply changes no number. If it says the probabilities should move, that is
recorded for the owner; the scenarios stay as they are until someone edits them.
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
from typing import Literal

import yaml
from pydantic import Field

from src.analysis.llm import load_config
from src.analysis.prompts import load_prompt, render_prompt
from src.analysis.schemas.record import (
    CompanyRecord, KillCriterion, ProbabilityView, RedTeamChallenge, Strict, WeakestAssumption,
)
from src.analysis.triage_compare import Attempt, Caller, FatalBackendError, anthropic_caller, cli_caller
from src.pipeline.stages import PRICES_PER_MTOK, StageLogger, cost_usd

ROOT = Path(__file__).resolve().parents[2]
COMPANIES = ROOT / "companies"
DOCUMENTS = ROOT / "data" / "raw" / "documents"
PROMPT_VERSION = "red-team-v1"
BUDGET_USD = 2.0
MAX_PAGE_CHARS = 8000
BANNED = re.compile(r"\b(buy|buying|sell|selling|hold|holding|recommend\w*|outperform|underperform|overweight|"
                    r"underweight)\b", re.IGNORECASE)


class RedTeamError(ValueError):
    pass


class RedTeamResult(Strict):
    """The model's reply. It has no numeric judgment fields (`page` is a citation)."""

    prompt_version: Literal["red-team-v1"]
    record_id: str
    strongest_case: str = Field(min_length=1, max_length=1200)
    challenges: list[RedTeamChallenge] = Field(min_length=3, max_length=8)
    weakest_assumption: WeakestAssumption
    probabilities: ProbabilityView
    kill_criteria: list[KillCriterion] = Field(min_length=2, max_length=6)


# -- input -------------------------------------------------------------------------

def record_input(rec: CompanyRecord) -> dict:
    """The record as the red team sees it: no earlier red team, no build metadata."""
    d = json.loads(rec.model_dump_json(exclude_none=True))
    for k in ("red_team", "run_meta", "decision"):
        d.pop(k, None)
    d["gates"].pop("step10", None)
    d.get("valuation", {}).pop("model", None)      # git commit and paths change without the content changing
    return d


def record_sha(rec: CompanyRecord) -> str:
    return hashlib.sha256(json.dumps(record_input(rec), sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def pdf_page(path: Path, page: int) -> str:
    p = subprocess.run(["pdftotext", "-layout", "-f", str(page), "-l", str(page), str(path), "-"],
                       capture_output=True, text=True, check=True, timeout=60)
    lines = [re.sub(r" {3,}", "  ", x.rstrip()) for x in p.stdout.replace("\f", "").splitlines()]
    return "\n".join(x for x in lines if x.strip())


def documents_by_sha(folder: Path) -> dict[str, Path]:
    return {hashlib.sha256(p.read_bytes()).hexdigest(): p for p in sorted(folder.rglob("*.pdf"))}


def source_extracts(rec: CompanyRecord, docs: dict[str, Path], page_text=pdf_page) -> list[dict]:
    """Every page cited by a fact or claim, matched to the saved PDF by SHA-256.
    A source that cannot be quoted is listed as such, never left out silently."""
    src = {s.source_id: s for s in rec.sources}
    cited: dict[str, set[int]] = {}
    for f in rec.facts:
        cited.setdefault(f.source_id, set()).update({f.page} if f.page else set())
    for c in rec.claims:
        for sid in c.source_ids:
            # a page on a claim with several sources belongs to the first one
            cited.setdefault(sid, set()).update({c.page} if c.page and sid == c.source_ids[0] else set())
    # Pages named in a text as "SOURCE-ID p4", the form src/analysis/full_run.py writes.
    texts = [*(c.text for c in rec.claims), *(g.reason or "" for g in rec.gates.values()),
             *(x.probability_rationale or "" for x in rec.scenarios)]
    for sid in src:
        for m in re.finditer(rf"(?<![\w-]){re.escape(sid)} p(\d+)", " ".join(texts)):
            cited.setdefault(sid, set()).add(int(m[1]))
    out = []
    for sid in sorted(cited):
        s = src[sid]
        path = docs.get(s.sha256) if s.sha256 else None
        if path is None or not cited[sid]:
            why = "no saved document for this source" if path is None else "cited without a page number"
            out.append({"source_id": sid, "title": s.title, "extract": None, "reason": why})
            continue
        for page in sorted(cited[sid]):
            text = page_text(path, page)
            out.append({"source_id": sid, "title": s.title, "page": page, "extract": text[:MAX_PAGE_CHARS],
                        "truncated": len(text) > MAX_PAGE_CHARS})
    return out


def build_prompt(rec: CompanyRecord, extracts: list[dict]) -> dict:
    """Deterministic: same record and documents, same prompt."""
    dump = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False)  # noqa: E731
    schema = RedTeamResult.model_json_schema()
    schema["$defs"]["ProbabilityView"]["properties"]["scenarios"]["items"]["enum"] = [s.name for s in rec.scenarios]
    user = render_prompt("red_team_v1_user", prompt_version=PROMPT_VERSION, schema=dump(schema), record=dump(record_input(rec)),
                         extracts=dump(extracts))
    return {"system": load_prompt("red_team_v1"), "messages": [{"role": "user", "content": user}], "schema": schema}


# -- output ------------------------------------------------------------------------

def parse_reply(text: str, rec: CompanyRecord) -> RedTeamResult:
    body = text.strip()
    m = re.fullmatch(r"```(?:json)?\s*\n(.*)\n```", body, re.DOTALL)     # a code fence around the object is tolerated
    try:
        data = json.loads(m.group(1) if m else body)
    except json.JSONDecodeError as exc:
        raise RedTeamError(f"not JSON: {exc}") from None
    try:
        res = RedTeamResult.model_validate(data)
    except ValueError as exc:
        raise RedTeamError(f"schema: {exc}") from None
    if res.record_id != rec.record_id:
        raise RedTeamError(f"reply is for record {res.record_id}, expected {rec.record_id}")
    unknown = {s for c in res.challenges for s in c.source_ids} - {s.source_id for s in rec.sources}
    if unknown:
        raise RedTeamError(f"source_ids not in the record: {sorted(unknown)}")
    bad_scen = set(res.probabilities.scenarios) - {s.name for s in rec.scenarios}
    if bad_scen:
        raise RedTeamError(f"unknown scenarios: {sorted(bad_scen)}")
    words = json.dumps(res.model_dump(exclude={"record_id"}), ensure_ascii=False)
    for name in [rec.instrument.name, f"{rec.instrument.name} Holding", *(s.source_id for s in rec.sources)]:
        words = words.replace(name, "")
    hit = BANNED.search(words)
    if hit:
        raise RedTeamError(f"reply contains the excluded word {hit.group(0)!r}")
    return res


def _numbers(text: str) -> set[str]:
    out = set()
    for tok in re.findall(r"\d+(?:[ ,. ]\d{3})*(?:[.,]\d+)?", text):
        out.add(re.sub(r"[ , ]", "", tok))
    return out | set(re.findall(r"\d+(?:\.\d+)?", text))


def numbers_not_in_input(res: RedTeamResult, prompt: dict) -> list[str]:
    """Numbers in the reply that the input does not contain, allowing 0.25 for 25%, a rounding of an input
    number, and small counts. Flagged in the record for a human to check, not rejected."""
    known = set()
    for tok in _numbers(prompt["messages"][0]["content"]):
        try:
            known.add(float(tok))
        except ValueError:
            pass
    known |= {round(v * 100, 6) for v in known if v <= 1}
    reply = " ".join([res.strongest_case, *(c.text for c in res.challenges), *res.weakest_assumption.model_dump().values(),
                      res.probabilities.reasoning, *(f"{k.criterion} {k.where_to_see_it}" for k in res.kill_criteria)])
    for c in (s for ch in res.challenges for s in ch.source_ids):
        reply = reply.replace(c, "")
    reply = re.sub(r"(?<=\d),(?=\d{3}\b)", "", reply)
    out = []
    for tok in dict.fromkeys(re.findall(r"\d+(?:\.\d+)?", reply)):
        v, dec = float(tok), len(tok.partition(".")[2])
        if not (v in known or (v <= 12 and not dec) or any(round(k, dec) == v for k in known)):
            out.append(tok)
    return out


# -- run ---------------------------------------------------------------------------

def run_one(call: Caller, model: str, prompt: dict, rec: CompanyRecord,
            max_attempts: int = 2) -> tuple[RedTeamResult | None, list[Attempt], list[str]]:
    """One call, and one fresh retry if the reply fails a check. The retry adds only the check's message."""
    attempts, errors = [], []
    for _ in range(max_attempts):
        p = prompt
        if errors:
            note = load_prompt("red_team_v1_retry") + "\n" + errors[-1]
            p = {**prompt, "messages": [{"role": "user", "content": prompt["messages"][0]["content"] + "\n\n" + note}]}
        a = call(model, p)
        attempts.append(a)
        if a.stop_reason == "refusal":
            errors.append("model declined (stop_reason refusal)")
            break
        try:
            return parse_reply(a.text, rec), attempts, errors
        except RedTeamError as exc:
            errors.append(str(exc)[:600])
    return None, attempts, errors


def targets(companies: Path = COMPANIES) -> list[tuple[str, str | None]]:
    """(ticker, dated run or None) for every full run: a record_meta.yaml with a red_team section, a rerun of one, or a
    run by src/analysis/full_run.py."""
    out = []
    for f in sorted([*companies.glob("*/record_meta.yaml"), *companies.glob("*/runs/*/record_meta.yaml")]):
        if {"red_team", "carried_from", "separate_red_team"} & set(yaml.safe_load(f.read_text(encoding="utf-8"))):
            rel = f.relative_to(companies).parts
            out.append((rel[0], rel[2] if rel[1] == "runs" else None))
    return out


def company_dir(ticker: str, run: str | None, companies: Path = COMPANIES) -> Path:
    return companies / ticker / "runs" / run if run else companies / ticker


def is_current(path: Path, rec: CompanyRecord) -> bool:
    if not path.exists():
        return False
    d = json.loads(path.read_text(encoding="utf-8"))
    return d["record_sha256"] == record_sha(rec) and d["prompt_version"] == PROMPT_VERSION


def cost_of(model: str, attempts: list[Attempt]) -> float | None:
    if attempts and all(a.cost_usd is not None for a in attempts):
        return sum(a.cost_usd for a in attempts)
    if model not in PRICES_PER_MTOK:
        return None       # unknown, never guessed
    return cost_usd(model, sum(a.input_tokens for a in attempts), sum(a.output_tokens for a in attempts))


def review(ticker: str, run: str | None, call: Caller | None, backend: str, model: str, docs: dict[str, Path],
           log_dir: Path, stages: StageLogger | None = None, companies: Path = COMPANIES, force: bool = False,
           page_text=pdf_page, today: dt.date | None = None, effort: str = "high") -> str:
    """Red-team one company. Returns ok, current, failed or dry-run. `call` None writes the input only."""
    from src.analysis.report import write_report
    from src.models.records import build_record, write_record

    rec = build_record(ticker, companies, run, red_team=False)
    out = company_dir(ticker, run, companies) / "red_team.json"
    if call is not None and not force and is_current(out, rec):
        return "current"
    prompt = build_prompt(rec, source_extracts(rec, docs, page_text))
    # A second run on one date has the same record_id, so a named run logs under its folder name.
    d = log_dir / PROMPT_VERSION / (f"{ticker}-{run}" if run else rec.record_id).replace(" ", "_")
    d.mkdir(parents=True, exist_ok=True)
    (d / "input.json").write_text(json.dumps(prompt, ensure_ascii=False, indent=1), encoding="utf-8")
    if call is None:
        return "dry-run"

    def go():
        res, attempts, errors = run_one(call, model, prompt, rec)
        for n, a in enumerate(attempts, 1):
            (d / f"reply_{n}.json").write_text(json.dumps(
                {"model": model, "backend": backend, "stop_reason": a.stop_reason, "input_tokens": a.input_tokens,
                 "output_tokens": a.output_tokens, "latency_s": a.latency_s, "cost_usd": a.cost_usd, "text": a.text,
                 "error": errors[n - 1] if n <= len(errors) else None}, ensure_ascii=False, indent=1), encoding="utf-8")
        return res, attempts, errors

    if stages:
        with stages.stage("red_team", ticker=ticker, ins_id=rec.instrument.borsdata_ins_id) as log:
            res, attempts, errors = go()
            log.llm_model, log.cost_usd = model, cost_of(model, attempts)
            log.input_tokens = sum(a.input_tokens for a in attempts)
            log.output_tokens = sum(a.output_tokens for a in attempts)
            log.status = "ok" if res else "schema_error"
            log.note = f"backend={backend}; attempts={len(attempts)}" + (f"; {'; '.join(errors)[:300]}" if errors else "")
    else:
        res, attempts, errors = go()
    if res is None:
        return "failed"
    out.write_text(json.dumps({
        "prompt_version": PROMPT_VERSION, "model": model, "backend": backend, "effort": effort,
        "run_date": (today or dt.date.today()).isoformat(), "record_sha256": record_sha(rec),
        "prompt_sha256": hashlib.sha256(json.dumps(prompt, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
        "numbers_not_in_input": numbers_not_in_input(res, prompt),
        "reply": json.loads(res.model_dump_json(exclude_none=True)),
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_record(ticker, companies, run)
    write_report(ticker, companies, run)
    return "ok"


def main(argv: list[str] | None = None) -> int:
    import os

    from dotenv import load_dotenv

    from src.ingest.store import Store

    cfg = load_config("red_team")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--ticker")
    g.add_argument("--all", action="store_true", help="every full run; finished companies are skipped")
    ap.add_argument("--run", help="dated run folder, with --ticker")
    ap.add_argument("--backend", choices=("sdk", "cli"), default=cfg["backend"])
    ap.add_argument("--model", default=cfg["model"])
    ap.add_argument("--force", action="store_true", help="review again even if red_team.json is current")
    ap.add_argument("--dry-run", action="store_true", help="write the exact inputs without calling a model")
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "db" / "pipeline.duckdb")
    args = ap.parse_args(argv)
    load_dotenv(ROOT / ".env")
    if not args.dry_run and args.backend == "sdk" and not (
            os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        print("No Anthropic key found in .env. Add ANTHROPIC_API_KEY, or use --backend cli.", file=sys.stderr)
        return 2
    call = None if args.dry_run else (cli_caller(budget_usd=BUDGET_USD, effort=cfg["effort"]) if args.backend == "cli"
                                      else anthropic_caller(effort=cfg["effort"]))
    todo = targets() if args.all else [(args.ticker, args.run)]
    docs = documents_by_sha(DOCUMENTS)
    now = dt.datetime.now(dt.timezone.utc)
    store = None if args.dry_run else Store(args.db)
    stages = StageLogger(store, f"red-team-{now:%Y%m%d-%H%M%S}") if store else None
    failed = 0
    try:
        for ticker, run in todo:
            try:
                status = review(ticker, run, call, args.backend, args.model, docs, ROOT / "data" / "red_team",
                                stages, force=args.force, effort=cfg["effort"])
            except FatalBackendError as exc:
                print(f"stopped at {ticker}: {exc}. Run the same command again to resume.", file=sys.stderr)
                return 3
            except (RuntimeError, subprocess.SubprocessError) as exc:     # one company's transport error
                status = f"error: {type(exc).__name__}: {exc}"[:200]
            failed += status.startswith(("failed", "error"))
            print(ticker, run or "", status, flush=True)
        if stages:
            print(json.dumps(stages.summary(), default=str))
    finally:
        if store:
            store.close()
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
