# RugVista (RUG)

Record `RUG-2026-11-04` (schema 0.5.0). Analysis date 2026-11-04, data cutoff 2026-11-04.
Price used: SEK 70.90 on 2026-11-03. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `db72ce918d`, workbook `companies/RUG/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | A 10% return needs about 14% EBIT margin and 10% annual EPS growth. |
| 2 | pass | Profit depends on gross margin and marketing efficiency. |
| 3 | conditional | Pricing is improving, but customer signals are mixed. |
| 4 | conditional | Candid reporting, with a recent CFO change. |
| 5 | pass | Net cash helps, but marketing dependence and thin liquidity remain. |
| 6 | pass | Base case EPS reaches about SEK 5.77 in 2029. |
| 7 | conditional | Each gross margin point changes EBIT by about 8%. |
| 8 | pass | Cash conversion is good, and the balance sheet is clean. |
| 9 | stop (valuation) | No margin of safety at the pre-report price. |
| 10 | pass | Q3 may be a peak-margin quarter. |
| 12 | pass | Next report is February 9, 2027. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 2.63 | pe 11x | 27.21 |
| base | 50% | 5.77 | pe 14x | 71.61 |
| bull | 20% | 7.75 | pe 17x | 114.52 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 900 | 1150 | 1300 |
| EBIT margin, exit year (decimal) | 0.0800 | 0.1350 | 0.1600 |
| Net financial cost, exit year (millions) | 2 | 2 | 2 |
| Cumulative dividends per share to exit (per share) | 4 | 6.5000 | 8 |

## Valuation

- Weighted value: SEK 66.87
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 50 (rounded to 1)
- The price used (SEK 70.90) is above the decision price.
- Margin of safety rationale: One 25% margin on final value: a contested moat, advertising dependence, thin liquidity and uncertainty about peak margins. Net cash lowers ruin risk, so the margin does not need to be extreme.
  - uncertainty: peak margins, contested moat
  - irreversibility: advertising dependence, thin liquidity

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.01% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at a constant EBIT margin |
| delta | net_sales | 0.93% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at a constant EBIT margin |
| delta | ebit_margin | 7.50% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 7.07% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 66.80 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 66.87) |
| rho | required_return | -1.85% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Unknowns

- Dividend timing (totals only; modelled as equal May 2027 and May 2028 payments). How to find out: Company dividend policy and AGM notices.

## Monitoring (Step 12)

The February 9, 2027 report is the first test of whether Q3's gross margin survives the supplier cost lag. Review any miss against gross margin and contribution after marketing, not headline revenue.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Gross margin | Stays near or above 65% through Q4 and Q1 | Falls back toward 63% | open |
| Marketing share | Stays near 29–30%, with growth intact | Rises to defend orders | open |
| Orders | Growth improves toward revenue growth | Falls while AOV stays high | open |
| Conversion | Orders per visit stabilizes | Declines again | open |
| Repeat orders | Non-first-time orders stabilize, or the company explains the drop | Keep falling | open |
| Trustpilot | Recovers to 4.6 or higher | Falls below 4.5 | open |
| AI and search | Traffic remains efficient and diversified | Paid share rises, or organic traffic falls | open |
| New CFO | Clear margin bridge and consistent reporting | Target or disclosure changes without explanation | open |
| Dividend | Payout reflects cash generation | Paid from cash while profit weakens | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| gross margin | `gross_income / revenues` | >= 65 % | below 63 | quarter | open | Step 12: 'Stays near or above 65% through Q4 and Q1' / 'Falls back toward 63%' |

Triggers:

- report, 2027-02-09
- price_below, SEK 50

## Decision for the owner

Step 9 stopped: model decision price SEK 50 vs SEK 70.9 (pre-report close). Decide whether RugVista stays on the watchlist for the report on 2027-02-09.

## Sources

- RUG-RUN (other): RUG manual 12-step run doc (Claude Docs), run 2026-11-04; verbatim extract in docs/manual-runs/RUG.md <https://claude.ai/artifact/M8jRPp6jQdXW2r1XQwb6TY>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
