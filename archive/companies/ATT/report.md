# Attendo (ATT)

Record `ATT-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 136.50 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/ATT/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | conditional | At SEK 136.5 the price is about 18.7 times LTM EPS of about SEK 7.31 (adjusted EPS R12 SEK 7.68); the price already assumes the 2026 margin recovery lasts. |
| 2 | pass | Drivers are occupancy, places, public prices and wages; they are reported each quarter. |
| 3 | pass | Care quality scores and long municipal contracts give some stickiness; prices are set by public buyers, so pricing power is limited. |
| 4 | pass | Reports lease-adjusted EBITA and free cash flow alongside IFRS figures; a new CEO took over in September 2026 and keeps the strategy and targets. |
| 5 | conditional | Lease-adjusted net debt 1.2 times lease-adjusted EBITDA, but SEK 13.5bn of real-estate leases are fixed while revenue depends on public budgets. |
| 6 | pass | Base case EPS about SEK 9.5 in 2029 on SEK 21.5bn net sales at an 11% EBIT margin and 128m shares. |
| 7 | pass | Each 1 point of EBIT margin is about SEK 215m of EBIT, about 14% of base pre-tax profit; wages are about 63% of sales. |
| 8 | pass | Free cash flow to firm SEK 854m in Jan-Sep 2026; items affecting comparability are small; adjusted EPS excludes IFRS 16 effects and acquisition amortisation. |
| 9 | stop (valuation) | Weighted value about SEK 115.1 and decision price SEK 86 after a 25% margin, against SEK 136.5. |
| 10 | pass | Red team complete (separate call, fresh context): The base case extrapolates the best quarter Attendo has reported into a period when its costs step up. Public payers set prices, personnel costs are about 63% of sales, and SEK 13.5bn of real-estate leases are fixed. New Finnish wage levels applied only from September, so Q3 barely shows them. The report names the main risk itself: strained public finances, and price adjustments that do not fully cover costs or arrive late (p. 15). Growth is also thinner than the 6 percent headline: Jan-Sep organic growth was 1.0 percent and places fell to 21,252 (21,405). Base EPS further needs the share count to fall to 128m from 140.2m. In Jan-Sep 2026, repurchases of SEK 707m, acquisitions of SEK 413m and dividends of SEK 129m together exceeded free cash flow to firm of SEK 854m, and lease-adjusted net debt rose to SEK 2,222m from SEK 1,725m at year-end. New homes, acquisitions and repurchases compete for the same cash. If wages outrun prices while many homes open at once, margin, occupancy and share count all miss together. The opposite error is also possible: the valuation stop leans on exit multiples that have no source. |
| 12 | pass | The Q4 report on 2027-02-04 shows margins after the Finnish wage agreement and the 2026 dividend. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 5.87 | pe 11x | 54.54 |
| base | 50% | 9.54 | pe 15x | 119.19 |
| bull | 20% | 13.11 | pe 18x | 195.64 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 20000 | 21500 | 23000 |
| EBIT margin, exit year (decimal) | 0.0900 | 0.1100 | 0.1250 |
| Net financial cost, exit year (millions) | 820 | 820 | 800 |
| Cumulative dividends per share to exit (per share) | 1.8000 | 2.1000 | 2.3000 |
| Shares, exit year (scenario-specific) (millions) | 132 | not set | 125 |

## Valuation

- Weighted value: SEK 115.08
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 86 (rounded to 1)
- The price used (SEK 136.50) is above the decision price.
- Margin of safety rationale: One 25% margin on final value. Public buyers set prices and fixed leases raise operating leverage, but care demand grows with an ageing population.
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
| delta | net_sales | 2.45% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 13.92% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 13.63% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 115.67 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 115.08) |
| rho | required_return | -1.85% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 136.5 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: Lease-adjusted EBITA rose to SEK 557m (482) in Q3 2026, a margin of 11.3% (10.1%). [ATT-Q3-2026 p3]
- FACT: Attendo repurchased shares for SEK 707m and paid SEK 129m in dividends in Jan-Sep 2026. [ATT-Q3-2026 p6]
- FACT: Attendo has 402 places under construction and signed leases for a further 254. [ATT-Q3-2026 p4]
- INFERENCE: The 2026 margin gain comes mainly from Scandinavia and closing weaker units, so it may be partly one-off. [ATT-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [ATT-RUN-2026-12-01]

## Unknowns

- Q4 2025 figures (no year-end report was found on MFN; FY2025 comes from the Q3 2026 report's Jan-Dec column). How to find out: Attendo's investor site; annual report 2025.
- The cost effect of the Finnish collective agreement from September 2026. How to find out: Q4 2026 report on 2027-02-04.
- The dividend per share for 2026. How to find out: Q4 2026 report on 2027-02-04.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The base case extrapolates the best quarter Attendo has reported into a period when its costs step up. Public payers set prices, personnel costs are about 63% of sales, and SEK 13.5bn of real-estate leases are fixed. New Finnish wage levels applied only from September, so Q3 barely shows them. The report names the main risk itself: strained public finances, and price adjustments that do not fully cover costs or arrive late (p. 15). Growth is also thinner than the 6 percent headline: Jan-Sep organic growth was 1.0 percent and places fell to 21,252 (21,405). Base EPS further needs the share count to fall to 128m from 140.2m. In Jan-Sep 2026, repurchases of SEK 707m, acquisitions of SEK 413m and dividends of SEK 129m together exceeded free cash flow to firm of SEK 854m, and lease-adjusted net debt rose to SEK 2,222m from SEK 1,725m at year-end. New homes, acquisitions and repurchases compete for the same cash. If wages outrun prices while many homes open at once, margin, occupancy and share count all miss together. The opposite error is also possible: the valuation stop leans on exit multiples that have no source.

Challenges:

- FACT: The claim that Attendo has 402 places under construction and signed leases for a further 254 is not a group total. Page 4 separately gives Finland around 310 places under construction and signed leases for another 373, more than the 254 claimed for the whole company. The 402 includes only 60 openings in Q4, while Finland alone opened 174 in October and expects 144 more in November and December. The 402 and 254 appear to cover Scandinavia only. The record therefore understates the pipeline, and with it both the growth potential and the start-up cost and lease burden. The base rationale repeats the error. [ATT-Q3-2026 p4]
- INFERENCE: Base growth of about 4% a year is not what the group currently reports. Jan-Sep 2026 net sales rose 0.9 percent, with organic growth of 1.0 percent, and places fell to 21,252 (21,405). The 6 percent figure excludes ended contracts, contracts marked for closure, divestments and currency. Reaching SEK 21,500m needs exits to fade and new homes to fill on time, or more acquisitions. The CEO says the exit effect is gradually decreasing, which helps, but the record shows no bridge from places and prices to sales. [ATT-Q3-2026 p3]
- INFERENCE: The base rationale says margins stay near the 2026 level, but the 11% input is above the record's own LTM margin of about 10.6% and slightly above the Jan-Sep 2026 figure of 10.9%. That is further expansion, not stability. It must be earned after new Finnish wage levels from September and while, in the CEO's words, opening many homes in a short period brings some investment costs. The record lists the wage effect as unknown yet gives the base margin no allowance for it. The base margin input should move down or be justified explicitly. [ATT-Q3-2026 p4]
- INFERENCE: Net financial cost looks too low for the planned expansion. Base uses SEK 820m against SEK 795m in FY2025, and bull uses only SEK 800m despite the highest sales. Interest on real-estate leases is most of this line (SEK 491m of SEK 599m in Jan-Sep 2026). Contingent liabilities, which include leases of assets not yet in use, rose to SEK 4,105m from SEK 2,581m at year-end. As those homes open, lease debt and interest are added, partly offset by run-off of older leases. The bull input in particular should move up. [ATT-Q3-2026 p22]
- INFERENCE: The bear case is mild on operations. Its 9% margin is close to the 9.3% earned in FY2025, sales still rise to SEK 20,000m, and the share count still falls to 132m. Bear EPS of about 5.87 is above FY2025 diluted EPS of 5.42. That describes a return to last year, not tighter public budgets, wages outrunning prices and falling occupancy together, as its rationale claims. The low value comes mostly from the multiple of 11. Funding and regulatory risk is said to be carried in the bear margin, but a margin near FY2025 leaves little room for it. [ATT-Q3-2026 p18]
- INFERENCE: LTM EPS of about SEK 7.31 in step 1 looks flattered. FY2025 profit includes SEK 46m of positive items affecting comparability. None appear in Jan-Sep 2025, so they fell in Q4 2025 and sit inside the LTM window. The 7.31 figure also appears to divide by period-end shares rather than the higher average diluted count used in reported EPS. On a clean, average-share basis LTM EPS would be lower and the starting P/E higher than 18.7. [ATT-Q3-2026 p18]
- INFERENCE: The exit timing is inconsistent. Step 6 describes base EPS of about SEK 9.5 as a 2029 figure, but the horizon of about 2.08 years from the analysis date ends around the close of 2028. Either the P/E is a forward multiple, which the record does not say, or 2029 earnings are discounted over too short a period. If the multiple is meant as trailing, all three present values are too high. The step 1 comparison uses a trailing P/E, so the two are not like for like. [ATT-RUN-2026-12-01]
- INFERENCE: The inference that the 2026 margin gain may be partly one-off is weakly argued, and this error runs against the company. Page 4 credits Scandinavia's margin to higher occupancy, quality and better ways of working in support functions. It mentions exits from contracts lacking sustainable conditions but does not name them as the margin driver. Leaving weak contracts would in any case be a lasting mix improvement, not a one-off gain. The better durability concern is wage and price timing, not closures. [ATT-Q3-2026 p4]

- Weakest assumption: The exit P/E multiples of 11, 15 and 18. All three are below the current P/E of about 18.7 stated in step 1, so even the bull case, with a 12.5% margin and much higher EPS, assumes the valuation multiple falls. The only support is a statement that multiples are Claude's estimates. The record has no company history, peer range or cash-flow cross-check, and the sensitivities omit the multiple. Yet it decides the outcome: base EPS rises to about 9.5 from about 7.31, but base value of about SEK 119 is below the SEK 136.5 price. The earnings measure adds doubt, because the multiples apply to IFRS EPS while the company's adjusted EPS of SEK 7.68 excludes IFRS 16 effects. A lower multiple may be right for a publicly funded, lease-heavy operator, but the record does not show it. How to test it: Compare the multiples with Attendo's own P/E history and listed care peers on the same EPS definition and the same trailing or forward basis. Cross-check the base value against lease-adjusted EBITA and free cash flow after lease payments. Add an exit-multiple sensitivity and report what multiple the current price implies on base EPS.
- Scenario probabilities: should change (more spread). Half the weight sits on a base case that needs margin above LTM, growth well above current organic growth and a much lower share count together. The Finnish wage effect is unknown, which widens the downside. The pipeline is larger than the record states and Scandinavia is improving, which widens the upside. The bull premise that Finland reaches Scandinavian margins cannot be checked: no segment margins are in the cited pages, so the direction of the gap is UNKNOWN. The record's own test shows that moving weight from base to the tails barely changes weighted value (about 115.7 against 115.1). Repairing the scenario inputs, above all a harsher bear operating case and sourced multiples, matters more than the weights.

What would end the thesis:

- Rolling 12-month EBIT margin before items affecting comparability falls below 9.5%, the record's own contradiction level. The confirming level of 10.5% is too lenient, since it sits below the LTM margin of about 10.6% and would pass even if the expansion to 11% never came. Where to see it: Consolidated income statement in the Q4 2026 report on 2027-02-04 and each later quarterly report.
- Finnish margins decline year on year in the quarters after the September 2026 wage agreement, with the company stating that price adjustments did not cover the cost or came late. Where to see it: Finland business area section and CEO statement, starting with the Q4 2026 report on 2027-02-04.
- Group occupancy falls below the 87 percent of Q3 2025 while new homes open, showing that capacity is being added faster than public payers fill it. Where to see it: Group key figures on occupancy and number of places in each quarterly report.
- Share repurchases stop, or continue only while lease-adjusted net debt climbs towards 2x lease-adjusted EBITDA, so the base share count of 128m is out of reach or funded by debt. Where to see it: Cash flow, financial position and number of shares sections of the quarterly reports.
- Organic growth stays near 1.0 percent after contract exits have faded and the new Finnish and Scandinavian homes have opened, which would remove the support for base sales of SEK 21,500m. Where to see it: Net sales breakdown into organic, acquired and currency effects in the quarterly reports during 2027.
- In the other direction: EBIT margin stays at or above 11% on a rolling 12-month basis through the full 12 months of the Finnish wage agreement, with occupancy at or above 88%. That would undercut the caution behind the valuation stop and the low exit multiples. Where to see it: Quarterly reports covering the period to the autumn of 2027.

Numbers in this review that were not found in its input, to be checked by hand: 140.2, 2028.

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
- price_below, SEK 86

## Decision for the owner

Step 9 stopped: decision price SEK 86 against SEK 136.5 on 2026-11-30. Decide whether Attendo goes on the watchlist with a price trigger at SEK 86 and a rerun after the Q4 report on 2027-02-04.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Attendo, close 2026-11-30 (snapshot 2026-12-01)
- ATT-RUN-2026-12-01 (other): Attendo pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/ATT/model_inputs.yaml
- ATT-Q3-2026 (company_pdf): Attendo AB (publ) Third quarter report 2026 <https://storage.mfn.se/a/attendo/67dede4e-7881-41e0-9c6e-0b3069c70f0d/attendo_q3_2026_report.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
