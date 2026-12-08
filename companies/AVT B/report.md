# Avtech (AVT B)

Record `AVT B-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 2.51 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/AVT B/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 3.145 the market value is about SEK 178m with SEK 42.8m cash, about 12 times trailing earnings; the triage implied growth is 0.0117. (Written 2026-12-01, at SEK 3.15 and a 10% required return.) |
| 2 | conditional | Drivers are few (airline subscriptions to flight-optimisation services), but one larger customer's usage moves results and new-customer timing is unpredictable. |
| 3 | conditional | Technically validated products (Aventus used in an aircraft maker's FMS test campaign) and EU research projects, but a very small company with a concentrated customer base. |
| 4 | pass | Candid about the larger customer's lower usage and the cost of new hires; reports ARR. |
| 5 | conditional | No debt and cash of SEK 42.8m, but ARR fell from 51.2 to 43.2 MSEK in 2026 and staff rose from 16 to 28. |
| 6 | pass | Base case EPS about SEK 0.22 in 2029 on SEK 60m net sales at a 25% margin. |
| 7 | conditional | High operating leverage on a small revenue base; one customer win or loss swings profit. |
| 8 | pass | Operating cash flow SEK 14.5m in Q1-Q3 2026 includes a SEK 3.2m EU project advance that is not revenue. |
| 9 | stop (valuation) | Weighted value about SEK 2.50 and decision price SEK 2.15 after a 15% margin, against SEK 2.51. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: The base case needs a reversal that the cited pages do not yet show. ARR fell from 51.2 to 43.2 MSEK in 2026 and Q3 sales fell 15.9 percent, while employees rose from 16 to 28. Base assumes 60 MSEK in sales, against a best reported full year of 47.4. The support is a pipeline of dialogues and evaluations; no cited page reports a new signed airline contract in 2026, and management says the timing of customer decisions is hard to predict.  Reported profit also looks stronger than the underlying economics. In Q3 2026 capitalised development and similar items were 3.2 MSEK, more than the whole operating result of 3.0. Cash flow before working capital was 1.5 MSEK against a net result of 3.1. The strong operating cash flow came mostly from collected overdue receivables and an EU advance.  If usage at the larger customer keeps falling, the new cost base meets shrinking revenue and losses are plausible, yet no scenario contains a loss. The counter-evidence is real: nine-month sales were level with last year, cash is 42.8 MSEK, and sales grew from 34.3 to 47.4 MSEK in 2025. That shows growth is possible, not that it is under way again. |
| 12 | pass | The year-end report on 2027-02-05 shows ARR and whether any trial converted. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 0.02 | pe 9.3x (capped, was 12x) | 1.01 |
| base | 45% | 0.21 | pe 9.3x (capped, was 15x) | 2.70 |
| bull | 20% | 0.44 | pe 9.3x (capped, was 18x) | 4.66 |

Exit multiples are capped at 9.3x, the lower of the current P/E and the median of the company's own history. The cap applied to: bear, base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 35 | 60 | 90 |
| EBIT margin, exit year (decimal) | 0.0500 | 0.2500 | 0.3500 |
| Net financial cost, exit year (millions) | -0.5000 | -0.5000 | -0.5000 |
| Cumulative dividends per share to exit (per share) | 0.0500 | 0.2200 | 0.2700 |

## Valuation

- Weighted value: SEK 2.50
- Net cash included in that value: SEK 0.76 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 2.15 (rounded to 0.05)
- The price used (SEK 2.51) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 30%.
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
| delta | net_sales | 2.80% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.86% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 4.00% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 2.65% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 2.52 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 2.50) |
| rho | required_return | -1.27% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 2.51 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: The Q3 2026 sales decline is mainly explained by lower use of Avtech's services at one larger customer. [AVT-Q3-2026 p2]
- FACT: Avtech is in qualified dialogues with about 40 airlines, and a larger aircraft manufacturer chose Aventus Full-Flight Winds for an 18-month flight-test campaign. [AVT-Q3-2026 p3]
- INFERENCE: Revenue depends heavily on a few customers. [AVT-Q3-2026]
- INFERENCE: Net cash of SEK 0.76 a share is added to each scenario's present value: cash 42.8m less debt 0.0m and cash owed to others 0.0m (SEK, 2026-09-30). [AVT-Q3-2026]
- INFERENCE: No exit P/E above 9.3 is used. The current P/E is 9.3, and the median of its own history is 20.8. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Revenue share of the largest customer. How to find out: Annual report; ask investor relations.
- Outcome of the international airline evaluation in Q3 2026. How to find out: Q4 2026 report on 2027-02-05.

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
- price_below, SEK 2.15

## Decision for the owner

Step 9 stopped: decision price SEK 2.15 against SEK 2.51 on 2026-12-04. Decide whether Avtech is on the watchlist with a price trigger at SEK 2.15 and a rerun after the report on 2027-02-05.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Avtech, close 2026-12-04 (snapshot 2026-12-08)
- AVT-RUN-2026-12-01 (other): Avtech pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/AVT B/model_inputs.yaml
- AVT-YE2025 (company_pdf): Avtech Sweden AB (publ) Bokslutskommuniké januari-december 2025 <https://storage.mfn.se/0f66de5d-5be4-455d-8fcc-2e0ea8dd7507/avtech-bokslutskommunike-kvartal-4-2025.pdf>
- AVT-Q3-2026 (company_pdf): Avtech Sweden AB (publ) Delårsrapport januari-september 2026 <https://storage.mfn.se/fb7d335c-95fd-484b-8a02-d17f8869dec6/avtech-delarsrapport-kvartal-3-2026-sv.pdf>
- RERUN-2026-12-08 (other): Avtech rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
