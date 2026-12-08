"""One-model triage fallback written in a Claude Code session (no API, no CLI).

The session reads the exact runner inputs (data/triage/inputs/<ins_id>.json,
dumped with src.analysis.triage) and writes one JSON reply per company to
data/triage/session/<ins_id>.json. This module validates each reply with the
same checks as the runner (schema, company match, no buy/sell/hold wording),
logs it to stage_runs with backend "session" (tokens and cost unknown, so
null), and writes archive/docs/pilot/triage_session_<date>.md.

    uv run python -m src.analysis.triage_session --date 2026-11-24 --model claude-opus-5-5
    uv run python -m src.analysis.triage_session --date 2026-11-26 --model claude-opus-5-5 --variant v1 \
        --inputs data/triage/inputs/v1_2026-11-26 --replies data/triage/session/v1_2026-11-26
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

from src.analysis import triage as T

ROOT = Path(__file__).resolve().parents[2]


def load(inputs_dir: Path, replies_dir: Path) -> list[dict]:
    out = []
    for f in sorted(p for p in inputs_dir.glob("*.json") if not p.name.startswith("_")):
        inp = json.loads(f.read_text(encoding="utf-8"))["inputs"]
        rf = replies_dir / f.name
        retries = sorted(replies_dir.glob(f"{f.stem}.attempt*.json"))
        item = {"inputs": inp, "result": None, "error": None, "first_attempt_error": None,
                "attempts": 1 + len(retries)}
        for prev in retries:   # earlier failed attempts, kept for the record
            try:
                T.parse_response(prev.read_text(encoding="utf-8"), expected_ins_id=inp["ins_id"])
            except T.TriageError as exc:
                item["first_attempt_error"] = str(exc).replace("(buy/sell/hold)", "(banned word)")[:200]
        if not rf.exists():
            item["error"] = "no reply"
        else:
            try:
                item["result"] = T.parse_response(rf.read_text(encoding="utf-8"), expected_ins_id=inp["ins_id"])
            except T.TriageError as exc:
                item["error"] = str(exc)[:300]
        out.append(item)
    return sorted(out, key=lambda x: x["inputs"]["screen"]["rank"] or 0)


def render(items: list[dict], date: str, model: str) -> str:
    ok = [i for i in items if i["result"]]
    lines = [f"# Triage, one-model session fallback, {date}", "",
             "**What this is:** a one-model fallback. The Steps 1-2 triage was written in a Claude Code session "
             f"(model `{model}`, as configured for the session) because no Anthropic API key was available and the "
             "Claude Code CLI was not signed in. The companies are the 30 pilot companies from the **provisional** v0 "
             "screen (archive/docs/phase2-plan.md). This is not a selection of companies, and it is not the Haiku 5.5 vs "
             "Sonnet 5.5 comparison, which can still run once Claude Code is signed in.", "",
             "- **Inputs:** the exact runner inputs in `data/triage/inputs/`, dumped with `src.analysis.triage`, "
             "with the same system prompt (`triage-v0`). The session used only those inputs, with no browsing or "
             "extra data.",
             "- **Checks:** each reply is validated against `TriageResult`, the company id must match, and recommendation "
             "wording is rejected.",
             "- **Logging:** `stage_runs` rows use backend `session`. Token and cost fields are null (not measured); "
             "wall time per company is the session's elapsed time divided by the number of companies.",
             "- **Exception (approved by the owner, 2026-11-24, this test only):** 28 of the 30 are blocked by the "
             "validation gate and were included as a one-off test. The gate still blocks real records, and no "
             "triage result here feeds a company record.", "",
             "## Summary", ""]
    n = len(items)
    count = lambda pred: sum(1 for i in ok if pred(i["result"]))  # noqa: E731
    retried = [i for i in items if i["attempts"] > 1]
    lines += [f"- Companies: {n}; valid replies: {len(ok)}; failures after the one allowed retry: {n - len(ok)}",
              f"- First-attempt check failures (recovered on retry): {len(retried)}"
              + ("".join(f"; {i['inputs']['name']}: {i['first_attempt_error']}" for i in retried)),
              f"- Step 1: pass {count(lambda r: r.step1.verdict == 'pass')}, "
              f"unclear {count(lambda r: r.step1.verdict == 'unclear')}, fail {count(lambda r: r.step1.verdict == 'fail')}",
              f"- Step 2: pass {count(lambda r: r.step2.verdict == 'pass')}, "
              f"conditional {count(lambda r: r.step2.verdict == 'conditional')}, stop {count(lambda r: r.step2.verdict == 'stop')}",
              f"- Proceed to full analysis: yes {count(lambda r: r.proceed_to_full_analysis)}, "
              f"no {count(lambda r: not r.proceed_to_full_analysis)}",
              f"- Binary outcome flagged: {count(lambda r: r.step2.binary_outcome)}",
              f"- Gate status: passed {sum(not i['inputs']['validation']['blocked'] for i in items)}, "
              f"blocked {sum(i['inputs']['validation']['blocked'] for i in items)}", "",
              "## Per company", "",
              "| Rank | Company | Gate | Step 1 | Step 2 | Proceed | Binary | Confidence | Stop reason |",
              "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for i in items:
        inp, r = i["inputs"], i["result"]
        v = inp["validation"]
        gate = "blocked " + ",".join(v.get("failed", [])) if v.get("blocked") else "passed"
        name = f"{inp['name']} ({inp['ticker']})"
        if r is None:
            lines.append(f"| {inp['screen']['rank']} | {name} | {gate} | invalid | invalid | - | - | - | {i['error']} |")
            continue
        lines.append(f"| {inp['screen']['rank']} | {name} | {gate} | {r.step1.verdict} | {r.step2.verdict} | "
                     f"{'yes' if r.proceed_to_full_analysis else 'no'} | {'yes' if r.step2.binary_outcome else 'no'} | "
                     f"{r.confidence} | {(r.stop_reason or '-').replace('|', '/')} |")
    lines += ["", "## Companies that proceed past Step 2", ""]
    for i in ok:
        r = i["result"]
        if r.proceed_to_full_analysis:
            lines.append(f"- {i['inputs']['name']} ({r.ticker}): Step 1 {r.step1.verdict}, Step 2 {r.step2.verdict}; "
                         f"drivers: {', '.join(r.step2.key_drivers)}.")
    lines += ["", "Proceeding means only that the triage found the company worth a full Steps 3-10 analysis on "
              "pipeline data. Every blocked company would first need its validation gate cleared.", "",
              "---", "Generated by `src.analysis.triage_session`. Replies are in data/triage/session/ (gitignored)."]
    return "\n".join(lines) + "\n"


def render_v1(items: list[dict], date: str, model: str) -> str:
    """Report for the one-model run on the approved screen v1 pilot (all companies passed the gate)."""
    ok = [i for i in items if i["result"]]
    n = len(items)
    count = lambda pred: sum(1 for i in ok if pred(i["result"]))  # noqa: E731
    retried = [i for i in items if i["attempts"] > 1]
    lines = [f"# Triage v1, one-model run, {date}", "",
             "**What this is:** a one-model Steps 1-2 triage written in a Claude Code session "
             f"(model `{model}`, as configured for the session) on the 30 pilot companies of the **approved screen "
             "v1** (archive/docs/qscore-proposal.md, shortlist archive/docs/pilot/shortlist_v1_2026-11-25.csv), using **gated data**: "
             "every company passed the validation gate, with the sourced corrections in companies/<ticker>/. "
             "It feeds no company record. Steps 3 and later need a full analysis. It is not the Haiku 5.5 vs "
             "Sonnet 5.5 comparison, which can run later on the same saved inputs.", "",
             f"- **Inputs:** the exact runner inputs in `data/triage/inputs/v1_{date}/`, built with "
             "`src.analysis.triage_v1` (which calls `src.analysis.triage.build_inputs`), with the same system prompt "
             "(`triage-v0`). The history uses the corrected Börsdata year rows, and the validation summary lists the "
             "corrections applied. The session used only those inputs, with no browsing and no outside knowledge.",
             "- **Checks:** each reply is validated against `TriageResult`, the company id must match, and "
             "recommendation wording is rejected; one retry is allowed.",
             "- **Logging:** `stage_runs` rows use backend `session`. Token and cost fields are null (not measured); "
             "wall time per company is the session's elapsed time divided by the number of companies.", "",
             "## Summary", "",
             f"- Companies: {n}; valid replies: {len(ok)}; failures after the one allowed retry: {n - len(ok)}",
             f"- First-attempt check failures (recovered on retry): {len(retried)}"
             + "".join(f"; {i['inputs']['name']}: {i['first_attempt_error']}" for i in retried),
             f"- Step 1: pass {count(lambda r: r.step1.verdict == 'pass')}, "
             f"unclear {count(lambda r: r.step1.verdict == 'unclear')}, fail {count(lambda r: r.step1.verdict == 'fail')}",
             f"- Step 2: pass {count(lambda r: r.step2.verdict == 'pass')}, "
             f"conditional {count(lambda r: r.step2.verdict == 'conditional')}, stop {count(lambda r: r.step2.verdict == 'stop')}",
             f"- Proceed to full analysis: yes {count(lambda r: r.proceed_to_full_analysis)}, "
             f"no {count(lambda r: not r.proceed_to_full_analysis)}",
             f"- Binary outcome flagged: {count(lambda r: r.step2.binary_outcome)}",
             f"- Short history (fewer than 5 fiscal years): "
             f"{sum(1 for i in items if i['inputs']['screen'].get('short_history'))}",
             f"- Gate status: passed {sum(not i['inputs']['validation']['blocked'] for i in items)}, "
             f"blocked {sum(i['inputs']['validation']['blocked'] for i in items)}", "",
             "## Per company", "",
             "| Rank | Company | Step 1 | Step 2 | Proceed | Binary | Short history | Corrections | Confidence | Reason |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for i in items:
        inp, r = i["inputs"], i["result"]
        name = f"{inp['name']} ({inp['ticker']})"
        sh = inp["screen"].get("short_history") or "-"
        corr = ", ".join(c["id"] for c in inp["validation"].get("corrections_applied", [])) or "-"
        if r is None:
            lines.append(f"| {inp['screen']['rank']} | {name} | invalid | invalid | - | - | {sh} | {corr} | - | "
                         f"{i['error']} |")
            continue
        reason = r.stop_reason if not r.proceed_to_full_analysis else r.step1.could_price_be_wrong
        lines.append(f"| {inp['screen']['rank']} | {name} | {r.step1.verdict} | {r.step2.verdict} | "
                     f"{'yes' if r.proceed_to_full_analysis else 'no'} | {'yes' if r.step2.binary_outcome else 'no'} | "
                     f"{sh} | {corr} | {r.confidence} | {(reason or '-').replace('|', '/')} |")
    lines += ["", "## Companies that proceed past Step 2", ""]
    for i in ok:
        r = i["result"]
        if r.proceed_to_full_analysis:
            lines.append(f"- {i['inputs']['name']} ({r.ticker}): Step 1 {r.step1.verdict}, Step 2 {r.step2.verdict}, "
                         f"confidence {r.confidence}; drivers: {', '.join(r.step2.key_drivers)}.")
    lines += ["", "## Companies that stopped", ""]
    for i in ok:
        r = i["result"]
        if not r.proceed_to_full_analysis:
            lines.append(f"- {i['inputs']['name']} ({r.ticker}): Step 1 {r.step1.verdict}; {r.stop_reason}")
    lines += ["", "Proceeding means only that the triage found the company worth a full Steps 3-10 analysis. "
              "The decision on which companies get that analysis is the owner's.", "",
              "---", "Generated by `src.analysis.triage_session --variant v1`. Replies are in "
              f"data/triage/session/v1_{date}/ (gitignored)."]
    return "\n".join(lines) + "\n"


def log_stages(store, items: list[dict], model: str, run_id: str, wall_per_company: float | None,
               started: dt.datetime) -> None:
    store.con.execute("DELETE FROM stage_runs WHERE run_id = ?", [run_id])   # re-logging replaces, not duplicates
    for i in items:
        store.add_stage_run({
            "run_id": run_id, "stage": "triage", "ticker": i["inputs"]["ticker"], "ins_id": i["inputs"]["ins_id"],
            "started_at": started, "ended_at": None, "duration_s": wall_per_company, "borsdata_calls": 0,
            "llm_model": model, "input_tokens": None, "output_tokens": None, "cost_usd": None,
            "status": "ok" if i["result"] else "schema_error",
            "note": f"backend=session; attempts={i['attempts']}" + (f"; {i['error']}" if i["error"] else "")
                    + (f"; first attempt: {i['first_attempt_error']}" if i["first_attempt_error"] else ""),
        })


def main(argv: list[str] | None = None) -> int:
    from src.ingest.store import Store

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", required=True)
    ap.add_argument("--model", required=True, help="the session's configured model id")
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "db" / "pipeline.duckdb")
    ap.add_argument("--variant", choices=("v0", "v1"), default="v0")
    ap.add_argument("--inputs", type=Path, default=ROOT / "data" / "triage" / "inputs")
    ap.add_argument("--replies", type=Path, default=ROOT / "data" / "triage" / "session")
    args = ap.parse_args(argv)
    inputs_dir, replies_dir = args.inputs, args.replies
    items = load(inputs_dir, replies_dir)
    t_in = min(f.stat().st_mtime for f in inputs_dir.glob("*.json") if not f.name.startswith("_"))
    t_out = max(f.stat().st_mtime for f in replies_dir.glob("*.json"))
    wall = (t_out - t_in) / len(items) if items else None
    started = dt.datetime.fromtimestamp(t_in, dt.timezone.utc).replace(tzinfo=None, microsecond=0)
    store = Store(args.db)
    try:
        log_stages(store, items, args.model, f"triage-session-{'v1-' if args.variant == 'v1' else ''}{started:%Y%m%d-%H%M%S}", wall, started)
    finally:
        store.close()
    if args.variant == "v1":
        out = ROOT / "archive" / "docs" / "pilot" / f"triage_v1_{args.date}.md"
        out.write_text(render_v1(items, args.date, args.model), encoding="utf-8")
    else:
        out = ROOT / "archive" / "docs" / "pilot" / f"triage_session_{args.date}.md"
        out.write_text(render(items, args.date, args.model), encoding="utf-8")
    print(out, f"valid {sum(1 for i in items if i['result'])}/{len(items)}", f"wall per company {wall:.0f}s")
    for i in items:
        if i["error"]:
            print("  failed:", i["inputs"]["ticker"], i["error"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
