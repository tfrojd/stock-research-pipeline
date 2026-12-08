"""Single-mine valuation: free cash flow over the mine life (Lundin Gold).

A mine depletes, so it is valued on cash flow to the end of its life rather
than on an exit multiple. Per scenario and year y = 1..life (year 1 = the
first forecast year):

    gold_y   = spot gold in year 1 if `first_year_at_spot`, else scenario gold
    AISC_y   = aisc_at_ref + aisc_slope * (gold_y - aisc_ref_gold)
    FCF_y    = output_koz * (gold_y - AISC_y) / 1000 * (1 - leakage) - exploration_m   (USD m)
    t_y      = y - timing_offset   (0 = end of year, 0.5 = mid-year)
    PV       = sum FCF_y / (1 + r) ** t_y
    value    = PV + net_cash_m - tax_assessment_m * tax_assessment_share
    per share (price currency) = value / shares_m * fx_rate

Real terms throughout: gold is held flat in real USD and r is a real rate.
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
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
from src.models.scenario import VegaCase, git_commit, round_half_up

MODULE = "src.models.mine"
DRIVERS = [
    ("gold_usd_oz", "Gold price, real USD/oz", "USD/oz"),
    ("output_koz", "Gold output, koz per year", "koz"),
    ("life_years", "Remaining mine life", "years"),
    ("tax_assessment_share", "Share of the tax assessment deducted", "decimal"),
]


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class MineScenario(_Strict):
    name: str
    probability: float = Field(ge=0, le=1)
    probability_rationale: str | None = None
    gold_usd_oz: float = Field(gt=0)
    output_koz: float = Field(gt=0)
    life_years: int = Field(ge=1)
    tax_assessment_share: float = Field(default=0.0, ge=0, le=1)


class MineInput(_Strict):
    model: Literal["mine"] = "mine"
    ticker: str
    analysis_date: dt.date
    price: float = Field(gt=0)
    currency: str = Field(pattern=r"^[A-Z]{3}$")
    fx_rate: float = Field(gt=0, description="price currency per USD")
    fx_source: str | None = None
    shares_m: float = Field(gt=0)
    discount_rate_real: float = Field(gt=0, lt=1)
    required_return_nominal: float = Field(default=0.10, gt=0, lt=1)
    first_forecast_year: int
    first_year_at_spot: bool = True
    spot_gold_usd_oz: float = Field(gt=0)
    aisc_at_ref: float
    aisc_ref_gold: float
    aisc_slope: float
    leakage: float = Field(ge=0, lt=1)
    exploration_m: float = 0.0
    net_cash_m: float = 0.0
    tax_assessment_m: float = 0.0
    timing: Literal["end_of_year", "mid_year"] = "end_of_year"
    margin_of_safety: float = Field(ge=0, lt=1)
    rounding_step: float = Field(default=1.0, gt=0)
    base_scenario: str = "base"
    vega_shift: float = Field(default=0.10, ge=0, lt=1)
    vega_cases: list[VegaCase] = Field(default_factory=list)
    scenarios: list[MineScenario] = Field(min_length=1)

    @model_validator(mode="after")
    def _check(self) -> "MineInput":
        total = sum(s.probability for s in self.scenarios)
        if abs(total - 1.0) > 1e-9:
            raise ValueError(f"scenario probabilities sum to {total:.6f}, not 1")
        if self.base_scenario not in [s.name for s in self.scenarios]:
            raise ValueError(f"base_scenario {self.base_scenario!r} is not a scenario")
        return self

    @property
    def timing_offset(self) -> float:
        return 0.0 if self.timing == "end_of_year" else 0.5


@dataclass(frozen=True)
class MineResult:
    name: str
    probability: float
    fcf_first_m: float
    fcf_later_m: float
    pv_fcf_m: float
    value_usd_m: float
    value_pv: float  # per share, price currency


@dataclass(frozen=True)
class MineModelResult:
    scenarios: list[MineResult]
    weighted_value: float
    decision_price_unrounded: float
    decision_price: float


def aisc(m: MineInput, gold: float) -> float:
    return m.aisc_at_ref + m.aisc_slope * (gold - m.aisc_ref_gold)


def fcf(m: MineInput, s: MineScenario, gold: float) -> float:
    return s.output_koz * (gold - aisc(m, gold)) / 1000 * (1 - m.leakage) - m.exploration_m


def evaluate_scenario(m: MineInput, s: MineScenario) -> MineResult:
    r = m.discount_rate_real
    first = fcf(m, s, m.spot_gold_usd_oz if m.first_year_at_spot else s.gold_usd_oz)
    later = fcf(m, s, s.gold_usd_oz)
    pv = sum((first if y == 1 else later) / (1 + r) ** (y - m.timing_offset)
             for y in range(1, s.life_years + 1))
    value = pv + m.net_cash_m - m.tax_assessment_m * s.tax_assessment_share
    return MineResult(s.name, s.probability, first, later, pv, value, value / m.shares_m * m.fx_rate)


def evaluate(m: MineInput, margin_of_safety: float | None = None) -> MineModelResult:
    res = [evaluate_scenario(m, s) for s in m.scenarios]
    w = sum(x.probability * x.value_pv for x in res)
    mos = m.margin_of_safety if margin_of_safety is None else margin_of_safety
    return MineModelResult(res, w, w * (1 - mos), round_half_up(w * (1 - mos), m.rounding_step))


def _scale_gold(m: MineInput, k: float) -> MineInput:
    return m.model_copy(update={
        "spot_gold_usd_oz": m.spot_gold_usd_oz * k,
        "scenarios": [s.model_copy(update={"gold_usd_oz": s.gold_usd_oz * k}) for s in m.scenarios]})


def sensitivities(m: MineInput) -> list[Sensitivity]:
    base = evaluate(m)
    w = base.weighted_value
    out = [Sensitivity(
        driver="gold_price", metric="delta", unit="% per 1% gold",
        definition="% change in weighted value for +1% gold in every scenario and in year-1 spot",
        value=evaluate(_scale_gold(m, 1.01)).weighted_value / w - 1)]
    n = len(m.scenarios)
    if n >= 3:
        take = m.vega_shift / (n - 2)
        probs = [s.probability for s in m.scenarios]
        shifted = [probs[0] + m.vega_shift / 2, *[p - take for p in probs[1:-1]], probs[-1] + m.vega_shift / 2]
        out.append(Sensitivity(
            driver="scenario_probabilities", metric="vega", unit=m.currency,
            definition=(f"Weighted value with {m.vega_shift:.0%} probability moved from the middle "
                        f"scenario(s) to the tails, half each (base {w:.2f})"),
            value=sum(p * x.value_pv for p, x in zip(shifted, base.scenarios))))
    for case in m.vega_cases:
        out.append(Sensitivity(
            driver="scenario_probabilities", metric="vega", unit=m.currency,
            definition=f"Weighted value, vega case {case.name!r}",
            value=sum(p * x.value_pv for p, x in zip(case.probabilities, base.scenarios))))
    w_r = evaluate(m.model_copy(update={"discount_rate_real": m.discount_rate_real + 0.01})).weighted_value
    out.append(Sensitivity(driver="required_return", metric="rho", unit="% per 100 bp",
                           definition="% change in weighted value for +100 bp real discount rate",
                           value=w_r / w - 1))
    out.append(Sensitivity(driver="time", metric="theta", unit="% per year",
                           definition="Stated input, not computed: not set for this run", value=None))
    return out


def record_fragments(m: MineInput, xlsx_path: str | None = None) -> dict:
    res = evaluate(m)
    scenarios = [
        Scenario(
            name=s.name, probability=s.probability, probability_rationale=s.probability_rationale,
            horizon_years=float(s.life_years),
            inputs={d: float(getattr(s, d)) for d, _, _ in DRIVERS},
            exit_metric="dcf", exit_multiple=None,
            outputs=ScenarioOutputs(eps=None, value_pv=r.value_pv, currency=m.currency),
        )
        for s, r in zip(m.scenarios, res.scenarios)
    ]
    valuation = Valuation(
        required_return=m.required_return_nominal, weighted_value=res.weighted_value,
        margin_of_safety=MarginOfSafety(value=m.margin_of_safety), decision_price=res.decision_price,
        rounding_step=m.rounding_step, currency=m.currency,
        model=ModelRef(module=MODULE, git_commit=git_commit(), xlsx_path=xlsx_path),
    )
    return {"key_drivers": [KeyDriver(id=i, name=n, unit=u) for i, n, u in DRIVERS],
            "scenarios": scenarios, "valuation": valuation, "sensitivities": sensitivities(m)}


# -- workbook ------------------------------------------------------------------

def build_workbook(m: MineInput):
    from openpyxl import Workbook
    from openpyxl.styles import Font
    from openpyxl.utils import get_column_letter

    bold = Font(bold=True)
    pct, num, num2, date = "0.0%", "#,##0.0", "0.00", "yyyy-mm-dd"
    wb = Workbook()
    ws = wb.active
    ws.title = "Inputs"
    ws["A1"], ws["A1"].font = f"{m.ticker} mine model inputs (real terms)", bold
    g = [
        ("ticker", "Ticker", m.ticker, None),
        ("analysis_date", "Analysis date", m.analysis_date, date),
        ("price", f"Share price ({m.currency})", m.price, num2),
        ("fx_rate", f"FX: {m.currency} per USD", m.fx_rate, "0.0000"),
        ("shares_m", "Shares outstanding (millions)", m.shares_m, num2),
        ("r", "Discount rate (real, decimal)", m.discount_rate_real, pct),
        ("first_year", "First forecast year", m.first_forecast_year, None),
        ("spot_flag", "Year 1 at spot gold (1 = yes, 0 = no)", 1 if m.first_year_at_spot else 0, None),
        ("spot", "Spot gold (USD/oz)", m.spot_gold_usd_oz, num),
        ("aisc_ref", "AISC at reference gold (USD/oz)", m.aisc_at_ref, num),
        ("aisc_ref_gold", "Reference gold for AISC (USD/oz)", m.aisc_ref_gold, num),
        ("aisc_slope", "AISC change per USD of gold (USD/oz per USD/oz)", m.aisc_slope, "0.00"),
        ("leakage", "Leakage: profit sharing and income tax (decimal of margin)", m.leakage, pct),
        ("exploration", "Exploration and growth (USD m per year)", m.exploration_m, num),
        ("net_cash", "Net cash (USD m)", m.net_cash_m, num),
        ("tax_assessment", "Tax assessment (USD m)", m.tax_assessment_m, num),
        ("offset", "Timing offset (years; 0 = end of year, 0.5 = mid-year)", m.timing_offset, "0.0"),
        ("mos", "Margin of safety (decimal)", m.margin_of_safety, pct),
        ("step", f"Decision price rounding step ({m.currency})", m.rounding_step, num2),
    ]
    G = {}
    for i, (k, label, v, nf) in enumerate(g):
        r = 2 + i
        ws.cell(r, 1, label)
        c = ws.cell(r, 2, v)
        if nf:
            c.number_format = nf
        G[k] = f"Inputs!$B${r}"
    hdr = 2 + len(g) + 1
    ws.cell(hdr, 1, "Scenario").font = bold
    srows = [("probability", "Probability (decimal)", pct), ("gold_usd_oz", "Gold, real USD/oz", num),
             ("output_koz", "Output (koz per year)", num), ("life_years", "Mine life (years)", None),
             ("tax_assessment_share", "Share of tax assessment deducted (decimal)", pct)]
    SR = {k: hdr + 1 + i for i, (k, _, _) in enumerate(srows)}
    n = len(m.scenarios)
    cols = [get_column_letter(2 + i) for i in range(n)]
    for i, s in enumerate(m.scenarios):
        ws.cell(hdr, 2 + i, s.name).font = bold
        for k, label, nf in srows:
            ws.cell(SR[k], 1, label)
            c = ws.cell(SR[k], 2 + i, getattr(s, k))
            if nf:
                c.number_format = nf
    vega_rows = []
    vr = SR["tax_assessment_share"] + 2
    for j, case in enumerate(m.vega_cases):
        ws.cell(vr + j, 1, f"Vega case: {case.name}")
        for i, p in enumerate(case.probabilities):
            ws.cell(vr + j, 2 + i, p).number_format = pct
        vega_rows.append((case.name, vr + j))
    ws.column_dimensions["A"].width = 58

    def si(k: str, c: str) -> str:
        return f"Inputs!{c}${SR[k]}"

    sc = wb.create_sheet("Scenarios")
    rows = ["name", "gold1", "aisc1", "fcf1", "aisc", "fcf", "pv_fcf", "value_usd", "value_ps", "pw"]
    R = {k: 2 + i for i, k in enumerate(rows)}
    labels = {"name": "Scenario", "gold1": "Gold in year 1 (USD/oz)", "aisc1": "AISC in year 1 (USD/oz)",
              "fcf1": "Free cash flow, year 1 (USD m)", "aisc": "AISC, later years (USD/oz)",
              "fcf": "Free cash flow, later years (USD m per year)",
              "pv_fcf": "PV of free cash flow over the mine life (USD m)",
              "value_usd": "Equity value incl. net cash, less tax assessment (USD m)",
              "value_ps": f"Value per share ({m.currency})", "pw": f"Probability x value ({m.currency})"}
    for k, r in R.items():
        sc.cell(r, 1, labels[k]).font = bold if k == "name" else Font()
    v = f"(1/(1+{G['r']}))"
    for c in cols:
        L = si("life_years", c)
        f = {
            "name": f"=Inputs!{c}${hdr}",
            "gold1": f"=IF({G['spot_flag']}=1,{G['spot']},{si('gold_usd_oz', c)})",
            "aisc1": f"={G['aisc_ref']}+{G['aisc_slope']}*({c}{R['gold1']}-{G['aisc_ref_gold']})",
            "fcf1": (f"={si('output_koz', c)}*({c}{R['gold1']}-{c}{R['aisc1']})/1000*(1-{G['leakage']})"
                     f"-{G['exploration']}"),
            "aisc": f"={G['aisc_ref']}+{G['aisc_slope']}*({si('gold_usd_oz', c)}-{G['aisc_ref_gold']})",
            "fcf": (f"={si('output_koz', c)}*({si('gold_usd_oz', c)}-{c}{R['aisc']})/1000*(1-{G['leakage']})"
                    f"-{G['exploration']}"),
            # Year 1 plus years 2..L as a geometric sum; (1+r)^offset shifts end-of-year to mid-year.
            "pv_fcf": (f"=({c}{R['fcf1']}*{v}+{c}{R['fcf']}*{v}^2*(1-{v}^({L}-1))/(1-{v}))"
                       f"*(1+{G['r']})^{G['offset']}"),
            "value_usd": f"={c}{R['pv_fcf']}+{G['net_cash']}-{G['tax_assessment']}*{si('tax_assessment_share', c)}",
            "value_ps": f"={c}{R['value_usd']}/{G['shares_m']}*{G['fx_rate']}",
            "pw": f"={si('probability', c)}*{c}{R['value_ps']}",
        }
        for k, r in R.items():
            sc[f"{c}{r}"] = f[k]
            if k != "name":
                sc[f"{c}{r}"].number_format = num2 if k in ("value_ps", "pw") else num
    first, last = cols[0], cols[-1]
    prob = f"Inputs!${first}${SR['probability']}:${last}${SR['probability']}"
    vals = f"Scenarios!${first}${R['value_ps']}:${last}${R['value_ps']}"
    b = len(rows) + 3
    summary = [("Probability sum (must be 1)", f"=SUM({prob})", pct),
               (f"Weighted value ({m.currency})", f"=SUMPRODUCT({prob},{vals})", num2),
               (f"Weighted value x (1 - margin of safety) ({m.currency})", f"=B{b + 1}*(1-{G['mos']})", num2),
               (f"Decision price, rounded to step ({m.currency})",
                f"=ROUND(B{b + 2}/{G['step']},0)*{G['step']}", num2)]
    for i, (label, formula, nf) in enumerate(summary):
        sc.cell(b + i, 1, label).font = bold
        sc.cell(b + i, 2, formula).number_format = nf
    sc.column_dimensions["A"].width = 58

    se = wb.create_sheet("Sensitivities")
    for c, h in zip("ABC", ("Sensitivity", "Value", "Definition")):
        se[f"{c}1"], se[f"{c}1"].font = h, bold
    row = 2
    W = f"Scenarios!$B${b + 1}"
    for name, r in vega_rows:
        se.cell(row, 1, f"Vega case {name}: weighted value ({m.currency})")
        se.cell(row, 2, f"=SUMPRODUCT(Inputs!$B${r}:${last}${r},{vals})").number_format = num2
        se.cell(row, 3, f"Weighted value with the probabilities in Inputs row {r}")
        row += 1
    # rho: same cash flows at r + 1%
    v2 = f"(1/(1+{G['r']}+0.01))"
    se.cell(row + 1, 1, "Workings: real discount rate +100 bp").font = bold
    pr = row + 2
    se.cell(pr, 1, f"Value per share ({m.currency})")
    for i, c in enumerate(cols):
        col = get_column_letter(2 + i)
        L = si("life_years", c)
        se[f"{col}{pr}"] = (f"=((Scenarios!{c}${R['fcf1']}*{v2}+Scenarios!{c}${R['fcf']}*{v2}^2*(1-{v2}^({L}-1))"
                            f"/(1-{v2}))*(1+{G['r']}+0.01)^{G['offset']}+{G['net_cash']}"
                            f"-{G['tax_assessment']}*{si('tax_assessment_share', c)})/{G['shares_m']}*{G['fx_rate']}")
    se.cell(pr + 2, 1, "Rho: weighted value per +100 bp real discount rate")
    se.cell(pr + 2, 2, f"=SUMPRODUCT({prob},$B${pr}:${get_column_letter(1 + n)}${pr})/{W}-1").number_format = pct
    se.cell(pr + 2, 3, "% change in weighted value for +100 bp real discount rate")
    se.column_dimensions["A"].width = 52
    se.column_dimensions["C"].width = 60
    return wb


def export(m: MineInput, path):
    from pathlib import Path
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    build_workbook(m).save(path)
    return path
