# Betsson (BETS B)

Record `BETS B-2026-11-26` (schema 0.5.0). Analysis date 2026-11-26, data cutoff 2026-11-25.
Price used: SEK 92.20 on 2026-11-24. Report currency EUR, price currency SEK.
FX: EUR/SEK 11.3400 on 2026-09-30 (source BETS-FX-IMPLIED).
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/BETS B/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 92.2 the price implies falling after-tax operating profit (triage implied growth -0.0389); a 10% return needs 2029 EPS near EUR 1.1, below the 2025 level of EUR 1.29. |
| 2 | conditional | Economics are clear (casino and sportsbook margins, marketing, gaming taxes), but results hinge on regulatory decisions in many countries that outsiders cannot forecast. |
| 3 | conditional | Own platform and sportsbook, licences in 22 countries and a strong Latin American position; a moat against peers, not against regulators. |
| 4 | pass | Long-serving CEO and founder families on the nomination committee; reporting is detailed on regulation and on the B2B customer decline; dividends cut when earnings fell. |
| 5 | conditional | Net cash EUR 98m and an undrawn EUR 75m RCF, but revenue depends on point-of-supply and newly regulated markets where licences can end abruptly (Brazil 2026, Germany exit). |
| 6 | pass | Base case EPS about EUR 1.13 in 2029 on EUR 1.45bn revenue at a 15% EBIT margin. |
| 7 | pass | Operating leverage about 2.3x at today's margin; 1 pt of EBIT margin moves base EPS about 7%. |
| 8 | conditional | Operating cash flow EUR 173.0m against net income 84.1m in Jan-Sep 2026, but capitalised development (EUR 14.2m in Q3) exceeds its amortisation (11.4m). |
| 9 | stop (valuation) | Weighted value about SEK 108 and decision price SEK 76 after a 30% margin, against SEK 92.2. |
| 10 | pass | Red team complete (separate call, fresh context): Betsson is growing revenue while earning less from it. In Q3 2026 revenue rose 10%, but gross profit fell 5%, EBIT fell 31% and net income fell 44%. Active customers rose 40%, so the added customers bring in less revenue each. Revenue from locally regulated markets rose 35%, while B2B licence revenue fell to EUR 46.7m from 76.9m. The company blames the higher cost of services on gaming taxes and payment providers, which it does not control and which grow with the very markets that drive growth. On this reading the 2025 EBIT margin of 21.1% came from a revenue mix that is disappearing, and 13.3% is closer to normal than to a trough. The base scenario needs the margin to rise to 15% and revenue to reach EUR 1,450m together, yet the cited pages show no mechanism for the margin gain. Net cash has also fallen to EUR 98.3m from 220.0m after the Rhino acquisition, so there is less room to purchase growth. Brazil, Chile, Argentina and Lithuania all show governments acting on or debating tighter rules or higher taxes. If each new licence brings tax and payment costs like those of 2026, revenue growth may add little profit, and even a P/E of 10 on recovered earnings is generous. |
| 12 | pass | The Q4 report on 2027-02-04 and Brazilian court and congress decisions are the next tests. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 6.97 | pe 8x | 51.38 |
| base | 45% | 12.79 | pe 10x | 114.89 |
| bull | 20% | 18.21 | pe 12x | 191.02 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 1150 | 1450 | 1600 |
| EBIT margin, exit year (decimal) | 0.1100 | 0.1500 | 0.1900 |
| Net financial cost, exit year (millions) | 9 | 6 | 5 |
| Cumulative dividends per share to exit (per share) | 6.4000 | 11.4000 | 13.6000 |
| Minority share of profit, exit year (millions) | 5 | 6 | 7 |

## Valuation

- Weighted value: SEK 107.89
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 76 (rounded to 1)
- The price used (SEK 92.20) is above the decision price.
- Margin of safety rationale: One 30% margin on final value. Net cash limits financial risk, but a large share of earnings can be removed by a single government decision, as Brazil showed in September 2026, and the B2B licence revenue depends heavily on one customer whose identity and market are not disclosed.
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
| delta | net_sales | 1.94% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 7.13% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 6.48% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 108.52 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 107.89) |
| rho | required_return | -1.81% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 92.2 at the 2026-11-24 close. [BORSDATA-PRICE]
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

## Unknowns

- Identity and market of the B2B customer whose revenue fell. How to find out: Annual report related-party and B2B notes; ask investor relations.
- Revenue from Brazil and from point-of-supply markets. How to find out: Not disclosed by country; ask investor relations or read capital-markets presentations.
- Ex-dividend date of the second 2025 dividend instalment. How to find out: Betsson's dividend page or the Nasdaq Stockholm corporate-action calendar.
- Outcome of Brazil's congressional vote and Supreme Court challenge. How to find out: Follow the 120-day deadline from 2026-09-25 and Betsson's next reports.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Betsson is growing revenue while earning less from it. In Q3 2026 revenue rose 10%, but gross profit fell 5%, EBIT fell 31% and net income fell 44%. Active customers rose 40%, so the added customers bring in less revenue each. Revenue from locally regulated markets rose 35%, while B2B licence revenue fell to EUR 46.7m from 76.9m. The company blames the higher cost of services on gaming taxes and payment providers, which it does not control and which grow with the very markets that drive growth. On this reading the 2025 EBIT margin of 21.1% came from a revenue mix that is disappearing, and 13.3% is closer to normal than to a trough. The base scenario needs the margin to rise to 15% and revenue to reach EUR 1,450m together, yet the cited pages show no mechanism for the margin gain. Net cash has also fallen to EUR 98.3m from 220.0m after the Rhino acquisition, so there is less room to purchase growth. Brazil, Chile, Argentina and Lithuania all show governments acting on or debating tighter rules or higher taxes. If each new licence brings tax and payment costs like those of 2026, revenue growth may add little profit, and even a P/E of 10 on recovered earnings is generous.

Challenges:

- FACT: The base rationale says the margin recovers 'as marketing in Latin America matures'. Page 8 does not support marketing as the cause of the fall. Marketing was 15% of B2C revenue, down from 16% a year earlier. The damage was in gross margin, 55.5% against 64.2%, which the company attributes to gaming taxes and payment-provider costs. The base case also assumes taxes stay at the 2026 level, so the main cause of the fall is not reversed. The stated recovery mechanism addresses the wrong cost line. [BETS-Q3-2026 p8]
- FACT: The record leaves out a decisive Brazil date. Page 11 says all existing authorisations were scheduled to expire on 25 October 2026 unless the ban was suspended or modified before then. The analysis is dated 2026-11-26, after that date, yet the record treats the January 2027 congressional deadline as the next test and lists 'licences are kept' as an open outcome. Whether the licence had already lapsed should have been checked before the scenarios were weighted. The input does not say what happened. [BETS-Q3-2026 p11]
- INFERENCE: The record may overstate Brazil, which argues against too harsh a bear case. The margin-of-safety text says a large share of earnings can be removed by one decision, 'as Brazil showed', but Brazilian revenue is listed as unknown. Page 7 credits Argentina, Peru and Colombia for Latin American growth, not Brazil. Page 3 shows daily revenue to 18 October 11.0% above the Q4 2025 average, after Brazilian deposits were suspended. This suggests Brazil was small for the Group. It shows regulatory risk in kind, not a proven large earnings loss. [BETS-Q3-2026 p3]
- FACT: The Step 4 reason says 'dividends cut when earnings fell' and uses it as evidence of good capital allocation. Page 15 of the year-end report shows the ordinary dividend was EUR 0.66 against 0.657 the year before. The total fell only because the earlier year included an extra EUR 0.10. The ordinary dividend was not cut. The real test comes with the next proposal, after Jan-Sep 2026 EPS fell to EUR 0.59 from 1.04. [BETS-YE2025 p15]
- UNKNOWN: Profit is leaking below EBIT and the record does not examine it. In Q3 2026 EBIT fell 31% but net income fell 44%, with EBIT of EUR 46.1m becoming net income of 28.2m. The cited pages do not split this between financial items, currency effects and tax. The base case assumes only EUR 6.0m of net financial cost for the whole exit year and the bear case 9.0m. Without the income statement and tax note, the step from EBIT to EPS is unverified in every scenario. [BETS-Q3-2026 p1]
- FACT: The B2B claim omits a sentence that changes its meaning. Page 8 says the fall against last year is mainly one customer, but the fall against the previous quarter is mainly a lower sportsbook margin. The latest sequential drop is therefore not evidence that the customer 'keeps shrinking', as the bear rationale says. The monitoring level of EUR 45m a quarter could also be breached by sports results alone, especially as page 3 reports a significantly lower sportsbook margin early in Q4. The check needs to separate the two causes. [BETS-Q3-2026 p8]
- FACT: Chile is missing from the claims and named risks. Page 11 describes court-ordered blocking of unauthorised gambling sites, a 19 percent digital VAT regime under which Betsson is registered, and no licensing framework in force. That combines new tax with possible loss of access in the region that carries the growth story: Latin American revenue was EUR 116.1m, up 51.8%. Chilean revenue is not disclosed in the input, so the size of the exposure is UNKNOWN. [BETS-Q3-2026 p11]
- INFERENCE: The balance sheet comfort is dated. Net cash of EUR 98.3m is at 30 September, while the record assumes the second dividend instalment was paid before the analysis date, so current net cash is probably lower. Net cash was 220.0m a year earlier. Page 10 adds that regulations require part of the cash to be reserved for customer balances and jackpots, and that EUR 99.6m of bonds mature in September 2027. None of this signals distress, but 'net cash limits financial risk' is stated with too little qualification. [BETS-Q3-2026, BETS-RUN-2026-11-26 p10]

- Weakest assumption: The exit-year EBIT margin recovers to 15% in the base case and 19% in the bull case, from 13.3% in Jan-Sep 2026, while revenue growth keeps coming from locally taxed markets. The record calculates that one point of EBIT margin moves weighted value by about 6.5%, so this input carries much of the value. Its support is a marketing argument that page 8 does not back up. The record's own inference says part of the margin fall is structural, which conflicts with a bull case returning toward 21.1%. Q3 2026 at 14.1% was above the nine-month average, but gross margin was 55.5% against 56.7% for the nine months, so the cost line that caused the fall was still weakening. How to test it: Split the change in cost of services into gaming taxes, payment costs and other items using the annual report notes. Then compare gross margin and operating expenses as a share of revenue over the next reports. The assumption gains support if gross margin stabilises near 56% while operating expenses grow more slowly than revenue. It fails if EBIT margin gains depend only on a favourable sportsbook margin or on higher capitalised development.
- Scenario probabilities: should change (more bear). The bull case looks too easy at its current weight. It needs revenue growth near 8%, a B2B recovery, a margin of 19% and a higher multiple all at once, while the record itself calls part of the margin fall structural. The base case already contains a recovery without a supported mechanism, so it is not a neutral midpoint. The bear margin of 11% is not far below the current 13.3%, and lower sales alone could explain much of that gap, leaving little room for further tax increases. The counterweight is real: revenue growth continued after Brazilian deposits stopped, and the bear case puts sales below the 2025 level. That argues for a modest shift away from the bull case, not for a collapse scenario.

What would end the thesis:

- Gross margin falls below 54% while revenue from locally regulated markets keeps growing, showing that growth itself dilutes profit. Where to see it: Key data table and the Expenses section of the Q4 report on 2027-02-04 and later interim reports.
- Quarterly EBIT margin falls below 12.0% without an unusually low sportsbook margin or a one-off cost to explain it. Where to see it: Key data table in the quarterly reports, read against the sportsbook margin and its eight-quarter rolling average.
- B2B licence revenue falls below EUR 45m a quarter and the company attributes it to customer volume or a lost contract, not to the sportsbook margin. Where to see it: Group revenue section of the quarterly reports, in the paragraph on licence revenue for system delivery to B2B customers.
- Another significant Latin American market, such as Argentina, Peru, Colombia or Chile, closes, blocks access or raises gaming taxes materially, and regional revenue or Group gross margin then declines. Where to see it: Regulatory update and Latin America sections of the quarterly reports; government and regulator announcements.
- The Brazilian ban is confirmed or the licences have lapsed, and Betsson reports a write-down or revenue loss large enough to reduce Group earnings visibly. Where to see it: Brazilian congress and Federal Supreme Court decisions; regulatory update and income statement in the report on 2027-02-04.

Numbers in this review that were not found in its input, to be checked by hand: 450.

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
- price_below, SEK 76

## Decision for the owner

Step 9 stopped: decision price SEK 76 against SEK 92.2 on 2026-11-24. Decide whether Betsson goes on the watchlist with a price trigger at SEK 76 and a rerun after the Q4 report on 2027-02-04.

Recorded decision (2026-11-26): The owner answered yes on 2026-11-26: on the watchlist with a price trigger at the decision price and a rerun after the next report.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Betsson B, close 2026-11-24 (snapshot 2026-11-25)
- BETS-RUN-2026-11-26 (other): Betsson pipeline full run v1 (Claude, session), 2026-11-26; scenario inputs in companies/BETS B/model_inputs.yaml
- BETS-FX-IMPLIED (borsdata_api): EUR/SEK implied by Börsdata's Q3 2026 SEK values against Betsson's EUR figures (validation correction BETS-C1); not a market rate
- BETS-YE2025 (company_pdf): Betsson AB Year-end report 1 January - 31 December 2025 <https://mb.cision.com/Main/1067/4302799/3918186.pdf>
- BETS-Q3-2026 (company_pdf): Betsson AB Interim report January-September 2026 <https://mb.cision.com/Main/1067/4413422/4331435.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
