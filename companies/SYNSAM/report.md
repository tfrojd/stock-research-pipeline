# Synsam (SYNSAM)

Record `SYNSAM-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 60.20 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/SYNSAM/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 58.8 the price is about 16 times trailing earnings; the triage implied growth of 0.0377 is below the 7.6% organic growth of Q3 2026. (Written 2026-12-01, at SEK 58.80 and a 10% required return.) |
| 2 | pass | Drivers are clear: subscription customers, store openings, gross margin and financing costs. |
| 3 | pass | Subscription model (about 945,000 customers) gives recurring revenue and loyalty; house brands and own production support margins. |
| 4 | pass | Delivered the 90-store opening plan for 2024-2026; reports subscription numbers and organic growth by country; buybacks and a dividend of about 53% of profit. |
| 5 | conditional | Net debt SEK 3.2bn including leases (about 1.8 times adjusted EBITDA); leverage is the main fragility. |
| 6 | pass | Base case EPS about SEK 4.8 in 2029 on SEK 9.0bn net sales at a 12.5% EBIT margin. |
| 7 | pass | Operating leverage about 2x; financing costs take a large share of EBIT. |
| 8 | pass | Operating cash flow above profit; subscription revenue is recognised over time; no large adjustments. |
| 9 | stop (valuation) | Weighted value about SEK 64.74 and decision price SEK 55.00 after a 15% margin, against SEK 60.20. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: Operating growth is not reliably reaching the owners. In Q3 2026 EBIT rose 11.7%, but profit after tax fell 30.6% and EPS fell 29.1%, because net financial items went to -116 from -42. Operating cash flow fell 19.7%. The record shows the EBIT and organic growth of that quarter and leaves all of this out. Growth is also slowing: organic growth was 7.6% against 12.4% a year earlier, like-for-like growth was 5.9%, the 2024-2026 store programme is ending, and Danish sales were helped by a change in how Lifestyle returns are handled. The base case still needs net sales of SEK 9,000m, an EBIT margin of 12.5% that is above the reported LTM 12.1%, financing costs no higher than 280 and a multiple of 15, all together. FY2025 shows the opposite of the operating leverage the record assumes: net sales grew 9.8%, EBIT only 5.3%, and the margin fell to 12.0% from 12.6%. With net debt of SEK 3,205m, small misses in margin or financing cost hit EPS hard. The weighted value of about SEK 61.1 is only slightly above the SEK 58.8 price, so a modest cut to the base inputs would remove that gap. |
| 12 | pass | The Q4 report on 2027-02-18 shows subscription growth and the dividend. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 25% | 2.47 | pe 11x | 26.67 |
| base | 55% | 4.84 | pe 15x | 69.83 |
| bull | 20% | 6.51 | pe 16x (capped, was 17x) | 98.37 |

Exit multiples are capped at 16x, the lower of the current P/E and the median of the company's own history. The cap applied to: bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 7800 | 9000 | 9800 |
| EBIT margin, exit year (decimal) | 0.0950 | 0.1250 | 0.1400 |
| Net financial cost, exit year (millions) | 300 | 280 | 260 |
| Cumulative dividends per share to exit (per share) | 2.7000 | 5.8000 | 6.4000 |
| Shares, exit year (scenario-specific) (millions) | 141 | not set | 135 |

## Valuation

- Weighted value: SEK 64.74
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 55 (rounded to 0.50)
- The price used (SEK 60.20) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 25%.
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
| delta | net_sales | 2.50% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 10.65% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 9.98% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 64.01 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 64.74) |
| rho | required_return | -1.84% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 60.2 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Synsam Lifestyle subscription net sales rose 14.2% in Q3 2026; about 793,000 customers have spectacle subscriptions. [SYNSAM-Q3-2026 p3]
- FACT: Synsam has opened 85 stores since the start of 2024 and plans two to four more in Q4 2026. [SYNSAM-Q3-2026 p4]
- FACT: The Swedish optical retail market had negative growth in Q3 2026. [SYNSAM-Q3-2026 p3]
- INFERENCE: Subscription customers make revenue more predictable than in normal optical retail. [SYNSAM-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [SYNSAM-RUN-2026-12-01]
- INFERENCE: No net cash is added to the value. Net debt (SEK 3 [RERUN-2026-12-08]
- INFERENCE: No exit P/E above 16 is used. The current P/E is 16.0, and the median of its own history is 19.1. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Bank guarantees included in Synsam's net debt definition. How to find out: Annual report 2025, net debt note.
- Churn of subscription customers. How to find out: Capital-markets presentations; ask investor relations.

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
- price_below, SEK 55

## Decision for the owner

Step 9 stopped: decision price SEK 55.00 against SEK 60.20 on 2026-12-04. Decide whether Synsam is on the watchlist with a price trigger at SEK 55.00 and a rerun after the report on 2027-02-18.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Synsam, close 2026-12-04 (snapshot 2026-12-08)
- SYNSAM-RUN-2026-12-01 (other): Synsam pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/SYNSAM/model_inputs.yaml
- SYNSAM-YE2025 (company_pdf): Synsam AB (publ) Year-end report Q4 2025 <https://mb.cision.com/Main/10364/4309585/3944265.pdf>
- SYNSAM-Q3-2026 (company_pdf): Synsam AB (publ) Interim report Q3 2026 <https://mb.cision.com/Main/10364/4423449/4369216.pdf>
- RERUN-2026-12-08 (other): Synsam rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
