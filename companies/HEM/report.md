# Hemnet (HEM)

Record `HEM-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 50 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/HEM/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 50.65 the price is about 13 times LTM EPS of SEK 3.81, after earnings fell; the price assumes the platform keeps much of its position (triage implied growth 0.0322). (Written 2026-12-01, at SEK 50.65 and a 10% required return.) |
| 2 | conditional | Drivers are clear (paid listings times ARPL), but the outcome depends on whether agents and sellers keep listing on Hemnet as competitors gain listings, which is hard to judge from outside. |
| 3 | conditional | Brand awareness of 97% among sellers and twice the sessions of the nearest competitor, but the listing moat is weakening: paid listings fell 29.6% in Q3 2026. |
| 4 | conditional | A new board was elected in September 2026 and the buyback paused; management is candid about the pivot but the strategy is changing fast. |
| 5 | conditional | Net debt 717.5 MSEK (1.3 times LTM EBITDA) taken on for buybacks while revenue falls. |
| 6 | pass | Base case EPS about SEK 4.6 in 2029 on SEK 1.3bn net sales at a 42% margin. |
| 7 | conditional | Very high operating leverage: most costs are fixed, so listing volume moves profit far more than sales. |
| 8 | pass | Operating cash flow SEK 340.9m in Jan-Sep 2026; revenue recognition for 'Sell first, pay later' shifts timing. |
| 9 | stop (valuation) | Weighted value about SEK 52.26 and decision price SEK 44.50 after a 15% margin, against SEK 50.00. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: The base case is a recovery presented as stabilisation. It needs net sales of 1300 against LTM 1268.5, yet that LTM figure still contains a Q4 2025 quarter of 348.1, while the latest quarter was 301.5 and falling 17.8%. Since then Hemnet has launched a free listing tier, folded the previous Plus features into Bas at no extra cost, and begun to index agency websites. Each step lowers the reason to pay for a basic listing, and no reported quarter yet shows the effect. Giving away the entry product suggests that full inventory no longer comes to Hemnet by default, which was the basis of its pricing. If paid volume shrinks and ARPL stalls together, the cost base offers little protection: the record uses an 80.0% incremental margin, and Jan-Sep 2026 operating profit fell 38.6% on a 21.9% sales decline. Net debt rose to 717.5 from 516.4 at year-end while SEK 413.6 million went to share repurchases, so the company enters this test with less room. The weighted value also leans on a bull case with sales above the FY2025 peak and an EBIT margin above any full-year level on the cited pages. |
| 12 | pass | The Q4 report on 2027-01-28 shows the first months of free listings and the new agent compensation model. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 2.09 | pe 12x | 24.10 |
| base | 45% | 4.63 | pe 13.1x (capped, was 15x) | 57.56 |
| bull | 20% | 7.30 | pe 13.1x (capped, was 18x) | 89.62 |

Exit multiples are capped at 13.1x, the lower of the current P/E and the median of the company's own history. The cap applied to: base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 900 | 1300 | 1650 |
| EBIT margin, exit year (decimal) | 0.3000 | 0.4200 | 0.5000 |
| Net financial cost, exit year (millions) | 35 | 30 | 25 |
| Cumulative dividends per share to exit (per share) | 2 | 4 | 5.1000 |
| Shares, exit year (scenario-specific) (millions) | 89.4000 | not set | 87 |

## Valuation

- Weighted value: SEK 52.26
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 44.50 (rounded to 0.50)
- The price used (SEK 50) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 30%.
  - uncertainty: High; paid listings fell 29.6% in Q3 2026.
  - irreversibility: Moderate; lost network position is hard to win back.
  - information asymmetry: Moderate; competitor listing shares are reported only by third parties.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.19 | x | Operating leverage: incremental margin 80.0% / current EBIT margin 36.6% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.90 | x | Operating leverage at the base exit-year margin: incremental margin 80.0% / 42.0% |
| gamma | net_sales | 2.52 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.97 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.02% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.92% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 2.52% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 2.41% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 52.19 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 52.26) |
| rho | required_return | -1.85% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.06 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 717.5m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -1.39% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales_ltm, Oct 2025-Sep 2026: 1268.50 SEK millions [HEM-Q3-2026 p1]
- operating_profit_ltm, Oct 2025-Sep 2026: 464 SEK millions [HEM-Q3-2026 p1]
- eps_ltm, Oct 2025-Sep 2026: 3.81 SEK units [HEM-Q3-2026 p1]
- paid_listings_growth_pct, Q3-2026: -29.60 units [HEM-Q3-2026 p1]
- arpl, Q3-2026: 8986 SEK units [HEM-Q3-2026 p1]
- net_debt, 2026-09-30: 717.50 SEK millions [HEM-Q3-2026 p17]
- shares_outstanding, 2026-09-30: 89436236 units [HEM-Q3-2026 p15]
- dividend_per_share, FY2025: 1.90 SEK units [HEM-YE2025 p1]
- FACT: The price is SEK 50 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Hemnet launched a free entry-level listing option on 20 October 2026, will index listings from agency websites, introduced a new agent compensation model on 1 November, and announced a restructuring with SEK 80-85m of annual savings. [HEM-Q3-2026 p2]
- FACT: A new board was elected on 2 September 2026 and the buyback was paused from 14 September. [HEM-Q3-2026 p1]
- FACT: Competing portals showed more listings than Hemnet, and Booli signed a partnership with a large agent chain in 2026. [WEB-REALTID-HEM, WEB-OLM-BOOLI]
- INFERENCE: Hemnet's pricing power over listings is weakening. [HEM-Q3-2026, WEB-REALTID-HEM]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [HEM-RUN-2026-12-01]
- INFERENCE: No net cash is added to the value. Net debt (SEK 717.5m on 2026-09-30). [RERUN-2026-12-08]
- INFERENCE: No exit P/E above 13.1 is used. The current P/E is 13.1, and the median of its own history is 54.1. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Share of Swedish listings on Hemnet versus competitors. How to find out: Third-party listing counts (Booli, Boneo, Hemnet) month by month.
- How the free listing option affects paid conversion. How to find out: Q4 2026 and Q1 2027 reports.

## Monitoring (Step 12)

The Q4 report on 2027-01-28 is the first test of free listings and the new agent compensation model.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Listings | Published and paid listings stabilise in 2027 | Paid listings keep falling after free listings launch | open |
| Agents | More agent chains join partnerships such as 'Under the radar' | Large chains move exclusively to competitors | open |
| Restructuring | SEK 80-85m of savings show in costs | Costs stay flat | open |
| Debt | Net debt falls with the buyback paused | Net debt/EBITDA rises above 2x | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Paid listings growth | `company report (paid listings)` | >= -10 % | below -25 | quarter | open | Q3 2026 was -29.6%; Börsdata has no listings field. |

Triggers:

- report, 2027-01-28
- rerun, 2027-01-28
- news, no date given
- price_below, SEK 44.50

## Decision for the owner

Step 9 stopped: decision price SEK 44.50 against SEK 50.00 on 2026-12-04. Decide whether Hemnet is on the watchlist with a price trigger at SEK 44.50 and a rerun after the report on 2027-01-28.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Hemnet, close 2026-12-04 (snapshot 2026-12-08)
- HEM-RUN-2026-12-01 (other): Hemnet pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/HEM/model_inputs.yaml
- HEM-YE2025 (company_pdf): Hemnet Group AB (publ) Quarterly report Q4 2025 (January-December 2025) <https://storage.mfn.se/829de8ce-642f-4286-b129-9697ed025da0/hemnet-quarterly-report-q4-2025-eng.pdf>
- HEM-Q3-2026 (company_pdf): Hemnet Group AB (publ) Quarterly report Q3 2026 <https://storage.mfn.se/756c70d9-d5ab-418d-b1be-c0392061788f/hemnet-quarterly-report-q3-2026-eng.pdf>
- WEB-REALTID-HEM (web): Realtid: Konkurrenterna visar fler annonser än Hemnet – trendbrott <https://www.realtid.se/fastigheter/konkurrenterna-visar-fler-annonser-an-hemnet-trendbrott/>
- WEB-OLM-BOOLI (web): Online Marketplaces: Swedish challenger Booli secures powerful partnership ahead of Hemnet showdown <https://www.onlinemarketplaces.com/articles/swedish-challenger-booli-secures-powerful-partnership-ahead-of-hemnet-showdown/>
- RERUN-2026-12-08 (other): Hemnet rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
