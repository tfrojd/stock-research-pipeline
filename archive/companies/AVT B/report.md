# Avtech (AVT B)

Record `AVT B-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 3.15 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/AVT B/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 3.145 the market value is about SEK 178m with SEK 42.8m cash, about 12 times trailing earnings; the triage implied growth is 0.0117. |
| 2 | conditional | Drivers are few (airline subscriptions to flight-optimisation services), but one larger customer's usage moves results and new-customer timing is unpredictable. |
| 3 | conditional | Technically validated products (Aventus used in an aircraft maker's FMS test campaign) and EU research projects, but a very small company with a concentrated customer base. |
| 4 | pass | Candid about the larger customer's lower usage and the cost of new hires; reports ARR. |
| 5 | conditional | No debt and cash of SEK 42.8m, but ARR fell from 51.2 to 43.2 MSEK in 2026 and staff rose from 16 to 28. |
| 6 | pass | Base case EPS about SEK 0.22 in 2029 on SEK 60m net sales at a 25% margin. |
| 7 | conditional | High operating leverage on a small revenue base; one customer win or loss swings profit. |
| 8 | pass | Operating cash flow SEK 14.5m in Q1-Q3 2026 includes a SEK 3.2m EU project advance that is not revenue. |
| 9 | stop (valuation) | Weighted value about SEK 3.29 and decision price SEK 2.30 after a 30% margin, against SEK 3.145. |
| 10 | pass | Red team complete (separate call, fresh context): The base case needs a reversal that the cited pages do not yet show. ARR fell from 51.2 to 43.2 MSEK in 2026 and Q3 sales fell 15.9 percent, while employees rose from 16 to 28. Base assumes 60 MSEK in sales, against a best reported full year of 47.4. The support is a pipeline of dialogues and evaluations; no cited page reports a new signed airline contract in 2026, and management says the timing of customer decisions is hard to predict.  Reported profit also looks stronger than the underlying economics. In Q3 2026 capitalised development and similar items were 3.2 MSEK, more than the whole operating result of 3.0. Cash flow before working capital was 1.5 MSEK against a net result of 3.1. The strong operating cash flow came mostly from collected overdue receivables and an EU advance.  If usage at the larger customer keeps falling, the new cost base meets shrinking revenue and losses are plausible, yet no scenario contains a loss. The counter-evidence is real: nine-month sales were level with last year, cash is 42.8 MSEK, and sales grew from 34.3 to 47.4 MSEK in 2025. That shows growth is possible, not that it is under way again. |
| 12 | pass | The year-end report on 2027-02-05 shows ARR and whether any trial converted. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 0.03 | pe 12x | 0.85 |
| base | 45% | 0.22 | pe 15x | 3.37 |
| bull | 20% | 0.45 | pe 18x | 7.38 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 35 | 60 | 90 |
| EBIT margin, exit year (decimal) | 0.0500 | 0.2500 | 0.3500 |
| Net financial cost, exit year (millions) | -0.5000 | -0.5000 | -0.5000 |
| Cumulative dividends per share to exit (per share) | 0.0500 | 0.2200 | 0.2700 |
| Extra value per share at exit (sum of parts) (per share) | 0.6000 | 0.6000 | 0.6000 |

## Valuation

- Weighted value: SEK 3.29
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 2.30 (rounded to 0.05)
- The price used (SEK 3.15) is above the decision price.
- Margin of safety rationale: One 30% margin on final value. Net cash limits ruin risk, but the company is very small, revenue depends on a few airlines, and ARR is falling while costs rise.
  - uncertainty: High; ARR fell 16% in 2026.
  - irreversibility: Low; no debt.
  - information asymmetry: Moderate; customer names and contract values are not disclosed.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.33 | x | Operating leverage: incremental margin 70.0% / current EBIT margin 30.0% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2.80 | x | Operating leverage at the base exit-year margin: incremental margin 70.0% / 25.0% |
| gamma | net_sales | 2.74 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 2.08 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.71% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 2.15% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 3.87% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 3.07% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 3.36 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 3.29) |
| rho | required_return | -1.82% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales, Q3-2026: 10.30 SEK millions [AVT-Q3-2026 p2]
- net_sales, Q1-Q3 2026: 34.70 SEK millions [AVT-Q3-2026 p2]
- net_result, Q1-Q3 2026: 11 SEK millions [AVT-Q3-2026 p2]
- arr, 2026-09-30: 43.20 SEK millions [AVT-Q3-2026 p2]
- arr, 2025-12-31: 51.20 SEK millions [AVT-YE2025 p11]
- cash, 2026-09-30: 42.80 SEK millions [AVT-Q3-2026 p2]
- employees, 2026-09-30: 28 units [AVT-Q3-2026 p2]
- shares_thousands, Q3-2026: 56480 thousands [AVT-Q3-2026 p10]
- FACT: The price is SEK 3.145 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: The Q3 2026 sales decline is mainly explained by lower use of Avtech's services at one larger customer. [AVT-Q3-2026 p2]
- FACT: Avtech is in qualified dialogues with about 40 airlines, and a larger aircraft manufacturer chose Aventus Full-Flight Winds for an 18-month flight-test campaign. [AVT-Q3-2026 p3]
- INFERENCE: Revenue depends heavily on a few customers. [AVT-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples, excess cash and dividends are Claude's estimates. [AVT-RUN-2026-12-01]

## Unknowns

- Revenue share of the largest customer. How to find out: Annual report; ask investor relations.
- Outcome of the international airline evaluation in Q3 2026. How to find out: Q4 2026 report on 2027-02-05.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The base case needs a reversal that the cited pages do not yet show. ARR fell from 51.2 to 43.2 MSEK in 2026 and Q3 sales fell 15.9 percent, while employees rose from 16 to 28. Base assumes 60 MSEK in sales, against a best reported full year of 47.4. The support is a pipeline of dialogues and evaluations; no cited page reports a new signed airline contract in 2026, and management says the timing of customer decisions is hard to predict.

Reported profit also looks stronger than the underlying economics. In Q3 2026 capitalised development and similar items were 3.2 MSEK, more than the whole operating result of 3.0. Cash flow before working capital was 1.5 MSEK against a net result of 3.1. The strong operating cash flow came mostly from collected overdue receivables and an EU advance.

If usage at the larger customer keeps falling, the new cost base meets shrinking revenue and losses are plausible, yet no scenario contains a loss. The counter-evidence is real: nine-month sales were level with last year, cash is 42.8 MSEK, and sales grew from 34.3 to 47.4 MSEK in 2025. That shows growth is possible, not that it is under way again.

Challenges:

- FACT: The record never mentions capitalised development. In Q3 2026 the line for capitalised development and similar items was 3.2 MSEK, against an operating result of 3.0 and depreciation of 1.2. For Q1-Q3 it was 7.4 against depreciation of 3.3. In full-year 2025 the two were close, 5.6 against 5.8. So 2026 profit is supported by capitalisation running well ahead of depreciation, which was not the case in 2025. The current margin of about 30% used in the sensitivities, and the earnings multiple in step 1, inherit this. The base margin input should move down, or be restated with capitalisation separated out. [AVT-Q3-2026 p10]
- FACT: The step 8 pass on cash flow is too generous. The gate adjusts only for the 3.2 MSEK EU advance. Page 10 shows that 7.6 of the 14.5 MSEK operating cash flow in Q1-Q3 2026 came from working capital, and page 2 says most previously overdue customer receivables were also paid in Q3. Cash flow before working capital was 7.0 MSEK, down from 13.2 a year earlier, and below the 11.0 net result. The recurring cash trend is sharply down, which the gate text does not say. [AVT-Q3-2026 p10]
- FACT: The aircraft-manufacturer claim is not supported by the page it cites. Page 3 supports the dialogues with about 40 airlines, but its extract contains nothing about a manufacturer choosing Aventus Full-Flight Winds or an 18-month flight-test campaign. The statement may be on another page that was not supplied. Until the citation is corrected it should not be tagged FACT, and it should carry no weight in step 3 or in the bull rationale. Its commercial value is also not given. [AVT-Q3-2026 p3]
- INFERENCE: The bear case is not a true downside. It assumes a positive 5% EBIT margin on 35 MSEK of sales. Q3 2026 operating costs alone were 11.7 MSEK for one quarter, up from 9.3, and personnel costs were 6.7 against 3.3. At bear-level sales, staying profitable would need cost cuts or continued heavy capitalisation, and the record assumes neither openly. The record's own check lists losses as a contradicting outcome, yet no scenario includes them. The bear margin should move down, or a loss-making scenario should be added. [AVT-Q3-2026 p10]
- INFERENCE: Cash is treated too kindly and partly counted twice. Every scenario adds the same 0.6 per share of extra value, so the bear case keeps as much cash as the bull case despite weak profit. That item makes up most of the bear value. Every scenario also includes 0.5 MSEK of net financial income in EPS, which is then multiplied by the exit multiple, although the cash earning it is already added separately. Part of the cash balance is also an EU advance tied to project work still to be done. The bear extra value should move down, and the financial income should be excluded from the multiplied earnings. [AVT-RUN-2026-12-01, AVT-Q3-2026 p2]
- UNKNOWN: ARR may be less recurring than the name suggests. The company explains the Q3 decline mainly by lower usage at one larger customer, and ARR was 43.2 MSEK against 48.9 a year earlier. This suggests that ARR moves with usage and is not a contracted floor. The definition (note 3) is not in the supplied pages, and neither are contract terms, minimum volumes or renewal dates. The record uses ARR as its main monitoring metric without establishing what it measures. [AVT-Q3-2026 p10]
- INFERENCE: The monitoring check cannot test the base case. It treats ARR at or above 43.2 MSEK as confirmation and only below 40.0 as contradiction. Flat ARR at 43.2 would therefore count as a pass, although base requires 60 MSEK in sales. A stagnating company with a larger cost base would pass this check. The confirming level should move up over time along the path the base case needs. [AVT-Q3-2026, AVT-RUN-2026-12-01]
- UNKNOWN: One point may run the other way. The company reports zero tax in 2024, 2025 and Q1-Q3 2026, while scenario EPS is lower than the pre-tax inputs imply, so the model appears to apply tax. If usable tax losses remain, the scenarios understate near-term cash earnings. If they are nearly used up, the step 1 figure of about 12 times trailing earnings flatters the price, because it rests on untaxed profit. Note 1 is not in the supplied pages and the record does not list tax losses as an unknown. [AVT-Q3-2026, AVT-YE2025 p10]

- Weakest assumption: Base net sales reach 60 MSEK in the exit year because some of the about 40 airline dialogues convert and growth returns from 2027, while the larger customer's decline does not continue. No cited page gives a conversion rate, contract size, trial-to-contract time or a new signed airline in 2026. Page 3 describes dialogues and evaluations and says the timing of customer decisions is hard to predict. The starting point is ARR of 43.2 MSEK and falling, and the largest customer's revenue share is unknown, so new contracts must first replace lost usage. The timing is also tight: the gate refers to 2029 EPS, while the valuation horizon is slightly over two years from 2026-12-01 and so ends before 2029. The exit multiple would then be paid on earnings not yet delivered. How to test it: Ask investor relations for the largest customer's revenue share, past trial-to-contract conversion, typical annual contract value and time from evaluation to revenue. Then check whether a plausible number of contracts bridges ARR of 43.2 MSEK to sales of 60 MSEK. In the report on 2027-02-05, separate ARR change into new customers, existing-customer usage and losses, if disclosed.
- Scenario probabilities: should change (more bear). Weight should move from base and bull towards bear. The bear drivers are already visible: ARR fell from 51.2 to 43.2 MSEK, Q3 sales fell, and personnel costs rose to 6.7 from 3.3 MSEK. The base and bull drivers, signed contracts, are not visible on the cited pages. Bull at 0.2 looks easy for a case that needs 90 MSEK in sales, against a best full year of 47.4, plus a large airline win and commercial deals from projects. Spreading weight evenly to both tails would not address this, since the record shows that raises the weighted value to about 3.36. The case against a larger shift is that nine-month sales were level with last year, the company is still profitable, and 2025 showed strong growth.

What would end the thesis:

- ARR falls below 40.0 MSEK, showing that lost usage is not being replaced by new customers. Where to see it: Key figures table (ARR, note 3) in the year-end report on 2027-02-05 and in each later quarterly report.
- No new commercial airline contract is signed by mid-2027, despite the dialogues with about 40 airlines and the enlarged organisation. Where to see it: Company press releases and the CEO comment in the quarterly reports through mid-2027.
- The larger customer ends its agreement, or the company again names lower usage at that customer as the main reason for falling sales. Where to see it: CEO comment on sales development in the quarterly reports; press releases on customer agreements.
- The operating result stays below capitalised development, as in Q3 2026 (3.0 against 3.2 MSEK), in consecutive reports while sales do not grow. Profit would then depend on capitalisation. Where to see it: Group income statement: compare the operating result with the line for capitalised development expenditure.
- Cash flow before changes in working capital turns negative, showing that the larger team is being funded from the cash balance and not from customers. Where to see it: Group cash flow statement in the quarterly reports, the line before changes in working capital (1.5 MSEK in Q3 2026).

Numbers in this review that were not found in its input, to be checked by hand: 15.9, 1.5, 7.6, 11.7, 6.7, 48.9.

## Monitoring (Step 12)

The year-end report on 2027-02-05 shows ARR and whether the 2026 investments start to bring customers.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Customer wins | A new airline contract is signed | No conversion by mid-2027 | open |
| Largest customer | Usage stabilises | Further decline or loss of the customer | open |
| Costs | Profit stays positive with the larger team | Losses | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| ARR | `company report (ARR)` | >= 43.20 SEK m | below 40 | quarter | open | ARR at Q3 2026 was 43.2 MSEK; Börsdata has no ARR field. |

Triggers:

- report, 2027-02-05
- rerun, 2027-02-05
- price_below, SEK 2.30

## Decision for the owner

Step 9 stopped: decision price SEK 2.30 against SEK 3.145 on 2026-11-30. Decide whether Avtech goes on the watchlist with a price trigger at SEK 2.30 and a rerun after the year-end report on 2027-02-05.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Avtech B, close 2026-11-30 (snapshot 2026-12-01)
- AVT-RUN-2026-12-01 (other): Avtech pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/AVT B/model_inputs.yaml
- AVT-YE2025 (company_pdf): Avtech Sweden AB (publ) Bokslutskommuniké januari-december 2025 <https://storage.mfn.se/0f66de5d-5be4-455d-8fcc-2e0ea8dd7507/avtech-bokslutskommunike-kvartal-4-2025.pdf>
- AVT-Q3-2026 (company_pdf): Avtech Sweden AB (publ) Delårsrapport januari-september 2026 <https://storage.mfn.se/fb7d335c-95fd-484b-8a02-d17f8869dec6/avtech-delarsrapport-kvartal-3-2026-sv.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
