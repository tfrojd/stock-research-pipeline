# Cheffelo (CHEF)

Record `CHEF-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 80.50 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/CHEF/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 80.5 the price is about 12.1 times LTM EPS of SEK 6.65 after falling from SEK 121.4 (2026-07-31); the price may assume that customer losses continue. |
| 2 | conditional | Drivers are active customers, order value and marketing cost per new customer; whether the Q3 2026 fall in acquisitions is temporary cannot be judged yet. |
| 3 | conditional | Meal kits have low switching costs and high churn (cohort chart, p2); contribution margin rose to 31.5% LTM but the moat is thin. |
| 4 | pass | The CEO names the controllable causes of weaker acquisition (checkout rebuild, brand refresh) and keeps the stated 7-9% growth and EBIT margin targets. |
| 5 | pass | Net cash of about SEK 152m excluding leases; the business is small (13.0m shares) and seasonal. |
| 6 | pass | Base case EPS about SEK 7.3 in 2029 on SEK 1.5bn net sales at an 8% EBIT margin. |
| 7 | pass | Contribution margin about 31%: each SEK 100m of sales is about SEK 20m of EBIT at the assumed incremental margin; customer volume is the main lever. |
| 8 | pass | Operating cash flow LTM SEK 146m above EBIT of SEK 117m; few adjustments. |
| 9 | stop (valuation) | Weighted value about SEK 78.5 and decision price SEK 59.0 after a 25% margin, against SEK 80.5. |
| 10 | pass | Red team complete (separate call, fresh context): The base case needs growth and a near-record margin together, and the source pages suggest they pull against each other. Q3 2026 contribution margin rose partly because the prior year carried higher discount costs tied to customer acquisition. This year new customers fell 34% and those costs eased. Rebuilding the customer base probably means paying for discounts and marketing again. Growth in 2025 was helped by the SAS EuroBonus partnership and new delivery areas in Norway, and neither had a comparable successor in 2026. Q3 deliveries fell 1.8%, so growth came from a 10.1% higher average order value, part of it currency. New customers also pause faster than established ones, so weak acquisition reaches sales quickly. Meanwhile fulfilment cost per delivery rose 9.9%, with early effects only from August. The EBIT margin was 3.9% in 2024 and 6.2% in 2025, so the 8.9% LTM level has little history behind it. The record itself calls the moat thin, yet gives its largest weight to a business that keeps about 8% for years while growing faster than it does now. If order value stalls before customer numbers recover, sales and margin would weaken together. |
| 12 | pass | The Q4 report on 2027-02-17 shows active customers and the 2026 dividend proposal. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 3.79 | pe 10x | 37.54 |
| base | 50% | 7.28 | pe 12x | 83.96 |
| bull | 20% | 9.80 | pe 14x | 126.15 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 1250 | 1500 | 1700 |
| EBIT margin, exit year (decimal) | 0.0500 | 0.0800 | 0.0950 |
| Net financial cost, exit year (millions) | 0.0000 | 0.0000 | 0.0000 |
| Cumulative dividends per share to exit (per share) | 7 | 13.5000 | 15 |

## Valuation

- Weighted value: SEK 78.47
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 59 (rounded to 0.50)
- The price used (SEK 80.50) is above the decision price.
- Margin of safety rationale: One 25% margin on final value. Net cash limits irreversible risk, but customer churn and a short record of profits make outcomes wide.
  - uncertainty: High; active customers -9.0% in Q3 2026.
  - irreversibility: Low; net cash.
  - information asymmetry: Moderate; small company with limited coverage.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.25 | x | Operating leverage: incremental margin 20.0% / current EBIT margin 8.9% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 2.50 | x | Operating leverage at the base exit-year margin: incremental margin 20.0% / 8.0% |
| gamma | net_sales | 2.61 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 2.02 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.50% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 2.22% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 12.50% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 11.10% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 78.26 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 78.47) |
| rho | required_return | -1.73% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | 0.09 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt -152m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | 1.27% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales_ltm, Oct 2025-Sep 2026: 1317466 SEK thousands [CHEF-Q3-2026 p1]
- ebit_ltm, Oct 2025-Sep 2026: 117106 SEK thousands [CHEF-Q3-2026 p1]
- eps_ltm, Oct 2025-Sep 2026: 6.65 SEK units [CHEF-Q3-2026 p1]
- active_customers_thousands, Q3-2026: 77.50 units [CHEF-Q3-2026 p1]
- cash_and_equivalents, 2026-09-30: 155827 SEK thousands [CHEF-Q3-2026 p14]
- dividend_per_share, FY2025: 7.05 SEK units [CHEF-YE2025 p1]
- FACT: The price is SEK 80.5 at the 2026-11-30 close, against SEK 121.4 at the 2026-07-31 close. [BORSDATA-PRICE]
- FACT: Q3 2026 net sales grew 3.6% in local currency; new customers acquired were 34% lower than a year earlier and active customers fell 9.0%. [CHEF-Q3-2026 p2]
- FACT: Cheffelo targets net sales CAGR of 7-9% (above SEK 1.5bn in 2028) and a long-term EBIT margin of about 7-9%. [CHEF-Q3-2026 p6]
- INFERENCE: The price fall since July 2026 reflects slower growth rather than lower profitability. [CHEF-Q3-2026, BORSDATA-PRICE]
- ASSUMPTION: The P/E method does not add the net cash of about SEK 11.7 a share (SEK 152m on 13.02m shares) on top of the exit value. [CHEF-RUN-2026-12-01]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [CHEF-RUN-2026-12-01]

## Unknowns

- Customer acquisition cost and lifetime value by market. How to find out: Capital-markets presentations; ask investor relations.
- Whether the Finland pilot will be scaled and at what cost. How to find out: Q4 2026 report on 2027-02-17.
- Short record as a listed company (fiscal years since listing) is a limit on the history used. How to find out: Prospectus and annual reports before listing.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The base case needs growth and a near-record margin together, and the source pages suggest they pull against each other. Q3 2026 contribution margin rose partly because the prior year carried higher discount costs tied to customer acquisition. This year new customers fell 34% and those costs eased. Rebuilding the customer base probably means paying for discounts and marketing again. Growth in 2025 was helped by the SAS EuroBonus partnership and new delivery areas in Norway, and neither had a comparable successor in 2026. Q3 deliveries fell 1.8%, so growth came from a 10.1% higher average order value, part of it currency. New customers also pause faster than established ones, so weak acquisition reaches sales quickly. Meanwhile fulfilment cost per delivery rose 9.9%, with early effects only from August. The EBIT margin was 3.9% in 2024 and 6.2% in 2025, so the 8.9% LTM level has little history behind it. The record itself calls the moat thin, yet gives its largest weight to a business that keeps about 8% for years while growing faster than it does now. If order value stalls before customer numbers recover, sales and margin would weaken together.

Challenges:

- FACT: Step 4 passes because the CEO names controllable causes (checkout rebuild, brand refresh). The same page lists other causes the record omits: no new partnership launch comparable to SAS EuroBonus, and no distribution expansion comparable to Norway in 2025. Fixing the checkout does not replace those. The CEO calls weaker conversion 'an important factor', not the only one. The gate reason is selective and makes the acquisition drop look more reversible than the page supports. [CHEF-Q3-2026 p2]
- FACT: The record cites 3.6% local-currency growth but not its make-up. Q3 deliveries fell 1.8% to 302 thousand while average order value rose 10.1% to SEK 954, so volume shrank. The record's own qualitative check says growth that 'stays below 4%' contradicts the thesis, and Q3 is already under that line. Base growth of about 4-5% a year therefore assumes an improvement on the latest quarter, not a continuation of it. [CHEF-Q3-2026 p1]
- INFERENCE: The margin gain looks less durable than the record implies. Page 6 says Q3 2025 was hurt by temporarily higher food costs and by discounts tied to higher acquisition, so part of the 2.3 point improvement comes from an easy comparison and fewer new customers. The same page reports fulfilment expenses per delivery up 9.9% to SEK 221 on fuel prices and regulatory changes, with early effects visible from August. Later quarters may carry more of that cost. The risk list names food costs but not logistics costs. [CHEF-Q3-2026 p6]
- INFERENCE: Every scenario sets net financial cost to zero, and the cited figures do not support that. Q3 2026 EBIT was MSEK 0.4 but net profit was MSEK -3.8. January-September 2026 EBIT of MSEK 80.4 became net profit of MSEK 57.0, while full-year 2025 EBIT of MSEK 73.4 became MSEK 57.5. Less EBIT is reaching net profit, through financial items, tax or both. The cited pages do not show the split. Scenario EPS is probably too high for a given EBIT, and the input should move towards a cost until this is explained. [CHEF-Q3-2026, CHEF-YE2025 p1]
- INFERENCE: Exit timing and exit earnings appear mismatched. The horizon is about 2.08 years from 2026-12-01, which ends around the turn of 2028 to 2029, but the base EPS of about SEK 7.3 is described as 2029 earnings. The 12.0 exit multiple is thus applied to earnings not yet made, while the comparable 12.1 today is on trailing LTM EPS. Applying a similar multiple to forward earnings builds in a quiet re-rating. Either the horizon should lengthen or the multiple should fall; both lower the value. [CHEF-RUN-2026-12-01]
- INFERENCE: The bear case does not match its own rationale and may be too harsh as described. The text says growth comes only from order value and the margin falls back towards 6.2%. The inputs are sales of SEK 1250m, below LTM sales, and a 5% margin, below 6.2%. Context that softens the bear story is also missing: active customers of 77.5 thousand are close to the 78.4 thousand at year-end 2025, and page 2 says acquisitions were near the Q3 2024 level. Against that, the 2024 margin was 3.9%, so 5% is not a floor. The text or the inputs should be corrected. [CHEF-Q3-2026, CHEF-YE2025 p1]
- UNKNOWN: The claim that the price fall since July reflects slower growth rather than lower profitability has no real support. It sets a price series beside a quarterly report and asserts the cause. The record has no price path around the report date, no peer or market comparison and no estimate data. EBIT did improve, but Q3 also showed a net loss and operating cash flow down 50.9%. Doubt about future margins would fit the same price move. The cause should be treated as unknown. [CHEF-Q3-2026, BORSDATA-PRICE p1]
- UNKNOWN: The balance sheet support is incomplete. Page 14 shows only assets, so the debt behind net cash of SEK 152m cannot be checked, nor can lease liabilities or supplier balances. Goodwill rose to SEK 131 827 thousand from 100 168 at year-end 2025, and the record does not say why. The 2025 dividend of MSEK 91.8 exceeded net profit of MSEK 57.5, so the base case's SEK 13.5 of cumulative dividends extends a rate that earnings did not cover. The dividend policy the record refers to is not on any cited page. [CHEF-Q3-2026, CHEF-YE2025 p14]

- Weakest assumption: The base case keeps an EBIT margin of about 8% in the exit year while sales grow to SEK 1.5bn, meaning customer acquisition can recover without giving back the recent margin gain. In the sensitivity table, one point of EBIT margin moves weighted value far more than 1% of sales or 100 bp of required return. The support is mainly one strong LTM period (8.9%) and management's own 7-9% target; full years 2024 and 2025 were 3.9% and 6.2%. The LTM figure includes a quarter with 34% fewer new customers, when discount costs were lower. The record lists customer acquisition cost and lifetime value as unknown, so it cannot show what margin remains once growth is paid for. Step 3 also calls the moat thin, which sits badly with a lasting margin near the record level. How to test it: In the next reports, compare new customer acquisition, sales and marketing as a share of net sales, contribution margin and fulfilment cost per delivery in the same quarter. The assumption gains support if acquisition recovers while LTM EBIT margin stays at 7.5% or higher. Ask investor relations for acquisition cost and payback by market, and for the discount cost included in contribution margin.
- Scenario probabilities: should change (more bear). The bull case looks too easy at 0.2. It needs growth at the 7-9% target when the latest quarter was 3.6%, a margin of 9.5% above the top of management's own range, a higher multiple and a contribution from Finland, where deliveries are not yet material. The base case also needs growth above the latest quarter and a margin above any full year shown. Some weight should move from bull towards bear. The shift should be modest: the bear inputs are harsher than their rationale, and customer numbers are compared with an unusually strong Q3 2025. Fix the bear inputs first, because a milder bear case with more weight may describe the evidence better than a severe one with less. The gap between the 5% and 8% margins has no scenario, though 2025's 6.2% falls there.

What would end the thesis:

- Active customers fall by near 9% year on year again in Q4 2026. The comparison is then 78.4 thousand rather than the surge level of 85.2 thousand, so a similar fall would show real shrinkage and not just a hard comparison. Where to see it: Key figures table on page 1 of the Q4 2026 report, due 2027-02-17.
- Local-currency net sales growth stays below 4% while deliveries keep falling year on year, showing that order value is the only source of growth after the checkout and marketing fixes. Where to see it: Net sales growth excluding currency effects, deliveries and average order value in the Q4 2026 report and the next interim reports.
- Rolling 12-month EBIT margin falls below 6.0%, the record's own contradiction level, which would put it under the full-year 2025 margin of 6.2%. Where to see it: LTM or full-year EBIT margin in the key figures table of each report.
- Sales and marketing expenses rise clearly above the LTM level of 10.3% of net sales while new customer acquisition still declines year on year, showing that growth can no longer be obtained at an acceptable cost. Where to see it: Sales and marketing in % of net sales in the key figures table, read with the CEO's comments on new customers acquired.
- Management withdraws, lowers or delays the target of net sales above SEK 1.5bn in 2028 or the long-term EBIT margin target of about 7-9%. Where to see it: Financial Targets section of the interim and year-end reports, and capital markets communications.

Numbers in this review that were not found in its input, to be checked by hand: 73.4, 57.5, 91.8.

## Monitoring (Step 12)

The Q4 report on 2027-02-17 shows active customers and the 2026 dividend proposal.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Active customers | Active customers stop falling year on year | A second quarter of decline near 9% | open |
| Growth target | Local-currency growth returns to 7-9% | Growth stays below 4% | open |
| Dividend | Dividend in line with the policy | Dividend cut | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 7.50 % | below 6 | r12 | open | Base case 8%; LTM EBIT margin 8.9% at Q3 2026. |

Triggers:

- report, 2027-02-17
- rerun, 2027-02-17
- price_below, SEK 59

## Decision for the owner

Step 9 stopped: decision price SEK 59.0 against SEK 80.5 on 2026-11-30. Decide whether Cheffelo goes on the watchlist with a price trigger at SEK 59.0 and a rerun after the Q4 report on 2027-02-17.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Cheffelo, close 2026-11-30 (snapshot 2026-12-01)
- CHEF-RUN-2026-12-01 (other): Cheffelo pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/CHEF/model_inputs.yaml
- CHEF-YE2025 (company_pdf): Cheffelo AB (publ) Delårsrapport för fjärde kvartalet och helåret 2025 <https://storage.mfn.se/4eba787e-e25e-4a3f-a4f3-872cf03cda6f/q4-2025-cheffelo-swe.pdf>
- CHEF-Q3-2026 (company_pdf): Cheffelo AB (publ) Interim Report January-September 2026 <https://storage.mfn.se/9d501f9e-a440-400c-89ca-9c31a192396e/q3-2026-cheffelo-eng.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
