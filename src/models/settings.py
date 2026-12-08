"""Valuation defaults from config/valuation.yaml."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict, Field

CONFIG = Path(__file__).resolve().parents[2] / "config" / "valuation.yaml"


class ValuationSettings(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    required_return: float = Field(gt=0, lt=1)
    margin_of_safety: float = Field(ge=0, lt=1)


@lru_cache
def load_settings(path: Path = CONFIG) -> ValuationSettings:
    return ValuationSettings.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")))
