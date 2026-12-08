"""The model setting shared by every LLM step (config/llm.yaml)."""

from __future__ import annotations

from pathlib import Path

import yaml

CONFIG = Path(__file__).resolve().parents[2] / "config" / "llm.yaml"
STAGES = {"triage", "red_team", "full_run"}


def load_config(stage: str, path: Path = CONFIG) -> dict:
    """model, backend, workers and the stage's effort."""
    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    if (set(cfg) != {"model", "backend", "workers", "effort"} or cfg["backend"] not in ("cli", "sdk")
            or not isinstance(cfg["effort"], dict) or set(cfg["effort"]) != STAGES):
        raise ValueError(f"{path.name}: needs model, backend (cli or sdk), workers and an effort for each of "
                         f"{', '.join(sorted(STAGES))}")
    return {**cfg, "effort": cfg["effort"][stage]}
