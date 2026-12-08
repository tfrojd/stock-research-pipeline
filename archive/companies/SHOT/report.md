# Scandic Hotels (SHOT)

Record `SHOT-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 106.40 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `efd2d22357`, workbook `companies/SHOT/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 106.4 the price is about 17 times LTM EPS excluding IFRS 16 (SEK 6.13); the IFRS figures (FCF yield 25.62 in the screen) overstate cash returns because rent sits in financing. |
| 2 | conditional | Drivers are clear (occupancy, room rates, rent, staff costs) but results depend on the hotel cycle and on integrating Dalata's 57 hotels. |
| 3 | conditional | Largest Nordic hotel operator with a strong brand and distribution, but asset-light on leases: rents are fixed or partly fixed, so operating leverage is high. |
| 4 | pass | Reports clear IFRS 16 and non-IFRS 16 figures; dividend about 53% of net profit; the Dalata deal was stepped (management agreement in 2025, purchase in 2026). |
| 5 | conditional | Lease liabilities of SEK 45bn on the balance sheet and new loans for Dalata; a demand shock with fixed rents hits equity fast. |
| 6 | pass | Base case EPS about SEK 7.3 in 2029 on SEK 30bn net sales at a 7.5% pre-IFRS 16 EBIT margin. |
| 7 | conditional | Operating leverage about 4.7x: a 1% sales change moves base EPS about 5%; this is the main sensitivity. |
| 8 | conditional | Free cash flow SEK 1,004m Jan-Sep 2026 on Scandic's definition; IFRS cash flow excludes rent, so cash quality must be read on the non-IFRS 16 basis. |
| 9 | stop (valuation) | Weighted value about SEK 88 and decision price SEK 66 after a 25% margin, against SEK 106.4. |
| 10 | pass | Red team complete (separate call, fresh context): Scandic goes from net cash (interest-bearing net debt of SEK -648m) to an assumed SEK 5.7bn of net debt to acquire leased hotel operations whose revenue and profit the record lists as unknown. The base case still assumes the combined group earns a 7.5% pre-IFRS 16 EBIT margin on SEK 30bn of sales, against LTM sales of SEK 23,140m. Growth has not reliably reached the bottom line: in 2025 organic growth was 3.9 percent and occupancy rose, yet adjusted EBITDA fell to SEK 2,425m from 2,495m and EPS excluding IFRS 16 fell to 4.93 from 5.23. The LTM base is flattered by a strong summer: Q3 2026 alone gave SEK 828m of the 1,314m LTM net profit excluding IFRS 16. Total equity is SEK 3,742m beneath about SEK 45bn of lease liabilities, measured before Dalata was consolidated. If demand softens while Dalata is being integrated, rents, staff costs and new interest all fall on a thin margin. The bear case understates this, because its margin is milder than the record's own operating leverage implies. Even the base value of about SEK 95 is below the SEK 106.4 price, so the price already needs more than the base case. |
| 12 | pass | The Q4 report on 2027-02-17 shows the first Dalata quarter and the dividend. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 3.69 | pe 12x | 39.81 |
| base | 50% | 7.27 | pe 15x | 95.27 |
| bull | 20% | 9.71 | pe 17x | 142.60 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 26000 | 30000 | 32000 |
| EBIT margin, exit year (decimal) | 0.0500 | 0.0750 | 0.0900 |
| Net financial cost, exit year (millions) | 300 | 280 | 250 |
| Cumulative dividends per share to exit (per share) | 3.8000 | 6.4000 | 8 |

## Valuation

- Weighted value: SEK 88.10
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 66 (rounded to 1)
- The price used (SEK 106.40) is above the decision price.
- Margin of safety rationale: One 25% margin on final value. Fixed rents and new acquisition debt create high operating leverage to the hotel cycle; the Dalata integration adds execution risk.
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
| delta | net_sales | 5.14% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 15.23% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 14.68% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 87.69 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 88.10) |
| rho | required_return | -1.80% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 106.4 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: Scandic completed the purchase of Dalata's hotel operations (57 hotels, about 12,500 rooms, pipeline of about 1,600 rooms) on 2026-11-02 for about EUR 500m, financed with existing cash and loans. [SHOT-Q3-2026 p2]
- FACT: Scandic secured a new SEK 7.5bn financing framework in Q3 2026 and agreed a strategic partnership with Hilton after the quarter. [SHOT-Q3-2026 p2]
- FACT: The rise in rooms at period end to 68,853 from 55,868 mainly reflects taking over operations of Dalata's hotels. [SHOT-Q3-2026 p2]
- ASSUMPTION: The net debt after the Dalata purchase is about SEK 5.7bn excluding leases. [SHOT-RUN-2026-12-01]
- ASSUMPTION: Scenario sales, pre-IFRS 16 margins, multiples and dividends are Claude's estimates. [SHOT-RUN-2026-12-01]

## Unknowns

- Dalata's revenue and profit contribution and the final acquisition financing. How to find out: Q4 2026 report on 2027-02-17 and the acquisition documents.
- Share of fixed versus turnover-based rents. How to find out: Annual report 2025, lease note.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Scandic goes from net cash (interest-bearing net debt of SEK -648m) to an assumed SEK 5.7bn of net debt to acquire leased hotel operations whose revenue and profit the record lists as unknown. The base case still assumes the combined group earns a 7.5% pre-IFRS 16 EBIT margin on SEK 30bn of sales, against LTM sales of SEK 23,140m. Growth has not reliably reached the bottom line: in 2025 organic growth was 3.9 percent and occupancy rose, yet adjusted EBITDA fell to SEK 2,425m from 2,495m and EPS excluding IFRS 16 fell to 4.93 from 5.23. The LTM base is flattered by a strong summer: Q3 2026 alone gave SEK 828m of the 1,314m LTM net profit excluding IFRS 16. Total equity is SEK 3,742m beneath about SEK 45bn of lease liabilities, measured before Dalata was consolidated. If demand softens while Dalata is being integrated, rents, staff costs and new interest all fall on a thin margin. The bear case understates this, because its margin is milder than the record's own operating leverage implies. Even the base value of about SEK 95 is below the SEK 106.4 price, so the price already needs more than the base case.

Challenges:

- INFERENCE: The bear case is milder than the record's own sensitivity. With a 35.0% incremental margin, the -10% sales shock from a 7.5% margin already gives an EBIT margin below the bear's 5%. Bear sales of 26,000 are more than 10% below base sales of 30,000, so the bear margin should be lower still if the gap is lost demand. The bull margin of 9% is roughly in line with the same leverage, so the inconsistency flatters only the downside. If the gap instead reflects a smaller Dalata contribution, the record should say so. The bear margin should move down or be justified. [SHOT-RUN-2026-12-01]
- FACT: The base rationale says the pre-IFRS 16 margin stays 'near the LTM level', but no fact in the record and no cited page states an LTM pre-IFRS 16 EBIT. Page 2 gives adjusted EBITDA (2,744, margin 11.9%) and net profit excluding IFRS 16 (1,314). Page 20 gives only IFRS operating profit (2,900). The 7.5% anchor may be reasonable, but it cannot be checked from the evidence supplied, and every scenario and the operating leverage figure depend on it. [SHOT-Q3-2026 p2]
- INFERENCE: The debt check confirms the thesis if net debt / adjusted EBITDA stays below 2x. The record's own net debt assumption of SEK 5.7bn is already more than two times LTM adjusted EBITDA of SEK 2,744m before any Dalata contribution. Passing therefore depends on Dalata's earnings, which the record lists as unknown. The record also gives no bridge from net debt of -648 and a price of about EUR 500m to SEK 5.7bn, so the debt figure could be wrong in either direction. [SHOT-Q3-2026, SHOT-RUN-2026-12-01 p2]
- INFERENCE: The lease exposure is a pre-deal number. The SEK 45bn is the 30 September 2026 balance (42,163 non-current plus 2,867 current), while Dalata's operations were consolidated from 2 November. The Q4 2025 report says the carve-out separates Dalata's property business from its hotel operations, so the acquired hotels probably come with rent obligations. The record names integration and loans as deal risks but never says lease commitments are likely to rise. Their size and terms are UNKNOWN in the input. [SHOT-Q3-2026, SHOT-Q4-2025 p21]
- INFERENCE: The 35.0% incremental margin has no cited source and the reported history is unstable. In 2025 net sales rose to 22,289 from 21,959 while adjusted EBITDA fell to 2,425 from 2,495. In January-September 2026 sales rose to 17,564 from 16,713 and adjusted EBITDA rose strongly to 2,231 from 1,912. Cost inflation and timing appear to matter as much as volume. A single leverage ratio gives false precision to the sensitivity the record calls its main one. [SHOT-Q4-2025, SHOT-Q3-2026 p2]
- UNKNOWN: Room counts and sales are on different bases. The 68,853 rooms already include Dalata hotels run under a management agreement since November 2025, and year-end 2025 already showed 68,592. Their hotel revenue is consolidated only from 2 November 2026. 'Dalata adds about a fifth to rooms' therefore describes growth already in the room count and does not support a sales figure. LTM profit may also include management fees that disappear on consolidation. The cited pages do not disclose them. [SHOT-Q3-2026, SHOT-Q4-2025 p2]
- INFERENCE: The next checkpoint is weaker than the record suggests. Step 12 says the 2027-02-17 report shows the first Dalata quarter, but consolidation began on 2 November, so it covers only part of a quarter. Q4 is also seasonally thin: Q4 2025 net profit excluding IFRS 16 was SEK 181m, against 828m in Q3 2026. The only numeric check, RevPAR growth at or above zero, will be distorted by Dalata's mix and currency unless measured like for like. It can also pass while margins fall, as in 2025. [SHOT-Q3-2026, SHOT-Q4-2025 p2]
- INFERENCE: The record may also be too cautious. January-September 2026 EPS excluding IFRS 16 rose to 5.27 from 4.09, and the Q3 adjusted EBITDA margin rose to 19.3 from 17.1. Base EPS of about 7.3 is a modest step up from LTM 6.13, given an acquisition of about EUR 500m and a few percent of yearly RevPAR growth. The base also cuts the multiple to 15 from about 17 without a stated reason. If Dalata earns well above its financing cost, base EPS should move up. The evidence to settle this is missing. [SHOT-Q3-2026, SHOT-RUN-2026-12-01 p2]

- Weakest assumption: The combined group, including Dalata's 57 hotels, earns a 7.5% pre-IFRS 16 EBIT margin on SEK 30bn of sales in the exit year. By the record's own sensitivity, one point of EBIT margin moves weighted value by almost 15%, far more than one point of required return. Yet the margin is tagged as Claude's estimate, the LTM figure it is anchored to is not on any cited page, and Dalata's revenue and profit are listed as unknown. The split between fixed and turnover-based rents, which decides how the margin behaves in a downturn, is also unknown. The assumption extends a strong LTM period for the old perimeter to a different business in Ireland and the UK. How to test it: Add LTM pre-IFRS 16 EBIT as a sourced fact from the company's IFRS 16 reconciliation. Obtain Dalata's revenue, rent and EBITDA from the acquisition documents or pro forma disclosure. Then track the Other Europe segment, where Dalata is consolidated, over several quarters including a summer, and compare its margin with the old perimeter. Take the rent split from the lease note in the 2025 annual report.
- Scenario probabilities: should change (more spread). Half the weight sits on a base case whose sales and margin depend on two items the record lists as unknown: Dalata's contribution and the fixed share of rents. That does not support so much confidence in the middle. The evidence points both ways: 2025 showed profit falling despite organic growth, while January-September 2026 showed strong profit growth. Some weight should move from base to both tails. The record's own test shows this barely changes weighted value (88.10 to about 87.69), so the probabilities are not the main fault. The larger fault is the bear inputs: the bear margin looks too mild for the stated operating leverage, and correcting it would matter more than reweighting.

What would end the thesis:

- Interest-bearing net debt / adjusted EBITDA is reported above 2x once a full year of Dalata earnings is included, showing that the acquired profit does not carry the debt taken on. Where to see it: Key ratios table on page 2 of the interim reports, from the first report with a full twelve months of Dalata.
- Rolling twelve-month EPS excluding IFRS 16 falls below the FY2025 level of SEK 4.93 with Dalata consolidated, meaning the larger group earns less per share than before the deal. Where to see it: Key ratios table in the interim reports, rolling twelve-month column, earnings per share excluding IFRS 16.
- Like-for-like RevPAR grows but the group's pre-IFRS 16 EBIT margin still falls clearly below 7.5% over a rolling twelve months, repeating the 2025 pattern of growth without profit. Where to see it: RevPAR and organic growth disclosure together with the IFRS 16 reconciliation in the interim reports.
- Occupancy falls year on year for two quarters in a row on the old perimeter while rent and staff costs do not fall with sales, confirming that the cost base is as fixed as the bear case fears. Where to see it: Segment occupancy figures and the rent and personnel cost lines in the consolidated income statement.
- The company writes down acquired Dalata assets, reports large integration items, or cuts the dividend below SEK 2.60 per share to protect the balance sheet. Where to see it: Items affecting comparability and impairment lines in the income statement, and the Board's dividend proposal in the Q4 report.
- In the other direction: rolling EPS excluding IFRS 16 passes the base exit-year level of about SEK 7.3 well before the exit year without a one-off gain, showing that the cautious valuation is wrong. Where to see it: Key ratios table in the 2027 interim reports, rolling twelve-month column, checked against items affecting comparability.

Numbers in this review that were not found in its input, to be checked by hand: 11.9, 5.27, 4.09, 19.3, 17.1.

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
- price_below, SEK 66

## Decision for the owner

Step 9 stopped: decision price SEK 66 against SEK 106.4 on 2026-11-30. Decide whether Scandic goes on the watchlist with a price trigger at SEK 66 and a rerun after the Q4 report on 2027-02-17.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Scandic Hotels, close 2026-11-30 (snapshot 2026-12-01)
- SHOT-RUN-2026-12-01 (other): Scandic pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/SHOT/model_inputs.yaml
- SHOT-Q4-2025 (company_pdf): Scandic Hotels Group AB Interim report for the fourth quarter 2025 (January-December) <https://mb.cision.com/Main/13379/4309122/3939701.pdf>
- SHOT-Q3-2026 (company_pdf): Scandic Hotels Group AB Delårsrapport januari-september 2026 <https://mb.cision.com/Main/13379/4422203/4364507.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
