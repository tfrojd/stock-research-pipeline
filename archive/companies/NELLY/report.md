# Nelly Group (NELLY)

Record `NELLY-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 30.10 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `2988036552`, workbook `companies/NELLY/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | The price fell from SEK 134.0 (2026-01-30) to SEK 30.1 (2026-11-30), about 7.3 times R12 EPS of SEK 4.14 (which includes a tax credit); the price may be wrong if 2026 is a trough. |
| 2 | conditional | Drivers are assortment fit, discounting and marketing cost; fashion relevance cannot be judged reliably from outside. |
| 3 | conditional | Gross margin about 55% and a rising own-brand share, but low switching costs in online fashion; customers found the assortment less relevant in 2026. |
| 4 | conditional | The CEO states the effects of the assortment work are not yet evident; both the CEO and the CFO are leaving (CEO by 2027-02-05). |
| 5 | pass | Net cash SEK 221m with unused credit facilities; lease liabilities SEK 286m. |
| 6 | pass | Base case EPS about SEK 3.6 in 2029 on SEK 1.38bn net revenue at a 10% operating margin. |
| 7 | pass | Each 1 point of operating margin is about SEK 14m of EBIT, about 10% of base EBIT; operating leverage on gross margin is high. |
| 8 | conditional | Q3 2026 operating cash flow was SEK -30.1m on seasonal stock build; R12 profit includes a tax credit from the deferred tax asset (SEK 80.4m). |
| 9 | stop (valuation) | Weighted value about SEK 28.6 and decision price SEK 20.0 after a 30% margin, against SEK 30.1. |
| 10 | pass | Red team complete (separate call, fresh context): The record treats 2026 as an assortment and discounting problem that a better range can fix. The income statement points to costs. In 9M 2026 the gross margin rose to 54.9% (54.4%) and gross profit rose to SEK 495.6m (486.0m), yet operating profit fell to SEK 82.7m (118.6m). Administrative and other operating expenses grew to SEK 207.7m (175.6m) while net revenue grew 1.1%. Marketing and warehousing costs also rose. In Q3, net revenue growth of 10.3% still came with lower operating profit, SEK 42.4m (43.3m). Growth is therefore not yet turning into profit. The base case needs a 10% operating margin at exit, above the 9.2% earned in 9M 2026. Its anchor, the R12 margin of 10.2%, still includes Q4 2025, a quarter from before the 2026 decline. The CEO and the CFO, who would normally lead a cost reset, are both leaving. A new CEO may spend more before spending less. If the higher cost level is permanent, the base margin is too high, and the low multiple of R12 EPS reflects earnings that are still falling, not a trough. |
| 12 | pass | The Q4 report on 2027-02-04 and the new CEO's first statements. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 1.35 | pe 8x | 8.89 |
| base | 45% | 3.57 | pe 10x | 31.24 |
| bull | 20% | 5.49 | pe 12x | 56.99 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 1200 | 1380 | 1550 |
| EBIT margin, exit year (decimal) | 0.0500 | 0.1000 | 0.1300 |
| Net financial cost, exit year (millions) | 10 | 10 | 8 |
| Cumulative dividends per share to exit (per share) | 0.0000 | 2.2000 | 3.3000 |
| Shares, exit year (scenario-specific) (millions) | 29.3000 | not set | 28 |

## Valuation

- Weighted value: SEK 28.57
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 20 (rounded to 0.50)
- The price used (SEK 30.10) is above the decision price.
- Margin of safety rationale: One 30% margin on final value: management turnover, fashion risk and a short record at the current margin level. Net cash limits irreversible loss.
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
| delta | net_sales | 2.65% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 10.78% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 10.61% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 28.74 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 28.57) |
| rho | required_return | -1.82% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 30.1 at the 2026-11-30 close, against SEK 134.0 at the 2026-01-30 close. [BORSDATA-PRICE]
- FACT: The share fell about 40% on the Q1 2026 report day (2026-04-28). [WEB-PLACERA-NELLY-Q1-2026]
- FACT: Q3 2026 net revenue grew 10.3% to SEK 313.1m; the gross margin fell to 56.5% (56.8%) mainly from more promotions. [NELLY-Q3-2026 p2]
- FACT: The CEO will step down by 5 February 2027 at the latest and the CFO is leaving after a six-month notice period. [NELLY-Q3-2026 p2]
- ASSUMPTION: The P/E method does not add the net cash of about SEK 7.5 a share on top of the exit value; the scenarios assume it is used for buybacks and dividends. [NELLY-RUN-2026-12-01]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [NELLY-RUN-2026-12-01]

## Unknowns

- Who the new CEO will be and whether the strategy changes. How to find out: Company press releases; Q4 report on 2027-02-04.
- How long the deferred tax asset keeps reported tax low. How to find out: Annual report 2025, Note 4 and tax loss carry-forwards.
- Whether a dividend will be proposed for 2026. How to find out: Q4 report on 2027-02-04.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The record treats 2026 as an assortment and discounting problem that a better range can fix. The income statement points to costs. In 9M 2026 the gross margin rose to 54.9% (54.4%) and gross profit rose to SEK 495.6m (486.0m), yet operating profit fell to SEK 82.7m (118.6m). Administrative and other operating expenses grew to SEK 207.7m (175.6m) while net revenue grew 1.1%. Marketing and warehousing costs also rose. In Q3, net revenue growth of 10.3% still came with lower operating profit, SEK 42.4m (43.3m). Growth is therefore not yet turning into profit. The base case needs a 10% operating margin at exit, above the 9.2% earned in 9M 2026. Its anchor, the R12 margin of 10.2%, still includes Q4 2025, a quarter from before the 2026 decline. The CEO and the CFO, who would normally lead a cost reset, are both leaving. A new CEO may spend more before spending less. If the higher cost level is permanent, the base margin is too high, and the low multiple of R12 EPS reflects earnings that are still falling, not a trough.

Challenges:

- FACT: The record misses the largest cost driver. Administrative and other operating expenses rose to SEK 207.7m (175.6m) in 9M 2026, a larger increase than in marketing (SEK 96.5m against 87.5m) or warehousing and distribution (SEK 108.7m against 104.3m). Gross profit rose over the same period. Step 2 names assortment fit, discounting and marketing cost as the drivers, and neither the risks nor the checks track administrative cost. [NELLY-Q3-2026 p10]
- INFERENCE: The 10% base margin is called close to the R12 level, but R12 flatters the current run rate. The 9M 2026 margin was 9.2% (13.3%), and R12 reaches 10.2% only because it still includes Q4 2025. That quarter drops out at the next report. Unless Q4 2026 matches it, R12 will fall and the base case will need a recovery, not stability. The base margin input should move down or be supported by a cost argument. [NELLY-Q3-2026 p10]
- INFERENCE: The sales sensitivities assume an incremental margin of 25.0%, with no source shown. The latest quarter contradicts it: net revenue rose to SEK 313.1m (283.7m) while operating profit fell to SEK 42.4m (43.3m). One quarter does not settle the long-run figure, but the stated benefit of extra sales looks too high until cost growth slows. [NELLY-Q3-2026, NELLY-RUN-2026-12-01 p10]
- INFERENCE: The bear case looks too harsh on cash and contradicts the record's own claim. The record says net cash of about SEK 7.5 a share is left out of the exit value because the scenarios use it for repurchases and dividends. The bear case has zero dividends and an unchanged 29.3m shares, so the cash is neither paid out nor counted. The resulting bear value is only slightly above net cash, although the scenario is still profitable. Either the cash is consumed, which needs a stated reason, or the bear value should move up. [NELLY-RUN-2026-12-01]
- INFERENCE: Counting all SEK 221.4m as surplus cash would also be wrong. Cash flow from operating activities was SEK -30.1m in Q3 and SEK 42.3m (72.3m) in 9M 2026. Inventories rose to SEK 248.7m (227.8m) while trade payables fell to SEK 107.2m (137.8m). Part of the cash may be needed for seasonal stock. The record gives no estimate of minimum operating cash, so the distributable amount is UNKNOWN and the comfort drawn from net cash in the margin of safety is only partly supported. [NELLY-Q3-2026]
- INFERENCE: The tax unknown is framed wrongly. It asks how long the deferred tax asset keeps reported tax low, but Q3 2026 already shows a tax charge of SEK 10.1m on profit before tax of SEK 40.7m. R12 EPS of SEK 4.14 includes a net tax credit of SEK 3.9m, so the multiple of about 7.3 in step 1 understates the price paid for normally taxed earnings. The open question is cash tax: the SEK 80.4m asset may still shield cash, and the record shows no separate value for that. [NELLY-Q3-2026 p10]
- FACT: The claim that the Q3 gross margin fell mainly from more promotions cites page 2. That page gives the margin of 56.5% (56.8%) but no cause. The explanation may be elsewhere in the report, but the citation does not support it as a FACT. The claim also omits that the 9M gross margin rose to 54.9% (54.4%), which weakens the view that discounting drove the 2026 profit decline. [NELLY-Q3-2026 p2]
- UNKNOWN: Key evidence on the assortment cannot be checked from the input. The statements that customers found the range less relevant, and that the CEO sees no evident effect yet from the assortment work, are not on the supplied pages, and the web source has no saved text. Own-brand share, returns, active customers and order data are also missing. Both the bear case and the bull case depend on this evidence. [WEB-PLACERA-NELLY-Q1-2026]

- Weakest assumption: The base case assumes a 10% operating margin in the exit year, with growth of about 3% a year and through a change of both CEO and CFO. The record's own sensitivity shows that one point of operating margin moves weighted value by about 10%, far more than 1% of sales does. The support is an R12 margin of 10.2% that still includes Q4 2025, while 9M 2026 was 9.2%. Administrative costs are growing much faster than net revenue, and the record does not say whether that increase is temporary, an investment or permanent. The margin cannot be judged without that split. How to test it: Split administrative and other operating expenses into staff, technology, one-off and other items using the notes and the Q4 report on 2027-02-04. Then compare Q4 2026 operating profit and cost growth with Q4 2025. If costs again grow faster than gross profit, the base margin should move down. If cost growth falls below gross profit growth, the 10% level gains support.
- Scenario probabilities: no change suggested. The faults are in the scenario inputs more than in the weights. A bear weight of 0.35 against a bull weight of 0.2 already leans to the downside, which fits falling profit and two executive departures. Q3 growth of 10.3% and a 9M gross margin above the prior year argue against adding more bear weight now. The recorded vega also shows that moving weight from the base case to the tails barely changes weighted value. The inputs err in both directions: the base margin looks too high, while the bear case leaves out cash without explaining where it goes. Those should be corrected first. The weights should be reviewed after the Q4 report, when R12 no longer includes Q4 2025.

What would end the thesis:

- The R12 operating margin falls below 7.0%, the record's own contradiction level, without identified one-off costs that explain the drop. Where to see it: Condensed consolidated income statement, R12 or full-year column, in the Q4 report on 2027-02-04 and later interim reports.
- Net revenue grows but operating profit falls year on year again in Q4 2026, with administrative and other operating expenses growing faster than gross profit. This would show that the problem is the cost base and that sales growth does not fix it. Where to see it: Income statement in the Q4 report on 2027-02-04: gross profit, administrative and other operating expenses, and operating profit.
- Net revenue falls year on year while the gross margin also declines, showing that heavier discounting no longer supports demand. Where to see it: Financial highlights and the CEO comment in the Q4 report on 2027-02-04 and the next interim report.
- The new CEO sets out a plan with higher operating costs or a lower margin ambition than the 10% in the base case. Where to see it: Company press releases on the CEO appointment and the new CEO's first report comments.
- Year-end cash is well below the SEK 253.8m reported at 31/12/2025, and repurchases or dividends do not explain the gap. This would show that the net cash cushion is being consumed by operations or stock. Where to see it: Cash flow statement and statement of financial position in the Q4 report on 2027-02-04, including inventories and trade payables.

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
- price_below, SEK 20

## Decision for the owner

Step 9 stopped: decision price SEK 20.0 against SEK 30.1 on 2026-11-30. Decide whether Nelly goes on the watchlist with a price trigger at SEK 20.0 and a rerun after the Q4 report on 2027-02-04.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Nelly Group, close 2026-11-30 (snapshot 2026-12-01)
- NELLY-RUN-2026-12-01 (other): Nelly pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/NELLY/model_inputs.yaml
- NELLY-YE2025 (company_pdf): Nelly Group AB (publ) Year-end report 2025 <https://storage.mfn.se/4e891e44-d495-4d9a-8809-c3409b3d6556/nelly-group-q4-2025-eng-final.pdf>
- NELLY-Q3-2026 (company_pdf): Nelly Group AB (publ) Interim report for the third quarter of 2026 <https://storage.mfn.se/e4f68dd5-715c-4de6-b785-ee5baf7dfa95/nelly-group-q3-2026-eng-final.pdf>
- WEB-PLACERA-NELLY-Q1-2026 (web): Placera, Nelly rasar 40% på rapport (2026-04-28) <https://www.placera.se/nyheter/nelly-rasar-40-pa-rapport-inte-relevant-nog-for-kunderna-2026-04-28>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
