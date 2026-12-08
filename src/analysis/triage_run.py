"""Run Steps 1-2 triage on saved inputs with the model in config/llm.yaml.

    uv run python -m src.analysis.triage_all --screen-date 2026-11-25 --as-of 2026-12-07 --out-date 2026-12-07
    uv run python -m src.analysis.triage_run --screen-date 2026-11-25 --set all_2026-12-07

Every outcome is saved in data/triage/runs/<set>/<prompt version>/, so a run stopped by a usage limit resumes
with the same command. Writes archive/docs/pilot/triage_<set>_<prompt version>.md and one `triage` row per call in stage_runs.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path

from src.analysis import triage as T
from src.analysis import triage_all as A
from src.analysis import triage_compare as TC
from src.analysis.llm import load_config

ROOT = Path(__file__).resolve().parents[2]


def as_items(inputs: list[dict], results: list[tuple[dict, dict]], model: str) -> list[dict]:
    """Outcomes in the shape `triage_all.render` reads."""
    by_id = {row["ins_id"]: per[model] for row, per in results}
    return [{"inputs": i, "result": by_id[i["ins_id"]].result, "attempts": len(by_id[i["ins_id"]].attempts),
             "error": None if by_id[i["ins_id"]].result else (by_id[i["ins_id"]].errors or ["no valid reply"])[-1]
             .splitlines()[0]} for i in inputs]


def main(argv: list[str] | None = None) -> int:
    from dotenv import load_dotenv

    from src.ingest.store import Store
    from src.pipeline.stages import StageLogger

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--screen-date", required=True)
    ap.add_argument("--screen", default="v1", help="screen version, e.g. v1 or v1_1")
    ap.add_argument("--set", required=True, dest="name", help="folder in data/triage/inputs/")
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "db" / "pipeline.duckdb")
    ap.add_argument("--baseline", type=Path, help="folder of saved replies to compare with")
    args = ap.parse_args(argv)
    cfg = load_config("triage")
    load_dotenv(ROOT / ".env")
    if cfg["backend"] == "sdk" and not os.environ.get("ANTHROPIC_API_KEY"):
        print("No Anthropic key found in .env. Add ANTHROPIC_API_KEY, or set backend: cli.", file=sys.stderr)
        return 2
    folder = ROOT / "data" / "triage" / "inputs" / args.name
    inputs = TC.load_saved(folder)
    call = (TC.cli_caller if cfg["backend"] == "cli" else TC.anthropic_caller)(effort=cfg["effort"])
    now = dt.datetime.now(dt.timezone.utc)
    store = Store(args.db)
    try:
        stages = StageLogger(store, f"triage-{args.name}-{now:%Y%m%d-%H%M%S}")
        try:
            results = TC.run_saved(inputs, call, ROOT / "data" / "triage" / "runs" / args.name / T.PROMPT_VERSION,
                                   stages, models=(cfg["model"],), workers=cfg["workers"], stage="triage")
        except TC.FatalBackendError as exc:
            print(f"stopped: {exc}. Run the same command again to resume.", file=sys.stderr)
            return 3
    finally:
        store.close()
    outcomes = [per[cfg["model"]] for _, per in results]
    gate_file = folder / "_gate.json"        # the pilot set has none
    gate = json.loads(gate_file.read_text(encoding="utf-8")) if gate_file.exists() else {}
    counts = A.screen_file(args.screen_date, args.screen)["counts"]
    totals = (f"Calls: {sum(len(o.attempts) for o in outcomes)}; API-equivalent cost USD "
              f"{sum(o.cost for o in outcomes):.2f}; model time {sum(o.latency_s for o in outcomes) / 60:.0f} min "
              f"over {cfg['workers']} parallel workers.")
    out = ROOT / "archive" / "docs" / "pilot" / f"triage_{args.name}_{T.PROMPT_VERSION}.md"
    md = A.render(as_items(inputs, results, cfg["model"]), gate, counts, args.name.split("_")[-1],
                  cfg["model"], set(), screen=args.screen, totals=totals, inputs_name=args.name, backend=cfg["backend"])
    if args.baseline:
        base = TC.load_baseline(args.baseline, [i["ins_id"] for i in inputs])
        md = md.replace("## Companies that proceed", "\n".join(TC.render_baseline(results, base, (cfg["model"],)))
                        + "\n## Companies that proceed", 1)
    out.write_text(md, encoding="utf-8")
    print(out, totals)
    return 0


if __name__ == "__main__":
    sys.exit(main())
