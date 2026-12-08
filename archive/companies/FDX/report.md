# flatexDEGIRO (FDX)

Record `FDX-2026-11-03` (schema 0.5.0). Analysis date 2026-11-03, data cutoff 2026-11-03.
Price used: EUR 24.04 on 2026-11-03. Report currency EUR, price currency EUR.
Model: `src.models.scenario`, commit `db72ce918d`, workbook `companies/FDX/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | The share is 44% below its high, but a 10% return still needs 8% annual EPS growth. |
| 2 | pass | Profit depends on activity, rates and customer growth. |
| 3 | conditional | Scale and profitability are strong, but the moat is contested. |
| 4 | conditional | Strong delivery, with recurring compliance fines. |
| 5 | pass | Capital ratios are well above requirements. |
| 6 | pass | Base case EPS reaches about EUR 2.54 in 2029. |
| 7 | conditional | Rates are the largest visible exposure. |
| 8 | conditional | Bank accounts need special care, and the stated margin needs explaining. |
| 9 | stop (valuation) | No margin of safety at the current price. |
| 10 | pass | Record profits may be near a cyclical high. |
| 12 | pass | The next test is new mid-term targets on February 24, 2027. |

## Scenarios

| Scenario | Probability | EPS (EUR) | Exit | Value per share, PV (EUR) |
| --- | --- | --- | --- | --- |
| bear | 30% | 1.57 | pe 9x | 12.01 |
| base | 50% | 2.54 | pe 12x | 25.54 |
| bull | 20% | 3.77 | pe 15x | 46.90 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 600 | 760 | 1000 |
| EBIT margin, exit year (decimal) | 0.3800 | 0.4700 | 0.5200 |
| Net financial cost, exit year (millions) | 0.0000 | 0.0000 | 0.0000 |
| Cumulative dividends per share to exit (per share) | 0.5500 | 0.8500 | 1 |
| Shares, exit year (scenario-specific) (millions) | 103 | 100 | 98 |

## Valuation

- Weighted value: EUR 25.76
- Required return: 10.0%
- Margin of safety: 20%
- Decision price: EUR 20.60 (rounded to 0.10)
- The price used (EUR 24.04) is above the decision price.
- Margin of safety rationale: One 20% margin on final value. Strong capital and diversified customers reduce ruin risk, but cyclical earnings and rate exposure argue against a smaller margin.
  - uncertainty: cyclical earnings and rate exposure

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.00% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at a constant EBIT margin |
| delta | net_sales | 0.97% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at a constant EBIT margin |
| delta | ebit_margin | 2.13% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 2.06% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 26.15 | EUR | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 25.76) |
| vega | scenario_probabilities | 28.18 | EUR | Weighted value, vega case 'tilt_up': probabilities bear/base/bull = 20%/55%/25% |
| vega | scenario_probabilities | 23.33 | EUR | Weighted value, vega case 'tilt_down': probabilities bear/base/bull = 40%/45%/15% |
| rho | required_return | -1.91% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- ASSUMPTION: Net income is modelled as 71% of operating profit (29% tax, no financial cost), as the doc states it matches the nine-month relationship. [FDX-RUN]

## Unknowns

- Dividend timing (totals only; modelled as equal May 2027 and May 2028 payments). How to find out: Company dividend policy and AGM notices.

## Monitoring (Step 12)

The next major test is the full-year report and new mid-term targets on February 24, 2027. During a market shock, re-underwrite quickly. The method warns that stock pickers can react too late to violent moves, and this business has several exposures to the same shock.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Customer growth | About 100,000 net additions in Q4 | Clear miss against the 10% target | open |
| Acquisition economics | CAC stabilizes as new accounts improve | Costs rise while additions fall | open |
| Commission per trade | Stabilizes near EUR 4.42 or above | Keeps declining without higher volume | open |
| Interest income | Disclosed rate sensitivity is manageable | Margins fall as cash offers rise | open |
| Assets | Inflows and reinvestment stay strong | Inflows weaken in a soft market | open |
| Retirement accounts | Fast uptake with sound economics | Slow take-up or heavy subsidy | open |
| Capital return | BaFin approves, and buyback proceeds at attractive prices | Approval is delayed or scaled back | open |
| Compliance | No new material fines | More breaches, especially in core controls | open |
| Margin reporting | Clear bridge between 47% and 54% | No explanation | open |

Triggers:

- report, 2027-02-24
- price_below, EUR 20.60

## Decision for the owner

Step 9 stopped: model decision price EUR 20.6 vs EUR 24.04 at the run. Decide whether flatexDEGIRO stays on the watchlist for the mid-term targets on 2027-02-24.

## Sources

- FDX-RUN (other): FDX manual 12-step run doc (Claude Docs), run 2026-11-03; verbatim extract in docs/manual-runs/FDX.md <https://claude.ai/artifact/2zeFQY5QyUetvca7XjiUJM>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
