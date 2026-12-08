# I-Tech (ITECH)

Record `ITECH-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 69 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/ITECH/model.xlsx`.

## Gates

No gate stopped the run.

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 63.3 the price is about 15 times LTM earnings with SEK 177m net cash (about SEK 14.8 a share); the triage implied growth is 0.0089 against 19% sales growth in Q3 2026. (Written 2026-12-01, at SEK 63.30 and a 10% required return.) |
| 2 | conditional | One product (Selektope) sold to a few large paint makers; drivers are adoption, shipping activity and regulation. The EU non-renewal vote is a known event, not an unassessable binary, because the EU is about 4% of sales. |
| 3 | conditional | Patented, approved active substance with about 60% gross margin and few competitors; but nine paint companies dominate the market and regulation decides where it can be sold. |
| 4 | pass | Clear reporting on the regulatory process and customers; prepared to challenge the EU decision legally; dividend paid from cash. |
| 5 | conditional | Net cash, but customer concentration and regulatory approval are single points of failure. |
| 6 | pass | Base case EPS about SEK 5.4 in 2029 on SEK 260m net sales at a 30% margin. |
| 7 | pass | Operating leverage about 1.5x; growth in adoption is the main driver. |
| 8 | pass | Operating cash flow SEK 46.0m against net result 44.5m in Q1-Q3 2026; no borrowings. |
| 9 | pass | Weighted value about SEK 82.78 and decision price SEK 70.50 after a 15% margin, against SEK 69.00. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: I-Tech has one commercial product, a few large paint makers as customers, and a regulator that has just voted against its active substance. The record treats the EU vote as a 4% sales event, but the paint makers are global and decide formulations centrally. An endocrine-disruption finding could change their product choices without any further ban. The only support for the 4% figure is a web article with no saved text, and the record itself lists sales by region as unknown.  The base case then extrapolates a rebound year. Net sales fell 6.3% in 2025 and 33% in Q4 2025, so 2026 growth is measured against a weak base. It is also helped by a financially troubled customer whose purchases rebounded 123%, which the record omits. The 2025 decline happened without any regulatory loss, so volumes can drop for ordinary customer reasons.  On top of this, the base case applies 16 times earnings plus SEK 10 of cash a share, while the market pays about 15 times with all the cash included. The base value therefore needs sustained growth and a higher rating soon after an adverse regulatory decision. The bear case still gives a product losing approvals 12 times earnings and the same cash. |
| 12 | pass | The year-end report on 2027-02-04 and the formal EU decision are the next tests. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 2.04 | pe 12x | 38.34 |
| base | 50% | 5.16 | pe 16x | 91.38 |
| bull | 20% | 7.64 | pe 16.1x (capped, was 18x) | 127.92 |

Exit multiples are capped at 16.1x, the lower of the current P/E and the median of the company's own history. The cap applied to: bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 140 | 260 | 330 |
| EBIT margin, exit year (decimal) | 0.2200 | 0.3000 | 0.3500 |
| Net financial cost, exit year (millions) | -3 | -4 | -4 |
| Cumulative dividends per share to exit (per share) | 2 | 3.6000 | 4.3000 |

## Valuation

- Weighted value: SEK 82.78
- Net cash included in that value: SEK 14.77 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 70.50 (rounded to 0.50)
- The price used (SEK 69) is below the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 30%.
  - uncertainty: Moderate to high; regulatory spill-over is hard to judge.
  - irreversibility: Moderate; lost approvals take years to regain.
  - information asymmetry: Moderate; sales by customer and region are only partly disclosed.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.50 | x | Operating leverage: incremental margin 50.0% / current EBIT margin 33.3% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.67 | x | Operating leverage at the base exit-year margin: incremental margin 50.0% / 30.0% |
| gamma | net_sales | 1.59 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.44 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.67% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.29% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 3.33% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 2.58% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 81.95 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 82.78) |
| rho | required_return | -1.54% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Approval of medetomidine (Selektope) under biocide regulation outside the EU (regulatory): Covered by the bear case; the EU decision itself is about 4% of sales.

## Key facts and claims

- net_sales, Q1-Q3 2026: 160156 SEK thousands [ITECH-Q3-2026 p2]
- operating_result, Q1-Q3 2026: 53311 SEK thousands [ITECH-Q3-2026 p2]
- net_result, Q1-Q3 2026: 44465 SEK thousands [ITECH-Q3-2026 p2]
- net_sales_growth_pct, Q3-2026: 19 units [ITECH-Q3-2026 p2]
- cash, 2026-09-30: 177216 SEK thousands [ITECH-Q3-2026 p2]
- operating_cash_flow, Q1-Q3 2026: 46048 SEK thousands [ITECH-Q3-2026 p2]
- shares, 2026-09-30: 11997777 units [ITECH-Q3-2026 p11]
- dividend_per_share, FY2025: 1.25 SEK units [ITECH-YE2025 p2]
- FACT: The price is SEK 69 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: The European Commission's December 2025 draft proposed not to renew the approval of medetomidine; member states voted by written procedure between 7 and 21 October 2026. [ITECH-Q3-2026 p3]
- FACT: EU member states voted for the proposal not to renew; a transition of about 180 days is expected, the EU is about 4% of I-Tech's sales, and about 95% of the global fleet can continue to use Selektope. [WEB-BORSVARLDEN-ITECH]
- FACT: Year-to-date 2026 organic sales growth was 15% with CMP, 18% with Jotun and 63% with PPG. [ITECH-Q3-2026 p3]
- INFERENCE: The EU finding of endocrine-disrupting properties may influence regulators and paint makers elsewhere. [WEB-BORSVARLDEN-ITECH]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [ITECH-RUN-2026-12-01]
- INFERENCE: Net cash of SEK 14.77 a share is added to each scenario's present value: cash 177.2m less debt 0.0m and cash owed to others 0.0m (SEK, 2026-09-30). [ITECH-Q3-2026]
- INFERENCE: No exit P/E above 16.1 is used. The current P/E is 16.1, and the median of its own history is 22.4. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Formal date of the EU decision and whether I-Tech's legal challenge proceeds. How to find out: EU Official Journal; I-Tech press releases.
- Sales by customer and region. How to find out: Annual report; ask investor relations.

## Monitoring (Step 12)

The year-end report on 2027-02-04 is the first after the EU vote; watch customer volumes and any regulatory spill-over.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Regulation outside the EU | No other regulator moves against medetomidine | Another major regulator restricts it | open |
| Customer adoption | Paint makers keep growing Selektope volumes after the EU vote | A large paint maker reduces use | open |
| Growth | Sales growth above 10% in 2027 | Sales fall | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| operating margin | `operating_income / revenues` | >= 27 % | below 22 | r12 | open | Q3 2026 operating margin was 27%. |

Triggers:

- report, 2027-02-04
- rerun, 2027-02-04
- news, no date given
- price_below, SEK 70.50

## Decision for the owner

The price of SEK 69.00 on 2026-12-04 is at or below the decision price of SEK 70.50. Read the red team's challenges, then decide what further checks I-Tech needs before the report on 2027-02-04.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, I-Tech, close 2026-12-04 (snapshot 2026-12-08)
- ITECH-RUN-2026-12-01 (other): I-Tech pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/ITECH/model_inputs.yaml
- ITECH-YE2025 (company_pdf): I-Tech AB (publ) Year-end report 2025 <https://storage.mfn.se/2da14c01-f4b5-4b8c-9e1e-71188678920f/i-tech-year-end-report-2025.pdf>
- ITECH-Q3-2026 (company_pdf): I-Tech AB (publ) Interim report Q3 2026 <https://storage.mfn.se/962742b3-cf68-44e8-ae7d-5380e6f99e2c/i-tech-interim-report-q3-2026.pdf>
- WEB-BORSVARLDEN-ITECH (web): Börsvärlden (Finwire): I-tech: EU votes for non-renewal of Selektope - ABG <https://borsvarlden.com/artiklar/i-tech-eu-votes-for-non-renewal-of-selektope-abg>
- RERUN-2026-12-08 (other): I-Tech rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
