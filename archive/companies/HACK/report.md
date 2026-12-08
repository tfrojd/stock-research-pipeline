# Hacksaw (HACK)

Record `HACK-2026-11-03` (schema 0.5.0). Analysis date 2026-11-03, data cutoff 2026-11-03.
Price used: SEK 57.70 on 2026-11-03. Report currency EUR, price currency SEK.
FX: EUR/SEK 11.3400 on 2026-11-03 (source HACK-RUN).
Model: `src.models.scenario`, commit `db72ce918d`, workbook `companies/HACK/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | A 10% return needs 2031 EPS below today's level. |
| 2 | conditional | Economics are clear, but game hits are hard to predict. |
| 3 | conditional | Excellent returns, unproven durability. |
| 4 | conditional | Candid on the roadmap error, but the 30% target looks detached. |
| 5 | conditional | Net cash protects the company, not its revenue. |
| 6 | pass | Base case EPS reaches about EUR 0.76 in 2029. |
| 7 | pass | A 5% sales miss cuts EBIT only about 6%. |
| 8 | pass | Cash conversion is strong, with a few items to monitor. |
| 9 | stop (valuation) | Attractive multiples, but the margin required is not quite met. |
| 10 | pass | The core risk is decay plus regulation, not the Q3 miss. |
| 12 | pass | The main test is Q4 and Q1 sequential revenue. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 4.24 | pe 7x | 31.88 |
| base | 50% | 8.60 | pe 10x | 80.82 |
| bull | 20% | 12.12 | pe 13x | 141.09 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 170 | 290 | 400 |
| EBIT margin, exit year (decimal) | 0.7200 | 0.8000 | 0.8200 |
| Net financial cost, exit year (millions) | -3 | -3 | -3 |
| Cumulative dividends per share to exit (per share) | 8.5000 | 11.9000 | 14.2000 |
| Tax rate (scenario-specific) (decimal) | 0.1500 | 0.0800 | 0.0800 |

## Valuation

- Weighted value: SEK 78.19
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 55 (rounded to 1)
- The price used (SEK 57.70) is above the decision price.
- Margin of safety rationale: One 30% margin on final value. Low debt justifies less margin than Duni on ruin risk, but opaque revenue, short history and jump risk justify more on irreversibility and information asymmetry.
  - uncertainty: opaque revenue, short history
  - irreversibility: jump risk
  - information asymmetry: opaque revenue

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 0.99% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at a constant EBIT margin |
| delta | net_sales | 0.86% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at a constant EBIT margin |
| delta | ebit_margin | 1.23% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 1.07% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 78.76 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 78.19) |
| rho | required_return | -1.80% | % per 100 bp | % change in weighted value for +100 bp required return |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- ASSUMPTION: EPS is converted to SEK at EUR/SEK 11.34, the rate implied by Börsdata's Q3 figures (Börsdata-implied, not a market rate). [HACK-RUN]
- INFERENCE: Record scenario EPS is shown in SEK (EUR EPS x 11.34) to match the value currency. [HACK-RUN]

## Unknowns

- Dividend timing (totals only in the doc; modelled as equal May 2027 and May 2028 payments). How to find out: Hacksaw dividend policy and AGM notices.

## Monitoring (Step 12)

The next reports should show whether revenue resumes growth from the Q3 level. Q4 is usually seasonally stronger, and comparison is EUR 55.1m in Q4 2025. Regulatory news needs its own review. A market closure matters only with evidence of revenue exposure, so ask for the size before reacting.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Sequential revenue | Q4 clearly above EUR 58.1m, and Q1 holds it | Flat or lower despite seasonality | open |
| Revenue versus rounds | Revenue grows in line with rounds | Rounds grow while revenue lags again | open |
| Revenue per game | Decline stabilizes | Falls further as releases rise | open |
| Hit concentration | Top 10 share falls below 50% with new hits | Share keeps rising | open |
| Customers | Current concentration disclosed, and largest customer share falling | No disclosure, or loss of a top account | open |
| Licensed markets | Current share disclosed and rising | Revenue depends on markets without local licensing | open |
| Margin | Stays near 80% without capitalization flattering it | Falls because of take rates or competition | open |
| Leadership | Gaming roadmap stabilizes under the new structure | More key departures | open |
| Capital return | Buyback executed at scale, with shares canceled or clearly justified | Cash accumulates or funds speculative verticals | open |
| Targets | Realistic medium-term guidance replaces the unchanged 30% message | Target remains unrelated to results | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Q4 revenue | `revenues` | > 58.10 EUR m | - | quarter | open | Step 12: 'Q4 clearly above EUR 58.1m, and Q1 holds it'. Börsdata revenue is SEK labelled EUR (correction HACK-C1): convert at the period's rate before comparing. |

Triggers:

- report, no date given
- price_below, SEK 55

## Decision for the owner

Step 9 was a narrow stop: model decision price SEK 55 at a 30% margin vs SEK 57.7 at the run. Decide whether to keep Hacksaw on the watchlist for the Q4 report.

## Sources

- HACK-RUN (other): HACK manual 12-step run doc (Claude Docs), run 2026-11-03; verbatim extract in docs/manual-runs/HACK.md <https://claude.ai/artifact/YLKd8Le2d3N8ShyWoBzFU4>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
