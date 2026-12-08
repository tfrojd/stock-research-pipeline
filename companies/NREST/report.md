# Nordrest (NREST)

Record `NREST-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 270 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/NREST/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | The price date is 2026-12-04 and the current trailing multiple in the company input sits below the 20-month trailing 25th percentile, so the price implies that trailing earnings stay intact while sales growth slows. FY2025 EPS and H1-2026 EPS are the earnings base in the record; the Q3 2026 report is missing, so the price is compared with data to Q2 2026 only. (NREST-YE2025 p2, NREST-Q2-2026 p2) (Written 2026-12-07, at SEK 270.0 and a 6% required return.) |
| 2 | conditional | Value drivers are defence order timing (MRE and NSPA deliveries vary between quarters), public-customer wins and losses, and the mix shift toward higher-margin customer groups. Organic growth was 11,8% in Q2 2026 against 26,7% a year earlier, and EBIT margin was 8,9% in H1 2026 against 9,1%, so operating leverage is moderate and volume-led. Defence was 1 157 953 TSEK of FY2025 sales. (NREST-YE2025 p3, NREST-YE2025 p5, NREST-Q2-2026 p2, NREST-Q2-2026 p3, NREST-YE2025 p2) |
| 3 | conditional | Contract-based foodservice on natural guest flows, where Nordrest is the sole supplier at some sites and price adjustments pass on cost increases. Printed return on capital employed of 79,3% and return on equity of 99,6% for FY2025 are high, but they sit on a modest equity base after distributions and acquisitions, so durability depends on contract renewals and is not yet proven. (NREST-YE2025 p4, NREST-YE2025 p7, NREST-YE2025 p2) |
| 4 | conditional | Management is open about order timing and restates comparatives when accounting changes: an accounting change moved minority-transaction effects and some financial costs out of profit from Q1 2024, and other operating income was moved into net sales from Q2 2026. A real-estate subsidiary bought from a company controlled by the CEO was approved on market terms at an extraordinary meeting on 19 December 2025. Interim reports are not reviewed by the auditor, and financial goals are referred to without figures. (NREST-YE2025 p3, NREST-YE2025 p7, NREST-Q2-2026 p2, NREST-YE2025 p6, NREST-Q2-2026 p3) |
| 5 | conditional | The balance sheet is net cash at 2026-06-30: cash of 181 013 TSEK against interest-bearing debt of 71 043 TSEK, and an equity ratio of 35,3%. Defence is the largest customer group and public-sector sites can be lost, so concentration is real, but no single event in the record is shown to destroy the equity. Irreversible items are the Orifo payments after 2027 and the conditional Albisabores acquisition; non-controlling interests carry 115 580 TSEK of equity. (NREST-Q2-2026 p9, NREST-Q2-2026 p15, NREST-Q2-2026 p2, NREST-Q2-2026 p3, NREST-Q2-2026 p13, NREST-YE2025 p2) |
| 6 | pass | Each scenario rests on its own printed drivers: defence order volumes, public-site wins and losses, unit additions and military demand, and margin mix. The sales growth, margin, financial cost and exit multiple inputs are assumptions anchored on printed organic growth, margins and the own next-year P/E history; the pipeline computes the values. (NREST-Q2-2026 p2, NREST-Q2-2026 p3, NREST-YE2025 p3, NREST-Q2-2026 p5, NREST-YE2025 p5) |
| 7 | pass | The incremental margin is an ASSUMPTION. Printed EBIT rose by less than sales in H1 2026 against H1 2025, so added volume adds profit slowly. Raw materials and personnel are the largest cost lines, so a small change in margin moves the per-share result more than the same change in sales growth. The exit multiple matters a great deal because the own next-year history is short. (NREST-YE2025 p8, NREST-Q2-2026 p8) |
| 8 | conditional | FY2025 operating cash flow after working capital was 209 505 TSEK against profit attributable to the parent of 196 076 TSEK, so cash broadly matched profit. The FY2025 working-capital change is printed as -60 758 in the cash-flow statement and -38 789 in the operating cash-flow table of the same report, and rolling operating cash generation fell to 62,2% by June 2026. Contingent-consideration remeasurement and minority transactions go to equity, financial costs of 8,8 and 11,7 MSEK were reclassified, and EBITA adds back 32 842 TSEK of amortisation. (NREST-YE2025 p7, NREST-YE2025 p8, NREST-YE2025 p10, NREST-YE2025 p15, NREST-Q2-2026 p15) |
| 9 | stop (valuation) | Weighted value about SEK 233.2 and decision price SEK 198.0 after a 15% margin, against SEK 270.0. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-07 analysis, with the same growth, margins and probabilities. Its case against: Against the base case, the printed trend slows on each line that drives value. Organic growth fell from 26.7% in Q2 2025 to 11.8% in Q2 2026, and 13.8% for H1 2026 (NREST-Q2-2026 p2). Defence grew 114.1% in Q4 2025, about 91 points of it organic (NREST-YE2025 p3), then 11.0% in Q2 2026. The customer group Sjukhus & Äldreomsorg fell 8.9%, which management ties to a municipal kitchen taken back in-house (NREST-Q2-2026 p3). EBIT margin was 8.9% in H1 2026 against 9.1%, and the Q2 margin of 9.5% equals the prior-year quarter. Rolling operating cash generation fell from 100.2% to 62.2%. The FY2025 EPS base sits on an accounting policy that moves financing effects out of profit, and the year-end report was not reviewed by the auditor. Orifo payments and the conditional Albisabores deal sit outside net cash. The related-party Varberg purchase is stated to be on market terms, but no price is printed. The base exit depends on sales of 3726.4 and a P/E of 12 drawn from a 20-month own series. The weighted value of 253.66 is below the 270 price before the 15% margin is applied. |
| 12 | pass | Checks and triggers are listed under monitoring. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 32% | 12.11 | pe 9x | 121.18 |
| base | 46% | 21.84 | pe 11.5x (capped, was 12x) | 249.19 |
| bull | 22% | 32.92 | pe 11.5x (capped, was 14x) | 362.66 |

Exit multiples are capped at 11.5x, the lower of the current P/E and the median of the company's own history. The cap applied to: base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 2755 | 3726.4000 | 4608.4000 |
| EBIT margin, exit year (decimal) | 0.0800 | 0.1000 | 0.1200 |
| Net financial cost, exit year (millions) | 22.0400 | 14.9100 | 13.8300 |
| Cumulative dividends per share to exit (per share) | 17 | 19.0900 | 19.6400 |

## Valuation

- Weighted value: SEK 233.19
- Net cash included in that value: SEK 8.46 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 198 (rounded to 1)
- The price used (SEK 270) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-07 used 15%.
  - uncertainty: Q3 2026 results are not in the record, defence order flow is lumpy, and the own P/E history covers about 20 months, so the exit multiple rests on a short series.
  - irreversibility: The Orifo option and additional consideration and the conditional Albisabores acquisition are payment commitments that cannot be reversed; losing a large defence contract would also be hard to reverse within the forecast horizon.
  - information asymmetry: Order timing for MRE and NSPA deliveries and the terms of public contracts are known to management before they are printed; contract lengths and renewal terms are not in the reports.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.15 | x | Operating leverage: incremental margin 12.0% / current EBIT margin 10.4% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.20 | x | Operating leverage at the base exit-year margin: incremental margin 12.0% / 10.0% |
| gamma | net_sales | 1.17 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.13 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.25% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.09% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 10.42% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 9.12% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 232.47 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 233.19) |
| rho | required_return | -1.77% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Defence procurement and NSPA-linked orders (political): Not forced into a binary base case; the bear scenario carries lower order volumes and the bull scenario carries continued defence demand.
- Public-sector catering tenders and municipal budgets (regulatory): Loss of a public site is a bear driver; not modelled as a separate event.
- Food, energy and raw-material prices (commodity): The company passes cost increases through price adjustments; the effect sits inside the EBIT margin range of the scenarios.
- Currency exposure to DKK and EUR (other): Not modelled separately; treated as part of the margin range.

## Key facts and claims

- revenues, FY2025: 2545186 SEK thousands [NREST-YE2025 p8]
- net_sales_restated, FY2025: 2575561 SEK thousands [NREST-Q2-2026 p2]
- operating_income, FY2025: 265619 SEK thousands [NREST-YE2025 p8]
- profit_parent_company, FY2025: 196076 SEK thousands [NREST-YE2025 p8]
- earnings_per_share, FY2025: 15.51 SEK units [NREST-YE2025 p2]
- earnings_per_share_diluted, FY2025: 15.22 SEK units [NREST-YE2025 p2]
- ebit_margin_pct, FY2025: 10.40 units [NREST-YE2025 p2]
- revenues, H1-2026: 1429263 SEK thousands [NREST-Q2-2026 p2]
- operating_income, H1-2026: 127883 SEK thousands [NREST-Q2-2026 p8]
- profit_parent_company, H1-2026: 87625 SEK thousands [NREST-Q2-2026 p8]
- earnings_per_share, H1-2026: 6.89 SEK units [NREST-Q2-2026 p2]
- ebit_margin_pct, H1-2026: 8.90 units [NREST-Q2-2026 p2]
- organic_growth_pct, Q2-2026: 11.80 units [NREST-Q2-2026 p2]
- organic_growth_pct, Q2-2025: 26.70 units [NREST-Q2-2026 p2]
- organic_growth_pct, H1-2026: 13.80 units [NREST-Q2-2026 p2]
- equity_ratio_pct, 2026-06-30: 35.30 units [NREST-Q2-2026 p2]
- cash, 2026-06-30: 181013 SEK thousands [NREST-Q2-2026 p9]
- interest_bearing_debt_credit_institutions_noncurrent, 2026-06-30: 50531 SEK thousands [NREST-Q2-2026 p9]
- interest_bearing_debt_credit_institutions_current, 2026-06-30: 11910 SEK thousands [NREST-Q2-2026 p9]
- interest_bearing_debt_other_current, 2026-06-30: 8602 SEK thousands [NREST-Q2-2026 p9]
- shares, 2026-06-30: 12725926 units [NREST-Q2-2026 p2]
- shares_diluted, 2026-06-30: 13005926 units [NREST-Q2-2026 p2]
- dividend_per_share, FY2025: 8.50 SEK units [NREST-YE2025 p1]
- operating_cash_flow, FY2025: 209505 SEK thousands [NREST-YE2025 p10]
- working_capital_change, FY2025: -60758 SEK thousands [NREST-YE2025 p10]
- working_capital_change_r12, FY2025: -38789 SEK thousands [NREST-YE2025 p15]
- operating_cash_flow_h1, H1-2026: 175948 SEK thousands [NREST-Q2-2026 p10]
- operating_cash_generation_pct_r12, R12-Q2-2026: 62.20 units [NREST-Q2-2026 p15]
- financial_costs, FY2025: -9731 SEK thousands [NREST-YE2025 p8]
- financial_income, FY2025: 2590 SEK thousands [NREST-YE2025 p8]
- net_sales_defence, FY2025: 1157953 SEK thousands [NREST-YE2025 p2]
- nci_equity, 2026-06-30: 115580 SEK thousands [NREST-Q2-2026 p9]
- other_provisions, 2026-06-30: 124491 SEK thousands [NREST-Q2-2026 p9]
- profit_nci, H1-2026: 7776 SEK thousands [NREST-Q2-2026 p8]
- FACT: The price is SEK 270 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Net sales for FY2025 are printed as 2 545 186 TSEK in the year-end report and as 2 575 561 TSEK in the Q2 2026 report, after other operating income was moved into net sales from Q2 2026. (NREST-YE2025 p8, NREST-Q2-2026 p2) [NREST-YE2025, NREST-Q2-2026 p8]
- FACT: Both interim reports state that they have not been reviewed by the company's auditor. (NREST-YE2025 p7, NREST-Q2-2026 p7) [NREST-YE2025, NREST-Q2-2026 p7]
- FACT: Orifo ApS additional consideration is payable after 2027 and was booked as a provision of 16,8 MDKK at 30 June 2025. (NREST-Q2-2026 p13, NREST-YE2025 p13) [NREST-Q2-2026, NREST-YE2025 p13]
- FACT: The accounting change books effects of minority transactions, including interest and remeasurement of additional consideration, against equity; comparatives from Q1 2024 were restated and financial costs of 8,8 MSEK (2024) and 11,7 MSEK (2025) were reclassified. [NREST-YE2025 p7]
- FACT: The company bought all shares in Nordrest Realestate Varberg AB from a company controlled by the CEO; the extraordinary general meeting of 19 December 2025 approved the deal on market terms. (NREST-YE2025 p6, NREST-YE2025 p1) [NREST-YE2025 p6]
- FACT: At 30 June 2026 cash and bank was 181 013 TSEK and interest-bearing debt excluding leases was 71 043 TSEK; the reported net debt line is -109 970 TSEK, a net cash position. (NREST-Q2-2026 p9, NREST-Q2-2026 p15, NREST-Q2-2026 p16) [NREST-Q2-2026 p9]
- INFERENCE: Lease repayments were 6 154 TSEK in H1 2026; the lease liabilities are not in the debt lines used for net cash in this record. (NREST-Q2-2026 p10, NREST-Q2-2026 p9) [NREST-Q2-2026 p10]
- FACT: A conditional agreement to acquire 51 percent of the Portuguese company Albisabores was entered in Q2 2026; the company reports turnover of about 6,5 MEUR in 2025 and the purchase price is not printed. (NREST-Q2-2026 p1, NREST-Q2-2026 p3) [NREST-Q2-2026 p1]
- FACT: A 2022/2027 option programme covers 280 000 options expiring 2027-03-31. (NREST-YE2025 p7, NREST-Q2-2026 p7) [NREST-YE2025, NREST-Q2-2026 p7]
- INFERENCE: The model uses diluted shares: the report prints a diluted outstanding count above the basic count, and the difference matches the printed option count. (NREST-Q2-2026 p2, NREST-Q2-2026 p7) [NREST-Q2-2026 p2]
- FACT: Organic growth was 11,8% in Q2 2026 against 26,7% in Q2 2025 and 13,8% for H1 2026. [NREST-Q2-2026 p2]
- FACT: Management attributes the Q2 2026 EBITA improvement to higher sales volumes, with margin levels kept. [NREST-Q2-2026 p5]
- FACT: Management attributes the FY2025 margin improvement mainly to sales shifting toward customer groups with higher margins. [NREST-YE2025 p5]
- INFERENCE: Defence is the largest customer group, with 1 157 953 TSEK of FY2025 net sales printed. [NREST-YE2025 p2]
- FACT: The board proposed 8,50 SEK per share for 2025, and the annual general meeting of 12 May 2026 approved it. (NREST-YE2025 p1, NREST-Q2-2026 p1) [NREST-YE2025, NREST-Q2-2026 p1]
- UNKNOWN: Management says it is well in line with its medium-term financial goals, but the goals and the dividend policy are not printed in the extracts. (NREST-Q2-2026 p3, NREST-YE2025 p3) [NREST-Q2-2026, NREST-YE2025 p3]
- FACT: The Q3 2026 report (dated 2026-11-12) is not in the record; the latest sourced interim is Q2 2026 and the next report, the year-end report, is dated 2027-02-24. [NREST-Q2-2026 p17]
- FACT: Orifo ApS additional consideration, payable after 2027, is not deducted in net cash in this record, and its amount at 2026-06-30 is not printed. (NREST-Q2-2026 p13, NREST-Q2-2026 p9) [NREST-Q2-2026 p13]
- INFERENCE: The FY2025 working-capital change appears as -60 758 in the cash-flow statement and as -38 789 in the operating cash-flow table of the same report; the reason is not printed. (NREST-YE2025 p10, NREST-YE2025 p15) [NREST-YE2025 p10]
- FACT: Rolling 12-month operating cash generation was 62,2% at 30 June 2026, while the working-capital change over that period is printed as -94 626 TSEK. [NREST-Q2-2026 p15]
- INFERENCE: Net cash from the 2026-06-30 balance sheet is SEK 110.0 million. SEK 8.46 a share is added to each scenario. [NREST-Q2-2026]
- FACT: Cash committed to acquisitions, not deducted in the model: Orifo ApS additional consideration is payable after 2027 and is not deducted in net cash in this record; its amount at 2026-06-30 is not printed. (NREST-Q2-2026 p13, NREST-Q2-2026 p9) [NREST-Q2-2026 p13]
- INFERENCE: Own P/E history on the next four quarters' EPS, 20 month-ends from 2024-05 to 2025-12: median 11.5, middle half 9.7 to 12.4. The current trailing P/E is 16.1. [BORSDATA-PRICE, BORSDATA-REPORTS]
- ASSUMPTION: Scenario growth, margins, multiples, dividends and probabilities are the model's estimates. [FULL-RUN-2026-12-07b]
- INFERENCE: No exit P/E above 11.5 is used. The current P/E is 16.1, and the median of its own history is 11.5. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-07 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Q3 2026 results (report dated 2026-11-12) are not in the record. How to find out: Obtain the Q3 2026 interim report from the company website or the exchange news feed and add it as a sourced document.
- Numeric medium-term financial goals and the text of the dividend policy are referred to but not printed in the extracts. How to find out: Read the 2025 annual report and the company investor pages and cite the page.
- Purchase price, closing conditions and timing of the Albisabores acquisition. How to find out: Company announcement on the conditional acquisition and any later closing notice.
- Orifo ApS provisions and option liabilities at 2026-06-30; only a 2025 figure is printed. How to find out: Full interim notes or the annual report 2025 notes on business combinations.
- Lease liabilities at 2026-06-30 and whether the company definition of interest-bearing debt includes them. How to find out: Annual report 2025 lease note and the company definition of net debt.
- Cash that belongs to customers or is restricted: no such line is printed. How to find out: Interim and annual report notes on cash and bank balances.
- Which FY2025 working-capital change is correct: -60 758 in the cash-flow statement or -38 789 in the operating cash-flow table. How to find out: Company investor relations, or the audited annual report 2025 cash-flow statement.
- Contract lengths, renewal terms and the share of sales under NSPA and Swedish defence contracts. How to find out: Company disclosures on contract terms, the annual report and tender notices.
- Statutory and effective tax rate for the forecast period; only tax charges are printed. How to find out: Tax note in the annual report 2025.
- A longer own P/E history: the company input covers about 20 months, and the report states the share was listed in May 2024. How to find out: Longer price and earnings series from the data provider, starting at the listing date.

## Monitoring (Step 12)

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Organic growth in the next quarterly report | Organic growth stays near the first-half printed level, consistent with the base case | Organic growth falls toward zero, as the bear case allows | open |
| Defence customer group sales in the next report | Defence sales keep growing and the NSPA-linked deliveries continue | Defence sales fall year on year as order timing turns against the company | open |
| EBIT margin in the next report | EBIT margin at or above the prior-year quarter, as printed in the second quarter | EBIT margin below the first-half printed level, consistent with the bear margin | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Organic sales growth, quarter | `Organisk tillväxt, %` | >= 10 % | - | quarter | open |  |
| EBIT margin, quarter | `Rörelseresultat-marginal (EBIT), %` | >= 9 % | - | quarter | open |  |
| Net debt (negative means net cash), balance sheet | `Räntebärande nettoskuld` | <= 0.00 TSEK | - | quarter | open |  |
| Operating cash generation, rolling 12 months | `Operativ kassagenerering, % (R12)` | >= 70 % | - | r12 | open |  |

Triggers:

- report, 2027-02-24
- rerun, 2027-02-24
- price_below, SEK 198

## Decision for the owner

Step 9 stopped: decision price SEK 198.0 against SEK 270.0 on 2026-12-04. Decide whether Nordrest is on the watchlist with a price trigger at SEK 198.0 and a rerun after the report on 2027-02-24.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Nordrest, close 2026-12-04 (snapshot 2026-12-08)
- FULL-RUN-2026-12-07b (other): Nordrest full run (claude-haiku-5-5, full-run-v2), 2026-12-07
- BORSDATA-REPORTS (borsdata_api): Börsdata fiscal years, Nordrest, after corrections
- NREST-YE2025 (company_pdf): Nordrest Holding AB Bokslutskommuniké 2025 <https://storage.mfn.se/31126d2a-c404-44c9-aea6-2fc76ecf310d/bokslutskommunike-2025-nordrest-holding-ab.pdf>
- NREST-Q2-2026 (company_pdf): Nordrest Holding AB Delårsrapport januari-juni 2026 <https://storage.mfn.se/a7f75966-225a-4499-9ac8-8a0c1f03aecf/delarsrapport-q2-2026-nordrest-holding-ab.pdf>
- RERUN-2026-12-08 (other): Nordrest rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
