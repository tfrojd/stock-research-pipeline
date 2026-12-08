"""Triage model comparison (Phase 2 pilot): the same prompt to each model,
replies validated against TriageResult (one retry on a schema failure),
tokens, cost, latency and status logged to stage_runs, and a neutral
side-by-side report.

    uv run python -m src.analysis.triage_compare --models MODEL_A MODEL_B --date 2026-11-24
    uv run python -m src.analysis.triage_compare --models MODEL_A MODEL_B --date 2026-11-24 --include-blocked
    uv run python -m src.analysis.triage_compare --models MODEL_A MODEL_B --backend cli \
        --inputs data/triage/inputs/all_2026-12-01 \
        --baseline data/triage/session/all_2026-12-01

`--inputs` sends the saved runner inputs as they are. Each finished (company, model) pair is written to
data/triage/compare/<inputs folder>/<prompt version>/, so a run stopped by a usage limit resumes where it stopped.

By default only companies that pass the corrected validation gate are sent
(CLAUDE.md: validation failures block the company before any AI step).
`--include-blocked` sends all pilot companies, labelled in the report.

Backends (`--backend`):
- `sdk` (default): Anthropic SDK; needs ANTHROPIC_API_KEY in .env (gitignored).
- `cli`: the Claude Code CLI (`claude -p`) under a Claude subscription,
  no API key. Each call runs in an empty temporary folder with no tools, no
  MCP servers, no slash commands and no saved session; the triage system
  prompt replaces the default one. Tokens, cost and duration come from the
  CLI's JSON (`usage`, `total_cost_usd`, `duration_ms`); the cost is the CLI's
  API-equivalent figure, not a bill, and the CLI may add overhead tokens.
  A login or usage-limit error stops the whole run.

Keys and tokens are never printed. This is a model comparison on a
provisional screen, not a selection.
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import subprocess
import sys
import tempfile
import threading
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable

from src.analysis import triage as T
from src.pipeline.stages import StageLogger, cost_usd

ROOT = Path(__file__).resolve().parents[2]
MODELS = ("claude-haiku-5-5", "claude-sonnet-5-5")
EFFORT = "medium"        # same effort for both models, set explicitly (defaults differ by model)
MAX_TOKENS = 16000


@dataclass
class Attempt:
    text: str
    input_tokens: int
    output_tokens: int
    stop_reason: str | None
    latency_s: float
    cost_usd: float | None = None   # reported by the backend (CLI); else computed from tokens


@dataclass
class Outcome:
    ins_id: int
    ticker: str
    name: str
    model: str
    status: str                      # ok | schema_error | refusal | error
    result: T.TriageResult | None
    attempts: list[Attempt] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    @property
    def input_tokens(self) -> int:
        return sum(a.input_tokens for a in self.attempts)

    @property
    def output_tokens(self) -> int:
        return sum(a.output_tokens for a in self.attempts)

    @property
    def latency_s(self) -> float:
        return sum(a.latency_s for a in self.attempts)

    @property
    def cost(self) -> float:
        if self.attempts and all(a.cost_usd is not None for a in self.attempts):
            return sum(a.cost_usd for a in self.attempts)
        return cost_usd(self.model, self.input_tokens, self.output_tokens) or 0.0


Caller = Callable[[str, dict], Attempt]


def anthropic_caller(client=None, clock=time.monotonic, effort: str = EFFORT) -> Caller:
    """Real model call. Thinking runs as each model's default (adaptive);
    effort is fixed for a like-for-like comparison. No refusal fallback: a
    second model answering would contaminate the comparison."""
    import anthropic

    client = client or anthropic.Anthropic()

    def call(model: str, prompt: dict) -> Attempt:
        t0 = clock()
        resp = client.messages.create(
            model=model, max_tokens=MAX_TOKENS, system=prompt["system"], messages=prompt["messages"],
            output_config={"effort": effort},
        )
        text = "".join(b.text for b in resp.content if getattr(b, "type", None) == "text")
        return Attempt(text, resp.usage.input_tokens, resp.usage.output_tokens, resp.stop_reason, clock() - t0)

    return call


class FatalBackendError(RuntimeError):
    """Stops the run: not logged in, usage limit, missing CLI."""


_FATAL = ("not logged in", "please run /login", "usage limit", "rate limit", "credit balance", "invalid api key")


def cli_caller(run=subprocess.run, cli: str = "claude", budget_usd: float = 0.50,
               effort: str = EFFORT) -> Caller:
    """Claude Code CLI backend (no API key; a Claude subscription)."""

    def call(model: str, prompt: dict) -> Attempt:
        cmd = [cli, "-p", "--model", model, "--effort", effort, "--output-format", "json",
               "--system-prompt", prompt["system"], "--tools", "", "--no-session-persistence",
               "--strict-mcp-config", "--disable-slash-commands", "--max-budget-usd", str(budget_usd)]
        if prompt.get("schema"):
            cmd += ["--json-schema", json.dumps(prompt["schema"])]
        user = prompt["messages"][0]["content"]
        with tempfile.TemporaryDirectory() as empty:   # no project files or CLAUDE.md in reach
            try:
                proc = run(cmd, input=user, capture_output=True, text=True, cwd=empty, timeout=600)
            except FileNotFoundError:
                raise FatalBackendError(f"{cli} not found on PATH") from None
        try:
            d = json.loads(proc.stdout)
        except json.JSONDecodeError:
            raise RuntimeError(f"CLI returned non-JSON output (exit {proc.returncode})") from None
        text = d.get("result") or ""
        if d.get("structured_output") is not None:
            text = json.dumps(d["structured_output"], ensure_ascii=False)
        if d.get("is_error"):
            msg = str(text)[:200]
            if any(f in msg.lower() for f in _FATAL) or d.get("api_error_status") in (401, 403, 429):
                raise FatalBackendError(f"CLI: {msg}")
            raise RuntimeError(f"CLI error: {msg}")
        u = d.get("usage") or {}
        inp = (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0) + \
            (u.get("cache_read_input_tokens") or 0)
        return Attempt(text, inp, u.get("output_tokens") or 0, d.get("stop_reason"),
                       (d.get("duration_ms") or 0) / 1000, d.get("total_cost_usd"))

    return call


def run_one(call: Caller, model: str, inputs: dict, max_attempts: int = 2) -> Outcome:
    """One retry after a failed check; the retry carries the check's message."""
    first = prompt = T.build_prompt(inputs)
    out = Outcome(inputs["ins_id"], inputs["ticker"], inputs["name"], model, "error", None)
    for _ in range(max_attempts):
        try:
            a = call(model, prompt)
        except FatalBackendError:
            raise
        except Exception as exc:  # network / API errors: recorded, not retried here (the SDK retries)
            out.errors.append(f"{type(exc).__name__}: {exc}"[:300])
            out.status = "error"
            return out
        out.attempts.append(a)
        if a.stop_reason == "refusal":
            out.status = "refusal"
            out.errors.append("model declined (stop_reason refusal)")
            return out
        try:
            out.result = T.parse_response(a.text, expected_ins_id=inputs["ins_id"])
            out.status = "ok"
            return out
        except T.TriageError as exc:
            out.errors.append(str(exc)[:300])
            out.status = "schema_error"
            prompt = {**first, "messages": [{"role": "user", "content": first["messages"][0]["content"] + "\n\n"
                                              + T.RETRY + "\n" + str(exc)[:1000]}]}
    return out


def agreement(a: T.TriageResult, b: T.TriageResult) -> dict[str, bool]:
    fields = {"step1": a.step1.verdict == b.step1.verdict,
              "step2": a.step2.verdict == b.step2.verdict,
              "proceed": a.proceed_to_full_analysis == b.proceed_to_full_analysis,
              "binary": a.step2.binary_outcome == b.step2.binary_outcome}
    fields["all"] = all(fields.values())
    return fields


def load_pilot(date: str, store, include_blocked: bool) -> list[tuple[dict, list[dict], dict]]:
    full = json.loads((ROOT / "data" / "screen" / date / "screen_full.json").read_text(encoding="utf-8"))
    pilot_ids = {int(line.split(",")[1]) for line in
                 (ROOT / "archive" / "docs" / "pilot" / f"shortlist_{date}.csv").read_text().splitlines()[1:]
                 if line.split(",")[5] == "True"}
    out = []
    for row in sorted((r for r in full["eligible"] if r["ins_id"] in pilot_ids), key=lambda r: r["rank"]):
        cur = store.con.execute(
            "SELECT * EXCLUDE (raw) FROM reports_latest WHERE ins_id = ? AND report_type = 'year' "
            "ORDER BY year DESC LIMIT 5", [row["ins_id"]])
        cols = [d[0] for d in cur.description]
        hist = [dict(zip(cols, x)) for x in cur.fetchall()][::-1]
        vr = store.con.execute(
            "SELECT check_id, status, severity FROM validation_results WHERE ins_id = ? AND run_kind = 'corrected' "
            "AND run_id = (SELECT run_id FROM validation_results WHERE ins_id = ? ORDER BY run_at DESC LIMIT 1)",
            [row["ins_id"], row["ins_id"]]).fetchall()
        blocked = any(st == "fail" and sev == "block" for _, st, sev in vr)
        validation = {"blocked": blocked,
                      "failed": sorted(c for c, st, sev in vr if st == "fail" and sev == "block"),
                      "warned": sorted(c for c, st, _ in vr if st == "warn")}
        if blocked and not include_blocked:
            continue
        out.append((row, hist, validation))
    return out


def run_compare(items, call: Caller, stages: StageLogger | None, raw_dir: Path | None,
                models=MODELS) -> list[tuple[dict, dict[str, Outcome]]]:
    results = []
    for row, hist, validation in items:
        inputs = T.build_inputs(row, hist, validation)
        per = {}
        for model in models:
            ctx = stages.stage("triage", ticker=row["ticker"], ins_id=row["ins_id"]) if stages else None
            rec = ctx.__enter__() if ctx else None
            o = run_one(call, model, inputs)
            if rec:
                rec.llm_model, rec.input_tokens, rec.output_tokens = model, o.input_tokens, o.output_tokens
                rec.cost_usd = o.cost
                rec.status = "ok" if o.status == "ok" else o.status
                rec.note = f"attempts={len(o.attempts)} latency_s={o.latency_s:.2f}" + (
                    f" errors={'; '.join(o.errors)}" if o.errors else "")
                ctx.__exit__(None, None, None)
            if raw_dir is not None:
                raw_dir.mkdir(parents=True, exist_ok=True)
                for n, a in enumerate(o.attempts, 1):
                    (raw_dir / f"{row['ins_id']}_{model}_{n}.json").write_text(json.dumps({
                        "ins_id": row["ins_id"], "ticker": row["ticker"], "model": model, "attempt": n,
                        "stop_reason": a.stop_reason, "input_tokens": a.input_tokens,
                        "output_tokens": a.output_tokens, "latency_s": a.latency_s, "text": a.text},
                        ensure_ascii=False, indent=1))
            per[model] = o
        results.append(({**row, "validation": validation}, per))
    return results


def load_saved(inputs_dir: Path) -> list[dict]:
    """Saved runner inputs (data/triage/inputs/<set>/<ins_id>.json), by screen rank."""
    out = [json.loads(f.read_text(encoding="utf-8"))["inputs"] for f in inputs_dir.glob("*.json")
           if not f.name.startswith("_")]
    return sorted(out, key=lambda i: i["screen"]["rank"] or 0)


def _save_outcome(o: Outcome, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    d = {"ins_id": o.ins_id, "ticker": o.ticker, "name": o.name, "model": o.model, "prompt_version": T.PROMPT_VERSION,
         "status": o.status, "errors": o.errors, "attempts": [asdict(a) for a in o.attempts]}
    path.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def _load_outcome(path: Path) -> Outcome:
    d = json.loads(path.read_text(encoding="utf-8"))
    att = [Attempt(**a) for a in d["attempts"]]
    res = T.parse_response(att[-1].text, expected_ins_id=d["ins_id"]) if d["status"] == "ok" else None
    return Outcome(d["ins_id"], d["ticker"], d["name"], d["model"], d["status"], res, att, d["errors"])


def run_saved(inputs: list[dict], call: Caller, out_dir: Path, stages: StageLogger | None = None, models=MODELS,
              workers: int = 4, stage: str = "triage_compare") -> list[tuple[dict, dict[str, Outcome]]]:
    """Send saved inputs to each model. Finished pairs on disk are reused; transport errors are tried again on the
    next run. A login or usage-limit error cancels what has not started and is raised after running calls are saved."""
    path = lambda i, m: out_dir / f"{i['ins_id']}_{m}.json"  # noqa: E731
    done = {(i["ins_id"], m): _load_outcome(path(i, m)) for i in inputs for m in models if path(i, m).exists()}
    todo = [(i, m) for i in inputs for m in models
            if (i["ins_id"], m) not in done or done[(i["ins_id"], m)].status == "error"]
    fatal: FatalBackendError | None = None
    stop = threading.Event()

    def guarded(model: str, prompt: dict) -> Attempt:
        if stop.is_set():
            raise FatalBackendError("stopped after an earlier login or usage-limit error")
        try:
            return call(model, prompt)
        except FatalBackendError:
            stop.set()
            raise

    with cf.ThreadPoolExecutor(workers) as pool:
        futs = {pool.submit(run_one, guarded, m, i): (i, m) for i, m in todo}
        for f in cf.as_completed(futs):
            i, m = futs[f]
            if f.cancelled():
                continue
            try:
                o = f.result()
            except FatalBackendError as exc:
                fatal = fatal or exc
                for g in futs:
                    g.cancel()
                continue
            _save_outcome(o, path(i, m))
            done[(i["ins_id"], m)] = o
            if stages:   # logged from this thread only: DuckDB connections are not shared between threads
                with stages.stage(stage, ticker=i["ticker"], ins_id=i["ins_id"]) as rec:
                    rec.llm_model, rec.input_tokens, rec.output_tokens = m, o.input_tokens, o.output_tokens
                    rec.cost_usd, rec.status = o.cost, o.status
                    rec.note = f"attempts={len(o.attempts)} latency_s={o.latency_s:.2f}"
    if fatal:
        raise fatal
    return [({"ins_id": i["ins_id"], "ticker": i["ticker"], "name": i["name"], "rank": i["screen"]["rank"],
              "validation": i["validation"]}, {m: done[(i["ins_id"], m)] for m in models}) for i in inputs]


def load_baseline(replies_dir: Path, ids: list[int]) -> dict[int, T.TriageResult]:
    out = {}
    for i in ids:
        f = replies_dir / f"{i}.json"
        if f.exists():
            out[i] = T.parse_response(f.read_text(encoding="utf-8"), expected_ins_id=i)
    return out


def render_baseline(results, baseline: dict[int, T.TriageResult], models=MODELS) -> list[str]:
    """Each model against the saved session replies. The baseline is another model's judgment, not the truth."""
    n_yes = sum(b.proceed_to_full_analysis for b in baseline.values())
    lines = ["## Agreement with the session baseline", "",
             f"The baseline is the {len(baseline)} triage replies written earlier in a Claude Code session "
             f"({n_yes} proceed). It is another model's judgment, not a correct answer, so this measures "
             "consistency, not accuracy.", "",
             "| Model | Compared | Step 1 | Step 2 | Proceed | Binary | All four | Baseline proceeds also proceeding | "
             "Extra proceeds |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    detail = []
    for m in models:
        pairs = [(row, per[m].result, baseline[row["ins_id"]]) for row, per in results
                 if per[m].status == "ok" and row["ins_id"] in baseline]
        ag = [agreement(a, b) for _, a, b in pairs]
        n = len(pairs)
        pc = lambda k: f"{sum(x[k] for x in ag)} ({sum(x[k] for x in ag) / max(n, 1):.0%})"  # noqa: E731
        yes = [p for p in pairs if p[2].proceed_to_full_analysis]
        kept = [p for p in yes if p[1].proceed_to_full_analysis]
        extra = [p for p in pairs if p[1].proceed_to_full_analysis and not p[2].proceed_to_full_analysis]
        lines.append(f"| `{m}` | {n} | {pc('step1')} | {pc('step2')} | {pc('proceed')} | {pc('binary')} | {pc('all')} | "
                     f"{len(kept)} of {len(yes)} | {len(extra)} |")
        missed = [row["ticker"] for row, a, _ in yes if not a.proceed_to_full_analysis]
        detail.append(f"- `{m}` stops these baseline proceeds: {', '.join(missed) or 'none'}.")
    return lines + [""] + detail + [""]


def _cell(s: Any) -> str:
    return str(s if s is not None else "-").replace("|", "/").replace("\n", " ")


def render_report(results, date: str, models=MODELS, include_blocked: bool = False, backend: str = "sdk",
                  inputs_label: str | None = None, baseline: dict[int, T.TriageResult] | None = None) -> str:
    a_m, b_m = models
    lines = [f"# Triage model comparison, {date}", "",
             "A comparison of two models on the same Steps 1-2 triage prompt. The companies come from "
             + (f"the saved inputs in `{inputs_label}` (screen v1)" if inputs_label else
                "the **provisional** v0 screen (archive/docs/phase2-plan.md)")
             + ", so this compares models; it is not a selection "
             "of companies. Verdicts are the models' text judgments on pipeline-computed inputs.", "",
             f"- Models: `{a_m}` and `{b_m}`, same prompt (`{T.PROMPT_VERSION}`), effort `{EFFORT}`, "
             "adaptive thinking (model default), no refusal fallback.",
             f"- Companies sent: {len(results)}"
             + (" (all pilot companies, including those blocked by the validation gate)" if include_blocked
                else " (only those that passed the corrected validation gate)") + ".",
             "- Replies are validated against `TriageResult`; one retry on a schema failure.",
             "- Backend: " + ("Claude Code CLI (`claude -p`) under a Claude subscription, so the runs are not "
                              "billed per call. Cost is the CLI's API-equivalent `total_cost_usd`, and token "
                              "counts may include CLI overhead." if backend == "cli" else
                              "Anthropic SDK; cost computed in code at list prices."), ""]
    if include_blocked:
        lines += ["**Exception (approved by the owner, 2026-11-24, this comparison only):** companies blocked by "
                  "the validation gate were sent as a one-off model test. The gate still blocks real records, "
                  "and no triage result here feeds a company record.", ""]
    both = [(row, per) for row, per in results if all(per[m].status == "ok" for m in models)]
    agree = [agreement(per[a_m].result, per[b_m].result) for _, per in both]
    lines += ["## Summary", ""]
    if agree:
        for k, label in (("all", "All four fields"), ("step1", "Step 1 verdict"), ("step2", "Step 2 verdict"),
                         ("proceed", "Proceed to full analysis"), ("binary", "Binary outcome flag")):
            n = sum(x[k] for x in agree)
            lines.append(f"- {label}: {n} of {len(agree)} agree ({n / len(agree):.0%})")
    else:
        lines.append("- No company has a valid reply from both models.")
    lines += ["", "| Model | Valid | Schema failures | Refusals | Errors | Retries used | Input tokens | "
              "Output tokens | Cost (USD) | Cost per company | Time (s) | Time per company (s) |",
              "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for m in models:
        os_ = [per[m] for _, per in results]
        n = max(len(os_), 1)
        cost = sum(o.cost for o in os_)
        t = sum(o.latency_s for o in os_)
        lines.append(f"| `{m}` | {sum(o.status == 'ok' for o in os_)} | {sum(o.status == 'schema_error' for o in os_)} | "
                     f"{sum(o.status == 'refusal' for o in os_)} | {sum(o.status == 'error' for o in os_)} | "
                     f"{sum(len(o.attempts) > 1 for o in os_)} | {sum(o.input_tokens for o in os_)} | "
                     f"{sum(o.output_tokens for o in os_)} | {cost:.4f} | {cost / n:.4f} | {t:.1f} | {t / n:.1f} |")
    if baseline:
        lines += ["", *render_baseline(results, baseline, models)]
    lines += ["", ("Costs are the CLI's reported API-equivalent figures." if backend == "cli" else
                   "Costs are computed in code from the reported token counts at list prices "
                   "(src/pipeline/stages.py), not estimated by a model."), "",
              "## Per company", "",
              f"| Rank | Company | Gate | {a_m} S1 / S2 / proceed | {b_m} S1 / S2 / proceed | Agreement |",
              "| --- | --- | --- | --- | --- | --- |"]

    def v(o: Outcome) -> str:
        if o.status != "ok":
            return o.status
        r = o.result
        return f"{r.step1.verdict} / {r.step2.verdict} / {'yes' if r.proceed_to_full_analysis else 'no'}"

    for row, per in results:
        gate = "blocked " + ",".join(row["validation"]["failed"]) if row["validation"]["blocked"] else "passed"
        if all(per[m].status == "ok" for m in models):
            ag = agreement(per[a_m].result, per[b_m].result)
            agt = "agree" if ag["all"] else "differ: " + ", ".join(k for k, x in ag.items() if k != "all" and not x)
        else:
            agt = "n/a"
        lines.append(f"| {row['rank']} | {_cell(row['name'])} ({_cell(row['ticker'])}) | {gate} | {v(per[a_m])} | "
                     f"{v(per[b_m])} | {agt} |")
    lines += ["", "## Where they differ", ""]
    diffs = [(row, per) for row, per in both if not agreement(per[a_m].result, per[b_m].result)["all"]]
    if not diffs:
        lines.append("No disagreements among companies with two valid replies.")
    for row, per in diffs:
        lines.append(f"### {row['name']} ({row['ticker']})")
        for m in models:
            r = per[m].result
            lines.append(f"- `{m}`: Step 1 {r.step1.verdict}: {_cell(r.step1.could_price_be_wrong)} "
                         f"Step 2 {r.step2.verdict}: drivers {', '.join(r.step2.key_drivers)}; "
                         f"stop reason: {_cell(r.stop_reason)}; confidence {r.confidence}.")
        lines.append("")
    failures = [(row, m, per[m]) for row, per in results for m in models if per[m].status != "ok"]
    if failures:
        lines += ["## Failures", ""]
        for row, m, o in failures:
            lines.append(f"- {row['name']} (`{m}`): {o.status}; {_cell('; '.join(o.errors))}")
        lines.append("")
    lines += ["---", "Generated by `src.analysis.triage_compare`. Raw replies are in data/triage/ (gitignored)."]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    import os

    from dotenv import load_dotenv

    from src.ingest.store import Store

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--models", nargs=2, required=True, metavar="MODEL", help="the two models to compare; there is no default")
    ap.add_argument("--date", help="screen date, e.g. 2026-11-24 (v0 pilot; not used with --inputs)")
    ap.add_argument("--inputs", type=Path, help="folder of saved runner inputs to send instead")
    ap.add_argument("--baseline", type=Path, help="folder of saved replies to compare both models with")
    ap.add_argument("--workers", type=int, default=4, help="parallel calls with --inputs")
    ap.add_argument("--include-blocked", action="store_true")
    ap.add_argument("--backend", choices=("sdk", "cli"), default="sdk")
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "db" / "pipeline.duckdb")
    args = ap.parse_args(argv)
    if not args.date and not args.inputs:
        ap.error("give --date or --inputs")
    load_dotenv(ROOT / ".env")
    if args.backend == "sdk" and not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        print("No Anthropic key found. Add a line ANTHROPIC_API_KEY=... to .env in the repo root "
              "(.env is gitignored and checked by the pre-push hook), then rerun.", file=sys.stderr)
        return 2
    now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None, microsecond=0)
    store = Store(args.db)
    try:
        items = [] if args.inputs else load_pilot(args.date, store, args.include_blocked)
        saved = load_saved(args.inputs) if args.inputs else []
        baseline = load_baseline(args.baseline, [i["ins_id"] for i in saved]) if args.baseline else None
        stages = StageLogger(store, f"triage-compare-{now:%Y%m%d-%H%M%S}")
        caller = cli_caller() if args.backend == "cli" else anthropic_caller()
        try:
            if args.inputs:
                results = run_saved(saved, caller, ROOT / "data" / "triage" / "compare" / args.inputs.name / T.PROMPT_VERSION, stages,
                                    models=tuple(args.models), workers=args.workers)
            else:
                results = run_compare(items, caller, stages, ROOT / "data" / "triage" / now.date().isoformat(),
                                      models=tuple(args.models))
        except FatalBackendError as exc:
            print(f"stopped: {exc}", file=sys.stderr)
            return 3
        out = ROOT / "archive" / "docs" / "pilot" / f"triage_compare_{now.date().isoformat()}.md"
        out.write_text(render_report(results, now.date().isoformat(), tuple(args.models), include_blocked=args.include_blocked,
                                     backend=args.backend, baseline=baseline,
                                     inputs_label=f"data/triage/inputs/{args.inputs.name}/" if args.inputs else None),
                       encoding="utf-8")
        print(out)
        print(json.dumps(stages.summary(), indent=1, default=str))
    finally:
        store.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
