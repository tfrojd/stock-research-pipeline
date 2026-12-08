# Hacksaw (HACK)

Record `HACK-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 60.05 on 2026-11-30. Report currency EUR, price currency SEK.
FX: EUR/SEK 11.3400 on 2026-09-30 (source HACK-FX-IMPLIED).
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/HACK/runs/2026-12-01/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 60.05 the price is about 8.5 times LTM EPS of EUR 0.620 at the implied rate; the triage implied growth is -0.0122, so the price assumes slow decline. |
| 2 | conditional | Economics are clear (B2B game royalties at about 82% EBIT margin), but which games become hits and which markets stay open cannot be predicted from outside. |
| 3 | conditional | Exceptional returns and cash conversion, an in-house platform (OpenRGS) and growing licensed-market reach; durability is unproven with only two years of public history. |
| 4 | conditional | New CEO appointed in Q3 2026 after the former CEO left; candid that the 2026 game-mix change underperformed; LTIP replaced within a year. |
| 5 | conditional | No debt and EUR 148m cash, but top 10 games give 52% of revenue and a market closure (Brazil, October 2026) can remove revenue at once. |
| 6 | pass | Base case EPS about EUR 0.76 in 2029 on EUR 290m revenue at an 80% margin. |
| 7 | pass | Low operating leverage on revenue (about 1.1x); the swing factor is revenue itself, not margin. |
| 8 | pass | Operating cash flow EUR 140.9m against profit 136.9m in Jan-Sep 2026; capitalised development EUR 3.3m in Q3. |
| 9 | stop (valuation) | Weighted value about SEK 78.5 and decision price SEK 55 after a 30% margin, against SEK 60.05. |
| 10 | pass | Red team complete (separate call, fresh context): Growth has stalled, and the record does not say so. It leads with 12% year-over-year growth, but page 16 shows quarterly revenue of EUR 57,610 thousand, 59,294 thousand and 58,105 thousand through 2026, so Q3 fell against Q2. A year earlier Q3 rose strongly on Q2, which gives no sign that Q3 is a seasonally weak quarter. The stall came while output surged: 19 (12) in-house and 26 (15) third-party games were launched and the portfolio reached 399 (268) titles. More games and 19% more rounds produced less revenue than the quarter before. The top 10 games' share of GGR rose to 52% from 45%, so newer titles are not replacing the hits. Q3 also came before Brazil's regulated market closed in early October, and management warns that the current mix may affect short-term performance. Against this, the base case needs EUR 290m of revenue, an 80% margin and an exit multiple of 10, while the record puts the current price at about 8.5 times LTM EPS. It therefore needs renewed growth and a higher multiple together, supported mainly by a newly appointed CEO's view that the problem is temporary. If revenue only stays flat, neither the base nor the bull case describes the business. |
| 12 | pass | The Q4 report on 2027-02-16 tests whether revenue growth returns toward rounds growth. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 4.99 | pe 7x | 35.69 |
| base | 50% | 8.57 | pe 10x | 81.17 |
| bull | 20% | 11.55 | pe 13x | 136.18 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 190 | 290 | 380 |
| EBIT margin, exit year (decimal) | 0.7400 | 0.8000 | 0.8200 |
| Net financial cost, exit year (millions) | -3 | -3 | -4 |
| Cumulative dividends per share to exit (per share) | 7.7000 | 12 | 14.4000 |
| Shares, exit year (scenario-specific) (millions) | 287 | not set | 285 |
| Tax rate (scenario-specific) (decimal) | 0.1200 | not set | not set |

## Valuation

- Weighted value: SEK 78.53
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 55 (rounded to 1)
- The price used (SEK 60.05) is above the decision price.
- Margin of safety rationale: One 30% margin on final value, as in the 2026-11-03 run. No debt limits ruin risk, but revenue is concentrated in hit games, history is short, and regulation can close markets abruptly.
  - uncertainty: High; growth slowed to 12% in Q3 2026 with revenue per game falling.
  - irreversibility: Moderate; a market closure removes revenue at once.
  - information asymmetry: High; customer and market concentration are not disclosed.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.10 | x | Operating leverage: incremental margin 90.0% / current EBIT margin 82.0% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.12 | x | Operating leverage at the base exit-year margin: incremental margin 90.0% / 80.0% |
| gamma | net_sales | 1.11 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.09 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.11% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 0.97% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 1.23% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 1.07% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 79.01 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 78.53) |
| rho | required_return | -1.74% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | EUR EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Gaming regulation (market closures such as Brazil, licensing changes) (regulatory): Covered by the bear case and qualitative Step 12 checks; not forced into the base case.

## Key facts and claims

- revenue_ltm, LTM Oct-Sep 2026: 230106 EUR thousands [HACK-Q3-2026 p1]
- adjusted_ebit_ltm, LTM Oct-Sep 2026: 189156 EUR thousands [HACK-Q3-2026 p1]
- eps_basic_ltm, LTM Oct-Sep 2026: 0.62 EUR units [HACK-Q3-2026 p1]
- revenue, Q3-2026: 58105 EUR thousands [HACK-Q3-2026 p1]
- revenue_growth_pct, Q3-2026: 12 units [HACK-Q3-2026 p1]
- game_rounds_growth_pct, Q3-2026: 19 units [HACK-Q3-2026 p2]
- top10_games_share_pct, Q3-2026: 52 units [HACK-Q3-2026 p3]
- effective_tax_rate_pct, Q3-2026: 5.50 units [HACK-Q3-2026 p3]
- cash, 2026-09-30: 148192 EUR thousands [HACK-Q3-2026 p9]
- dividends_paid, Jan-Sep 2026: 115678 EUR thousands [HACK-Q3-2026 p11]
- operating_cash_flow, Jan-Sep 2026: 140939 EUR thousands [HACK-Q3-2026 p1]
- shares, 2026-09-30: 289195987 units [HACK-Q3-2026 p16]
- FACT: The price is SEK 60.05 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: Game rounds rose 19% in Q3 2026 while revenue rose 12%; management attributes the gap to game and operator mix after a roadmap change it calls a temporary headwind. [HACK-Q3-2026 p2]
- FACT: Brazil withdrew the authorisation of all licensed operators at the end of September 2026 and the regulated market closed in early October. [HACK-Q3-2026 p2]
- FACT: The Board started a share buyback of up to EUR 20m over at most three months after Q3 2026. [HACK-Q3-2026 p15]
- FACT: The 2026-11-03 manual run reached a weighted value of SEK 78 and a 30% decision price of SEK 55. [HACK-RUN-2026-11-03]
- INFERENCE: Falling revenue per game may be structural rather than temporary. [HACK-Q3-2026]
- ASSUMPTION: Scenario revenue, margins, tax, multiples and dividends are Claude's estimates; EUR/SEK 11.34 is used for conversion. [HACK-RUN-2026-12-01, HACK-FX-IMPLIED]

## Unknowns

- Short history; only 2 fiscal years of reported figures (2024 and 2025) in Börsdata. How to find out: Read the IPO prospectus for earlier years; follow more quarters.
- Revenue share of the largest customers and of each market, including Brazil. How to find out: Ask investor relations; check the annual report notes.
- How the new LTIP 2026/2029:2 affects dilution. How to find out: Read the EGM documents of 21 August 2026.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Growth has stalled, and the record does not say so. It leads with 12% year-over-year growth, but page 16 shows quarterly revenue of EUR 57,610 thousand, 59,294 thousand and 58,105 thousand through 2026, so Q3 fell against Q2. A year earlier Q3 rose strongly on Q2, which gives no sign that Q3 is a seasonally weak quarter. The stall came while output surged: 19 (12) in-house and 26 (15) third-party games were launched and the portfolio reached 399 (268) titles. More games and 19% more rounds produced less revenue than the quarter before. The top 10 games' share of GGR rose to 52% from 45%, so newer titles are not replacing the hits. Q3 also came before Brazil's regulated market closed in early October, and management warns that the current mix may affect short-term performance. Against this, the base case needs EUR 290m of revenue, an 80% margin and an exit multiple of 10, while the record puts the current price at about 8.5 times LTM EPS. It therefore needs renewed growth and a higher multiple together, supported mainly by a newly appointed CEO's view that the problem is temporary. If revenue only stays flat, neither the base nor the bull case describes the business.

Challenges:

- FACT: The record omits that revenue fell sequentially, from EUR 59,294 thousand in Apr-Jun 2026 to EUR 58,105 thousand in Jul-Sep 2026. Adjusted EBIT and profit for the period also slipped slightly. The 12% growth figure reflects gains made in earlier quarters, not current momentum. This changes the meaning of the base rationale that growth 'slows to about 8% a year': from the recent quarterly run-rate, that would be a re-acceleration. [HACK-Q3-2026 p16]
- FACT: The concentration risk is mislabelled and lacks its trend. The record says the top 10 games gave 52% of revenue. Page 3 says 52% (45) of total gross gaming revenue (GGR), which is not Hacksaw's own revenue. The prior-year figure of 45 is left out, so a clear rise in hit dependence appears as a static risk. The record's own qualitative check lists 'Share keeps rising' as contradicting the thesis, and year over year the share has already risen. [HACK-Q3-2026 p3]
- INFERENCE: The base exit multiple of 10 is above the roughly 8.5 times LTM EPS in Step 1, and the record gives no reason for a higher multiple on a slower-growing business. Step 6 dates the base EPS to 2029, while the stated horizon appears to end before that year's earnings are complete. The exit multiple would then be a forward one, and the re-rating against today's trailing multiple is larger than it looks. The base multiple should move down or be justified explicitly. [HACK-RUN-2026-12-01]
- INFERENCE: Release productivity appears to be weakening. Launches rose to 19 (12) in-house and 26 (15) third-party games, and the portfolio grew to 399 (268) titles, yet revenue rose only 12% and top-10 concentration increased. This fits a structural decline in the value of each new title at least as well as a temporary mix issue. The record notes the structural possibility in one line but still gives 50% to a base case that assumes the mix normalises as management says. [HACK-Q3-2026 p3]
- UNKNOWN: Brazil's contribution to revenue is not disclosed in the pages provided. The market closed in early October, so Q3 still includes whatever Brazil earned and the LTM base of EUR 230,106 thousand is not adjusted for it. The macro flag says regulation is 'not forced into the base case', but this closure has already happened and is not a tail risk. The base starting revenue should move down by the Brazil exposure once it is known. [HACK-Q3-2026 p2]
- FACT: Key inputs cannot be audited. Tax rate is null for base and bull, and share count is null for base, so the defaults behind most of the weighted value are not visible. The 5.5% tax rate is cited to page 3, but that extract contains no tax rate. Even the bear case uses 287.0m shares, below the 289,195,987 in issue, although the repurchase is only 'up to' EUR 20 million and LTIP dilution is listed as unknown. The run file has no saved document to check. [HACK-Q3-2026, HACK-RUN-2026-12-01 p16]
- UNKNOWN: Every scenario value scales with EUR/SEK 11.34, which the record describes as implied from data-vendor figures and 'not a market rate'. It is dated 2026-09-30, while the price is from 2026-11-30. The actual market rate at the price date is not in the input. The sensitivities include no currency line, although earnings are in EUR and the price is in SEK. A stronger krona would lower the weighted value and the decision price directly. [HACK-FX-IMPLIED, BORSDATA-PRICE]
- INFERENCE: In the other direction, the record may be too harsh on the balance sheet. Page 9 shows cash of EUR 148,192 thousand with only small lease liabilities. The scenarios appear to value the company as an exit P/E plus dividends, with no line for cash left at exit. Cash not paid out as dividends would get little credit, which matters most in the bear case with its low multiple and low dividends. If confirmed, the bear value should move up somewhat. This does not repair the base growth assumption. [HACK-Q3-2026 p9]

- Weakest assumption: Base-case exit-year net sales of EUR 290m, meaning growth of about 8% a year from LTM revenue of EUR 230,106 thousand, because the game mix normalises as management says. Step 7 calls revenue the swing factor, and the sensitivities show weighted value moving almost one for one with sales. The support is mainly management's statement that the headwind is temporary. The evidence points the other way: revenue fell from Q2 to Q3 2026, revenue lagged 19% rounds growth, top-10 concentration rose to 52% from 45%, and Brazil closed after the quarter. Public history is short, so there is no earlier mix setback and recovery to use as a reference. How to test it: In the Q4 report on 2027-02-16, check whether revenue exceeds the Q2 2026 level of EUR 59,294 thousand, not only the weaker Q3 level, with Brazil gone. Compare revenue growth with rounds growth and the top-10 GGR share with 52%. Ask investor relations for Brazil's share of revenue and for GGR from games released in 2026. Run a flat-revenue case in the pipeline.
- Scenario probabilities: should change (more bear). Base and bull together carry 70% weight, and both need revenue well above a quarterly level that stopped rising in Q3 2026. There is no flat-revenue scenario between bear sales of EUR 190m and base sales of EUR 290m, although flat is what the latest quarters most resemble and Step 1 says the price assumes slow decline. The bear case is adverse but not extreme: its sales are only modestly below full-year 2025 revenue of EUR 197,481 thousand, and it keeps a 74% margin. The bull case leans on a 23% pace that Q3 has already broken and on new verticals with no disclosed revenue. Spreading weight evenly to both tails would raise the weighted value, per the record's own vega line, so that is the wrong correction. Weight should move from base and bull toward bear, or toward an added flat case.

What would end the thesis:

- Q4 2026 revenue is at or below the Q3 2026 level of EUR 58,105 thousand, a second sequential decline. The record's check passes on any figure above 58.1; a result still below the Q2 level of EUR 59,294 thousand should count as unproven, not as confirmation. Where to see it: Q4 report on 2027-02-16, consolidated key financials by quarter.
- Game rounds keep growing clearly faster than revenue in the reports after management's roadmap correction, showing that the fall in revenue per game is structural and not the temporary headwind described. Where to see it: CEO comments and the revenue section of the Q4 2026 report and the following interim reports.
- The top 10 games' share of GGR rises further above 52% while the number of released titles keeps growing, showing that new games are not replacing older hits. Where to see it: Revenue section and the GGR per game title chart in each quarterly report.
- Another significant locally licensed market closes or sharply restricts online games, or the company discloses that Brazil was a material share of revenue with no offsetting growth elsewhere. Where to see it: Company press releases, CEO comments, annual report notes on revenue by market, and regulator announcements.
- Adjusted EBIT margin falls toward the bear-case 74% without revenue growth, showing that more releases and new verticals cost more without paying back, contrary to the claim that they fit within the current cost base. Where to see it: Key financials by quarter and the cash flow line for acquisition of intangible assets in quarterly reports.

## Monitoring (Step 12)

The Q4 report on 2027-02-16 shows whether revenue growth returns after the game-mix correction and how much Brazil cost.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Revenue versus rounds | Revenue growth moves back toward rounds growth | Rounds keep growing while revenue lags | open |
| Hit concentration | Top 10 share falls below 50% with new hits | Share keeps rising | open |
| Licensed markets | More locally licensed markets and disclosed shares | Further closures with revenue exposure | open |
| Capital return | Buyback executed and dividends covered by cash flow | Cash funds speculative verticals without returns | open |
| Leadership | The new CEO keeps the roadmap stable | More senior departures | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Q4 revenue | `revenues` | > 58.10 EUR m | - | quarter | open | Q4 2026 revenue clearly above Q3 2026 (58.1). Börsdata revenue is SEK labelled EUR (HACK-C1); compare the company figure. |

Triggers:

- report, 2027-02-16
- rerun, 2027-02-16
- news, no date given
- price_below, SEK 55

## Decision for the owner

Step 9 stopped: decision price SEK 55 against SEK 60.05 on 2026-11-30. Decide whether Hacksaw goes on the watchlist with a price trigger at SEK 55 and a rerun after the Q4 report on 2027-02-16.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Hacksaw, close 2026-11-30 (snapshot 2026-12-01)
- HACK-RUN-2026-12-01 (other): Hacksaw pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/HACK/runs/2026-12-01/model_inputs.yaml
- HACK-FX-IMPLIED (borsdata_api): EUR/SEK implied by Börsdata's Q3 2026 SEK values against Hacksaw's EUR figures (correction HACK-C1); not a market rate
- HACK-Q3-2026 (company_pdf): Hacksaw Interim Report January-September 2026 <https://storage.mfn.se/665c9999-1fa5-4619-a32a-bafec7dae1f4/interim-report-q3-2026.pdf>
- HACK-YE2025 (company_pdf): Hacksaw Year-end Report January-December 2025 <https://storage.mfn.se/5f2ab360-2cd6-4347-b7c0-5977a8e27580/year-end-report-2025.pdf>
- HACK-RUN-2026-11-03 (other): Hacksaw manual 12-step run, 2026-11-03 (docs/manual-runs/HACK.md) <https://claude.ai/artifact/YLKd8Le2d3N8ShyWoBzFU4>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
