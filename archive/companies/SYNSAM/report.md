# Synsam (SYNSAM)

Record `SYNSAM-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 58.80 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `efd2d22357`, workbook `companies/SYNSAM/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 58.8 the price is about 16 times trailing earnings; the triage implied growth of 0.0377 is below the 7.6% organic growth of Q3 2026. |
| 2 | pass | Drivers are clear: subscription customers, store openings, gross margin and financing costs. |
| 3 | pass | Subscription model (about 945,000 customers) gives recurring revenue and loyalty; house brands and own production support margins. |
| 4 | pass | Delivered the 90-store opening plan for 2024-2026; reports subscription numbers and organic growth by country; buybacks and a dividend of about 53% of profit. |
| 5 | conditional | Net debt SEK 3.2bn including leases (about 1.8 times adjusted EBITDA); leverage is the main fragility. |
| 6 | pass | Base case EPS about SEK 4.8 in 2029 on SEK 9.0bn net sales at a 12.5% EBIT margin. |
| 7 | pass | Operating leverage about 2x; financing costs take a large share of EBIT. |
| 8 | pass | Operating cash flow above profit; subscription revenue is recognised over time; no large adjustments. |
| 9 | stop (valuation) | Weighted value about SEK 61.1 and decision price SEK 46.0 after a 25% margin, against SEK 58.8. |
| 10 | pass | Red team complete (separate call, fresh context): Operating growth is not reliably reaching the owners. In Q3 2026 EBIT rose 11.7%, but profit after tax fell 30.6% and EPS fell 29.1%, because net financial items went to -116 from -42. Operating cash flow fell 19.7%. The record shows the EBIT and organic growth of that quarter and leaves all of this out. Growth is also slowing: organic growth was 7.6% against 12.4% a year earlier, like-for-like growth was 5.9%, the 2024-2026 store programme is ending, and Danish sales were helped by a change in how Lifestyle returns are handled. The base case still needs net sales of SEK 9,000m, an EBIT margin of 12.5% that is above the reported LTM 12.1%, financing costs no higher than 280 and a multiple of 15, all together. FY2025 shows the opposite of the operating leverage the record assumes: net sales grew 9.8%, EBIT only 5.3%, and the margin fell to 12.0% from 12.6%. With net debt of SEK 3,205m, small misses in margin or financing cost hit EPS hard. The weighted value of about SEK 61.1 is only slightly above the SEK 58.8 price, so a modest cut to the base inputs would remove that gap. |
| 12 | pass | The Q4 report on 2027-02-18 shows subscription growth and the dividend. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 25% | 2.47 | pe 11x | 24.77 |
| base | 55% | 4.84 | pe 15x | 64.79 |
| bull | 20% | 6.51 | pe 17x | 96.53 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 7800 | 9000 | 9800 |
| EBIT margin, exit year (decimal) | 0.0950 | 0.1250 | 0.1400 |
| Net financial cost, exit year (millions) | 300 | 280 | 260 |
| Cumulative dividends per share to exit (per share) | 2.7000 | 5.8000 | 6.4000 |
| Shares, exit year (scenario-specific) (millions) | 141 | not set | 135 |

## Valuation

- Weighted value: SEK 61.13
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 46 (rounded to 0.50)
- The price used (SEK 58.80) is above the decision price.
- Margin of safety rationale: One 25% margin on final value. A recurring subscription base reduces uncertainty, but debt and competition in Denmark and Finland justify a margin.
  - uncertainty: Moderate; organic growth 7.6% in Q3 2026.
  - irreversibility: Moderate; net debt of SEK 3.2bn.
  - information asymmetry: Low; subscription numbers are reported quarterly.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.03 | x | Operating leverage: incremental margin 25.0% / current EBIT margin 12.3% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2 | x | Operating leverage at the base exit-year margin: incremental margin 25.0% / 12.5% |
| gamma | net_sales | 2.30 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.86 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.66% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 2.48% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 10.65% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 9.93% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 60.72 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 61.13) |
| rho | required_return | -1.79% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.16 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 2712m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -3.21% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales_ltm, Oct 2025-Sep 2026: 7509 SEK millions [SYNSAM-Q3-2026 p2]
- ebit, Q3-2026: 231 SEK millions [SYNSAM-Q3-2026 p3]
- organic_growth_pct, Q3-2026: 7.60 units [SYNSAM-Q3-2026 p3]
- subscription_customers, 2026-09-30: 945000 units [SYNSAM-Q3-2026 p3]
- net_debt, 2026-09-30: 3205 SEK millions [SYNSAM-Q3-2026 p29]
- financial_income, FY2025: 321 SEK millions [SYNSAM-Q3-2026 p21]
- financial_expenses, FY2025: -593 SEK millions [SYNSAM-Q3-2026 p21]
- eps, FY2025: 3.14 SEK units [SYNSAM-YE2025 p20]
- dividend_per_share, FY2025: 2.60 SEK units [SYNSAM-YE2025 p2]
- FACT: The price is SEK 58.8 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: Synsam Lifestyle subscription net sales rose 14.2% in Q3 2026; about 793,000 customers have spectacle subscriptions. [SYNSAM-Q3-2026 p3]
- FACT: Synsam has opened 85 stores since the start of 2024 and plans two to four more in Q4 2026. [SYNSAM-Q3-2026 p4]
- FACT: The Swedish optical retail market had negative growth in Q3 2026. [SYNSAM-Q3-2026 p3]
- INFERENCE: Subscription customers make revenue more predictable than in normal optical retail. [SYNSAM-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [SYNSAM-RUN-2026-12-01]

## Unknowns

- Bank guarantees included in Synsam's net debt definition. How to find out: Annual report 2025, net debt note.
- Churn of subscription customers. How to find out: Capital-markets presentations; ask investor relations.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Operating growth is not reliably reaching the owners. In Q3 2026 EBIT rose 11.7%, but profit after tax fell 30.6% and EPS fell 29.1%, because net financial items went to -116 from -42. Operating cash flow fell 19.7%. The record shows the EBIT and organic growth of that quarter and leaves all of this out. Growth is also slowing: organic growth was 7.6% against 12.4% a year earlier, like-for-like growth was 5.9%, the 2024-2026 store programme is ending, and Danish sales were helped by a change in how Lifestyle returns are handled. The base case still needs net sales of SEK 9,000m, an EBIT margin of 12.5% that is above the reported LTM 12.1%, financing costs no higher than 280 and a multiple of 15, all together. FY2025 shows the opposite of the operating leverage the record assumes: net sales grew 9.8%, EBIT only 5.3%, and the margin fell to 12.0% from 12.6%. With net debt of SEK 3,205m, small misses in margin or financing cost hit EPS hard. The weighted value of about SEK 61.1 is only slightly above the SEK 58.8 price, so a modest cut to the base inputs would remove that gap.

Challenges:

- FACT: The record omits the Q3 2026 drop in profit after tax (91 against 130) and the jump in net financial items to -116, after -90 in Q2 and -22 in Q1. It lists only FY2025 financial income and expenses. The bear case uses a net financial cost of 300, which is milder than the actual FY2024 figure of 326. A bear case for a company whose main stated fragility is leverage should not assume lower financing costs than a recent real year. The cause of the quarterly swings is not in the extracts and is UNKNOWN. [SYNSAM-Q3-2026 p29]
- FACT: The FY2025 dividend of SEK 2.6 per share is cited to page 2 of the year-end report, but the extract of that page shows no dividend. It also conflicts with the record itself: step 4 says the dividend is about 53% of profit, while 2.6 against EPS of 3.14 is clearly a much larger share. At least one of the two is wrong. If the payout ratio is right, the dividend is lower than stated and the base case cumulative dividend of 5.8 looks too high. [SYNSAM-YE2025 p2]
- INFERENCE: Step 7 claims operating leverage of about 2x, built on a 25.0% incremental margin with no cited source. The reported figures for FY2025 contradict it: net sales rose 9.8% but EBIT rose only 5.3%, and the EBIT margin fell to 12.0% from 12.6%. Q3 2026 was better, with EBIT up 11.7% on net sales up 9.9%, but that is still far from 2x. The incremental margin should move down unless evidence is added. [SYNSAM-YE2025, SYNSAM-Q3-2026 p2]
- INFERENCE: The step 1 multiple of about 16 times trailing earnings rests on LTM EPS of 3.77, which is flattered by tax. In Q2 2026 income tax was only 8 on profit before tax of 200, while Q3 2026 shows 24 on 114. With a normal tax charge, trailing earnings would be lower and the multiple higher. The record does not mention this, and the tax rate used in the scenarios is not shown. [SYNSAM-Q3-2026 p29]
- INFERENCE: Growth quality is weaker than the claims suggest. The CEO text says Danish sales were positively impacted in all three quarters of 2026 by changes to the handling of returns in Lifestyle. Lifestyle net sales rose 14.2% while spectacle subscription customers rose 7.1%, and the record does not explain the gap. If part of it comes from the returns change, it should fade once comparisons catch up. Step 1 compares implied growth with the 7.6% organic figure and ignores both this and the slowdown from 12.4%. [SYNSAM-Q3-2026 p3]
- FACT: Step 4 says management delivered the 90-store plan. The page says 85 stores were opened, two to four more are planned in Q4, and the goal is 'essentially' achieved. The plan was not complete at the report date, and even the top of the range falls just short. The record also leaves out that Norway's EBIT margin declined, partly due to higher depreciation from new stores and upgrades. That is direct evidence for the store-maturity risk, yet the monitoring checks cover only Denmark and Finland. [SYNSAM-Q3-2026 p4]
- FACT: The base case cannot be checked from the record. Step 6 places the EPS of about 4.8 in 2029, but the horizon is only a little over two years from December 2026, so the exit falls around the end of 2028. If the earnings are for 2029, the multiple of 15 is a forward multiple and is not comparable with the trailing 16. If they are for 2028, SEK 9,000m of net sales requires faster growth. The base share count is null, and the financing sensitivity uses net debt of 2712m while the reported figure is 3,205m. [SYNSAM-RUN-2026-12-01, SYNSAM-Q3-2026 p29]
- INFERENCE: In the other direction, the bear margin of 9.5% is harsh against the evidence. The full-year margins shown are 12.6% and 12.0%, and even the seasonally weak first quarters were 11.1%, 10.0% and 10.4%. EBIT, gross margin and organic growth were all positive in Q3 despite a shrinking Swedish market. The bear case is therefore severe on operations but mild on financing. A more likely disappointment, with margins near today's level and higher financing costs, is not modelled at all. [SYNSAM-Q3-2026 p29]

- Weakest assumption: The base case EBIT margin of 12.5% on SEK 9,000m of net sales, described in the record as staying near the LTM level. The record's own sensitivities show that one point of margin moves base EPS and weighted value more than any other listed step. Yet the company reports 12.1% for the LTM, 12.0% for FY2025 and 12.0% for Q3 2026, down from 12.6% in FY2024. The record's 12.3% appears to divide by net sales, not the company's basis, so the 12.5% base and the 12.0% quoted beside it in the monitoring note are not like for like. The margin fell in FY2025 while sales grew strongly, and other external expenses rose to 233 from 188 in Q3 2026. The only stated support is that new stores mature, and no store-level data is cited. How to test it: Put all margins on one definition, then compare full-year 2026 EBIT growth with net sales growth in the Q4 report on 2027-02-18. Check the EBIT margin by country, especially Norway, and look for disclosure on the profitability of stores opened since 2024. If EBIT does not grow clearly faster than sales as openings slow, the base margin should move down.
- Scenario probabilities: should change (more bear). A 0.55 weight on the base case is too confident because it needs higher sales, a margin above the reported level, flat financing costs and a dividend path with doubtful support at the same time. The bull case at 0.2 needs a 14% margin, which no full year in the extracts reaches, plus lower financing costs just after they rose. The bear EPS of about 2.47 is close to the actual FY2024 EPS of 2.48, so that level of earnings is recent history and not a remote outcome. The counterpoint is that the bear margin is harsh and current operations are improving, so the shift should be moderate. Adding a scenario between bear and base would be more honest than only moving weight.

What would end the thesis:

- Full-year EBIT grows more slowly than net sales again, as in FY2025, and the reported EBIT margin falls below 12.0% even though store openings are slowing. Where to see it: Q4 2026 report on 2027-02-18, financial performance measures table.
- Net financial items over a rolling year exceed the FY2024 level of 326, so that EBIT growth no longer leads to EPS growth. Where to see it: Quarterly data table in the interim reports, net financial items row.
- The total number of subscription customers stops growing or falls below the 945,000 reported on 30 September 2026. Where to see it: CEO comment in each quarterly report.
- Net debt / adjusted EBITDA rises above 2x while operating cash flow continues to fall year on year. Where to see it: Performance measures table, capital structure and cash flow rows, in the quarterly reports.
- Organic growth drops clearly below the current 5.9% like-for-like rate once the store programme ends and the Lifestyle returns change is in the comparison figures. Where to see it: CEO comment and organic growth row in the 2027 interim reports.

Numbers in this review that were not found in its input, to be checked by hand: 2028.

## Monitoring (Step 12)

The Q4 report on 2027-02-18 shows full-year subscription growth and the 2026 dividend proposal.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Subscriptions | Subscription customers keep growing about 7% a year | Growth stalls or churn rises | open |
| Debt | Net debt / adjusted EBITDA stays below 2x | Leverage rises | open |
| Denmark and Finland | Margins keep improving | Competition pushes margins down | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 12 % | below 10.50 | r12 | open | Base case 12.5%; Q3 2026 EBIT margin 12.0%. |

Triggers:

- report, 2027-02-18
- rerun, 2027-02-18
- price_below, SEK 46

## Decision for the owner

Step 9 stopped: decision price SEK 46.0 against SEK 58.8 on 2026-11-30. Decide whether Synsam goes on the watchlist with a price trigger at SEK 46.0 and a rerun after the Q4 report on 2027-02-18.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Synsam, close 2026-11-30 (snapshot 2026-12-01)
- SYNSAM-RUN-2026-12-01 (other): Synsam pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/SYNSAM/model_inputs.yaml
- SYNSAM-YE2025 (company_pdf): Synsam AB (publ) Year-end report Q4 2025 <https://mb.cision.com/Main/10364/4309585/3944265.pdf>
- SYNSAM-Q3-2026 (company_pdf): Synsam AB (publ) Interim report Q3 2026 <https://mb.cision.com/Main/10364/4423449/4369216.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
