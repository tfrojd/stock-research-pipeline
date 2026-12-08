# Boliden (BOL)

Record `BOL-2026-12-07` (schema 0.6.0). Analysis date 2026-12-07, data cutoff 2026-12-07.
Price used: SEK 499.70 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `beef20d0dd`, workbook `companies/BOL/runs/2026-12-07b/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | Trailing EPS is 50.25 for the 12 months to Sep 2026, against 33.39 for FY2025, lifted by metal prices that rose sharply year on year. The company input puts the current trailing multiple in the lower part of its own trailing history, so there is a reason to test whether the price is wrong: it may price peak earnings correctly or may understate durability. Testing continues in Steps 2 to 9. (BOL-Q3-2026 p16, BOL-YE2025 p17, BOL-Q3-2026 p6) |
| 2 | conditional | Metal prices and terms drive most of the swings. The nine-month analysis of change shows metal prices at 9,403 against volumes at 654 and costs at -2,508 (SEK m). Note 6 shows copper alone at 1,900 SEK m for a 10% move in the copper price. Volumes move on events such as the Garpenberg seismic halt. The Nexa closing lies outside the printed figures, so value partly rests on an outcome that cannot yet be assessed from the reports. (BOL-Q3-2026 p12, BOL-Q3-2026 p24, BOL-Q3-2026 p9) |
| 3 | conditional | Return on capital employed is 19.1 for the 12 months to Sep 2026 against 14.3 for FY2025, so returns are strong in this cycle. Gold and silver are about one third of gross profit according to the CEO, so part of the business is a precious-metals business. Boliden is a price taker: spot treatment charges reached record low levels at USD -297/tonne by quarter end, which squeezes smelter margins. Returns can last through a cycle but depend on it. (BOL-Q3-2026 p1, BOL-YE2025 p2, BOL-Q3-2026 p6) |
| 4 | conditional | Management has cut guidance where facts changed: the Aitik copper grade is now 0.16% against 0.18% before, milled volume is 42 Mtonnes against 41, sustaining capex is SEK 7 billion against 6.5 billion, and the maintenance impact is SEK -500 m. The Odda ramp is described as slower than expected and Tara refurbishment needs were higher than expected. The SEK 700 m Garpenberg write-down is labelled one-off. Headline measures exclude revaluation of process inventory and items affecting comparability, so reported and adjusted figures should be read side by side. (BOL-Q3-2026 p3, BOL-Q3-2026 p2, BOL-Q3-2026 p9, BOL-Q3-2026 p12) |
| 5 | conditional | Net debt is printed at 18,335 SEK m at 30 Sep 2026, up from 15,205 at FY2025. Net debt to equity is 21% and a net reclamation liability of 6,190 SEK m sits outside ordinary net debt. Average loan maturity is 2.5 years and the average interest rate is 4.0%. Nexa adds a controlling stake, a cash tender and a share issue whose financing is not yet printed. No printed event would permanently destroy the equity, but leverage, rates and the metal cycle need watching. (BOL-Q3-2026 p5, BOL-Q3-2026 p1, BOL-YE2025 p1, BOL-Q3-2026 p3) |
| 6 | pass | Five inputs per scenario: sales growth from FY2025 revenues printed at 93,509 SEK m, EBIT margin, net financial cost, exit P/E on the next-year series, and dividend growth from the printed FY2025 dividend of 11.00. Bear assumes metal prices and treatment charges turn against the company; base keeps the current run-rate with modest growth; bull takes peak-type margins. Nexa, Laver and the tender offer are excluded from all three (ASSUMPTION). (BOL-YE2025 p17, BOL-Q3-2026 p6, BOL-Q3-2026 p3) |
| 7 | pass | The model computes incremental margin, delta, gamma, vega, theta and rho for the drivers. Note 6 prints copper at 1,900 SEK m for a 10% metal price move and USD/SEK at 3,100 SEK m for a 10% move in the dollar, so metal prices and currency together carry most of the value spread. The bear case, with its higher exit multiple on weaker earnings, is where the multiple matters most. The incremental margin of 0.2 is an assumption, because the printed nine-month analysis shows metal prices, not volumes, as the main earnings driver. (BOL-Q3-2026 p24, BOL-Q3-2026 p12) |
| 8 | conditional | Cash generation lags profit. Nine-month cash flow from operations is 12,059 SEK m after working capital of -3,069 and tax paid of -2,624, against profit after financial items of 12,637. Free cash flow is 680 after PP&E investments of -10,999. Profit includes revaluation of process inventory of 1,659 for nine months and 2,499 for FY2025, which the dividend policy also counts. A one-off write-down of 700 SEK m is adjusted out. A life-of-mine change for Somincor and Zinkgruvan lowered depreciation, and the reclamation liability rose to 6,190 from 5,388. (BOL-Q3-2026 p20, BOL-Q3-2026 p12, BOL-YE2025 p12, BOL-Q3-2026 p8, BOL-Q3-2026 p5) |
| 9 | stop (valuation) | Weighted value SEK 364.59 and decision price SEK 310.00 after a 15% margin, against SEK 499.70. |
| 10 | pass | Red team complete (separate call, fresh context): Against the business: earnings are metal-price driven. The nine-month analysis puts metal prices at 9,403 against volumes at 654 (BOL-Q3-2026 p12). Trailing EPS of 50.25 includes 3,396 of revaluation of process inventory over 12 months, which the cash flow statement deducts as non-cash (p20). Cash lags profit: nine-month free cash flow is 680 against net profit of 9,925, PP&E investment is 10,999, net debt rose from 15,205 to 18,335, and a dividend of 3,123 was paid in the nine months alongside loans raised of 1,996. Operations are weaker than the headline: Aitik's grade guidance was cut, Garpenberg output in Q3 was about a third of Q3 2025, Odda is slower than planned, and the October fatality occurred at the tailings facility (p14). Reclamation liability of 6,190 sits outside net debt and rose. Against the base: its rationale assumes metal prices stay broadly where they are, yet base exit EPS of 44.56 is below trailing 50.25, while base sales of 118,053 are above trailing revenue of 112,128. The base therefore embeds an earnings decline its rationale does not describe, and its 15% margin has no printed history. Nexa's share issue and cash tender sit outside every scenario. |
| 12 | pass | Checks and triggers are listed under monitoring. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 20.92 | pe 11x | 223.28 |
| base | 45% | 44.56 | pe 10x | 417.46 |
| bull | 20% | 62.01 | pe 8.5x | 492.93 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 93509 | 118053 | 131995.6000 |
| EBIT margin, exit year (decimal) | 0.1000 | 0.1500 | 0.1800 |
| Net financial cost, exit year (millions) | 1870.1800 | 1770.7900 | 1583.9500 |
| Cumulative dividends per share to exit (per share) | 20.3800 | 23.6800 | 27.2000 |

## Valuation

- Weighted value: SEK 364.59
- Net cash included in that value: SEK 0.00 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 310 (rounded to 1)
- The price used (SEK 499.70) is above the decision price.
- Margin of safety rationale: Flat 15%, the default in config/valuation.yaml.
  - uncertainty: Metal prices dominate the spread; Nexa's closing, its financing and the share issue sit outside every printed figure.
  - irreversibility: A completed Nexa acquisition and share issue cannot be undone; mine development and capex commitments are long-lived. One printed event does not by itself threaten the equity.
  - information asymmetry: Public reports are the same for every reader, but Nexa accounts, the tender terms and the number of shares to be issued are not yet printed; 2027 guidance is due in December 2026.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.42 | x | Operating leverage: incremental margin 20.0% / current EBIT margin 14.1% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.33 | x | Operating leverage at the base exit-year margin: incremental margin 20.0% / 15.0% |
| gamma | net_sales | 1.49 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.37 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.48% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.52% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 7.41% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 7.59% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 358.66 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 364.59) |
| rho | required_return | -1.86% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Nexa Resources acquisition: FDI approval received, extraordinary general meeting and closing pending (regulatory): Excluded from all three scenarios because Nexa's figures are not in the pages; treated as a binary to monitor, with closing expected in the first quarter of 2027.
- Laver mining concession: judicial review applied for at the Supreme Administrative Court (legal): Not in any scenario; Laver investment decision expected around 2030, so it carries no weight in the base value.
- Nautanen mining concession: judicial review applied for by the local Sami district (legal): Not modelled; monitored for any change in permitted volumes.
- Copper, zinc, gold and silver prices (commodity): Modelled through sales growth and EBIT margin across the three scenarios; not forced into the base case, and the bear case carries a reversal.
- Finnish mining and electricity tax increase at Kevitsa (regulatory): Treated as a cost inside the margin, since the company estimates EUR 20-30 m a year from 2026; not a separate scenario.

## Key facts and claims

- cash, 2026-09-30: 5810 SEK millions [BOL-Q3-2026 p18]
- interest_bearing_debt_credit_noncurrent, 2026-09-30: 20098 SEK millions [BOL-Q3-2026 p18]
- interest_bearing_debt_other_noncurrent, 2026-09-30: 133 SEK millions [BOL-Q3-2026 p18]
- interest_bearing_debt_credit_current, 2026-09-30: 3223 SEK millions [BOL-Q3-2026 p18]
- interest_bearing_debt_other_current, 2026-09-30: 122 SEK millions [BOL-Q3-2026 p18]
- shares, 2026-09-30: 283962452 units [BOL-Q3-2026 p16]
- dividend_per_share, FY2025: 11 SEK units [BOL-YE2025 p17]
- net_debt, 2026-09-30: 18335 SEK millions [BOL-Q3-2026 p25]
- net_debt, 2025-12-31: 15205 SEK millions [BOL-YE2025 p1]
- earnings_per_share, 9M-2026: 34.94 SEK units [BOL-Q3-2026 p16]
- earnings_per_share, R12-Q3-2026: 50.25 SEK units [BOL-Q3-2026 p16]
- earnings_per_share, FY2025: 33.39 SEK units [BOL-YE2025 p17]
- revenues, 9M-2026: 83997 SEK millions [BOL-Q3-2026 p16]
- revenues, R12-Q3-2026: 112128 SEK millions [BOL-Q3-2026 p16]
- revenues, FY2025: 93509 SEK millions [BOL-YE2025 p17]
- operating_income, 9M-2026: 13857 SEK millions [BOL-Q3-2026 p16]
- operating_income, FY2025: 13192 SEK millions [BOL-YE2025 p17]
- revaluation_of_process_inventory, 9M-2026: 1659 SEK millions [BOL-Q3-2026 p12]
- revaluation_of_process_inventory, FY2025: 2499 SEK millions [BOL-YE2025 p12]
- free_cash_flow, 9M-2026: 680 SEK millions [BOL-Q3-2026 p20]
- free_cash_flow, FY2025: -9250 SEK millions [BOL-YE2025 p21]
- cash_flow_from_operations, 9M-2026: 12059 SEK millions [BOL-Q3-2026 p20]
- change_in_working_capital, 9M-2026: -3069 SEK millions [BOL-Q3-2026 p20]
- investments_ppe, 9M-2026: -10999 SEK millions [BOL-Q3-2026 p20]
- net_reclamation_liability, 2026-09-30: 6190 SEK millions [BOL-Q3-2026 p25]
- garpenberg_one_off_write_down, 9M-2026: 700 SEK millions [BOL-Q3-2026 p12]
- capex_guidance_2026, FY2026: 15.50 SEK billions [BOL-Q3-2026 p3]
- average_interest_rate, Q3-2026: 4 units [BOL-Q3-2026 p5]
- return_on_capital_employed, R12-Q3-2026: 19.10 units [BOL-Q3-2026 p1]
- net_financial_items, 9M-2026: -1221 SEK millions [BOL-Q3-2026 p12]
- acquisition_somincor_zinkgruvan, FY2025: 14391 SEK millions [BOL-YE2025 p12]
- FACT: The price is SEK 499.7 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: At 30 Sep 2026 cash and cash equivalents were 5,810 SEK m; liabilities to credit institutions were 20,098 non-current and 3,223 current; other interest-bearing liabilities were 133 non-current and 122 current; printed net debt was 18,335. (BOL-Q3-2026 p18, BOL-Q3-2026 p25) [BOL-Q3-2026 p18]
- FACT: Printed net debt was 15,205 at 31 Dec 2025. Net reclamation liability was 6,190 at 30 Sep 2026 against 5,388 a year earlier, and it sits outside ordinary net debt. (BOL-YE2025 p1, BOL-Q3-2026 p5) [BOL-YE2025, BOL-Q3-2026 p1]
- FACT: Boliden agreed to acquire 64.68% of Nexa Resources from Votorantim. Votorantim receives 0.250x newly issued Boliden shares per Nexa share and becomes about 7.0% owner of Boliden. Closing is expected in the first quarter of 2027, subject to an extraordinary general meeting and regulatory approvals; the Swedish FDI approval for Votorantim's acquisition of Boliden shares was received on October 27, 2026. (BOL-Q3-2026 p3, BOL-Q3-2026 p1) [BOL-Q3-2026 p3]
- FACT: Boliden has agreed with Nexa to launch a voluntary tender offer for cash for any Nexa shares not acquired through the share transaction, after closing. The cash amount is not printed. [BOL-Q3-2026 p3]
- INFERENCE: None of the printed figures in this record includes Nexa. Its revenue, debt and cash are not in the pages, so the standalone figures cannot show what the Nexa closing adds or costs. (BOL-Q3-2026 p3, BOL-Q3-2026 p1) [BOL-Q3-2026 p3]
- FACT: Earnings per share were 34.94 for the nine months to Sep 2026, 50.25 for the 12 months to Sep 2026, and 33.39 for FY2025. (BOL-Q3-2026 p16, BOL-YE2025 p17) [BOL-Q3-2026, BOL-YE2025 p16]
- FACT: Return on capital employed was 19.1 for the 12 months to Sep 2026 against 14.3 for FY2025; return on equity was 18.1 against 13.4. [BOL-Q3-2026 p1]
- FACT: 2026 guidance now gives an Aitik copper grade of 0.16% (previous 0.18%), Aitik milled volume of 42 Mtonnes (previous 41), mine sustaining capex of SEK 7 billion (previous 6.5 billion), and a planned maintenance impact in Smelters of SEK -500 m. [BOL-Q3-2026 p3]
- FACT: The Odda ramp-up is described as slower than expected. Garpenberg production was halted by a seismic event from mid-March until the end of April, and the nine-month result includes a one-off SEK 700 m asset write-down for that event. (BOL-Q3-2026 p2, BOL-Q3-2026 p9, BOL-Q3-2026 p12) [BOL-Q3-2026 p2]
- FACT: Nine-month analysis of change in operating profit excluding revaluation of process inventory (SEK m): volumes 654, metal prices 9,403, costs -2,508, depreciation -472, items affecting comparability -639. [BOL-Q3-2026 p12]
- FACT: Revaluation of process inventory was 1,659 in the nine months to Sep 2026, 3,396 for the 12 months to Sep 2026, and 2,499 for FY2025, which the report calls a record high. (BOL-YE2025 p5, BOL-Q3-2026 p12, BOL-Q3-2026 p20) [BOL-YE2025, BOL-Q3-2026 p5]
- FACT: The dividend policy states that the ordinary dividend shall correspond to one third of net profit for the year, and net profit includes the revaluation of process inventory. The proposed FY2025 dividend was 11.00 per share; the 2024 dividend was cancelled to reduce the share issue. (BOL-YE2025 p5, BOL-YE2025 p17) [BOL-YE2025 p5]
- FACT: Nine months to Sep 2026: cash flow from operating activities 12,059 after changes in working capital of -3,069 and tax paid of -2,624; free cash flow 680 after investments in property, plant and equipment of -10,999. [BOL-Q3-2026 p20]
- FACT: The government rejected appeals against the Laver mining concession in August 2026, but a non-governmental organisation has applied for judicial review at the Supreme Administrative Court. The investment decision for Laver is expected around 2030. (BOL-Q3-2026 p14, BOL-Q3-2026 p42) [BOL-Q3-2026 p14]
- FACT: The Nautanen mining concession was upheld by the government in May 2026, and the local Sami district has applied for judicial review at the Supreme Administrative Court. [BOL-Q3-2026 p14]
- FACT: An employee was found deceased at the Boliden Area on October 8, 2026. The cause has not been determined, and a workplace accident cannot be ruled out. [BOL-Q3-2026 p14]
- FACT: New Finnish mining and energy-related taxes are estimated to add EUR 20-30 m a year in costs at Kevitsa from 2026. (BOL-YE2025 p3, BOL-YE2025 p15) [BOL-YE2025 p3]
- FACT: The expanded Garpenberg permit allowing up to 4.5 Mton a year has been appealed by the Swedish Agency for Marine and Water Management and one individual; the company may increase production while the appeal is ongoing. (BOL-YE2025 p15, BOL-YE2025 p3) [BOL-YE2025 p15]
- FACT: Depreciation decreased in Q3 2026 as a result of increased life-of-mine plans for Somincor and Zinkgruvan, which the report says is in line with the 2025 Reserves and Resources statement. [BOL-Q3-2026 p8]
- ASSUMPTION: Incremental margin is set at 0.2 for the model. This is not a printed figure; it reflects the nine-month analysis in which metal prices, not volumes, are the main earnings driver. [BOL-Q3-2026 p12]
- INFERENCE: Net cash from the 2026-09-30 balance sheet is SEK -17,766.0 million. Net debt is not subtracted, because its interest is in EPS. [BOL-Q3-2026]
- FACT: Cash committed to acquisitions, not deducted in the model: Boliden has agreed with Nexa to launch a voluntary tender offer for cash for any Nexa shares not acquired through the share transaction, after closing. The cash amount is not printed. [BOL-Q3-2026 p3]
- INFERENCE: Own P/E history on the next four quarters' EPS, 52 month-ends from 2021-09 to 2025-12: median 10.1, middle half 8.2 to 11.3. The current trailing P/E is 9.9. [BORSDATA-PRICE, BORSDATA-REPORTS]
- ASSUMPTION: Scenario growth, margins, multiples, dividends and probabilities are the model's estimates. [FULL-RUN-2026-12-07b]

## Unknowns

- Nexa Resources' own revenue, operating profit, debt and cash, which determine what the closing adds or costs. How to find out: Nexa Resources annual and quarterly reports; Boliden extraordinary general meeting documents and closing announcement.
- Number of new Boliden shares to be issued to Votorantim and the resulting share count after closing. How to find out: Boliden extraordinary general meeting notice (November 2026) and closing announcement.
- Cash amount of the voluntary tender offer for Nexa shares not acquired. How to find out: Boliden tender offer document after closing; Q1 2027 report.
- Reconciliation of printed net debt (18,335) to cash less interest-bearing borrowings; pensions and interest-bearing receivables are not itemised in the pages. How to find out: Net debt definition and note in the Annual and Sustainability Report 2026.
- Whether the other interest-bearing liabilities (133 non-current, 122 current) include lease liabilities, which would be excluded from net cash. How to find out: Lease note in the Annual and Sustainability Report 2025 or 2026.
- Customer or restricted cash: no such line is printed in the pages, so the customer_cash input is unknown. How to find out: Cash and cash equivalents note in the Annual and Sustainability Report 2026.
- Dividend for FY2026: no figure is printed; the policy is one third of net profit. How to find out: Q4 2026 interim report on February 3, 2027 and the AGM notice for April 28, 2027.
- 2027 guidance: the full-year 2027 guidance has not yet been published at the date of this record. How to find out: Boliden 2027 guidance release on December 8, 2026.
- Current status of the Garpenberg environmental permit appeal after the Q4 2025 report. How to find out: Land and Environment Court decisions; Boliden interim reports from Q1 2027 onward.
- Cause of the October 2026 death at the Boliden Area and any operational effect on the tailings facility or concentrator. How to find out: Boliden interim report updates; internal and external investigation outcome.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-haiku-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Against the business: earnings are metal-price driven. The nine-month analysis puts metal prices at 9,403 against volumes at 654 (BOL-Q3-2026 p12). Trailing EPS of 50.25 includes 3,396 of revaluation of process inventory over 12 months, which the cash flow statement deducts as non-cash (p20). Cash lags profit: nine-month free cash flow is 680 against net profit of 9,925, PP&E investment is 10,999, net debt rose from 15,205 to 18,335, and a dividend of 3,123 was paid in the nine months alongside loans raised of 1,996. Operations are weaker than the headline: Aitik's grade guidance was cut, Garpenberg output in Q3 was about a third of Q3 2025, Odda is slower than planned, and the October fatality occurred at the tailings facility (p14). Reclamation liability of 6,190 sits outside net debt and rose. Against the base: its rationale assumes metal prices stay broadly where they are, yet base exit EPS of 44.56 is below trailing 50.25, while base sales of 118,053 are above trailing revenue of 112,128. The base therefore embeds an earnings decline its rationale does not describe, and its 15% margin has no printed history. Nexa's share issue and cash tender sit outside every scenario.

Challenges:

- FACT: The Garpenberg qualitative check is already triggered by printed text. Its 'contradicts' condition ('significantly lower than the third quarter of 2025') matches this page: Garpenberg milled volume was significantly lower than Q3 2025, and zinc and silver output was only about a third of that level. The check is still 'open', and the base driver 'Garpenberg ramp on plan' cites p1 only. The year-end report also prints a 2027 Garpenberg milled volume of 2.3 Mtonnes in the Q3 report (p3) against 3.7 Mtonnes for 2026 in the year-end report (BOL-YE2025 p3). The record does not mention this gap. [BOL-Q3-2026, BOL-YE2025 p9]
- FACT: Step 4 says headline measures exclude items affecting comparability, and Step 8 says the SEK 700 m write-down is 'adjusted out'. Page 12 supports neither. The 12,198 operating profit excluding revaluation is reported without adjustment; items affecting comparability of -639 sit inside its analysis of change, and the company prints an ICA-adjusted comparison separately. Reported EPS of 50.25 therefore carries the write-down. The record's own adjustment basis is wrong, and the reader cannot tell which earnings base the P/E uses. [BOL-Q3-2026 p12]
- INFERENCE: Trailing EPS of 50.25 and the trailing P/E of 9.9 include revaluation of process inventory of 3,396 over 12 months, a gain that the cash flow statement reverses (p20). The dividend policy pays one third of net profit including that gain (BOL-YE2025 p5). Step 1 reads the trailing multiple as low against its own history, but that history is not adjusted for how much of each year's earnings is revaluation. The low multiple may be pricing earnings that cash does not yet confirm. [BOL-Q3-2026, BOL-YE2025 p20]
- INFERENCE: The valuation uses EPS and a P/E exit only. Nine-month free cash flow is 680 against net profit of 9,925 (p16); PP&E investment is 10,999; 2026 capex guidance is 15.5 billion (p3); inventories rose to 31,383 at 30 Sep 2026 from 24,078 at 31 Dec 2025 (p18). A dividend payment of 3,123 and loans raised of 1,996 appear in the nine-month cash flow (p20). The base cumulative dividend of 23.68 is a model estimate (ASSUMPTION) and is not checked against cash. The method cannot show whether earnings turn into cash. [BOL-Q3-2026 p20]
- FACT: The bear leans on negative spot treatment charges and a slow Odda ramp, but both are weakly printed. Nine-month TC/RC terms were -240 SEK m against a metal price effect of 9,403 (p12). Note 6 prints a 10% copper TC move at 10 SEK m, and that sensitivity excludes hedging and process inventory revaluation (p24). Benchmark Chinese contracts stayed at zero TC/RC (p6). Page 2 says the Odda roaster's availability 'increased significantly' and the ramp 'is now gathering pace', which the bear omits. The nine-month currency effect of -1,535 (p12) is absent from the bear drivers. [BOL-Q3-2026 p24]
- INFERENCE: The bear may be harsher than the record's own printed history. Bear exit EPS of 20.9 is below printed full-year EPS for both 2024 (36.65) and 2025 (33.39) (BOL-YE2025 p1, p17). Bear EBIT margin of 10% is below the 14.1% current margin in the sensitivities, which the record does not tie to any period. Bear net financial cost of 1,870 compares with FY2025 net financial items of -1,291 (BOL-YE2025 p12). The phrase 'near the weak end of the history' cites no printed margin history, so that history is UNKNOWN. With a 0.35 weight, the bear's severity matters as much as its probability. [BOL-YE2025, BOL-Q3-2026]
- FACT: The record treats the extraordinary general meeting as pending, but the Q3 report says it is to be held on November 23, 2026, before the analysis date of 2026-12-07 (BOL-Q3-2026 p3). Its outcome is not in the input and is UNKNOWN. The share count of 283,962,452 (p16) is pre-issue. Votorantim's roughly 7.0% stake from new shares is not in any scenario, and Nexa's earnings, debt and cash are in neither EPS nor value. The 2027 guidance release on December 8, 2026 falls one day after the analysis date, and the record's triggers list only February 3, 2027 with no rerun before it. [BOL-Q3-2026 p3]
- ASSUMPTION: The exit multiples (range 8.2 to 11.3, median 10.1) come from a P/E history whose sources, BORSDATA-PRICE and BORSDATA-REPORTS, have no saved extract, so they cannot be checked from the input (UNKNOWN). The Step 1 gate calls the series 'trailing history', but the claim describes next-four-quarter EPS, and the record compares that with the trailing 9.9. The inverse rule (bear 11 on trough EPS, bull 8.5 on peak EPS) is asserted; no page tests whether Boliden's multiple moves inversely with earnings. No metal price path appears in the input (UNKNOWN), so scenario margins cannot be traced to any price assumption. [BORSDATA-PRICE, BORSDATA-REPORTS]

- Weakest assumption: The base EBIT margin of 15% is a mid-cycle level from the company's own history, and the 10% bear and 18% bull margins span its weak and strong ends. No margin history is printed in any cited page. The only margin figures are the 14.1% current margin in the sensitivities and the printed results. Margin is the record's largest sensitivity among the operating drivers. Base exit EPS of 44.56 sits below trailing 50.25 under a rationale that says prices stay where they are, so the margin carries the gap, and the record does not explain it. How to test it: Pull reported and ex-revaluation operating margins for each full year from the annual reports (BORSDATA-REPORTS extract is absent). Name the period behind the 14.1% sensitivity input. Rerun the base with margin at trailing ex-revaluation and reported levels, and check where 15% falls between them.
- Scenario probabilities: should change (more spread). The base carries the largest weight (0.45) on a premise that prices stay where they are, yet its exit EPS is below trailing and its margin has no printed history. The risks list metal price reversal from a high base, so probability mass should move toward the tails, not the middle. The bear's magnitude is harsher than printed full-year EPS, and its drivers are partly contradicted by the pages on Odda and treatment charges. Shift weight outward and check both tails; do not add to the base.

What would end the thesis:

- The 2027 guidance release (December 8, 2026) or the Q4 report (February 3, 2027) puts 2027 Garpenberg milled volume above the 2.3 Mtonnes printed in Q3 2026, with Garpenberg output back toward its Q3 2025 level. The base volume path would then be too low. Where to see it: BOL-Q3-2026 p3 (2027 Garpenberg line) and p9; Boliden 2027 guidance release; Q4 2026 interim report.
- Full-year 2026 free cash flow is reported above the 12-month level of 3,369 SEK m, with net debt at or below 18,335 before any Nexa financing. That would show cash catching up with profit and weaken the cash-conversion critique. Where to see it: BOL-Q3-2026 p1 and p20; Q4 2026 interim report on 2027-02-03.
- The EGM result or closing announcement shows a Nexa share issue or cash tender that differs from the printed 64.68% stake and about 7.0% Votorantim stake, or closing slips past Q1 2027. Where to see it: BOL-Q3-2026 p3; Boliden EGM notice and closing announcement; Q1 2027 interim report.
- Two consecutive reports show 12-month EPS above 50.25 while revaluation of process inventory falls, meaning earnings are cash-supported and above the base path. That would challenge the base margin and the stop conclusion. Where to see it: BOL-Q3-2026 p16 and p20; BOL-YE2025 p17; subsequent interim reports.

## Monitoring (Step 12)

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Garpenberg output after the seismic halt | Ramp-up according to plan in Garpenberg | significantly lower than the third quarter of 2025 | open |
| Aitik 2026 guidance | Unchanged 2026 guidance | Lowered grade guidance, but increased milled volume | open |
| Odda roaster ramp | availability of the new roaster at Odda increased significantly | while slower than expected, is now gathering pace | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Earnings per share, 12 months to Sep 2026 | `earnings_per_share` | >= 50.25 SEK | - | r12 | open |  |
| Net debt at quarter end | `net_debt` | <= 18335 SEK m | - | quarter | open |  |
| Free cash flow, 12 months to Sep 2026 | `free_cash_flow` | >= 3369 SEK m | - | r12 | open |  |

Triggers:

- report, 2027-02-03
- rerun, 2027-02-03
- price_below, SEK 310

## Decision for the owner

Step 9 stopped: decision price SEK 310.00 against SEK 499.70 on 2026-12-04. Decide whether Boliden goes on the watchlist with a price trigger and a rerun after the report on 2027-02-03.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Boliden, close 2026-12-04
- FULL-RUN-2026-12-07b (other): Boliden full run (claude-haiku-5-5, full-run-v2), 2026-12-07
- BORSDATA-REPORTS (borsdata_api): Börsdata fiscal years, Boliden, after corrections
- BOL-YE2025 (company_pdf): Boliden AB Q4 interim report and year-end report 2025 <https://mb.cision.com/Main/997/4301506/3912589.pdf>
- BOL-Q3-2026 (company_pdf): Boliden AB Interim report Q3 2026 <https://mb.cision.com/Main/997/4417242/4345878.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
