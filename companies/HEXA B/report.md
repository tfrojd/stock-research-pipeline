# Hexagon (HEXA B)

Record `HEXA B-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 110.75 on 2026-12-04. Report currency EUR, price currency SEK.
FX: EUR/SEK 11.3400 on 2026-09-30 (source HEXA-FX-IMPLIED).
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/HEXA B/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | conditional | At SEK 108.55 the price is about 30 times adjusted earnings per share (22.6 euro cent for Q1-Q3 2026); the triage implied growth of 0.003 rested on pre-separation figures and overstated how cheap the share is. (Written 2026-12-01, at SEK 108.5 and a 10% required return.) |
| 2 | conditional | Many businesses (measurement sensors, software, geospatial, autonomy, robotics); 2026 figures are distorted by the Octave separation and large one-off gains. |
| 3 | pass | Global leader in metrology and geospatial sensors with software attached; high gross margin and recurring revenue. |
| 4 | conditional | Large reported adjustments (EUR 1,812.6m in Q1-Q3 2026, mainly gains on the separation and divestments) make reported profit hard to read. |
| 5 | pass | Net debt EUR 488.7m (0.3 times EBITDA) after the separation; cash and credit lines EUR 3.3bn. |
| 6 | pass | Base case EPS about EUR 0.35 in 2029 on EUR 5.0bn net sales at a 25% EBIT margin. |
| 7 | pass | Operating leverage about 1.6x; the exit multiple is the main sensitivity. |
| 8 | conditional | Adjusted figures exclude amortisation of surplus values and other items; cash conversion 60% in Q3 2026 by Hexagon's definition. |
| 9 | stop (valuation) | Weighted value about SEK 39.43 and decision price SEK 34.00 after a 15% margin, against SEK 110.8. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: The base scenario extrapolates from a peak-looking year. Q3 organic growth of 13% was the highest in five years and came from sensors and robotics at +20%, while recurring revenue grew only 3%. Part of the surge is tied to Ukraine-related defence demand and a rebound from destocking in China, neither of which is clearly durable. Quality is weaker than the headline: gross margin fell to 61.6% from 63.7%, EBIT1 margin fell to 26.5% from 27.1%, and EBIT1 benefits from capitalising more R&D (77.5 MEUR) than is amortised (51.5 MEUR). With all R&D expensed and Robotics included, the margin is 24.0%, below the base case's 25%. Base net sales of 5,000 MEUR therefore need growth to continue from a high point while the capitalisation benefit shrinks. The case against the record itself is different: its valuation stop rests on exit multiples with no cited evidence, and several inputs (financial cost, omitted equity investments) lean too harsh. The conclusion may be right, but it is less well supported than the record implies. |
| 12 | pass | The Q4 report on 2027-01-28 is the first full year of the continuing group. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 2.85 | pe 10.7x (capped, was 16x) | 29.72 |
| base | 50% | 3.99 | pe 10.7x (capped, was 22x) | 40.96 |
| bull | 20% | 4.91 | pe 10.7x (capped, was 26x) | 50.16 |

Exit multiples are capped at 10.7x, the lower of the current P/E and the median of the company's own history. The cap applied to: bear, base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 4200 | 5000 | 5600 |
| EBIT margin, exit year (decimal) | 0.2200 | 0.2500 | 0.2700 |
| Net financial cost, exit year (millions) | 80 | 70 | 60 |
| Cumulative dividends per share to exit (per share) | 2.8000 | 3.3000 | 3.8000 |

## Valuation

- Weighted value: SEK 39.43
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 34 (rounded to 1)
- The price used (SEK 110.75) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 25%.
  - uncertainty: Moderate; 2026 growth is partly cyclical sensor demand.
  - irreversibility: Low; net debt 0.3 times EBITDA.
  - information asymmetry: Moderate; heavy use of adjusted measures.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.60 | x | Operating leverage: incremental margin 40.0% / current EBIT margin 25.0% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.60 | x | Operating leverage at the base exit-year margin: incremental margin 40.0% / 25.0% |
| gamma | net_sales | 1.71 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.52 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.69% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.59% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 4.24% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 3.97% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 39.33 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 39.43) |
| rho | required_return | -1.84% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | EUR EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 488.7m x floating share 50% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.21% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales_continuing, FY2025 (restated): 3999.30 EUR millions [HEXA-Q3-2026 p16]
- net_sales, Q3-2026: 1049.10 EUR millions [HEXA-Q3-2026 p16]
- organic_growth_pct, Q3-2026: 13 units [HEXA-Q3-2026 p5]
- ebit1_margin_pct, Q3-2026: 26.50 units [HEXA-Q3-2026 p6]
- adjusted_eps_cent, Q1-Q3 2026: 22.60 EUR units [HEXA-Q3-2026 p13]
- adjustments_operating_earnings, Q1-Q3 2026: 1812.60 EUR millions [HEXA-Q3-2026 p16]
- net_debt, 2026-09-30: 488.70 EUR millions [HEXA-Q3-2026 p9]
- shares_thousands, Q3-2026: 2684378 thousands [HEXA-Q3-2026 p16]
- FACT: The price is SEK 110.75 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Octave was separated on 22 May 2026 and the reports now present continuing operations without it. [HEXA-Q3-2026 p2]
- FACT: Organic growth was 13% in Q3 2026, with sensors and robotic solutions +20% and recurring revenues +3%. [HEXA-Q3-2026 p5]
- INFERENCE: The triage screen's low implied growth came from Börsdata's pre-separation, SEK-labelled-EUR figures, not from the continuing group. [HEXA-AR2025, HEXA-Q3-2026]
- ASSUMPTION: Dividends of about SEK 1.4-2.0 a share are assumed; the reports read do not give the 2025 dividend amount. [HEXA-RUN-2026-12-01]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates; EUR/SEK 11.34 is used for conversion. [HEXA-RUN-2026-12-01, HEXA-FX-IMPLIED]
- INFERENCE: No net cash is added to the value. Net debt (EUR 488.7m on 2026-09-30). [RERUN-2026-12-08]
- INFERENCE: No exit P/E above 10.7 is used. The current P/E is 10.7, and the median of its own history is 28.2. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Dividend per share for 2025 and the policy after the separation. How to find out: Annual report 2025 dividend proposal; AGM minutes.
- Full-year continuing-operations adjusted EPS for 2025. How to find out: Restated quarterly tables in the 2026 reports.

## Monitoring (Step 12)

The Q4 report on 2027-01-28 shows the first full year of the continuing group.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Software | Recurring revenue growth back above 6% | Stays near 3% or lower | open |
| Margins | EBIT1 margin above 26% with robotics costs included | Margin below 24% | open |
| Adjustments | Reported and adjusted earnings converge after 2026 | Large adjustments continue | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Organic growth | `company report (organic growth)` | >= 5 % | below 0.00 | quarter | open | Q3 2026 organic growth was 13%. |

Triggers:

- report, 2027-01-28
- rerun, 2027-01-28
- price_below, SEK 34

## Decision for the owner

Step 9 stopped: decision price SEK 34.00 against SEK 110.8 on 2026-12-04. Decide whether Hexagon is on the watchlist with a price trigger at SEK 34.00 and a rerun after the report on 2027-01-28.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Hexagon, close 2026-12-04 (snapshot 2026-12-08)
- HEXA-RUN-2026-12-01 (other): Hexagon pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/HEXA B/model_inputs.yaml
- HEXA-FX-IMPLIED (borsdata_api): EUR/SEK implied by Börsdata's Q3 2026 SEK values against Hexagon's EUR figures (correction HEXA-C1); not a market rate
- HEXA-AR2025 (company_pdf): Hexagon AB Annual Report and Sustainability Report 2025 <https://mb.cision.com/Main/387/4324219/3996400.pdf>
- HEXA-Q3-2026 (company_pdf): Hexagon AB Interim Report 1 January - 30 September 2026 <https://mb.cision.com/Main/387/4413836/4335597.pdf>
- RERUN-2026-12-08 (other): Hexagon rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
