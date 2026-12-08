# AAK (AAK)

Record `AAK-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 169.80 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/AAK/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | The price fell from SEK 263.8 (2025-12-30) to SEK 169.8 (2026-11-30), about 12.9 times FY2025 EPS of SEK 13.21; the price may assume a lasting fall in profit per kilo. |
| 2 | conditional | The driver is operating profit per kilo (SEK 2.27 in Q3 2026 against 2.47) times volume; the pace of margin normalisation in Chocolate & Confectionery Fats cannot be judged from outside. |
| 3 | pass | Co-development with customers and specialty fats give some pricing power; profit per kilo is still high by AAK's own history but falling in all three business areas. |
| 4 | pass | Management states that Q3 2026 fell short of the progress it aimed for and keeps the 10% EBIT growth target; capital returns via a SEK 3bn three-year buyback and an extraordinary dividend. |
| 5 | pass | Net debt SEK 3.1bn including leases against EBIT of about SEK 4.8bn; raw-material price swings are passed through with a lag. |
| 6 | pass | Base case EPS about SEK 15.0 in 2029 on volume about 2,100 kMT and profit per kilo about SEK 2.4. |
| 7 | pass | Each SEK 0.1 of profit per kilo is about SEK 210m of EBIT, about 4% of base EBIT; operating leverage is moderate. |
| 8 | pass | Operating cash flow SEK 3,972m in Q1-Q3 2026, close to profit; items affecting comparability are small. |
| 9 | stop (valuation) | Weighted value about SEK 206.2 and decision price SEK 155 after a 25% margin, against SEK 169.8. |
| 10 | pass | Red team complete (separate call, fresh context): The base case needs three things to go right together: profit per kilo has to recover, volumes have to grow, and the market has to pay a higher multiple. The cited pages show none of these under way. Operating profit per kilo was SEK 2.27 in Q3 2026 against 2.47 a year earlier, and it fell in all three business areas. The base case needs about SEK 2.4. The trend is worsening: nine-month operating profit fell 1 percent at fixed exchange rates, while Q3 fell 8 percent despite a positive currency effect. Volumes were flat in 2026 after an underlying 3 percent fall in 2025, yet the base case assumes about 1.5% growth a year. Management describes the Chocolate & Confectionery Fats decline as a normalisation of previously favourable conditions, which suggests the earlier level was the exception. ROCE excluding items affecting comparability has slid from 22.4 to 20.9 to 19.1 percent. Against this, the record lifts the P/E from about 12.9 to 16 and shrinks the share count. If profit per kilo settles near the Q3 level and the multiple stays where it is, most of the gap between the weighted value and the price disappears. |
| 12 | pass | The Q4 report on 2027-02-05 shows profit per kilo and the 2026 dividend proposal. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 11.60 | pe 12x | 124.21 |
| base | 50% | 15.00 | pe 16x | 207.51 |
| bull | 20% | 19.17 | pe 20x | 325.82 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 44000 | 47000 | 51000 |
| EBIT margin, exit year (decimal) | 0.0910 | 0.1070 | 0.1235 |
| Net financial cost, exit year (millions) | 220 | 200 | 180 |
| Cumulative dividends per share to exit (per share) | 11 | 11.7500 | 12.5000 |
| Minority share of profit, exit year (millions) | 10 | 10 | 10 |
| Shares, exit year (scenario-specific) (millions) | 247 | not set | 242 |

## Valuation

- Weighted value: SEK 206.18
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 155 (rounded to 1)
- The price used (SEK 169.80) is above the decision price.
- Margin of safety rationale: One 25% margin on final value. The business is long-established with low debt, but profit per kilo has fallen for several quarters and the trough is not visible.
  - uncertainty: Moderate; profit per kilo down 8% in Q3 2026.
  - irreversibility: Low; net debt about 0.7 times EBIT.
  - information asymmetry: Low; volumes and profit per kilo are reported by business area every quarter.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.44 | x | Operating leverage: incremental margin 15.0% / current EBIT margin 10.4% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.40 | x | Operating leverage at the base exit-year margin: incremental margin 15.0% / 10.7% |
| gamma | net_sales | 1.52 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.39 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.46% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.37% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 9.76% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 9.14% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 207.93 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 206.18) |
| rho | required_return | -1.81% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.10 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 3134m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.65% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Raw-material prices (shea, cocoa, vegetable oils) and chocolate demand (commodity): Covered through the bear and bull profit-per-kilo assumptions; not forecast separately.

## Key facts and claims

- net_sales, FY2025: 46021 SEK millions [AAK-YE2025 p12]
- ebit, FY2025: 4675 SEK millions [AAK-YE2025 p12]
- eps, FY2025: 13.21 SEK units [AAK-YE2025 p12]
- ebit, Q3-2026: 1154 SEK millions [AAK-Q3-2026 p12]
- operating_profit_per_kilo, Q3-2026: 2.27 SEK units [AAK-Q3-2026 p2]
- volumes_kmt, Q3-2026: 509 units [AAK-Q3-2026 p2]
- net_debt, 2026-09-30: 3134 SEK millions [AAK-Q3-2026 p20]
- dividend_per_share, FY2025: 5.50 SEK units [AAK-YE2025 p2]
- extraordinary_dividend_per_share, FY2025: 3.85 SEK units [AAK-YE2025 p2]
- FACT: The price is SEK 169.8 at the 2026-11-30 close, against SEK 263.8 at the 2025-12-30 close. [BORSDATA-PRICE]
- FACT: Operating profit per kilo fell 8% to SEK 2.27 in Q3 2026 and declined in all three business areas. [AAK-Q3-2026 p2]
- FACT: AAK reports a prolonged decline in chocolate consumption and a more competitive pricing environment in Chocolate & Confectionery Fats. [AAK-Q3-2026 p3]
- FACT: The share fell about 11% after the Q2 2026 report, which missed estimates on Food Ingredients price pressure. [WEB-INVESTING-AAK-Q2-2026]
- INFERENCE: The fall in the price reflects expectations of a lasting lower profit per kilo rather than a balance-sheet problem. [AAK-Q3-2026, BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [AAK-RUN-2026-12-01]

## Unknowns

- Weighted average share count used for EPS (only the period-end count is printed). How to find out: Annual report 2025, EPS note; ask investor relations.
- Whether extraordinary dividends will be repeated after 2025. How to find out: Q4 2026 report on 2027-02-05.
- Profit per kilo by customer segment within Chocolate & Confectionery Fats. How to find out: Capital-markets day material.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The base case needs three things to go right together: profit per kilo has to recover, volumes have to grow, and the market has to pay a higher multiple. The cited pages show none of these under way. Operating profit per kilo was SEK 2.27 in Q3 2026 against 2.47 a year earlier, and it fell in all three business areas. The base case needs about SEK 2.4. The trend is worsening: nine-month operating profit fell 1 percent at fixed exchange rates, while Q3 fell 8 percent despite a positive currency effect. Volumes were flat in 2026 after an underlying 3 percent fall in 2025, yet the base case assumes about 1.5% growth a year. Management describes the Chocolate & Confectionery Fats decline as a normalisation of previously favourable conditions, which suggests the earlier level was the exception. ROCE excluding items affecting comparability has slid from 22.4 to 20.9 to 19.1 percent. Against this, the record lifts the P/E from about 12.9 to 16 and shrinks the share count. If profit per kilo settles near the Q3 level and the multiple stays where it is, most of the gap between the weighted value and the price disappears.

Challenges:

- INFERENCE: The base exit P/E of 16 has no source and no written rationale, while the record puts the current multiple at about 12.9 times FY2025 EPS. From R12M EPS of SEK 13.61 to base EPS of about SEK 15.0, earnings rise proportionally less than the multiple does. Re-rating, not operations, therefore drives most of the base-case upside. The record describes the case as slow EBIT growth far below target, which does not explain why the market would pay more per krona of earnings. [AAK-RUN-2026-12-01, AAK-Q3-2026 p2]
- FACT: The deterioration is sharper than the record conveys. For Q1-Q3 2026, operating profit excluding items affecting comparability fell 4 percent, and only 1 percent at fixed exchange rates. In Q3 alone it fell 8 percent, even with a positive currency effect of SEK 21 million. The earlier weakness was largely currency; the Q3 weakness was not. The record quotes the 8% fall but not this change in cause, which weakens the base-case assumption of a slight recovery. [AAK-Q3-2026 p2]
- FACT: Step 8 passes cash quality on Q1-Q3 2026 operating cash flow of SEK 3,972m, 'close to profit'. It leaves out FY2025, when operating cash flow was SEK 862m against profit of SEK 3,436m. The 2026 figure is also well above nine-month profit of SEK 2,608m. The CEO links the strong Q3 to improved working capital and to the absence of raw-material headwinds. One favourable period after a very weak one does not show steady cash conversion, and this matters for funding dividends and repurchases. [AAK-Q3-2026, AAK-YE2025 p2]
- FACT: The record anchors on FY2025 EPS of SEK 13.21, which includes a one-time SEK 250 million restructuring cost. Excluding it, EPS was SEK 14.01. This cuts both ways. The current multiple is lower than the stated 12.9 on clean earnings, but the earnings trend is worse: R12M EPS is SEK 13.61, up on the reported figure and down on the clean one. The facts list should carry both figures, because the reported base hides the decline. [AAK-YE2025, AAK-Q3-2026 p2]
- INFERENCE: The share count inputs are weakly supported. The base input is null, so base EPS cannot be traced from the record. Bear and bull use 247 and 242 million, both clearly below what FY2025 parent profit of SEK 3,429m and EPS of SEK 13.21 imply. Part of base EPS growth therefore probably comes from repurchases rather than operations. The bull case also has fewer shares than the bear case, although a fixed SEK 1,000 million a year retires fewer shares at a higher price. [AAK-YE2025, AAK-RUN-2026-12-01 p12]
- INFERENCE: The monitoring tests are too lenient to falsify the base case. Profit per kilo 'confirms' at SEK 2.3, yet the base case needs about SEK 2.4, so a reading that misses the base case would count as support. Q3 at SEK 2.27 is already under even that level. The EBIT margin test contradicts only below 9.5%, close to the bear case's 9.1%. The volume test needs falls in both Chocolate & Confectionery Fats and Food Ingredients, although Food Ingredients volumes are already slightly lower. [AAK-Q3-2026 p3]
- FACT: The record omits evidence that softens the bear case. Page 3 says Chocolate & Confectionery Fats volumes grew in Q3 and that its profit per kilo remained at a high level, despite the prolonged decline in chocolate consumption. So the problem there is price, not lost volume. Separately, the claim that profit per kilo fell in all three business areas is cited to page 2, but that statement is on page 3. [AAK-Q3-2026 p3]
- UNKNOWN: Several supports cannot be checked from the input. No document is saved for the price source, the web article on the Q2 2026 share fall, or the run that produced the scenario inputs. The company's own Q2 2026 report is not among the sources, so Food Ingredients price pressure, a named risk, rests on a secondary article. The Q3 report attributes that area's decline to soft performance in Bakery, Dairy and Foodservice and does not mention price there. Whether the cause is price, mix or cost is not established. [WEB-INVESTING-AAK-Q2-2026, AAK-RUN-2026-12-01, AAK-Q3-2026 p3]

- Weakest assumption: The market will pay 16 times earnings at exit in the base case, against about 12.9 times FY2025 EPS today, while profit per kilo recovers only slightly and EBIT grows far below the company's target. The record gives no historical range, peer comparison or argument for 16. Its only backing is the statement that multiples are Claude's estimates. The timing adds to the problem: the horizon is about two years from 2026-12-01, while step 6 describes base EPS as 2029 earnings. That appears to put the multiple on forward earnings, whereas 12.9 is on past earnings, so the like-for-like re-rating would be larger than it looks. The record itself infers that the price reflects a lasting lower profit per kilo; if so, the lower multiple may persist. The base exit multiple should move down unless evidence is added. How to test it: Add AAK's own multi-year P/E range and a peer comparison on a stated basis, past or forward, and check what multiple applied when profit per kilo was flat or falling. Then have the pipeline rerun the base case at today's multiple and report how much of the weighted value depends on re-rating. Confirm which year's EPS the exit multiple is applied to.
- Scenario probabilities: should change (more bear). Weight should move from bull towards bear. The bull case needs profit per kilo near SEK 2.8, while the highest figure on the cited pages is SEK 2.47 and the latest is SEK 2.27. It also needs volumes of about 2,250 kMT from an R12M level of 2,017, and a P/E of 20. These stacked conditions look too easy at 20%. The bear case needs a further fall to about SEK 2.0 and a P/E of 12, only slightly below today's, so its multiple is not severe. In the bear case's defence, SEK 2.0 is well below the SEK 2.25 reported for 2024, and Chocolate & Confectionery Fats volumes are still growing, so the shift should be moderate. Simply widening the tails equally is not a cautious step: the record's own sensitivity shows that it raises the weighted value.

What would end the thesis:

- Group operating profit per kilo is below SEK 2.2 for two consecutive quarters without a negative currency effect that explains it. The recovery to about SEK 2.4 would then have no support. Where to see it: Financial highlights table and currency comments in the quarterly reports, starting with the Q4 report on 2027-02-05.
- Chocolate & Confectionery Fats volumes turn negative year on year while its operating profit per kilo is still falling. Lower prices would then no longer be protecting volume. Where to see it: Business area section and CEO comments in the quarterly reports.
- Rolling 12-month group volumes fall below the 2,010 kMT reported for 2025, which would contradict the assumed growth of about 1.5% a year. Where to see it: R12M column in the financial highlights table of the quarterly reports.
- Management withdraws, lowers or postpones the SEK 3+ profit per kilo aspiration for 2030 or the 10 percent average annual operating profit growth target. Where to see it: 2030 Aspiration section of the CEO letter in the quarterly reports, or capital-markets day material.
- Full-year operating cash flow again falls far short of profit, as in 2025, and the SEK 1,000 million yearly share repurchase programme is reduced or paused. The lower exit share count would then lose its funding. Where to see it: Cash flow statement and the Board's dividend and repurchase proposals in the year-end reports.

## Monitoring (Step 12)

The Q4 report on 2027-02-05 shows full-year profit per kilo and the 2026 dividend and buyback plan.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Operating profit per kilo | Stabilises at or above SEK 2.3 | Falls below SEK 2.2 for two quarters | open |
| Volumes | Volume growth of 1-2% a year | Volumes fall in Chocolate & Confectionery Fats and Food Ingredients | open |
| Capital returns | The SEK 1bn yearly buyback continues | The buyback is paused | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 10.50 % | below 9.50 | r12 | open | Base case 10.7%; LTM about 10.4% at Q3 2026. |

Triggers:

- report, 2027-02-05
- rerun, 2027-02-05
- price_below, SEK 155

## Decision for the owner

Step 9 stopped: decision price SEK 155 against SEK 169.8 on 2026-11-30. Decide whether AAK goes on the watchlist with a price trigger at SEK 155 and a rerun after the Q4 report on 2027-02-05.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, AAK, close 2026-11-30 (snapshot 2026-12-01)
- AAK-RUN-2026-12-01 (other): AAK pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/AAK/model_inputs.yaml
- AAK-YE2025 (company_pdf): AAK AB Interim report for the fourth quarter and year-end report 2025 <https://storage.mfn.se/050d3c02-0329-45f8-a9bc-8af22bfba3d6/aak-interim-report-q4-2025.pdf>
- AAK-Q3-2026 (company_pdf): AAK AB Interim report for the third quarter 2026 <https://storage.mfn.se/46b85c4c-a56a-40c3-9b38-d9b4ee246267/aak-interim-report-q3-2026.pdf>
- WEB-INVESTING-AAK-Q2-2026 (web): Investing.com, AAK falls 11% after Q2 profit miss on Food Ingredients price pressure <https://www.investing.com/news/earnings/aak-falls-11-after-q2-profit-miss-on-food-ingredients-price-pressure-4797667>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
