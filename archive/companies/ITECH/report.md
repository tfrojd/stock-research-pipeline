# I-Tech (ITECH)

Record `ITECH-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 63.30 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `ec63b93c5b`, workbook `companies/ITECH/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 63.3 the price is about 15 times LTM earnings with SEK 177m net cash (about SEK 14.8 a share); the triage implied growth is 0.0089 against 19% sales growth in Q3 2026. |
| 2 | conditional | One product (Selektope) sold to a few large paint makers; drivers are adoption, shipping activity and regulation. The EU non-renewal vote is a known event, not an unassessable binary, because the EU is about 4% of sales. |
| 3 | conditional | Patented, approved active substance with about 60% gross margin and few competitors; but nine paint companies dominate the market and regulation decides where it can be sold. |
| 4 | pass | Clear reporting on the regulatory process and customers; prepared to challenge the EU decision legally; dividend paid from cash. |
| 5 | conditional | Net cash, but customer concentration and regulatory approval are single points of failure. |
| 6 | pass | Base case EPS about SEK 5.4 in 2029 on SEK 260m net sales at a 30% margin. |
| 7 | pass | Operating leverage about 1.5x; growth in adoption is the main driver. |
| 8 | pass | Operating cash flow SEK 46.0m against net result 44.5m in Q1-Q3 2026; no borrowings. |
| 9 | stop (valuation) | Weighted value about SEK 76.7 and decision price SEK 53.5 after a 30% margin, against SEK 63.3. |
| 10 | pass | Red team complete (separate call, fresh context): I-Tech has one commercial product, a few large paint makers as customers, and a regulator that has just voted against its active substance. The record treats the EU vote as a 4% sales event, but the paint makers are global and decide formulations centrally. An endocrine-disruption finding could change their product choices without any further ban. The only support for the 4% figure is a web article with no saved text, and the record itself lists sales by region as unknown.  The base case then extrapolates a rebound year. Net sales fell 6.3% in 2025 and 33% in Q4 2025, so 2026 growth is measured against a weak base. It is also helped by a financially troubled customer whose purchases rebounded 123%, which the record omits. The 2025 decline happened without any regulatory loss, so volumes can drop for ordinary customer reasons.  On top of this, the base case applies 16 times earnings plus SEK 10 of cash a share, while the market pays about 15 times with all the cash included. The base value therefore needs sustained growth and a higher rating soon after an adverse regulatory decision. The bear case still gives a product losing approvals 12 times earnings and the same cash. |
| 12 | pass | The year-end report on 2027-02-04 and the formal EU decision are the next tests. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 2.24 | pe 12x | 32.03 |
| base | 50% | 5.43 | pe 16x | 82.64 |
| bull | 20% | 7.91 | pe 18x | 128.79 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 140 | 260 | 330 |
| EBIT margin, exit year (decimal) | 0.2200 | 0.3000 | 0.3500 |
| Net financial cost, exit year (millions) | -3 | -4 | -4 |
| Cumulative dividends per share to exit (per share) | 2 | 3.6000 | 4.3000 |
| Extra value per share at exit (sum of parts) (per share) | 10 | 10 | 10 |

## Valuation

- Weighted value: SEK 76.69
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 53.50 (rounded to 0.50)
- The price used (SEK 63.30) is above the decision price.
- Margin of safety rationale: One 30% margin on final value. Net cash protects the company, but one product, a handful of customers and a negative EU regulatory decision make the outcome uncertain.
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
| delta | net_sales | 1.59% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.33% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 3.17% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 2.67% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 76.46 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 76.69) |
| rho | required_return | -1.83% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 63.3 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: The European Commission's December 2025 draft proposed not to renew the approval of medetomidine; member states voted by written procedure between 7 and 21 October 2026. [ITECH-Q3-2026 p3]
- FACT: EU member states voted for the proposal not to renew; a transition of about 180 days is expected, the EU is about 4% of I-Tech's sales, and about 95% of the global fleet can continue to use Selektope. [WEB-BORSVARLDEN-ITECH]
- FACT: Year-to-date 2026 organic sales growth was 15% with CMP, 18% with Jotun and 63% with PPG. [ITECH-Q3-2026 p3]
- INFERENCE: The EU finding of endocrine-disrupting properties may influence regulators and paint makers elsewhere. [WEB-BORSVARLDEN-ITECH]
- ASSUMPTION: Excess net cash of SEK 10 a share is added at exit in every scenario. [ITECH-RUN-2026-12-01]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [ITECH-RUN-2026-12-01]

## Unknowns

- Formal date of the EU decision and whether I-Tech's legal challenge proceeds. How to find out: EU Official Journal; I-Tech press releases.
- Sales by customer and region. How to find out: Annual report; ask investor relations.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: I-Tech has one commercial product, a few large paint makers as customers, and a regulator that has just voted against its active substance. The record treats the EU vote as a 4% sales event, but the paint makers are global and decide formulations centrally. An endocrine-disruption finding could change their product choices without any further ban. The only support for the 4% figure is a web article with no saved text, and the record itself lists sales by region as unknown.

The base case then extrapolates a rebound year. Net sales fell 6.3% in 2025 and 33% in Q4 2025, so 2026 growth is measured against a weak base. It is also helped by a financially troubled customer whose purchases rebounded 123%, which the record omits. The 2025 decline happened without any regulatory loss, so volumes can drop for ordinary customer reasons.

On top of this, the base case applies 16 times earnings plus SEK 10 of cash a share, while the market pays about 15 times with all the cash included. The base value therefore needs sustained growth and a higher rating soon after an adverse regulatory decision. The bear case still gives a product losing approvals 12 times earnings and the same cash.

Challenges:

- FACT: The claim that limits the EU damage (EU about 4% of sales, about 95% of the fleet unaffected) is tagged FACT but rests on one web article reporting a broker's view, with no saved text to check. None of the supplied company pages gives a regional split, and the record lists sales by customer and region as unknown. The same figure supports the step 2 gate, the binary-flag treatment and the base rationale. It should be treated as an unverified third-party estimate until the company confirms it. [WEB-BORSVARLDEN-ITECH]
- FACT: The base rationale cites 2026 growth at CMP (15%), Jotun (18%) and PPG (63%) but omits the next sentence on the same page: the significant customer that reported financial difficulties in Q2 2025 grew 123% in the first nine months of 2026. Part of 2026 growth is therefore recovery at a customer with recent financial trouble, not new adoption. The omission makes the growth look broader and more repeatable than the page supports. [ITECH-Q3-2026 p3]
- FACT: The record has no 2025 sales facts, so the weak comparison base is invisible. Net sales fell 6.3% in 2025 to SEK 168,116 thousand, and Q4 2025 fell 33% to SEK 38,676 thousand with an operating result of SEK 7,553 thousand against 16,763 a year earlier. This shows that sales and profit can drop sharply without any lost approval. A base case of mid-teens growth with no down year needs to explain why 2025 will not recur. [ITECH-YE2025 p2]
- INFERENCE: The base case contains a hidden re-rating. Step 1 puts today's price at about 15 times LTM earnings with net cash of about SEK 14.8 a share included. The base exit uses 16 times earnings and then adds SEK 10 a share of cash, so the operating business is valued well above today's level. No source or peer evidence supports this, and it would have to occur after an adverse EU decision. The multiple should move down, or the re-rating should be stated and defended. [ITECH-RUN-2026-12-01]
- INFERENCE: Cash is partly counted twice. Net financial cost is negative in every scenario (-3.0 or -4.0), so financial income raises EPS and is capitalised at the exit multiple, while SEK 10 a share of excess cash is also added. Either the income or the added cash should be reduced. In the other direction, SEK 10 is below today's cash of about SEK 14.8 a share and may ignore cash retained before exit. The same SEK 10 in bear, base and bull shows it was not modelled by scenario. [ITECH-RUN-2026-12-01, ITECH-Q3-2026]
- INFERENCE: The bear case is mild for the event it describes. It has other regulators following the EU or paint makers cutting use, plus weaker shipping, yet sales are SEK 140m against SEK 168,116 thousand in 2025, a year with no lost approval. It also keeps a 22% margin, a 12 times multiple and full excess cash. With one commercial product, real spill-over could remove a large part of sales and compress the multiple further. The scenario looks more like a cyclical dip than a regulatory failure. [ITECH-YE2025, ITECH-RUN-2026-12-01 p2]
- FACT: The bull case relies on aquaculture adding revenue at higher margins within a horizon of about two years. The Q3 report says the acquired antifouling technology 'remains under development and validation', with aquaculture only its most mature potential application. The Titanium Technology licence is an agreement to develop and commercialise. No supplied page gives a launch date, approval or revenue. The bull sales of SEK 330m therefore need to come almost entirely from Selektope. [ITECH-Q3-2026 p3]
- INFERENCE: The exit year is unclear. Step 6 places base EPS of about SEK 5.4 and sales of SEK 260m in 2029, but the horizon of about 2.08 years from 2026-12-01 ends before 2029 begins. Either the exit multiple is applied to forward earnings, which is not disclosed, or the year label is wrong. The two readings require different growth rates to reach SEK 260m, so the 'mid-teens' rationale cannot be checked until this is settled. [ITECH-RUN-2026-12-01]

- Weakest assumption: The EU non-renewal stays confined to about 4% of sales, and global paint makers keep raising Selektope volumes at mid-teens rates to reach SEK 260m in the base exit year. The base and bull cases both depend on it. The containment figure comes from one unsaved secondary source, and the record admits that regional and customer sales are unknown. All the growth evidence predates the vote outcome: the Q3 report covers the period to September 2026 and describes the vote as pending. No customer reaction to the decision is in the input. The growth rates also follow a 2025 sales decline and include a rebound at a troubled customer. How to test it: Obtain the regional and customer sales split from the annual report or investor relations, including whether the EU share is measured by paint maker, shipyard or vessel. Ask whether CMP, Jotun and PPG have changed formulation plans since the vote. Check the status of medetomidine reviews in the main shipbuilding countries. Then compare Q4 2026 and early 2027 volumes by customer with the same periods in both 2025 and 2024.
- Scenario probabilities: should change (more bear). The bull weight looks too high because its aquaculture leg is still under development and the exit is about two years away. The bear weight looks too low because an adverse EU vote has already happened, containment rests on an unverified figure, and 2025 showed that sales can fall without a regulatory cause. Strong evidence on the other side limits the shift: nine-month 2026 sales grew 24% and the operating margin was 33%, above the 30% used in the base case. Moving weight evenly to both tails would miss the point, since the record's own test shows that barely changes the weighted value. The severity of the bear inputs matters at least as much as its weight.

What would end the thesis:

- A regulator in a major shipbuilding or dry-docking country outside the EU opens a formal review citing the EU endocrine-disruption finding, or restricts or refuses medetomidine. Where to see it: I-Tech press releases, the regulatory section of interim reports, and notices from national biocide regulators.
- CMP, Jotun or PPG removes Selektope from a main product line, launches a replacement without it, or shows falling year-to-date organic sales for I-Tech. Where to see it: Customer growth figures in the CEO comments of I-Tech's interim reports, and paint makers' product announcements.
- Net sales decline year on year in the Q4 2026 report despite the weak Q4 2025 comparison of SEK 38,676 thousand. Where to see it: Year-end report due 2027-02-04, financial summary.
- Full-year 2027 sales growth falls clearly below the mid-teens rate the base case needs. The record's current check counts anything above 10% as confirmation and only a sales fall as contradiction, which is too lenient. Where to see it: Interim reports during 2027 and the 2027 year-end report, net sales and turnover growth.
- The rolling twelve-month operating margin drops below the 27% monitoring level while sales are flat or growing, which would point to lost pricing power or rising regulatory and development costs. The existing 22% contradiction level equals the bear-case margin, so it would trigger too late. Where to see it: Operating result and net sales in the interim report financial summaries.
- The company discloses that sales exposed to the EU decision, including paint made, applied or approved through the EU, are materially larger than about 4%. Where to see it: Annual report segment or geographic notes, the company's statement on the formal EU decision, or an investor relations reply.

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
- price_below, SEK 53.50

## Decision for the owner

Step 9 stopped: decision price SEK 53.5 against SEK 63.3 on 2026-11-30. Decide whether I-Tech goes on the watchlist with a price trigger at SEK 53.5 and a rerun after the year-end report on 2027-02-04.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, I-Tech, close 2026-11-30 (snapshot 2026-12-01)
- ITECH-RUN-2026-12-01 (other): I-Tech pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/ITECH/model_inputs.yaml
- ITECH-YE2025 (company_pdf): I-Tech AB (publ) Year-end report 2025 <https://storage.mfn.se/2da14c01-f4b5-4b8c-9e1e-71188678920f/i-tech-year-end-report-2025.pdf>
- ITECH-Q3-2026 (company_pdf): I-Tech AB (publ) Interim report Q3 2026 <https://storage.mfn.se/962742b3-cf68-44e8-ae7d-5380e6f99e2c/i-tech-interim-report-q3-2026.pdf>
- WEB-BORSVARLDEN-ITECH (web): Börsvärlden (Finwire): I-tech: EU votes for non-renewal of Selektope - ABG <https://borsvarlden.com/artiklar/i-tech-eu-votes-for-non-renewal-of-selektope-abg>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
