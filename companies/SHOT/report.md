# Scandic Hotels (SHOT)

Record `SHOT-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 109.40 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/SHOT/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 106.4 the price is about 17 times LTM EPS excluding IFRS 16 (SEK 6.13); the IFRS figures (FCF yield 25.62 in the screen) overstate cash returns because rent sits in financing. (Written 2026-12-01, at SEK 106.4 and a 10% required return.) |
| 2 | conditional | Drivers are clear (occupancy, room rates, rent, staff costs) but results depend on the hotel cycle and on integrating Dalata's 57 hotels. |
| 3 | conditional | Largest Nordic hotel operator with a strong brand and distribution, but asset-light on leases: rents are fixed or partly fixed, so operating leverage is high. |
| 4 | pass | Reports clear IFRS 16 and non-IFRS 16 figures; dividend about 53% of net profit; the Dalata deal was stepped (management agreement in 2025, purchase in 2026). |
| 5 | conditional | Lease liabilities of SEK 45bn on the balance sheet and new loans for Dalata; a demand shock with fixed rents hits equity fast. |
| 6 | pass | Base case EPS about SEK 7.3 in 2029 on SEK 30bn net sales at a 7.5% pre-IFRS 16 EBIT margin. |
| 7 | conditional | Operating leverage about 4.7x: a 1% sales change moves base EPS about 5%; this is the main sensitivity. |
| 8 | conditional | Free cash flow SEK 1,004m Jan-Sep 2026 on Scandic's definition; IFRS cash flow excludes rent, so cash quality must be read on the non-IFRS 16 basis. |
| 9 | stop (valuation) | Weighted value about SEK 94.51 and decision price SEK 80.00 after a 15% margin, against SEK 109.4. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: Scandic goes from net cash (interest-bearing net debt of SEK -648m) to an assumed SEK 5.7bn of net debt to acquire leased hotel operations whose revenue and profit the record lists as unknown. The base case still assumes the combined group earns a 7.5% pre-IFRS 16 EBIT margin on SEK 30bn of sales, against LTM sales of SEK 23,140m. Growth has not reliably reached the bottom line: in 2025 organic growth was 3.9 percent and occupancy rose, yet adjusted EBITDA fell to SEK 2,425m from 2,495m and EPS excluding IFRS 16 fell to 4.93 from 5.23. The LTM base is flattered by a strong summer: Q3 2026 alone gave SEK 828m of the 1,314m LTM net profit excluding IFRS 16. Total equity is SEK 3,742m beneath about SEK 45bn of lease liabilities, measured before Dalata was consolidated. If demand softens while Dalata is being integrated, rents, staff costs and new interest all fall on a thin margin. The bear case understates this, because its margin is milder than the record's own operating leverage implies. Even the base value of about SEK 95 is below the SEK 106.4 price, so the price already needs more than the base case. |
| 12 | pass | The Q4 report on 2027-02-17 shows the first Dalata quarter and the dividend. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 3.69 | pe 12x | 42.88 |
| base | 50% | 7.27 | pe 15x | 102.77 |
| bull | 20% | 9.71 | pe 16.7x (capped, was 17x) | 151.32 |

Exit multiples are capped at 16.7x, the lower of the current P/E and the median of the company's own history. The cap applied to: bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 26000 | 30000 | 32000 |
| EBIT margin, exit year (decimal) | 0.0500 | 0.0750 | 0.0900 |
| Net financial cost, exit year (millions) | 300 | 280 | 250 |
| Cumulative dividends per share to exit (per share) | 3.8000 | 6.4000 | 8 |

## Valuation

- Weighted value: SEK 94.51
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 80 (rounded to 1)
- The price used (SEK 109.40) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 25%.
  - uncertainty: Moderate; demand is cyclical and Dalata is new.
  - irreversibility: Moderate; long lease commitments cannot be cut quickly.
  - information asymmetry: Low to moderate; occupancy and RevPAR are reported quarterly.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 4.67 | x | Operating leverage: incremental margin 35.0% / current EBIT margin 7.5% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 4.67 | x | Operating leverage at the base exit-year margin: incremental margin 35.0% / 7.5% |
| gamma | net_sales | 7.87 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 3.50 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 5.33% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 5.16% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 15.23% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 14.73% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 93.95 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 94.51) |
| rho | required_return | -1.86% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.15 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 5700m x floating share 70% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -2.03% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales_ltm, Oct 2025-Sep 2026: 23140 SEK millions [SHOT-Q3-2026 p2]
- net_profit_excl_ifrs16_ltm, Oct 2025-Sep 2026: 1314 SEK millions [SHOT-Q3-2026 p2]
- eps_excl_ifrs16_ltm, Oct 2025-Sep 2026: 6.13 SEK units [SHOT-Q3-2026 p2]
- eps_ifrs_ltm, Oct 2025-Sep 2026: 3.81 SEK units [SHOT-Q3-2026 p2]
- adjusted_ebitda_ltm, Oct 2025-Sep 2026: 2744 SEK millions [SHOT-Q3-2026 p2]
- interest_bearing_net_debt, 2026-09-30: -648 SEK millions [SHOT-Q3-2026 p2]
- lease_liabilities_noncurrent, 2026-09-30: 42163 SEK millions [SHOT-Q3-2026 p21]
- rooms, 2026-09-30: 68853 units [SHOT-Q3-2026 p2]
- revpar, Q3-2026: 1031 SEK units [SHOT-Q3-2026 p2]
- occupancy_pct, Q3-2026: 75.50 units [SHOT-Q3-2026 p2]
- free_cash_flow, Jan-Sep 2026: 1004 SEK millions [SHOT-Q3-2026 p2]
- dividend_per_share, FY2025: 2.60 SEK units [SHOT-Q4-2025 p2]
- shares, Q3-2026: 215127300 units [SHOT-Q3-2026 p20]
- FACT: The price is SEK 109.4 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Scandic completed the purchase of Dalata's hotel operations (57 hotels, about 12,500 rooms, pipeline of about 1,600 rooms) on 2026-11-02 for about EUR 500m, financed with existing cash and loans. [SHOT-Q3-2026 p2]
- FACT: Scandic secured a new SEK 7.5bn financing framework in Q3 2026 and agreed a strategic partnership with Hilton after the quarter. [SHOT-Q3-2026 p2]
- FACT: The rise in rooms at period end to 68,853 from 55,868 mainly reflects taking over operations of Dalata's hotels. [SHOT-Q3-2026 p2]
- ASSUMPTION: The net debt after the Dalata purchase is about SEK 5.7bn excluding leases. [SHOT-RUN-2026-12-01]
- ASSUMPTION: Scenario sales, pre-IFRS 16 margins, multiples and dividends are Claude's estimates. [SHOT-RUN-2026-12-01]
- INFERENCE: No net cash is added to the value. Net cash of SEK 648m on 2026-09-30 is committed to the Dalata purchase, which is mostly funded with new loans. [RERUN-2026-12-08]
- INFERENCE: No exit P/E above 16.7 is used. The current P/E is 28.7, and the median of its own history is 16.7. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Dalata's revenue and profit contribution and the final acquisition financing. How to find out: Q4 2026 report on 2027-02-17 and the acquisition documents.
- Share of fixed versus turnover-based rents. How to find out: Annual report 2025, lease note.

## Monitoring (Step 12)

The Q4 report on 2027-02-17 is the first with Dalata consolidated and shows the new debt level.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Dalata integration | Dalata hotels reach Scandic margins within two years | Integration costs or weak Irish and UK demand | open |
| Debt | Interest-bearing net debt / adjusted EBITDA stays below 2x | Leverage rises above target | open |
| Occupancy | Occupancy holds near 65% for the full year | Falls with weaker demand | open |
| Dividend | Payout near 50% of net profit | Dividend cut to fund growth | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| RevPAR growth | `company report (RevPAR)` | >= 0.00 % | - | quarter | open | Year-on-year RevPAR change from the company report; Börsdata has no RevPAR field. |

Triggers:

- report, 2027-02-17
- rerun, 2027-02-17
- price_below, SEK 80

## Decision for the owner

Step 9 stopped: decision price SEK 80.00 against SEK 109.4 on 2026-12-04. Decide whether Scandic Hotels is on the watchlist with a price trigger at SEK 80.00 and a rerun after the report on 2027-02-17.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Scandic Hotels, close 2026-12-04 (snapshot 2026-12-08)
- SHOT-RUN-2026-12-01 (other): Scandic pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/SHOT/model_inputs.yaml
- SHOT-Q4-2025 (company_pdf): Scandic Hotels Group AB Interim report for the fourth quarter 2025 (January-December) <https://mb.cision.com/Main/13379/4309122/3939701.pdf>
- SHOT-Q3-2026 (company_pdf): Scandic Hotels Group AB Delårsrapport januari-september 2026 <https://mb.cision.com/Main/13379/4422203/4364507.pdf>
- RERUN-2026-12-08 (other): Scandic Hotels rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
