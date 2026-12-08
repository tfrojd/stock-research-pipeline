# Veteranpoolen (VPAB B)

Record `VPAB B-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 53.70 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/VPAB B/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 53.3 the market value is about SEK 1.1bn with SEK 95m net cash and no debt; the price implies modest growth (triage implied growth 0.0365) for a company growing sales 14% in Q1-Q3 2026. (Written 2026-11-26, at SEK 53.30 and a 10% required return.) |
| 2 | pass | Drivers are hours sold to private and business customers, the supply of working pensioners and tax rules (RUT, ROT, employer fees). |
| 3 | conditional | A clear niche (about 13,000 veterans, 64 local units) with a capital-light franchise model, but low entry barriers and demand that leans on tax deductions. |
| 4 | pass | Candid about weak private demand and the ROT effect; dividends follow cash; incentive warrants are priced at market value and struck at 130% of the share price. |
| 5 | conditional | No borrowings and equity ratio 43.5%, but profit depends on political rules for RUT, ROT and pension-age employer fees. |
| 6 | pass | Base case EPS about SEK 3.7 in 2029 on SEK 880m net sales at an 11% margin. |
| 7 | pass | Low operating leverage (about 1.4x); the margin matters most: 1 pt of margin moves base EPS about 9%. |
| 8 | pass | Operating cash flow 67.3m against profit 58.0m in 2025; almost no capitalised costs; no adjusted metrics. |
| 9 | stop (valuation) | Weighted value about SEK 54.62 and decision price SEK 46.50 after a 15% margin, against SEK 53.70. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-11-26 analysis, with the same growth, margins and probabilities. Its case against: Growth has stopped turning into profit. In Q3 2026 net sales rose 10.2% but operating profit was 28,239 kkr against 28,196 kkr, the margin fell from 14.5% to 13.2%, and EPS before dilution fell from 1.07 from 1.12 a year earlier (VPAB-Q3-2026 p.2). The CEO names higher employer fees, a private segment below expectations and declining craft services (p.3). Much of the growth came from business customers, which is staffing work exposed to the economic cycle, yet the record's risk list has no cyclical risk. FY2025, the anchor for the 11% base margin, may itself be flattered by customers rushing orders into autumn 2025 before the ROT cut. Q4 2026 must be measured against that same period. The base scenario still assumes sales of SEK 880m with no margin loss, and dividends that average more than the SEK 3.20 just paid, which already exceeded FY2025 EPS of 2.90. Below the parent sits a thin franchise layer: average franchisee operating profit was SEK 342,000 in 2025 (VPAB-AR2025 p.2). If franchisees are squeezed by the same fees and weak private demand, the parent may have to give up margin to keep the network intact. |
| 12 | pass | The year-end report on 2027-02-25 tests private-customer demand and the 2027 tax rules. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 25% | 2.45 | pe 11x | 33.43 |
| base | 50% | 3.66 | pe 14x | 56.56 |
| bull | 25% | 4.33 | pe 15.6x (capped, was 16x) | 71.91 |

Exit multiples are capped at 15.6x, the lower of the current P/E and the median of the company's own history. The cap applied to: bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 720 | 880 | 990 |
| EBIT margin, exit year (decimal) | 0.0900 | 0.1100 | 0.1200 |
| Net financial cost, exit year (millions) | -0.8000 | -0.8000 | -0.8000 |
| Cumulative dividends per share to exit (per share) | 5.3000 | 7 | 8 |
| Shares, exit year (scenario-specific) (millions) | not set | not set | 21.8000 |

## Valuation

- Weighted value: SEK 54.62
- Net cash included in that value: SEK 4.54 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 46.50 (rounded to 0.50)
- The price used (SEK 53.70) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-11-26 used 25%.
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
| delta | net_sales | 1.36% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.09% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 9.09% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 7.28% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 54.23 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 54.62) |
| rho | required_return | -1.65% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 53.7 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: About 15% of Veteranpoolen's activity is ROT services; the ROT deduction fell back to 30% from 2026. [VPAB-AR2025 p3]
- FACT: RUT stays at 50% of labour costs in 2026, with a combined ROT and RUT cap of SEK 75,000 per person and year. [WEB-HEMNET-ROTRUT]
- FACT: From 2026 full employer fees apply to staff who turn 67 during the year, which raised costs for part of the veteran workforce. [VPAB-Q3-2026 p3]
- FACT: Private-customer demand in Q3 2026 fell short of the company's expectations, and craft services declined after customers pulled orders into autumn 2025 ahead of the ROT cut. [VPAB-Q3-2026 p3]
- FACT: International expansion (Seniorstyrken in Denmark) cost about SEK 5m in Q1-Q3 2026. [VPAB-Q3-2026 p3]
- FACT: The 2026 dividend of SEK 67.1m was paid in the same period as SEK 36.9m of new equity from the warrant programme. [VPAB-Q3-2026 p15]
- INFERENCE: Political tax rules are the largest single swing factor for private-customer demand. [VPAB-AR2025, VPAB-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [VPAB-RUN-2026-11-26]
- INFERENCE: Net cash of SEK 4.54 a share is added to each scenario's present value: cash 95.3m less debt 0.0m and cash owed to others 0.0m (SEK, 2026-09-30). [VPAB-Q3-2026]
- INFERENCE: No exit P/E above 15.6 is used. The current P/E is 17.3, and the median of its own history is 15.6. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-11-26 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Split of net sales between private (RUT, ROT) and business customers. How to find out: Ask investor relations; the annual report gives only the ROT share of activity.
- How the government formed after the September 2026 election treats RUT, ROT and employer fees for pensioners. How to find out: Read the budget bill for 2027 and any spring amendment budget.
- Franchise fee terms and how they split each assignment's margin. How to find out: Annual report notes; ask investor relations.
- Q4 2025 figures from a year-end report (not found on MFN). How to find out: Company website investor page.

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
- price_below, SEK 46.50

## Decision for the owner

Step 9 stopped: decision price SEK 46.50 against SEK 53.70 on 2026-12-04. Decide whether Veteranpoolen is on the watchlist with a price trigger at SEK 46.50 and a rerun after the report on 2027-02-25.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Veteranpoolen, close 2026-12-04 (snapshot 2026-12-08)
- VPAB-RUN-2026-11-26 (other): Veteranpoolen pipeline full run v1 (Claude, session), 2026-11-26; scenario inputs in companies/VPAB B/model_inputs.yaml
- VPAB-Q3-2026 (company_pdf): Veteranpoolen AB (publ) Delårsrapport januari-september 2026 <https://mb.cision.com/Main/16740/4427025/4381836.pdf>
- VPAB-AR2025 (company_pdf): Veteranpoolen AB Årsredovisning och koncernredovisning 2025 <https://mb.cision.com/Main/16740/4348505/4092758.pdf>
- WEB-HEMNET-ROTRUT (web): Hemnet: Så fungerar ROT- och RUT-avdraget 2026 (2026-06-09) <https://www.hemnet.se/artiklar/guider/2026/06/09/sa-fungerar-rot-och-rut-avdraget-2026>
- RERUN-2026-12-08 (other): Veteranpoolen rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
