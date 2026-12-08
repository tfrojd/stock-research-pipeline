"""Company record schema (v0.7.0).

v0.7.0 (2026-12-07): a scenario can carry the cap on its exit multiple, the multiple before
the cap and whether the cap applied. Only such records are written as v0.7.0.

v0.6.0 (2026-12-07): `valuation` can carry the net cash added to every scenario's
present value. Only such records are written as v0.6.0; v0.5.0 records stay valid.

v0.5.0 (2026-12-07): Step 11 is out of scope, so `step11` is no longer a gate, and
the decision field is `question_for_owner`. All records were regenerated as
v0.5.0, so earlier versions are no longer accepted.

v0.4.0 (2026-12-07): `red_team` can carry a separate red-team call (backend,
prompt version, tagged challenges, weakest assumption, view on the
probabilities, kill criteria).

v0.3.0 (2026-11-19): adds qualitative Step 12 checks (`qualitative_checks`),
a `monitoring_note`, and an optional `note` on numeric monitoring checks.

The Pydantic models are the source of truth. `company_record.schema.json` is
generated from them (`python -m src.analysis.schemas.export`) and a test checks
the two stay in sync.

Rules enforced here, not left to convention:
- scenario probabilities sum to 1
- weighted_value equals the probability-weighted scenario values
- decision_price equals weighted_value * (1 - margin_of_safety), within the
  stated rounding step
- every claim and fact cites a source_id that exists in `sources`
"""

from __future__ import annotations

import datetime as dt
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

SCHEMA_VERSION = "0.5.0"   # default; records with net cash in the valuation are written as 0.6.0
STEPS = tuple(f"step{i}" for i in range(1, 13) if i != 11)   # Step 11 is out of scope

Currency = Annotated[str, StringConstraints(pattern=r"^[A-Z]{3}$")]  # ISO 4217, e.g. "SEK"
Unit = Literal["units", "thousands", "millions", "billions"]
GateStatus = Literal["pass", "conditional", "stop", "not_run", "skipped"]
StopType = Literal["valuation", "binary", "macro", "data", "quality", "management", "other"]
ClaimTag = Literal["FACT", "INFERENCE", "ASSUMPTION", "UNKNOWN"]
SourceType = Literal["company_pdf", "borsdata_api", "press_release", "transcript", "web", "other"]
ExitMetric = Literal["pe", "ev_ebit", "fcf_yield", "dcf"]  # dcf: cash flow over an asset life (mines)
Operator = Literal[">=", ">", "<=", "<", "=="]


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Instrument(Strict):
    borsdata_ins_id: int | None = None
    isin: str | None = None
    ticker: str
    name: str
    market: str | None = None
    country: str | None = Field(default=None, pattern=r"^[A-Z]{2}$")
    report_currency: Currency
    price_currency: Currency


class Price(Strict):
    value: float = Field(gt=0)
    currency: Currency
    date: dt.date
    source_id: str | None = None


class FX(Strict):
    pair: str = Field(pattern=r"^[A-Z]{3}/[A-Z]{3}$", description="BASE/QUOTE, e.g. USD/SEK")
    rate: float = Field(gt=0)
    date: dt.date
    source_id: str


class Gate(Strict):
    status: GateStatus
    date: dt.date | None = None
    reason: str | None = None
    model: str | None = None
    stop_type: StopType | None = None

    @model_validator(mode="after")
    def _stop_needs_type(self) -> "Gate":
        if self.status == "stop" and self.stop_type is None:
            raise ValueError("a stopped gate needs stop_type")
        return self


class KeyDriver(Strict):
    id: str = Field(pattern=r"^[a-z0-9_]+$")
    name: str
    unit: str | None = None


class ScenarioOutputs(Strict):
    """Computed by the model in src/models, never typed in by hand or by an AI."""

    eps: float | None = None
    value_pv: float
    currency: Currency


class Scenario(Strict):
    name: str
    probability: float = Field(ge=0, le=1)
    probability_rationale: str | None = None
    horizon_years: float | None = Field(default=None, gt=0)
    inputs: dict[str, float | None] = Field(default_factory=dict)
    exit_metric: ExitMetric
    exit_multiple: float | None = None
    exit_multiple_before_cap: float | None = None      # the run's own multiple
    exit_multiple_cap: float | None = None
    exit_cap_applied: bool | None = None               # None: the run had no cap
    outputs: ScenarioOutputs


class MarginOfSafety(Strict):
    value: float = Field(ge=0, lt=1)
    drivers: dict[Literal["uncertainty", "irreversibility", "information_asymmetry"], str] = Field(
        default_factory=dict
    )
    rationale: str | None = None


class ModelRef(Strict):
    module: str
    git_commit: str | None = None
    xlsx_path: str | None = None


class Valuation(Strict):
    required_return: float = Field(default=0.10, gt=0, lt=1)
    weighted_value: float
    margin_of_safety: MarginOfSafety
    decision_price: float = Field(gt=0)
    rounding_step: float = Field(default=0.01, gt=0, description="decision price is rounded to this step")
    currency: Currency
    net_cash_m: float | None = Field(default=None, ge=0, description="millions of the report currency")
    net_cash_per_share: float | None = Field(default=None, ge=0, description="included in every scenario's value_pv")
    model: ModelRef | None = None


class Sensitivity(Strict):
    driver: str
    metric: Literal["delta", "gamma", "vega", "theta", "rho"]
    definition: str
    value: float | None = None
    unit: str | None = None


class MacroBinaryFlag(Strict):
    variable: str
    type: Literal["political", "commodity", "regulatory", "legal", "other"]
    treatment: str


class Fact(Strict):
    name: str
    value: float | None
    currency: Currency | None = None
    unit: Unit | None = None
    period: str | None = None
    source_id: str
    page: int | None = None


class MonitoringCheck(Strict):
    metric: str
    source_field: str
    operator: Operator
    threshold: float
    contradicts_below: float | None = None
    contradicts_above: float | None = None
    unit: str
    period: Literal["quarter", "r12", "year"]
    status: Literal["open", "confirmed", "contradicted", "inconclusive"] = "open"
    last_evaluated: dt.date | None = None
    note: str | None = None


class QualitativeCheck(Strict):
    """A Step 12 check stated in words: what would confirm the thesis (or
    raise value) and what would contradict it (or lower value)."""

    check: str
    confirms: str
    contradicts: str
    status: Literal["open", "confirmed", "contradicted", "inconclusive"] = "open"
    last_evaluated: dt.date | None = None
    source_id: str | None = None


class Trigger(Strict):
    type: Literal["report", "price_below", "price_above", "rerun", "news"]
    date: dt.date | None = None
    value: float | None = None
    currency: Currency | None = None


class Source(Strict):
    source_id: str
    type: SourceType
    title: str
    url: str | None = None
    page: int | None = None
    retrieved: dt.date | None = None
    sha256: str | None = Field(default=None, pattern=r"^[0-9a-f]{64}$")
    ai_generated_suspect: bool = False


class Claim(Strict):
    text: str
    tag: ClaimTag
    source_ids: list[str] = Field(default_factory=list)
    page: int | None = None


class Unknown(Strict):
    text: str
    how_to_find_out: str


class ValidationSummary(Strict):
    run_id: str | None = None
    status: Literal["pass", "warn", "fail"] | None = None
    failed_checks: list[str] = Field(default_factory=list)


class RedTeamChallenge(Strict):
    text: str = Field(min_length=1, max_length=700)
    tag: ClaimTag
    source_ids: list[str] = Field(default_factory=list, max_length=4)
    page: int | None = None

    @model_validator(mode="after")
    def _fact_needs_source(self) -> "RedTeamChallenge":
        if self.tag == "FACT" and not self.source_ids:
            raise ValueError("a FACT challenge needs a source_id")
        return self


class WeakestAssumption(Strict):
    assumption: str = Field(min_length=1, max_length=500)
    why_weak: str = Field(min_length=1, max_length=700)
    how_to_test: str = Field(min_length=1, max_length=500)


class ProbabilityView(Strict):
    """A direction only. New probabilities are set by a person, never by the model."""

    should_change: bool
    direction: Literal["more_bear", "more_bull", "more_spread", "none"]
    scenarios: list[str] = Field(default_factory=list, max_length=5)
    reasoning: str = Field(min_length=1, max_length=800)

    @model_validator(mode="after")
    def _direction_matches(self) -> "ProbabilityView":
        if self.should_change == (self.direction == "none"):
            raise ValueError("direction must be 'none' exactly when should_change is false")
        return self


class KillCriterion(Strict):
    criterion: str = Field(min_length=1, max_length=400)
    where_to_see_it: str = Field(min_length=1, max_length=300)


class RedTeam(Strict):
    model: str
    fresh_context: bool
    strongest_case: str
    changes_made: str | None = None
    # v0.4.0: set when the red team ran as its own call (src/analysis/red_team.py).
    backend: Literal["sdk", "cli"] | None = None
    prompt_version: str | None = None
    run_date: dt.date | None = None
    challenges: list[RedTeamChallenge] | None = None
    weakest_assumption: WeakestAssumption | None = None
    probabilities: ProbabilityView | None = None
    kill_criteria: list[KillCriterion] | None = None
    numbers_not_in_input: list[str] | None = None


class RunMeta(Strict):
    models: list[str] = Field(default_factory=list)
    tokens: int | None = None
    cost_usd: float | None = None
    duration_s: float | None = None


class Decision(Strict):
    question_for_owner: str
    recorded_decision: str | None = None
    recorded_on: dt.date | None = None


class CompanyRecord(Strict):
    schema_version: Literal["0.5.0", "0.6.0", "0.7.0"] = SCHEMA_VERSION
    record_id: str
    instrument: Instrument
    analysis_date: dt.date
    data_cutoff: dt.date
    snapshot_id: str | None = None
    price: Price
    fx: FX | None = None
    gates: dict[str, Gate]
    key_drivers: list[KeyDriver] = Field(default_factory=list)
    scenarios: list[Scenario] = Field(default_factory=list)
    valuation: Valuation | None = None
    sensitivities: list[Sensitivity] = Field(default_factory=list)
    macro_binary_flags: list[MacroBinaryFlag] = Field(default_factory=list)
    risks: list[str] = Field(default_factory=list)
    facts: list[Fact] = Field(default_factory=list)
    monitoring_checks: list[MonitoringCheck] = Field(default_factory=list)
    qualitative_checks: list[QualitativeCheck] = Field(default_factory=list)
    monitoring_note: str | None = None
    triggers: list[Trigger] = Field(default_factory=list)
    sources: list[Source] = Field(default_factory=list)
    claims: list[Claim] = Field(default_factory=list)
    unknowns: list[Unknown] = Field(default_factory=list)
    validation: ValidationSummary = Field(default_factory=ValidationSummary)
    red_team: RedTeam | None = None
    run_meta: RunMeta = Field(default_factory=RunMeta)
    decision: Decision | None = None

    @model_validator(mode="after")
    def _check(self) -> "CompanyRecord":
        bad = set(self.gates) - set(STEPS)
        if bad:
            raise ValueError(f"unknown gate keys: {sorted(bad)}")

        if self.scenarios:
            total = sum(s.probability for s in self.scenarios)
            if abs(total - 1.0) > 1e-6:
                raise ValueError(f"scenario probabilities sum to {total:.4f}, not 1")
            driver_ids = {d.id for d in self.key_drivers}
            for s in self.scenarios:
                unknown = set(s.inputs) - driver_ids
                if unknown:
                    raise ValueError(f"scenario {s.name!r} has inputs for undeclared drivers {sorted(unknown)}")

        v = self.valuation
        if v is not None:
            if self.scenarios:
                expected = sum(s.probability * s.outputs.value_pv for s in self.scenarios)
                if abs(expected - v.weighted_value) > max(0.01 * abs(expected), 0.05):
                    raise ValueError(
                        f"weighted_value {v.weighted_value} does not match scenarios ({expected:.3f})"
                    )
            target = v.weighted_value * (1 - v.margin_of_safety.value)
            if abs(target - v.decision_price) > v.rounding_step + 1e-9:
                raise ValueError(
                    f"decision_price {v.decision_price} is not weighted_value x (1 - MoS) = {target:.3f} "
                    f"within rounding step {v.rounding_step}"
                )

        ids = {s.source_id for s in self.sources}
        if len(ids) != len(self.sources):
            raise ValueError("duplicate source_id")
        cited = {sid for c in self.claims for sid in c.source_ids} | {f.source_id for f in self.facts}
        if self.price.source_id:
            cited.add(self.price.source_id)
        if self.fx:
            cited.add(self.fx.source_id)
        cited |= {q.source_id for q in self.qualitative_checks if q.source_id}
        missing = cited - ids
        if missing:
            raise ValueError(f"cited source_ids not in sources: {sorted(missing)}")
        for c in self.claims:
            if c.tag == "FACT" and not c.source_ids:
                raise ValueError(f"FACT claim without a source: {c.text[:60]!r}")
        return self
