"""Per-stage cost and time logging for the funnel (Phase 2 pilot).

    log = StageLogger(store, run_id="pilot-2026-11-24")
    with log.stage("screen", client=client) as rec:
        ...                       # Börsdata calls are counted via client.calls
    with log.stage("triage", ticker="HACK", ins_id=2585) as rec:
        rec.llm_model = "..."; rec.input_tokens = ...; rec.output_tokens = ...
        rec.cost_usd = cost_usd(rec.llm_model, rec.input_tokens, rec.output_tokens)

Each stage writes one row to the DuckDB table `stage_runs`. Costs are
computed in code from token counts and a price table; never estimated by a model.
"""

from __future__ import annotations

import datetime as dt
import time
from contextlib import contextmanager
from dataclasses import asdict, dataclass, field
from typing import Iterator

# USD per million tokens (input, output). Fill from the provider's price list
# when a model is approved; an unknown model raises so cost is never guessed.
PRICES_PER_MTOK: dict[str, tuple[float, float]] = {
    # Anthropic list prices from the 2026-11-03 model table (claude-api skill).
    # Haiku 5.5 rate is for prompts up to 100K tokens; triage prompts are about 1.4K.
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-5": (2.00, 10.00),
}


def cost_usd(model: str | None, input_tokens: int | None, output_tokens: int | None,
             prices: dict[str, tuple[float, float]] | None = None) -> float | None:
    if not model:
        return None
    table = PRICES_PER_MTOK if prices is None else prices
    if model not in table:
        raise KeyError(f"no price for model {model!r}; add it to PRICES_PER_MTOK")
    pin, pout = table[model]
    return ((input_tokens or 0) * pin + (output_tokens or 0) * pout) / 1e6


@dataclass
class StageRecord:
    run_id: str
    stage: str
    ticker: str | None = None
    ins_id: int | None = None
    started_at: dt.datetime | None = None
    ended_at: dt.datetime | None = None
    duration_s: float | None = None
    borsdata_calls: int = 0
    llm_model: str | None = None
    input_tokens: int | None = None
    output_tokens: int | None = None
    cost_usd: float | None = None
    status: str = "ok"
    note: str | None = None
    extra: dict = field(default_factory=dict)


class StageLogger:
    def __init__(self, store, run_id: str, clock=time.monotonic,
                 now=lambda: dt.datetime.now(dt.timezone.utc).replace(tzinfo=None, microsecond=0)) -> None:
        self.store = store
        self.run_id = run_id
        self.clock = clock
        self.now = now
        self.records: list[StageRecord] = []

    @contextmanager
    def stage(self, name: str, ticker: str | None = None, ins_id: int | None = None,
              client=None) -> Iterator[StageRecord]:
        rec = StageRecord(self.run_id, name, ticker, ins_id, started_at=self.now())
        t0, calls0 = self.clock(), getattr(client, "calls", 0)
        try:
            yield rec
        except Exception as exc:
            rec.status, rec.note = "error", f"{type(exc).__name__}: {exc}"[:500]
            raise
        finally:
            rec.ended_at = self.now()
            rec.duration_s = self.clock() - t0
            rec.borsdata_calls = getattr(client, "calls", 0) - calls0
            self.records.append(rec)
            row = asdict(rec)
            row.pop("extra")
            if self.store is not None:
                self.store.add_stage_run(row)

    def summary(self) -> dict[str, dict]:
        out: dict[str, dict] = {}
        for r in self.records:
            s = out.setdefault(r.stage, {"runs": 0, "duration_s": 0.0, "borsdata_calls": 0, "cost_usd": 0.0,
                                         "errors": 0, "blocked": 0})
            s["runs"] += 1
            s["duration_s"] += r.duration_s or 0.0
            s["borsdata_calls"] += r.borsdata_calls
            s["cost_usd"] += r.cost_usd or 0.0
            s["errors"] += r.status == "error"
            s["blocked"] += r.status == "blocked"
        return out
