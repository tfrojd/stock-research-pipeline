# Betsson (BETS B)

Record `BETS B-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 98.60 on 2026-12-04. Report currency EUR, price currency SEK.
FX: EUR/SEK 11.3400 on 2026-09-30 (source BETS-FX-IMPLIED).
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/BETS B/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 92.2 the price implies falling after-tax operating profit (triage implied growth -0.0389); a 10% return needs 2029 EPS near EUR 1.1, below the 2025 level of EUR 1.29. (Written 2026-11-26, at SEK 92.20 and a 10% required return.) |
| 2 | conditional | Economics are clear (casino and sportsbook margins, marketing, gaming taxes), but results hinge on regulatory decisions in many countries that outsiders cannot forecast. |
| 3 | conditional | Own platform and sportsbook, licences in 22 countries and a strong Latin American position; a moat against peers, not against regulators. |
| 4 | pass | Long-serving CEO and founder families on the nomination committee; reporting is detailed on regulation and on the B2B customer decline; dividends cut when earnings fell. |
| 5 | conditional | Net cash EUR 98m and an undrawn EUR 75m RCF, but revenue depends on point-of-supply and newly regulated markets where licences can end abruptly (Brazil 2026, Germany exit). |
| 6 | pass | Base case EPS about EUR 1.13 in 2029 on EUR 1.45bn revenue at a 15% EBIT margin. |
| 7 | pass | Operating leverage about 2.3x at today's margin; 1 pt of EBIT margin moves base EPS about 7%. |
| 8 | conditional | Operating cash flow EUR 173.0m against net income 84.1m in Jan-Sep 2026, but capitalised development (EUR 14.2m in Q3) exceeds its amortisation (11.4m). |
| 9 | stop (valuation) | Weighted value about SEK 96.51 and decision price SEK 82.00 after a 15% margin, against SEK 98.60. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-11-26 analysis, with the same growth, margins and probabilities. Its case against: Betsson is growing revenue while earning less from it. In Q3 2026 revenue rose 10%, but gross profit fell 5%, EBIT fell 31% and net income fell 44%. Active customers rose 40%, so the added customers bring in less revenue each. Revenue from locally regulated markets rose 35%, while B2B licence revenue fell to EUR 46.7m from 76.9m. The company blames the higher cost of services on gaming taxes and payment providers, which it does not control and which grow with the very markets that drive growth. On this reading the 2025 EBIT margin of 21.1% came from a revenue mix that is disappearing, and 13.3% is closer to normal than to a trough. The base scenario needs the margin to rise to 15% and revenue to reach EUR 1,450m together, yet the cited pages show no mechanism for the margin gain. Net cash has also fallen to EUR 98.3m from 220.0m after the Rhino acquisition, so there is less room to purchase growth. Brazil, Chile, Argentina and Lithuania all show governments acting on or debating tighter rules or higher taxes. If each new licence brings tax and payment costs like those of 2026, revenue growth may add little profit, and even a P/E of 10 on recovered earnings is generous. |
| 12 | pass | The Q4 report on 2027-02-04 and Brazilian court and congress decisions are the next tests. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 6.97 | pe 7.8x (capped, was 8x) | 59.41 |
| base | 45% | 12.79 | pe 7.8x (capped, was 10x) | 104.33 |
| bull | 20% | 18.21 | pe 7.8x (capped, was 12x) | 143.85 |

Exit multiples are capped at 7.8x, the lower of the current P/E and the median of the company's own history. The cap applied to: bear, base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 1150 | 1450 | 1600 |
| EBIT margin, exit year (decimal) | 0.1100 | 0.1500 | 0.1900 |
| Net financial cost, exit year (millions) | 9 | 6 | 5 |
| Cumulative dividends per share to exit (per share) | 6.4000 | 11.4000 | 13.6000 |
| Minority share of profit, exit year (millions) | 5 | 6 | 7 |

## Valuation

- Weighted value: SEK 96.51
- Net cash included in that value: SEK 5.23 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 82 (rounded to 1)
- The price used (SEK 98.60) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-11-26 used 30%.
  - uncertainty: High; gaming taxes and licensing change quickly across 22 licence countries and point-of-supply markets.
  - irreversibility: Moderate; a market closure ends revenue there at once, though costs can be cut.
  - information asymmetry: Moderate; market-level revenue and the main B2B customer are not disclosed.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.26 | x | Operating leverage: incremental margin 30.0% / current EBIT margin 13.3% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2 | x | Operating leverage at the base exit-year margin: incremental margin 30.0% / 15.0% |
| gamma | net_sales | 2.62 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 2.02 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.14% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.86% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 7.13% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 6.19% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 96.24 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 96.51) |
| rho | required_return | -1.73% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.01 | EUR EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 173.8m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.85% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Gaming regulation and taxes (Brazil ban, EU-wide levy proposal, Latin American and Baltic tax changes, point-of-supply exits) (regulatory): Not forced into a normal DCF beyond the bear case; treated as a regulatory macro variable, as for AcadeMedia and Lundin Gold, with qualitative Step 12 checks.

## Key facts and claims

- revenue, FY2025: 1197 EUR millions [BETS-Q3-2026 p1]
- revenue, Jan-Sep 2026: 922.10 EUR millions [BETS-Q3-2026 p1]
- ebit, FY2025: 253.10 EUR millions [BETS-Q3-2026 p1]
- ebit, Jan-Sep 2026: 122.30 EUR millions [BETS-Q3-2026 p1]
- ebit_margin_pct, Q3-2026: 14.10 units [BETS-Q3-2026 p1]
- gross_margin_pct, Q3-2026: 55.50 units [BETS-Q3-2026 p1]
- eps, FY2025: 1.29 EUR units [BETS-Q3-2026 p1]
- eps, Jan-Sep 2026: 0.59 EUR units [BETS-Q3-2026 p1]
- organic_revenue_growth_pct, Q3-2026: 8.10 units [BETS-Q3-2026 p8]
- b2b_licence_revenue, Q3-2026: 46.70 EUR millions [BETS-Q3-2026 p8]
- locally_regulated_revenue_share_pct, Q3-2026: 77.70 units [BETS-Q3-2026 p8]
- latin_america_revenue, Q3-2026: 116.10 EUR millions [BETS-Q3-2026 p7]
- cash, 2026-09-30: 284.70 EUR millions [BETS-Q3-2026 p10]
- bonds, 2026-09-30: 173.80 EUR millions [BETS-Q3-2026 p10]
- net_financial_debt, 2026-09-30: -98.30 EUR millions [BETS-Q3-2026 p10]
- operating_cash_flow, Jan-Sep 2026: 173 EUR millions [BETS-Q3-2026 p1]
- capitalised_development, Q3-2026: 14.20 EUR millions [BETS-Q3-2026 p8]
- dividend_per_share, FY2025: 0.66 EUR units [BETS-YE2025 p15]
- shares_total, 2026-09-30: 139635838 units [BETS-Q3-2026 p14]
- treasury_shares_c, 2026-09-30: 2747433 units [BETS-Q3-2026 p14]
- treasury_shares_b, 2026-09-30: 1583123 units [BETS-Q3-2026 p14]
- FACT: The price is SEK 98.6 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Higher gaming taxes and higher payment-provider costs drove cost of services up; the gross margin fell to 55.5% from 64.2% in Q3 2026. [BETS-Q3-2026 p8]
- FACT: B2B licence revenue fell to EUR 46.7m from 76.9m in Q3 2026, mainly because of lower revenue from one B2B customer. [BETS-Q3-2026 p8]
- FACT: Brazil's president issued an immediate ban on online gambling on 2026-09-25, subject to congress within 120 days; Betsson's Brazilian subsidiary suspended registrations, deposits and marketing. [BETS-Q3-2026 p11]
- FACT: Betsson exited Germany; the licence expired on 2026-07-03. [BETS-Q3-2026 p11]
- FACT: The European Commission estimated a 3% EU-wide levy could raise about EUR 1.9bn a year; it needs unanimous approval and Malta may veto it. [BETS-Q3-2026 p10]
- FACT: Average daily revenue to 18 October in Q4 2026 was 11.0% above the Q4 2025 average, with a sportsbook margin well below the eight-quarter average. [BETS-Q3-2026 p3]
- FACT: Rhino Entertainment (Ontario and Canada B2C, plus middleware and front-end technology) was consolidated from August 2026. [BETS-Q3-2026 p3]
- INFERENCE: Part of the 2026 margin fall is structural, because revenue is moving from untaxed point-of-supply markets to taxed local licences. [BETS-Q3-2026 p8]
- ASSUMPTION: EUR/SEK of 11.34 is the rate implied by Börsdata's Q3 2026 data, used for EPS conversion; the exit-date rate is unknown. [BETS-FX-IMPLIED]
- ASSUMPTION: Scenario revenue, margins, multiples and dividends are Claude's estimates; the second half of the 2025 dividend is assumed paid before 2026-11-26. [BETS-RUN-2026-11-26]
- INFERENCE: Net cash of SEK 5.23 a share is added to each scenario's present value: cash 284.7m less debt 173.8m and cash owed to others 48.5m (EUR, 2026-09-30). [BETS-Q3-2026]
- INFERENCE: No exit P/E above 7.8 is used. The current P/E is 10.8, and the median of its own history is 7.8. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-11-26 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Identity and market of the B2B customer whose revenue fell. How to find out: Annual report related-party and B2B notes; ask investor relations.
- Revenue from Brazil and from point-of-supply markets. How to find out: Not disclosed by country; ask investor relations or read capital-markets presentations.
- Ex-dividend date of the second 2025 dividend instalment. How to find out: Betsson's dividend page or the Nasdaq Stockholm corporate-action calendar.
- Outcome of Brazil's congressional vote and Supreme Court challenge. How to find out: Follow the 120-day deadline from 2026-09-25 and Betsson's next reports.

## Monitoring (Step 12)

The Q4 report on 2027-02-04 shows the margin trend after the World Cup and the dividend proposal. Brazil's 120-day congressional deadline from 2026-09-25 falls in January 2027.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Brazil | Courts or congress suspend the ban and licences are kept | The ban is confirmed and the market closes | open |
| Gross margin | Gross margin stabilises near 56% or recovers | Further gaming-tax increases push it below 54% | open |
| B2B licence revenue | Recovers toward EUR 70m a quarter with Rhino technology | Keeps falling below EUR 45m a quarter | open |
| Point-of-supply markets | Local licences obtained as markets regulate | Market exits without a replacement licence | open |
| EU levy | Proposal dropped or vetoed | A levy is agreed in the 2028-2034 budget | open |
| Latin America | Growth continues with stable marketing as a share of revenue | Growth fades after the World Cup or currencies fall sharply | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 15 % | below 12 | quarter | open | Base case 15%; Q3 2026 was 14.1%. Börsdata values are SEK labelled EUR (correction BETS-C1); the ratio is unaffected. |

Triggers:

- report, 2027-02-04
- rerun, 2027-02-04
- news, no date given
- price_below, SEK 82

## Decision for the owner

Step 9 stopped: decision price SEK 82.00 against SEK 98.60 on 2026-12-04. Decide whether Betsson is on the watchlist with a price trigger at SEK 82.00 and a rerun after the report on 2027-02-04.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Betsson, close 2026-12-04 (snapshot 2026-12-08)
- BETS-RUN-2026-11-26 (other): Betsson pipeline full run v1 (Claude, session), 2026-11-26; scenario inputs in companies/BETS B/model_inputs.yaml
- BETS-FX-IMPLIED (borsdata_api): EUR/SEK implied by Börsdata's Q3 2026 SEK values against Betsson's EUR figures (validation correction BETS-C1); not a market rate
- BETS-YE2025 (company_pdf): Betsson AB Year-end report 1 January - 31 December 2025 <https://mb.cision.com/Main/1067/4302799/3918186.pdf>
- BETS-Q3-2026 (company_pdf): Betsson AB Interim report January-September 2026 <https://mb.cision.com/Main/1067/4413422/4331435.pdf>
- RERUN-2026-12-08 (other): Betsson rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
