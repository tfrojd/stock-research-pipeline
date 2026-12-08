# Attendo (ATT)

Record `ATT-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 141.70 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/ATT/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | conditional | At SEK 136.5 the price is about 18.7 times LTM EPS of about SEK 7.31 (adjusted EPS R12 SEK 7.68); the price already assumes the 2026 margin recovery lasts. (Written 2026-12-01, at SEK 136.5 and a 10% required return.) |
| 2 | pass | Drivers are occupancy, places, public prices and wages; they are reported each quarter. |
| 3 | pass | Care quality scores and long municipal contracts give some stickiness; prices are set by public buyers, so pricing power is limited. |
| 4 | pass | Reports lease-adjusted EBITA and free cash flow alongside IFRS figures; a new CEO took over in September 2026 and keeps the strategy and targets. |
| 5 | conditional | Lease-adjusted net debt 1.2 times lease-adjusted EBITDA, but SEK 13.5bn of real-estate leases are fixed while revenue depends on public budgets. |
| 6 | pass | Base case EPS about SEK 9.5 in 2029 on SEK 21.5bn net sales at an 11% EBIT margin and 128m shares. |
| 7 | pass | Each 1 point of EBIT margin is about SEK 215m of EBIT, about 14% of base pre-tax profit; wages are about 63% of sales. |
| 8 | pass | Free cash flow to firm SEK 854m in Jan-Sep 2026; items affecting comparability are small; adjusted EPS excludes IFRS 16 effects and acquisition amortisation. |
| 9 | stop (valuation) | Weighted value about SEK 102.3 and decision price SEK 87.00 after a 15% margin, against SEK 141.7. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: The base case extrapolates the best quarter Attendo has reported into a period when its costs step up. Public payers set prices, personnel costs are about 63% of sales, and SEK 13.5bn of real-estate leases are fixed. New Finnish wage levels applied only from September, so Q3 barely shows them. The report names the main risk itself: strained public finances, and price adjustments that do not fully cover costs or arrive late (p. 15). Growth is also thinner than the 6 percent headline: Jan-Sep organic growth was 1.0 percent and places fell to 21,252 (21,405). Base EPS further needs the share count to fall to 128m from 140.2m. In Jan-Sep 2026, repurchases of SEK 707m, acquisitions of SEK 413m and dividends of SEK 129m together exceeded free cash flow to firm of SEK 854m, and lease-adjusted net debt rose to SEK 2,222m from SEK 1,725m at year-end. New homes, acquisitions and repurchases compete for the same cash. If wages outrun prices while many homes open at once, margin, occupancy and share count all miss together. The opposite error is also possible: the valuation stop leans on exit multiples that have no source. |
| 12 | pass | The Q4 report on 2027-02-04 shows margins after the Finnish wage agreement and the 2026 dividend. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 5.87 | pe 11x | 58.91 |
| base | 50% | 9.54 | pe 12.7x (capped, was 15x) | 109.36 |
| bull | 20% | 13.11 | pe 12.7x (capped, was 18x) | 149.85 |

Exit multiples are capped at 12.7x, the lower of the current P/E and the median of the company's own history. The cap applied to: base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 20000 | 21500 | 23000 |
| EBIT margin, exit year (decimal) | 0.0900 | 0.1100 | 0.1250 |
| Net financial cost, exit year (millions) | 820 | 820 | 800 |
| Cumulative dividends per share to exit (per share) | 1.8000 | 2.1000 | 2.3000 |
| Shares, exit year (scenario-specific) (millions) | 132 | not set | 125 |

## Valuation

- Weighted value: SEK 102.32
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 87 (rounded to 1)
- The price used (SEK 141.70) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 25%.
  - uncertainty: Moderate; margins improved sharply in 2026.
  - irreversibility: Moderate; SEK 13.5bn of real-estate leases.
  - information asymmetry: Low; occupancy and places are reported quarterly.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.70 | x | Operating leverage: incremental margin 18.0% / current EBIT margin 10.6% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.64 | x | Operating leverage at the base exit-year margin: incremental margin 18.0% / 11.0% |
| gamma | net_sales | 1.84 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.60 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.50% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 2.51% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 13.92% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 13.92% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 101.83 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 102.32) |
| rho | required_return | -1.90% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.14 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 2222m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -1.44% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Public funding and regulation of private elderly and disability care in Sweden and Finland (regulatory): Carried through the bear margin; not modelled as a separate binary case.

## Key facts and claims

- net_sales, FY2025: 18991 SEK millions [ATT-Q3-2026 p18]
- ebit_before_iac, FY2025: 1772 SEK millions [ATT-Q3-2026 p18]
- ebit_before_iac, Jan-Sep 2026: 1567 SEK millions [ATT-Q3-2026 p18]
- net_financial_items, FY2025: -795 SEK millions [ATT-Q3-2026 p18]
- adjusted_eps_diluted_r12, R12 Q3-2026: 7.68 SEK units [ATT-Q3-2026 p2]
- shares_outstanding, 2026-09-30: 140166756 units [ATT-Q3-2026 p15]
- occupancy_pct, Q3-2026: 88 units [ATT-Q3-2026 p3]
- net_debt, 2026-09-30: 15696 SEK millions [ATT-Q3-2026 p22]
- FACT: The price is SEK 141.7 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Lease-adjusted EBITA rose to SEK 557m (482) in Q3 2026, a margin of 11.3% (10.1%). [ATT-Q3-2026 p3]
- FACT: Attendo repurchased shares for SEK 707m and paid SEK 129m in dividends in Jan-Sep 2026. [ATT-Q3-2026 p6]
- FACT: Attendo has 402 places under construction and signed leases for a further 254. [ATT-Q3-2026 p4]
- INFERENCE: The 2026 margin gain comes mainly from Scandinavia and closing weaker units, so it may be partly one-off. [ATT-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [ATT-RUN-2026-12-01]
- INFERENCE: No net cash is added to the value. Net debt (SEK 2 [RERUN-2026-12-08]
- INFERENCE: No exit P/E above 12.7 is used. The current P/E is 19.9, and the median of its own history is 12.7. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Q4 2025 figures (no year-end report was found on MFN; FY2025 comes from the Q3 2026 report's Jan-Dec column). How to find out: Attendo's investor site; annual report 2025.
- The cost effect of the Finnish collective agreement from September 2026. How to find out: Q4 2026 report on 2027-02-04.
- The dividend per share for 2026. How to find out: Q4 2026 report on 2027-02-04.

## Monitoring (Step 12)

The Q4 report on 2027-02-04 shows margins after the Finnish wage agreement and the 2026 dividend.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Occupancy | Occupancy stays at or above 88% | Occupancy falls as new places open | open |
| Finland | Margins keep improving after the wage agreement | Finnish margins fall | open |
| Capital returns | Buybacks continue within lease-adjusted net debt below 2x | Buybacks stop or leverage rises | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 10.50 % | below 9.50 | r12 | open | Base case 11%; LTM about 10.6% at Q3 2026. |

Triggers:

- report, 2027-02-04
- rerun, 2027-02-04
- price_below, SEK 87

## Decision for the owner

Step 9 stopped: decision price SEK 87.00 against SEK 141.7 on 2026-12-04. Decide whether Attendo is on the watchlist with a price trigger at SEK 87.00 and a rerun after the report on 2027-02-04.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Attendo, close 2026-12-04 (snapshot 2026-12-08)
- ATT-RUN-2026-12-01 (other): Attendo pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/ATT/model_inputs.yaml
- ATT-Q3-2026 (company_pdf): Attendo AB (publ) Third quarter report 2026 <https://storage.mfn.se/a/attendo/67dede4e-7881-41e0-9c6e-0b3069c70f0d/attendo_q3_2026_report.pdf>
- RERUN-2026-12-08 (other): Attendo rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
