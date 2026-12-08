# Nordrest (NREST)

Record `NREST-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 261 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `2988036552`, workbook `companies/NREST/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 261 the price is about 15 times trailing earnings; the triage implied growth is 0.0264, below organic growth of 14% in Q3 2026. |
| 2 | conditional | Drivers are contract wins and losses, unit openings and food costs; defence catering is the largest single customer group and its volumes vary by quarter. |
| 3 | conditional | Asset-light, high return on capital (79.4% R12) and net cash, but contract catering is tendered and low-margin. |
| 4 | pass | Reporting by customer group, explains the defence volume swings, dividend policy followed. |
| 5 | conditional | Net cash, but defence was 304.6 of 723.3 MSEK of Q2 2026 net sales; one contract change moves results materially. |
| 6 | pass | Base case EPS about SEK 21 in 2029 on SEK 3.6bn net sales at a 9.5% EBIT margin. |
| 7 | pass | Operating leverage about 2.1x at the current margin; 1 pt of margin moves base EPS about 10%. |
| 8 | pass | Operating cash generation 62.2% of EBITDA (R12) at Q2 2026; working capital is negative; no adjusted metrics beyond EBITA. |
| 9 | stop (valuation) | Weighted value about SEK 244 and decision price SEK 171 after a 30% margin, against SEK 261. |
| 10 | pass | Red team complete (separate call, fresh context): Operating growth is barely reaching earnings per share, and the valuation assumes it will. In Q2 2026 net sales rose 16.2% with the EBIT margin flat at 9.5%, yet EPS before dilution was 3.73 against 3.71. For January-June, sales rose 22.8% and EPS went only from 6.61 to 6.89. Something between EBIT and EPS is absorbing the growth, and the record does not mention it. The base case turns EBIT into EPS with zero net financial cost and no visible line for minority interests, so EPS of 20.89 probably overstates what reaches the parent's owners. Earnings quality is also weaker than the record suggests. FY2025 profit leaned on one quarter: Q4 2025 had a 13.3% EBIT margin while defence sales rose 114.1%. The company says order timing varies and that municipalities and regions are building emergency stocks, demand that may fade once stocks are full. The January-June 2026 EBIT margin slipped to 8.9% from 9.1%, and R12 cash generation fell to 62.2% from 100.2%. If Q4 2025 was a peak, the base case pairs a margin above FY2024's 8.4% with an EPS conversion that recent reports do not show. |
| 12 | pass | The year-end report on 2027-02-24 shows Q4 growth, the defence trend and the dividend proposal. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 12.64 | pe 11x | 125.94 |
| base | 50% | 20.89 | pe 14x | 257.98 |
| bull | 20% | 27.70 | pe 16x | 384.27 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 2800 | 3600 | 4300 |
| EBIT margin, exit year (decimal) | 0.0750 | 0.0950 | 0.1050 |
| Net financial cost, exit year (millions) | 3 | 0.0000 | -2 |
| Cumulative dividends per share to exit (per share) | 13 | 20 | 23 |

## Valuation

- Weighted value: SEK 243.63
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 171 (rounded to 1)
- The price used (SEK 261) is above the decision price.
- Margin of safety rationale: One 30% margin on final value. Net cash keeps ruin risk low, but revenue depends on tendered contracts with a large defence share, and the public history is only four fiscal years.
  - uncertainty: Moderate; organic growth slowed from 21.9% to 14.0% between Q3 2025 and Q3 2026.
  - irreversibility: Moderate; losing a large contract removes revenue for years.
  - information asymmetry: Moderate; contract terms and renewal dates are not disclosed.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.11 | x | Operating leverage: incremental margin 20.0% / current EBIT margin 9.5% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2.11 | x | Operating leverage at the base exit-year margin: incremental margin 20.0% / 9.5% |
| gamma | net_sales | 2.40 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.91 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.11% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.98% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 10.53% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 9.91% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 243.34 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 243.63) |
| rho | required_return | -1.80% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales, FY2025 (restated): 2575561 SEK thousands [NREST-Q2-2026 p2]
- net_sales, Q2-2026: 723289 SEK thousands [NREST-Q2-2026 p2]
- net_sales_defence, Q2-2026: 304602 SEK thousands [NREST-Q2-2026 p2]
- ebit, Q2-2026: 68836 SEK thousands [NREST-Q2-2026 p2]
- ebit_margin_pct, Q2-2026: 9.50 units [NREST-Q2-2026 p2]
- net_debt, 2026-06-30: -109970 SEK thousands [NREST-Q2-2026 p2]
- roce_r12_pct, 2026-06-30: 79.40 units [NREST-Q2-2026 p2]
- shares_diluted, 2026-06-30: 13005926 units [NREST-Q2-2026 p2]
- dividend_per_share, FY2025: 8.50 SEK units [NREST-Q2-2026 p1]
- eps, FY2025: 15.51 SEK units [NREST-YE2025 p2]
- net_sales, Q3-2026: 663.20 SEK millions [WEB-PLACERA-NREST-Q3]
- FACT: The price is SEK 261 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: Q3 2026 net sales rose 13.4% to SEK 663.2m with organic growth of 14.0% (18.7% a year earlier). [WEB-PLACERA-NREST-Q3]
- FACT: A municipality decided to take the operation of a production kitchen back in-house, and Nordrest took over operations at Linköping University Hospital from September 2026. [NREST-Q2-2026 p3]
- FACT: Defence volumes vary between quarters with order timing in the Special Foods Division. [NREST-Q2-2026 p3]
- INFERENCE: Higher Nordic defence spending supports volumes in military catering. [NREST-Q2-2026]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [NREST-RUN-2026-12-01]

## Unknowns

- Short history; only 4 fiscal years of reported figures. How to find out: Read the listing prospectus; follow more quarters.
- The Q3 2026 interim report PDF (released 2026-11-12) was not found; Q3 figures come from a news report and Börsdata. How to find out: Download it from holding.nordrest.se.
- Term and renewal dates of the defence catering contracts. How to find out: Ask investor relations; public procurement records.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Operating growth is barely reaching earnings per share, and the valuation assumes it will. In Q2 2026 net sales rose 16.2% with the EBIT margin flat at 9.5%, yet EPS before dilution was 3.73 against 3.71. For January-June, sales rose 22.8% and EPS went only from 6.61 to 6.89. Something between EBIT and EPS is absorbing the growth, and the record does not mention it. The base case turns EBIT into EPS with zero net financial cost and no visible line for minority interests, so EPS of 20.89 probably overstates what reaches the parent's owners. Earnings quality is also weaker than the record suggests. FY2025 profit leaned on one quarter: Q4 2025 had a 13.3% EBIT margin while defence sales rose 114.1%. The company says order timing varies and that municipalities and regions are building emergency stocks, demand that may fade once stocks are full. The January-June 2026 EBIT margin slipped to 8.9% from 9.1%, and R12 cash generation fell to 62.2% from 100.2%. If Q4 2025 was a peak, the base case pairs a margin above FY2024's 8.4% with an EPS conversion that recent reports do not show.

Challenges:

- FACT: The record omits the most important pattern on its own cited page. Q2 2026 EBIT rose to 68 836 from 59 413 TSEK, but EPS after dilution was 3.66 against 3.64. January-June shows the same: EBIT 127 883 against 106 409 TSEK, EPS after dilution 6.75 against 6.49. The average share count hardly changed, so dilution does not explain it. No claim, risk or unknown in the record addresses this gap. [NREST-Q2-2026 p2]
- INFERENCE: The scenario inputs go from sales and EBIT margin to EPS with only a net financial cost line, set at 0.0 in the base and -2.0 in the bull. There is no driver for minority interests. The company has agreed a conditional purchase of 51 percent of Albisabores, which would add a minority share if completed, and the record never mentions the deal. Base and bull EPS are likely too high; the direction is down. The cause of the existing gap (minorities, financial items or tax) is not in the extracts. [NREST-Q2-2026 p1]
- FACT: Step 8 passes on cash generation of 62.2% and negative working capital but leaves out the trend. A year earlier R12 cash generation was 100.2%, and working capital was -44 671 TSEK against -5 326 now. FY2025 cash generation also appears as 79.4% in the year-end report but 72.8% in the Q2 report, and year-end working capital as 46 199 and then 28 024 TSEK. The note on page 2 explains only a move of other income into net sales. A pass without explaining this is too generous. [NREST-Q2-2026, NREST-YE2025 p2]
- FACT: The record contradicts itself on growth. The Q3 claim gives organic growth of 14.0% against 18.7% a year earlier, while the margin-of-safety text says it slowed from 21.9% to 14.0% between Q3 2025 and Q3 2026. Both cannot be the same measure on the same basis. The Q3 source has no saved document, so neither comparison can be checked here. The size of the slowdown is therefore unverified, although it is used to justify the 30% margin. [WEB-PLACERA-NREST-Q3]
- INFERENCE: The step 1 statement that SEK 261 is about 15 times trailing earnings cannot be reproduced from the cited facts. The only full-year EPS in the record is 15.51, which gives a higher multiple, and January-June 2026 EPS was only slightly above the prior year. The claim depends on a Q3 EPS that is neither listed as a fact nor available as a document. If the true trailing multiple is higher, the base exit multiple of 14.0 is a larger de-rating than it looks and the shares were less cheap at triage. [BORSDATA-PRICE, NREST-YE2025 p2]
- INFERENCE: The timing of the base case is unclear. Step 6 places base EPS in 2029, but horizon_years is 2.083504449007529 from the analysis date, which ends before 2029 results exist. If 14.0 is applied to forward earnings, it is not comparable with the trailing multiple in step 1. If the exit earnings are for the year the horizon ends, SEK 3.6bn of sales needs faster growth than the 6-8% a year in the rationale. The record should state which year is valued and on what earnings basis. [NREST-RUN-2026-12-01]
- INFERENCE: The sensitivities use an incremental margin of 20.0%, with no source. The Q2 report points elsewhere: sales rose 16.2% while the EBIT margin stayed at 9.5%, so added sales earned roughly the average margin. Part of the growth was acquired and from new units, which may blur this. Q4 2025 did show strong leverage, but with an unusual defence mix. The stated operating leverage of 2.1x may describe defence order swings rather than the business in general. [NREST-Q2-2026, NREST-YE2025 p2]
- INFERENCE: In the other direction, the bear case and the concentration wording may be too harsh. Step 5 says one contract change moves results materially, but page 3 describes defence as several activities: Swedish armed forces restaurants, the Danish Orifo business and the Special Foods Division. No page shows a single dominant contract. The bear case also stacks a 7.5% margin, below FY2024's 8.4%, on sales of 2800 and a multiple of 11.0. Contract sizes are undisclosed, so this severity is assumed, not shown. [NREST-Q2-2026, NREST-YE2025 p3]

- Weakest assumption: That EBIT converts to EPS for the parent's owners with no leakage beyond tax and a near-zero net financial cost. This supports base EPS of 20.89 and, through the exit multiple, most of the weighted value of about SEK 244. The cited reports show EBIT growth not reaching EPS: Q2 2026 EBIT rose clearly while EPS before dilution was 3.73 against 3.71. The company reports net cash, so ordinary debt interest is not an obvious explanation. Minority interests, lease interest, revaluation of purchase obligations or tax could each be the cause, and the record examines none of them. The error would run through every scenario in the same direction, so probability weights cannot offset it. A further 51 percent acquisition could widen the gap. How to test it: Read the income statement and notes in the Q2 2026 and year-end 2025 reports. Reconcile EBIT to profit attributable to the parent's owners, line by line, for both years. Separate recurring items such as minorities and lease interest from one-off items. Then add a minority-interest driver to the model, or set the financial cost input to match the recurring gap, and rerun all scenarios.
- Scenario probabilities: no change suggested. The faults are in the inputs, not the weights. The EPS conversion problem affects bear, base and bull alike and should be corrected there; moving weight to the bear case would hide it. The bear case is already severe, with a margin below FY2024's 8.4% and a lower multiple, and it carries 0.3 against 0.2 for the bull. Evidence also runs both ways: Q3 2026 organic growth of 14.0% was above Q2's 11.8%, and the base margin of 9.5% is below FY2025's 10.3%, while cash generation and EPS growth have weakened. The record's own test shows that moving 10% from the middle to the tails barely changes the weighted value. Revisit the weights once the EBIT-to-EPS gap is explained and Q4 2026 defence volumes are known.

What would end the thesis:

- EBIT grows for the full year 2026 but EPS stays at or below the FY2025 level of 15.51, with the gap caused by recurring items such as minority interests or lease interest. Where to see it: Year-end report on 2027-02-24: key figures table, income statement and the split of profit between parent owners and minorities.
- Defence sales in Q4 2026 fall clearly below the 403 074 TSEK of Q4 2025, and the company attributes it to lower demand or completed stockpiling rather than order timing. Where to see it: Customer group table and CEO comment in the year-end report on 2027-02-24.
- The full-year EBIT margin falls back to FY2024's 8.4% or lower. The record's own contradiction level of 8.0 is too lenient, because a return to 8.4% would already break the base case of 9.5%. Where to see it: Key figures table in the year-end report and rolling twelve-month figures in later interim reports.
- A major defence catering agreement is lost, taken in-house or renewed at clearly lower prices. Where to see it: Company press releases, public procurement records and the defence section of the CEO comment.
- R12 operating cash generation stays at or below 62.2% for further reports while working capital keeps rising, showing that growth now ties up cash. Where to see it: Cash flow and capital structure lines in the key figures table of the next year-end and interim reports.

Numbers in this review that were not found in its input, to be checked by hand: 16.2, 3.73, 3.71, 22.8, 6.61, 6.89, 13.3, 114.1, 8.9, 9.1, 100.2, 8.4, 3.66, 3.64, 6.75, 6.49, 72.8, 11.8.

## Monitoring (Step 12)

The year-end report on 2027-02-24 shows Q4 growth and the defence trend after the volume swings of 2026.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Defence contracts | Renewals or extensions disclosed | A defence contract lost or re-tendered at lower prices | open |
| Organic growth | Stays near 10% or more | Falls toward low single digits | open |
| Unit portfolio | Net unit additions continue | More in-sourcing by public clients | open |
| Dividend | Dividend at or above SEK 8.50 with net cash kept | Dividend funded by debt | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 9 % | below 8 | r12 | open | Base case 9.5%; FY2025 EBIT margin was 10.3%. |

Triggers:

- report, 2027-02-24
- rerun, 2027-02-24
- price_below, SEK 171

## Decision for the owner

Step 9 stopped: decision price SEK 171 against SEK 261 on 2026-11-30. Decide whether Nordrest goes on the watchlist with a price trigger at SEK 171 and a rerun after the year-end report on 2027-02-24.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Nordrest, close 2026-11-30 (snapshot 2026-12-01)
- NREST-RUN-2026-12-01 (other): Nordrest pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/NREST/model_inputs.yaml
- NREST-YE2025 (company_pdf): Nordrest Holding AB Bokslutskommuniké 2025 <https://storage.mfn.se/31126d2a-c404-44c9-aea6-2fc76ecf310d/bokslutskommunike-2025-nordrest-holding-ab.pdf>
- NREST-Q2-2026 (company_pdf): Nordrest Holding AB Delårsrapport januari-juni 2026 <https://storage.mfn.se/a7f75966-225a-4499-9ac8-8a0c1f03aecf/delarsrapport-q2-2026-nordrest-holding-ab.pdf>
- WEB-PLACERA-NREST-Q3 (web): Placera (Nyhetsbyrån Direkt): Nordrest ökade omsättningen med 13,4 procent i tredje kvartalet (2026-11-12) <https://www.placera.se/telegram/nordrest-nordrest-okade-omsattningen-med-13-4-procent-i-tredje-kvartalet-20261112>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
