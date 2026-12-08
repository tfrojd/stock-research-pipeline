# Duni (DUNI)

Record `DUNI-2026-11-03` (schema 0.5.0). Analysis date 2026-11-03, data cutoff 2026-11-03.
Price used: SEK 67.60 on 2026-11-03. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `db72ce918d`, workbook `companies/DUNI/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | A 10% return needs an operating margin near 8.2% by 2031. |
| 2 | pass | Big surprises come from branded mix, freight and financial leverage. |
| 3 | conditional | Dining has a real position, but pricing power looks weaker. |
| 4 | conditional | Mostly candid, with one conflict over Q3 packaging profit. |
| 5 | conditional | Net debt is 3.9x operating EBITDA, and the covenant level is unknown. |
| 6 | pass | Base case EPS reaches SEK 6.85 in 2029. |
| 7 | conditional | A 5% sales miss could cut pre-tax profit by about 64%. |
| 8 | conditional | Inventory and receivables rose faster than sales. |
| 9 | stop (valuation) | No margin of safety at the current price. |
| 10 | pass | The bear case is credible, and so is a transient-cost recovery. |
| 12 | pass | The next test is the Q4 report on February 5, 2027. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 2.44 | pe 12x | 27.19 |
| base | 45% | 6.85 | pe 12x | 72.98 |
| bull | 20% | 10.07 | pe 14x | 122.25 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 7500 | 8150 | 8600 |
| EBIT margin, exit year (decimal) | 0.0537 | 0.0820 | 0.1000 |
| Net financial cost, exit year (millions) | 155 | 120 | 100 |
| Cumulative dividends per share to exit (per share) | 3.5000 | 6.5000 | 8 |
| Amortization deducted from EBIT, exit year (millions) | 73 | 73 | 73 |
| Minority share of profit, exit year (millions) | 15 | 30 | 35 |

## Valuation

- Weighted value: SEK 66.81
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 50 (rounded to 1)
- The price used (SEK 67.60) is above the decision price.
- Margin of safety rationale: One 25% margin on final value: high inference risk, financial leverage, possible dilution and a controlling owner who knows more than outsiders.
  - uncertainty: high inference risk
  - irreversibility: financial leverage, possible dilution
  - information asymmetry: controlling owner knows more than outsiders

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.54% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at a constant EBIT margin |
| delta | net_sales | 1.48% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at a constant EBIT margin |
| delta | ebit_margin | 18.75% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 19.10% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 66.98 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 66.81) |
| rho | required_return | -1.82% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.46 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 2900m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -6.67% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- INFERENCE: Bear case: the doc's stated 5.5% operating margin and its table EBIT of SEK 330m disagree (5.5% x 7,500 less SEK 73m amortization is 339.5). The model uses the table EBIT 330 (a 5.37% margin before amortization), from which the doc's EPS 2.43 and PV 27 are computed. [DUNI-RUN]

## Unknowns

- Ex-dividend date of the SEK 2.50 November 2026 instalment (modelled as paid 2026-11-15). How to find out: Check Duni's AGM/dividend announcement before relying on it.
- Dividend timing after November 2026 (modelled as equal May 2027 and May 2028 payments). How to find out: Company dividend policy and AGM notices.

## Monitoring (Step 12)

The Q4 report on February 5, 2027 is the next hard test of whether damage is temporary. Review any disappointment against the model, not headline EPS. If a result cannot be explained, the pipeline's default is to reduce exposure or stay away until it can.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Inventory | Near or below SEK 1,400m at year-end | Still around SEK 1,500m or higher | open |
| Cash flow | Strong Q4 operating cash flow, well above Q4 net income | Working capital does not reverse | open |
| Net debt | Falls despite the SEK 117.5m dividend payment | Rises again | open |
| Covenant | Headroom disclosed and comfortable | Waiver, amendment or silence after being asked | open |
| Gross margin | Operating gross margin back above 25% | Stuck near 23% after logistics costs fade | open |
| Group margin | Moves toward or above last year's 8.2% in Q4 | Clearly below 7% in the seasonally strong quarter | open |
| German branded volume | Stabilizes without higher rebates | Falls further as private label grows | open |
| Dividend | Payout reflects debt priorities and cash generation | Dividend maintained by adding debt | open |
| Food Packaging | Margin improves without revaluation gains | Profit depends on inventory effects | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| operating gross margin | `gross_income / revenues` | > 25 % | below 23 | quarter | open | Step 12: 'Operating gross margin back above 25%' / 'Stuck near 23%'. Duni's operating gross margin may differ from Börsdata gross income / revenues; check the definition before scoring. |

Triggers:

- report, 2027-02-05
- price_below, SEK 50

## Decision for the owner

Step 9 stopped: model decision price SEK 50 vs SEK 67.6 at the run. Decide whether Duni stays on the watchlist for the Q4 report on 2027-02-05.

## Sources

- DUNI-RUN (other): DUNI manual 12-step run doc (Claude Docs), run 2026-11-03; verbatim extract in docs/manual-runs/DUNI.md <https://claude.ai/artifact/Gnn5yGbJiU5FRZcv3WcMaH>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
