"""Triage inputs for every company that passes screen v1's eligibility filters.

Same inputs as `triage_v1` (built with `triage.build_inputs`), for all companies with
`stage_out` None in data/screen/<date>/screen_v1_full.json, not just the 30-company pilot.

Gate rule for this triage run only (archive/docs/phase2-plan.md):
- V1-V9 run raw and corrected; the corrected results go into the input.
- V1 failing only because the company has no extracted reference facts counts as a
  warning ("V1-no-facts"), not a block.
- Any other blocking failure (V1 with facts, or V2-V9) excludes the company.
Full Steps 3-12 still need a clean gate, including V1 checked against extracted facts.

    uv run python -m src.analysis.triage_all --screen-date 2026-11-25 --as-of 2026-12-01 --out-date 2026-12-01
    uv run python -m src.analysis.triage_all --report --screen-date 2026-11-25 --out-date 2026-12-01 \
        --model claude-opus-5-5
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

from src.analysis import triage as T
from src.analysis import triage_v1 as V

ROOT = Path(__file__).resolve().parents[2]
NO_FACTS = "No company-reported EPS or profit to compare with"


def is_v1_no_facts(check) -> bool:
    return check.check_id == "V1" and check.status == "fail" and check.message.startswith(NO_FACTS)


def triage_validation(run) -> dict:
    """Validation summary with the triage-only rule: V1 'no company facts' is a warning."""
    base = V.validation_summary(run)
    no_facts = any(is_v1_no_facts(c) for c in run.corrected)
    if not no_facts:
        return base
    failed = [c for c in base["failed"] if c != "V1"]
    return {**base, "blocked": bool(failed), "failed": failed,
            "warned": sorted(set(base["warned"]) | {"V1-no-facts"}),
            "note": "V1 not checked: no company-reported facts extracted yet (counted as a warning for triage only)"}


def screen_file(screen_date: str, screen: str = "v1") -> dict:
    return json.loads((ROOT / "data" / "screen" / screen_date / f"screen_{screen}_full.json").read_text(encoding="utf-8"))


def eligible(screen_date: str, screen: str = "v1") -> list[tuple[dict, str | None]]:
    full = screen_file(screen_date, screen)
    out = []
    for c in sorted((c for c in full["companies"] if c["stage_out"] is None), key=lambda c: c["rank"]):
        sh = next((f.split(": ", 1)[1] for f in c.get("flags", []) if f.startswith("short_history")), None)
        out.append((c, sh))
    return out


def render(items: list[dict], gate: dict, counts: dict, date: str, model: str, reused: set[int],
           timing: dict | None = None, screen: str = "v1", totals: str | None = None,
           inputs_name: str | None = None, backend: str | None = None) -> str:
    """archive/docs/pilot/triage_all_<date>.md. Items without a reply yet are shown as pending. `backend` None means the
    replies were written in a session."""
    sv = screen.replace("_", ".")
    how = (f"one call per company through the {backend} backend" if backend else "written in a Claude Code session")
    folder = inputs_name or f"all_{date}"
    prompt = T.PROMPT_VERSION if backend else "triage-v0"
    ok = [i for i in items if i["result"]]
    pending = [i for i in items if i["error"] == "no reply"]
    bad = [i for i in items if i["error"] and i["error"] != "no reply"]
    excluded = sorted((g for g in gate.values() if g["blocked"]), key=lambda g: g["rank"])
    count = lambda pred: sum(1 for i in ok if pred(i["result"]))  # noqa: E731
    w = []
    pilot = backend and not gate       # the 30-company pilot set has no gate file
    w += [f"# Triage, {'the 30-company pilot' if pilot else f'all screen-{sv} eligible companies'}, {date}", "",
          f"**What this is:** a one-model Steps 1-2 triage, {how} "
          f"(model `{model}`), of " + ("the pilot companies (the top of screen v1), used to calibrate the prompt. "
          if pilot else f"every company that passes screen {sv}'s eligibility filters "
          "(domicile, financials and real estate, liquidity, consistency, hard filters). ") + "It feeds no "
          "company record; Steps 3 and later need a full analysis and a clean gate.", "",
          f"- **Inputs:** exact runner inputs in `data/triage/inputs/{folder}/`, built with "
          f"`src.analysis.triage_all` (via `triage_v1` and `triage.build_inputs`), prompt `{prompt}`. Only "
          "the input was used: no browsing, no outside knowledge.",
          "- **Gate rule for this run only:** V1-V9 ran on fresh Börsdata data; V1 failing only because no "
          "company facts are extracted counts as a warning (`V1-no-facts`). Any other blocking failure "
          "excludes the company. Full Steps 3-12 still need a clean gate with V1 checked against "
          "extracted facts (archive/docs/phase2-plan.md).",
          *([f"- **Reuse:** {len(reused)} pilot companies triaged on 2026-11-26 had unchanged inputs and reuse "
             "that reply."] if reused else []),
          "- **Checks:** each reply validated against the reply schema, company id must match, recommendation "
          "wording rejected; one retry allowed. " + (totals or
          "`stage_runs` rows use backend `session`, tokens and cost null."),
          "", "## Funnel", "",
          f"- Universe: {counts['universe']}",
          f"- After domicile: {counts['after_domicile']}; after financials and real estate: "
          f"{counts['after_financials']}; after liquidity: {counts['after_liquidity']}; after consistency: "
          f"{counts['after_consistency']}; after hard filters (eligible): {counts['after_hard_filters']}",
          f"- Excluded by the validation gate: {len(excluded)}",
          f"- Triaged: {len(ok)} valid" + (f", {len(pending)} pending" if pending else "")
          + (f", {len(bad)} failed checks after the retry" if bad else ""),
          f"- Proceed to full analysis: {count(lambda r: r.proceed_to_full_analysis)}", ""]
    if timing:
        w += [f"Time: Börsdata ingest and validation {timing['ingest_validate_s'] / 60:.1f} min; writing and "
              f"checking {len(timing['per_company_s'])} new replies {timing['triage_s'] / 60:.1f} min "
              f"({timing['triage_s'] / max(len(timing['per_company_s']), 1):.1f} s per company). Reused replies "
              "took no new time. Per-company wall time is in `stage_runs`.", ""]
    w += ["## Summary", "",
          f"- Step 1: pass {count(lambda r: r.step1.verdict == 'pass')}, unclear "
          f"{count(lambda r: r.step1.verdict == 'unclear')}, fail {count(lambda r: r.step1.verdict == 'fail')}",
          f"- Step 2: pass {count(lambda r: r.step2.verdict == 'pass')}, conditional "
          f"{count(lambda r: r.step2.verdict == 'conditional')}, stop {count(lambda r: r.step2.verdict == 'stop')}",
          f"- Binary outcome flagged: {count(lambda r: r.step2.binary_outcome)}",
          f"- Short history (fewer than 5 fiscal years): "
          f"{sum(1 for i in items if i['inputs']['screen'].get('short_history'))}",
          f"- First-attempt check failures recovered on retry: {sum(1 for i in items if i['attempts'] > 1)}", "",
          "## Companies that proceed, by Q-score rank", ""]
    for i in ok:
        r = i["result"]
        if r.proceed_to_full_analysis:
            w.append(f"- {i['inputs']['screen']['rank']}. {i['inputs']['name']} ({i['inputs']['ticker']}): Step 1 "
                     f"{r.step1.verdict}, Step 2 {r.step2.verdict}"
                     + (f", confidence {r.confidence}" if hasattr(r, "confidence") else ""))
    w += ["", "## Excluded by the validation gate", "",
          "| Rank | Company | Failed checks | Reason |", "| --- | --- | --- | --- |"]
    for g in excluded:
        reason = "; ".join(f"{k}: {v}" for k, v in g["messages"].items()
                           if not v.startswith(NO_FACTS)).replace("|", "/")
        w.append(f"| {g['rank']} | {g['name']} ({g['ticker']}) | {', '.join(g['failed'])} | {reason} |")
    w += ["", "## Per company", "",
          "| Rank | Company | Gate | Step 1 | Step 2 | Proceed | Binary | Short history | Reason |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for i in items:
        inp, r = i["inputs"], i["result"]
        v = inp["validation"]
        g = "pass" + (" (warn " + ", ".join(v["warned"]) + ")" if v["warned"] else "")
        name = f"{inp['name']} ({inp['ticker']})"
        sh = inp["screen"].get("short_history") or "-"
        if r is None:
            st = "pending" if i["error"] == "no reply" else "invalid"
            w.append(f"| {inp['screen']['rank']} | {name} | {g} | {st} | {st} | - | - | {sh} | "
                     f"{'-' if st == 'pending' else i['error']} |")
            continue
        reason = r.stop_reason if not r.proceed_to_full_analysis else r.step1.could_price_be_wrong
        w.append(f"| {inp['screen']['rank']} | {name} | {g} | {r.step1.verdict} | {r.step2.verdict} | "
                 f"{'yes' if r.proceed_to_full_analysis else 'no'} | {'yes' if r.step2.binary_outcome else 'no'} | "
                 f"{sh} | {(reason or '-').replace('|', '/')} |")
    w += ["", "Proceeding means only that the triage found the company worth a full Steps 3-10 analysis. "
          "Which companies get one is the owner's decision.", "", "---",
          (f"Generated by `src.analysis.triage_run`. Replies are in data/triage/runs/{folder}/ (gitignored)." if backend
           else f"Generated by `src.analysis.triage_all --report`. Replies are in data/triage/session/all_{date}/ "
           "(gitignored).")]
    return "\n".join(w) + "\n"


def report(screen_date: str, out_date: str, model: str, db: Path) -> Path:
    from src.analysis import triage_session as TS
    from src.ingest.store import Store

    inputs_dir = ROOT / "data" / "triage" / "inputs" / f"all_{out_date}"
    replies_dir = ROOT / "data" / "triage" / "session" / f"all_{out_date}"
    gate = json.loads((inputs_dir / "_gate.json").read_text(encoding="utf-8"))
    counts = json.loads((ROOT / "data" / "screen" / screen_date / "screen_v1_full.json")
                        .read_text(encoding="utf-8"))["counts"]
    reused_f = replies_dir / "_reused.json"
    reused = set(json.loads(reused_f.read_text())) if reused_f.exists() else set()
    items = TS.load(inputs_dir, replies_dir)
    timing_f = replies_dir / "_timing.json"
    timing = json.loads(timing_f.read_text()) if timing_f.exists() else None
    store = Store(db)
    try:
        done = [i for i in items if i["error"] != "no reply"]
        store.con.execute("DELETE FROM stage_runs WHERE run_id = ?", [f"triage-session-all-{out_date}"])
        TS.log_stages(store, done, model, f"triage-session-all-{out_date}", None,
                      dt.datetime.fromisoformat(out_date))
        for i in done:  # mark reused replies in the note
            if timing and str(i["inputs"]["ins_id"]) in timing["per_company_s"]:
                store.con.execute("UPDATE stage_runs SET duration_s = ? WHERE run_id = ? AND ins_id = ?",
                                  [timing["per_company_s"][str(i["inputs"]["ins_id"])],
                                   f"triage-session-all-{out_date}", i["inputs"]["ins_id"]])
            if i["inputs"]["ins_id"] in reused:
                store.con.execute("UPDATE stage_runs SET note = note || '; reused 2026-11-26 reply' "
                                  "WHERE run_id = ? AND ins_id = ?",
                                  [f"triage-session-all-{out_date}", i["inputs"]["ins_id"]])
    finally:
        store.close()
    out = ROOT / "archive" / "docs" / "pilot" / f"triage_all_{out_date}.md"
    out.write_text(render(items, gate, counts, out_date, model, reused, timing), encoding="utf-8")
    return out


def main(argv: list[str] | None = None) -> int:
    from src.ingest.store import Store
    from src.validate.run import validate

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--screen-date", required=True)
    ap.add_argument("--as-of")
    ap.add_argument("--screen", default="v1", help="screen version, e.g. v1 or v1_1")
    ap.add_argument("--report", action="store_true", help="validate replies, log stage_runs, write the doc")
    ap.add_argument("--model", help="with --report: the model that wrote the session replies (a label, nothing is called)")
    ap.add_argument("--out-date", required=True)
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "db" / "pipeline.duckdb")
    args = ap.parse_args(argv)
    if args.report and not args.model:
        ap.error("--report needs --model")
    if args.report:
        print(report(args.screen_date, args.out_date, args.model, args.db))
        return 0
    out = ROOT / "data" / "triage" / "inputs" / (f"all_{args.out_date}" if args.screen == "v1"
                                                else f"{args.screen}_{args.out_date}")
    out.mkdir(parents=True, exist_ok=True)
    gate = {}
    store = Store(args.db)
    try:
        for company, sh in eligible(args.screen_date, args.screen):
            run = validate(store, company["ins_id"], company["ticker"], dt.date.fromisoformat(args.as_of))
            val = triage_validation(run)
            gate[company["ins_id"]] = {
                "rank": company["rank"], "ticker": company["ticker"], "name": company["name"],
                "short_history": sh, "blocked": val["blocked"], "failed": val["failed"],
                "warned": val["warned"], "run_id": run.run_id,
                "messages": {c.check_id: c.message[:200] for c in run.corrected if c.blocks}}
            if val["blocked"]:
                continue
            inputs = V.build_one(company, sh, run, validation=val)
            (out / f"{company['ins_id']}.json").write_text(
                json.dumps({"inputs": inputs, "prompt": T.build_prompt(inputs)}, ensure_ascii=False, indent=1,
                           default=str), encoding="utf-8")
    finally:
        store.close()
    (out / "_gate.json").write_text(json.dumps(gate, ensure_ascii=False, indent=1), encoding="utf-8")
    n_block = sum(g["blocked"] for g in gate.values())
    print(out, f"eligible {len(gate)}, triage inputs {len(gate) - n_block}, excluded by gate {n_block}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
