"""Scenario valuation (Step 9) and sensitivities (Step 7).

All arithmetic for a company's valuation lives here; `export_xlsx` writes the
same computation as live Excel formulas, and a test checks that the two agree.

Per scenario, for the forecast (exit) year:
    EBIT          = net_sales_m * ebit_margin
    net income    = (EBIT - net_financial_cost_m) * (1 - tax_rate)      [with net cash: cost not below 0]
    EPS           = net income / shares_m
    value at exit = EPS * exit_multiple                      (exit_metric "pe")
    t             = (exit_date - analysis_date).days / 365.25
    PV            = value at exit / (1 + r) ** t + sum(d_i / (1 + r) ** t_i)
                    with t_i = (payment date - analysis_date).days / 365.25
                    + net cash per share                  (only if `net_cash` is given and positive)
    annual return = ((value at exit + total dividends + net cash per share) / price) ** (1 / t) - 1
Then weighted value = sum(p * PV), decision price = weighted * (1 - MoS),
rounded half-up to `rounding_step`. Each dividend is discounted from its own
payment date (`dividends` schedule). A bare `cumulative_dividends_per_share`
without a schedule is treated as paid at the exit date, with a warning.

Net cash: cash less interest-bearing debt (leases excluded, their cost is in EPS)
less cash held for customers. A P/E exit does not see it, so it is added once, at
face value. Interest income on that cash would count it twice, so a negative net
financial cost is set to 0 when net cash is added. Net debt is never subtracted:
its interest already lowers EPS.

EV/EBIT and FCF-yield exits have their inputs (net_debt_m, fcf_m) but are not
implemented yet.
"""

from __future__ import annotations

import datetime as dt
import math
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from src.analysis.schemas.record import (
    KeyDriver,
    MarginOfSafety,
    ModelRef,
    Scenario,
    ScenarioOutputs,
    Sensitivity,
    Valuation,
)
from src.models.settings import load_settings

ROOT = Path(__file__).resolve().parents[2]
MODULE = "src.models.scenario"
DAYS_PER_YEAR = 365.25

# Scenario inputs that become record key drivers (id, name, unit).
DRIVERS = [
    ("net_sales_m", "Net sales, exit year", "millions"),
    ("ebit_margin", "EBIT margin, exit year", "decimal"),
    ("net_financial_cost_m", "Net financial cost, exit year", "millions"),
    ("cumulative_dividends_per_share", "Cumulative dividends per share to exit", "per share"),
]
OPTIONAL_DRIVERS = [
    ("amortization_m", "Amortization deducted from EBIT, exit year", "millions"),
    ("minority_interest_m", "Minority share of profit, exit year", "millions"),
    ("shares_m", "Shares, exit year (scenario-specific)", "millions"),
    ("tax_rate", "Tax rate (scenario-specific)", "decimal"),
    ("extra_value_per_share", "Extra value per share at exit (sum of parts)", "per share"),
    ("eps_input", "EPS, exit year, given as an input (not computed)", "per share"),
]


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class DividendPayment(_Strict):
    date: dt.date
    amount_per_share: float = Field(ge=0)
    tag: str | None = None
    source: str | None = None
    note: str | None = None


class ScenarioInput(_Strict):
    name: str
    probability: float = Field(ge=0, le=1)
    probability_rationale: str | None = None
    net_sales_m: float | None = Field(default=None, gt=0)
    ebit_margin: float | None = None
    # Negative = net financial income.
    net_financial_cost_m: float = 0.0
    # Deducted from EBIT (e.g. acquisition amortization when the margin is EBITA).
    amortization_m: float = 0.0
    # Deducted after tax.
    minority_interest_m: float = 0.0
    # Per-scenario overrides of the company-level values.
    shares_m: float | None = Field(default=None, gt=0)
    tax_rate: float | None = Field(default=None, ge=0, lt=1)
    # Added to the exit value per share (price currency), e.g. sum-of-parts.
    extra_value_per_share: float = 0.0
    # EPS given directly when the source gives no P&L build-up (report currency).
    eps_input: float | None = None
    exit_metric: Literal["pe", "ev_ebit", "fcf_yield"] = "pe"
    exit_multiple: float = Field(gt=0)
    # Set together when the run has a cap: exit_multiple is the lower of the two.
    exit_multiple_before_cap: float | None = Field(default=None, gt=0)
    exit_multiple_cap: float | None = Field(default=None, gt=0)
    dividends: list[DividendPayment] = Field(default_factory=list)
    # Legacy: a total with no dates, treated as paid at exit (with a warning).
    cumulative_dividends_per_share: float | None = Field(default=None, ge=0)

    # For later exits; unused by "pe".
    net_debt_m: float | None = None
    fcf_m: float | None = None

    @model_validator(mode="after")
    def _check_dividends(self) -> "ScenarioInput":
        if self.eps_input is None and (self.net_sales_m is None or self.ebit_margin is None):
            raise ValueError(f"scenario {self.name!r}: give net_sales_m and ebit_margin, or eps_input")
        capped = (self.exit_multiple_before_cap, self.exit_multiple_cap)
        if capped != (None, None) and (None in capped or self.exit_multiple != min(capped)):
            raise ValueError(f"scenario {self.name!r}: exit_multiple must be the lower of exit_multiple_before_cap and exit_multiple_cap")
        if self.dividends and self.cumulative_dividends_per_share is not None:
            total = sum(d.amount_per_share for d in self.dividends)
            if abs(total - self.cumulative_dividends_per_share) > 1e-9:
                raise ValueError(f"scenario {self.name!r}: dividend schedule sums to {total}, "
                                 f"not cumulative_dividends_per_share {self.cumulative_dividends_per_share}")
        return self

    @property
    def total_dividends(self) -> float:
        if self.dividends:
            return sum(d.amount_per_share for d in self.dividends)
        return self.cumulative_dividends_per_share or 0.0


class NetCash(_Strict):
    """Latest balance sheet before the analysis date, in millions of the report currency."""

    cash_m: float = Field(ge=0)
    debt_m: float = Field(default=0.0, ge=0)              # interest-bearing, leases excluded
    customer_cash_m: float = Field(default=0.0, ge=0)     # customer balances, net advances, restricted cash
    shares_m: float | None = Field(default=None, gt=0)    # today's count, if the model uses a future one
    as_of: dt.date
    source: str
    note: str | None = None

    @property
    def net_m(self) -> float:
        return self.cash_m - self.debt_m - self.customer_cash_m


class VegaCase(_Strict):
    name: str
    probabilities: list[float]
    source: str | None = None


class ModelInput(_Strict):
    model: Literal["pe"] = "pe"
    ticker: str
    analysis_date: dt.date
    price: float = Field(gt=0)
    currency: str = Field(pattern=r"^[A-Z]{3}$")
    # Currency of the P&L inputs and EPS; converted to `currency` at exit.
    report_currency: str | None = Field(default=None, pattern=r"^[A-Z]{3}$")
    eps_fx_rate: float = Field(default=1.0, gt=0, description="units of currency per unit of report_currency")
    eps_fx_source: str | None = None
    required_return: float = Field(default_factory=lambda: load_settings().required_return, gt=0, lt=1)
    exit_date: dt.date
    forecast_year: int | None = None
    shares_m: float = Field(gt=0)
    tax_rate: float = Field(ge=0, lt=1)
    margin_of_safety: float = Field(default_factory=lambda: load_settings().margin_of_safety, ge=0, lt=1)
    rounding_step: float = Field(default=0.1, gt=0)
    base_scenario: str = "base"
    incremental_margin: float | None = None
    # Today's EBIT margin; operating leverage and gamma are measured from it.
    # Blank: the base scenario's exit-year margin is used instead.
    current_ebit_margin: float | None = None
    # Financing rho: interest on floating-rate net debt (company level).
    net_debt_m: float | None = None
    floating_rate_share: float = Field(default=1.0, ge=0, le=1)
    net_cash: NetCash | None = None
    vega_shift: float = Field(default=0.10, ge=0, lt=1)
    vega_cases: list[VegaCase] = Field(default_factory=list)
    theta: float | None = None
    scenarios: list[ScenarioInput] = Field(min_length=1)

    @model_validator(mode="after")
    def _check(self) -> "ModelInput":
        total = sum(s.probability for s in self.scenarios)
        if abs(total - 1.0) > 1e-9:
            raise ValueError(f"scenario probabilities sum to {total:.6f}, not 1")
        if self.exit_date <= self.analysis_date:
            raise ValueError("exit_date must be after analysis_date")
        if self.net_cash and self.net_cash.as_of > self.analysis_date:
            raise ValueError("net_cash.as_of is after analysis_date")
        names = [s.name for s in self.scenarios]
        if len(set(names)) != len(names):
            raise ValueError("duplicate scenario names")
        if self.base_scenario not in names:
            raise ValueError(f"base_scenario {self.base_scenario!r} is not a scenario")
        for s in self.scenarios:
            for d in s.dividends:
                if not (self.analysis_date < d.date <= self.exit_date):
                    raise ValueError(f"scenario {s.name!r}: dividend date {d.date} is outside "
                                     f"(analysis_date, exit_date]")
        for c in self.vega_cases:
            if len(c.probabilities) != len(self.scenarios):
                raise ValueError(f"vega case {c.name!r} needs one probability per scenario")
            if abs(sum(c.probabilities) - 1.0) > 1e-9:
                raise ValueError(f"vega case {c.name!r} probabilities do not sum to 1")
        return self

    @property
    def eps_currency(self) -> str:
        return self.report_currency or self.currency

    @property
    def net_cash_per_share(self) -> float:
        """In the price currency; 0 without net cash."""
        return max(self.net_cash.net_m, 0.0) * self.eps_fx_rate / (
            self.net_cash.shares_m or self.shares_m) if self.net_cash else 0.0

    @property
    def eps_is_input(self) -> bool:
        return any(s.eps_input is not None for s in self.scenarios)

    @property
    def horizon_years(self) -> float:
        return (self.exit_date - self.analysis_date).days / DAYS_PER_YEAR

    def scenario(self, name: str) -> ScenarioInput:
        return next(s for s in self.scenarios if s.name == name)

    def years_to(self, d: dt.date) -> float:
        return (d - self.analysis_date).days / DAYS_PER_YEAR

    def dividend_schedule(self, s: ScenarioInput) -> tuple[list[tuple[dt.date, float]], str | None]:
        """Payments as (date, amount); a bare cumulative total is put at exit."""
        if s.dividends:
            return [(d.date, d.amount_per_share) for d in s.dividends], None
        if s.cumulative_dividends_per_share:
            return [(self.exit_date, s.cumulative_dividends_per_share)], (
                f"scenario {s.name!r}: cumulative dividends {s.cumulative_dividends_per_share:g} have no "
                "schedule and are treated as paid at the exit date")
        return [], None


@dataclass(frozen=True)
class ScenarioResult:
    name: str
    probability: float
    ebit_m: float | None
    net_income_m: float | None
    eps: float  # report currency
    value_at_exit: float
    dividends: float
    horizon_years: float
    value_pv: float
    annual_return: float
    dividends_pv: float = 0.0
    warnings: tuple[str, ...] = ()


@dataclass(frozen=True)
class ModelResult:
    scenarios: list[ScenarioResult]
    weighted_value: float
    decision_price_unrounded: float
    decision_price: float

    @property
    def warnings(self) -> list[str]:
        return [w for s in self.scenarios for w in s.warnings]


def round_half_up(x: float, step: float) -> float:
    """Excel ROUND(x/step, 0)*step for positive x; float noise removed."""
    return round(math.floor(x / step + 0.5 + 1e-12) * step, 10)


def eps_of(m: ModelInput, s: ScenarioInput) -> tuple[float | None, float | None, float]:
    """(EBIT, net income, EPS) in report currency. EPS given as an input is
    returned as is, with no EBIT or net income."""
    if s.eps_input is not None:
        return None, None, s.eps_input
    ebit = s.net_sales_m * s.ebit_margin - s.amortization_m
    tax = m.tax_rate if s.tax_rate is None else s.tax_rate
    fin = max(s.net_financial_cost_m, 0.0) if m.net_cash_per_share > 0 else s.net_financial_cost_m
    ni = (ebit - fin) * (1 - tax) - s.minority_interest_m
    return ebit, ni, ni / (s.shares_m or m.shares_m)


def evaluate_scenario(m: ModelInput, s: ScenarioInput) -> ScenarioResult:
    if s.exit_metric != "pe":
        raise NotImplementedError(f"exit metric {s.exit_metric!r} is not implemented yet (only 'pe')")
    ebit, ni, eps = eps_of(m, s)
    exit_value = eps * m.eps_fx_rate * s.exit_multiple + s.extra_value_per_share
    t = m.horizon_years
    r = m.required_return
    schedule, warning = m.dividend_schedule(s)
    divs = sum(a for _, a in schedule)
    divs_pv = sum(a / (1 + r) ** m.years_to(d) for d, a in schedule)
    pv = exit_value / (1 + r) ** t + divs_pv + m.net_cash_per_share
    total = exit_value + divs + m.net_cash_per_share
    ret = (total / m.price) ** (1 / t) - 1 if total > 0 else -1.0
    return ScenarioResult(s.name, s.probability, ebit, ni, eps, exit_value, divs, t, pv, ret,
                          divs_pv, (warning,) if warning else ())


def evaluate(m: ModelInput, margin_of_safety: float | None = None) -> ModelResult:
    results = [evaluate_scenario(m, s) for s in m.scenarios]
    weighted = sum(r.probability * r.value_pv for r in results)
    mos = m.margin_of_safety if margin_of_safety is None else margin_of_safety
    raw = weighted * (1 - mos)
    return ModelResult(results, weighted, raw, round_half_up(raw, m.rounding_step))


# -- sensitivities -------------------------------------------------------------

def _shock_sales(m: ModelInput, s: ScenarioInput, pct: float) -> ScenarioInput:
    """Sales x (1 + pct); EBIT moves by the incremental margin when one is
    given, else the EBIT margin is held."""
    new_sales = s.net_sales_m * (1 + pct)
    if m.incremental_margin is None:
        return s.model_copy(update={"net_sales_m": new_sales})
    ebit = s.net_sales_m * s.ebit_margin + m.incremental_margin * s.net_sales_m * pct
    return s.model_copy(update={"net_sales_m": new_sales, "ebit_margin": ebit / new_sales})


def _with(m: ModelInput, fn) -> ModelInput:
    return m.model_copy(update={"scenarios": [fn(s) for s in m.scenarios]})


def shifted_probabilities(m: ModelInput) -> list[float] | None:
    """Move `vega_shift` of probability from the middle scenarios to the two
    tails (first and last), half each. None with fewer than three scenarios."""
    n = len(m.scenarios)
    if n < 3:
        return None
    probs = [s.probability for s in m.scenarios]
    take = m.vega_shift / (n - 2)
    if any(p < take - 1e-12 for p in probs[1:-1]):
        raise ValueError("vega_shift is larger than the middle scenarios' probability")
    return [probs[0] + m.vega_shift / 2, *[p - take for p in probs[1:-1]], probs[-1] + m.vega_shift / 2]


def operating_leverage(incremental_margin: float, ebit_margin: float) -> float:
    return incremental_margin / ebit_margin


def margin_after_sales_change(ebit_margin: float, incremental_margin: float, pct: float) -> float:
    """EBIT margin after sales change by `pct`, with EBIT moving at the incremental margin."""
    return (ebit_margin + incremental_margin * pct) / (1 + pct)


def sensitivities(m: ModelInput) -> list[Sensitivity]:
    base = evaluate(m)
    b_in = m.scenario(m.base_scenario)
    _, _, b_eps = eps_of(m, b_in)
    ccy = m.currency
    out: list[Sensitivity] = []

    if m.incremental_margin is not None and not m.eps_is_input:
        im = m.incremental_margin
        if m.current_ebit_margin is not None:
            ref, where = m.current_ebit_margin, "current EBIT margin"
        else:
            ref, where = b_in.ebit_margin, f"{m.base_scenario} exit-year EBIT margin"
        out.append(Sensitivity(
            driver="net_sales", metric="delta", unit="x",
            definition=(f"Operating leverage: incremental margin {im:.1%} / {where} {ref:.1%} "
                        "(% change in EBIT per 1% change in sales)"),
            value=operating_leverage(im, ref)))
        if m.current_ebit_margin is not None:
            out.append(Sensitivity(
                driver="net_sales", metric="delta", unit="x",
                definition=(f"Operating leverage at the {m.base_scenario} exit-year margin: incremental "
                            f"margin {im:.1%} / {b_in.ebit_margin:.1%}"),
                value=operating_leverage(im, b_in.ebit_margin)))
        for pct in (-0.10, 0.10):
            out.append(Sensitivity(
                driver="net_sales", metric="gamma", unit="x",
                definition=(f"Operating leverage at {pct:+.0%} sales from the {where}: "
                            "incremental margin / EBIT margin after the sales change"),
                value=operating_leverage(im, margin_after_sales_change(ref, im, pct))))

    how = ("at the incremental margin" if m.incremental_margin is not None else "at a constant EBIT margin")
    shocks = [
        ("net_sales", "+1% sales in every scenario, EBIT " + how, lambda s: _shock_sales(m, s, 0.01)),
        ("ebit_margin", "+1 pt EBIT margin in every scenario",
         lambda s: s.model_copy(update={"ebit_margin": s.ebit_margin + 0.01})),
    ] if not m.eps_is_input else []  # no P&L build-up to shock when EPS is an input
    for driver, desc, fn in shocks:
        _, _, eps1 = eps_of(m, fn(b_in))
        out.append(Sensitivity(driver=driver, metric="delta", unit="% per step",
                               definition=f"% change in {m.base_scenario} EPS for {desc}",
                               value=eps1 / b_eps - 1))
        w1 = evaluate(_with(m, fn)).weighted_value
        out.append(Sensitivity(driver=driver, metric="delta", unit="% per step",
                               definition=f"% change in weighted value for {desc}",
                               value=w1 / base.weighted_value - 1))

    probs = shifted_probabilities(m)
    if probs is not None:
        w_v = sum(p * r.value_pv for p, r in zip(probs, base.scenarios))
        out.append(Sensitivity(
            driver="scenario_probabilities", metric="vega", unit=ccy,
            definition=(f"Weighted value with {m.vega_shift:.0%} probability moved from the middle "
                        f"scenario(s) to the tails, half each (base {base.weighted_value:.2f})"),
            value=w_v))

    for case in m.vega_cases:
        mix = "/".join(f"{p:.0%}" for p in case.probabilities)
        out.append(Sensitivity(
            driver="scenario_probabilities", metric="vega", unit=ccy,
            definition=(f"Weighted value, vega case {case.name!r}: probabilities "
                        f"{'/'.join(s.name for s in m.scenarios)} = {mix}"),
            value=sum(p * r.value_pv for p, r in zip(case.probabilities, base.scenarios))))

    w_r = evaluate(m.model_copy(update={"required_return": m.required_return + 0.01})).weighted_value
    out.append(Sensitivity(driver="required_return", metric="rho", unit="% per 100 bp",
                           definition="% change in weighted value for +100 bp required return",
                           value=w_r / base.weighted_value - 1))
    if m.net_debt_m is not None:
        d_eps = -(m.net_debt_m * m.floating_rate_share * 0.01 * (1 - m.tax_rate) / m.shares_m)
        what = (f"net debt {m.net_debt_m:g}m x floating share {m.floating_rate_share:.0%} x 1% "
                f"x (1 - tax) / shares")
        out.append(Sensitivity(driver="interest_rate", metric="rho", unit=f"{m.eps_currency} EPS per 100 bp",
                               definition=f"Financing rho: EPS change for +100 bp on floating-rate debt = -({what})",
                               value=d_eps))
        out.append(Sensitivity(driver="interest_rate", metric="rho", unit="% of base EPS per 100 bp",
                               definition=f"Financing rho as % of {m.base_scenario} EPS",
                               value=d_eps / b_eps))
    out.append(Sensitivity(
        driver="time", metric="theta", unit="% per year",
        definition=("Stated input, not computed: % change in weighted value per year the thesis "
                    "takes longer to play out (exit one year later, same exit values)"),
        value=m.theta))
    return out


# -- record fragments --------------------------------------------------------

def git_commit(root: Path = ROOT) -> str | None:
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True,
                              text=True, check=True).stdout.strip() or None
    except (OSError, subprocess.CalledProcessError):
        return None


def record_fragments(m: ModelInput, xlsx_path: str | None = None) -> dict:
    """key_drivers, scenarios, valuation and sensitivities for a CompanyRecord."""
    res = evaluate(m)
    drivers = [d for d in DRIVERS + OPTIONAL_DRIVERS
               if d in DRIVERS or any(getattr(s, d[0]) not in (None, 0, 0.0) for s in m.scenarios)]
    if m.eps_is_input:
        drivers = [d for d in drivers if d[0] not in ("net_sales_m", "ebit_margin", "net_financial_cost_m")]
    scenarios = [
        Scenario(
            name=s.name, probability=s.probability, probability_rationale=s.probability_rationale,
            horizon_years=r.horizon_years,
            inputs={d: (s.total_dividends if d == "cumulative_dividends_per_share" else getattr(s, d))
                    for d, _, _ in drivers},
            exit_metric=s.exit_metric, exit_multiple=s.exit_multiple,
            exit_multiple_before_cap=s.exit_multiple_before_cap, exit_multiple_cap=s.exit_multiple_cap,
            exit_cap_applied=s.exit_multiple_before_cap > s.exit_multiple_cap if s.exit_multiple_cap else None,
            # EPS converted to the price currency, matching `currency`.
            outputs=ScenarioOutputs(eps=r.eps * m.eps_fx_rate, value_pv=r.value_pv, currency=m.currency),
        )
        for s, r in zip(m.scenarios, res.scenarios)
    ]
    valuation = Valuation(
        required_return=m.required_return, weighted_value=res.weighted_value,
        margin_of_safety=MarginOfSafety(value=m.margin_of_safety), decision_price=res.decision_price,
        rounding_step=m.rounding_step, currency=m.currency,
        net_cash_per_share=m.net_cash_per_share if m.net_cash else None,
        net_cash_m=max(m.net_cash.net_m, 0.0) if m.net_cash else None,
        model=ModelRef(module=MODULE, git_commit=git_commit(), xlsx_path=xlsx_path),
    )
    return {
        "key_drivers": [KeyDriver(id=i, name=n, unit=u) for i, n, u in drivers],
        "scenarios": scenarios,
        "valuation": valuation,
        "sensitivities": sensitivities(m),
    }


def read_inputs_yaml(path: Path) -> dict:
    """Read companies/<ticker>/model_inputs.yaml. Values may be given as
    {value: ..., source: ...}; only the value is used by the model. `meta`
    (sources) is provenance only."""
    import yaml

    def strip(x):
        if isinstance(x, dict):
            if "value" in x and set(x) <= {"value", "source", "note", "tag", "unit"}:
                return x["value"]
            return {k: strip(v) for k, v in x.items() if k not in ("sources", "meta")}
        if isinstance(x, list):
            return [strip(v) for v in x]
        return x

    return strip(yaml.safe_load(path.read_text(encoding="utf-8")))


def load_inputs(path: Path) -> ModelInput:
    return ModelInput.model_validate(read_inputs_yaml(path))


def load_any(path: Path):
    """ModelInput (P/E) or MineInput, by the file's `model` key."""
    data = read_inputs_yaml(path)
    if data.get("model") == "mine":
        from src.models.mine import MineInput
        return MineInput.model_validate(data)
    return ModelInput.model_validate(data)
