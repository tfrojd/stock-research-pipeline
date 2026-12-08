# Upsales (UPSALE)

Record `UPSALE-2026-12-07` (schema 0.7.0). Analysis date 2026-12-07, data cutoff 2026-12-07.
Price used: SEK 25.40 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `4aa8423070`, workbook `companies/UPSALE/runs/2026-12-07c-repeat/model.xlsx`.

## Gates

No gate stopped the run.

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | The input shows a trailing multiple of 15.7 against a trailing median of 26.0. Nine-month EBIT was 27,890 KSEK against 20,824 KSEK a year earlier, and FY2025 EBIT excluding Aira is 32,771 KSEK (unaudited). The price could be wrong if the higher margin level persists, but ARR growth of 4.7% over the last twelve months argues against a quick re-rating. (UPSALE-Q3-2026 p7, UPSALE-AIRA-2026 p16, UPSALE-Q3-2026 p1) |
| 2 | pass | Net sales are mostly subscription revenue: 92.4% in Jul-Sep 2026 against 95.0% in FY2025, so ARR and churn set the trend. Personnel costs were 12,911 KSEK in Jul-Sep 2026 against 14,520 KSEK a year earlier, so the cost base drives EBIT. Large swings come from Q3 vacation timing, 1.6 MSEK of non-recurring partner income and Q2 separation costs (pro forma Q2 EBIT 12,252 KSEK excluding them). No outcome that outsiders cannot assess is needed for the value. (UPSALE-Q3-2026 p11, UPSALE-YE2025 p12, UPSALE-Q3-2026 p7, UPSALE-Q3-2026 p2, UPSALE-Q2-2026 p17) |
| 3 | conditional | The model is recurring: ARR was 154,593 KSEK at 30 September 2026. Growth is weak: ARR growth was 1.0% in the 2024 period, 7.8% in 2025 and 4.7% over the last twelve months. Management attributes slow ARR growth to a slow business environment, execution in sales and marketing and strong competition. Pricing power and moat are asserted, not shown in figures, and returns on capital cannot be judged from equity of 16,967 KSEK. Conditional, not a stop, because cash generation and the debt-free balance sheet are documented. (UPSALE-Q3-2026 p11, UPSALE-YE2025 p12, UPSALE-YE2025 p1, UPSALE-Q3-2026 p2, UPSALE-Q3-2026 p8, UPSALE-Q3-2026 p1) |
| 4 | conditional | A new CEO took office on 31 July 2026; the founder remains on the Board and disposed of part of his stake in an accelerated book-building. A CEO warrant programme was approved at a subscription price of 200 percent of the average share price, and its transfer deadline was extended. The year-end report proposed a dividend that the AGM did not pay. Management reports pro forma and adjusted EBITDA figures and will switch its primary metric to EBITDAC in 2027. The year-end report expected revenue growth to increase; nine-month net sales growth was 11.5%, but ARR growth over the last twelve months fell to 4.7%. Conditional. (UPSALE-Q3-2026 p6, UPSALE-Q2-2026 p6, UPSALE-AGM-2026 p1, UPSALE-YE2025 p6, UPSALE-Q3-2026 p2, UPSALE-Q3-2026 p1) |
| 5 | conditional | No interest-bearing debt is reported, and cash and cash equivalents were 36,371 KSEK at 30 September 2026; non-current lease liabilities were 1,332 KSEK. Customer and product concentration is not disclosed. Management describes customers facing a slow environment with many no decisions and cost saving initiatives, so demand is cyclical. No single plausible event is shown to destroy the equity, but a sustained ARR decline combined with the cost base is the risk to watch. Conditional. (UPSALE-Q3-2026 p8, UPSALE-Q3-2026 p2, UPSALE-AIRA-2026 p4) |
| 6 | pass | The bear, base and bull inputs run from low-growth to moderate-growth sales, EBIT margins from below the Q2 2026 pro forma level to near it, no net financial cost in EPS (interest income left out), exit multiples below the anchor's history, and no dividend growth because FY2025 paid none. INFERENCE, not printed: margins settle near the Q2 2026 pro forma level after seasonal effects are removed. (UPSALE-AIRA-2026 p16, UPSALE-Q2-2026 p17, UPSALE-AGM-2026 p1) |
| 7 | pass | Operating leverage is high: about 14 product positions were phased out in December 2025 and sales are mostly subscription, so margin is the most sensitive input. The company plans to add some sales and marketing headcount, which lowers incremental margins while growth is funded. The option-style measures are computed by the model; the margin and sales-growth inputs carry most of the sensitivity. (UPSALE-YE2025 p4, UPSALE-Q3-2026 p3, UPSALE-Q3-2026 p11) |
| 8 | conditional | FY2025 operating cash flow of 35,205 KSEK was above net income of 22,455 KSEK, but capitalised development costs of 17,057 KSEK sit inside operating income. Jan-Sep 2026 operating cash flow was 23,681 KSEK against net income of 21,413 KSEK, and changes in current liabilities in Jul-Sep 2026 were -9,655 KSEK. Adjusted and pro forma metrics are unaudited. A cash dividend of 17,229 KSEK paid in H1 2026 has no source in the pages supplied. Conditional. (UPSALE-YE2025 p8, UPSALE-YE2025 p11, UPSALE-Q3-2026 p10, UPSALE-Q3-2026 p7, UPSALE-Q2-2026 p1, UPSALE-Q2-2026 p10) |
| 9 | pass | Weighted value SEK 33.89 and decision price SEK 28.80 after a 15% margin, against SEK 25.40. |
| 10 | not_run | The separate red team has not reviewed this run yet. |
| 12 | pass | Checks and triggers are listed under monitoring. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 1.53 | pe 11x | 17.11 |
| base | 45% | 2.63 | pe 15x | 37.17 |
| bull | 20% | 3.86 | pe 15.7x (capped, was 18x) | 55.85 |

Exit multiples are capped at 15.7x, the lower of the current P/E and the median of the company's own history. The cap applied to: bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 171.1000 | 206.8000 | 247.9000 |
| EBIT margin, exit year (decimal) | 0.1900 | 0.2700 | 0.3300 |
| Net financial cost, exit year (millions) | 0.0000 | 0.0000 | 0.0000 |
| Cumulative dividends per share to exit (per share) | 0.0000 | 0.0000 | 0.0000 |

## Valuation

- Weighted value: SEK 33.89
- Net cash included in that value: SEK 2.16 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 28.80 (rounded to 0.10)
- The price used (SEK 25.40) is below the decision price.
- Margin of safety rationale: Flat 15%, the default in config/valuation.yaml.
  - uncertainty: Growth after a slowdown in ARR, and whether the Q3 2026 margin is a seasonal high, cannot be settled from the pages supplied.
  - irreversibility: The Aira distribution is complete and cannot be reversed. A sustained ARR decline together with the cost base would reduce the small equity base, although the company has no interest-bearing debt.
  - information asymmetry: Management has changed during 2026, pro forma figures excluding Aira are unaudited, and the company gives no churn figures. Outsiders cannot check ARR quality beyond the reported ARR line.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.32 | x | Operating leverage: incremental margin 50.0% / current EBIT margin 21.6% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.85 | x | Operating leverage at the base exit-year margin: incremental margin 50.0% / 27.0% |
| gamma | net_sales | 2.72 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 2.07 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.85% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.75% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 3.70% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 3.50% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 33.82 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 33.89) |
| rho | required_return | -1.80% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- EU-US data framework stability (political): Not in the scenario probabilities. The company describes its Swedish hosting as a competitive position; the effect is monitored through company statements and not weighted in the base case.
- Swedish tax treatment of the Aira distribution (Lex ASEA) (regulatory): Not modelled. The company intends to request a position statement on cost allocation; the distribution is complete, so the effect falls on owners' tax and not on company EPS.

## Key facts and claims

- revenues, FY2025: 152031 SEK thousands [UPSALE-YE2025 p8]
- operating_income, FY2025: 28223 SEK thousands [UPSALE-YE2025 p8]
- net_income, FY2025: 22455 SEK thousands [UPSALE-YE2025 p8]
- earnings_per_share, FY2025: 1.33 SEK units [UPSALE-YE2025 p8]
- capitalised_development_costs, FY2025: 17057 SEK thousands [UPSALE-YE2025 p8]
- operating_cash_flow, FY2025: 35205 SEK thousands [UPSALE-YE2025 p11]
- proposed_dividend_per_share, FY2025: 0.75 SEK units [UPSALE-YE2025 p6]
- operating_income_continuing, FY2025: 32771 SEK thousands [UPSALE-AIRA-2026 p16]
- revenues, 9M-2026: 124516 SEK thousands [UPSALE-Q3-2026 p7]
- operating_income, 9M-2026: 27890 SEK thousands [UPSALE-Q3-2026 p7]
- net_income, 9M-2026: 21413 SEK thousands [UPSALE-Q3-2026 p7]
- earnings_per_share, 9M-2026: 1.27 SEK units [UPSALE-Q3-2026 p7]
- operating_cash_flow, 9M-2026: 23681 SEK thousands [UPSALE-Q3-2026 p10]
- revenues, Q3-2026: 42308 SEK thousands [UPSALE-Q3-2026 p7]
- operating_income, Q3-2026: 16388 SEK thousands [UPSALE-Q3-2026 p7]
- earnings_per_share, Q3-2026: 0.78 SEK units [UPSALE-Q3-2026 p7]
- shares, Q3-2026: 16838375 units [UPSALE-Q3-2026 p7]
- cash, 2026-09-30: 36371 SEK thousands [UPSALE-Q3-2026 p8]
- lease_liabilities_noncurrent, 2026-09-30: 1332 SEK thousands [UPSALE-Q3-2026 p8]
- total_equity, 2026-09-30: 16967 SEK thousands [UPSALE-Q3-2026 p8]
- arr, Q3-2026: 154593 SEK thousands [UPSALE-Q3-2026 p11]
- operating_income_pro_forma_q2, Q2-2026: 12252 SEK thousands [UPSALE-Q2-2026 p17]
- dividend_paid_cash, H1-2026: 17229 SEK thousands [UPSALE-Q2-2026 p10]
- nonrecurring_partner_income, Q3-2026: 1.60 SEK millions [UPSALE-Q3-2026 p2]
- FACT: The price is SEK 25.4 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Basis of the figures: Aira was distributed to the shareholders on 22 May 2026. Reported figures include it until 21 May 2026, and all comparative periods include it. (UPSALE-Q2-2026 p3) [UPSALE-Q2-2026 p3]
- FACT: Basis of the figures: Aira had no revenues in 2025 or in January to March 2026, so FY2025 net sales need no adjustment. (UPSALE-AIRA-2026 p11) [UPSALE-AIRA-2026 p11]
- FACT: Basis of the figures: Without Aira, FY2025 EBIT was KSEK 32,771 against 28,223 reported (pro forma, unaudited). (UPSALE-AIRA-2026 p16) [UPSALE-AIRA-2026 p16]
- FACT: Basis of the figures: Without Aira and the one-off separation costs, Q2 2026 EBIT was KSEK 12,252 against 7,603 reported (pro forma, not reviewed). (UPSALE-Q2-2026 p17) [UPSALE-Q2-2026 p17]
- FACT: Basis of the figures: The annual general meeting on 15 May 2026 decided that no cash dividend would be paid for 2025. The shares in Aira were distributed instead. (UPSALE-AGM-2026 p1) [UPSALE-AGM-2026 p1]
- FACT: The 2026 annual general meeting resolved that no cash dividend would be paid for 2025; the year-end report had proposed 0.75 SEK per share, and the shares in Aira were distributed instead. (UPSALE-AGM-2026 p1, UPSALE-YE2025 p6) [UPSALE-AGM-2026, UPSALE-YE2025 p1]
- FACT: Aira shares were distributed on 22 May 2026. Reported group figures include Aira up to 21 May 2026; the July to September 2026 results exclude Aira, and prior-year comparatives include it. (UPSALE-Q2-2026 p3, UPSALE-Q3-2026 p4) [UPSALE-Q2-2026, UPSALE-Q3-2026 p3]
- FACT: EBIT for FY2025 excluding Aira is printed as 32,771 KSEK (pro forma, unaudited), against 28,223 KSEK reported. (UPSALE-AIRA-2026 p16, UPSALE-YE2025 p8) [UPSALE-AIRA-2026, UPSALE-YE2025 p16]
- INFERENCE: Q3 2026 is the first quarter without Aira, but the company says Q3 margins are higher than in other quarters because of the vacation period, and that Q3 included non-recurring partner income of 1.6 MSEK. Q3 is therefore not a clean run rate. (UPSALE-Q3-2026 p2, UPSALE-Q3-2026 p4) [UPSALE-Q3-2026 p2]
- FACT: ARR growth over the last twelve months was 7.8% at year-end 2025, 5.0% at the end of Q2 2026 and 4.7% at 30 September 2026. (UPSALE-YE2025 p1, UPSALE-Q2-2026 p1, UPSALE-Q3-2026 p1) [UPSALE-YE2025, UPSALE-Q2-2026, UPSALE-Q3-2026 p1]
- FACT: Management expects the Upsales business to grow by 10 to 15 percent during 2026, and the Board estimates the EBITDA margin will exceed 35 percent on an annualised basis from the second quarter of 2026. [UPSALE-AIRA-2026 p4]
- FACT: Pro forma EBIT for April to June 2026, excluding Aira and separation costs, is printed as 12,252 KSEK with a margin of 29.6%; the figures are unaudited and not reviewed. [UPSALE-Q2-2026 p17]
- INFERENCE: Nine-month net sales growth of 11.5% is well above ARR growth of 4.7%. The company says services revenue is growing, so part of sales growth may come from services rather than subscriptions. (UPSALE-Q3-2026 p1, UPSALE-Q2-2026 p2, UPSALE-Q3-2026 p11) [UPSALE-Q3-2026, UPSALE-Q2-2026 p1]
- FACT: Subscription revenue as a share of net sales was 92.4% in July to September 2026 and 95.0% in FY2025. (UPSALE-Q3-2026 p11, UPSALE-YE2025 p12) [UPSALE-Q3-2026, UPSALE-YE2025 p11]
- FACT: Johan Kallblad took office as CEO on 31 July 2026, succeeding founder Daniel Wikberg, who continues on the Board. Wikberg disposed of a portion of his stake through an accelerated book-building in connection with the 28 May 2026 announcement. (UPSALE-Q3-2026 p6, UPSALE-Q2-2026 p6) [UPSALE-Q3-2026, UPSALE-Q2-2026 p6]
- FACT: The CEO warrant programme comprises a maximum of 348,132 warrants, with a subscription price of 200 percent of the volume-weighted average share price; the Board extended the transfer deadline because the CEO was subject to a closed period. (UPSALE-Q3-2026 p5, UPSALE-Q3-2026 p6) [UPSALE-Q3-2026 p5]
- FACT: The company reports no interest-bearing debt; cash and cash equivalents were 36,371 KSEK and total equity was 16,967 KSEK at 30 September 2026. (UPSALE-AIRA-2026 p4, UPSALE-Q3-2026 p8) [UPSALE-AIRA-2026, UPSALE-Q3-2026 p4]
- FACT: Management says it expects to switch to EBITDAC as the primary earnings metric for 2027. [UPSALE-Q3-2026 p2]
- UNKNOWN: A cash dividend of 17,229 KSEK appears in the cash flow for January to June 2026, although the 2026 AGM decided that no cash dividend would be paid for 2025. The pages supplied do not explain this payment. (UPSALE-Q2-2026 p10, UPSALE-AGM-2026 p1) [UPSALE-Q2-2026, UPSALE-AGM-2026 p10]
- INFERENCE: FY2025 operating cash flow of 35,205 KSEK exceeded net income of 22,455 KSEK. Capitalised development costs of 17,057 KSEK are part of total operating income and appear as an investing outflow, so part of the cash profile depends on capitalisation. (UPSALE-YE2025 p8, UPSALE-YE2025 p11) [UPSALE-YE2025 p8]
- ASSUMPTION: The incremental margin is an assumption: the product team was reorganised in December 2025 and the company plans to add some sales and marketing headcount, so incremental margins may fall while growth is funded. (UPSALE-YE2025 p4, UPSALE-Q3-2026 p3) [UPSALE-YE2025, UPSALE-Q3-2026 p4]
- ASSUMPTION: The exit multiples and probabilities are judgments made for this record. The pipeline caps the exit multiple at the current trailing level. []
- FACT: Employees were 48 at 30 September 2026 against 69 a year earlier, and ARR was 154,593 KSEK with an ARR change of 578 KSEK in the quarter. (UPSALE-Q3-2026 p4, UPSALE-Q3-2026 p11) [UPSALE-Q3-2026 p4]
- INFERENCE: Net cash from the 2026-09-30 balance sheet is SEK 36.4 million. SEK 2.16 a share is added to each scenario. [UPSALE-Q3-2026]
- INFERENCE: Own P/E history on the next four quarters' EPS, 52 month-ends from 2021-09 to 2025-12: median 35.6, middle half 27.1 to 41.9. The current trailing P/E is 15.7. The model uses no exit P/E above 15.7, the lower of the two. [BORSDATA-PRICE, BORSDATA-REPORTS]
- ASSUMPTION: Scenario growth, margins, multiples, dividends and probabilities are the model's estimates. [FULL-RUN-2026-12-07c-repeat]

## Unknowns

- Why a cash dividend was paid in the first half of 2026 when the 2026 AGM decided no cash dividend for 2025. How to find out: Interim report Q1 2026, the 2025 annual report equity statement and dividend note, and the AGM minutes.
- Current lease liabilities, which are not printed separately. How to find out: Annual report 2026 balance sheet and lease note.
- Churn rate, customer count movement and customer concentration; management gives direction but no figures. How to find out: Annual report 2026 KPI section and investor presentations.
- Reviewed or audited pro forma results excluding Aira for the 2026 quarters, and the Q1 2026 interim report. How to find out: Year-end report 2026 and annual report 2026.
- Split of net sales between subscription and services in currency amounts. How to find out: Revenue note in the annual report 2026.
- Whether the CEO warrants were transferred at market value by the stated deadline, and how many were issued. How to find out: Company announcement on the warrant transfer and the year-end report 2026.
- Whether the Board used the repurchase authority granted at the extraordinary general meeting. How to find out: Company announcements on repurchases and the annual report 2026.
- Business history without Aira before 2025, which is a short history. How to find out: Annual reports for earlier years and any restated comparatives.
- Whether any cash is customer money or restricted cash. How to find out: Cash and cash equivalents note in the annual report 2026.
- Tax position on the Aira distribution, including the cost allocation between shares. How to find out: Company announcement and the Swedish Tax Agency position statement.

## Monitoring (Step 12)

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| ARR wording in the year-end report for 2026 | ARR growth described as accelerating, with the trailing figure above 4.7% | ARR growth trailing figure at or below 4.7% with churn described as unchanged | open |
| CEO warrant transfer announcement | transfer announced at market value within the stated deadline | deadline extended again or transfer on terms other than market value | open |
| Reporting after the EBITDAC switch | EBIT and net income still shown alongside EBITDAC | EBIT removed from the headline table | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Quarterly net sales | `revenues` | >= 41449 thousands | - | quarter | open |  |
| Quarterly EBIT | `operating_income` | >= 7603 thousands | - | quarter | open |  |
| Cash and cash equivalents | `cash` | >= 36371 thousands | - | quarter | open |  |

Triggers:

- report, 2027-02-17
- rerun, 2027-02-17
- price_below, SEK 28.80

## Decision for the owner

The price of SEK 25.40 on 2026-12-04 is at or below the decision price of SEK 28.80. Read the red team's challenges, then decide what further checks Upsales needs.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Upsales, close 2026-12-04
- FULL-RUN-2026-12-07c-repeat (other): Upsales full run (claude-haiku-5-5, full-run-v3), 2026-12-07
- BORSDATA-REPORTS (borsdata_api): Börsdata fiscal years, Upsales, after corrections
- UPSALE-YE2025 (company_pdf): Upsales Technology AB (publ) Year-end report Q4 2025 <https://storage.mfn.se/1f08b83d-e487-412e-a32d-f289b1d653f7/year-end-report-q4-2025.pdf>
- UPSALE-Q3-2026 (company_pdf): Upsales Technology AB (publ) Interim report Q3 2026 <https://storage.mfn.se/3f7727f4-d7f7-484a-8f17-fdccb8adc90f/interim-report-q3-2026.pdf>
- UPSALE-Q2-2026 (company_pdf): Upsales Technology AB (publ) Interim report Q2 2026 <https://storage.mfn.se/4883b8ac-7fec-4150-b8e8-04c90578dc3f/interim-report-q2-2026.pdf>
- UPSALE-AIRA-2026 (company_pdf): Upsales Technology AB (publ) Information brochure on the distribution of Aira, AGM 2026 <https://www.upsales.com/contentassets/0a23ad209b9e4e7bb922f94224183d23/information-brochure--suggested-distribution-of-shares-in-aira-agm-2026.pdf>
- UPSALE-AGM-2026 (company_pdf): Upsales Technology AB (publ) Report from the annual general meeting on 15 May 2026 <https://storage.mfn.se/7b07ef07-4b58-4335-9098-a4b73fe418c7/report-from-the-annual-general-meeting-of-upsales-technology-ab-on-15-may-2026.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
