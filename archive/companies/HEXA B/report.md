# Hexagon (HEXA B)

Record `HEXA B-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 108.55 on 2026-11-30. Report currency EUR, price currency SEK.
FX: EUR/SEK 11.3400 on 2026-09-30 (source HEXA-FX-IMPLIED).
Model: `src.models.scenario`, commit `ec63b93c5b`, workbook `companies/HEXA B/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | conditional | At SEK 108.55 the price is about 30 times adjusted earnings per share (22.6 euro cent for Q1-Q3 2026); the triage implied growth of 0.003 rested on pre-separation figures and overstated how cheap the share is. |
| 2 | conditional | Many businesses (measurement sensors, software, geospatial, autonomy, robotics); 2026 figures are distorted by the Octave separation and large one-off gains. |
| 3 | pass | Global leader in metrology and geospatial sensors with software attached; high gross margin and recurring revenue. |
| 4 | conditional | Large reported adjustments (EUR 1,812.6m in Q1-Q3 2026, mainly gains on the separation and divestments) make reported profit hard to read. |
| 5 | pass | Net debt EUR 488.7m (0.3 times EBITDA) after the separation; cash and credit lines EUR 3.3bn. |
| 6 | pass | Base case EPS about EUR 0.35 in 2029 on EUR 5.0bn net sales at a 25% EBIT margin. |
| 7 | pass | Operating leverage about 1.6x; the exit multiple is the main sensitivity. |
| 8 | conditional | Adjusted figures exclude amortisation of surplus values and other items; cash conversion 60% in Q3 2026 by Hexagon's definition. |
| 9 | stop (valuation) | Weighted value about SEK 71.1 and decision price SEK 53 after a 25% margin, against SEK 108.55. |
| 10 | pass | Red team complete (separate call, fresh context): The base scenario extrapolates from a peak-looking year. Q3 organic growth of 13% was the highest in five years and came from sensors and robotics at +20%, while recurring revenue grew only 3%. Part of the surge is tied to Ukraine-related defence demand and a rebound from destocking in China, neither of which is clearly durable. Quality is weaker than the headline: gross margin fell to 61.6% from 63.7%, EBIT1 margin fell to 26.5% from 27.1%, and EBIT1 benefits from capitalising more R&D (77.5 MEUR) than is amortised (51.5 MEUR). With all R&D expensed and Robotics included, the margin is 24.0%, below the base case's 25%. Base net sales of 5,000 MEUR therefore need growth to continue from a high point while the capitalisation benefit shrinks. The case against the record itself is different: its valuation stop rests on exit multiples with no cited evidence, and several inputs (financial cost, omitted equity investments) lean too harsh. The conclusion may be right, but it is less well supported than the record implies. |
| 12 | pass | The Q4 report on 2027-01-28 is the first full year of the continuing group. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 2.85 | pe 16x | 39.98 |
| base | 50% | 3.99 | pe 22x | 74.95 |
| bull | 20% | 4.91 | pe 26x | 108.09 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 4200 | 5000 | 5600 |
| EBIT margin, exit year (decimal) | 0.2200 | 0.2500 | 0.2700 |
| Net financial cost, exit year (millions) | 80 | 70 | 60 |
| Cumulative dividends per share to exit (per share) | 2.8000 | 3.3000 | 3.8000 |

## Valuation

- Weighted value: SEK 71.09
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 53 (rounded to 1)
- The price used (SEK 108.55) is above the decision price.
- Margin of safety rationale: One 25% margin on final value. The balance sheet is strong, but reported figures are distorted by the separation and adjustments, and the valuation depends on a high exit multiple.
  - uncertainty: Moderate; 2026 growth is partly cyclical sensor demand.
  - irreversibility: Low; net debt 0.3 times EBITDA.
  - information asymmetry: Moderate; heavy use of adjusted measures.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.60 | x | Operating leverage: incremental margin 40.0% / current EBIT margin 25.0% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.60 | x | Operating leverage at the base exit-year margin: incremental margin 40.0% / 25.0% |
| gamma | net_sales | 1.71 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.52 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.69% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.63% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 4.24% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 4.07% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 71.00 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 71.09) |
| rho | required_return | -1.83% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | EUR EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 488.7m x floating share 50% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.21% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales_continuing, FY2025 (restated): 3999.30 EUR millions [HEXA-Q3-2026 p16]
- net_sales, Q3-2026: 1049.10 EUR millions [HEXA-Q3-2026 p16]
- organic_growth_pct, Q3-2026: 13 units [HEXA-Q3-2026 p5]
- ebit1_margin_pct, Q3-2026: 26.50 units [HEXA-Q3-2026 p6]
- adjusted_eps_cent, Q1-Q3 2026: 22.60 EUR units [HEXA-Q3-2026 p13]
- adjustments_operating_earnings, Q1-Q3 2026: 1812.60 EUR millions [HEXA-Q3-2026 p16]
- net_debt, 2026-09-30: 488.70 EUR millions [HEXA-Q3-2026 p9]
- shares_thousands, Q3-2026: 2684378 thousands [HEXA-Q3-2026 p16]
- FACT: The price is SEK 108.55 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: Octave was separated on 22 May 2026 and the reports now present continuing operations without it. [HEXA-Q3-2026 p2]
- FACT: Organic growth was 13% in Q3 2026, with sensors and robotic solutions +20% and recurring revenues +3%. [HEXA-Q3-2026 p5]
- INFERENCE: The triage screen's low implied growth came from Börsdata's pre-separation, SEK-labelled-EUR figures, not from the continuing group. [HEXA-AR2025, HEXA-Q3-2026]
- ASSUMPTION: Dividends of about SEK 1.4-2.0 a share are assumed; the reports read do not give the 2025 dividend amount. [HEXA-RUN-2026-12-01]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates; EUR/SEK 11.34 is used for conversion. [HEXA-RUN-2026-12-01, HEXA-FX-IMPLIED]

## Unknowns

- Dividend per share for 2025 and the policy after the separation. How to find out: Annual report 2025 dividend proposal; AGM minutes.
- Full-year continuing-operations adjusted EPS for 2025. How to find out: Restated quarterly tables in the 2026 reports.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The base scenario extrapolates from a peak-looking year. Q3 organic growth of 13% was the highest in five years and came from sensors and robotics at +20%, while recurring revenue grew only 3%. Part of the surge is tied to Ukraine-related defence demand and a rebound from destocking in China, neither of which is clearly durable. Quality is weaker than the headline: gross margin fell to 61.6% from 63.7%, EBIT1 margin fell to 26.5% from 27.1%, and EBIT1 benefits from capitalising more R&D (77.5 MEUR) than is amortised (51.5 MEUR). With all R&D expensed and Robotics included, the margin is 24.0%, below the base case's 25%. Base net sales of 5,000 MEUR therefore need growth to continue from a high point while the capitalisation benefit shrinks. The case against the record itself is different: its valuation stop rests on exit multiples with no cited evidence, and several inputs (financial cost, omitted equity investments) lean too harsh. The conclusion may be right, but it is less well supported than the record implies.

Challenges:

- FACT: Step 8 says cash conversion was 60% in Q3 2026 by Hexagon's definition. The report states 82% (85) for the quarter and 107% for nine months, measured on EBITAC including Robotics. On the cited pages, 60% appears only as a chart axis label. The conditional status on earnings quality therefore leans on a figure the source contradicts, and the error makes cash generation look worse than reported. [HEXA-Q3-2026 p9]
- INFERENCE: The base rationale says the group 'keeps its multiple', but step 1 puts the price at about 30 times adjusted earnings and the base exit multiple is 22. That is a large contraction, not a stable multiple. Even the bull case, with double-digit growth and a 27% margin, uses 26. Every scenario builds in de-rating, and the record gives no peer, historical or return-based evidence for any of the three multiples. [HEXA-RUN-2026-12-01]
- INFERENCE: The sensitivities use a 40% incremental margin. The company's own Q3 bridge shows organic growth of 122 MEUR adding 37 MEUR to EBITAC, a 30% drop-through, and that measure excludes Robotics costs. EBITAC is not the same as EBIT, so the comparison is imperfect, but it is the only drop-through evidence on the cited pages. It suggests the 1.6x operating leverage is overstated and that growth adds less profit than the record implies. [HEXA-Q3-2026 p6]
- FACT: The record tracks EBIT1 margin (26.5%) without saying that it fell from 27.1% or that it is lifted by capitalised R&D. The report shows 77.5 MEUR capitalised against 51.5 MEUR amortised, and says the narrowing gap was an 80 basis point headwind in the quarter. EBITAC margin including Robotics was 24.0%. Share-based programme costs of 9.7 MEUR are also excluded from adjusted earnings. The base margin of 25% is less cautious than it looks beside 26.5%. [HEXA-Q3-2026 p6]
- INFERENCE: Net financial cost of 70 MEUR in the base case and 60 MEUR in the bull case looks too high. After the separation, the Q3 financial net was -7.4 MEUR, net interest paid was -2.1 MEUR and net debt was 488.7 MEUR. The record gives no reason, such as planned acquisitions or added debt, for financial cost to rise so far above the current run rate. This input should move down, which would raise EPS in every scenario. [HEXA-Q3-2026 p6]
- FACT: Step 4 describes the 1,812.6 MEUR of adjustments as mainly gains on the separation and divestments. Page 16 shows a 1,603.8 MEUR capital gain on shares in group companies and a separate 264.5 MEUR fair value gain on equity investments. Discontinued operations lost 1,475.6 MEUR, outside those adjustments, leaving group net earnings of 794.6 MEUR. The record mentions neither the fair value gain nor the discontinued loss, so its account of the one-off items is incomplete. [HEXA-Q3-2026 p16]
- UNKNOWN: The size and nature of the equity investments behind the 264.5 MEUR fair value gain are not in the record or the extracts. A P/E on adjusted operating earnings gives them no value, and nothing shows that they are counted in net debt. If they are material, all three scenario values are too low. The balance sheet note should be read before the weighted value is relied on. [HEXA-Q3-2026 p16]
- INFERENCE: The base year and exit year are unclear. Step 6 dates base EPS to 2029, while the scenario horizon is only slightly more than two years from the analysis date. The FY2025 sales fact of 3,999.3 MEUR also includes the divested Design & Engineering business, which the report says remains in the 2025 comparatives. The record does not show how 5-6% average organic growth reaches 5,000 MEUR, from which base and by which year. If the exit year is earlier than 2029, base sales look too high. [HEXA-Q3-2026, HEXA-RUN-2026-12-01 p2]

- Weakest assumption: The base exit multiple of 22 times earnings, together with the 16 and 26 used in the bear and bull cases. The record itself calls the exit multiple the main sensitivity, yet it tags the multiples as Claude's estimates and cites no peer set, trading history or link to growth and returns. The base rationale says the multiple is kept, although the share trades at about 30 times adjusted earnings. The sensitivity table tests sales, margin, probabilities, required return and interest rate, but not the multiple. The valuation stop and the decision price of SEK 53 therefore rest mostly on an untested input. It could be wrong either way: reported return on average capital employed is only 11.9%, which does not obviously support a high multiple. How to test it: Compare the multiples with those of listed measurement, automation and industrial software peers and with the continuing group's own trading since 22 May 2026. Derive a justified multiple from growth, return on capital and cash conversion. Add an exit multiple sensitivity to the record, and check whether the stop survives if the base case truly keeps the current multiple.
- Scenario probabilities: should change (more spread). A 50% weight on the base case is too confident for a group with no full year of reporting in its current form, an unclear base year and unsupported multiples. The bear case assumes sales of 4,200 MEUR, close to the current pace given 3,063.1 MEUR in nine months, so it describes stagnation and not a real fall in cyclical sensor demand. The bull margin of 27% is roughly what was reported in Q3 2025 (27.1%), so on margin it is not a stretch. Both tails deserve more weight. The effect on value is small, since the record's own test moves the weighted value only from 71.09 to about 71.00. Correcting the scenario inputs matters more than shifting the weights.

What would end the thesis:

- Group organic growth turns negative in a quarter as sensors and robotics demand reverses, showing that 2026 was a cyclical peak and not a base to grow from. Where to see it: Net sales section and product type table in the quarterly reports, starting with the Q4 report on 2027-01-28.
- EBIT1 margin falls below 24% while organic growth is still positive, showing that mix, Robotics costs and lower net R&D capitalisation outweigh operating leverage. Where to see it: Adjusted key figures table and the earnings section with the sales and operating profit bridge in the quarterly reports.
- Recurring revenue organic growth stays at 3% or lower through 2027, which would undercut the software-attached quality argument behind a high multiple. Where to see it: Sales by product type table, recurring revenue line, in each quarterly report.
- Large adjustments continue after 2026, with new restructuring or impairment items, so that reported and adjusted earnings do not converge. Where to see it: Adjustments line under the condensed income statement and the items affecting comparability text in the 2027 reports.
- In the other direction, the record's cautious valuation fails if organic growth stays in double digits through 2027 and EBITAC margin including Robotics rises clearly above 24.0%, since base sales and margin would then be too low. Where to see it: Adjusted key figures and cash flow tables in the 2027 quarterly reports.

## Monitoring (Step 12)

The Q4 report on 2027-01-28 shows the first full year of the continuing group.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Software | Recurring revenue growth back above 6% | Stays near 3% or lower | open |
| Margins | EBIT1 margin above 26% with robotics costs included | Margin below 24% | open |
| Adjustments | Reported and adjusted earnings converge after 2026 | Large adjustments continue | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Organic growth | `company report (organic growth)` | >= 5 % | below 0.00 | quarter | open | Q3 2026 organic growth was 13%. |

Triggers:

- report, 2027-01-28
- rerun, 2027-01-28
- price_below, SEK 53

## Decision for the owner

Step 9 stopped: decision price SEK 53 against SEK 108.55 on 2026-11-30. Decide whether Hexagon goes on the watchlist with a price trigger at SEK 53 and a rerun after the Q4 report on 2027-01-28.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Hexagon B, close 2026-11-30 (snapshot 2026-12-01)
- HEXA-RUN-2026-12-01 (other): Hexagon pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/HEXA B/model_inputs.yaml
- HEXA-FX-IMPLIED (borsdata_api): EUR/SEK implied by Börsdata's Q3 2026 SEK values against Hexagon's EUR figures (correction HEXA-C1); not a market rate
- HEXA-AR2025 (company_pdf): Hexagon AB Annual Report and Sustainability Report 2025 <https://mb.cision.com/Main/387/4324219/3996400.pdf>
- HEXA-Q3-2026 (company_pdf): Hexagon AB Interim Report 1 January - 30 September 2026 <https://mb.cision.com/Main/387/4413836/4335597.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
