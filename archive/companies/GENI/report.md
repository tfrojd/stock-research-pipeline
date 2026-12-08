# Generic Sweden (GENI)

Record `GENI-2026-11-26` (schema 0.5.0). Analysis date 2026-11-26, data cutoff 2026-11-25.
Price used: SEK 35.10 on 2026-11-24. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/GENI/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 35.1 the market value is SEK 484m at the Q3 close price and lower today, with SEK 53m net cash; the price implies low growth (triage implied growth 0.016) from a business that grew EBIT every year since 2021. |
| 2 | pass | Few drivers: SMS and RCS volumes, prices per message, Minicall traffic and a fixed cost base of about 22 staff. |
| 3 | conditional | Secure Swedish-hosted messaging, an owned national paging network (Minicall) and DOCS give a niche position, but SMS is a commodity and Minicall revenue is shrinking. |
| 4 | conditional | New CEO from 2025, new CFO from January 2026 and the CCO left in September 2026; reporting is plain and dividends are paid from cash flow. |
| 5 | pass | No borrowings, equity ratio 66.7% and positive cash flow every year; the main fragility is technology change in alarms and messaging, not finance. |
| 6 | pass | Base case EPS about SEK 3.0 in 2029 on SEK 215m net sales at a 21.5% EBIT margin. |
| 7 | pass | Operating leverage about 1.9x: a 1% sales change moves base EPS about 1.8%. |
| 8 | pass | Operating cash flow 39.7m against profit 31.0m in 2025; capitalised development is small (1.3m in Q1-Q3 2026); no adjusted metrics. |
| 9 | stop (valuation) | Weighted value about SEK 34.9 and decision price SEK 28.0 after a 20% margin, against SEK 35.1. |
| 10 | pass | Red team complete (separate call, fresh context): The profit step-up the base case extrapolates may already be over. In 2025 EBIT rose 15.8% on 4.1% sales growth because gross margin went from 40.9% to 44.1%. In Q1-Q3 2026 gross margin barely moved (44.3% to 44.6%), sales grew 7.1% and EBIT only 5.0%, so costs outran sales. EBIT margin fell year on year in Q4 2025, Q1 2026 and Q2 2026. Only Q3 2026 improved, in a quarter when reported personnel costs were lower and the CCO left. Management says it will keep strengthening the commercial organisation, which adds cost before revenue. Cash tells a weaker story than the record: operating cash flow fell to 18.2 MSEK from 27.1 MSEK and did not cover the 21.5 MSEK dividend in the period. The largest area, messaging, grew 3.8% in Q3, and some SMS flows will be replaced by RCS on economics the record does not describe. Against that, the base case wants a 21.5% margin, above FY2025's 21.0%, on net sales of SEK 215m under an almost entirely new management team. The base value of about SEK 35.8 is close to the SEK 35.1 price, so it leaves little room if growth stays low and the margin slips toward the 19.0% to 20.0% seen in the first half of 2026. |
| 12 | pass | The year-end report on 2027-02-11 tests whether Q3 growth was a holiday effect. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 25% | 1.95 | pe 11x | 20.66 |
| base | 55% | 3.02 | pe 13x | 35.79 |
| bull | 20% | 3.76 | pe 15x | 50.08 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 175 | 215 | 240 |
| EBIT margin, exit year (decimal) | 0.1700 | 0.2150 | 0.2400 |
| Net financial cost, exit year (millions) | -0.5000 | -0.6000 | -0.6000 |
| Cumulative dividends per share to exit (per share) | 3.3500 | 3.9500 | 4.3000 |

## Valuation

- Weighted value: SEK 34.87
- Required return: 10.0%
- Margin of safety: 20%
- Decision price: SEK 28 (rounded to 0.50)
- The price used (SEK 35.10) is above the decision price.
- Margin of safety rationale: One 20% margin on final value. No debt and steady cash flow keep irreversibility low, but the company is small, two of its three product areas face technology substitution, and management has changed almost entirely since 2025.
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
| delta | net_sales | 1.84% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.66% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 4.59% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 4.15% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 34.83 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 34.87) |
| rho | required_return | -1.78% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 35.1 at the 2026-11-24 close; the closing price on 2026-09-30 was SEK 39.35. [BORSDATA-PRICE, GENI-Q3-2026]
- FACT: Generic owns a national Minicall paging network dedicated to alarms and critical messages, and is regulated by PTS as an operator under the Electronic Communications Act. [GENI-Q3-2026 p5]
- FACT: Q3 2026 sales growth was weaker because SMS volume and Minicall traffic fell in the holiday period; the logistics segment remained under pressure. [GENI-Q3-2026 p4]
- FACT: Martin Gren (through a company) owns 24.5% and Hans Krantz (through a company) 10.4% of the shares. [GENI-Q3-2026 p10]
- FACT: Héléne Henriksson, previously at Sinch, replaced Jonas Jegerborn as CEO in 2025. [WEB-PLACERA-CEO]
- FACT: The CCO Daniel Shnira left in September 2026; Magnus Sjölander starts as CCO on 2027-01-11. [GENI-Q3-2026, WEB-PLACERA-MGMT p8]
- FACT: Telia shuts down its 2G network only at the end of 2027 under the PTS-managed shutdown of 2G and 3G. [WEB-PTS-2G3G]
- INFERENCE: Security rules (NIS2, CSL) and the need for a redundant alarm channel support demand for Swedish-hosted messaging and Minicall. [GENI-Q3-2026 p5]
- INFERENCE: Minicall revenue is in structural decline as alarm equipment moves to 4G and 5G. [GENI-Q3-2026, WEB-PTS-2G3G]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [GENI-RUN-2026-11-26]

## Unknowns

- Revenue share of the largest customers and of SMS aggregator traffic. How to find out: Annual report 2025 risk section; ask investor relations.
- Minicall's licence, equipment life and cost of keeping the network running. How to find out: Annual report notes on Minicall; PTS licence register; ask investor relations.
- Recurring revenue share; the report charts it but gives no figure. How to find out: Ask investor relations or read the annual report.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The profit step-up the base case extrapolates may already be over. In 2025 EBIT rose 15.8% on 4.1% sales growth because gross margin went from 40.9% to 44.1%. In Q1-Q3 2026 gross margin barely moved (44.3% to 44.6%), sales grew 7.1% and EBIT only 5.0%, so costs outran sales. EBIT margin fell year on year in Q4 2025, Q1 2026 and Q2 2026. Only Q3 2026 improved, in a quarter when reported personnel costs were lower and the CCO left. Management says it will keep strengthening the commercial organisation, which adds cost before revenue. Cash tells a weaker story than the record: operating cash flow fell to 18.2 MSEK from 27.1 MSEK and did not cover the 21.5 MSEK dividend in the period. The largest area, messaging, grew 3.8% in Q3, and some SMS flows will be replaced by RCS on economics the record does not describe. Against that, the base case wants a 21.5% margin, above FY2025's 21.0%, on net sales of SEK 215m under an almost entirely new management team. The base value of about SEK 35.8 is close to the SEK 35.1 price, so it leaves little room if growth stays low and the margin slips toward the 19.0% to 20.0% seen in the first half of 2026.

Challenges:

- FACT: The cash quality gate (step 8) passes on FY2025 alone: operating cash flow 39.7m against profit 31.0m. It leaves out that 6,954 TSEK of the 2025 figure came from working capital, and that this reversed to -6,127 TSEK in Q1-Q3 2026. Operating cash flow was then 18,215 TSEK against profit of 24,201 TSEK and dividends of 21,511 TSEK. The step 4 statement that dividends are paid from cash flow is not true for this period; cash fell from 58,236 to 53,124 TSEK. Timing may explain it, as page 9 says, but the record should show the 2026 figure beside the 2025 one. [GENI-Q3-2026 p13]
- INFERENCE: The sensitivities assume a 40.0% incremental margin and operating leverage of about 1.9x. The latest period shows the opposite: net sales up 7.1%, EBIT up 5.0% in Q1-Q3 2026, with other external costs up 24.4% and personnel costs up 6.7%. One-off items of 0.8 MSEK and 0.3 MSEK explain part of this, not all. The 2025 EBIT jump came with a gross margin rise from 40.9% to 44.1%, which is mix or pricing and not leverage on a fixed cost base. The bull case relies on the same leverage claim. [GENI-Q3-2026, GENI-YE2025 p8]
- INFERENCE: The record tags the holiday explanation for weak Q3 growth as FACT. The page supports only that the CEO gives it as the main reason. The 2.4% is a year-on-year figure, and Q3 2025 also contained a holiday period, so ordinary seasonality should largely cancel out. The page does not say why this summer was worse. Growth was also only 3.0% in Q4 2025, outside the summer. The claim should read as management's attribution, and a slower underlying trend should stay open. [GENI-Q3-2026 p4]
- FACT: The record may be too negative on Minicall. It stores only the -8.6% Q3 figure for operator solutions and infers structural decline. The same table shows Q1-Q3 2026 at 27,057 TSEK against 27,044 TSEK, growth of 0.0%, and FY2025 at -1.4%. The monitoring check speaks of declines of more than 5% a year that 'continue', but no annual decline of that size appears on the pages. The line also includes the modem pool, so it is not a clean Minicall measure. One weak quarter does not yet establish the trend. [GENI-Q3-2026 p18]
- FACT: Step 4 calls the reporting plain, but the Q3 report contradicts itself. Pages 8-9 say Q3 personnel costs were 0.2 MSEK higher than last year; the income statement on page 11 shows them lower, 7,449 against 7,679 TSEK. The prior-period EBIT margin is 22.0% on page 2 and 21.5% on pages 9 and 17. The prior-year equity ratio is 60.3% on page 9 and 62.4% on page 17. FY2025 EPS is 2.22 on page 17 but 2.52 in the year-end report. With a CFO new since January 2026, this is a control signal the record misses. [GENI-Q3-2026, GENI-YE2025 p11]
- INFERENCE: The treatment of cash may make the valuation too low. The scenarios value the company as a P/E multiple on EPS plus dividends, with no visible credit for the 53,124 TSEK of cash or for earnings retained before exit. Base EPS includes only a small financial income of 0.6m, so the multiple gives the cash little value. If the 11.0, 13.0 and 15.0 multiples are meant to include surplus cash, the record should say so. If not, all three values should move up, the bear case most in relative terms. [GENI-Q3-2026, GENI-RUN-2026-11-26 p12]
- UNKNOWN: The exit year is unclear. Step 6 places base EPS of about SEK 3.0 in 2029, but the horizon counted from 2026-11-26 ends before any 2029 result could be reported. The multiple is therefore applied to forward earnings, or the year label is wrong. If 2029 earnings are used with a multiple meant for trailing earnings, all scenario values are too high. If the exit year is earlier, the SEK 215m sales input needs faster growth than the rationale implies. The model input file is not among the extracts, so this cannot be settled here. [GENI-RUN-2026-11-26]
- UNKNOWN: Two balance sheet and capital items are missing from the record. Other provisions of 6,743 TSEK are not explained on the supplied pages; whether they relate to network obligations, pensions or something else is unknown. The 2026 annual meeting also authorised the board to issue new shares up to 10% of those outstanding, which matters for a model with a fixed share count and a new team whose capital allocation is untested. Page 8 supports the authorisation; nothing supplied shows an intention to use it. [GENI-Q3-2026 p12]

- Weakest assumption: The base case exit multiple of 13.0 times earnings, applied to an EPS of about SEK 3.0. Together with the 11.0 and 15.0 multiples in the other scenarios, it determines most of the weighted value. The probability rationales discuss sales and margins but never justify a multiple. The record has no history of the company's own multiple, no peer comparison and no link to growth or cash. It is tagged only as Claude's estimate. The share price has moved from SEK 48.30 a year before the Q3 close to SEK 39.35 at that close and SEK 35.1 now, while EPS rose, so the market has been lowering the multiple. The record does not ask why or whether it continues. It also does not say whether the multiple includes the cash, which could make it too low instead of too high. How to test it: Compare the 13.0 with the company's own multiple range over several years and with small messaging and telecom service companies, on the same trailing or forward basis. Redo the valuation on operating earnings with cash added separately and see whether the result agrees. State the exit year and earnings basis explicitly in the model inputs.
- Scenario probabilities: no change suggested. The weights are less of a problem than the inputs. Moving 10% from the base case to the tails leaves the weighted value almost unchanged (34.83 against 34.87), so the 0.55 base weight is not driving the result. The tails are demanding on both sides. The bear case needs sales of SEK 175m, below FY2025, and a 17% margin, below the 18.9% of 2024, though every quarter shown had positive growth. The bull case needs a full-year 24% margin, a level reached only in Q3 2026 among the quarters shown, plus growth of about 8% a year. The evidence does not clearly favour one tail. The base margin should move down toward reported levels, and the multiple and cash treatment should be justified, before anyone revisits the weights.

What would end the thesis:

- Net sales growth stays at or below 2.4% in both Q4 2026 and Q1 2027. That would rule out the holiday explanation and undercut the base case sales of SEK 215m. Where to see it: Year-end report on 2027-02-11 and the Q1 2027 interim report, net sales growth in the quarterly overview.
- Rolling twelve-month EBIT margin falls below 19.0% while personnel and other external costs grow faster than net sales. That would show the fixed cost base argument has failed. Where to see it: Income statement and quarterly overview in each interim report, starting with the year-end report on 2027-02-11.
- Messaging solutions revenue falls year on year for two quarters in a row, or group gross margin drops back toward the 40.9% of 2024. Either would indicate SMS price pressure or RCS replacing SMS on worse terms. Where to see it: Note 1 net sales split and the gross margin line in the key figures table of the interim reports.
- Operator solutions revenue falls by more than 5% over a full year, not just one quarter, without digitalisation solutions growth making up the lost gross profit. Where to see it: Note 1 net sales split in the year-end reports; gross profit in the income statement.
- Full-year operating cash flow fails to cover the dividend paid, or the dividend is set below SEK 1.75 without a clear use for the cash. Either would break the cash conversion argument. Where to see it: Cash flow statement and dividend proposal in the year-end report on 2027-02-11.
- The CEO or CFO leaves, or the new CCO does not start or leaves early, while growth remains weak. Where to see it: Company press releases and the significant events section of the interim reports; the CCO start date is 2027-01-11.

Numbers in this review that were not found in its input, to be checked by hand: 15.8, 40.9, 44.1, 44.3, 7.1, 18.2, 27.1, 24.4, 6.7, 0.8, 0.3, 1.4, 60.3, 62.4, 2.22, 48.30, 18.9.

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
- price_below, SEK 28

## Decision for the owner

Step 9 stopped: decision price SEK 28.0 against SEK 35.1 on 2026-11-24. Decide whether Generic Sweden goes on the watchlist with a price trigger at SEK 28.0 and a rerun after the year-end report on 2027-02-11.

Recorded decision (2026-11-26): The owner answered yes on 2026-11-26: on the watchlist with a price trigger at the decision price and a rerun after the next report.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Generic Sweden, close 2026-11-24 (snapshot 2026-11-25)
- GENI-RUN-2026-11-26 (other): Generic Sweden pipeline full run v1 (Claude, session), 2026-11-26; scenario inputs in companies/GENI/model_inputs.yaml
- GENI-YE2025 (company_pdf): Generic Sweden AB Bokslutskommuniké 2025 <https://mb.cision.com/Main/660/4306397/3930768.pdf>
- GENI-Q3-2026 (company_pdf): Generic Sweden AB Delårsrapport januari-september 2026 <https://storage.mfn.se/7cbc64e3-6553-4522-99ee-5d65c35bbd96/kvartalsrapport-q3.pdf>
- WEB-PLACERA-CEO (web): Placera (Nyhetsbyrån Direkt): Helene Henriksson från Sinch blir ny vd (2025-02-05) <https://www.placera.se/telegram/helene-henriksson-fran-sinch-blir-ny-vd-2025-02-05>
- WEB-PLACERA-MGMT (web): Placera: Generic annonserar förändringar i bolagets ledningsgrupp (2026-09-28) <https://www.placera.se/pressmeddelanden/generic-sweden-generic-annonserar-forandringar-i-bolagets-ledningsgrupp-20260928>
- WEB-PTS-2G3G (web): PTS: Controlled shutdown of 2G and 3G networks <https://pts.se/en/news-and-press-releases/controlled-shutdown-of-2g-and-3g-networks/>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
