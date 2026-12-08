# Generic Sweden (GENI)

Record `GENI-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 36.75 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/GENI/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 35.1 the market value is SEK 484m at the Q3 close price and lower today, with SEK 53m net cash; the price implies low growth (triage implied growth 0.016) from a business that grew EBIT every year since 2021. (Written 2026-11-26, at SEK 35.10 and a 10% required return.) |
| 2 | pass | Few drivers: SMS and RCS volumes, prices per message, Minicall traffic and a fixed cost base of about 22 staff. |
| 3 | conditional | Secure Swedish-hosted messaging, an owned national paging network (Minicall) and DOCS give a niche position, but SMS is a commodity and Minicall revenue is shrinking. |
| 4 | conditional | New CEO from 2025, new CFO from January 2026 and the CCO left in September 2026; reporting is plain and dividends are paid from cash flow. |
| 5 | pass | No borrowings, equity ratio 66.7% and positive cash flow every year; the main fragility is technology change in alarms and messaging, not finance. |
| 6 | pass | Base case EPS about SEK 3.0 in 2029 on SEK 215m net sales at a 21.5% EBIT margin. |
| 7 | pass | Operating leverage about 1.9x: a 1% sales change moves base EPS about 1.8%. |
| 8 | pass | Operating cash flow 39.7m against profit 31.0m in 2025; capitalised development is small (1.3m in Q1-Q3 2026); no adjusted metrics. |
| 9 | stop (valuation) | Weighted value about SEK 40.84 and decision price SEK 34.50 after a 15% margin, against SEK 36.75. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-11-26 analysis, with the same growth, margins and probabilities. Its case against: The profit step-up the base case extrapolates may already be over. In 2025 EBIT rose 15.8% on 4.1% sales growth because gross margin went from 40.9% to 44.1%. In Q1-Q3 2026 gross margin barely moved (44.3% to 44.6%), sales grew 7.1% and EBIT only 5.0%, so costs outran sales. EBIT margin fell year on year in Q4 2025, Q1 2026 and Q2 2026. Only Q3 2026 improved, in a quarter when reported personnel costs were lower and the CCO left. Management says it will keep strengthening the commercial organisation, which adds cost before revenue. Cash tells a weaker story than the record: operating cash flow fell to 18.2 MSEK from 27.1 MSEK and did not cover the 21.5 MSEK dividend in the period. The largest area, messaging, grew 3.8% in Q3, and some SMS flows will be replaced by RCS on economics the record does not describe. Against that, the base case wants a 21.5% margin, above FY2025's 21.0%, on net sales of SEK 215m under an almost entirely new management team. The base value of about SEK 35.8 is close to the SEK 35.1 price, so it leaves little room if growth stays low and the margin slips toward the 19.0% to 20.0% seen in the first half of 2026. |
| 12 | pass | The year-end report on 2027-02-11 tests whether Q3 growth was a holiday effect. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 25% | 1.92 | pe 11x | 26.24 |
| base | 55% | 2.99 | pe 13x | 42.47 |
| bull | 20% | 3.72 | pe 14x (capped, was 15x) | 54.57 |

Exit multiples are capped at 14x, the lower of the current P/E and the median of the company's own history. The cap applied to: bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 175 | 215 | 240 |
| EBIT margin, exit year (decimal) | 0.1700 | 0.2150 | 0.2400 |
| Net financial cost, exit year (millions) | -0.5000 | -0.6000 | -0.6000 |
| Cumulative dividends per share to exit (per share) | 3.3500 | 3.9500 | 4.3000 |

## Valuation

- Weighted value: SEK 40.84
- Net cash included in that value: SEK 4.32 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 34.50 (rounded to 0.50)
- The price used (SEK 36.75) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-11-26 used 20%.
  - uncertainty: Moderate; growth slowed in Q3 2026 and Minicall is in decline.
  - irreversibility: Low; no borrowings and SEK 53m cash.
  - information asymmetry: Moderate; the board and the largest owners (Martin Gren, Hans Krantz) know customer trends better than outsiders.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.90 | x | Operating leverage: incremental margin 40.0% / current EBIT margin 21.1% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.86 | x | Operating leverage at the base exit-year margin: incremental margin 40.0% / 21.5% |
| gamma | net_sales | 2.11 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.75 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.86% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.51% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 4.65% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 3.77% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 40.63 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 40.84) |
| rho | required_return | -1.62% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales, FY2025: 183707 SEK thousands [GENI-Q3-2026 p11]
- net_sales, Q1-Q3 2026: 144028 SEK thousands [GENI-Q3-2026 p11]
- ebit, Q1-Q3 2026: 30321 SEK thousands [GENI-Q3-2026 p11]
- ebit, FY2025: 38574 SEK thousands [GENI-Q3-2026 p11]
- net_sales_growth_pct, Q3-2026: 2.40 units [GENI-Q3-2026 p2]
- operator_solutions_growth_pct, Q3-2026: -8.60 units [GENI-Q3-2026 p18]
- messaging_solutions_net_sales, Q1-Q3 2026: 104416 SEK thousands [GENI-Q3-2026 p18]
- operator_solutions_net_sales, Q1-Q3 2026: 27057 SEK thousands [GENI-Q3-2026 p18]
- digitalisation_solutions_net_sales, Q1-Q3 2026: 12528 SEK thousands [GENI-Q3-2026 p18]
- gross_margin_pct, Q1-Q3 2026: 44.60 units [GENI-Q3-2026 p17]
- cash, 2026-09-30: 53124 SEK thousands [GENI-Q3-2026 p12]
- equity_ratio_pct, 2026-09-30: 66.70 units [GENI-Q3-2026 p9]
- operating_cash_flow, FY2025: 39725 SEK thousands [GENI-Q3-2026 p13]
- dividends_paid, Q1-Q3 2026: 21511 SEK thousands [GENI-Q3-2026 p13]
- dividend_per_share, FY2025: 1.75 SEK units [GENI-YE2025 p2]
- shares_outstanding, 2026-09-30: 12292020 units [GENI-Q3-2026 p10]
- eps, FY2025: 2.52 SEK units [GENI-YE2025 p2]
- eps, Q1-Q3 2026: 1.97 SEK units [GENI-Q3-2026 p2]
- municipalities_using_docs, Q3-2026: 95 units [GENI-Q3-2026 p4]
- FACT: The price is SEK 36.75 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Generic owns a national Minicall paging network dedicated to alarms and critical messages, and is regulated by PTS as an operator under the Electronic Communications Act. [GENI-Q3-2026 p5]
- FACT: Q3 2026 sales growth was weaker because SMS volume and Minicall traffic fell in the holiday period; the logistics segment remained under pressure. [GENI-Q3-2026 p4]
- FACT: Martin Gren (through a company) owns 24.5% and Hans Krantz (through a company) 10.4% of the shares. [GENI-Q3-2026 p10]
- FACT: Héléne Henriksson, previously at Sinch, replaced Jonas Jegerborn as CEO in 2025. [WEB-PLACERA-CEO]
- FACT: The CCO Daniel Shnira left in September 2026; Magnus Sjölander starts as CCO on 2027-01-11. [GENI-Q3-2026, WEB-PLACERA-MGMT p8]
- FACT: Telia shuts down its 2G network only at the end of 2027 under the PTS-managed shutdown of 2G and 3G. [WEB-PTS-2G3G]
- INFERENCE: Security rules (NIS2, CSL) and the need for a redundant alarm channel support demand for Swedish-hosted messaging and Minicall. [GENI-Q3-2026 p5]
- INFERENCE: Minicall revenue is in structural decline as alarm equipment moves to 4G and 5G. [GENI-Q3-2026, WEB-PTS-2G3G]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [GENI-RUN-2026-11-26]
- INFERENCE: Net cash of SEK 4.32 a share is added to each scenario's present value: cash 53.1m less debt 0.0m and cash owed to others 0.0m (SEK, 2026-09-30). [GENI-Q3-2026]
- INFERENCE: No exit P/E above 14 is used. The current P/E is 14.0, and the median of its own history is 22.6. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-11-26 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Revenue share of the largest customers and of SMS aggregator traffic. How to find out: Annual report 2025 risk section; ask investor relations.
- Minicall's licence, equipment life and cost of keeping the network running. How to find out: Annual report notes on Minicall; PTS licence register; ask investor relations.
- Recurring revenue share; the report charts it but gives no figure. How to find out: Ask investor relations or read the annual report.

## Monitoring (Step 12)

The year-end report on 2027-02-11 is the first test: it shows whether the Q3 slowdown was a holiday effect, and the dividend proposal shows the new team's capital allocation.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Sales growth | Q4 2026 and Q1 2027 growth back above 5% | Growth stays near Q3 2026's 2.4% or below | open |
| Operator solutions (Minicall) | Revenue stable year on year | Declines of more than 5% a year continue | open |
| DOCS | More municipalities sign (95 of 290 at Q3 2026) | Signings stall | open |
| Management | New CCO starts in January 2027 and sales hiring stays measured | Further senior departures or a jump in staff costs without growth | open |
| Dividend and cash | Dividend at or above SEK 1.75 paid from operating cash flow | Dividend cut, or cash used for an acquisition outside the core | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 21 % | below 19 | r12 | open | Base case 21.5%; r12 at Q3 2026 is near the 2025 level of 21.0%. |

Triggers:

- report, 2027-02-11
- rerun, 2027-02-11
- price_below, SEK 34.50

## Decision for the owner

Step 9 stopped: decision price SEK 34.50 against SEK 36.75 on 2026-12-04. Decide whether Generic Sweden is on the watchlist with a price trigger at SEK 34.50 and a rerun after the report on 2027-02-11.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Generic Sweden, close 2026-12-04 (snapshot 2026-12-08)
- GENI-RUN-2026-11-26 (other): Generic Sweden pipeline full run v1 (Claude, session), 2026-11-26; scenario inputs in companies/GENI/model_inputs.yaml
- GENI-YE2025 (company_pdf): Generic Sweden AB Bokslutskommuniké 2025 <https://mb.cision.com/Main/660/4306397/3930768.pdf>
- GENI-Q3-2026 (company_pdf): Generic Sweden AB Delårsrapport januari-september 2026 <https://storage.mfn.se/7cbc64e3-6553-4522-99ee-5d65c35bbd96/kvartalsrapport-q3.pdf>
- WEB-PLACERA-CEO (web): Placera (Nyhetsbyrån Direkt): Helene Henriksson från Sinch blir ny vd (2025-02-05) <https://www.placera.se/telegram/helene-henriksson-fran-sinch-blir-ny-vd-2025-02-05>
- WEB-PLACERA-MGMT (web): Placera: Generic annonserar förändringar i bolagets ledningsgrupp (2026-09-28) <https://www.placera.se/pressmeddelanden/generic-sweden-generic-annonserar-forandringar-i-bolagets-ledningsgrupp-20260928>
- WEB-PTS-2G3G (web): PTS: Controlled shutdown of 2G and 3G networks <https://pts.se/en/news-and-press-releases/controlled-shutdown-of-2g-and-3g-networks/>
- RERUN-2026-12-08 (other): Generic Sweden rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
