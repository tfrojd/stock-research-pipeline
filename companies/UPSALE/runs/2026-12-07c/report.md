# Upsales (UPSALE)

Record `UPSALE-2026-12-07` (schema 0.7.0). Analysis date 2026-12-07, data cutoff 2026-12-07.
Price used: SEK 25.40 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `4aa8423070`, workbook `companies/UPSALE/runs/2026-12-07c/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | There is reason to examine the price. Aira was distributed in May 2026, so reported FY2025 EBIT of 28,223 KSEK compares with 32,771 KSEK pro forma without Aira (unaudited). Q3 2026 EBIT of 16,388 KSEK includes a seasonal margin and 1.6 MSEK of one-off partner income. The company input places the current trailing P/E below the own-history medians, and the ARR evidence has to confirm whether that gap is real. (UPSALE-AIRA-2026 p16, UPSALE-YE2025 p8, UPSALE-Q3-2026 p7, UPSALE-Q3-2026 p2) |
| 2 | pass | Value rests on the subscription base. ARR for Q3-2026 was 154,593 KSEK and rose 4.7% over twelve months, while nine-month net sales of 124,516 KSEK grew faster on services and one-offs. The drivers are net ARR additions, churn and expansion. Churn is described as falling, but no churn figure is printed. Operating leverage is high: nine-month personnel costs were -48,412 KSEK against -51,443 KSEK a year earlier, so EBIT moves with sales. ARR is reported quarterly, so an outsider can test the thesis; this is not a binary stop. (UPSALE-Q3-2026 p11, UPSALE-Q3-2026 p1, UPSALE-Q3-2026 p7, UPSALE-Q3-2026 p2, UPSALE-YE2025 p3) |
| 3 | conditional | Quality is credible but growth is unproven. The year-end letter presents Swedish hosting, GDPR compliance and the installed base as advantages, and the company describes itself as debt free, with EBIT of 28,223 KSEK in FY2025. Against that, twelve-month ARR growth of 4.7% is weak. The CEO names some lack of execution and focus in sales and marketing and a strong competition. Pricing power is not evidenced in the reports. Returns can last only if ARR growth recovers, so this stays conditional. (UPSALE-YE2025 p3, UPSALE-YE2025 p8, UPSALE-Q3-2026 p1, UPSALE-Q3-2026 p2) |
| 4 | conditional | Management is candid about weak growth but has changed course on several points. The year-end letter expected revenue growth to accelerate through 2026 and proposed a dividend of 0.75 SEK. The AGM paid no cash dividend and distributed Aira shares instead. A new CEO took office on 31 July 2026, and the CEO will switch the primary earnings metric to EBITDAC from 2027. Q2 2026 Adjusted EBITDA of 15.3 MSEK excludes Aira and separation costs, and the pro forma figures are labelled unaudited. Conditional, not a stop, because the reports disclose their adjustments. (UPSALE-YE2025 p3, UPSALE-YE2025 p6, UPSALE-AGM-2026 p1, UPSALE-Q3-2026 p2, UPSALE-Q2-2026 p1, UPSALE-Q2-2026 p17) |
| 5 | conditional | No single event is visible that would destroy the equity in one step: no borrowings line is printed, cash was 36,371 KSEK at 30 September 2026, and non-current lease liabilities were 1,332 KSEK. The watched risk is the subscription base. Accrued expenses and prepaid income of 61,345 KSEK fund operations and would unwind if billings slow. Equity is thin at 16,967 KSEK, most customers are in Sweden, and after the Aira separation the group is a single-product business. (UPSALE-Q3-2026 p8, UPSALE-AGM-2026 p3, UPSALE-AIRA-2026 p14) |
| 6 | pass | Three scenarios set ARR-linked sales growth, EBIT margin, net financial cost and an exit multiple from the FY2025 net sales base of 152,031 KSEK. The bear margin is anchored to the reported FY2025 EBIT margin of 18.6%, the bull margin to the Q2 2026 pro forma margin of 29.6%, and the base lies between them. Probabilities are judgments tied to the drivers named in each scenario. The model computes EPS, present values and the weighted result. (UPSALE-YE2025 p12, UPSALE-Q2-2026 p17, UPSALE-YE2025 p8) |
| 7 | pass | Operating leverage is the main sensitivity. The incremental margin of 0.5 is an ASSUMPTION, set against FY2025 movements in which reported EBIT rose from 22,913 KSEK to 28,223 KSEK while net sales rose from 144,769 KSEK to 152,031 KSEK. The planned direct sales and marketing hiring would lower the incremental margin if it does not produce ARR growth. Delta, gamma, vega, theta and rho are computed by the model and are not interpreted here. (UPSALE-YE2025 p8, UPSALE-Q3-2026 p3) |
| 8 | conditional | Operating cash flow of 35,205 KSEK exceeded net income of 22,455 KSEK in FY2025, but 17,057 KSEK of development was capitalised, above 10,380 KSEK of depreciation. The nine-month working capital change was -9,619 KSEK, after a FY2025 inflow of 2,075 KSEK. Tax paid was -5,631 KSEK in FY2025 and -13,675 KSEK in FY2024. Q3 includes 1.6 MSEK of non-recurring income, and Q2 Adjusted EBITDA excludes Aira and separation costs. Cash conversion has to be checked each quarter. (UPSALE-YE2025 p8, UPSALE-YE2025 p11, UPSALE-Q3-2026 p10, UPSALE-Q3-2026 p2, UPSALE-Q2-2026 p1) |
| 9 | stop (valuation) | Weighted value SEK 29.36 and decision price SEK 25.00 after a 15% margin, against SEK 25.40. |
| 10 | pass | Red team complete (separate call, fresh context): Against the business: ARR growth slowed from 7.8% for FY2025 to 5.0% at Q2 2026 and 4.7% at Q3 2026. The Q3 quarterly ARR change was 0.6 MSEK, and the acceleration the year-end letter expected does not appear in the printed ARR. Q3 net sales growth of 10.9% rests partly on services and a 1.6 MSEK one-off, and subscription share fell to 92.4%. The margin lift is partly a seasonal Q3 peak, partly lower personnel cost tied to the Aira separation and the December 2025 reorganisation, and partly an unaudited pro forma figure. Accrued expenses and prepaid income of 61,345 KSEK exceed cash of 36,371 KSEK. Equity is 16,967 KSEK, and a 'Dividend paid' outflow of 17,229 KSEK appears in the nine-month cash flow although no cash dividend was resolved for FY2025. The CEO change, the switch to EBITDAC and undisclosed churn make the next year hard to test. Against the base scenario: its growth driver is net sales, not ARR; its 25% margin sits between a pre-separation reported figure and an unaudited pro forma; and its exit multiple of 15 assumes no re-rating. The valuation stop already triggers on a small gap between price and decision price. |
| 12 | pass | Checks and triggers are listed under monitoring. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 1.44 | pe 11x | 16.17 |
| base | 45% | 2.26 | pe 15x | 32.24 |
| bull | 20% | 3.15 | pe 15.7x (capped, was 20x) | 45.99 |

Exit multiples are capped at 15.7x, the lower of the current P/E and the median of the company's own history. The cap applied to: bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 171.1000 | 191.9000 | 222.6000 |
| EBIT margin, exit year (decimal) | 0.1800 | 0.2500 | 0.3000 |
| Net financial cost, exit year (millions) | 0.3400 | 0.0000 | 0.0000 |
| Cumulative dividends per share to exit (per share) | 0.0000 | 0.0000 | 0.0000 |

## Valuation

- Weighted value: SEK 29.36
- Net cash included in that value: SEK 2.16 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 25 (rounded to 0.10)
- The price used (SEK 25.40) is above the decision price.
- Margin of safety rationale: Flat 15%, the default in config/valuation.yaml.
  - uncertainty: The ARR re-acceleration that management expected has not appeared in the Q3 report. The margin base is distorted by the Aira separation, seasonality and one-off income, so the run-rate margin is not yet known.
  - irreversibility: A permanent loss would come from sustained churn that erodes the subscription base. The Aira distribution and the dividend change are already done and cannot be reversed.
  - information asymmetry: Management's pro forma figures are unaudited. The reports give ARR and net cash but not churn, customer count or the services revenue split.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.32 | x | Operating leverage: incremental margin 50.0% / current EBIT margin 21.6% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2 | x | Operating leverage at the base exit-year margin: incremental margin 50.0% / 25.0% |
| gamma | net_sales | 2.72 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 2.07 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.00% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.89% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 4.00% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 3.78% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 29.25 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 29.36) |
| rho | required_return | -1.78% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- EU-US data framework and US CLOUD Act exposure (political): Management presents data sovereignty as a competitive advantage. Not forced into the base case; no quantified effect in the model.
- EU AI Act phase-in 2026 to 2027 (regulatory): Described in the Aira brochure for Aira; the Upsales-specific effect is not printed. Not in the base case; monitored.
- Lex ASEA treatment of the Aira distribution (legal): Management and advisers expect exemption; the Tax Agency position is pending. Flagged with no numeric adjustment.
- Swedish change in share repurchase law (regulatory): The board seeks authority to repurchase own shares. No effect is assumed in the scenarios.

## Key facts and claims

- net_sales_fy2025, FY2025: 152031 SEK thousands [UPSALE-YE2025 p8]
- net_sales_fy2024, FY2024: 144769 SEK thousands [UPSALE-YE2025 p8]
- operating_income_fy2025, FY2025: 28223 SEK thousands [UPSALE-YE2025 p8]
- ebit_fy2025_continuing, FY2025: 32771 SEK thousands [UPSALE-AIRA-2026 p16]
- ebit_margin_fy2025_reported, FY2025: 18.60 units [UPSALE-YE2025 p12]
- net_sales_9m_2026, 9M-2026: 124516 SEK thousands [UPSALE-Q3-2026 p7]
- ebit_9m_2026, 9M-2026: 27890 SEK thousands [UPSALE-Q3-2026 p7]
- ebit_q3_2026, Q3-2026: 16388 SEK thousands [UPSALE-Q3-2026 p7]
- net_income_9m_2026, 9M-2026: 21413 SEK thousands [UPSALE-Q3-2026 p7]
- eps_9m_2026, 9M-2026: 1.27 SEK units [UPSALE-Q3-2026 p7]
- personnel_costs_9m_2026, 9M-2026: -48412 SEK thousands [UPSALE-Q3-2026 p7]
- cfo_fy2025, FY2025: 35205 SEK thousands [UPSALE-YE2025 p11]
- cfo_9m_2026, 9M-2026: 23681 SEK thousands [UPSALE-Q3-2026 p10]
- working_capital_change_9m_2026, 9M-2026: -9619 SEK thousands [UPSALE-Q3-2026 p10]
- working_capital_change_fy2025, FY2025: 2075 SEK thousands [UPSALE-YE2025 p11]
- capitalised_dev_fy2025, FY2025: 17057 SEK thousands [UPSALE-YE2025 p8]
- depreciation_fy2025, FY2025: -10380 SEK thousands [UPSALE-YE2025 p8]
- tax_paid_fy2025, FY2025: -5631 SEK thousands [UPSALE-YE2025 p11]
- tax_paid_fy2024, FY2024: -13675 SEK thousands [UPSALE-YE2025 p11]
- cash, 2026-09-30: 36371 SEK thousands [UPSALE-Q3-2026 p8]
- lease_liabilities_noncurrent, 2026-09-30: 1332 SEK thousands [UPSALE-Q3-2026 p8]
- accrued_expenses_prepaid_income, 2026-09-30: 61345 SEK thousands [UPSALE-Q3-2026 p8]
- total_equity, 2026-09-30: 16967 SEK thousands [UPSALE-Q3-2026 p8]
- shares, 2026-09-30: 16838375 units [UPSALE-Q3-2026 p7]
- arr_end_q3_2026, 2026-09-30: 154593 SEK thousands [UPSALE-Q3-2026 p11]
- arr_growth_ttm_q3_2026, 2026-09-30: 4.70 units [UPSALE-Q3-2026 p1]
- arr_change_q3_2026, Q3-2026: 0.60 SEK millions [UPSALE-Q3-2026 p1]
- subscription_share_q3_2026, Q3-2026: 92.40 units [UPSALE-Q3-2026 p11]
- non_recurring_income_q3_2026, Q3-2026: 1.60 SEK millions [UPSALE-Q3-2026 p2]
- adjusted_ebitda_q2_2026, Q2-2026: 15.30 SEK millions [UPSALE-Q2-2026 p1]
- ebitda_reported_q2_2026, Q2-2026: 10.90 SEK millions [UPSALE-Q2-2026 p1]
- ebit_q2_2026_reported, Q2-2026: 7603 SEK thousands [UPSALE-Q2-2026 p7]
- ebit_q2_2026_proforma, Q2-2026: 12252 SEK thousands [UPSALE-Q2-2026 p17]
- dividend_proposed_fy2025, FY2025: 0.75 SEK units [UPSALE-YE2025 p6]
- employees_q3_2026, 2026-09-30: 48 units [UPSALE-Q3-2026 p4]
- FACT: The price is SEK 25.4 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Basis of the figures: Aira was distributed to the shareholders on 22 May 2026. Reported figures include it until 21 May 2026, and all comparative periods include it. (UPSALE-Q2-2026 p3) [UPSALE-Q2-2026 p3]
- FACT: Basis of the figures: Aira had no revenues in 2025 or in January to March 2026, so FY2025 net sales need no adjustment. (UPSALE-AIRA-2026 p11) [UPSALE-AIRA-2026 p11]
- FACT: Basis of the figures: Without Aira, FY2025 EBIT was KSEK 32,771 against 28,223 reported (pro forma, unaudited). (UPSALE-AIRA-2026 p16) [UPSALE-AIRA-2026 p16]
- FACT: Basis of the figures: Without Aira and the one-off separation costs, Q2 2026 EBIT was KSEK 12,252 against 7,603 reported (pro forma, not reviewed). (UPSALE-Q2-2026 p17) [UPSALE-Q2-2026 p17]
- FACT: Basis of the figures: The annual general meeting on 15 May 2026 decided that no cash dividend would be paid for 2025. The shares in Aira were distributed instead. (UPSALE-AGM-2026 p1) [UPSALE-AGM-2026 p1]
- FACT: Aira was distributed to investors on 22 May 2026. Reported group figures include Aira up to 21 May 2026, and all comparative periods include it. (UPSALE-Q2-2026 p3, UPSALE-Q3-2026 p4) [UPSALE-Q2-2026, UPSALE-Q3-2026 p3]
- FACT: No revenues were generated in the periods covered by the Aira historical information, so FY2025 net sales need no adjustment for Aira. [UPSALE-AIRA-2026 p11]
- FACT: Pro forma EBIT without Aira for FY2025 is printed as 32,771 KSEK, unaudited. Reported EBIT is 28,223 KSEK. (UPSALE-AIRA-2026 p16, UPSALE-YE2025 p8) [UPSALE-AIRA-2026, UPSALE-YE2025 p16]
- FACT: The AGM on 15 May 2026 resolved that no cash dividend would be paid for 2025. Aira shares were distributed instead. [UPSALE-AGM-2026 p1]
- FACT: The year-end report proposed a dividend of SEK 0.75 per share, compared with SEK 1.50 the year before. (UPSALE-YE2025 p4, UPSALE-YE2025 p6) [UPSALE-YE2025 p4]
- FACT: The year-end letter said: We expect revenue growth rates to increase further throughout 2026. [UPSALE-YE2025 p3]
- FACT: ARR was MSEK 154.6 at 30 September 2026, up 4.7% over twelve months, and rose MSEK 0.6 in the quarter. (UPSALE-Q3-2026 p1, UPSALE-Q3-2026 p11) [UPSALE-Q3-2026 p1]
- FACT: Subscription revenue was 92.4% of net sales in Q3 2026, against 95.9% in Q3 2025. [UPSALE-Q3-2026 p11]
- FACT: Q3 2026 includes non-recurring income from one partnership of MSEK 1.6. The CEO says Q3 margins are higher than expected for other quarters because of the vacation period. [UPSALE-Q3-2026 p2]
- FACT: The CEO says EBITDAC will be the primary earnings metric for 2027. [UPSALE-Q3-2026 p2]
- FACT: Q2 2026 Adjusted EBITDA was MSEK 15.3, excluding Aira and one-off separation costs. Reported EBITDA was MSEK 10.9. The pro forma figures were not audited or reviewed. (UPSALE-Q2-2026 p1, UPSALE-Q2-2026 p17) [UPSALE-Q2-2026 p1]
- FACT: The company says it has no interest-bearing debt, and the 30 September 2026 balance sheet prints no borrowings line. Current lease liabilities are not printed separately. (UPSALE-AIRA-2026 p4, UPSALE-Q3-2026 p8) [UPSALE-AIRA-2026, UPSALE-Q3-2026 p4]
- FACT: Net cash is defined as cash and bank balances minus interest-bearing liabilities, excluding lease liabilities. [UPSALE-Q3-2026 p16]
- FACT: Four warrant programmes are outstanding, with printed maxima of 348,132, 250,000, 150,000 and 150,000 warrants. [UPSALE-Q3-2026 p5]
- FACT: Johan Kallblad took office as CEO on 31 July 2026, succeeding Daniel Wikberg, who remains on the board. [UPSALE-Q3-2026 p6]
- FACT: The CEO warrant programme subscribes shares at 200 percent of the volume-weighted average price for 10 to 24 September 2026. [UPSALE-Q3-2026 p6]
- FACT: The company input's 2025 revenue of 169.39 equals the printed total operating income of 169,390 KSEK, not net sales of 152,031 KSEK. This record uses net sales. [UPSALE-YE2025 p8]
- INFERENCE: ARR growth slowed from 7.8% for FY2025 to 4.7% over the twelve months to Q3 2026, below the acceleration the year-end letter expected. (UPSALE-YE2025 p12, UPSALE-Q3-2026 p1, UPSALE-YE2025 p3) [UPSALE-YE2025, UPSALE-Q3-2026 p12]
- ASSUMPTION: The incremental margin of 0.5 is an analyst estimate, set against FY2025 EBIT and net sales movements. It is not a figure printed by the company. [UPSALE-YE2025 p8]
- ASSUMPTION: Dividend growth is zero in all scenarios because no cash dividend was paid for FY2025. [UPSALE-AGM-2026 p1]
- INFERENCE: Net cash from the 2026-09-30 balance sheet is SEK 36.4 million. SEK 2.16 a share is added to each scenario. [UPSALE-Q3-2026]
- INFERENCE: Own P/E history on the next four quarters' EPS, 52 month-ends from 2021-09 to 2025-12: median 35.6, middle half 27.1 to 41.9. The current trailing P/E is 15.7. The model uses no exit P/E above 15.7, the lower of the two. [BORSDATA-PRICE, BORSDATA-REPORTS]
- ASSUMPTION: Scenario growth, margins, multiples, dividends and probabilities are the model's estimates. [FULL-RUN-2026-12-07c]

## Unknowns

- Churn, gross retention and customer count as figures. The reports describe churn only qualitatively. How to find out: Year-end report 2026 (17 February 2027) KPI notes or annual report 2026 (28 April 2027).
- Current lease liabilities. Only the non-current line is printed at 30 September 2026. How to find out: Year-end report 2026 or annual report 2026 balance sheet and lease note.
- Customer cash or restricted cash. No such line is printed in the Q3 2026 balance sheet. How to find out: Annual report 2026 notes on cash and restricted cash.
- Services revenue share of net sales. Services growth is described but not quantified. How to find out: Year-end report 2026 revenue breakdown or annual report 2026 notes.
- Definition and calculation of EBITDAC, which the CEO names as the primary metric from 2027. How to find out: Year-end report 2026 definitions section.
- New long-term financial goals. The company says it will publish them with the year-end report. How to find out: Year-end report 2026, scheduled for 17 February 2027.
- Swedish Tax Agency position on the allocation of acquisition cost for the Aira distribution. How to find out: Position statement published on the company website and on the Swedish Tax Agency website, per the Aira brochure.
- Market value of the Aira shares distributed to Upsales investors, since Aira trades separately. How to find out: Market prices for Aira shares on Nasdaq First North Growth Market, which admitted the shares on 3 June 2026.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-haiku-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Against the business: ARR growth slowed from 7.8% for FY2025 to 5.0% at Q2 2026 and 4.7% at Q3 2026. The Q3 quarterly ARR change was 0.6 MSEK, and the acceleration the year-end letter expected does not appear in the printed ARR. Q3 net sales growth of 10.9% rests partly on services and a 1.6 MSEK one-off, and subscription share fell to 92.4%. The margin lift is partly a seasonal Q3 peak, partly lower personnel cost tied to the Aira separation and the December 2025 reorganisation, and partly an unaudited pro forma figure. Accrued expenses and prepaid income of 61,345 KSEK exceed cash of 36,371 KSEK. Equity is 16,967 KSEK, and a 'Dividend paid' outflow of 17,229 KSEK appears in the nine-month cash flow although no cash dividend was resolved for FY2025. The CEO change, the switch to EBITDAC and undisclosed churn make the next year hard to test. Against the base scenario: its growth driver is net sales, not ARR; its 25% margin sits between a pre-separation reported figure and an unaudited pro forma; and its exit multiple of 15 assumes no re-rating. The valuation stop already triggers on a small gap between price and decision price.

Challenges:

- FACT: The macro flag says the board seeks authority to repurchase own shares, with no effect assumed. The Q3 report says the extraordinary general meeting on 22 September 2026 already resolved to authorise the board to repurchase and transfer own shares. The flag is stale and carries no source in the record. [UPSALE-Q3-2026 p6]
- UNKNOWN: The nine-month 2026 cash flow prints a 'Dividend paid' outflow of -17,229 KSEK, while the AGM resolved no cash dividend for FY2025. The record cites page 10 for operating cash flow but omits this line. The input does not say what the payment was. It bears on the zero-dividend premise and on the thin-equity point. [UPSALE-Q3-2026, UPSALE-AGM-2026 p10]
- INFERENCE: Base and bull rest on net sales growth (10.9% in Q3; 10.8% in Q2), while ARR growth was 5.0% at Q2 and 4.7% at Q3. Subscription share fell from 95.9% to 92.4%, and the Q3 net sales figure includes a 1.6 MSEK one-off plus unquantified services. Net sales is therefore a weaker driver than ARR. The base's 6% sits between two metrics that measure different things. [UPSALE-Q3-2026, UPSALE-Q2-2026 p11]
- INFERENCE: The bear is internally unreconciled. It repeats the Q3 ARR change of 0.6 MSEK as a run-rate, although the CEO calls Q3 the slowest business quarter of the year, and it pairs that with 4.7% trailing ARR growth. Those imply different ARR paths. Yet the bear is mild on operations: ARR still grows, net sales still grow 3% a year, margin returns to the FY2025 reported level, and the company is debt free. No scenario tests sustained churn, which the record names as the irreversible loss. Its 3% net sales growth is far below the 10 to 15 percent the April brochure expected for 2026. [UPSALE-Q3-2026, UPSALE-AIRA-2026 p2]
- INFERENCE: Margins rest on mixed bases. The bear's 18.6% is reported FY2025 EBIT, which still carried Aira costs that the pro forma removes (32,771 KSEK against 28,223 KSEK). The base 25% and bull 30% lean on the unaudited Q2 pro forma of 29.6%. The cleanest post-separation reported quarter, Q3 with no Aira, shows a 38.7% EBIT margin, but it is seasonal and includes 1.6 MSEK of one-off income, and the record does not adjust it. The monitoring check on operating income uses the reported 28,223 KSEK, a pre-separation base. [UPSALE-AIRA-2026, UPSALE-Q2-2026, UPSALE-Q3-2026 p16]
- INFERENCE: The operating-leverage evidence is confounded. Nine-month personnel costs fell from 51,443 to 48,412 KSEK, but the period includes the Aira separation (Aira consolidated only to 21 May 2026) and the December 2025 reorganisation of about 14 positions. The record presents this as proof that EBIT moves with sales. The 0.5 incremental margin is an analyst assumption with no company figure behind it. [UPSALE-Q3-2026, UPSALE-YE2025 p7]
- INFERENCE: The record says the 2021-09 to 2025-12 P/E history 'reflects periods of faster growth', which is used to justify the low exit multiples. The input does not show growth by period, but FY2024 ARR growth was 1.0% and net sales fell 0.3%, and that year sits inside the window whose median multiple is 35.6. The claim is unsupported, and the exit multiple of 15 and the ceiling of 15.7 both depend on it. [UPSALE-YE2025 p12]
- INFERENCE: The stop is decided by a small gap: the price of 25.4 is set against a decision price of 25.0, a flat 15% discount to the weighted value. The record's own margin-of-safety drivers (information asymmetry, irreversibility, uncertainty) all argue for a wider margin, yet the default is kept. The exit ceiling at the current trailing multiple also binds the bull case, so removing it would move the weighted value and could change the gate. The gate is fragile in both directions.

- Weakest assumption: Exit P/E of 15.0 in the base (11.0 in the bear) and a 15.7 ceiling on every scenario: the market will not pay more than today's trailing multiple for this business in any state of the world. This assumption carries the most value because value is EPS times the multiple. Its stated reason is that the history 'reflects periods of faster growth', which the input does not support: FY2024 ARR growth was 1.0% and net sales fell 0.3%, inside the window where the median own-history multiple is 35.6. The 15.7 ceiling is the price-derived trailing multiple, so the valuation partly restates the market price. How to test it: Pull month-end trailing and next-year P/E for the 52 month-ends alongside TTM ARR growth, and check whether any period with ARR growth near 4.7% carried a multiple near 15. Rerun the valuation with an uncapped bull and a base at the lower quartile of own history, and see whether the step 9 gate changes.
- Scenario probabilities: should change (more bear). The base leans on net sales growth that the record's own data shows outrunning recurring ARR, and the bear is mild on operations: no ARR contraction and no churn test. ARR decelerated from 7.8% to 4.7%, the expected acceleration has not appeared, and subscription share is falling. These argue for more weight on the bear and a bear path with real ARR stress. The bull's 15.7 ceiling is a valuation-method issue rather than a weight issue, so the bull weight should stay low.

What would end the thesis:

- ARR growth over twelve months at the year-end 2026 report is at or below the 4.7% printed at Q3 2026, or a quarterly ARR change turns negative, after management said acceleration was in place. Where to see it: Year-end report 2026 (17 February 2027) KPI summary, compared with UPSALE-Q3-2026 p11.
- Continuing EBIT for FY2026 comes in below the unaudited pro forma FY2025 level of 32,771 KSEK, rather than the reported 28,223 KSEK. Where to see it: Year-end report 2026 or annual report 2026 (28 April 2027) income statement; UPSALE-AIRA-2026 p16 for the pro forma base.
- Subscription share of net sales falls further below the Q3 2026 level of 92.4% while accrued expenses and prepaid income keep falling, showing billings slowing. Where to see it: Year-end report 2026 KPI summary and balance sheet; UPSALE-Q3-2026 p11 and p8.
- The Tax Agency takes a position that the Aira distribution does not qualify for Lex ASEA exemption, or the group discloses a tax charge linked to it. Where to see it: Tax Agency position statement referenced in the record's unknowns; not in the cited pages (UNKNOWN location).
- New long-term financial goals published with the year-end report drop ARR growth as a target and rely only on EBITDAC. Where to see it: Year-end report 2026 (17 February 2027) financial goals section; UPSALE-Q3-2026 p3 for the promised goals.

## Monitoring (Step 12)

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Growth language: year-end letter vs Q3 letter | Q3 letter: 'Our long term ambition is to increase ARR-growth'; the ARR growth figure of 4.7% printed in the Q3 report. | Year-end letter: 'the conditions for continued acceleration in revenue growth are clearly in place'. | open |
| AI wording | Q3 letter: 'AI has not slowed our growth', with AI cited as part of cost control. | Q3 letter: 'the market is still hesitant' and a 'slow business environment in our key segments'. | open |
| Dividend wording | Year-end letter: 'prioritize growth over dividends'. | Year-end letter: 'The board will propose a dividend of SEK 0.75 per share', which the AGM did not pay in cash. | open |
| Balance-sheet wording | Q3 letter: 'in a very strong position financially, debt free'; net cash of MSEK 36.4. | Q3 balance sheet prints long-term lease liabilities of 1,332 KSEK and no current lease line. | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Net cash (net debt at or below zero) | `net_debt` | <= 0.00 MSEK | - | year | open |  |
| Free cash flow at least the FY2025 level | `free_cash_flow` | >= 15.94 MSEK | - | year | open |  |
| Operating income at least the FY2025 reported level | `operating_income` | >= 28.22 MSEK | - | year | open |  |
| Earnings per share in a quarter at least the Q4 2025 level | `earnings_per_share` | >= 0.34 SEK | - | quarter | open |  |

Triggers:

- report, 2027-02-17
- rerun, 2027-02-17
- price_below, SEK 25

## Decision for the owner

Step 9 stopped: decision price SEK 25.00 against SEK 25.40 on 2026-12-04. Decide whether Upsales goes on the watchlist with a price trigger and a rerun after the report on 2027-02-17.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Upsales, close 2026-12-04
- FULL-RUN-2026-12-07c (other): Upsales full run (claude-haiku-5-5, full-run-v3), 2026-12-07
- BORSDATA-REPORTS (borsdata_api): Börsdata fiscal years, Upsales, after corrections
- UPSALE-YE2025 (company_pdf): Upsales Technology AB (publ) Year-end report Q4 2025 <https://storage.mfn.se/1f08b83d-e487-412e-a32d-f289b1d653f7/year-end-report-q4-2025.pdf>
- UPSALE-Q3-2026 (company_pdf): Upsales Technology AB (publ) Interim report Q3 2026 <https://storage.mfn.se/3f7727f4-d7f7-484a-8f17-fdccb8adc90f/interim-report-q3-2026.pdf>
- UPSALE-Q2-2026 (company_pdf): Upsales Technology AB (publ) Interim report Q2 2026 <https://storage.mfn.se/4883b8ac-7fec-4150-b8e8-04c90578dc3f/interim-report-q2-2026.pdf>
- UPSALE-AIRA-2026 (company_pdf): Upsales Technology AB (publ) Information brochure on the distribution of Aira, AGM 2026 <https://www.upsales.com/contentassets/0a23ad209b9e4e7bb922f94224183d23/information-brochure--suggested-distribution-of-shares-in-aira-agm-2026.pdf>
- UPSALE-AGM-2026 (company_pdf): Upsales Technology AB (publ) Report from the annual general meeting on 15 May 2026 <https://storage.mfn.se/7b07ef07-4b58-4335-9098-a4b73fe418c7/report-from-the-annual-general-meeting-of-upsales-technology-ab-on-15-may-2026.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
