# Upsales (UPSALE)

Record `UPSALE-2026-12-07` (schema 0.6.0). Analysis date 2026-12-07, data cutoff 2026-12-07.
Price used: SEK 25.40 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `beef20d0dd`, workbook `companies/UPSALE/runs/2026-12-07b/model.xlsx`.

## Gates

No gate stopped the run.

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | The latest close is in the company input, not in the reports. The input gives a current trailing P/E of 15.7 against a trailing median of 26.0 and a next-year median of 35.6, so the stock trades well below its own history. The earnings base changed: Aira was distributed in May 2026 and Q3 margins are flattered by timing and one-off income. The price could be wrong either way, so the record continues. (UPSALE-Q3-2026 p4, UPSALE-Q3-2026 p2) |
| 2 | pass | Earnings move with the ARR line and with cost timing. ARR rose MSEK 0.6 in the quarter, and personnel costs were KSEK -48,412 for Jan-Sep 2026 against KSEK -51,443 a year earlier. Operating leverage is high on a cost base with a large personnel line; the CEO attributes Q3 margins to vacation timing and MSEK 1.6 of one-off partnership income. The drivers are observable from the reports, so there is no binary stop. (UPSALE-Q3-2026 p1, UPSALE-Q3-2026 p7, UPSALE-Q3-2026 p2) |
| 3 | conditional | Returns on capital look high in the printed figures: total equity is KSEK 16,967 and net cash is MSEK 36.4 at 30 September 2026. The moat evidence is mostly company statements, such as a strong LTV/CAC ratio and an AI-native product. The CEO links slow growth to a slow market, many no-decisions and strong competition. Durability depends on ARR growth, which was 4.7% over twelve months. Conditional, not a stop. (UPSALE-Q3-2026 p8, UPSALE-Q3-2026 p4, UPSALE-Q3-2026 p3, UPSALE-Q3-2026 p2, UPSALE-Q3-2026 p1) |
| 4 | conditional | The year-end letter expected revenue growth to accelerate through 2026, but Q3 ARR growth was 4.7% over twelve months. A new CEO from 31 July 2026 will switch the primary earnings metric to EBITDAC for 2027, a metric the pack does not define. Q3 excludes Aira while the prior comparatives include it. Warrant transfer deadlines for the CEO were extended during a closed period. Reported figures reconcile internally; the forecast gap and the metric switch need watching. (UPSALE-YE2025 p3, UPSALE-Q3-2026 p1, UPSALE-Q3-2026 p2, UPSALE-Q3-2026 p4, UPSALE-Q3-2026 p6) |
| 5 | conditional | No borrowings line is printed, and the CEO describes the company as debt free. Cash is MSEK 36.4 and non-current lease liabilities are KSEK 1,332. Prepaid and accrued income is KSEK 61,345, and changes in current liabilities were KSEK -17,101 for Jan-Sep 2026, so an unwind of prepayments would draw on cash. Customer and product concentration and churn are not printed. One risk needs watching: the prepaid-income unwind. No single event is shown to permanently impair the equity. (UPSALE-Q3-2026 p2, UPSALE-Q3-2026 p4, UPSALE-Q3-2026 p8, UPSALE-Q3-2026 p10) |
| 6 | pass | Each scenario uses five inputs: sales growth from the FY2025 base, EBIT margin, net financial cost, exit P/E on next-year EPS and dividend growth. The starting points are the printed FY2025 EBIT margin of 18.6% and ARR growth of 4.7% over twelve months; the Q3 EBIT margin of 38.7% is flagged as timing-affected. Margins and growth are ASSUMPTIONS and no private facts are inferred. Probabilities are judgments tied to scenario drivers. (UPSALE-YE2025 p12, UPSALE-Q3-2026 p1, UPSALE-Q3-2026 p11, UPSALE-Q3-2026 p2) |
| 7 | pass | Incremental margin is an ASSUMPTION at 0.5. The printed FY2025 figures show EBIT rising faster than net sales: operating income went from KSEK 22,913 to KSEK 28,223 while net sales went from KSEK 144,769 to KSEK 152,031. That supports a high incremental margin on a largely fixed cost base. The model computes the option-style measures; the exit multiple and the EBIT margin are likely the most sensitive inputs because the exit is on next-year EPS. (UPSALE-YE2025 p8) |
| 8 | conditional | Cash from operations for Jan-Sep 2026 was KSEK 23,681 against net income of KSEK 21,413. Income tax paid was KSEK -4,458 against income tax of KSEK -6,753. Capitalised development costs of KSEK 7,023 in Jan-Sep 2026 sit inside operating income, and were KSEK 17,057 in FY2025. Dividend paid is KSEK -17,229 in the cash flow but KSEK -23,144 in the equity statement, and the pack does not explain the gap. Conditional until the gap and the Aira accounting are checked. (UPSALE-Q3-2026 p10, UPSALE-Q3-2026 p7, UPSALE-Q3-2026 p9, UPSALE-YE2025 p8) |
| 9 | pass | Weighted value SEK 34.95 and decision price SEK 29.70 after a 15% margin, against SEK 25.40. |
| 10 | pass | Red team complete (separate call, fresh context): The base and bull rest on exit net sales set against a FY2025 base consolidated with Aira, a subsidiary distributed in May 2026 whose size is not printed. ARR, the cleanest recurring measure, grew 4.7% over twelve months and rose only 0.6 MSEK in Q3, a quarter the CEO calls the slowest. FY2025 ARR growth of 7.8% followed 1.0% in FY2024 and a strong Q4, so the slowdown may be a return to trend rather than a break. Reported profit is flattered by vacation timing, 1.6 MSEK of one-off income and capitalised development costs booked inside operating income. Cash was roughly flat over nine months despite positive operating cash flow, because dividends and capitalised spending absorbed it, while accrued expenses and prepaid income of KSEK 61,345 sit above cash. The FY2025 dividend was cut to 0.75 from 1.50, and the CEO changed on 31 July 2026. Headcount fell to 48 from 69, but that comparison crosses the Aira perimeter. Against the base: its ARR assumption is the recent rate, its sales inputs are not reconciled to ARR or an ex-Aira base, and its exit multiple of 18 on next-year EPS is compared with a trailing 15.7 on a different basis. |
| 12 | pass | Checks and triggers are listed under monitoring. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 1.10 | pe 12x | 15.13 |
| base | 45% | 1.91 | pe 18x | 34.10 |
| bull | 20% | 2.94 | pe 26x | 71.55 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 158.2000 | 184.8000 | 222.6000 |
| EBIT margin, exit year (decimal) | 0.1500 | 0.2200 | 0.2800 |
| Net financial cost, exit year (millions) | 0.3200 | 0.1800 | 0.0000 |
| Cumulative dividends per share to exit (per share) | 1.2900 | 1.5700 | 1.7400 |

## Valuation

- Weighted value: SEK 34.95
- Net cash included in that value: SEK 2.16 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 29.70 (rounded to 0.10)
- The price used (SEK 25.40) is below the decision price.
- Margin of safety rationale: Flat 15%, the default in config/valuation.yaml.
  - uncertainty: Whether the earnings base after the Aira distribution is comparable, whether Q3 margins persist, and whether ARR growth turns up as the year-end report expected.
  - irreversibility: Product headcount cuts and the change of CEO are largely done. Lost ARR from churn is hard to recover quickly, and the small equity base means one weak year matters.
  - information asymmetry: The Aira effect on comparatives, the EBITDAC definition and the dividend gap cannot be verified from the pack. The company's own investment case page is referred to in the year-end report but is not in the pack.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.69 | x | Operating leverage: incremental margin 50.0% / current EBIT margin 18.6% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2.27 | x | Operating leverage at the base exit-year margin: incremental margin 50.0% / 22.0% |
| gamma | net_sales | 3.32 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 2.33 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.28% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.98% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 4.57% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 3.97% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 35.87 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 34.95) |
| rho | required_return | -1.76% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- EU-US data framework and US CLOUD Act access (political): Not in any scenario's drivers. The company describes it as a possible tailwind; it is treated as an unmodelled political risk.
- Swedish tax treatment of the Aira distribution (legal): Not modelled. No tax amounts are printed in the pack, so any tax exposure is UNKNOWN.
- European procurement shift toward domestic providers (political): Company view only. Not forced into the base case; no scenario relies on it.

## Key facts and claims

- revenues, FY2025: 152031 SEK thousands [UPSALE-YE2025 p8]
- operating_income, FY2025: 28223 SEK thousands [UPSALE-YE2025 p8]
- profit_to_equity_holders, FY2025: 22455 SEK thousands [UPSALE-YE2025 p8]
- earnings_per_share, FY2025: 1.33 SEK units [UPSALE-YE2025 p8]
- capitalised_development_costs, FY2025: 17057 SEK thousands [UPSALE-YE2025 p8]
- operating_cash_flow, FY2025: 35205 SEK thousands [UPSALE-YE2025 p11]
- dividend_per_share, FY2025: 0.75 SEK units [UPSALE-YE2025 p6]
- revenues, Q3-2026: 42308 SEK thousands [UPSALE-Q3-2026 p7]
- operating_income, Q3-2026: 16388 SEK thousands [UPSALE-Q3-2026 p7]
- profit_to_equity_holders, Q3-2026: 13057 SEK thousands [UPSALE-Q3-2026 p7]
- earnings_per_share, Q3-2026: 0.78 SEK units [UPSALE-Q3-2026 p7]
- revenues, 9M-2026: 124516 SEK thousands [UPSALE-Q3-2026 p7]
- operating_income, 9M-2026: 27890 SEK thousands [UPSALE-Q3-2026 p7]
- profit_to_equity_holders, 9M-2026: 21413 SEK thousands [UPSALE-Q3-2026 p7]
- earnings_per_share, 9M-2026: 1.27 SEK units [UPSALE-Q3-2026 p7]
- capitalised_development_costs, 9M-2026: 7023 SEK thousands [UPSALE-Q3-2026 p7]
- income_tax, 9M-2026: -6753 SEK thousands [UPSALE-Q3-2026 p7]
- operating_cash_flow, 9M-2026: 23681 SEK thousands [UPSALE-Q3-2026 p10]
- income_tax_paid, 9M-2026: -4458 SEK thousands [UPSALE-Q3-2026 p10]
- changes_in_current_liabilities, 9M-2026: -17101 SEK thousands [UPSALE-Q3-2026 p10]
- dividend_paid, 9M-2026: -17229 SEK thousands [UPSALE-Q3-2026 p10]
- dividend_equity_statement, 9M-2026: -23144 SEK thousands [UPSALE-Q3-2026 p9]
- cash, 2026-09-30: 36371 SEK thousands [UPSALE-Q3-2026 p8]
- lease_liabilities_noncurrent, 2026-09-30: 1332 SEK thousands [UPSALE-Q3-2026 p8]
- accrued_expenses_and_prepaid_income, 2026-09-30: 61345 SEK thousands [UPSALE-Q3-2026 p8]
- total_equity, 2026-09-30: 16967 SEK thousands [UPSALE-Q3-2026 p8]
- shares, Q3-2026: 16838375 units [UPSALE-Q3-2026 p7]
- arr, 2026-09-30: 154593 SEK thousands [UPSALE-Q3-2026 p11]
- ebitda, Q3-2026: 19489 SEK thousands [UPSALE-Q3-2026 p11]
- employees, 2026-09-30: 48 units [UPSALE-Q3-2026 p4]
- FACT: The price is SEK 25.4 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Q3-2026 net sales were MSEK 42.3 (38.2), up 10.9%, and EBIT was MSEK 16.4 (10.9). These Q3 figures exclude Aira, which was distributed in May 2026. [UPSALE-Q3-2026 p4]
- FACT: ARR at 30 September 2026 was MSEK 154.6, an increase of 4.7% over the last 12 months, and ARR rose MSEK 0.6 during the quarter. [UPSALE-Q3-2026 p1]
- FACT: The year-end letter said the conditions for continued acceleration in revenue growth were clearly in place. ARR growth for FY2025 was 7.8%. (UPSALE-YE2025 p3, UPSALE-YE2025 p12) [UPSALE-YE2025 p3]
- FACT: Aira was distributed on 22 May 2026 through the Lex ASEA route. Jan-Sep 2026 results include Aira up to 21 May 2026, and prior period comparatives include Aira for the full periods presented. (UPSALE-Q3-2026 p2, UPSALE-Q3-2026 p4) [UPSALE-Q3-2026 p2]
- FACT: The CEO letter reports a Q3 EBITDA margin of 46%, the highest in a quarter, and says Q3 margins are higher than expected for other quarters because of vacation timing. Q3 includes MSEK 1.6 of non-recurring partnership income. [UPSALE-Q3-2026 p2]
- FACT: The CEO says management will switch the primary earnings metric to EBITDAC for 2027. [UPSALE-Q3-2026 p2]
- FACT: Johan Kallblad became CEO on 31 July 2026; founder Daniel Wikberg remains on the Board. A CEO warrant programme of up to 348,132 warrants, about 2.1% dilution, was resolved on 22 September 2026. (UPSALE-Q3-2026 p6, UPSALE-Q3-2026 p5) [UPSALE-Q3-2026 p6]
- FACT: The Board extended the CEO warrant deadlines because the CEO was in a closed period. The warrants are to be transferred at market value no later than 26 October 2026. [UPSALE-Q3-2026 p6]
- FACT: The board proposed a FY2025 dividend below the prior year's amount, and the CEO wrote that growth should be prioritized over dividends. [UPSALE-YE2025 p4]
- FACT: A December 2025 product reorganisation phased out about 14 positions. The company says the process was negotiated with the union and was not driven by cost reduction. (UPSALE-YE2025 p4, UPSALE-YE2025 p6, UPSALE-YE2025 p7) [UPSALE-YE2025 p4]
- FACT: Employees at period end were 48, against 69 a year earlier. [UPSALE-Q3-2026 p4]
- FACT: Net cash at 30 September 2026 was MSEK 36.4 (20.5). Net cash is defined as cash and bank balances minus interest-bearing liabilities, excluding lease liabilities. (UPSALE-Q3-2026 p4, UPSALE-Q3-2026 p16) [UPSALE-Q3-2026 p4]
- FACT: Accrued expenses and prepaid income were KSEK 61,345 at 30 September 2026, against KSEK 76,421 at 31 December 2025. [UPSALE-Q3-2026 p8]
- INFERENCE: Prepaid income is printed above cash, so part of the liquidity may be needed to deliver services already billed. Whether any cash is owed to customers or restricted is not printed. [UPSALE-Q3-2026 p8]
- FACT: Subscription revenue was 92.4% of net sales in Jul-Sep 2026, against 95.9% a year earlier. [UPSALE-Q3-2026 p11]
- FACT: Cash flow from operating activities for Jan-Sep 2026 was KSEK 23,681 against net income of KSEK 21,413, and changes in current liabilities were KSEK -17,101. (UPSALE-Q3-2026 p10, UPSALE-Q3-2026 p7) [UPSALE-Q3-2026 p10]
- FACT: The cash flow statement shows dividend paid of KSEK -17,229 for Jan-Sep 2026, while the equity statement shows KSEK -23,144. The pack does not explain the difference. (UPSALE-Q3-2026 p10, UPSALE-Q3-2026 p9) [UPSALE-Q3-2026 p10]
- FACT: Capitalised development costs were KSEK 17,057 in FY2025 and KSEK 7,023 in Jan-Sep 2026, shown within operating income. (UPSALE-YE2025 p8, UPSALE-Q3-2026 p7) [UPSALE-YE2025, UPSALE-Q3-2026 p8]
- UNKNOWN: The size of Aira in the comparatives and in 2026 before 21 May is not printed, so the CEO's organic growth statement of 11% cannot be checked from the pack. (UPSALE-Q3-2026 p2, UPSALE-Q3-2026 p4) [UPSALE-Q3-2026 p2]
- ASSUMPTION: The Jan-Sep 2026 EBIT margin is not printed. Scenario EBIT margins are ASSUMPTIONS, using the printed FY2025 EBIT margin as context. (UPSALE-Q3-2026 p7, UPSALE-YE2025 p12) [UPSALE-Q3-2026, UPSALE-YE2025 p7]
- INFERENCE: Net cash from the 2026-09-30 balance sheet is SEK 36.4 million. SEK 2.16 a share is added to each scenario. [UPSALE-Q3-2026]
- INFERENCE: Own P/E history on the next four quarters' EPS, 52 month-ends from 2021-09 to 2025-12: median 35.6, middle half 27.1 to 41.9. The current trailing P/E is 15.7. [BORSDATA-PRICE, BORSDATA-REPORTS]
- ASSUMPTION: Scenario growth, margins, multiples, dividends and probabilities are the model's estimates. [FULL-RUN-2026-12-07b]

## Unknowns

- Aira's net sales and EBIT in the 2025 comparatives and in 2026 up to 21 May 2026 are not printed, so organic growth cannot be checked. How to find out: Q2-2026 interim report and the group note on the Aira distribution; neither is in the pack.
- Quarterly figures for Q1-2026 and Q2-2026 are not in the pack, so a four-quarter history cannot be built from the record. How to find out: Q1 and Q2 2026 interim reports (dates in the financial calendar: 22 April 2026 and 22 July 2026).
- Customer concentration, churn rate and customer count are not printed. How to find out: Annual report 2026 (28 April 2027 per the financial calendar) and the year-end report 2026 (17 February 2027).
- Whether any cash is restricted or belongs to customers (customer_cash) is not printed. How to find out: Cash and liquidity note in the annual report 2026.
- No borrowings line is printed in the balance sheet; the current lease liability is not printed separately. How to find out: Year-end report 2026 balance sheet and lease note.
- EBITDAC is named as the primary earnings metric for 2027 but is not defined in the pack. How to find out: Definitions section of the year-end report 2026 (17 February 2027).
- Dividend paid in Jan-Sep 2026 differs between the cash flow statement, the equity statement and the parent company statements. How to find out: Notes on dividends in the annual report 2026 and the annual general meeting resolution of 15 May 2026.
- Tax treatment and any tax exposure from the Aira distribution under the Lex ASEA route are not printed. How to find out: Tax note in the annual report 2026 and company tax disclosures.
- Long-term financial goals that the CEO says will be published with the year-end 2026 report are not yet available. How to find out: Year-end report 2026 (17 February 2027).

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-haiku-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The base and bull rest on exit net sales set against a FY2025 base consolidated with Aira, a subsidiary distributed in May 2026 whose size is not printed. ARR, the cleanest recurring measure, grew 4.7% over twelve months and rose only 0.6 MSEK in Q3, a quarter the CEO calls the slowest. FY2025 ARR growth of 7.8% followed 1.0% in FY2024 and a strong Q4, so the slowdown may be a return to trend rather than a break. Reported profit is flattered by vacation timing, 1.6 MSEK of one-off income and capitalised development costs booked inside operating income. Cash was roughly flat over nine months despite positive operating cash flow, because dividends and capitalised spending absorbed it, while accrued expenses and prepaid income of KSEK 61,345 sit above cash. The FY2025 dividend was cut to 0.75 from 1.50, and the CEO changed on 31 July 2026. Headcount fell to 48 from 69, but that comparison crosses the Aira perimeter. Against the base: its ARR assumption is the recent rate, its sales inputs are not reconciled to ARR or an ex-Aira base, and its exit multiple of 18 on next-year EPS is compared with a trailing 15.7 on a different basis.

Challenges:

- INFERENCE: Perimeter: Q3 2026 excludes Aira, distributed in May 2026, while prior comparatives include it. Every scenario's exit net sales (158.2, 184.8, 222.6 MSEK) is set against the FY2025 base of KSEK 152,031, which was consolidated with Aira. Aira's size is not printed, so the 11.5% nine-month and 10.9% Q3 growth figures mix perimeters. The record uses 11.5% as a confirming check without this caveat. [UPSALE-Q3-2026, UPSALE-YE2025 p4]
- INFERENCE: ARR trend: the record reads 4.7% over twelve months as a slowdown from 7.8% in FY2025. But FY2024 ARR growth was 1.0%, and the 7.8% was lifted by a Q4 that added 5.3 MSEK, called the strongest quarterly contribution in three years. The bear may be closer to the multi-year trend than to a break. The base's 'ARR near its recent rate' does not say whether that means 4.7% or 7.8%. [UPSALE-YE2025 p12]
- INFERENCE: Bull and base drivers are mostly company statements: the acceleration claim, churn decline, AI growth and LTV/CAC are tagged 'more likely'. The Q3 CEO letter qualifies LTV/CAC: the metrics 'do not prove the linear scalability' of investment, and such investment can take 12 to 18 months to recoup. The Q3 pack prints no churn figure, so the base's 'churn kept low' rests on the year-end letter. The CEO also describes limited ARR growth over the last few years. [UPSALE-Q3-2026, UPSALE-YE2025 p3]
- INFERENCE: Earnings quality: capitalised development costs sit inside operating income (KSEK 7,128 in FY2024, 17,057 in FY2025, 7,023 in 9M 2026), and the matching outflow sits in investing cash flow. EBIT, the incremental margin in step 7 and trailing EPS behind the 15.7 multiple all depend on capitalisation. The Q3 margin includes vacation timing and 1.6 MSEK of one-off income. The record credits 'cost control' for the improvement, while the December reorganisation is described as 'not driven by cost reduction'. That tension is not flagged. [UPSALE-YE2025, UPSALE-Q3-2026 p8]
- INFERENCE: Net cash and prepaid income: cash was KSEK 36,965 at year-end and KSEK 36,371 at Q3 despite operating cash flow of KSEK 23,681, because dividends and capitalised spending absorbed it. Accrued expenses and prepaid income of KSEK 61,345 sit above cash. The valuation still adds 2.16 SEK per share of net cash to every scenario, treating all cash as free, while the pack does not say how much is owed to customers. The cash monitoring check is set at exactly KSEK 36,371, so any decline trips it, even though Q4 2025 cash rose by KSEK 16,470. [UPSALE-Q3-2026 p8]
- INFERENCE: Exit basis: the scenario exit P/E is applied to next-year EPS, but the record compares the 12, 18 and 26 exits with the current trailing P/E of 15.7 to describe bear as below today and base as a re-rating. Trailing and next-year multiples are different bases, and the pack prints no current next-year P/E. All three exits sit below the own-history lower quartile of 27.1, so the scenario set never tests the historical range the record itself cites. [BORSDATA-PRICE, BORSDATA-REPORTS]
- UNKNOWN: Unverifiable anchors: the 25.4 price, the P/E history (median 35.6, quartiles 27.1 and 41.9, trailing median 26.0, current trailing 15.7) and the Borsdata sources have no saved document in the input (extract null). The full-run source is the model's own earlier run. The central relative-value anchor cannot be checked from the pack. [BORSDATA-PRICE, BORSDATA-REPORTS, FULL-RUN-2026-12-07b]
- FACT: Macro flag error: it says 'No tax amounts are printed in the pack', yet income tax is printed (KSEK -6,753 for 9M 2026, KSEK -6,149 for FY2025). Only the Aira-specific tax exposure is absent. Step 4 also says reported figures 'reconcile internally', but dividend paid is KSEK -17,229 in the cash flow statement and KSEK -23,144 in the equity statement, with no explanation. [UPSALE-Q3-2026, UPSALE-YE2025 p7]

- Weakest assumption: Exit P/E of 12, 18 and 26 applied to next-year EPS, with the base case of 18 presented as a re-rating from the current trailing multiple of 15.7. The exit basis is next-year EPS, but the comparison is with a trailing multiple, and the pack prints no current next-year P/E. Every exit value is below the own-history lower quartile of 27.1, so the scenario set never tests the historical range. The record says the exit multiple is likely among the most sensitive inputs but prints no sensitivity for it, and it drives much of the spread between scenarios. How to test it: Print the current price over next-year EPS on the same definition as the history. Print weighted value at exits on the own-history quartiles and median (27.1, 35.6). Print the exit-multiple sensitivity the record says it expects.
- Scenario probabilities: should change (more bear). The record's own drivers lean slower: ARR up 4.7% over twelve months, 0.6 MSEK added in Q3, FY2024 ARR growth of 1.0%, Q3 subscription share of 92.4% against 95.9%, and the FY2025 dividend cut to 0.75 from 1.50. Bull needs exit net sales of 222.6 MSEK, far above printed ARR of 154.6 MSEK, and rests on company claims the Q3 pack qualifies; it also carries the highest cumulative dividends (1.74) although the CEO puts growth ahead of dividends. Base's 'modest' sales path of 184.8 is well above the FY2025 consolidated base. Bear is mild on sales, since 158.2 MSEK sits above that base, but harsh on the exit multiple of 12, so its weight is not clearly right either. Re-weight once sales are rebased ex-Aira.

What would end the thesis:

- Year-end report 2026 shows ARR at period end below the Q3 2026 level of 154,593 KSEK, meaning the recurring base shrinks rather than holds. Where to see it: Record monitoring_checks (ARR at period end) and UPSALE-Q3-2026 p11.
- Aira's net sales and EBIT in the 2025 comparatives or in 2026 up to 21 May show that the ex-Aira business is materially smaller than the consolidated FY2025 base used by the scenario sales inputs. Where to see it: Q2-2026 interim report and group note on the Aira distribution, not in the pack (record unknowns); UPSALE-Q3-2026 p4.
- Operating income in Q4 2026 falls below 7,399 KSEK, the Oct-Dec 2025 level, with the margin gain attributed to one-off or timing items rather than recurring growth. Where to see it: UPSALE-YE2025 p8 (Oct-Dec 2025 column) and record monitoring_checks; year-end report 2026 due 17 February 2027.
- Cash falls below KSEK 36,371 while accrued expenses and prepaid income keep falling, or customer cash is disclosed as restricted, making the net cash added to value unavailable. Where to see it: UPSALE-Q3-2026 p8 and p10; annual report 2026 cash and liquidity note (not in pack).

## Monitoring (Step 12)

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Net sales growth against ARR growth | Reported net sales growth of 11.5% for nine months | ARR growth of 4.7% over twelve months | open |
| Churn language against ARR additions | Churn rates have continued to decline | ARR increased by MSEK 0.6 during the quarter | open |
| Q3 margin language against run rate | Highest margin ever in a quarter | Margins in Q3 are higher than what should be expected for other quarters | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| ARR at period end | `arr` | >= 154593 thousands SEK | - | quarter | open |  |
| Operating income in the quarter | `operating_income` | >= 7399 thousands SEK | - | quarter | open |  |
| Cash and cash equivalents | `cash` | >= 36371 thousands SEK | - | quarter | open |  |

Triggers:

- report, 2027-02-17
- rerun, 2027-02-17
- price_below, SEK 29.70

## Decision for the owner

The price of SEK 25.40 on 2026-12-04 is at or below the decision price of SEK 29.70. Read the red team's challenges, then decide what further checks Upsales needs.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Upsales, close 2026-12-04
- FULL-RUN-2026-12-07b (other): Upsales full run (claude-haiku-5-5, full-run-v2), 2026-12-07
- BORSDATA-REPORTS (borsdata_api): Börsdata fiscal years, Upsales, after corrections
- UPSALE-YE2025 (company_pdf): Upsales Technology AB (publ) Year-end report Q4 2025 <https://storage.mfn.se/1f08b83d-e487-412e-a32d-f289b1d653f7/year-end-report-q4-2025.pdf>
- UPSALE-Q3-2026 (company_pdf): Upsales Technology AB (publ) Interim report Q3 2026 <https://storage.mfn.se/3f7727f4-d7f7-484a-8f17-fdccb8adc90f/interim-report-q3-2026.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
