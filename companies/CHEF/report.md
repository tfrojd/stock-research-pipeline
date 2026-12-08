# Cheffelo (CHEF)

Record `CHEF-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 80 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/CHEF/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 80.5 the price is about 12.1 times LTM EPS of SEK 6.65 after falling from SEK 121.4 (2026-07-31); the price may assume that customer losses continue. (Written 2026-12-01, at SEK 80.50 and a 10% required return.) |
| 2 | conditional | Drivers are active customers, order value and marketing cost per new customer; whether the Q3 2026 fall in acquisitions is temporary cannot be judged yet. |
| 3 | conditional | Meal kits have low switching costs and high churn (cohort chart, p2); contribution margin rose to 31.5% LTM but the moat is thin. |
| 4 | pass | The CEO names the controllable causes of weaker acquisition (checkout rebuild, brand refresh) and keeps the stated 7-9% growth and EBIT margin targets. |
| 5 | pass | Net cash of about SEK 152m excluding leases; the business is small (13.0m shares) and seasonal. |
| 6 | pass | Base case EPS about SEK 7.3 in 2029 on SEK 1.5bn net sales at an 8% EBIT margin. |
| 7 | pass | Contribution margin about 31%: each SEK 100m of sales is about SEK 20m of EBIT at the assumed incremental margin; customer volume is the main lever. |
| 8 | pass | Operating cash flow LTM SEK 146m above EBIT of SEK 117m; few adjustments. |
| 9 | stop (valuation) | Weighted value about SEK 67.14 and decision price SEK 57.00 after a 15% margin, against SEK 80.00. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: The base case needs growth and a near-record margin together, and the source pages suggest they pull against each other. Q3 2026 contribution margin rose partly because the prior year carried higher discount costs tied to customer acquisition. This year new customers fell 34% and those costs eased. Rebuilding the customer base probably means paying for discounts and marketing again. Growth in 2025 was helped by the SAS EuroBonus partnership and new delivery areas in Norway, and neither had a comparable successor in 2026. Q3 deliveries fell 1.8%, so growth came from a 10.1% higher average order value, part of it currency. New customers also pause faster than established ones, so weak acquisition reaches sales quickly. Meanwhile fulfilment cost per delivery rose 9.9%, with early effects only from August. The EBIT margin was 3.9% in 2024 and 6.2% in 2025, so the 8.9% LTM level has little history behind it. The record itself calls the moat thin, yet gives its largest weight to a business that keeps about 8% for years while growing faster than it does now. If order value stalls before customer numbers recover, sales and margin would weaken together. |
| 12 | pass | The Q4 report on 2027-02-17 shows active customers and the 2026 dividend proposal. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 3.79 | pe 7.4x (capped, was 10x) | 43.25 |
| base | 50% | 7.28 | pe 7.4x (capped, was 12x) | 72.26 |
| bull | 20% | 9.80 | pe 7.4x (capped, was 14x) | 90.19 |

Exit multiples are capped at 7.4x, the lower of the current P/E and the median of the company's own history. The cap applied to: bear, base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 1250 | 1500 | 1700 |
| EBIT margin, exit year (decimal) | 0.0500 | 0.0800 | 0.0950 |
| Net financial cost, exit year (millions) | 0.0000 | 0.0000 | 0.0000 |
| Cumulative dividends per share to exit (per share) | 7 | 13.5000 | 15 |

## Valuation

- Weighted value: SEK 67.14
- Net cash included in that value: SEK 11.71 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 57 (rounded to 0.50)
- The price used (SEK 80) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 25%.
  - uncertainty: High; active customers -9.0% in Q3 2026.
  - irreversibility: Low; net cash.
  - information asymmetry: Moderate; small company with limited coverage.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.25 | x | Operating leverage: incremental margin 20.0% / current EBIT margin 8.9% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2.50 | x | Operating leverage at the base exit-year margin: incremental margin 20.0% / 8.0% |
| gamma | net_sales | 2.61 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 2.02 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.50% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.74% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 12.50% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 8.69% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 66.59 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 67.14) |
| rho | required_return | -1.41% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | 0.09 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt -152m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | 1.27% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales_ltm, Oct 2025-Sep 2026: 1317466 SEK thousands [CHEF-Q3-2026 p1]
- ebit_ltm, Oct 2025-Sep 2026: 117106 SEK thousands [CHEF-Q3-2026 p1]
- eps_ltm, Oct 2025-Sep 2026: 6.65 SEK units [CHEF-Q3-2026 p1]
- active_customers_thousands, Q3-2026: 77.50 units [CHEF-Q3-2026 p1]
- cash_and_equivalents, 2026-09-30: 155827 SEK thousands [CHEF-Q3-2026 p14]
- dividend_per_share, FY2025: 7.05 SEK units [CHEF-YE2025 p1]
- FACT: The price is SEK 80 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Q3 2026 net sales grew 3.6% in local currency; new customers acquired were 34% lower than a year earlier and active customers fell 9.0%. [CHEF-Q3-2026 p2]
- FACT: Cheffelo targets net sales CAGR of 7-9% (above SEK 1.5bn in 2028) and a long-term EBIT margin of about 7-9%. [CHEF-Q3-2026 p6]
- INFERENCE: The price fall since July 2026 reflects slower growth rather than lower profitability. [CHEF-Q3-2026, BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [CHEF-RUN-2026-12-01]
- INFERENCE: Net cash of SEK 11.71 a share is added to each scenario's present value: cash 155.8m less debt 3.4m and cash owed to others 0.0m (SEK, 2026-09-30). [CHEF-Q3-2026]
- INFERENCE: No exit P/E above 7.4 is used. The current P/E is 12.0, and the median of its own history is 7.4. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Customer acquisition cost and lifetime value by market. How to find out: Capital-markets presentations; ask investor relations.
- Whether the Finland pilot will be scaled and at what cost. How to find out: Q4 2026 report on 2027-02-17.
- Short record as a listed company (fiscal years since listing) is a limit on the history used. How to find out: Prospectus and annual reports before listing.

## Monitoring (Step 12)

The Q4 report on 2027-02-17 shows active customers and the 2026 dividend proposal.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Active customers | Active customers stop falling year on year | A second quarter of decline near 9% | open |
| Growth target | Local-currency growth returns to 7-9% | Growth stays below 4% | open |
| Dividend | Dividend in line with the policy | Dividend cut | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 7.50 % | below 6 | r12 | open | Base case 8%; LTM EBIT margin 8.9% at Q3 2026. |

Triggers:

- report, 2027-02-17
- rerun, 2027-02-17
- price_below, SEK 57

## Decision for the owner

Step 9 stopped: decision price SEK 57.00 against SEK 80.00 on 2026-12-04. Decide whether Cheffelo is on the watchlist with a price trigger at SEK 57.00 and a rerun after the report on 2027-02-17.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Cheffelo, close 2026-12-04 (snapshot 2026-12-08)
- CHEF-RUN-2026-12-01 (other): Cheffelo pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/CHEF/model_inputs.yaml
- CHEF-YE2025 (company_pdf): Cheffelo AB (publ) Delårsrapport för fjärde kvartalet och helåret 2025 <https://storage.mfn.se/4eba787e-e25e-4a3f-a4f3-872cf03cda6f/q4-2025-cheffelo-swe.pdf>
- CHEF-Q3-2026 (company_pdf): Cheffelo AB (publ) Interim Report January-September 2026 <https://storage.mfn.se/9d501f9e-a440-400c-89ca-9c31a192396e/q3-2026-cheffelo-eng.pdf>
- RERUN-2026-12-08 (other): Cheffelo rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
