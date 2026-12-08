# Hacksaw (HACK)

Record `HACK-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 61.70 on 2026-12-04. Report currency EUR, price currency SEK.
FX: EUR/SEK 11.3400 on 2026-09-30 (source HACK-FX-IMPLIED).
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/HACK/model.xlsx`.

## Gates

No gate stopped the run.

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 60.05 the price is about 8.5 times LTM EPS of EUR 0.620 at the implied rate; the triage implied growth is -0.0122, so the price assumes slow decline. (Written 2026-12-01, at SEK 60.05 and a 10% required return.) |
| 2 | conditional | Economics are clear (B2B game royalties at about 82% EBIT margin), but which games become hits and which markets stay open cannot be predicted from outside. |
| 3 | conditional | Exceptional returns and cash conversion, an in-house platform (OpenRGS) and growing licensed-market reach; durability is unproven with only two years of public history. |
| 4 | conditional | New CEO appointed in Q3 2026 after the former CEO left; candid that the 2026 game-mix change underperformed; LTIP replaced within a year. |
| 5 | conditional | No debt and EUR 148m cash, but top 10 games give 52% of revenue and a market closure (Brazil, October 2026) can remove revenue at once. |
| 6 | pass | Base case EPS about EUR 0.76 in 2029 on EUR 290m revenue at an 80% margin. |
| 7 | pass | Low operating leverage on revenue (about 1.1x); the swing factor is revenue itself, not margin. |
| 8 | pass | Operating cash flow EUR 140.9m against profit 136.9m in Jan-Sep 2026; capitalised development EUR 3.3m in Q3. |
| 9 | pass | Weighted value about SEK 77.51 and decision price SEK 66.00 after a 15% margin, against SEK 61.70. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: Growth has stalled, and the record does not say so. It leads with 12% year-over-year growth, but page 16 shows quarterly revenue of EUR 57,610 thousand, 59,294 thousand and 58,105 thousand through 2026, so Q3 fell against Q2. A year earlier Q3 rose strongly on Q2, which gives no sign that Q3 is a seasonally weak quarter. The stall came while output surged: 19 (12) in-house and 26 (15) third-party games were launched and the portfolio reached 399 (268) titles. More games and 19% more rounds produced less revenue than the quarter before. The top 10 games' share of GGR rose to 52% from 45%, so newer titles are not replacing the hits. Q3 also came before Brazil's regulated market closed in early October, and management warns that the current mix may affect short-term performance. Against this, the base case needs EUR 290m of revenue, an 80% margin and an exit multiple of 10, while the record puts the current price at about 8.5 times LTM EPS. It therefore needs renewed growth and a higher multiple together, supported mainly by a newly appointed CEO's view that the problem is temporary. If revenue only stays flat, neither the base nor the bull case describes the business. |
| 12 | pass | The Q4 report on 2027-02-16 tests whether revenue growth returns toward rounds growth. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 4.89 | pe 7x | 43.51 |
| base | 50% | 8.46 | pe 9x (capped, was 10x) | 84.73 |
| bull | 20% | 11.41 | pe 9x (capped, was 13x) | 110.47 |

Exit multiples are capped at 9x, the lower of the current P/E and the median of the company's own history. The cap applied to: base, bull.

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

- Weighted value: SEK 77.51
- Net cash included in that value: SEK 5.88 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 66 (rounded to 1)
- The price used (SEK 61.70) is below the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 30%.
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
| delta | net_sales | 1.12% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 0.89% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 1.25% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 0.99% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 76.74 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 77.51) |
| rho | required_return | -1.64% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 61.7 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Game rounds rose 19% in Q3 2026 while revenue rose 12%; management attributes the gap to game and operator mix after a roadmap change it calls a temporary headwind. [HACK-Q3-2026 p2]
- FACT: Brazil withdrew the authorisation of all licensed operators at the end of September 2026 and the regulated market closed in early October. [HACK-Q3-2026 p2]
- FACT: The Board started a share buyback of up to EUR 20m over at most three months after Q3 2026. [HACK-Q3-2026 p15]
- FACT: The 2026-11-03 manual run reached a weighted value of SEK 78 and a 30% decision price of SEK 55. [HACK-RUN-2026-11-03]
- INFERENCE: Falling revenue per game may be structural rather than temporary. [HACK-Q3-2026]
- ASSUMPTION: Scenario revenue, margins, tax, multiples and dividends are Claude's estimates; EUR/SEK 11.34 is used for conversion. [HACK-RUN-2026-12-01, HACK-FX-IMPLIED]
- INFERENCE: Net cash of SEK 5.88 a share is added to each scenario's present value: cash 148.2m less debt 0.0m and cash owed to others 0.0m (EUR, 2026-09-30). [HACK-Q3-2026]
- INFERENCE: No exit P/E above 9 is used. The current P/E is 9.0, and its own history is too short for a median. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Short history; only 2 fiscal years of reported figures (2024 and 2025) in Börsdata. How to find out: Read the IPO prospectus for earlier years; follow more quarters.
- Revenue share of the largest customers and of each market, including Brazil. How to find out: Ask investor relations; check the annual report notes.
- How the new LTIP 2026/2029:2 affects dilution. How to find out: Read the EGM documents of 21 August 2026.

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
- price_below, SEK 66

## Decision for the owner

The price of SEK 61.70 on 2026-12-04 is at or below the decision price of SEK 66.00. Read the red team's challenges, then decide what further checks Hacksaw needs before the report on 2027-02-16.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Hacksaw, close 2026-12-04 (snapshot 2026-12-08)
- HACK-RUN-2026-12-01 (other): Hacksaw pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/HACK/runs/2026-12-01/model_inputs.yaml
- HACK-FX-IMPLIED (borsdata_api): EUR/SEK implied by Börsdata's Q3 2026 SEK values against Hacksaw's EUR figures (correction HACK-C1); not a market rate
- HACK-Q3-2026 (company_pdf): Hacksaw Interim Report January-September 2026 <https://storage.mfn.se/665c9999-1fa5-4619-a32a-bafec7dae1f4/interim-report-q3-2026.pdf>
- HACK-YE2025 (company_pdf): Hacksaw Year-end Report January-December 2025 <https://storage.mfn.se/5f2ab360-2cd6-4347-b7c0-5977a8e27580/year-end-report-2025.pdf>
- HACK-RUN-2026-11-03 (other): Hacksaw manual 12-step run, 2026-11-03 (docs/manual-runs/HACK.md) <https://claude.ai/artifact/YLKd8Le2d3N8ShyWoBzFU4>
- RERUN-2026-12-08 (other): Hacksaw rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
