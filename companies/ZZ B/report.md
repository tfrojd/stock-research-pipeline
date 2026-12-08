# Zinzino (ZZ B)

Record `ZZ B-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 118.40 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/ZZ B/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 109.8 the price implies after-tax operating profit shrinking from the Q1-Q3 2026 run rate (triage implied growth -0.0435); a 10% return needs 2029 EPS near SEK 11 at an 11x exit. (Written 2026-11-26, at SEK 109.8 and a 10% required return.) |
| 2 | conditional | Results swing with distributor activity and acquired networks; understandable in outline, but network health is not visible from outside. |
| 3 | conditional | Test-based subscription model with a recurring base, but growth is bought by acquiring other direct-sales networks, several of them distressed. |
| 4 | conditional | Candid on Turkey, India and slowing growth; heavy use of share issues and distributor warrants dilutes owners. |
| 5 | conditional | No borrowings and SEK 1,019m cash, but SEK 640m other current liabilities, regulatory exposure of direct sales and reliance on a few distributor organisations. |
| 6 | pass | Base case EPS reaches about SEK 11 in 2029 on SEK 4.0bn net sales at a 14% EBIT margin. |
| 7 | pass | A 1% sales change moves base EPS about 1.8%; the probability mix matters more than any single driver. |
| 8 | conditional | Operating cash flow exceeds profit, but acquisitions paid in new shares bypass the cash-flow statement and goodwill plus intangibles rose to SEK 616m. |
| 9 | stop (valuation) | Weighted value about SEK 106.8 and decision price SEK 91.00 after a 15% margin, against SEK 118.4. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-11-26 analysis, with the same growth, margins and probabilities. Its case against: Zinzino may be at a margin and growth peak that it did not fully earn. Management says the Q3 2026 gross margin gain came primarily from cheaper raw materials as the US dollar weakened, plus sales mix and normalised distributor remuneration. None of these is shown to be durable. Growth leans on acquired direct-sales networks paid for largely in new shares, and at least one came out of Chapter 11. The record puts October 2026 growth at 1%, with North America up 46% and the Nordics, East Europe, South and West Europe and the Baltics all falling. If those regions keep shrinking, the company must keep adding networks just to stand still, and a lower share price makes each share-paid deal more dilutive. From February 2027 It Works! enters the comparison base and that support for reported growth fades. The base scenario still assumes SEK 4,000m of net sales at a 14% EBIT margin, above the 12.3% operating margin reported for FY2025, a year of 51% growth. Slower sales, a currency reversal and higher distributor pay to stop departures could arrive together. The record treats them mostly as separate risks, yet they share one cause: weakening distributor activity. |
| 12 | pass | The Q4 report on 2027-02-25 and the monthly sales reports test organic growth after the It Works! anniversary. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 5.64 | pe 9x | 60.98 |
| base | 45% | 10.79 | pe 9.8x (capped, was 11x) | 114.39 |
| bull | 20% | 16.84 | pe 9.8x (capped, was 14x) | 169.82 |

Exit multiples are capped at 9.8x, the lower of the current P/E and the median of the company's own history. The cap applied to: base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 3000 | 4000 | 5300 |
| EBIT margin, exit year (decimal) | 0.1000 | 0.1400 | 0.1650 |
| Net financial cost, exit year (millions) | 0.0000 | -10 | -15 |
| Cumulative dividends per share to exit (per share) | 7 | 12 | 15 |
| Shares, exit year (scenario-specific) (millions) | 41.5000 | not set | not set |

## Valuation

- Weighted value: SEK 106.78
- Net cash included in that value: SEK 9.36 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 91 (rounded to 1)
- The price used (SEK 118.40) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-11-26 used 30%.
  - uncertainty: Organic growth turned flat in October 2026 and acquired networks make the trend hard to read.
  - irreversibility: Low; no borrowings, though cash is partly owed to distributors and suppliers.
  - information asymmetry: High; the Saele family and Peter Sörensen control most votes and see network data daily.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.55 | x | Operating leverage: incremental margin 25.0% / current EBIT margin 16.1% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.79 | x | Operating leverage at the base exit-year margin: incremental margin 25.0% / 14.0% |
| gamma | net_sales | 1.65 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.48 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.79% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.49% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 7.14% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 5.96% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 106.88 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 106.78) |
| rho | required_return | -1.66% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Direct-sales regulation (earnings claims, pyramid rules) in the US and EU (regulatory): Not forced into the scenarios; a severe ruling would sit below the bear case. Monitored qualitatively.

## Key facts and claims

- net_sales, FY2025: 3172194 SEK thousands [ZZ-Q3-2026 p21]
- net_sales, Q1-Q3 2026: 2637288 SEK thousands [ZZ-Q3-2026 p21]
- operating_profit, Q1-Q3 2026: 424189 SEK thousands [ZZ-Q3-2026 p21]
- operating_profit, FY2025: 409586 SEK thousands [ZZ-Q3-2026 p21]
- eps_basic, Q1-Q3 2026: 8.62 SEK units [ZZ-Q3-2026 p21]
- eps_basic, Q4-2025: 3.41 SEK units [ZZ-YE2025 p35]
- gross_margin_pct, Q1-Q3 2026: 37.40 units [ZZ-Q3-2026 p5]
- cash_and_bank, 2026-09-30: 1019054 SEK thousands [ZZ-Q3-2026 p22]
- other_current_liabilities, 2026-09-30: 640106 SEK thousands [ZZ-Q3-2026 p22]
- goodwill, 2026-09-30: 370038 SEK thousands [ZZ-Q3-2026 p22]
- other_intangible_assets, 2026-09-30: 246256 SEK thousands [ZZ-Q3-2026 p22]
- shares_outstanding, 2026-09-30: 39399346 units [ZZ-Q3-2026 p18]
- warrant_shares_if_exercised, 2026-09-30: 2707571 units [ZZ-Q3-2026 p19]
- new_share_issues_equity, Q1-Q3 2026: 381940 SEK thousands [ZZ-Q3-2026 p23]
- dividends_paid, Q1-Q3 2026: 233317 SEK thousands [ZZ-Q3-2026 p23]
- dividend_per_share, FY2025: 6 SEK units [ZZ-YE2025 p3]
- operating_cash_flow, Q1-Q3 2026: 447 SEK millions [ZZ-Q3-2026 p5]
- itworks_issue_shares, 2026: 1843840 units [ZZ-Q3-2026 p16]
- itworks_issue_price, 2026: 145.62 SEK units [ZZ-Q3-2026 p16]
- group_revenue_october, 2026-10: 328.70 SEK millions [ZZ-OCT2026]
- north_america_revenue_october, 2026-10: 72.20 SEK millions [ZZ-OCT2026]
- FACT: The price is SEK 118.4 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: October 2026 group revenue rose 1% to SEK 328.7m; North America rose 46% while the Nordics fell 20%, East Europe 24%, South and West Europe 13% and the Baltics 33%. [ZZ-OCT2026]
- FACT: The 2026-2028 goal is average sales growth of at least 20% with an EBITDA margin above 11%, and a dividend of at least 50% of net earnings. [ZZ-Q3-2026 p5]
- FACT: It Works! was combined into Zinzino on 2026-01-26 for USD 30m in new B shares, with more than USD 60m of added 2026 revenue expected. [ZZ-YE2025, WEB-NUTRAING-ITWORKS p9]
- FACT: Zurvita's assets were bought after its Chapter 11 process, with Zinzino as debtor-in-possession lender. [ZZ-YE2025 p36]
- FACT: Turkey revenue fell after a major distributor organisation left in 2025. [ZZ-Q3-2026 p8]
- FACT: The gross margin gain in 2026 came partly from lower raw-material costs as the US dollar weakened. [ZZ-Q3-2026 p10]
- FACT: The Saele family and Peter Sörensen together control most of the votes through A shares. [WEB-INDERES-OWNERS]
- FACT: Several US direct-sales companies reported falling revenue in 2025 as distributor participation shrank. [WEB-DSN-2025]
- INFERENCE: Much of 2026 growth is acquired; organic growth in Zinzino's own networks is close to zero or negative from October 2026. [ZZ-OCT2026, ZZ-Q3-2026]
- INFERENCE: Once It Works! laps its first anniversary in February 2027, reported group growth will slow sharply. [ZZ-OCT2026, ZZ-YE2025]
- INFERENCE: Part of the SEK 1,019m cash is matched by SEK 640m of other current liabilities, such as distributor commissions and earn-outs. [ZZ-Q3-2026 p22]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [ZZ-RUN-2026-11-26]
- INFERENCE: Net cash of SEK 9.36 a share is added to each scenario's present value: cash 1,019.1m less debt 0.0m and cash owed to others 640.1m (SEK, 2026-09-30). [ZZ-Q3-2026]
- INFERENCE: No exit P/E above 9.8 is used. The current P/E is 9.8, and the median of its own history is 13. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-11-26 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Organic growth excluding acquisitions; the company does not report it. How to find out: Ask investor relations for revenue from acquired networks in 2026, or rebuild it from the monthly regional sales reports.
- What the SEK 640m of other current liabilities contains (commissions, earn-outs, customer prepayments). How to find out: Annual report 2025 notes on other liabilities and contingent considerations.
- Active distributors and subscription customers over time. How to find out: Annual report and capital-markets presentations; ask investor relations.
- Regulatory or legal proceedings involving the acquired US networks. How to find out: Search US court and FTC records for It Works!, Zurvita, Truvision and Valentus.

## Monitoring (Step 12)

The monthly sales reports are the fastest test. The Q4 report on 2027-02-25 shows whether the October slowdown was a one-off. From February 2027 It Works! is in the comparison base, so reported growth then reflects organic trends.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Organic growth | Monthly sales outside North America grow again in early 2027 | Nordic, Baltic and East European sales keep falling | open |
| North America after the anniversary | Sales stay above the 2026 level after February 2027 | Sales fall once It Works! is in the comparison base | open |
| Gross margin | Stays near 37% as the dollar moves | Falls back toward the 2025 level of 33.5% | open |
| Dilution | Share count grows less than 2% a year | More share-paid acquisitions or warrant issues | open |
| Distributor organisations | No major organisation leaves | A large organisation leaves, as in Turkey | open |
| Cash | Operating cash flow stays above net profit | Cash falls while other current liabilities rise | open |
| Regulation | No action against direct-sales practices in key markets | Regulator or court action involving Zinzino or an acquired network | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 14 % | below 12 | quarter | open | Base case 14% EBIT margin on net sales; Börsdata revenues include other revenue, so compare like with like. |

Triggers:

- report, 2027-02-25
- rerun, 2027-02-25
- news, no date given
- price_below, SEK 91

## Decision for the owner

Step 9 stopped: decision price SEK 91.00 against SEK 118.4 on 2026-12-04. Decide whether Zinzino is on the watchlist with a price trigger at SEK 91.00 and a rerun after the report on 2027-02-25.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Zinzino, close 2026-12-04 (snapshot 2026-12-08)
- ZZ-RUN-2026-11-26 (other): Zinzino pipeline full run v1 (Claude, session), 2026-11-26; scenario inputs in companies/ZZ B/model_inputs.yaml
- ZZ-YE2025 (company_pdf): Zinzino AB (publ) Year-End Report 2025 <https://mb.cision.com/Main/10976/4312176/3950640.pdf>
- ZZ-Q3-2026 (company_pdf): Zinzino AB (publ) Interim Report Q3 2026 <https://mb.cision.com/Main/10976/4425294/4375284.pdf>
- ZZ-OCT2026 (press_release): Zinzino AB (publ): Preliminary sales report October 2026 (2026-11-04), MFN page saved as HTML <https://mfn.se/cis/a/zinzino/zinzino-ab-publ-preliminary-sales-report-october-2026-5c352f49>
- WEB-NUTRAING-ITWORKS (web): NutraIngredients: Zinzino bolsters US presence with $30M It Works! merger (2026-02-11) <https://www.nutraingredients.com/Article/2026/02/11/zinzino-bolsters-us-presence-with-30m-it-works-merger>
- WEB-INDERES-OWNERS (web): Inderes, Zinzino ownership table (undated snapshot) <https://www.inderes.fi/en/companies/Zinzino/ownership>
- WEB-DSN-2025 (web): Direct Selling News: Pivots, pressures and the path ahead (2025-09-16) <https://www.directsellingnews.com/2025/09/16/pivots-pressures-and-the-path-ahead/>
- RERUN-2026-12-08 (other): Zinzino rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
