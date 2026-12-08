# Nelly Group (NELLY)

Record `NELLY-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 29.60 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/NELLY/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | The price fell from SEK 134.0 (2026-01-30) to SEK 30.1 (2026-11-30), about 7.3 times R12 EPS of SEK 4.14 (which includes a tax credit); the price may be wrong if 2026 is a trough. (Written 2026-12-01, at SEK 30.10 and a 10% required return.) |
| 2 | conditional | Drivers are assortment fit, discounting and marketing cost; fashion relevance cannot be judged reliably from outside. |
| 3 | conditional | Gross margin about 55% and a rising own-brand share, but low switching costs in online fashion; customers found the assortment less relevant in 2026. |
| 4 | conditional | The CEO states the effects of the assortment work are not yet evident; both the CEO and the CFO are leaving (CEO by 2027-02-05). |
| 5 | pass | Net cash SEK 221m with unused credit facilities; lease liabilities SEK 286m. |
| 6 | pass | Base case EPS about SEK 3.6 in 2029 on SEK 1.38bn net revenue at a 10% operating margin. |
| 7 | pass | Each 1 point of operating margin is about SEK 14m of EBIT, about 10% of base EBIT; operating leverage on gross margin is high. |
| 8 | conditional | Q3 2026 operating cash flow was SEK -30.1m on seasonal stock build; R12 profit includes a tax credit from the deferred tax asset (SEK 80.4m). |
| 9 | stop (valuation) | Weighted value about SEK 27.14 and decision price SEK 23.00 after a 15% margin, against SEK 29.60. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: The record treats 2026 as an assortment and discounting problem that a better range can fix. The income statement points to costs. In 9M 2026 the gross margin rose to 54.9% (54.4%) and gross profit rose to SEK 495.6m (486.0m), yet operating profit fell to SEK 82.7m (118.6m). Administrative and other operating expenses grew to SEK 207.7m (175.6m) while net revenue grew 1.1%. Marketing and warehousing costs also rose. In Q3, net revenue growth of 10.3% still came with lower operating profit, SEK 42.4m (43.3m). Growth is therefore not yet turning into profit. The base case needs a 10% operating margin at exit, above the 9.2% earned in 9M 2026. Its anchor, the R12 margin of 10.2%, still includes Q4 2025, a quarter from before the 2026 decline. The CEO and the CFO, who would normally lead a cost reset, are both leaving. A new CEO may spend more before spending less. If the higher cost level is permanent, the base margin is too high, and the low multiple of R12 EPS reflects earnings that are still falling, not a trough. |
| 12 | pass | The Q4 report on 2027-02-04 and the new CEO's first statements. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 1.35 | pe 6.4x (capped, was 8x) | 15.25 |
| base | 45% | 3.57 | pe 6.4x (capped, was 10x) | 29.87 |
| bull | 20% | 5.49 | pe 6.4x (capped, was 12x) | 41.81 |

Exit multiples are capped at 6.4x, the lower of the current P/E and the median of the company's own history. The cap applied to: bear, base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 1200 | 1380 | 1550 |
| EBIT margin, exit year (decimal) | 0.0500 | 0.1000 | 0.1300 |
| Net financial cost, exit year (millions) | 10 | 10 | 8 |
| Cumulative dividends per share to exit (per share) | 0.0000 | 2.2000 | 3.3000 |
| Shares, exit year (scenario-specific) (millions) | 29.3000 | not set | 28 |

## Valuation

- Weighted value: SEK 27.14
- Net cash included in that value: SEK 7.56 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 23 (rounded to 0.50)
- The price used (SEK 29.60) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 30%.
  - uncertainty: High; 9M 2026 operating margin 9.2% against 13.3%.
  - irreversibility: Low; net cash and no bank debt.
  - information asymmetry: Moderate; assortment performance is visible only with a lag.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.45 | x | Operating leverage: incremental margin 25.0% / current EBIT margin 10.2% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2.50 | x | Operating leverage at the base exit-year margin: incremental margin 25.0% / 10.0% |
| gamma | net_sales | 2.92 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 2.17 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.70% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.96% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 10.78% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 7.84% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 27.01 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 27.14) |
| rho | required_return | -1.33% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | 0.06 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt -221m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | 1.73% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_revenue_r12, Oct 2025-Sep 2026: 1273.10 SEK millions [NELLY-Q3-2026 p10]
- operating_profit_r12, Oct 2025-Sep 2026: 130.50 SEK millions [NELLY-Q3-2026 p10]
- eps_r12, Oct 2025-Sep 2026: 4.14 SEK units [NELLY-Q3-2026 p10]
- profit_before_tax_r12, Oct 2025-Sep 2026: 120.40 SEK millions [NELLY-Q3-2026 p10]
- shares_outstanding_m, 2026-09-30: 29.30 millions [NELLY-Q3-2026 p10]
- cash_and_equivalents, 2026-09-30: 221.40 SEK millions [NELLY-Q3-2026 p2]
- deferred_tax_asset, 2026-09-30: 80.40 SEK millions [NELLY-Q3-2026 p11]
- FACT: The price is SEK 29.6 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: The share fell about 40% on the Q1 2026 report day (2026-04-28). [WEB-PLACERA-NELLY-Q1-2026]
- FACT: Q3 2026 net revenue grew 10.3% to SEK 313.1m; the gross margin fell to 56.5% (56.8%) mainly from more promotions. [NELLY-Q3-2026 p2]
- FACT: The CEO will step down by 5 February 2027 at the latest and the CFO is leaving after a six-month notice period. [NELLY-Q3-2026 p2]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [NELLY-RUN-2026-12-01]
- INFERENCE: Net cash of SEK 7.56 a share is added to each scenario's present value: cash 221.4m less debt 0.0m and cash owed to others 0.0m (SEK, 2026-09-30). [NELLY-Q3-2026]
- INFERENCE: No exit P/E above 6.4 is used. The current P/E is 7.1, and the median of its own history is 6.4. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Who the new CEO will be and whether the strategy changes. How to find out: Company press releases; Q4 report on 2027-02-04.
- How long the deferred tax asset keeps reported tax low. How to find out: Annual report 2025, Note 4 and tax loss carry-forwards.
- Whether a dividend will be proposed for 2026. How to find out: Q4 report on 2027-02-04.

## Monitoring (Step 12)

The Q4 report on 2027-02-04 shows the full-year margin, any dividend proposal and the CEO succession.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Gross margin | Gross margin at or above the prior year with less discounting | Gross margin falls on heavier promotions | open |
| Net revenue | Growth continues after Q3 2026 (+10.3%) | Net revenue falls again year on year | open |
| Leadership | New CEO keeps cost discipline and assortment work | New strategy with higher costs | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Operating margin | `operating_income / revenues` | >= 9.50 % | below 7 | r12 | open | Base case 10%; R12 operating margin 10.2% at Q3 2026. |

Triggers:

- report, 2027-02-04
- rerun, 2027-02-04
- price_below, SEK 23

## Decision for the owner

Step 9 stopped: decision price SEK 23.00 against SEK 29.60 on 2026-12-04. Decide whether Nelly Group is on the watchlist with a price trigger at SEK 23.00 and a rerun after the report on 2027-02-04.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Nelly Group, close 2026-12-04 (snapshot 2026-12-08)
- NELLY-RUN-2026-12-01 (other): Nelly pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/NELLY/model_inputs.yaml
- NELLY-YE2025 (company_pdf): Nelly Group AB (publ) Year-end report 2025 <https://storage.mfn.se/4e891e44-d495-4d9a-8809-c3409b3d6556/nelly-group-q4-2025-eng-final.pdf>
- NELLY-Q3-2026 (company_pdf): Nelly Group AB (publ) Interim report for the third quarter of 2026 <https://storage.mfn.se/e4f68dd5-715c-4de6-b785-ee5baf7dfa95/nelly-group-q3-2026-eng-final.pdf>
- WEB-PLACERA-NELLY-Q1-2026 (web): Placera, Nelly rasar 40% på rapport (2026-04-28) <https://www.placera.se/nyheter/nelly-rasar-40-pa-rapport-inte-relevant-nog-for-kunderna-2026-04-28>
- RERUN-2026-12-08 (other): Nelly Group rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
