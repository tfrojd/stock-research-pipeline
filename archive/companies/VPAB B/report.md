# Veteranpoolen (VPAB B)

Record `VPAB B-2026-11-26` (schema 0.5.0). Analysis date 2026-11-26, data cutoff 2026-11-25.
Price used: SEK 53.30 on 2026-11-24. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `efd2d22357`, workbook `companies/VPAB B/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 53.3 the market value is about SEK 1.1bn with SEK 95m net cash and no debt; the price implies modest growth (triage implied growth 0.0365) for a company growing sales 14% in Q1-Q3 2026. |
| 2 | pass | Drivers are hours sold to private and business customers, the supply of working pensioners and tax rules (RUT, ROT, employer fees). |
| 3 | conditional | A clear niche (about 13,000 veterans, 64 local units) with a capital-light franchise model, but low entry barriers and demand that leans on tax deductions. |
| 4 | pass | Candid about weak private demand and the ROT effect; dividends follow cash; incentive warrants are priced at market value and struck at 130% of the share price. |
| 5 | conditional | No borrowings and equity ratio 43.5%, but profit depends on political rules for RUT, ROT and pension-age employer fees. |
| 6 | pass | Base case EPS about SEK 3.7 in 2029 on SEK 880m net sales at an 11% margin. |
| 7 | pass | Low operating leverage (about 1.4x); the margin matters most: 1 pt of margin moves base EPS about 9%. |
| 8 | pass | Operating cash flow 67.3m against profit 58.0m in 2025; almost no capitalised costs; no adjusted metrics. |
| 9 | stop (valuation) | Weighted value about SEK 47.2 and decision price SEK 35.5 after a 25% margin, against SEK 53.3. |
| 10 | pass | Red team complete (separate call, fresh context): Growth has stopped turning into profit. In Q3 2026 net sales rose 10.2% but operating profit was 28,239 kkr against 28,196 kkr, the margin fell from 14.5% to 13.2%, and EPS before dilution fell from 1.07 from 1.12 a year earlier (VPAB-Q3-2026 p.2). The CEO names higher employer fees, a private segment below expectations and declining craft services (p.3). Much of the growth came from business customers, which is staffing work exposed to the economic cycle, yet the record's risk list has no cyclical risk. FY2025, the anchor for the 11% base margin, may itself be flattered by customers rushing orders into autumn 2025 before the ROT cut. Q4 2026 must be measured against that same period. The base scenario still assumes sales of SEK 880m with no margin loss, and dividends that average more than the SEK 3.20 just paid, which already exceeded FY2025 EPS of 2.90. Below the parent sits a thin franchise layer: average franchisee operating profit was SEK 342,000 in 2025 (VPAB-AR2025 p.2). If franchisees are squeezed by the same fees and weak private demand, the parent may have to give up margin to keep the network intact. |
| 12 | pass | The year-end report on 2027-02-25 tests private-customer demand and the 2027 tax rules. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 25% | 2.48 | pe 11x | 27.14 |
| base | 50% | 3.69 | pe 14x | 48.62 |
| bull | 25% | 4.36 | pe 16x | 64.28 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 720 | 880 | 990 |
| EBIT margin, exit year (decimal) | 0.0900 | 0.1100 | 0.1200 |
| Net financial cost, exit year (millions) | -0.8000 | -0.8000 | -0.8000 |
| Cumulative dividends per share to exit (per share) | 5.3000 | 7 | 8 |
| Shares, exit year (scenario-specific) (millions) | not set | not set | 21.8000 |

## Valuation

- Weighted value: SEK 47.17
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 35.50 (rounded to 0.50)
- The price used (SEK 53.30) is above the decision price.
- Margin of safety rationale: One 25% margin on final value. No debt and a capital-light model keep irreversibility low, but demand depends on political tax rules that can change in one budget, and the franchise network's economics are only partly visible.
  - uncertainty: Moderate; private demand weakened in 2026 and growth relies on business customers.
  - irreversibility: Low; no borrowings and SEK 95m cash.
  - information asymmetry: Moderate; franchisee profitability is disclosed only as averages.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.36 | x | Operating leverage: incremental margin 15.0% / current EBIT margin 11.0% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.36 | x | Operating leverage at the base exit-year margin: incremental margin 15.0% / 11.0% |
| gamma | net_sales | 1.42 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.32 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.35% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.18% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 9.02% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 7.85% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 46.88 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 47.17) |
| rho | required_return | -1.76% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Swedish RUT and ROT tax deductions and employer fees for working pensioners (political): Not forced into the base case; the bear case assumes higher costs or lower deductions. Treated as a political variable, as for AcadeMedia, and monitored with each budget.

## Key facts and claims

- net_sales, FY2025: 654632 SEK thousands [VPAB-Q3-2026 p12]
- net_sales, Q1-Q3 2026: 565374 SEK thousands [VPAB-Q3-2026 p12]
- operating_profit, FY2025: 72470 SEK thousands [VPAB-Q3-2026 p12]
- operating_profit, Q1-Q3 2026: 62148 SEK thousands [VPAB-Q3-2026 p12]
- net_sales_growth_pct, Q3-2026: 10.20 units [VPAB-Q3-2026 p2]
- operating_margin_pct, Q3-2026: 13.20 units [VPAB-Q3-2026 p2]
- eps, FY2025: 2.90 SEK units [VPAB-Q3-2026 p12]
- eps, Q1-Q3 2026: 2.43 SEK units [VPAB-Q3-2026 p12]
- cash, 2026-09-30: 95313 SEK thousands [VPAB-Q3-2026 p13]
- equity_ratio_pct, 2026-09-30: 43.50 units [VPAB-Q3-2026 p13]
- operating_cash_flow, FY2025: 67294 SEK thousands [VPAB-Q3-2026 p15]
- dividends_paid, Q1-Q3 2026: 67098 SEK thousands [VPAB-Q3-2026 p15]
- warrant_issue_proceeds, Q1-Q3 2026: 36917 SEK thousands [VPAB-Q3-2026 p15]
- dividend_per_share, FY2025: 3.20 SEK units [VPAB-Q3-2026 p8]
- shares_outstanding, 2026-09-30: 20967974 units [VPAB-Q3-2026 p7]
- warrants_2026_2030, 2026-07: 827921 units [VPAB-Q3-2026 p9]
- warrant_strike_2026_2030, 2026-07: 83.26 SEK units [VPAB-Q3-2026 p9]
- veterans_on_assignment, FY2025: 9176 units [VPAB-AR2025 p3]
- profitable_offices_pct, FY2025: 83 units [VPAB-AR2025 p2]
- FACT: The price is SEK 53.3 at the 2026-11-24 close. [BORSDATA-PRICE]
- FACT: About 15% of Veteranpoolen's activity is ROT services; the ROT deduction fell back to 30% from 2026. [VPAB-AR2025 p3]
- FACT: RUT stays at 50% of labour costs in 2026, with a combined ROT and RUT cap of SEK 75,000 per person and year. [WEB-HEMNET-ROTRUT]
- FACT: From 2026 full employer fees apply to staff who turn 67 during the year, which raised costs for part of the veteran workforce. [VPAB-Q3-2026 p3]
- FACT: Private-customer demand in Q3 2026 fell short of the company's expectations, and craft services declined after customers pulled orders into autumn 2025 ahead of the ROT cut. [VPAB-Q3-2026 p3]
- FACT: International expansion (Seniorstyrken in Denmark) cost about SEK 5m in Q1-Q3 2026. [VPAB-Q3-2026 p3]
- FACT: The 2026 dividend of SEK 67.1m was paid in the same period as SEK 36.9m of new equity from the warrant programme. [VPAB-Q3-2026 p15]
- INFERENCE: Political tax rules are the largest single swing factor for private-customer demand. [VPAB-AR2025, VPAB-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [VPAB-RUN-2026-11-26]

## Unknowns

- Split of net sales between private (RUT, ROT) and business customers. How to find out: Ask investor relations; the annual report gives only the ROT share of activity.
- How the government formed after the September 2026 election treats RUT, ROT and employer fees for pensioners. How to find out: Read the budget bill for 2027 and any spring amendment budget.
- Franchise fee terms and how they split each assignment's margin. How to find out: Annual report notes; ask investor relations.
- Q4 2025 figures from a year-end report (not found on MFN). How to find out: Company website investor page.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Growth has stopped turning into profit. In Q3 2026 net sales rose 10.2% but operating profit was 28,239 kkr against 28,196 kkr, the margin fell from 14.5% to 13.2%, and EPS before dilution fell from 1.07 from 1.12 a year earlier (VPAB-Q3-2026 p.2). The CEO names higher employer fees, a private segment below expectations and declining craft services (p.3). Much of the growth came from business customers, which is staffing work exposed to the economic cycle, yet the record's risk list has no cyclical risk. FY2025, the anchor for the 11% base margin, may itself be flattered by customers rushing orders into autumn 2025 before the ROT cut. Q4 2026 must be measured against that same period. The base scenario still assumes sales of SEK 880m with no margin loss, and dividends that average more than the SEK 3.20 just paid, which already exceeded FY2025 EPS of 2.90. Below the parent sits a thin franchise layer: average franchisee operating profit was SEK 342,000 in 2025 (VPAB-AR2025 p.2). If franchisees are squeezed by the same fees and weak private demand, the parent may have to give up margin to keep the network intact.

Challenges:

- FACT: The sensitivities assume a 15.0% incremental margin, so extra sales should lift the margin. The latest quarter shows the opposite: sales grew 10.2% while operating profit was almost unchanged (28,239 against 28,196 kkr) and the margin fell from 14.5% to 13.2%. The nine-month margin also slipped, from 11.1% to 11.0%. The record lists the Q3 margin of 13.2% as a fact but omits the 14.5% comparison, which changes its meaning. The incremental margin input should move down or be justified. [VPAB-Q3-2026 p2]
- INFERENCE: The risk list and the bear rationale are almost wholly political. Yet the Q3 report says large parts of growth came from deliveries to companies, and the annual report names the business cycle (konjunktur) among the most significant risks. A downturn in demand for short-term staffing is missing from the risk list and appears only as a qualitative check. The bear case also keeps sales at SEK 720m, above FY2025 sales of 654,632 kkr, so it does not test a cyclical fall combined with a tax change. [VPAB-AR2025, VPAB-Q3-2026 p3]
- UNKNOWN: The claim that political tax rules are the largest swing factor for private demand is not shown. The only measured exposure is about 15% of activity in ROT. The record itself lists the private and business split as unknown, and the RUT share is not given. The RUT terms rest on a property-portal article with no saved document, so they cannot be checked here. The treatment of RUT, ROT and fees by the new government is also left open, although the record calls the 2027 budget the main political test. [WEB-HEMNET-ROTRUT, VPAB-AR2025 p3]
- INFERENCE: The bull share count looks too harsh. It uses 21.8m shares against 20,967,974 outstanding, which appears to add the 2026/2030 warrants. Those have a strike of SEK 83.26, above the bull present value of 64.28, and can be exercised only in the two weeks after the 2029 year-end report, which falls after a horizon of just over two years. Net strike may also apply, which would limit new shares. Unless another issue is planned, the bull share count should move down and the bull value up. [VPAB-Q3-2026 p9]
- INFERENCE: The exit year is unclear. Gate step 6 places the base EPS of about SEK 3.7 in 2029, but horizon_years is just over two from the analysis date, which ends around the turn of 2028 to 2029. If the inputs are 2029 figures, the multiple is applied to earnings not yet made at exit. If they are 2028 figures, the growth needed to reach SEK 880m and SEK 990m is steeper than the gate text suggests, and the bull rationale of growth near 10-14% may not be enough. The record should state one year and use it throughout. [VPAB-RUN-2026-11-26]
- FACT: The cash quality gate passes on FY2025 alone and leaves out 2026. Nine-month operating cash flow fell to 35,842 from 38,896 kkr although profit rose, because working capital absorbed 18,713 kkr. The 'net cash' of 95,313 kkr also needs context: current liabilities are 127,978 kkr, and the year's cash inflows include 36,917 kkr from warrant exercise and 4,222 kkr from new warrants. Seasonality explains part of this, but the cash should not be read as surplus. [VPAB-Q3-2026 p15]
- FACT: The '83% profitable offices' fact is worded more strongly than its first description in the source. The page says 83% of local offices reached a business volume that made profitability possible. It also shows a skewed network: average franchisee operating profit was SEK 342,000, against SEK 985,000 for the top 10. The record omits these figures. The bull case leans on more offices becoming profitable, but the page attributes part of the gap to offices being split into smaller units, a policy that may continue. [VPAB-AR2025 p2]
- INFERENCE: The record may overstate private weakness and understate the Swedish margin. The CEO says the private segment missed expectations and that craft services declined; he does not say total private sales fell, yet the checks speak of demand that 'keeps falling'. International efforts cost about SEK 5m in nine months of 2026 and about SEK 7.5m in 2025, so the group margin is after start-up losses. Seniorstyrken's sales were about SEK 15m in nine months against about SEK 12m in all of 2025. If those losses fade, the base margin has some upside. [VPAB-Q3-2026, VPAB-AR2025 p3]

- Weakest assumption: The base exit multiple of 14.0 times earnings, with 11.0 in the bear case and 16.0 in the bull case. With base EPS of about SEK 3.7, this input largely decides whether the base value of 48.62 lands below or above the price of 53.3, and so whether the valuation stop at step 9 stands. The record gives no peer multiple, no history of the company's own multiple and no return-based argument. The only support is a line saying multiples are Claude's estimates. The multiple is also absent from the key drivers and from the sensitivities, so the reader cannot see how much value rests on it. The error could run either way. A debt-free, capital-light company with 14.2% nine-month growth may merit more; a small company reliant on tax rules, with flat Q3 profit, may merit less. The base case assumes a lower multiple than the current price implies on FY2025 EPS of 2.90, without saying why. How to test it: Have the pipeline compute a sensitivity of weighted value to the exit multiple and the multiple at which base value equals the price. Then compare the 11.0, 14.0 and 16.0 inputs with the company's own multiple history and with listed staffing and home-service companies, and record the source for each.
- Scenario probabilities: should change (more bear). The 25/50/25 split is symmetric, but the evidence is not. The bull case needs growth near 10-14% and a 12% margin, a level no full-year or nine-month period in the record shows. Q3 was at the low end of that growth range with a falling margin and flat profit. The bear triggers are partly visible already: higher employer fees, private demand below expectations and an unresolved 2027 budget. A cyclical fall in business staffing is a further path to the bear case that the rationale ignores. Some weight should move from bull to bear. Two limits apply: the nine-month margin was nearly stable at 11.0%, so the base case remains plausible, and the bull value itself looks understated because of its share count. The exit multiple deserves attention before the weights.

What would end the thesis:

- The RUT deduction is cut from 50%, or full employer fees are extended to more age groups of working pensioners, without price increases that protect the margin. Where to see it: The 2027 budget bill and any spring amendment budget; then the CEO comments and personnel costs in the next interim reports.
- Rolling twelve-month operating margin falls below 9.5%, the record's own contradiction level, which would put the company near the 9% bear margin rather than the 11% base. Where to see it: Income statement in the year-end report on 2027-02-25 and in later interim reports.
- Net sales keep growing but operating profit falls year on year in both the Q4 2026 and Q1 2027 reports, showing that the flat Q3 profit was not a one-off and that growth no longer adds earnings. Where to see it: Quarterly operating profit and margin against the prior-year quarter in the two reports.
- Deliveries to business customers stop growing while the private segment is still below expectations, removing the source of most recent growth. Where to see it: CEO comments on business and private customers in each report; ask investor relations for the sales split, which is not disclosed in the input.
- The share of local offices at a profitable volume falls back to the 2024 level of 79% or lower, or average franchisee operating profit drops below SEK 342,000. Where to see it: Directors' report in the 2026 annual report, the section on the organisation and local offices.
- In the other direction, the valuation stop is wrong if the rolling margin reaches the bull level of 12% with private sales growing and tax rules unchanged, since the base inputs would then be too low. Where to see it: Year-end report on 2027-02-25, later interim reports and the 2027 budget bill.

Numbers in this review that were not found in its input, to be checked by hand: 14.5, 1.07, 1.12, 11.1, 2028, 985000, 7.5, 14.2.

## Monitoring (Step 12)

The year-end report on 2027-02-25 shows whether private demand recovered and what dividend is proposed. The 2027 budget bill is the main political test.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Tax rules | RUT and employer fees for pensioners unchanged in the 2027 budget | RUT cut or further fee increases for working pensioners | open |
| Private customers | Private-customer sales grow again in Q4 2026 and 2027 | Private demand keeps falling after the ROT comparison base fades | open |
| Business customers | Staffing for companies keeps growing | Business growth stalls in a weaker labour market | open |
| Denmark | Seniorstyrken losses shrink as units grow | Losses grow or a second market opens before Denmark pays | open |
| Dividend | Dividend covered by earnings and operating cash flow | Dividend above earnings again without new equity | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| operating margin | `operating_income / revenues` | >= 11 % | below 9.50 | r12 | open | Base case 11%; r12 operating margin was about 11% in 2025-2026. |

Triggers:

- report, 2027-02-25
- rerun, 2027-02-25
- news, no date given
- price_below, SEK 35.50

## Decision for the owner

Step 9 stopped: decision price SEK 35.5 against SEK 53.3 on 2026-11-24. Decide whether Veteranpoolen goes on the watchlist with a price trigger at SEK 35.5 and a rerun after the year-end report on 2027-02-25.

Recorded decision (2026-11-26): The owner answered yes on 2026-11-26: on the watchlist with a price trigger at the decision price and a rerun after the next report.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Veteranpoolen B, close 2026-11-24 (snapshot 2026-11-25)
- VPAB-RUN-2026-11-26 (other): Veteranpoolen pipeline full run v1 (Claude, session), 2026-11-26; scenario inputs in companies/VPAB B/model_inputs.yaml
- VPAB-Q3-2026 (company_pdf): Veteranpoolen AB (publ) Delårsrapport januari-september 2026 <https://mb.cision.com/Main/16740/4427025/4381836.pdf>
- VPAB-AR2025 (company_pdf): Veteranpoolen AB Årsredovisning och koncernredovisning 2025 <https://mb.cision.com/Main/16740/4348505/4092758.pdf>
- WEB-HEMNET-ROTRUT (web): Hemnet: Så fungerar ROT- och RUT-avdraget 2026 (2026-06-09) <https://www.hemnet.se/artiklar/guider/2026/06/09/sa-fungerar-rot-och-rut-avdraget-2026>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
