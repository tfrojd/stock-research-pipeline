"""Steps 1-2 triage (Phase 2 pilot): prompt, inputs and fixed JSON output.

No model is called from here. `build_prompt` assembles the inputs (all
numbers computed in code), and `parse_response` validates a model's JSON
reply against `TriageReply` (v2) or `TriageResult` (saved v0 and v1 replies).
In v2 the model answers four Step 1 criteria; code derives the Step 1 verdict
and whether the company proceeds. Calling a model needs the owner's approval of the
model, key and cost first (archive/docs/phase2-plan.md).

The model reads and judges; it produces no numbers. The schema has no
numeric fields, so a reply cannot introduce a value the code did not compute.
"""

from __future__ import annotations

import json
import re
from typing import Literal, NamedTuple

from pydantic import BaseModel, ConfigDict, Field

from src.analysis.prompts import load_prompt, render_prompt
from src.models.settings import load_settings

PROMPT_VERSION = "triage-v2"       # v2: criteria for Step 1, smaller reply, proceed derived in code
SWEDISH_TAX_RATE = 0.206          # statutory corporate rate, used only for the implied-growth figure
REQUIRED_RETURN = load_settings().required_return     # config/valuation.yaml, nominal

SYSTEM = load_prompt("triage_v2")      # src/analysis/prompts/triage_v2.md
RETRY = load_prompt("triage_v2_retry").strip()


class Claim(BaseModel):
    model_config = ConfigDict(extra="forbid")
    text: str = Field(min_length=1, max_length=400)
    tag: Literal["FACT", "INFERENCE", "ASSUMPTION", "UNKNOWN"]


class Step1(BaseModel):
    model_config = ConfigDict(extra="forbid")
    verdict: Literal["pass", "fail", "unclear"]
    what_price_assumes: str = Field(min_length=1, max_length=800)
    could_price_be_wrong: str = Field(min_length=1, max_length=800)


class Step2(BaseModel):
    model_config = ConfigDict(extra="forbid")
    verdict: Literal["pass", "conditional", "stop"]
    key_drivers: list[str] = Field(min_length=1, max_length=5)
    operating_leverage: str = Field(min_length=1, max_length=600)
    binary_outcome: bool
    binary_reason: str | None = Field(default=None, max_length=400)


class TriageResult(BaseModel):
    """Replies to prompts v0 and v1. Kept so that saved replies stay readable."""
    model_config = ConfigDict(extra="forbid")
    prompt_version: Literal["triage-v0", "triage-v1"]     # v0: saved pilot replies
    ins_id: int
    ticker: str
    step1: Step1
    step2: Step2
    proceed_to_full_analysis: bool
    stop_reason: str | None = Field(default=None, max_length=400)
    confidence: Literal["low", "medium", "high"]
    unknowns: list[str] = Field(default_factory=list, max_length=8)
    claims: list[Claim] = Field(default_factory=list, max_length=12)


Answer = Literal["yes", "unclear", "no"]
CRITERIA = ("understandable", "durable_returns", "data_ok", "price_gap")


class Step1View(NamedTuple):
    verdict: str
    what_price_assumes: str
    could_price_be_wrong: str


class Step2View(NamedTuple):
    verdict: str
    key_drivers: list[str]
    binary_outcome: bool


class TriageReply(BaseModel):
    """Reply to prompt v2. The model gives evidence and answers; the verdicts below are derived."""
    model_config = ConfigDict(extra="forbid")
    ins_id: int
    price_assumes: str = Field(min_length=1, max_length=800)
    evidence_for: str = Field(min_length=1, max_length=800)
    evidence_against: str = Field(min_length=1, max_length=800)
    understandable: Answer
    durable_returns: Answer
    data_ok: Answer
    price_gap: Answer
    drivers: list[str] = Field(min_length=1, max_length=5)
    step2_verdict: Literal["pass", "conditional", "stop"]
    main_unknown: str = Field(min_length=1, max_length=800)

    @property
    def step1(self) -> Step1View:
        a = [getattr(self, c) for c in CRITERIA]
        verdict = "fail" if "no" in a else "unclear" if "unclear" in a else "pass"
        return Step1View(verdict, self.price_assumes, self.evidence_for)

    @property
    def step2(self) -> Step2View:
        return Step2View(self.step2_verdict, self.drivers, self.step2_verdict == "stop")

    @property
    def proceed_to_full_analysis(self) -> bool:
        return self.step1.verdict == "pass" and self.step2_verdict != "stop"

    @property
    def stop_reason(self) -> str | None:
        if self.proceed_to_full_analysis:
            return None
        missed = [f"{c} {getattr(self, c)}" for c in CRITERIA if getattr(self, c) != "yes"]
        return "; ".join(missed + (["step 2 stop"] if self.step2_verdict == "stop" else [])) + ". " + self.evidence_against


BANNED = re.compile(r"\b(buy|sell|hold)\b", re.IGNORECASE)


class TriageError(ValueError):
    pass


def implied_perpetual_growth(ebit_ev_pct: float | None, tax: float = SWEDISH_TAX_RATE,
                             r: float = REQUIRED_RETURN) -> float | None:
    """Growth g the price implies if EV = EBIT x (1 - tax) / (r - g), i.e. all
    after-tax EBIT distributed. EBIT/EV is given in percent (Börsdata KPI 17)."""
    if ebit_ev_pct is None:
        return None
    return r - ebit_ev_pct / 100 * (1 - tax)


def build_inputs(row: dict, history: list[dict], validation: dict) -> dict:
    """Plain, code-computed inputs for one company. `row` holds the screen
    values, `history` yearly report rows (oldest first), `validation` the
    corrected-run summary."""
    v = row.get("values", {})
    g = implied_perpetual_growth(v.get("ebit_ev"))
    return {
        "ins_id": row["ins_id"], "ticker": row["ticker"], "name": row["name"],
        "market_id": row.get("market_id"),
        "screen": {"rank": row.get("rank"), "score": _r(row.get("score"), 3)},
        "kpis": {k: _r(val, 2) for k, val in v.items()},
        "implied_perpetual_growth": {
            "value": _r(g, 4),
            "definition": f"g such that EV = EBIT x (1 - {SWEDISH_TAX_RATE}) / ({REQUIRED_RETURN} - g); "
                          "assumes all after-tax EBIT is distributed (ASSUMPTION)",
        },
        "history": [{k: _r(h.get(k), 2) for k in ("year", "revenues", "operating_income", "profit_to_equity_holders",
                                                    "earnings_per_share", "free_cash_flow", "net_debt", "currency")}
                    for h in history],
        "validation": validation,
    }


def _r(x, n):
    return round(x, n) if isinstance(x, (int, float)) and not isinstance(x, bool) else x


def signals(inputs: dict) -> dict:
    """Comparisons the criteria ask about, computed here so the model does no arithmetic."""
    ebit = [h["operating_income"] for h in inputs["history"] if h.get("operating_income") is not None]
    r12 = inputs["kpis"].get("r12_ebit")
    pct = lambda a, b: _r((a / b - 1) * 100, 1) if a is not None and b is not None and b > 0 else None  # noqa: E731
    cagr = None
    if len(ebit) > 1 and ebit[0] > 0 and ebit[-1] > 0:
        cagr = _r((ebit[-1] / ebit[0]) ** (1 / (len(ebit) - 1)) - 1, 4)
    down = 0
    for a, b in zip(ebit[-2::-1], ebit[::-1]):      # newest pair first
        if b >= a:
            break
        down += 1
    return {"fiscal_years_shown": len(ebit), "loss_years_in_latest_three": sum(x <= 0 for x in ebit[-3:]),
            "years_in_a_row_operating_income_fell": down, "operating_income_growth_per_year": cagr,
            "latest_year_vs_year_before_pct": pct(ebit[-1], ebit[-2]) if len(ebit) > 1 else None,
            "r12_ebit_vs_latest_year_pct": pct(r12, ebit[-1]) if ebit else None,
            "r12_ebit_vs_best_year_pct": pct(r12, max(ebit)) if ebit else None,
            "implied_perpetual_growth": inputs["implied_perpetual_growth"]["value"]}


def build_prompt(inputs: dict) -> dict:
    """Messages for a single request. Deterministic: same inputs, same prompt."""
    schema = TriageReply.model_json_schema()        # field order matters: evidence comes before the answers
    schema.pop("description", None)
    user = render_prompt("triage_v2_user", schema=json.dumps(schema), signals=json.dumps(signals(inputs)),
                         inputs=json.dumps(inputs, sort_keys=True, ensure_ascii=False))
    return {"system": SYSTEM, "messages": [{"role": "user", "content": user}], "schema": schema}


def parse_response(text: str, expected_ins_id: int | None = None) -> TriageReply | TriageResult:
    """Validate a model reply. Raises TriageError on invalid JSON, schema
    violations, a mismatched company or recommendation wording."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise TriageError(f"not JSON: {exc}") from None
    try:
        old = isinstance(data, dict) and "prompt_version" in data       # v0 and v1 replies name their version
        res = (TriageResult if old else TriageReply).model_validate(data)
    except Exception as exc:  # pydantic.ValidationError
        raise TriageError(f"schema: {exc}") from None
    if expected_ins_id is not None and res.ins_id != expected_ins_id:
        raise TriageError(f"reply is for ins_id {res.ins_id}, expected {expected_ins_id}")
    if BANNED.search(text):
        raise TriageError("reply contains recommendation wording (buy/sell/hold)")
    return res
