# Careium (CARE)

Record `CARE-2026-11-04` (schema 0.5.0). Analysis date 2026-11-04, data cutoff 2026-11-04.
Price used: SEK 28.10 on 2026-11-03. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `db72ce918d`, workbook `companies/CARE/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | From the CLAUDE.md record draft; finding not transcribed. |
| 2 | pass | From the CLAUDE.md record draft; finding not transcribed. |
| 3 | not_run | not transcribed |
| 4 | not_run | not transcribed |
| 5 | conditional | From the CLAUDE.md record draft; finding not transcribed. |
| 6 | not_run | not transcribed |
| 7 | not_run | not transcribed |
| 8 | not_run | not transcribed |
| 9 | stop (valuation) | From the CLAUDE.md record draft: no margin of safety at the run price. |
| 10 | not_run | not transcribed |
| 12 | not_run | not transcribed |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 1.32 | pe 12x | 12.93 |
| base | 50% | 3.19 | pe 13x | 35.17 |
| bull | 20% | 4.67 | pe 15x | 59.16 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 980 | 1170 | 1300 |
| EBIT margin, exit year (decimal) | 0.0550 | 0.0950 | 0.1200 |
| Net financial cost, exit year (millions) | 12 | 10 | 8 |
| Cumulative dividends per share to exit (per share) | 0.0000 | 1.5000 | 2.3000 |

## Valuation

- Weighted value: SEK 33.30
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 25 (rounded to 0.10)
- The price used (SEK 28.10) is above the decision price.
- Margin of safety rationale: 25% margin of safety, as in the run doc and the CLAUDE.md record draft; the doc's full rationale is not transcribed.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 4.62 | x | Operating leverage: incremental margin 30.0% / current EBIT margin 6.5% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 3.16 | x | Operating leverage at the base exit-year margin: incremental margin 30.0% / 9.5% |
| gamma | net_sales | 7.71 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 3.47 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 3.47% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 3.48% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 11.57% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 11.61% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 33.38 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 33.30) |
| vega | scenario_probabilities | 36.72 | SEK | Weighted value, vega case 'tilt_up': probabilities bear/base/bull = 20%/55%/25% |
| vega | scenario_probabilities | 29.87 | SEK | Weighted value, vega case 'tilt_down': probabilities bear/base/bull = 40%/45%/15% |
| rho | required_return | -1.90% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.06 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 190m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -1.88% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- ASSUMPTION: Dividend schedule (equal May 2027 and May 2028 payments) is an assumption; the doc gives totals only. [CARE-RUN]

## Unknowns

- Step results other than 1, 2, 5 and 9. How to find out: Transcribe the run doc's step-result table.

## Monitoring (Step 12)

The February 11, 2027 report is the next test. It matters because Q4 2025 was a very weak comparison, so strong growth alone will prove little. Also watch reliability incidents. In this business, trust and service continuity are part of the moat.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Connections | Growth stays near or above 8% | Growth slows without better pricing | open |
| Recurring services | Company separates recurring revenue from project revenue | Growth depends on installations | open |
| UK sales | Holds up after the A2D deadline | Product and project sales fall sharply | open |
| Gross margin | Stays near or above 44–45% | Falls back toward 42–43% | open |
| Operating costs | Scale improves while the platform investment continues | Margin depends on delayed spending | open |
| Cash flow | FCF improves without help from lease receivables | EBITDA rises but cash lags | open |
| Debt | Net debt falls below SEK 170m | Rises without contract-driven reasons | open |
| Contracts | Major wins or renewals are disclosed | Large tender losses | open |
| Dividend | Policy reflects cash generation | Dividend is paid while debt rises | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| gross margin | `gross_income / revenues` | >= 44 % | below 43 | quarter | open | Step 12: 'near or above 44-45%' / 'falls back toward 42-43%'; 43 is the upper end of the stated contradiction range, as in the CLAUDE.md draft |
| net debt | `net_debt` | < 170 SEK m | - | quarter | open | Step 12: 'Net debt falls below SEK 170m'; no numeric contradiction threshold stated |

Triggers:

- report, 2027-02-11
- rerun, 2027-02-11
- price_below, SEK 25

## Decision for the owner

Step 9 stopped: model decision price SEK 25.0 vs SEK 28.1 at the run. The rerun is scheduled for the report on 2027-02-11.

## Sources

- CARE-RUN (other): Careium manual 12-step run doc (Claude Docs), analysis 2026-11-04; model sections transcribed in companies/CARE/model_inputs.yaml <https://claude.ai/artifact/TAenT7wQ1iVG8NocRD2h3x>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
