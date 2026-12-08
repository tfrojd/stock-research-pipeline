# Boliden (BOL)

Record `BOL-2026-12-07` (schema 0.5.0). Analysis date 2026-12-07, data cutoff 2026-12-07.
Price used: SEK 499.70 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `e9923b9df4`, workbook `companies/BOL/runs/2026-12-07/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | Price date 2026-12-04. Oct-Sep EPS of 50.25 SEK (BOL-Q3-2026 p16) is well above FY2025 EPS of 33.39 (BOL-YE2025 p17), so the price rests on elevated metal prices persisting (LME copper averaged 14,104 USD/t in Q3-2026, BOL-Q3-2026 p6). The price could be wrong if the cycle reverts or if the pending Nexa share issue dilutes per-share earnings, which these figures do not include. |
| 2 | pass | Drivers are metal prices and terms, USD/SEK and volumes. Printed sensitivities (BOL-Q3-2026 p24): plus 10% copper 1,900 SEK m, zinc 1,600, gold 800, silver 650; plus 10% USD 3,100 SEK m. Nine-month 2026 prices and terms gave +7,955 SEK m against volumes +654 (p12). Operating leverage to metals is high but assessable from printed data. |
| 3 | conditional | Integrated mining and smelting in Europe with by-product recovery; gold and silver are about one third of gross profit (BOL-YE2025 p2). Rolling ROCE of 19.1% (BOL-Q3-2026 p25) is high against 14.3% for FY2025 (BOL-YE2025 p1), so returns are cycle-dependent. Boliden is a price taker on metals and treatment charges, and spot TCs fell to negative levels (BOL-Q3-2026 p6). Several permits are under appeal or judicial review (p3, p14). |
| 4 | conditional | Management reports misses in print: Aitik copper grade guidance cut to 0.16% from 0.18% and milled volume raised to 42 Mt (BOL-Q3-2026 p3), a Garpenberg seismic halt with a SEK 700 m write-down (p12), and a slower Odda ramp-up (p2). The CEO's 'never been as strong' statement (BOL-YE2025 p2) is promotional. The dividend follows net profit that includes revaluation of process inventory (BOL-YE2025 p5). |
| 5 | conditional | Net debt 18,335 SEK m and net debt/equity of 21% at 2026-09-30 (BOL-Q3-2026 p25); net reclamation liability 6,190 (p25). Output is concentrated in a few mines, and Garpenberg production was halted from mid-March to end-April 2026 (p9). The pending Nexa acquisition adds shares and possibly debt (p3). No single event in the pages would permanently destroy equity; legal challenges to Laver and Garpenberg remain open. |
| 6 | pass | Five drivers: metal price index, Aitik and Garpenberg volumes and grades, EBIT margin, net financial cost and exit P/E. Scenarios use the FY2025 sales base. Standalone Boliden is modelled because Nexa terms and financials are not in the pages (INFERENCE). Probabilities of 0.3, 0.5 and 0.2 are judgments. |
| 7 | pass | Incremental margin 0.3 (ASSUMPTION): metal-price gains carry high incremental margin, and volume losses from grades and seismic events carry the same leverage in reverse (BOL-Q3-2026 p12, p24). Metal prices and USD/SEK dominate EBIT sensitivity; grade and permit risks act mainly through volumes. |
| 8 | conditional | FY2025 free cash flow was -9,250 SEK m after an acquisition outflow of 14,391 (BOL-YE2025 p21); nine-month 2026 free cash flow was 680 (BOL-Q3-2026 p20). Operating profit includes revaluation of process inventory of 2,499 in FY2025 and 1,659 in nine months 2026 (p12), a timing item. FY2025 items affecting comparability were -2,718 (BOL-YE2025 p12). Acquired-mine depreciation was lengthened through life-of-mine plans (BOL-Q3-2026 p8). |
| 9 | stop (valuation) | Weighted value SEK 453.20 and decision price SEK 385.00 after a 15% margin, against SEK 499.70. |
| 10 | pass | Red team complete (separate call, fresh context): The base case rests on earnings that are elevated by price and timing. FY2025 headline operating profit includes a 2,499 revaluation gain and nine months 2026 includes 1,659. Copper averaged 13,434 USD/t in nine months 2026 against 9,556 in nine months 2025, and spot treatment charges are negative. The base EBIT margin of 0.14 is anchored to the FY2025 headline, and base sales growth of 0.08 a year extrapolates the cyclical lift that page 12 says the scenarios must not extrapolate unchanged. The price of 499.7 is above both the base-scenario value and the weighted value of 453.20, so at the record's own weights the price needs outcomes better than the base case. Printed operating risks are open: Aitik grade cut from 0.18 to 0.16, a Garpenberg halt with a 700 write-down, a fatality with cause undetermined, open Laver and Nautanen legal challenges, and a Nexa share issue of about 7.0% with added debt and unknown pro forma figures. The valuation excludes Nexa and legal outcomes, and its financing cost is tied to sales rather than debt. |
| 12 | pass | Checks and triggers are listed under monitoring. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 15.69 | pe 8x | 124.58 |
| base | 50% | 44.46 | pe 12x | 477.11 |
| bull | 20% | 72.25 | pe 14x | 886.37 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 93509 | 127218 | 163547.8000 |
| EBIT margin, exit year (decimal) | 0.0800 | 0.1400 | 0.1700 |
| Net financial cost, exit year (millions) | 1870.1800 | 1908.2700 | 1962.5700 |
| Cumulative dividends per share to exit (per share) | 18.8100 | 23.6800 | 25.4100 |

## Valuation

- Weighted value: SEK 453.20
- Required return: 8.0%
- Margin of safety: 15%
- Decision price: SEK 385 (rounded to 1)
- The price used (SEK 499.70) is above the decision price.
- Margin of safety rationale: Flat 15%, the default in config/valuation.yaml.
  - uncertainty: Metal price path dominates EPS. The Nexa closing, share count and debt are unknown. Aitik grades, Garpenberg recovery and permit litigation carry the volume risk.
  - irreversibility: A closed Nexa transaction and the roughly 7% share issue to Votorantim cannot be undone. Reclamation obligations (net liability 6,190 SEK m, BOL-Q3-2026 p25) and mine permits are long-dated commitments.
  - information asymmetry: Nexa financials and the pro forma share count are not in the pages. Management's cycle commentary and the Laver and Garpenberg timelines are management estimates an outsider cannot verify.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.13 | x | Operating leverage: incremental margin 30.0% / current EBIT margin 14.1% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2.14 | x | Operating leverage at the base exit-year margin: incremental margin 30.0% / 14.0% |
| gamma | net_sales | 2.43 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.93 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.40% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 2.28% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 8.00% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 7.61% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 456.04 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 453.20) |
| rho | required_return | -1.84% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Copper, zinc, gold and silver prices (commodity): Enters through sales growth and EBIT margin in each scenario, not as a separate binary. The bear path assumes reversion from Q3-2026 averages (BOL-Q3-2026 p6, p31).
- Laver mining concession judicial review (Supreme Administrative Court) (legal): Excluded from all scenarios. No Laver cash flow or capex is modelled; investment decision expected around 2030 (BOL-Q3-2026 p42).
- Garpenberg expanded permit appeal (legal): Ongoing. Enters only through volume and EBIT ranges; production allowed while the appeal is pending (BOL-YE2025 p3, p15).
- Nexa acquisition closing (EGM and regulatory approvals) (regulatory): Excluded from all scenarios. Share count fixed at the printed 2026-09-30 figure until closing terms and Nexa financials are sourced.

## Key facts and claims

- shares, 2026-09-30: 283962452 units [BOL-Q3-2026 p16]
- cash, 2026-09-30: 5810 SEK millions [BOL-Q3-2026 p18]
- interest_bearing_debt_credit_noncurrent, 2026-09-30: 20098 SEK millions [BOL-Q3-2026 p18]
- interest_bearing_debt_other_noncurrent, 2026-09-30: 133 SEK millions [BOL-Q3-2026 p18]
- interest_bearing_debt_credit_current, 2026-09-30: 3223 SEK millions [BOL-Q3-2026 p18]
- interest_bearing_debt_other_current, 2026-09-30: 122 SEK millions [BOL-Q3-2026 p18]
- net_debt, 2026-09-30: 18335 SEK millions [BOL-Q3-2026 p25]
- dividend_per_share, FY2025: 11 SEK units [BOL-YE2025 p17]
- earnings_per_share, FY2025: 33.39 SEK units [BOL-YE2025 p17]
- earnings_per_share, Q3-2026: 13.69 SEK units [BOL-Q3-2026 p16]
- revenues, FY2025: 93509 SEK millions [BOL-YE2025 p17]
- operating_income, FY2025: 13192 SEK millions [BOL-YE2025 p17]
- operating_income, Q3-2026: 5416 SEK millions [BOL-Q3-2026 p16]
- profit_to_equity_holders, FY2025: 9404 SEK millions [BOL-YE2025 p17]
- free_cash_flow, FY2025: -9250 SEK millions [BOL-YE2025 p21]
- operating_profit_ex_revaluation, FY2025: 10693 SEK millions [BOL-YE2025 p12]
- revaluation_process_inventory, FY2025: 2499 SEK millions [BOL-YE2025 p12]
- net_financial_items, FY2025: -1291 SEK millions [BOL-YE2025 p12]
- net_reclamation_liability, 2026-09-30: 6190 SEK millions [BOL-Q3-2026 p25]
- sensitivity_copper_price_10pct, 2026-09-30: 1900 SEK millions [BOL-Q3-2026 p24]
- FACT: The price is SEK 499.7 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Oct-Sep EPS is printed at 50.25 SEK against FY2025 EPS of 33.39 SEK; the gap reflects metal prices and volumes in the nine months to September 2026. [BOL-Q3-2026 p16]
- FACT: LME copper averaged USD 14,104/t in Q3-2026 against USD 9,797/t in Q3-2025; zinc averaged USD 3,825/t against USD 2,825/t. [BOL-Q3-2026 p6]
- FACT: Nexa: 0.250x new Boliden shares per Nexa share; Boliden to own 64.68% of Nexa; Votorantim to own about 7.0% of Boliden; EGM on November 23, 2026; closing expected Q1 2027; voluntary cash tender for remaining Nexa shares. [BOL-Q3-2026 p3]
- FACT: 2026 Aitik copper grade cut to 0.16% from 0.18%; milled volume raised to 42 Mt from 41 Mt; mine sustaining capex SEK 7 billion from 6.5 billion; total 2026 capex SEK 15.5 billion. [BOL-Q3-2026 p3]
- FACT: Garpenberg seismic event in mid-March halted all production until end-April 2026; a one-off cost of SEK 700 m from an asset write-down was booked in the nine months to September 2026. [BOL-Q3-2026 p12]
- FACT: Swedish government rejected appeals against the Laver mining concession on August 12, 2026; a judicial review has been applied for. A challenge to the Nautanen concession is also at the Supreme Administrative Court. A worker was found deceased at the Boliden Area on October 8, 2026; cause not determined. [BOL-Q3-2026 p14]
- FACT: Dividend policy: ordinary dividend equals one third of net profit, which includes revaluation of process inventory. The proposed FY2025 dividend of SEK 11.00 corresponds to 33% of net profit. [BOL-YE2025 p5]
- FACT: Gold and silver currently represent about one third of gross profit for the group, per the CEO. The CEO also describes Boliden as never having been as strong as today. [BOL-YE2025 p2]
- FACT: Printed sensitivity to a 10% rise: copper 1,900 SEK m, zinc 1,600, gold 800, silver 650 operating profit ex revaluation over 12 months; USD/SEK 3,100. [BOL-Q3-2026 p24]
- FACT: Nine-month 2026 operating profit ex revaluation rose mainly through prices and terms (+7,955 SEK m) with volumes +654 SEK m, a cyclical lift that the scenarios must not extrapolate unchanged. [BOL-Q3-2026 p12]
- INFERENCE: The earnings base is cyclically high. The model applies one sales growth rate from the FY2025 base, which blends a partly reported 2026 with later normalisation; this is a limitation of the convention, not a forecast. []
- INFERENCE: Printed net debt of 18,335 is not reconciled in the pages read to printed borrowing lines less cash; the reconciling items are not itemised. Net debt is used as printed. [BOL-Q3-2026 p25]
- ASSUMPTION: Scenario probabilities 0.3, 0.5 and 0.2 are judgments. EBIT margins of 0.08, 0.14 and 0.17, exit P/E of 8, 12 and 14, and dividend growth are ASSUMPTIONs. []
- UNKNOWN: Nexa financials, debt, and pro forma share count after closing are not in the pages read; the model is standalone Boliden with share count fixed at the printed 2026-09-30 figure. []
- INFERENCE: Net cash is left out: printed borrowing lines exceed printed cash at 2026-09-30, and the voluntary cash tender for remaining Nexa shares may use cash (amount not printed). [BOL-Q3-2026 p3]
- INFERENCE: Both reported EBIT and the Oct-Sep EPS include revaluation of process inventory, a timing item; cash-based measures should be read alongside the headline earnings. [BOL-YE2025 p12]
- INFERENCE: Decision for the owner: whether cycle risk, Nexa dilution and open permit litigation justify acting at the decision price the pipeline computes, given that the price is set against elevated earnings. []
- INFERENCE: Net cash: not added. Printed borrowing lines exceed printed cash at 2026-09-30, so there is no positive net cash to add. The voluntary cash tender for remaining Nexa shares may also use cash; its amount is not printed. Left out. [FULL-RUN-2026-12-07]
- ASSUMPTION: Scenario growth, margins, multiples, dividends and probabilities are the model's estimates. [FULL-RUN-2026-12-07]

## Unknowns

- Nexa Resources financials, debt and pro forma share count after closing. How to find out: Boliden acquisition announcement and EGM documents on boliden.com; Nexa Resources annual report.
- Outcome of the November 23, 2026 extraordinary general meeting and closing status of the Nexa transaction. How to find out: Boliden press release after the EGM; Q4 2026 report due February 3, 2027.
- Restricted or customer-owned cash, and lease liabilities (not printed separately in the pages read). How to find out: Notes to the 2026 annual report (March 4, 2027) and the Q4 2026 report.
- Reconciling items between printed net debt of 18,335 and printed borrowings less cash. How to find out: Boliden net debt definition on boliden.com; pension and receivable notes in the annual report.
- 2027 guidance (release due December 8, 2026) and whether the nine-month 2026 sales level holds in Q4. How to find out: Boliden 2027 guidance release; Q4 2026 interim report due February 3, 2027.
- Garpenberg seismic root cause, insurance recovery and full restart timing. How to find out: Q4 2026 report and annual report 2026.
- Outcome of the fatality investigation and any regulatory action. How to find out: Company statements; Swedish Work Environment Authority decisions.
- Dividend and payout after the Nexa share issue. How to find out: AGM notice for 2027; Q4 2026 report.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-haiku-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The base case rests on earnings that are elevated by price and timing. FY2025 headline operating profit includes a 2,499 revaluation gain and nine months 2026 includes 1,659. Copper averaged 13,434 USD/t in nine months 2026 against 9,556 in nine months 2025, and spot treatment charges are negative. The base EBIT margin of 0.14 is anchored to the FY2025 headline, and base sales growth of 0.08 a year extrapolates the cyclical lift that page 12 says the scenarios must not extrapolate unchanged. The price of 499.7 is above both the base-scenario value and the weighted value of 453.20, so at the record's own weights the price needs outcomes better than the base case. Printed operating risks are open: Aitik grade cut from 0.18 to 0.16, a Garpenberg halt with a 700 write-down, a fatality with cause undetermined, open Laver and Nautanen legal challenges, and a Nexa share issue of about 7.0% with added debt and unknown pro forma figures. The valuation excludes Nexa and legal outcomes, and its financing cost is tied to sales rather than debt.

Challenges:

- INFERENCE: The base EBIT margin of 0.14 is tied to FY2025 reported operating profit, which includes a 2,499 revaluation gain. The same page prints operating profit ex-revaluation of 10,693 against 13,192 headline, and the record's own step 8 calls revaluation a timing item. The base margin is therefore anchored on a headline that includes timing, and the record does not show what margin the ex-revaluation figure implies. The base scenario carries the largest weight of the three. [BOL-YE2025 p12]
- INFERENCE: Page 12 says the nine-month lift from prices and terms (+7,955) is 'a cyclical lift that the scenarios must not extrapolate unchanged'. Base (0.08 a year) and bull (0.15 a year) compound growth from the FY2025 base of 93,509, which the record concedes is a limitation of the convention. Copper averaged 13,434 USD/t in nine months 2026 against 9,556 in nine months 2025 (p6). A printed volume support for the bull is the 2027 Garpenberg estimate of 2.3 Mtonnes (p3), which the bull does not cite. [BOL-Q3-2026 p12]
- INFERENCE: The price of 499.7 is above the base-scenario value and above the weighted value of 453.20. Read the other way, the price is consistent only with outcomes better than the base case, which the record gives 0.2 weight as the bull. The bear at 0.3 pulls the weighted value below the base value. The record does not say which of these the market is pricing. The decision price of 385 is the weighted value less a 15% margin.
- INFERENCE: Net financial cost is modelled as a share of sales (0.015 base, 0.02 bear, 0.012 bull), not from debt. The bear rationale says borrowing rises, but a sales-linked cost does not capture that. Printed net debt of 18,335 and net reclamation liability of 6,190 do not enter the valuation, and Nexa debt or any cash tender are excluded, so post-closing financing cost is missing from every scenario. The net debt monitoring limit of 20,000 is measured on standalone Boliden and would not see Nexa-related borrowing. [BOL-YE2025, BOL-Q3-2026 p12]
- UNKNOWN: The extraordinary general meeting was set for November 23, 2026, before the analysis date of 2026-12-07, yet the record lists its outcome as unknown. Votorantim would own about 7.0% of Boliden through a 0.250x share exchange, with closing expected in Q1 2027. The per-share value uses the printed 283,962,452 shares, so it is pre-dilution and excludes any Nexa earnings. Whether the meeting approved and what the pro forma share count is are checkable facts that should be sourced before the value is used. [BOL-Q3-2026 p3]
- FACT: The record's quarterly EPS monitoring limit is 10 SEK, but printed second-quarter 2026 EPS is 7.81 (p16). That check would have been breached in that quarter and is still shown as open, so the limit is either mis-set or not tested. The free cash flow r12 check rests on FY2025 free cash flow of -9,250, which includes a 14,391 acquisition outflow (BOL-YE2025 p21), so it mixes deal cash with operations. The nine-month 2026 free cash flow of 680 cited in step 8 is to page 20, which was not supplied. [BOL-Q3-2026, BOL-YE2025 p16]
- FACT: Several citations do not match their pages. The Garpenberg mid-March to end-April halt is cited to p12, but that extract gives only the 700 write-down and 'abnormal seismic activity'. The Odda slowdown is cited to p2 with no source ID, and no supplied p2 extract mentions Odda. The EPS gap is said to reflect metal prices and volumes, but p12 also prints exchange effects of -1,535. The price (BORSDATA-PRICE) has no saved page, and the net-cash exclusion cites FULL-RUN-2026-12-07, which is the pipeline's own prior output. [BOL-Q3-2026, BORSDATA-PRICE, FULL-RUN-2026-12-07 p12]
- INFERENCE: The bear is labelled a metal-price reversion to FY2025 averages with sales flat at the FY2025 base, yet its EBIT margin of 0.08 is well below the FY2025 headline margin of 14.1%. A reversion to 2025 prices does not by itself explain that cut, so the bear mixes a price mechanism with an unexplained margin input. It also omits other printed downside events: Laver and Nexa are excluded from every scenario, legal outcomes are not modelled separately, and Aitik grade effects enter only through sales. The bear may be too harsh on margin and too narrow in scope at once. The record should say which.

- Weakest assumption: The base exit P/E of 12 on 2029 EPS, with bear at 8 and bull at 14, is a fair multiple for the cycle-level earnings it is applied to. The multiple has no source and is labelled an ASSUMPTION. It rises with scenario EPS, so the highest multiple sits on the highest earnings, which compounds the cycle rather than discounting it. No sensitivity to the exit multiple is printed, though margin and sales sensitivities are, so the judgement that moves value most has the least visible test. How to test it: Print the weighted value and the gap to price across exit multiples for each scenario. Recompute each scenario on EPS ex revaluation timing with a lower multiple, and check whether the price stays above the weighted value.
- Scenario probabilities: should change (more bear). Move weight from base and bull toward bear. Base uses a headline margin that includes a timing gain and sales growth that page 12 says not to extrapolate. Bull adds 15% growth and a higher multiple on peak-cycle earnings. The bear is harsh on margin relative to its stated mechanism and narrow in scope, so its weight should be set after its inputs are reconciled. The base-scenario value already sits below the price.

What would end the thesis:

- The 2027 guidance or the Q4 2026 report shows sales or ex-revaluation operating profit running below the nine-month 2026 level, so the cyclical lift is not persisting and the base sales path is unsupported. Where to see it: Boliden 2027 guidance release due December 8, 2026; Q4 2026 interim report due February 3, 2027.
- Full-year 2026 Aitik copper grade printed below 0.16%, or milled volume below 42 Mt. Where to see it: Q4 2026 and annual report 2026; BOL-Q3-2026 p3 guidance table.
- Quarterly average LME copper falls back toward the Q3-2025 level of 9,797 USD/t, with spot treatment charges still negative. Where to see it: BOL-Q3-2026 p6 average metal prices table; next quarterly report.
- Nexa closing terms show a pro forma share count or added debt that takes net debt above the 20,000 SEK m monitoring limit, or the EGM is not approved. Where to see it: EGM outcome and closing announcement; BOL-Q3-2026 p3 and p25.
- An adverse Supreme Administrative Court ruling on the Laver or Nautanen concession, or an upheld Garpenberg permit appeal. Where to see it: Supreme Administrative Court decisions; BOL-Q3-2026 p14; BOL-YE2025 p2 on the Garpenberg permit appeal.

## Monitoring (Step 12)

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Aitik grade trajectory | Q3-2026 Aitik grade and the 0.16% full-year guidance match the dilution explanation (BOL-Q3-2026 p3, p9). | A Q4 grade below 0.16% or milled volume below 42 Mt would show the cut was not the floor. | open |
| Garpenberg recovery | Production rising from orebodies not affected by the seismic event (BOL-Q3-2026 p9). | Zinc and silver output stays near one third of Q3-2025 levels into Q4 2026. | open |
| Management language | Report prints the write-down and guidance cuts plainly (BOL-Q3-2026 p3, p12). | Outlook statements describe Boliden as never this strong while guidance is cut (BOL-YE2025 p2). | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Net debt | `net_debt` | <= 20000 SEK m | - | quarter | open |  |
| Operating profit excluding revaluation of process inventory | `operating_profit_ex_revaluation` | >= 4000 SEK m | - | quarter | open |  |
| Aitik full-year copper grade | `aitik_copper_grade` | >= 0.16 percent | - | year | open |  |
| Free cash flow, rolling 12 months | `free_cash_flow` | >= 0.00 SEK m | - | r12 | open |  |
| Earnings per share | `earnings_per_share` | >= 10 SEK | - | quarter | open |  |

Triggers:

- report, 2027-02-03
- rerun, 2027-02-03
- price_below, SEK 385

## Decision for the owner

Step 9 stopped: decision price SEK 385.00 against SEK 499.70 on 2026-12-04. Decide whether Boliden goes on the watchlist with a price trigger and a rerun after the report on 2027-02-03.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Boliden, close 2026-12-04
- FULL-RUN-2026-12-07 (other): Boliden full run (claude-haiku-5-5, full-run-v1), 2026-12-07
- BORSDATA-REPORTS (borsdata_api): Börsdata fiscal years, Boliden, after corrections
- BOL-YE2025 (company_pdf): Boliden AB Q4 interim report and year-end report 2025 <https://mb.cision.com/Main/997/4301506/3912589.pdf>
- BOL-Q3-2026 (company_pdf): Boliden AB Interim report Q3 2026 <https://mb.cision.com/Main/997/4417242/4345878.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
