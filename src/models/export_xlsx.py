"""Write a scenario model to an .xlsx with live formulas.

Inputs sheet: one labelled cell per input (units in the label).
Scenarios sheet: every derived number is a formula on Inputs.
Sensitivities sheet: the same sensitivities as `scenario.sensitivities`, as
formulas. Nothing computed in Python is written as a value.

    uv run python -m src.models.export_xlsx companies/CARE/model_inputs.yaml
"""

from __future__ import annotations

import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter

from src.models.scenario import DAYS_PER_YEAR, ModelInput, load_any, shifted_probabilities

ROOT = Path(__file__).resolve().parents[2]
BOLD = Font(bold=True)
PCT, NUM, NUM2, DATE = "0.0%", "#,##0.0", "0.00", "yyyy-mm-dd"

# Inputs sheet rows (column B holds the value).
GLOBAL_ROWS = {
    "ticker": 2, "analysis_date": 3, "price": 4, "required_return": 5, "exit_date": 6,
    "shares_m": 7, "tax_rate": 8, "margin_of_safety": 9, "rounding_step": 10,
    "incremental_margin": 11, "vega_shift": 12, "theta": 13, "current_ebit_margin": 14,
    "net_debt_m": 15, "floating_rate_share": 16, "currency": 17, "report_currency": 18, "eps_fx_rate": 19,
}
SCEN_HEADER = 21
_SCEN_KEYS = ["probability", "net_sales_m", "ebit_margin", "net_financial_cost_m", "amortization_m",
              "minority_interest_m", "shares_m", "tax_rate", "eps_input", "exit_multiple",
              "extra_value_per_share", "exit_metric"]
SCEN_ROWS = {k: SCEN_HEADER + 1 + i for i, k in enumerate(_SCEN_KEYS)}


def _labels(ccy: str, rc: str) -> dict[str, tuple[str, str | None]]:
    return {
        "currency": ("Price and value currency", None),
        "report_currency": ("Report currency (P&L inputs and EPS)", None),
        "eps_fx_rate": (f"FX: {ccy} per {rc} applied to EPS at exit", "0.0000"),
        "amortization_m": (f"Amortization deducted from EBIT ({rc} m)", NUM),
        "minority_interest_m": (f"Minority share of profit, after tax ({rc} m)", NUM),
        "eps_input": (f"EPS given as input ({rc}; blank = computed)", NUM2),
        "extra_value_per_share": (f"Extra value per share at exit, sum of parts ({ccy})", NUM2),
        "ticker": ("Ticker", None),
        "analysis_date": ("Analysis date", DATE),
        "price": (f"Share price ({ccy})", NUM2),
        "required_return": ("Required return (decimal, annual)", PCT),
        "exit_date": ("Exit date", DATE),
        "shares_m": ("Shares outstanding (millions)", NUM2),
        "tax_rate": ("Tax rate (decimal)", PCT),
        "s_shares_m": ("Shares, scenario (millions; blank = company value)", NUM2),
        "s_tax_rate": ("Tax rate, scenario (decimal; blank = company value)", PCT),
        "margin_of_safety": ("Margin of safety (decimal)", PCT),
        "rounding_step": (f"Decision price rounding step ({ccy})", NUM2),
        "incremental_margin": ("Incremental EBIT margin (decimal; blank = unknown)", PCT),
        "vega_shift": ("Vega: probability moved to the tails (decimal)", PCT),
        "net_debt_m": (f"Net debt for financing rho ({ccy} m; blank = not set)", NUM),
        "floating_rate_share": ("Share of net debt at floating rate (decimal)", PCT),
        "current_ebit_margin": ("Current EBIT margin (decimal; blank = use base exit margin)", PCT),
        "theta": ("Theta (stated input, % per year; blank = not set)", PCT),
        "probability": ("Probability (decimal)", PCT),
        "net_sales_m": (f"Net sales, exit year ({rc} m)", NUM),
        "ebit_margin": ("EBIT margin, exit year (decimal)", PCT),
        "net_financial_cost_m": (f"Net financial cost, exit year ({rc} m; negative = income)", NUM),
        "exit_multiple": ("Exit P/E (x)", "0.0"),
        "exit_metric": ("Exit metric", None),
    }


def inp(key: str) -> str:
    return f"Inputs!$B${GLOBAL_ROWS[key]}"


def sinp(key: str, col: str) -> str:
    return f"Inputs!{col}${SCEN_ROWS[key]}"


def build_workbook(m: ModelInput) -> Workbook:
    for s in m.scenarios:
        if s.exit_metric != "pe":
            raise NotImplementedError("only P/E exits are exported")
    wb = Workbook()
    ws = wb.active
    ws.title = "Inputs"
    rc = m.eps_currency
    lab = _labels(m.currency, rc)
    ws["A1"], ws["A1"].font = f"{m.ticker} scenario model inputs", BOLD
    for key, r in GLOBAL_ROWS.items():
        ws.cell(r, 1, lab[key][0])
        c = ws.cell(r, 2, rc if key == "report_currency" else getattr(m, key))
        if lab[key][1]:
            c.number_format = lab[key][1]
    ws.cell(SCEN_HEADER, 1, "Scenario").font = BOLD
    n = len(m.scenarios)
    cols = [get_column_letter(2 + i) for i in range(n)]
    for i, s in enumerate(m.scenarios):
        ws.cell(SCEN_HEADER, 2 + i, s.name).font = BOLD
        for key, r in SCEN_ROWS.items():
            lk = f"s_{key}" if key in ("shares_m", "tax_rate") else key
            ws.cell(r, 1, lab[lk][0])
            c = ws.cell(r, 2 + i, getattr(s, key))
            if lab[lk][1]:
                c.number_format = lab[lk][1]
    VEGA_HEADER = SCEN_ROWS["exit_metric"] + 2
    vega_rows = []
    if m.vega_cases:
        ws.cell(VEGA_HEADER, 1, "Vega cases: probabilities (decimal)").font = BOLD
        for i, s in enumerate(m.scenarios):
            ws.cell(VEGA_HEADER, 2 + i, s.name).font = BOLD
        for j, case in enumerate(m.vega_cases):
            r = VEGA_HEADER + 1 + j
            ws.cell(r, 1, f"Vega case: {case.name}")
            for i, p in enumerate(case.probabilities):
                ws.cell(r, 2 + i, p).number_format = PCT
            vega_rows.append((case.name, r))
    # Dividend schedule: one row per payment. A total without dates is put at
    # the exit date (formula on the exit-date input) and flagged.
    div_header = (VEGA_HEADER + 2 + len(m.vega_cases)) if m.vega_cases else VEGA_HEADER
    ws.cell(div_header, 1, "Dividend schedule: scenario").font = BOLD
    for j, h in enumerate(("Payment date", f"Amount per share ({m.currency})", "Note")):
        ws.cell(div_header, 2 + j, h).font = BOLD
    div_rows: list[list[int]] = [[] for _ in m.scenarios]
    r = div_header + 1
    for i, s in enumerate(m.scenarios):
        schedule, warning = m.dividend_schedule(s)
        for (d, a), src in zip(schedule, s.dividends or [None] * len(schedule)):
            ws.cell(r, 1, s.name)
            if s.dividends:
                ws.cell(r, 2, d).number_format = DATE
                ws.cell(r, 4, " ".join(x for x in ((src.tag or ""), (src.note or "")) if x))
            else:
                ws.cell(r, 2, f"={inp('exit_date')}").number_format = DATE
                ws.cell(r, 4, "WARNING: no schedule given; treated as paid at the exit date")
            ws.cell(r, 3, a).number_format = NUM2
            div_rows[i].append(r)
            r += 1
    # Net cash inputs, only when the model has them.
    nc = nc_shares = None
    if m.net_cash is not None:
        r += 1
        ws.cell(r, 1, f"Net cash, {m.net_cash.as_of} ({rc} m)").font = BOLD
        for k, (label, value) in enumerate((("Cash", m.net_cash.cash_m),
                                            ("Interest-bearing debt, leases excluded", m.net_cash.debt_m),
                                            ("Customer balances, net advances and restricted cash",
                                             m.net_cash.customer_cash_m),
                                            ("Shares today (millions)", m.net_cash.shares_m or f"={inp('shares_m')}")), 1):
            ws.cell(r + k, 1, label)
            ws.cell(r + k, 2, value).number_format = NUM
        ws.cell(r + 1, 3, f"Source: {m.net_cash.source}" + (f"; {m.net_cash.note}" if m.net_cash.note else ""))
        nc_shares = f"Inputs!$B${r + 4}"
        nc = f"MAX(Inputs!$B${r + 1}-Inputs!$B${r + 2}-Inputs!$B${r + 3},0)"
    ws.column_dimensions["A"].width = 52
    first, last = cols[0], cols[-1]
    prob_range = f"Inputs!${first}${SCEN_ROWS['probability']}:${last}${SCEN_ROWS['probability']}"

    # -- Scenarios ----------------------------------------------------------
    sc = wb.create_sheet("Scenarios")
    ccy = m.currency
    rows = ["name", "ebit", "ni", "eps", "exit_value", "horizon", "pv", "ret", "pw", "div_total", "div_pv"]
    if nc:
        rows.append("net_cash")

    def div_total(i: int) -> str:
        return "+".join(f"Inputs!$C${r}" for r in div_rows[i]) or "0"

    def div_pv(i: int, rate: str) -> str:
        terms = [f"Inputs!$C${r}/(1+{rate})^((Inputs!$B${r}-{inp('analysis_date')})/{DAYS_PER_YEAR})"
                 for r in div_rows[i]]
        return "+".join(terms) or "0"

    R = {k: i + 2 for i, k in enumerate(rows)}

    def shares(c: str) -> str:
        return f"IF(ISBLANK({sinp('shares_m', c)}),{inp('shares_m')},{sinp('shares_m', c)})"

    def tax(c: str) -> str:
        return f"IF(ISBLANK({sinp('tax_rate', c)}),{inp('tax_rate')},{sinp('tax_rate', c)})"

    def fin(c: str) -> str:
        """Net financial cost; interest income is left out when net cash is added to the value."""
        x = sinp("net_financial_cost_m", c)
        return f"IF({nc}>0,MAX({x},0),{x})" if nc else x

    def plus_cash(c: str) -> str:
        return f"+Scenarios!{c}${R['net_cash']}" if nc else ""

    def eps_from_ebit(c: str, ebit: str) -> str:
        return (f"(({ebit}-{sinp('amortization_m', c)}-{fin(c)})*(1-{tax(c)})"
                f"-{sinp('minority_interest_m', c)})/{shares(c)}")

    labels = {
        "name": "Scenario", "ebit": f"EBIT after amortization ({rc} m)", "ni": f"Net income to shareholders ({rc} m)",
        "eps": f"EPS ({rc})", "exit_value": f"Value per share at exit ({ccy})",
        "horizon": "Horizon (years, days / 365.25)", "pv": f"Present value per share ({ccy})",
        "ret": "Annual return from today's price", "pw": f"Probability x PV ({ccy})",
        "div_total": f"Dividends per share to exit, total ({ccy})",
        "div_pv": f"PV of dividends, each from its payment date ({ccy})",
        "net_cash": f"Net cash per share, added to the PV ({ccy})",
    }
    fmt = {"ebit": NUM, "ni": NUM, "eps": NUM2, "exit_value": NUM2, "horizon": "0.000",
           "pv": NUM2, "ret": PCT, "pw": NUM2, "div_total": NUM2, "div_pv": NUM2,
           "net_cash": NUM2}
    for k, r in R.items():
        sc.cell(r, 1, labels[k]).font = BOLD if k == "name" else Font()
    for i, c in enumerate(cols):
        given = m.scenarios[i].eps_input is not None
        f = {
            "name": f"=Inputs!{c}${SCEN_HEADER}",
            "ebit": ("n/a (EPS is an input)" if given else
                     f"={sinp('net_sales_m', c)}*{sinp('ebit_margin', c)}-{sinp('amortization_m', c)}"),
            "ni": ("n/a (EPS is an input)" if given else
                   f"=({c}{R['ebit']}-{fin(c)})*(1-{tax(c)})-{sinp('minority_interest_m', c)}"),
            "eps": f"={sinp('eps_input', c)}" if given else f"={c}{R['ni']}/{shares(c)}",
            "exit_value": (f"={c}{R['eps']}*{inp('eps_fx_rate')}*{sinp('exit_multiple', c)}"
                           f"+{sinp('extra_value_per_share', c)}"),
            "horizon": f"=({inp('exit_date')}-{inp('analysis_date')})/{DAYS_PER_YEAR}",
            "pv": f"={c}{R['exit_value']}/(1+{inp('required_return')})^{c}{R['horizon']}+{c}{R['div_pv']}"
                  + (f"+{c}{R['net_cash']}" if nc else ""),
            "ret": (f"=(({c}{R['exit_value']}+{c}{R['div_total']}" + (f"+{c}{R['net_cash']}" if nc else "") + ")"
                    f"/{inp('price')})^(1/{c}{R['horizon']})-1"),
            "pw": f"={sinp('probability', c)}*{c}{R['pv']}",
            "div_total": f"={div_total(i)}",
            "div_pv": f"={div_pv(i, inp('required_return'))}",
            "net_cash": f"={nc}*{inp('eps_fx_rate')}/{nc_shares}",
        }
        for k, r in R.items():
            cell = sc[f"{c}{r}"]
            cell.value = f[k]
            if k in fmt and isinstance(f[k], str) and f[k].startswith("="):
                cell.number_format = fmt[k]
    base = len(rows) + 3
    S = {"psum": base, "weighted": base + 1, "dp_raw": base + 2, "dp": base + 3}
    pv_range = f"${first}${R['pv']}:${last}${R['pv']}"
    summary = {
        "psum": ("Probability sum (must be 1)", f"=SUM({prob_range})", PCT),
        "weighted": (f"Weighted value ({ccy})", f"=SUMPRODUCT({prob_range},{pv_range})", NUM2),
        "dp_raw": (f"Weighted value x (1 - margin of safety) ({ccy})",
                   f"=B{base + 1}*(1-{inp('margin_of_safety')})", NUM2),
        "dp": (f"Decision price, rounded to step ({ccy})",
               f"=ROUND(B{base + 2}/{inp('rounding_step')},0)*{inp('rounding_step')}", NUM2),
    }
    for k, r in S.items():
        sc.cell(r, 1, summary[k][0]).font = BOLD
        c = sc.cell(r, 2, summary[k][1])
        c.number_format = summary[k][2]
    sc.column_dimensions["A"].width = 46

    # -- Sensitivities --------------------------------------------------------
    se = wb.create_sheet("Sensitivities")
    se["A1"], se["A1"].font = "Sensitivity", BOLD
    se["B1"], se["B1"].font = "Value", BOLD
    se["C1"], se["C1"].font = "Definition", BOLD
    bi = [s.name for s in m.scenarios].index(m.base_scenario)
    bc = cols[bi]
    W = f"Scenarios!$B${S['weighted']}"
    row = 2

    def put(label: str, formula: str, definition: str, nf: str) -> int:
        nonlocal row
        se.cell(row, 1, label)
        c = se.cell(row, 2, formula)
        c.number_format = nf
        se.cell(row, 3, definition)
        row += 1
        return row - 1

    im = inp("incremental_margin")
    cm = inp("current_ebit_margin")
    ref = f"IF(ISBLANK({cm}),{sinp('ebit_margin', bc)},{cm})"
    if m.incremental_margin is not None and not m.eps_is_input:
        put("Operating leverage", f"={im}/{ref}",
            "Incremental margin / current EBIT margin (base exit-year margin if current is blank)", "0.00")
        if m.current_ebit_margin is not None:
            put("Operating leverage at base exit margin", f"={im}/{sinp('ebit_margin', bc)}",
                "Incremental margin / base scenario exit-year EBIT margin", "0.00")
        for pct in (-0.10, 0.10):
            put(f"Gamma: operating leverage at {pct:+.0%} sales",
                f"={im}/(({ref}+{im}*{pct})/(1+{pct}))",
                "Incremental margin / EBIT margin after the sales change, from the same margin as above", "0.00")

    # Shocked scenario blocks: EPS and PV per scenario under each shock.
    def ebit_sales_up(c: str) -> str:
        if m.incremental_margin is None:
            return f"{sinp('net_sales_m', c)}*1.01*{sinp('ebit_margin', c)}"
        return f"({sinp('net_sales_m', c)}*{sinp('ebit_margin', c)}+{im}*{sinp('net_sales_m', c)}*0.01)"

    def ebit_margin_up(c: str) -> str:
        return f"{sinp('net_sales_m', c)}*({sinp('ebit_margin', c)}+0.01)"

    row += 1
    blocks = {}
    shocks = [] if m.eps_is_input else [("sales", "+1% sales", ebit_sales_up),
                                         ("margin", "+1 pt EBIT margin", ebit_margin_up)]
    for key, title, ebit_fn in shocks:
        se.cell(row, 1, f"Workings: {title}").font = BOLD
        for i, c in enumerate(cols):
            se.cell(row, 2 + i, f"=Inputs!{c}${SCEN_HEADER}")
        eps_r, pv_r = row + 1, row + 2
        se.cell(eps_r, 1, f"EPS ({ccy})")
        se.cell(pv_r, 1, f"PV ({ccy})")
        for i, c in enumerate(cols):
            col = get_column_letter(2 + i)
            se[f"{col}{eps_r}"] = f"={eps_from_ebit(c, ebit_fn(c))}"
            se[f"{col}{pv_r}"] = (f"=({col}{eps_r}*{inp('eps_fx_rate')}*{sinp('exit_multiple', c)}"
                                  f"+{sinp('extra_value_per_share', c)})"
                                  f"/(1+{inp('required_return')})^Scenarios!{c}${R['horizon']}"
                                  f"+Scenarios!{c}${R['div_pv']}{plus_cash(c)}")
        blocks[key] = (eps_r, pv_r)
        row += 4
    # r + 100 bp
    se.cell(row, 1, "Workings: required return +100 bp").font = BOLD
    rho_pv = row + 1
    se.cell(rho_pv, 1, f"PV ({ccy})")
    for i, c in enumerate(cols):
        col = get_column_letter(2 + i)
        se[f"{col}{rho_pv}"] = (f"=Scenarios!{c}${R['exit_value']}"
                                f"/(1+{inp('required_return')}+0.01)^Scenarios!{c}${R['horizon']}"
                                f"+{div_pv(i, inp('required_return') + '+0.01')}{plus_cash(c)}")
    row += 3
    # Vega probabilities
    vega_p = None
    if shifted_probabilities(m) is not None:
        se.cell(row, 1, "Workings: vega probabilities").font = BOLD
        vega_p = row + 1
        se.cell(vega_p, 1, "Shifted probability")
        for i, c in enumerate(cols):
            col = get_column_letter(2 + i)
            if i in (0, n - 1):
                se[f"{col}{vega_p}"] = f"={sinp('probability', c)}+{inp('vega_shift')}/2"
            else:
                se[f"{col}{vega_p}"] = f"={sinp('probability', c)}-{inp('vega_shift')}/{n - 2}"
        row += 3

    def wrange(r: int) -> str:
        return f"$B${r}:${get_column_letter(1 + n)}${r}"

    bcol = get_column_letter(2 + bi)
    if blocks:
        put("Delta: base EPS per +1% sales", f"={bcol}{blocks['sales'][0]}/Scenarios!{bc}${R['eps']}-1",
            "% change in base EPS for +1% sales", PCT)
        put("Delta: weighted value per +1% sales", f"=SUMPRODUCT({prob_range},{wrange(blocks['sales'][1])})/{W}-1",
            "% change in weighted value for +1% sales in every scenario", PCT)
        put("Delta: base EPS per +1 pt EBIT margin", f"={bcol}{blocks['margin'][0]}/Scenarios!{bc}${R['eps']}-1",
            "% change in base EPS for +1 pt EBIT margin", PCT)
        put("Delta: weighted value per +1 pt EBIT margin",
            f"=SUMPRODUCT({prob_range},{wrange(blocks['margin'][1])})/{W}-1",
            "% change in weighted value for +1 pt EBIT margin in every scenario", PCT)
    if vega_p is not None:
        put(f"Vega: weighted value, probabilities shifted to tails ({ccy})",
            f"=SUMPRODUCT({wrange(vega_p)},Scenarios!{pv_range})",
            "Weighted value with the vega shift moved from the middle scenario(s) to the tails, half each", NUM2)
    for name, r in vega_rows:
        put(f"Vega case {name}: weighted value ({ccy})",
            f"=SUMPRODUCT(Inputs!$B${r}:${last}${r},Scenarios!{pv_range})",
            f"Weighted value with the probabilities in Inputs row {r}", NUM2)
    put("Rho: weighted value per +100 bp required return", f"=SUMPRODUCT({prob_range},{wrange(rho_pv)})/{W}-1",
        "% change in weighted value for +100 bp required return", PCT)
    if m.net_debt_m is not None:
        fin = put(f"Rho (financing): EPS change per +100 bp ({rc})",
                  f"=-({inp('net_debt_m')}*{inp('floating_rate_share')}*0.01*(1-{inp('tax_rate')})/{inp('shares_m')})",
                  "Interest on floating-rate net debt: -(net debt x floating share x 1% x (1 - tax) / shares)", "0.000")
        put("Rho (financing): % of base EPS", f"=B{fin}/Scenarios!{bc}${R['eps']}",
            "Financing rho as % of base scenario EPS", PCT)
    put("Theta (stated input)", f"=IF(ISBLANK({inp('theta')}),\"not set\",{inp('theta')})",
        "Stated input: % change in weighted value per year the thesis takes longer", PCT)
    se.column_dimensions["A"].width = 52
    se.column_dimensions["C"].width = 70
    return wb


def export(m, path: Path) -> Path:
    """Write a P/E (ModelInput) or mine (MineInput) model workbook."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if getattr(m, "model", "pe") == "mine":
        from src.models import mine
        return mine.export(m, path)
    build_workbook(m).save(path)
    return path


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    for arg in args:
        src = Path(arg)
        print(export(load_any(src), src.parent / "model.xlsx"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
