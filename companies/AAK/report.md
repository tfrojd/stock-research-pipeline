# AAK (AAK)

Record `AAK-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 176.90 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/AAK/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | The price fell from SEK 263.8 (2025-12-30) to SEK 169.8 (2026-11-30), about 12.9 times FY2025 EPS of SEK 13.21; the price may assume a lasting fall in profit per kilo. (Written 2026-12-01, at SEK 169.8 and a 10% required return.) |
| 2 | conditional | The driver is operating profit per kilo (SEK 2.27 in Q3 2026 against 2.47) times volume; the pace of margin normalisation in Chocolate & Confectionery Fats cannot be judged from outside. |
| 3 | pass | Co-development with customers and specialty fats give some pricing power; profit per kilo is still high by AAK's own history but falling in all three business areas. |
| 4 | pass | Management states that Q3 2026 fell short of the progress it aimed for and keeps the 10% EBIT growth target; capital returns via a SEK 3bn three-year buyback and an extraordinary dividend. |
| 5 | pass | Net debt SEK 3.1bn including leases against EBIT of about SEK 4.8bn; raw-material price swings are passed through with a lag. |
| 6 | pass | Base case EPS about SEK 15.0 in 2029 on volume about 2,100 kMT and profit per kilo about SEK 2.4. |
| 7 | pass | Each SEK 0.1 of profit per kilo is about SEK 210m of EBIT, about 4% of base EBIT; operating leverage is moderate. |
| 8 | pass | Operating cash flow SEK 3,972m in Q1-Q3 2026, close to profit; items affecting comparability are small. |
| 9 | stop (valuation) | Weighted value about SEK 178.7 and decision price SEK 152.0 after a 15% margin, against SEK 176.9. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: The base case needs three things to go right together: profit per kilo has to recover, volumes have to grow, and the market has to pay a higher multiple. The cited pages show none of these under way. Operating profit per kilo was SEK 2.27 in Q3 2026 against 2.47 a year earlier, and it fell in all three business areas. The base case needs about SEK 2.4. The trend is worsening: nine-month operating profit fell 1 percent at fixed exchange rates, while Q3 fell 8 percent despite a positive currency effect. Volumes were flat in 2026 after an underlying 3 percent fall in 2025, yet the base case assumes about 1.5% growth a year. Management describes the Chocolate & Confectionery Fats decline as a normalisation of previously favourable conditions, which suggests the earlier level was the exception. ROCE excluding items affecting comparability has slid from 22.4 to 20.9 to 19.1 percent. Against this, the record lifts the P/E from about 12.9 to 16 and shrinks the share count. If profit per kilo settles near the Q3 level and the multiple stays where it is, most of the gap between the weighted value and the price disappears. |
| 12 | pass | The Q4 report on 2027-02-05 shows profit per kilo and the 2026 dividend proposal. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 11.60 | pe 12x | 133.87 |
| base | 50% | 15.00 | pe 13x (capped, was 16x) | 184.03 |
| bull | 20% | 19.17 | pe 13x (capped, was 20x) | 232.84 |

Exit multiples are capped at 13x, the lower of the current P/E and the median of the company's own history. The cap applied to: base, bull.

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

- Weighted value: SEK 178.74
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 152 (rounded to 1)
- The price used (SEK 176.90) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 25%.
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
| delta | net_sales | 1.38% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 9.76% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 9.20% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 178.68 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 178.74) |
| rho | required_return | -1.85% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 176.9 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Operating profit per kilo fell 8% to SEK 2.27 in Q3 2026 and declined in all three business areas. [AAK-Q3-2026 p2]
- FACT: AAK reports a prolonged decline in chocolate consumption and a more competitive pricing environment in Chocolate & Confectionery Fats. [AAK-Q3-2026 p3]
- FACT: The share fell about 11% after the Q2 2026 report, which missed estimates on Food Ingredients price pressure. [WEB-INVESTING-AAK-Q2-2026]
- INFERENCE: The fall in the price reflects expectations of a lasting lower profit per kilo rather than a balance-sheet problem. [AAK-Q3-2026, BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [AAK-RUN-2026-12-01]
- INFERENCE: No net cash is added to the value. Net debt (SEK 3 [RERUN-2026-12-08]
- INFERENCE: No exit P/E above 13 is used. The current P/E is 13.0, and the median of its own history is 19.3. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Weighted average share count used for EPS (only the period-end count is printed). How to find out: Annual report 2025, EPS note; ask investor relations.
- Whether extraordinary dividends will be repeated after 2025. How to find out: Q4 2026 report on 2027-02-05.
- Profit per kilo by customer segment within Chocolate & Confectionery Fats. How to find out: Capital-markets day material.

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
- price_below, SEK 152

## Decision for the owner

Step 9 stopped: decision price SEK 152.0 against SEK 176.9 on 2026-12-04. Decide whether AAK is on the watchlist with a price trigger at SEK 152.0 and a rerun after the report on 2027-02-05.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, AAK, close 2026-12-04 (snapshot 2026-12-08)
- AAK-RUN-2026-12-01 (other): AAK pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/AAK/model_inputs.yaml
- AAK-YE2025 (company_pdf): AAK AB Interim report for the fourth quarter and year-end report 2025 <https://storage.mfn.se/050d3c02-0329-45f8-a9bc-8af22bfba3d6/aak-interim-report-q4-2025.pdf>
- AAK-Q3-2026 (company_pdf): AAK AB Interim report for the third quarter 2026 <https://storage.mfn.se/46b85c4c-a56a-40c3-9b38-d9b4ee246267/aak-interim-report-q3-2026.pdf>
- WEB-INVESTING-AAK-Q2-2026 (web): Investing.com, AAK falls 11% after Q2 profit miss on Food Ingredients price pressure <https://www.investing.com/news/earnings/aak-falls-11-after-q2-profit-miss-on-food-ingredients-price-pressure-4797667>
- RERUN-2026-12-08 (other): AAK rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
