# Nordrest (NREST)

Record `NREST-2026-12-07` (schema 0.5.0). Analysis date 2026-12-07, data cutoff 2026-12-07.
Price used: SEK 270 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `e9923b9df4`, workbook `companies/NREST/runs/2026-12-07/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | Reason to test the market price: organic growth slowed to 11.8% in Q2 2026 from 26.7% a year earlier (NREST-Q2-2026 p2), after a Q4 2025 Defence-driven peak with 43.0% organic growth (NREST-YE2025 p1). The record does not show the price is wrong; it shows the growth the price may assume is uncertain. |
| 2 | pass | Drivers: Defence volumes tied to NSPA/MRE orders that vary between quarters (NREST-YE2025 p3; NREST-Q2-2026 p3); public contract wins and losses (Sjukhus & Äldreomsorg -8.9% in Q2 2026, NREST-Q2-2026 p2); customer-mix shift toward higher-margin groups (NREST-YE2025 p3); raw-material costs passed on through price adjustments (materials 1 177 342 in FY2025, NREST-YE2025 p8). Operating leverage looks limited: H1 2026 EBITA rose on volume with a kept margin (NREST-Q2-2026 p5). No binary outcome is visible in the record. |
| 3 | conditional | Printed R12 return on capital employed 79.3% and return on equity 99.6% at 2025-12-31 (NREST-YE2025 p16), on a small equity base. Contract foodservice EBITA margins are about 10 to 12 percent (NREST-Q2-2026 p1); working capital is heavy (inventory 193 220 and receivables 160 324 at 2026-06-30, NREST-Q2-2026 p9). The moat rests on contract access and natural guest flows (NREST-YE2025 p4); the record cannot show public contracts renew on current terms. Not a quality stop. |
| 4 | conditional | Disclosures are reconciled and explained, which supports trust, but: FY2025 net sales were restated from 2 545 186 to 2 575 561 (NREST-Q2-2026 p2); finance costs of 11.7 MSEK and earnout revaluation were moved to equity (NREST-YE2025 p7); a related-party property purchase from a vendor controlled by the CEO was approved at an extraordinary general meeting (NREST-YE2025 p6); no numeric guidance is printed. Not a management stop on the record. |
| 5 | conditional | Net debt printed at -109 970 at 2026-06-30, i.e. net cash (NREST-Q2-2026 p2). Outside net debt: other provisions 124 491, which include the Orifo earnout (split not printed), and minority equity 115 580 (NREST-Q2-2026 p9); lease liabilities are not separately printed. Defence net sales 1 157 953 of 2 545 186 in FY2025 (NREST-YE2025 p2) show concentration. Loss of an NSPA-linked contract would hit earnings; the record shows no single event that would destroy the equity. |
| 6 | pass | Three drivers: net sales growth, EBIT margin and exit P/E; net financial cost and dividend growth are secondary. Bear, base and bull inputs are ASSUMPTIONS with probabilities 0.3, 0.5 and 0.2. No private facts are inferred. Conditional acquisitions (Albisabores, Orifo options) are not modelled as separate steps in base; the bull case includes Albisabores only as part of growth. |
| 7 | pass | Incremental margin set at 0.10 (ASSUMPTION): H1 2026 EBITA rose on volume with a kept margin (NREST-Q2-2026 p5), so incremental margin sits near the average, not far above it. EBIT margin and exit P/E are the largest sensitivities; net cash is small against the market capitalisation, so operating and multiple inputs carry most of the spread. The model computes the option-style measures; this text does not state them. |
| 8 | conditional | FY2025 operating cash flow 209 505 was below EBIT 265 619 after a working-capital outflow of -60 758 and tax paid of -54 014 (NREST-YE2025 p8, p10). H1 2026 operating cash flow was 175 948 (NREST-Q2-2026 p10). R12 operating cash flow at 2025-12-31 is printed as 263 525 in the year-end report and 241 561 in the Q2 report (NREST-YE2025 p2; NREST-Q2-2026 p2). Goodwill fell from 185 785 to 165 278 in H1 2026 without explanation (NREST-Q2-2026 p9). EBITA excludes amortisation of acquired intangibles (32 842 in FY2025, NREST-YE2025 p8). |
| 9 | stop (valuation) | Weighted value SEK 289.59 and decision price SEK 246.00 after a 15% margin, against SEK 270.00. |
| 10 | pass | Red team complete (separate call, fresh context): Against the business: organic growth was 11.8 percent in Q2 2026, down from 26.7 percent a year earlier. FY2025 was lifted by a Defence peak in Q4 2025 (Defence up 114.1 percent, about 91 points organic) tied to NSPA order timing that the company says varies between quarters. Defence is the largest customer group at 1 157 953 of 2 545 186. EBIT margin fell year to date (9.1 to 8.9), the public-sector group Sjukhus and Äldreomsorg fell 8.9 percent in Q2, and FY2025 operating cash flow was below EBIT after a working-capital outflow. H1 2026 cash flow was helped by lower receivables.  Against the base scenario: its 10 percent EBIT margin sits above the printed H1 2026 EBIT margin of 8.9 percent. Its 8 percent annual sales growth reproduces only over a longer period than the stated horizon. Its exit P/E of 15 has no printed anchor. The 15 percent margin of safety is a flat default, although the record's own drivers describe wide uncertainty. Net cash is excluded, but the Orifo earnout, the Albisabores acquisition and minority equity are not priced in any scenario. |
| 12 | pass | Checks and triggers are listed under monitoring. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 11.65 | pe 11x | 122.89 |
| base | 50% | 20.51 | pe 15x | 279.35 |
| bull | 20% | 32.07 | pe 20x | 565.26 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 2545.2000 | 3462.7000 | 4451.5000 |
| EBIT margin, exit year (decimal) | 0.0800 | 0.1000 | 0.1200 |
| Net financial cost, exit year (millions) | 12.7300 | 10.3900 | 8.9000 |
| Cumulative dividends per share to exit (per share) | 14.5400 | 18.3000 | 19.6400 |

## Valuation

- Weighted value: SEK 289.59
- Required return: 8.0%
- Margin of safety: 15%
- Decision price: SEK 246 (rounded to 1)
- The price used (SEK 270) is above the decision price.
- Margin of safety rationale: Flat 15%, the default in config/valuation.yaml.
  - uncertainty: Wide scenario spread: Defence volumes and order timing, margin mix, unexplained provision and goodwill movements, and the missing Q3 2026 balance sheet. Net cash depends on the 2026-06-30 balance sheet.
  - irreversibility: Loss of public-sector contracts and any goodwill impairment are hard to reverse. Orifo earnout and option mechanics are fixed by contract. The 2025 and 2026 reclassifications permanently change comparability of reported sales and EPS.
  - information asymmetry: Management knows the NSPA/MRE order pipeline, contract renewal status and the Orifo and Albisabores terms. Outsiders see quarterly aggregates and customer-group sales only.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 0.96 | x | Operating leverage: incremental margin 10.0% / current EBIT margin 10.4% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1 | x | Operating leverage at the base exit-year margin: incremental margin 10.0% / 10.0% |
| gamma | net_sales | 0.95 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 0.96 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.03% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 0.94% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 10.31% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 9.38% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 296.07 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 289.59) |
| rho | required_return | -1.83% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Defence and NATO procurement timing (NSPA MRE orders) (political): Not a binary in the base case; order timing is covered by the sales-growth and margin ranges in bear and bull. No separate event is modelled.
- Public-sector and municipal food-service procurement and re-tenders (regulatory): Treated as contract-loss variability inside the sales-growth and margin ranges; not a separate event.
- Raw material and energy prices (commodity): Company states costs are passed on through price adjustments (NREST-YE2025 p7); modelled through the EBIT margin range, not as a forced base-case shock.
- Orifo earnout and option mechanics, EBIT-linked (legal): Contract terms; payments after 2027 are a liability outside net debt. Not in scenario inputs; flagged for owner review.
- Currency (DKK, EUR, SEK translation and purchases in foreign currency) (other): Foreign operations in Finland and Denmark; FX effects are not separately printed. Not forced into the base case.

## Key facts and claims

- shares_diluted, 2026-06-30: 13005926 units [NREST-Q2-2026 p2]
- cash, 2026-06-30: 181013 SEK thousands [NREST-Q2-2026 p9]
- interest_bearing_debt_credit_institutions_noncurrent, 2026-06-30: 50531 SEK thousands [NREST-Q2-2026 p9]
- interest_bearing_debt_credit_institutions_current, 2026-06-30: 11910 SEK thousands [NREST-Q2-2026 p9]
- interest_bearing_debt_other_current, 2026-06-30: 8602 SEK thousands [NREST-Q2-2026 p9]
- dividend_per_share, FY2025: 8.50 SEK units [NREST-YE2025 p1]
- net_sales, FY2025: 2545186 SEK thousands [NREST-YE2025 p2]
- net_sales_restated, FY2025: 2575561 SEK thousands [NREST-Q2-2026 p2]
- operating_income, FY2025: 265619 SEK thousands [NREST-YE2025 p8]
- total_income, FY2025: 2596358 SEK thousands [NREST-YE2025 p8]
- profit_to_equity_holders, FY2025: 196076 SEK thousands [NREST-YE2025 p8]
- earnings_per_share, FY2025: 15.51 SEK units [NREST-YE2025 p2]
- weighted_average_shares, FY2025: 12641036 units [NREST-YE2025 p2]
- operating_cash_flow, FY2025: 209505 SEK thousands [NREST-YE2025 p10]
- operating_cash_flow_before_wc, FY2025: 270263 SEK thousands [NREST-YE2025 p10]
- tax_paid, FY2025: -54014 SEK thousands [NREST-YE2025 p10]
- net_debt, 2026-06-30: -109970 SEK thousands [NREST-Q2-2026 p2]
- defence_net_sales, FY2025: 1157953 SEK thousands [NREST-YE2025 p2]
- other_provisions, 2026-06-30: 124491 SEK thousands [NREST-Q2-2026 p9]
- equity_noncontrolling_interest, 2026-06-30: 115580 SEK thousands [NREST-Q2-2026 p9]
- equity_parent, 2026-06-30: 228824 SEK thousands [NREST-Q2-2026 p9]
- goodwill, 2026-06-30: 165278 SEK thousands [NREST-Q2-2026 p9]
- net_sales_q2, Q2-2026: 723289 SEK thousands [NREST-Q2-2026 p8]
- operating_income_q2, Q2-2026: 68836 SEK thousands [NREST-Q2-2026 p8]
- reclassified_finance_costs, FY2025: 11.70 SEK millions [NREST-YE2025 p7]
- FACT: The price is SEK 270 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Organic growth was 11.8% in Q2 2026 (Q2 2025: 26.7%) and 13.8% for H1 2026 (H1 2025: 17.9%). [NREST-Q2-2026 p2]
- FACT: Q4 2025 net sales rose 53.1%, of which organic 43.0%. The Defence customer group rose 114.1% in Q4 2025, with about 91 percentage points organic. [NREST-YE2025 p3]
- FACT: The Defence customer group had net sales of 1 157 953 (thousands SEK) in FY2025 out of total net sales of 2 545 186. [NREST-YE2025 p2]
- FACT: From Q2 2026 some income previously shown in other operating income is shown in net sales. Comparatives were restated; FY2025 net sales shown as 2 575 561. [NREST-Q2-2026 p2]
- FACT: Finance costs of 8.8 MSEK (2024) and 11.7 MSEK (2025) were reclassified; transactions with minority owners, interest effects and earnout revaluation are now booked against equity. The report says EBITA, cash flow and the net equity effect are unaffected. [NREST-YE2025 p7]
- FACT: The group acquired all shares of Nordrest Realestate Varberg AB (formerly TD Fastighet AB) from a vendor controlled by the CEO. It was approved at an extraordinary general meeting on 19 December 2025 on market terms. [NREST-YE2025 p6]
- FACT: An extraordinary general meeting on 19 December 2025 authorised the board to issue securities for up to 20 percent of the shares. [NREST-YE2025 p1]
- FACT: LTIP 2022/2027 has 280 000 warrants at 1:1, subscription price 22.90 SEK, ending 2027-03-31. [NREST-Q2-2026 p7]
- FACT: Orifo: 40 percent acquired in May 2025 for a fixed price of 40 MDKK plus an earnout (40 percent of 4.5x average EBIT over 20 MDKK in 2025-2027) paid after 2027. Provision 16.8 MDKK at 30 June 2025. Options for a further 40 percent and the final 20 percent. [NREST-Q2-2026 p13]
- FACT: The group signed a conditional agreement to acquire 51 percent of Albisabores, with 2025 sales of about 6.5 MEUR. [NREST-Q2-2026 p1]
- FACT: The AGM on 12 May 2026 approved a dividend of 8.50 SEK per share for 2025; dividends paid in H1 2026 were -108 170 (thousands SEK). [NREST-Q2-2026 p10]
- FACT: Sjukhus and Äldreomsorg fell 8.9% in Q2 2026. The CEO comment says the group takes over operations at Universitetssjukhuset i Linköping in September. The explanation of the fall is cut in the extracted text. [NREST-Q2-2026 p3]
- FACT: Shares are listed on Nasdaq First North Growth Market; the report footnote states the listing date as 23 May 2024, so the public financial history in the supplied reports is short. [NREST-YE2025 p14]
- INFERENCE: Basic outstanding shares were 12 725 926 and diluted outstanding shares 13 005 926 at 2026-06-30. The gap of 280 000 matches the LTIP warrant count printed on page 7. [NREST-Q2-2026 p2]
- INFERENCE: The Q4 2025 peak and the Q2 2026 slowdown suggest FY2025 is not a safe run-rate for sales; the record does not establish the pattern of Defence orders. []
- INFERENCE: FY2025 operating cash flow of 209 505 was below EBIT of 265 619 after a working-capital outflow of -60 758 and tax paid of -54 014. H1 2026 operating cash flow recovered to 175 948 with lower receivables. [NREST-YE2025 p10]
- UNKNOWN: Composition of other provisions (124 491 at 2026-06-30) is not printed; whether it includes the Orifo earnout is unknown. [NREST-Q2-2026 p9]
- UNKNOWN: The Q3 2026 interim report (scheduled 2026-11-12 per the Q2 calendar) was not supplied; the latest balance sheet in the record is 2026-06-30. [NREST-Q2-2026 p17]
- ASSUMPTION: Scenario inputs and probabilities are judgments by the analyst; no source states them. []
- ASSUMPTION: Owner decision: whether to act at the current market price after reading the model decision price and the bear, base and bull spread. The record offers no view on this. []
- INFERENCE: Net cash: not added. Leave out: cash is partly committed to the Orifo earnout (provision payable after 2027), the conditional 51 percent Albisabores acquisition and the Varberg property build-out (NREST-Q2-2026 p1, p5, p13); management presents net cash as funding for acquisitions (NREST-YE2025 p3). [FULL-RUN-2026-12-07]
- ASSUMPTION: Scenario growth, margins, multiples, dividends and probabilities are the model's estimates. [FULL-RUN-2026-12-07]

## Unknowns

- Q3 2026 interim report (due 2026-11-12) not located; latest balance sheet is 2026-06-30. How to find out: Obtain the Q3 2026 report from the company or MFN and update balance sheet facts.
- Composition of other provisions 124 491: Orifo earnout share and other items are not split. How to find out: Read the provisions note in the 2025 annual report and the Q3 2026 report.
- Lease liabilities are not separately printed and are excluded from net debt. How to find out: Read the lease note in the 2025 annual report.
- Customer or restricted cash (customer_cash) is not printed. How to find out: Read the cash note in the 2025 annual report and the Q3 2026 report.
- Ownership and option terms behind minority equity 115 580 (Orifo and other subsidiaries) are not fully explained; the report says Orifo is consolidated at 100 percent while only 40 percent was acquired. How to find out: Read the group structure and subsidiary notes in the 2025 annual report.
- Goodwill fell from 185 785 (2025-12-31) to 165 278 (2026-06-30) with no explanation printed. How to find out: Read the Q3 2026 report and the 2025 annual report goodwill and currency notes.
- Public financial history before 2024 is not in the supplied documents; the company listed on 23 May 2024. How to find out: Read the listing prospectus and the 2024 annual report.
- Albisabores purchase price, closing conditions and timing are not printed. How to find out: Read the company announcement on the conditional acquisition.
- Financial targets referred to in the reports (finansiella mål) are not printed in the supplied pages. How to find out: Read the company website and the 2025 annual report.
- EPS effect of moving finance costs and earnout revaluation to equity is not quantified beyond the 11.7 MSEK figure; NSPA/MRE contract terms and duration are not printed. How to find out: Use restated quarterly data and the 2025 annual report; read the Defence contract disclosures.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-haiku-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Against the business: organic growth was 11.8 percent in Q2 2026, down from 26.7 percent a year earlier. FY2025 was lifted by a Defence peak in Q4 2025 (Defence up 114.1 percent, about 91 points organic) tied to NSPA order timing that the company says varies between quarters. Defence is the largest customer group at 1 157 953 of 2 545 186. EBIT margin fell year to date (9.1 to 8.9), the public-sector group Sjukhus and Äldreomsorg fell 8.9 percent in Q2, and FY2025 operating cash flow was below EBIT after a working-capital outflow. H1 2026 cash flow was helped by lower receivables.

Against the base scenario: its 10 percent EBIT margin sits above the printed H1 2026 EBIT margin of 8.9 percent. Its 8 percent annual sales growth reproduces only over a longer period than the stated horizon. Its exit P/E of 15 has no printed anchor. The 15 percent margin of safety is a flat default, although the record's own drivers describe wide uncertainty. Net cash is excluded, but the Orifo earnout, the Albisabores acquisition and minority equity are not priced in any scenario.

Challenges:

- INFERENCE: Scenario sales and dividends use different periods. Base and bull exit sales (3462.7 and 4451.5) equal the FY2025 base of 2545.2 compounded at 8 and 15 percent only over a period longer than horizon_years. Cumulative dividends (18.3 base, 19.64 bull, 14.54 bear) reproduce from the 8.50 dividend at the stated growth rates over a shorter period. The record states growth per year but not the number of compounding periods. If sales run only to the exit date, base and bull sales and EPS are overstated. [NREST-YE2025 p2]
- FACT: The base year mixes bases. The record uses FY2025 net sales of 2545.2 and a 10.4 percent EBIT margin from the year-end report. NREST-Q2-2026 p2 prints FY2025 net sales restated to 2 575 561, an EBIT margin of 10.3 and an EBITA margin of 11.6. The restatement moved some other operating income into net sales. The bull's EBITA reference of 11.7 is the superseded year-end figure. [NREST-Q2-2026, NREST-YE2025 p2]
- FACT: The dividend claim misreads the cash-flow statement. The figure of -108 170 for H1 2026 dividends paid matches the Q2 quarter cash line. The H1 cash line is -124 896. The equity statement on the same page shows -108 170 for the parent and -16 726 for minority owners, a total of -124 896. Cash paid to minority owners is outside the record's narrative and matters for the net cash used in step 5. [NREST-Q2-2026 p10]
- INFERENCE: Measures are mixed. Valuation uses EBIT margin, which is after amortisation of acquired intangibles. The bull's 12 percent EBIT margin is justified against the FY2025 EBITA margin of 11.7, a different measure. H1 2026 EBITA margin rose (10.0 to 10.6) while EBIT margin fell (9.1 to 8.9) as amortisation rose. A falling EBIT margin on higher sales means the incremental EBIT margin was below the prior-year margin, which is below the 10 percent incremental margin the model assumes. The monitoring check also uses EBITA margin, not EBIT. [NREST-Q2-2026, NREST-YE2025 p2]
- INFERENCE: Unpriced items. The 2025 restatement moved earnout revaluation and minority-related interest to equity, so future Orifo earnout changes will not reach reported EPS. The Orifo earnout (40 percent of 4.5x average EBIT over 20 MDKK, payable after 2027) and the option for a further 40 percent sit outside net debt. The bull includes conditional Albisabores sales within 15 percent growth, but its purchase price is not printed. The record does not say whether scenario EPS deducts the minority share of consolidated profit. [NREST-Q2-2026, NREST-YE2025 p13]
- INFERENCE: The bear is harsh on dividends and partly on sales, though its margin is a fair test. The 2025 dividend of 8.50 SEK was raised from the prior year (NREST-YE2025 p1), yet the bear assumes dividend growth of -10 percent a year. Defence net sales rose 28.0 percent in H1 2026 (NREST-Q2-2026 p2), while Defence growth in Q2 was 11.0 percent. The bear's flat sales are not reconciled with H1 2026 group growth of 22.8 percent. Its 8 percent EBIT margin is close to the printed H1 2026 figure of 8.9 percent. [NREST-Q2-2026, NREST-YE2025 p2]
- FACT: Several cited pages do not support the claims as worded. NREST-Q2-2026 p1 prints group EBITA margins of 11.2 and 10.6; it does not state the 10 to 12 percent contract foodservice margin cited in step 3. The claim that H1 EBITA rose on volume with a kept margin cites p5, which is not in the input; the kept-margin wording on p3 refers to the quarter, while H1 margin rose. The Varberg property build-out cited to p1, p5 and p13 is not on p1 or p13; the acquisition is on NREST-YE2025 p6. The Sjukhus decline is linked to contract losses, but its explanation is cut off on p3. [NREST-Q2-2026, NREST-YE2025 p1]
- UNKNOWN: The record's own calendar places the Q3 2026 report on 2026-11-12, before the 2026-12-07 analysis date, yet the valuation uses the 2026-06-30 balance sheet for net cash, provisions and goodwill. Whether Q3 was published is UNKNOWN; if it was, the net cash and EBIT base may be stale. The price of 270 (BORSDATA-PRICE) and the FULL-RUN net-cash rule have no saved extract in the input, so neither can be checked here. FULL-RUN is an earlier model run, not an independent document. [NREST-Q2-2026, BORSDATA-PRICE, FULL-RUN-2026-12-07 p17]

- Weakest assumption: The base exit P/E of 15 (bear 11, bull 20), applied to exit-year EPS, is a fair multiple to pay for the company at exit. The record prints no historical trading multiple, no peer multiple, and no multiple implied by the SEK 270 price. The exit multiple scales every scenario's value, and the base carries the largest weight. The EPS it is applied to also depends on basis choices the record does not state: minority share, earnout revaluation after reclassification, and the financial cost basis. How to test it: Pull the company's historical trading P/E range from the BORSDATA-REPORTS series and compute the multiple implied by the price. Rerun the valuation at exit multiples across that range and confirm the EPS basis against the restated FY2025 statements.
- Scenario probabilities: should change (more bear). Base and bull exit sales appear to compound over a longer period than horizon_years, which overstates EPS in both. The bull stacks sales, margin and multiple upside and carries acquisition revenue without its cost. The bear is harsh on dividend growth and flat sales, but its margin is close to the printed H1 2026 level. Weight should move from base and bull toward bear until the sales path and EPS basis are corrected.

What would end the thesis:

- Organic growth below the monitoring level of 10 percent and EBIT margin below the bear input of 8 percent in the same reported period, with Defence net sales down year on year. Where to see it: Quarterly key-figure table (NREST-Q2-2026 p2 layout) and Kundgrupper table in the next quarterly report; calendar on NREST-Q2-2026 p17.
- Defence net sales fall year on year and the company attributes the fall to lost or delayed NSPA-linked orders. Where to see it: Kundgrupper table (NREST-Q2-2026 p2) and CEO comment (NREST-Q2-2026 p3); MRE order timing on NREST-YE2025 p3.
- Full-year operating cash flow falls below EBIT again while receivables rise. Where to see it: Cash-flow statement and working-capital line (NREST-YE2025 p10 layout), and the next year-end report.
- Goodwill or other intangibles written down, or a further unexplained fall in goodwill from the 2026-06-30 level. Where to see it: Balance sheet (NREST-Q2-2026 p9) and the next quarterly or year-end report.
- Diluted outstanding shares rise above 13 005 926 through issues under the 20 percent authority or exercise of LTIP warrants. Where to see it: Key-figure table (NREST-Q2-2026 p2, diluted shares); authority on NREST-YE2025 p1; warrant terms on NREST-Q2-2026 p7.

Numbers in this review that were not found in its input, to be checked by hand: 11.6, 10.6, 22.8.

## Monitoring (Step 12)

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Growth broadens beyond Defence | Q2 2026: Företag +39.5 percent and Resa +37.3 percent (NREST-Q2-2026 p2) | Defence growth slowed to +11.0 percent in Q2 2026 from +114.1 percent in Q4 2025 (NREST-Q2-2026 p2; NREST-YE2025 p2) | open |
| Margin holds as volume grows | Q2 2026 EBITA margin 11.2 percent vs 10.8 percent (NREST-Q2-2026 p1) | H1 2026 EBIT margin 8.9 percent vs 9.1 percent a year earlier (NREST-Q2-2026 p2) | open |
| Management language on outlook | Report says the group is in line with its financial targets in the medium term (NREST-Q2-2026 p3) | No numeric targets printed and FY2025 sales restated in 2026 (NREST-Q2-2026 p2) | open |
| Cash backs earnings | H1 2026 operating cash flow 175 948 (NREST-Q2-2026 p10) | FY2025 operating cash flow 209 505 below EBIT 265 619 (NREST-YE2025 p8, p10) | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| organic_sales_growth | `NREST-Q2-2026 p2: Organisk tillväxt, % Kv 2 2026 = 11,8%` | >= 10 percent | - | quarter | open |  |
| ebita_margin | `NREST-Q2-2026 p2: EBITA-marginal, % Kv 2 2026 = 11,2%` | >= 10 percent | - | quarter | open |  |
| net_debt | `NREST-Q2-2026 p2: Räntebärande nettoskuld 2026-06-30 = -109 970` | < 0.00 SEK thousands | - | quarter | open |  |
| operating_cash_flow | `NREST-YE2025 p10: Kassaflöde från den löpande verksamheten FY2025 = 209 505` | >= 0.00 SEK thousands | - | year | open |  |

Triggers:

- report, 2027-02-24
- rerun, 2027-02-24
- price_below, SEK 246

## Decision for the owner

Step 9 stopped: decision price SEK 246.00 against SEK 270.00 on 2026-12-04. Decide whether Nordrest goes on the watchlist with a price trigger and a rerun after the report on 2027-02-24.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Nordrest, close 2026-12-04
- FULL-RUN-2026-12-07 (other): Nordrest full run (claude-haiku-5-5, full-run-v1), 2026-12-07
- BORSDATA-REPORTS (borsdata_api): Börsdata fiscal years, Nordrest, after corrections
- NREST-YE2025 (company_pdf): Nordrest Holding AB Bokslutskommuniké 2025 <https://storage.mfn.se/31126d2a-c404-44c9-aea6-2fc76ecf310d/bokslutskommunike-2025-nordrest-holding-ab.pdf>
- NREST-Q2-2026 (company_pdf): Nordrest Holding AB Delårsrapport januari-juni 2026 <https://storage.mfn.se/a7f75966-225a-4499-9ac8-8a0c1f03aecf/delarsrapport-q2-2026-nordrest-holding-ab.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
