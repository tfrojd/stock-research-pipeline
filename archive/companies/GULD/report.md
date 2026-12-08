# Guldbrev (GULD)

Record `GULD-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 13.80 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/GULD/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 13.8 the price is under 4 times LTM earnings and the share has fallen from SEK 22.2 in January 2026; the triage implied growth is -0.2391, so the price assumes a steep fall in profit. |
| 2 | conditional | Volumes follow the gold price and media attention to it, which an outsider cannot forecast; marketing spend and gross margin are the controllable drivers. |
| 3 | conditional | A capital-light consumer gold-purchasing model with high returns, now working in Germany, but little to stop competitors and demand that swings with gold. |
| 4 | pass | Candid that the Q3 margin is lower than wanted; dividends and a buyback return cash; FY2025 figures were restated in the Q3 report and the restatement is disclosed. |
| 5 | conditional | Net cash SEK 34.8m and a new SEK 80m overdraft facility; the main fragility is revenue tied to the gold price. |
| 6 | pass | Base case EPS about SEK 2.2 in 2029 on SEK 380m net sales at a 15% margin. |
| 7 | pass | Operating leverage about 1.7x at the current margin; volume (gold attention) is the swing factor. |
| 8 | conditional | Operating cash flow was -14.5 MSEK in Q3 2026, partly money transferred to Pareto under the swap; inventory is small. |
| 9 | stop (valuation) | Weighted value about SEK 17.2 and decision price SEK 12.0 after a 30% margin, against SEK 13.8. |
| 10 | pass | Red team complete (separate call, fresh context): Earnings may have peaked on a burst of gold-price attention, and the core business already looks weaker. In Q3 2026 net sales rose 8 percent, yet operating profit fell to 16.9 MSEK from 26.2 MSEK. The CEO puts the German burden at only about 1.5 MSEK, so most of the fall seems to come from elsewhere: higher marketing costs and a lower gross margin. That fits a business with low entry barriers paying more to win each gram of gold. The CEO also says Q1 media focus drove more temporary transactions, so the nine-month and LTM figures behind the low multiple include demand that may not return. Cash is weaker than the net cash label suggests. Q3 operating cash flow was negative, the new overdraft is already drawn, dividends in the first nine months exceeded operating cash flow, and a current tax liability of 26,171 TSEK sits against net cash of SEK 34.8m. The base case then assumes that sales fall, the margin stays at the Q3 level and the market pays a higher multiple than today. If marketing costs stay high while volumes shrink, the margin would not stay at that level, and the low multiple would prove to be a fair price for peak earnings. |
| 12 | pass | The year-end report on 2027-03-09 shows Q4 volumes and the dividend. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 0.62 | pe 6x | 4.25 |
| base | 45% | 2.21 | pe 8x | 17.40 |
| bull | 20% | 4.30 | pe 10x | 39.61 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 200 | 380 | 550 |
| EBIT margin, exit year (decimal) | 0.0800 | 0.1500 | 0.2000 |
| Net financial cost, exit year (millions) | 0.0000 | 0.0000 | -1 |
| Cumulative dividends per share to exit (per share) | 1.3000 | 3.2000 | 4.8000 |

## Valuation

- Weighted value: SEK 17.24
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 12 (rounded to 0.50)
- The price used (SEK 13.80) is above the decision price.
- Margin of safety rationale: One 30% margin on final value. Net cash limits ruin risk, but earnings depend on the gold price and media attention, history is short (four fiscal years) and the company is very small.
  - uncertainty: High; Q3 2026 margin fell to 15.1% from 25.3%.
  - irreversibility: Low; asset-light with net cash.
  - information asymmetry: Moderate; customer volumes and marketing efficiency are not reported in detail.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.72 | x | Operating leverage: incremental margin 35.0% / current EBIT margin 20.3% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2.33 | x | Operating leverage at the base exit-year margin: incremental margin 35.0% / 15.0% |
| gamma | net_sales | 1.87 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.62 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.33% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.86% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 6.67% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 5.32% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 17.69 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 17.24) |
| rho | required_return | -1.71% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Gold price and media attention to it (commodity): Treated as a commodity driver through the bear and bull cases; not forecast in the base case.

## Key facts and claims

- net_sales, FY2025: 404929 SEK thousands [GULD-Q3-2026 p1]
- net_sales, Q1-Q3 2026: 387391 SEK thousands [GULD-Q3-2026 p1]
- operating_margin_pct, Q3-2026: 15.10 units [GULD-Q3-2026 p1]
- operating_margin_pct, Q3-2025: 25.30 units [GULD-Q3-2026 p1]
- eps, Q1-Q3 2026: 2.93 SEK units [GULD-Q3-2026 p1]
- eps, FY2025: 3.39 SEK units [GULD-Q3-2026 p1]
- operating_cash_flow, Q3-2026: -14472 SEK thousands [GULD-Q3-2026 p1]
- cash, 2026-09-30: 43569 SEK thousands [GULD-Q3-2026 p8]
- dividends_paid, Q1-Q3 2026: 42414 SEK thousands [GULD-Q3-2026 p10]
- FACT: The price is SEK 13.8 at the 2026-11-30 close, against SEK 22.2 at the end of January 2026. [BORSDATA-PRICE]
- FACT: Q3 2026 margin was lowered by higher marketing costs and a lower gross margin as Germany becomes a larger share; volume of gold per customer was lower than in Q1 when media focus on the gold price was greatest. [GULD-Q3-2026 p2]
- FACT: Pareto Securities bought 582,105 shares for about SEK 10.9m in Q3 2026 under the synthetic buyback, and the parent signed an SEK 80m overdraft facility. [GULD-Q3-2026 p1]
- INFERENCE: Net sales and earnings follow consumers' willingness to part with gold, which rises with the gold price and media attention. [GULD-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples, share count and dividends are Claude's estimates. [GULD-RUN-2026-12-01]

## Unknowns

- Short history; only 4 fiscal years of reported figures. How to find out: Read the listing prospectus; follow more quarters.
- Exact share count after the synthetic buyback (shares held by Pareto under the swap). How to find out: Q4 2026 report share note.
- Customer volumes and marketing cost per customer. How to find out: Ask investor relations.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Earnings may have peaked on a burst of gold-price attention, and the core business already looks weaker. In Q3 2026 net sales rose 8 percent, yet operating profit fell to 16.9 MSEK from 26.2 MSEK. The CEO puts the German burden at only about 1.5 MSEK, so most of the fall seems to come from elsewhere: higher marketing costs and a lower gross margin. That fits a business with low entry barriers paying more to win each gram of gold. The CEO also says Q1 media focus drove more temporary transactions, so the nine-month and LTM figures behind the low multiple include demand that may not return. Cash is weaker than the net cash label suggests. Q3 operating cash flow was negative, the new overdraft is already drawn, dividends in the first nine months exceeded operating cash flow, and a current tax liability of 26,171 TSEK sits against net cash of SEK 34.8m. The base case then assumes that sales fall, the margin stays at the Q3 level and the market pays a higher multiple than today. If marketing costs stay high while volumes shrink, the margin would not stay at that level, and the low multiple would prove to be a fair price for peak earnings.

Challenges:

- INFERENCE: The record's margin claim leans on Germany and leaves out the key figure. The CEO says Germany burdened Q3 operating profit by about 1.5 MSEK, while group operating profit fell to 16.9 MSEK from 26.2 MSEK. He also says Germany is only one reason ('bland annat') for the lower gross margin. Most of the profit decline is therefore not explained by the German loss, which points to pressure in the core markets. The Germany check in the record would miss this. [GULD-Q3-2026 p2]
- FACT: The record says an SEK 80m overdraft was signed but not that it is already in use. The balance sheet shows 8,744 TSEK drawn at 30 September 2026, and the cash flow statement shows the same amount as a new loan in Q3. Only 40 MSEK of the facility is available from Q3; the rest comes during 2027. The record's own contradicting sign, 'Returns funded by the new overdraft', is still marked open although Q3 combined negative operating cash flow, transfers to Pareto and a drawn overdraft. [GULD-Q3-2026 p8]
- INFERENCE: Net cash of SEK 34.8m overstates the cushion. The same balance sheet carries a current tax liability of 26,171 TSEK, which is a near-term claim on that cash. Dividends of 42,414 TSEK in the first nine months also exceeded operating cash flow of 28,870 TSEK, though that cash flow is reduced by money moved to Pareto. The cumulative dividends in the base scenario need better cash conversion than 2026 has shown so far. [GULD-Q3-2026 p10]
- FACT: The base scenario's text and inputs do not match. The rationale says net sales stay near the 2025-2026 level and Germany keeps growing, but the input is SEK 380m. That is below FY2025 (404,929 TSEK) and below the first nine months of 2026 alone (387,391 TSEK). The base case is really a contraction case. Either the sales input is too low for the stated story, which would understate value, or the story should say that volumes fall. [GULD-Q3-2026 p1]
- INFERENCE: The base margin is not conservative for the base sales level. The 15.1 percent margin in Q3 was earned in a quarter with growing sales of 111,860 TSEK, a faster pace than the base exit year implies. The record itself uses a 35.0% incremental margin. Applied to a fall from the Q3 pace to SEK 380m, that points to a margin below 15%, unless marketing is cut or the gross margin recovers. The record does not make that argument. [GULD-Q3-2026, GULD-RUN-2026-12-01 p1]
- INFERENCE: The bear case is mild by the record's own logic. It drops sales to SEK 200m but keeps an 8% EBIT margin. With the record's 35.0% incremental margin, a fall of that size from the base level would remove most or all operating profit. An 8% margin requires fast cuts in marketing, while the bear rationale says marketing costs stay high. The sales level itself is plausible, since FY2025 sales had just grown 125 percent. The bear margin should move down or be justified. [GULD-RUN-2026-12-01, GULD-Q3-2026 p1]
- INFERENCE: Nine-month EPS of 2.93 may include non-recurring items, which would flatter the 'under 4 times LTM earnings' argument. Profit after financial items (82,086 TSEK) is above operating profit (78,653 TSEK). In the same period the company received 20,000 TSEK from disposing of financial assets, and a housing-association share carried at 16,104 TSEK left the balance sheet. A disposal gain is a likely explanation, but the extracts do not confirm it. The record does not adjust for this or mention it. [GULD-Q3-2026 p10]
- UNKNOWN: Exposure under the Pareto swap is not quantified. Other receivables, which include money transferred to Pareto, rose to 34,043 TSEK from 4,244 TSEK at year-end 2025. The share price has since fallen to SEK 13.8. If the company bears the price risk on the swapped shares, a loss or further collateral could follow. The terms, the accounting treatment and any loss after 30 September are not in the input. The record lists only the share count as unknown, not this exposure. [GULD-Q3-2026, BORSDATA-PRICE p8]

- Weakest assumption: The exit multiples: 6.0 times earnings in the bear case, 8.0 in the base case and 10.0 in the bull case. The record says the share trades at under 4 times LTM earnings, so every scenario, including the bear, ends on a higher multiple than today's. The exit multiple scales most of the value in each scenario, yet no cited page, peer set or trading history supports it. The record describes the scenario multiples as Claude's estimates. A higher multiple on lower, normalised earnings can be defended, but the record does not make that case. The bear case describes a shrinking, very small company with low entry barriers and fading demand, which is where a low multiple is most likely to persist. The sensitivity table tests sales, margin, probabilities and required return, but not the exit multiple. How to test it: Have the pipeline rerun all scenarios with the exit multiple at today's LTM level and add an exit-multiple sensitivity. Compare the result with the share's own multiple history since listing and with listed consumer gold-purchasing or similar small cyclical companies. Also restate today's multiple on Q3 2026 earnings power instead of LTM earnings that include the Q1 attention peak.
- Scenario probabilities: should change (more bear). The base case has the largest weight, but Q3 evidence leans toward the bear story: margin fell to 15.1 from 25.3 percent, gold volume per customer is below Q1, and Germany explains little of the profit drop. The bull case needs higher sales, a margin near 20% and the highest multiple together, and its high value lifts the weighted value strongly for a 0.2 weight. Evidence the other way: the CEO says growth rose each month in Q3, German gross margin is improving, and base sales are below nine-month 2026 sales. That supports a higher base sales input more than a higher bull weight. Weight should move from bull toward bear.

What would end the thesis:

- Quarterly operating margin falls below 10 percent, the record's own contradiction level, without a German loss large enough to explain it. Where to see it: Year-end report on 2027-03-09 and later interim reports: key figures table and the CEO's comment on the German burden.
- Net sales fall year on year in both Q4 2026 and Q1 2027 while marketing costs do not fall with them, showing that 2026 demand was driven by temporary attention. Where to see it: Income statement and CEO comment in the year-end report on 2027-03-09 and the following Q1 report.
- Overdraft use rises above the 8,744 TSEK drawn at 30 September 2026 while dividends or transfers to Pareto continue and operating cash flow does not cover them. Where to see it: Balance sheet line 'Checkräkningskredit' and the financing section of the cash flow statement.
- The company reports a material loss, write-down or added collateral on the Pareto swap. Where to see it: Notes on the swap agreement, the 'Övriga fordringar' line and financial items in the year-end report.
- The company enters more new markets while group gross margin keeps falling and Germany still lowers operating profit, showing that expansion adds sales but not profit. Where to see it: CEO comment and income statement in coming interim reports; press releases on market launches.

Numbers in this review that were not found in its input, to be checked by hand: 16.9, 26.2, 1.5.

## Monitoring (Step 12)

The year-end report on 2027-03-09 shows whether volumes held in Q4 and what dividend is proposed.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Volumes | Net sales stay near 2026 levels in Q4 and Q1 | Net sales fall sharply as gold attention fades | open |
| Germany | German growth with improving gross margin | Germany keeps diluting the margin | open |
| Capital return | Dividend and buyback from operating cash flow | Returns funded by the new overdraft | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| operating margin | `operating_income / revenues` | >= 15 % | below 10 | quarter | open | Base case 15%; Q3 2026 was 15.1%. |

Triggers:

- report, 2027-03-09
- rerun, 2027-03-09
- news, no date given
- price_below, SEK 12

## Decision for the owner

Step 9 stopped: decision price SEK 12.0 against SEK 13.8 on 2026-11-30. Decide whether Guldbrev goes on the watchlist with a price trigger at SEK 12.0 and a rerun after the year-end report on 2027-03-09.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Guldbrev, close 2026-11-30 (snapshot 2026-12-01)
- GULD-RUN-2026-12-01 (other): Guldbrev pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/GULD/model_inputs.yaml
- GULD-YE2025 (company_pdf): Guldbrev Holding Bokslutskommuniké 2025 <https://storage.mfn.se/c52fb039-c4c0-4bff-9428-c1c3b2395943/guldbrev-bokslutskommunike-2025.pdf>
- GULD-Q3-2026 (company_pdf): Guldbrev Holding Delårsrapport Q3 2026 <https://storage.mfn.se/6b653f98-675a-4449-90cf-69ba4ac3ca83/guldbrev-holding-delarsrapport-q3-2026.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
