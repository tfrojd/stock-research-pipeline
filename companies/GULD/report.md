# Guldbrev (GULD)

Record `GULD-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 14.60 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/GULD/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 13.8 the price is under 4 times LTM earnings and the share has fallen from SEK 22.2 in January 2026; the triage implied growth is -0.2391, so the price assumes a steep fall in profit. (Written 2026-12-01, at SEK 13.80 and a 10% required return.) |
| 2 | conditional | Volumes follow the gold price and media attention to it, which an outsider cannot forecast; marketing spend and gross margin are the controllable drivers. |
| 3 | conditional | A capital-light consumer gold-purchasing model with high returns, now working in Germany, but little to stop competitors and demand that swings with gold. |
| 4 | pass | Candid that the Q3 margin is lower than wanted; dividends and a buyback return cash; FY2025 figures were restated in the Q3 report and the restatement is disclosed. |
| 5 | conditional | Net cash SEK 34.8m and a new SEK 80m overdraft facility; the main fragility is revenue tied to the gold price. |
| 6 | pass | Base case EPS about SEK 2.2 in 2029 on SEK 380m net sales at a 15% margin. |
| 7 | pass | Operating leverage about 1.7x at the current margin; volume (gold attention) is the swing factor. |
| 8 | conditional | Operating cash flow was -14.5 MSEK in Q3 2026, partly money transferred to Pareto under the swap; inventory is small. |
| 9 | stop (valuation) | Weighted value about SEK 11.72 and decision price SEK 10.00 after a 15% margin, against SEK 14.60. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: Earnings may have peaked on a burst of gold-price attention, and the core business already looks weaker. In Q3 2026 net sales rose 8 percent, yet operating profit fell to 16.9 MSEK from 26.2 MSEK. The CEO puts the German burden at only about 1.5 MSEK, so most of the fall seems to come from elsewhere: higher marketing costs and a lower gross margin. That fits a business with low entry barriers paying more to win each gram of gold. The CEO also says Q1 media focus drove more temporary transactions, so the nine-month and LTM figures behind the low multiple include demand that may not return. Cash is weaker than the net cash label suggests. Q3 operating cash flow was negative, the new overdraft is already drawn, dividends in the first nine months exceeded operating cash flow, and a current tax liability of 26,171 TSEK sits against net cash of SEK 34.8m. The base case then assumes that sales fall, the margin stays at the Q3 level and the market pays a higher multiple than today. If marketing costs stay high while volumes shrink, the margin would not stay at that level, and the low multiple would prove to be a fair price for peak earnings. |
| 12 | pass | The year-end report on 2027-03-09 shows Q4 volumes and the dividend. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 0.62 | pe 4x (capped, was 6x) | 5.14 |
| base | 45% | 2.21 | pe 4x (capped, was 8x) | 12.56 |
| bull | 20% | 4.26 | pe 4x (capped, was 10x) | 21.34 |

Exit multiples are capped at 4x, the lower of the current P/E and the median of the company's own history. The cap applied to: bear, base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 200 | 380 | 550 |
| EBIT margin, exit year (decimal) | 0.0800 | 0.1500 | 0.2000 |
| Net financial cost, exit year (millions) | 0.0000 | 0.0000 | -1 |
| Cumulative dividends per share to exit (per share) | 1.3000 | 3.2000 | 4.8000 |

## Valuation

- Weighted value: SEK 11.72
- Net cash included in that value: SEK 1.70 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 10 (rounded to 0.50)
- The price used (SEK 14.60) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 30%.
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
| delta | net_sales | 1.44% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 6.67% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 4.12% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 11.79 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 11.72) |
| rho | required_return | -1.40% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 14.6 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Q3 2026 margin was lowered by higher marketing costs and a lower gross margin as Germany becomes a larger share; volume of gold per customer was lower than in Q1 when media focus on the gold price was greatest. [GULD-Q3-2026 p2]
- FACT: Pareto Securities bought 582,105 shares for about SEK 10.9m in Q3 2026 under the synthetic buyback, and the parent signed an SEK 80m overdraft facility. [GULD-Q3-2026 p1]
- INFERENCE: Net sales and earnings follow consumers' willingness to part with gold, which rises with the gold price and media attention. [GULD-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples, share count and dividends are Claude's estimates. [GULD-RUN-2026-12-01]
- INFERENCE: Net cash of SEK 1.70 a share is added to each scenario's present value: cash 43.6m less debt 0.0m and cash owed to others 8.7m (SEK, 2026-09-30). [GULD-Q3-2026]
- INFERENCE: No exit P/E above 4 is used. The current P/E is 4.0, and its own history is too short for a median. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Short history; only 4 fiscal years of reported figures. How to find out: Read the listing prospectus; follow more quarters.
- Exact share count after the synthetic buyback (shares held by Pareto under the swap). How to find out: Q4 2026 report share note.
- Customer volumes and marketing cost per customer. How to find out: Ask investor relations.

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
- price_below, SEK 10

## Decision for the owner

Step 9 stopped: decision price SEK 10.00 against SEK 14.60 on 2026-12-04. Decide whether Guldbrev is on the watchlist with a price trigger at SEK 10.00 and a rerun after the report on 2027-03-09.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Guldbrev, close 2026-12-04 (snapshot 2026-12-08)
- GULD-RUN-2026-12-01 (other): Guldbrev pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/GULD/model_inputs.yaml
- GULD-YE2025 (company_pdf): Guldbrev Holding Bokslutskommuniké 2025 <https://storage.mfn.se/c52fb039-c4c0-4bff-9428-c1c3b2395943/guldbrev-bokslutskommunike-2025.pdf>
- GULD-Q3-2026 (company_pdf): Guldbrev Holding Delårsrapport Q3 2026 <https://storage.mfn.se/6b653f98-675a-4449-90cf-69ba4ac3ca83/guldbrev-holding-delarsrapport-q3-2026.pdf>
- RERUN-2026-12-08 (other): Guldbrev rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
