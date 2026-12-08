# Upsales (UPSALE)

Record `UPSALE-2026-12-07` (schema 0.5.0). Analysis date 2026-12-07, data cutoff 2026-12-07.
Price used: SEK 25.40 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `e9923b9df4`, workbook `companies/UPSALE/runs/2026-12-07/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | The input price is dated 2026-12-04 and was not checked against another market source. The earnings base changed: Aira was distributed to investors on 22 May 2026 and is consolidated only up to 21 May 2026 (UPSALE-Q3-2026 p4), while FY2025 EPS of 1.33 SEK (UPSALE-YE2025 p8) includes it. Trailing ARR growth fell to 4.7% (UPSALE-Q3-2026 p1). There is reason to think the price may not reflect a comparable earnings base, so the run continues. |
| 2 | conditional | Drivers are ARR net additions (Q4 2025 change 5,291 KSEK, YE p12; Q3 2026 change 578 KSEK, Q3 p11), subscription share (95.0% FY2025, YE p12; 92.4% Q3 2026, Q3 p11), capitalised development (17,057 KSEK in FY2025, YE p8) and personnel cost (67 employees at YE2025, YE p6; 48 at Q3 2026, Q3 p4). Operating leverage on subscription revenue is high, but reported EBIT moves with capitalisation and headcount. ARR is measurable by outsiders, so there is no binary stop. |
| 3 | conditional | Subscription CRM with ARR of 154,593 KSEK at Q3 2026 (Q3 p11) and a 95.0% recurring share in FY2025 (YE p12). Moat and pricing power are not evidenced in the pack; the AI and European data-sovereignty advantages are management assertions (YE p3). Book equity is 16,967 KSEK (Q3 p8). Returns on that equity are high, but dividends exceeded net income in FY2025 (YE p11, p8). Persistence of returns cannot be confirmed from the pack. |
| 4 | conditional | Management admits 'some lack of execution and focus in sales and marketing' and strong competition (Q3 p2). The year-end letter said growth would increase through 2026 (YE p3); TTM ARR growth then fell to 4.7% (Q3 p1). The Q3 letter calls 11% growth 'organic' while the comparatives include Aira (Q3 p2, p4). EBITDAC is planned as the primary metric for 2027 with no printed definition (Q3 p2). A new CEO took office 31 July 2026 (Q3 p6) and CEO warrant deadlines were extended (Q3 p6). The reported statements are consistent across reports, but the framing changes. |
| 5 | conditional | No borrowings are printed; non-current lease liabilities are 1,332 KSEK (Q3 p8). Accrued expenses and prepaid income of 61,345 KSEK exceed cash of 36,371 KSEK (Q3 p8), so a fall in bookings would unwind customer prepayments against cash. Customer and product concentration are not printed. The model is single-product software and the sales cycle depends on the business climate (Q3 p2). No single event is shown to permanently destroy the equity; the watch item is the deferred-revenue unwind. |
| 6 | conditional | Base sales growth is an ASSUMPTION between TTM ARR growth of 4.7% (Q3 p1) and FY2025 net sales growth of 5.0% (YE p12). Forward growth is net of the Aira deconsolidation, whose contribution is UNKNOWN (Q3 p4), so the sales path is uncertain. The main drivers are sales growth, EBIT margin and exit P/E; net financial cost and dividend growth are secondary. Probabilities of 0.3, 0.5 and 0.2 are judgements. Macro flags are kept out of the base case. |
| 7 | conditional | Incremental margin is an ASSUMPTION of 0.5. Operating leverage is high on subscription revenue, but reported EBIT depends on the capitalised share of development (17,057 KSEK, YE p8) and on headcount (48 employees, Q3 p4). Changes in capitalisation or in the Aira base move EBIT more than sales. The model computes the sensitivities; the margin and exit-multiple sensitivities matter most for this company. |
| 8 | conditional | FY2025 operating cash flow of 35,205 KSEK (YE p11) exceeded net income of 22,455 KSEK (YE p8). But 17,057 KSEK of capitalised development sits in investing cash flow (YE p11) and exceeds depreciation and impairment of 10,380 KSEK (YE p8). Jan-Sep 2025 capitalised development is 8,202 KSEK in the income statement (Q3 p7) but 12,184 KSEK in cash flow (Q3 p10), which is unexplained. Q3 2026 includes 1.6 MSEK of non-recurring partner income (Q3 p2). The parent company revaluation of 100,000 KSEK (Q3 p14) has no printed group effect. |
| 9 | stop (valuation) | Weighted value SEK 21.61 and decision price SEK 18.40 after a 15% margin, against SEK 25.40. |
| 10 | pass | Red team complete (separate call, fresh context): Against the business: recurring growth is slowing. TTM ARR growth is 4.7% at Q3 2026 against 7.8% for 2025, and the Q3 ARR change of 578 KSEK compares with 1,047 KSEK a year earlier. Reported net sales growth of 10.9% rests on a mixed base: 1.6 MSEK of non-recurring partner income, services, a subscription share that fell to 92.4% from 95.9%, and Aira in the comparatives. Margin gains are partly seasonal (management's own word), are helped by capitalised development booked as income, and may be tied to the Aira deconsolidation. The proposed dividend of 0.75 SEK is below the 1.50 SEK prior-year figure, and FY2025 cash paid exceeded net income. Against the base scenario: it needs an exit EBIT margin of 0.20 against a printed 18.6%, sales growth of 0.04 a year on an unresolved sales base, and flat dividends. Management's expected acceleration is not visible. The weighted value of 21.61 is below the 25.4 price. Counter-case: Q3 is seasonally weak for ARR, ARR is above the prior-year figure, cash of 36,371 KSEK carries no borrowings, and the bear's sales decline sits oddly with positive ARR growth. |
| 12 | pass | Checks and triggers are listed under monitoring. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 0.78 | pe 9x | 7.00 |
| base | 50% | 1.69 | pe 13x | 20.19 |
| bull | 20% | 2.96 | pe 18x | 47.06 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 140.2000 | 177.9000 | 222.6000 |
| EBIT margin, exit year (decimal) | 0.1200 | 0.2000 | 0.2800 |
| Net financial cost, exit year (millions) | 0.2800 | -0.3600 | -0.4500 |
| Cumulative dividends per share to exit (per share) | 1.0800 | 1.5000 | 1.7400 |

## Valuation

- Weighted value: SEK 21.61
- Required return: 8.0%
- Margin of safety: 15%
- Decision price: SEK 18.40 (rounded to 0.10)
- The price used (SEK 25.40) is above the decision price.
- Margin of safety rationale: Flat 15%, the default in config/valuation.yaml.
  - uncertainty: Largest uncertainties: the Aira contribution and the value distributed; the EBITDAC definition; the ARR trajectory after Q3 2026; the dividend reconciliation. Decision for the owner once these are resolved: whether to act on the model's decision price.
  - irreversibility: The Aira distribution is complete and cannot be undone. Loss of customers would remove prepaid revenue that takes time to rebuild. A dividend cut would be a one-way signal to investors.
  - information asymmetry: Management and insiders see churn, pipeline and the Aira value more clearly than the pack shows. The company publishes no churn figure and the CEO has held the role only since 31 July 2026 (Q3 p6). Outsiders see ARR and quarterly lines only.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.69 | x | Operating leverage: incremental margin 50.0% / current EBIT margin 18.6% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2.50 | x | Operating leverage at the base exit-year margin: incremental margin 50.0% / 20.0% |
| gamma | net_sales | 3.32 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 2.33 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.47% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 2.17% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 4.95% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 4.35% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 22.29 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 21.61) |
| rho | required_return | -1.82% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- EU-US data framework stability and US CLOUD Act exposure (political): Management cites a sovereignty tailwind (YE p3). Not in the base case; the bear case assumes no sovereignty premium. Not forced into the base.
- Swedish tax treatment of the Aira distribution (described as Lex ASEA, Q3 p2) (regulatory): The distribution happened on 22 May 2026 (Q3 p4). Tax status is not printed (UNKNOWN). Not modelled separately.
- Union negotiation of the December 2025 product reorganisation (about 14 positions) (legal): Negotiated with the union (YE p7). Cost effect is reflected in the base EBIT margin; no separate scenario.

## Key facts and claims

- net_sales, FY2025: 152031 SEK thousands [UPSALE-YE2025 p8]
- net_sales, FY2024: 144769 SEK thousands [UPSALE-YE2025 p8]
- operating_income, FY2025: 28223 SEK thousands [UPSALE-YE2025 p8]
- capitalised_development_costs, FY2025: 17057 SEK thousands [UPSALE-YE2025 p8]
- depreciation_amortisation_impairment, FY2025: -10380 SEK thousands [UPSALE-YE2025 p8]
- net_income, FY2025: 22455 SEK thousands [UPSALE-YE2025 p8]
- earnings_per_share, FY2025: 1.33 SEK units [UPSALE-YE2025 p8]
- cash_flow_from_operating_activities, FY2025: 35205 SEK thousands [UPSALE-YE2025 p11]
- dividend_paid, FY2025: -25258 SEK thousands [UPSALE-YE2025 p11]
- dividend_per_share, FY2025: 0.75 SEK units [UPSALE-YE2025 p6]
- arr_end_of_period, FY2025: 153009 SEK thousands [UPSALE-YE2025 p12]
- net_sales, Q3-2026: 42308 SEK thousands [UPSALE-Q3-2026 p7]
- operating_income, Q3-2026: 16388 SEK thousands [UPSALE-Q3-2026 p7]
- net_income, Q3-2026: 13057 SEK thousands [UPSALE-Q3-2026 p7]
- earnings_per_share, Q3-2026: 0.78 SEK units [UPSALE-Q3-2026 p7]
- ebitda, Q3-2026: 19489 SEK thousands [UPSALE-Q3-2026 p11]
- arr_end_of_period, Q3-2026: 154593 SEK thousands [UPSALE-Q3-2026 p11]
- shares, Q3-2026: 16838375 units [UPSALE-Q3-2026 p7]
- cash, 2026-09-30: 36371 SEK thousands [UPSALE-Q3-2026 p8]
- lease_liabilities_noncurrent, 2026-09-30: 1332 SEK thousands [UPSALE-Q3-2026 p8]
- accrued_expenses_and_prepaid_income, 2026-09-30: 61345 SEK thousands [UPSALE-Q3-2026 p8]
- total_equity, 2026-09-30: 16967 SEK thousands [UPSALE-Q3-2026 p8]
- employees, Q3-2026: 48 units [UPSALE-Q3-2026 p4]
- FACT: The price is SEK 25.4 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: FY2025 net sales 152,031 KSEK (FY2024: 144,769 KSEK), operating profit 28,223 KSEK, net income 22,455 KSEK, EPS 1.33 SEK. [UPSALE-YE2025 p8]
- FACT: Total operating income of 169,390 KSEK includes capitalised development costs of 17,057 KSEK. Depreciation and impairment is printed as -10,380 KSEK. Capitalised development is booked as income, so reported EBIT includes it. [UPSALE-YE2025 p8]
- INFERENCE: In FY2025 capitalised development exceeded depreciation and impairment, and the spend sits in investing cash flow, not operating cash flow. Reported EBIT and operating cash flow therefore differ by the capitalised amount. [UPSALE-YE2025 p11]
- FACT: ARR 154,593 KSEK at 30 Sep 2026; ARR growth TTM 4.7% (Q3 p1). ARR growth 7.8% for 2025 (YE p12). ARR change Q3 2026 578 KSEK vs 1,047 KSEK in Q3 2025 (Q3 p11). [UPSALE-Q3-2026 p11]
- FACT: Year-end letter: 'We expect revenue growth rates to increase further throughout 2026' and 'conditions for continued acceleration in revenue growth are clearly in place'. [UPSALE-YE2025 p3]
- INFERENCE: ARR growth TTM is 4.7% at Q3 2026 against 7.8% at year-end 2025. The acceleration in the year-end letter is not visible in ARR through Q3 2026. Q3 net sales growth of 10.9% (Q3 p7) is a revenue measure, not ARR. The CEO letter calls 11% growth 'organic', but p4 says prior-period comparatives include Aira for full periods; that label cannot be reconciled because the Aira revenue in that quarter is not printed. [UPSALE-Q3-2026 p2]
- FACT: CEO letter: Q3 2026 includes non-recurring income from one partnership of 1.6 MSEK, and Q3 margins are higher than other quarters because vacation periods lower personnel cost. The letter calls the 46% EBITDA margin the highest ever in a quarter. [UPSALE-Q3-2026 p2]
- FACT: Subscription revenue share of net sales: 92.4% in Jul-Sep 2026 vs 95.9% in Jul-Sep 2025 (Q3 p11); 95.0% for FY2025 (YE p12). [UPSALE-Q3-2026 p11]
- FACT: CEO letter: EBITDAC will be the primary earnings metric for 2027; no definition is printed in the report. Johan Kallblad took office as CEO on 31 July 2026, succeeding the founder. [UPSALE-Q3-2026 p6]
- FACT: The extraordinary general meeting of 22 September 2026 resolved a CEO warrant programme of up to 348,132 warrants (approximately 2.1 percent dilution), subscription at 200 percent of the VWAP for 10-24 September 2026. On 7 October 2026 the Board extended transfer deadlines; transfer at market value no later than 26 October 2026. [UPSALE-Q3-2026 p6]
- FACT: Proposed FY2025 dividend is 0.75 SEK per share vs 1.50 SEK last year (YE p4, p6). FY2025 dividend paid 25,258 KSEK (YE p11) against net income of 22,455 KSEK (YE p8). [UPSALE-YE2025 p6]
- INFERENCE: Dividends paid in FY2025 exceeded net income, and cash fell from 47,434 KSEK to 36,965 KSEK (YE p9, p11). Earnings did not cover the payout in that year. [UPSALE-YE2025 p11]
- UNKNOWN: Jan-Sep 2026 dividend paid 17,229 KSEK (Q3 p10) and dividend in changes in equity 23,144 KSEK (Q3 p9). Neither is reconciled to the 0.75 SEK per share proposal; the payment amount, record date and approval are not printed in the pack. [UPSALE-Q3-2026 p10]
- FACT: The AGM 2026 is printed as 23 April 2026 in the year-end report (YE p6). The Q3 report says the AGM on 15 May 2026 decided a warrant programme (Q3 p5). The reason for the change is not printed. [UPSALE-Q3-2026 p5]
- FACT: Capitalised development for Jan-Sep 2025 is 8,202 KSEK in the income statement (Q3 p7) and investments in intangible assets 12,184 KSEK in cash flow (Q3 p10). FY2025 and Jan-Sep 2026 figures agree between the two statements. The Jan-Sep 2025 difference is not explained. [UPSALE-Q3-2026 p10]
- FACT: Parent company: shares in group companies 129,232 KSEK at 30 Sep 2026 vs 29,232 KSEK (Q3 p13). Changes in equity show a revaluation of 100,000 KSEK, a bonus issue of 100,000 and a reduction of share capital of -100,000 (Q3 p14). No group-level effect is printed. [UPSALE-Q3-2026 p14]
- FACT: Cash 36,371 KSEK and long-term lease liabilities 1,332 KSEK at 30 Sep 2026; no borrowings line is printed (Q3 p8). The report defines net cash as cash minus interest-bearing liabilities excluding lease liabilities (Q3 p16). [UPSALE-Q3-2026 p8]
- INFERENCE: Accrued expenses and prepaid income of 61,345 KSEK (Q3 p8) exceed cash of 36,371 KSEK (Q3 p8). Cash is economically tied to customer prepayments, though no customer-cash line is printed. Net cash is left out of the valuation for that reason. [UPSALE-Q3-2026 p8]
- INFERENCE: Model input history shows 2025 revenues of 169.39 MSEK. This equals printed total operating income (169,390 KSEK, YE p8), not net sales (152,031 KSEK, YE p8). Scenario growth is stated from net sales; a sourced correction is needed before the sales base is used. [UPSALE-YE2025 p8]
- ASSUMPTION: Probabilities 0.3 / 0.5 / 0.2, exit P/E 9 / 13 / 18 and EBIT margins 0.12 / 0.20 / 0.28 are judgements, not sourced figures. Tax rate and share count follow model defaults; the printed weighted average is 16,838,375 shares (Q3 p7). [UPSALE-Q3-2026 p7]
- INFERENCE: Net cash: not added. Cash of 36,371 KSEK (Q3 p8) is set against accrued expenses and prepaid income of 61,345 KSEK (Q3 p8), and the scenarios pay dividends from the same cash. Customer or restricted cash is not printed, so adding the balance could double-count it. [FULL-RUN-2026-12-07]
- ASSUMPTION: Scenario growth, margins, multiples, dividends and probabilities are the model's estimates. [FULL-RUN-2026-12-07]

## Unknowns

- Aira revenue and EBIT for FY2025, for Jul-Sep 2025 and for the period before the 22 May 2026 distribution. How to find out: Distribution circular, the 2026 annual report note on discontinued or divested operations, or a company answer via the IR contact on Q3 p5.
- Market value of the Aira shares distributed per Upsales share, and whether the input price is after the distribution. How to find out: The distribution announcement of 22 May 2026 and the price adjustment history of the share.
- Definition of EBITDAC and whether it excludes capitalised development costs. How to find out: Year-end report 2026 (due 17 February 2027, Q3 p5) or company metric definitions.
- Payment amount, record date and approval of the FY2025 dividend of 0.75 SEK per share. The 17,229 KSEK paid in Jan-Sep 2026 (Q3 p10) and the 23,144 KSEK equity dividend (Q3 p9) are not reconciled to it. How to find out: Minutes of the AGM 2026 and the dividend notice; the year-end report 2026.
- Date of the AGM 2026: 23 April 2026 in the year-end report (YE p6) and 15 May 2026 in the Q3 report (Q3 p5). How to find out: AGM 2026 notice and minutes.
- Churn rate and gross retention. The year-end letter says churn declined (YE p3) but no figure is printed. How to find out: The updated investment case the company publishes on its website (YE p4) and the annual report 2026.
- Customer concentration, top-customer share and geographic split of revenue. How to find out: The annual report 2025 risk section, which is not in the pack.
- Whether any cash is customer-funded or restricted (no customer_cash line is printed), and the split of current lease liabilities (not printed, Q3 p8). How to find out: Year-end report 2026 notes on prepaid income, leases and restricted cash.
- Non-recurring partner income beyond the 1.6 MSEK stated in Q3 2026, and the reason the subscription share fell to 92.4% (Q3 p11). How to find out: The Q4 2026 report revenue split between subscription and services.
- Whether the CEO warrants were transferred after the 26 October 2026 deadline, and at what price. How to find out: A company announcement after 26 October 2026 or the year-end report 2026.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-haiku-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Against the business: recurring growth is slowing. TTM ARR growth is 4.7% at Q3 2026 against 7.8% for 2025, and the Q3 ARR change of 578 KSEK compares with 1,047 KSEK a year earlier. Reported net sales growth of 10.9% rests on a mixed base: 1.6 MSEK of non-recurring partner income, services, a subscription share that fell to 92.4% from 95.9%, and Aira in the comparatives. Margin gains are partly seasonal (management's own word), are helped by capitalised development booked as income, and may be tied to the Aira deconsolidation. The proposed dividend of 0.75 SEK is below the 1.50 SEK prior-year figure, and FY2025 cash paid exceeded net income. Against the base scenario: it needs an exit EBIT margin of 0.20 against a printed 18.6%, sales growth of 0.04 a year on an unresolved sales base, and flat dividends. Management's expected acceleration is not visible. The weighted value of 21.61 is below the 25.4 price. Counter-case: Q3 is seasonally weak for ARR, ARR is above the prior-year figure, cash of 36,371 KSEK carries no borrowings, and the bear's sales decline sits oddly with positive ARR growth.

Challenges:

- INFERENCE: The record says model input history carries 2025 revenue of 169.39 MSEK. That equals total operating income of 169,390 KSEK, not net sales of 152,031 KSEK (UPSALE-YE2025 p8). The record says a sourced correction is needed before the sales base is used, but it does not show which base feeds the exit net_sales_m values of 140.2, 177.9 and 222.6. Those values cannot be traced to a stated base from the input, so the sales driver may sit on an unverified base. [UPSALE-YE2025 p8]
- FACT: Two monitoring checks already read below their limit on the latest printed figures: ARR growth TTM 4.7% against a limit of 5.0, and Q3 subscription share 92.4% against 93.0. Both are marked 'open' because they test annual periods, yet step 12 is marked pass. The CEO letter prints 'ARR-growth was 5% year over year' (Q3 p2), so the TTM check depends on rounding the record does not discuss. Several cited pages (Q3 p1, p9, p13, p16; YE p4, p9) are not in the input, so those claims cannot be checked. [UPSALE-Q3-2026 p2]
- INFERENCE: The margin rationale says headcount fell 'from 69 to 48' and cites YE p6. YE p6 prints 67 (70) at year-end 2025; 69 is the 30 September 2025 comparative in Q3 p4. Whether the 48 excludes Aira staff after the 22 May 2026 distribution is UNKNOWN in the input. The base EBIT margin of 0.20 is justified mainly by this fall, and it sits above the printed FY2025 margin of 18.6% (YE p12). The cost cause is weaker than the record states. [UPSALE-YE2025, UPSALE-Q3-2026 p6]
- INFERENCE: The record sets 25,258 KSEK, labelled FY2025 dividend paid, against FY2025 net income of 22,455 KSEK. The same 25,258 appears in the Jan-Dec 2024 column (YE p11), when net income was 18,481 (YE p8). Which fiscal year each payment relates to is UNKNOWN in the input, so the test compares 2025 cash with 2025 profit. The proposed 0.75 SEK is below the 1.50 SEK prior-year figure cited to YE p4, which is not in the input. The base keeps dividends flat at 0.75. Jan-Sep 2026 shows 17,229 KSEK paid (Q3 p10), 23,144 KSEK in equity (Q3 p9, not in input) and a parent dividend of 26,513 KSEK (Q3 p14), unreconciled. [UPSALE-YE2025, UPSALE-Q3-2026 p11]
- INFERENCE: The record treats the 10.9% Q3 net sales growth as contradicted by Aira in the comparatives but never states the direction of the bias. Aira is in the Jul-Sep 2025 comparative and out of Jul-Sep 2026 (Q3 p4). The sign of the distortion depends on Aira revenue, which is UNKNOWN. The record's own step-1 gate says FY2025 EPS includes Aira, so the monitoring limit on FY2026 net sales will move with the deconsolidation, not only with operations. The CEO letter makes EBITDAC the primary metric for 2027 (Q3 p2); the record cites p6 for that, which is a citation error, and no definition is printed. [UPSALE-Q3-2026, UPSALE-YE2025 p4]
- INFERENCE: Capitalised development of 17,057 KSEK is booked as operating income inside EBIT of 28,223 KSEK, and the spend sits in investing cash flow (YE p8, p11). Capitalising more therefore lifts both reported EBIT and operating cash flow. The monitoring pair (operating cash flow at least 35,205 KSEK; capitalised development at most 17,057 KSEK) can be met by capitalising more. The record flags Jan-Sep 2025 (8,202 vs 12,184 KSEK, Q3 p7, p10) as unexplained, but FY2024 also differs: 7,128 KSEK in the income statement vs 8,612 KSEK in investing (YE p8, p11). The mismatch is not a one-off. [UPSALE-YE2025, UPSALE-Q3-2026 p8]
- INFERENCE: Net sales growth (10.8% in Q4 2025, YE p3; 10.9% in Q3 2026, Q3 p4 and p11) runs ahead of TTM ARR growth of 4.7%. Subscription share fell from 95.9% to 92.4% (Q3 p11). The year-end letter says services revenue contributed meaningfully in Q4 (YE p3), and Q3 includes 1.6 MSEK of non-recurring partner income (Q3 p2). The base's 0.04 sales growth sits between the two measures, so it leans on the more flattering one. ARR was 154,593 KSEK at 30 Sep 2026 against 153,009 at year-end 2025, and Q4 2025 supplied 5,291 of the 11,127 KSEK FY2025 ARR change. Counterpoint: management says Q3 is the slowest quarter for ARR (Q3 p2). [UPSALE-Q3-2026, UPSALE-YE2025 p11]
- INFERENCE: The bull's 18 exit P/E is justified by 're-accelerating ARR', which the input does not show: TTM ARR growth is 4.7% and the Q3 ARR change of 578 KSEK is below 1,047 KSEK a year earlier (Q3 p11). Per-share values use 16,838,375 shares (Q3 p7) and ignore four outstanding warrant programmes, which show no dilutive effect only because subscription prices exceed the average share price (Q3 p5); that dilution would rise in the bull case. Net cash of 36,371 KSEK, printed by the company (Q3 p11), is excluded on an unprinted customer-cash argument, which lowers value. The vega sensitivity shows that moving weight into the tails raises weighted value, so the bull's size matters. [UPSALE-Q3-2026 p5]

- Weakest assumption: The base-case exit EBIT margin of 0.20 is sustained on a sales base that is not yet verified and after the Aira distribution. It sits above the printed FY2025 margin of 18.6% (YE p12) and below the Q3 2026 margin of 38.7%, which management calls seasonal (Q3 p2). Its main support is a headcount fall that the record dates to the wrong report and whose cause may be the Aira distribution. Capitalised development lifts EBIT by an amount the base does not separate, and the sales base is unresolved. This margin feeds EPS in all three scenarios. How to test it: Bridge FY2025 EBIT to the 2026 run-rate, showing capitalised development, Aira and the 1.6 MSEK partner income separately. Ask the company (IR contact, Q3 p5) whether the 48 employees exclude Aira staff. Check the sensitivity units: values are labelled '% per step' and no exit-multiple sensitivity is printed.
- Scenario probabilities: should change (more bear). Base: margin 0.20 is above the printed FY2025 18.6% and rests on a headcount fall whose reference year is wrong and whose cause may be the Aira distribution; dividends are flat despite the cut already proposed. Bull: the 18 exit P/E is tied to re-accelerating ARR, which the input does not show (4.7% TTM, Q3 ARR change below prior year). Bear is not soft: a 0.12 margin against 18.6% and a shrinking sales path are real downside, so it stays. Its sales decline sits oddly with positive ARR, so it may be harsh on sales, but the input does not show it is overstated. Shift weight from base and bull toward bear; the size is for the owner.

What would end the thesis:

- Year-end 2026 report shows ARR growth below the 5.0 monitoring limit and a Q4 2026 ARR change at or below the Q4 2025 change of 5,291 KSEK, contradicting the year-end letter's acceleration claim. Where to see it: Year-end report 2026 (due 17 February 2027, Q3 p5), KPI summary ARR lines, same layout as YE p12.
- Proposed FY2026 dividend below 0.75 SEK per share, or no dividend proposed. Where to see it: Year-end report 2026, proposed appropriation of profit (layout of YE p6) and financing cash flow lines (layout of YE p11).
- Full-year 2026 subscription revenue share printed below the 93.0 monitoring limit, showing the Q3 2026 reading of 92.4% is not seasonal. Where to see it: Year-end report 2026 KPI summary (layout of YE p12); Q3 2026 reading on Q3 p11.
- A company answer on Aira revenue shows net sales excluding Aira growing at or below the 4.7% TTM ARR growth, so the 10.9% reported growth is not the recurring trend. Where to see it: Aira periods in Q3 p4; IR contact on Q3 p5; distribution circular (source not in input).
- Year-end 2026 EBIT margin, with capitalised development shown separately, falls below the base exit margin of 0.20 once Aira is out for the full year. Where to see it: Year-end report 2026 income statement (layout of YE p8) and EBIT margin line in the KPI summary (layout of YE p12).

## Monitoring (Step 12)

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| 'organic' revenue growth of 11% (Q3 p2) | Net sales growth of 10.9% is printed for Jul-Sep 2026 (Q3 p7). | Prior-period comparatives include Aira for full periods, and Aira is excluded from Jul-Sep 2026 after the 22 May 2026 distribution (Q3 p4). | open |
| 'the highest margin ever in a quarter' (Q3 p2) | EBITDA margin of 46.1% is printed for Jul-Sep 2026 (Q3 p11). | The same letter says Q3 margins are higher than other quarters because vacations lower personnel cost (Q3 p2). | open |
| 'continued acceleration in revenue growth' (YE p3) | Net sales growth of 10.9% in Jul-Sep 2026 (Q3 p7). | ARR growth TTM of 4.7% at Q3 2026 against 7.8% for 2025 (Q3 p1; YE p12). | open |
| 'Churn rates have continued to decline' (YE p3) | The Q4 2025 ARR change of 5,291 KSEK was the strongest quarterly contribution in three years (YE p3, p12). | The Q3 2026 ARR change of 578 KSEK is below the 1,047 KSEK of Jul-Sep 2025 (Q3 p11). | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| ARR growth, trailing twelve months | `ARR growth TTM, Q3 p1 and YE p12 KPI` | >= 5 percent | - | year | open |  |
| Subscription revenue share of net sales | `KPI summary, Subscription revenue (%) of total net sales, Q3 p11 and YE p12` | >= 93 percent | - | year | open |  |
| Cash flow from operating activities | `Cash flow statement, Cash flow from operating activities, YE p11` | >= 35205 thousands SEK | - | year | open |  |
| Capitalised development costs | `Income statement, Capitalised development costs, YE p8` | <= 17057 thousands SEK | - | year | open |  |
| Net sales | `Income statement, Net sales, YE p8` | >= 152031 thousands SEK | - | year | open |  |

Triggers:

- report, 2027-02-17
- rerun, 2027-02-17
- price_below, SEK 18.40

## Decision for the owner

Step 9 stopped: decision price SEK 18.40 against SEK 25.40 on 2026-12-04. Decide whether Upsales goes on the watchlist with a price trigger and a rerun after the report on 2027-02-17.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Upsales, close 2026-12-04
- FULL-RUN-2026-12-07 (other): Upsales full run (claude-haiku-5-5, full-run-v1), 2026-12-07
- BORSDATA-REPORTS (borsdata_api): Börsdata fiscal years, Upsales, after corrections
- UPSALE-YE2025 (company_pdf): Upsales Technology AB (publ) Year-end report Q4 2025 <https://storage.mfn.se/1f08b83d-e487-412e-a32d-f289b1d653f7/year-end-report-q4-2025.pdf>
- UPSALE-Q3-2026 (company_pdf): Upsales Technology AB (publ) Interim report Q3 2026 <https://storage.mfn.se/3f7727f4-d7f7-484a-8f17-fdccb8adc90f/interim-report-q3-2026.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
