# Lundin Gold (LUG)

Record `LUG-2026-11-18` (schema 0.5.0). Analysis date 2026-11-18, data cutoff 2026-11-18.
Price used: SEK 658 on 2026-11-17. Report currency USD, price currency SEK.
FX: USD/SEK 10.0700 on 2026-11-17 (source LUG-RUN).
Model: `src.models.mine`, commit `db72ce918d`, workbook `companies/LUG/model.xlsx`.

## Gates

The run stopped at Step 1 (valuation), Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | stop (valuation) | The price looks rich, not cheap, at a 10% hurdle. |
| 2 | conditional | The mine is understandable; the gold price is not forecastable. |
| 3 | pass | Bottom-quartile costs, about 10 g/t grade and growing reserves. |
| 4 | pass | Disciplined payouts, but a related-party silver deal and worse safety. |
| 5 | conditional | Financially robust, but one mine in one country. |
| 6 | pass | Value is mostly gold price x ounces x mine life. |
| 7 | conditional | Each 1% move in gold moves value about 1.45%. |
| 8 | pass | LTM cash flow is flattered by lagged taxes. |
| 9 | stop (valuation) | Market price is about 2.4x my weighted value. |
| 10 | pass | My model may be too conservative on district growth. |
| 12 | pass | Expansion decision in Q4 2026 and the Ecuador tax dispute. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | not set | dcf | 152.47 |
| base | 50% | not set | dcf | 273.85 |
| bull | 20% | not set | dcf | 435.52 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Gold price, real USD/oz (USD/oz) | 2800 | 3770 | 4700 |
| Gold output, koz per year (koz) | 480 | 500 | 540 |
| Remaining mine life (years) | 11 | 14 | 17 |
| Share of the tax assessment deducted (decimal) | 1 | 0.5000 | 0.0000 |

## Valuation

- Weighted value: SEK 269.77
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 202 (rounded to 1)
- The price used (SEK 658) is above the decision price.
- Margin of safety rationale: The doc would use 25-30%; 25% is applied (acceptance table). Financial ruin risk is low, but the single-country, single-asset exposure creates irreversible risks, and the controlling family and management know far more about Ecuador than outsiders.
  - irreversibility: single-country, single-asset exposure
  - information asymmetry: controlling family and management know far more about Ecuador

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | gold_price | 1.40% | % per 1% gold | % change in weighted value for +1% gold in every scenario and in year-1 spot |
| vega | scenario_probabilities | 271.78 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 269.77) |
| rho | required_return | -5.56% | % per 100 bp | % change in weighted value for +100 bp real discount rate |
| theta | time | not set | % per year | Stated input, not computed: not set for this run |

## Macro and binary flags

- gold price (commodity): Scenario input (real USD/oz held flat); not forecast. Year 1 at spot.
- Ecuador tax and fiscal terms (regulatory): USD 154m tax assessment deducted in bear, half in base; leakage held at 36% of margin.

## Key facts and claims

- INFERENCE: Discounting convention is not stated in the doc. End-of-year cash flows from 2027 (t = 1..life), with 2027 at spot, reproduce the doc's 152/274/435; mid-year does not. [LUG-RUN]

## Unknowns

- Exact convention for 'with 2027 at today's spot' (modelled as year 1 of the life at spot, later years at scenario gold). How to find out: Confirm with the run doc's Step 6 workings.

## Monitoring (Step 12)

The next test is the Q4 expansion decision, then the year-end reserve update and Q4 report in early 2027. A price near SEK 200 with the thesis intact would be the signal to re-run Step 9.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Expansion decision | High-return capex with clear added ounces | High capex, delays or weak returns | open |
| Reserves | Strong growth, especially from new zones | Depletion not replaced | open |
| AISC | Stays near guidance as gold moves | Rises faster than royalties explain | open |
| Gold price | Sustained level above USD 4,500 | Extended period below USD 3,400 | open |
| Ecuador | Fair mediation outcome and stable fiscal terms | New taxes, permit problems or security incidents | open |
| Safety | Incident rates improve | Repeated serious incidents | open |
| Capital return | Payout stays tied to normalized FCF | Payout funded beyond cash generation | open |
| Governance | Clear terms on any further related-party deals | More related-party value transfer | open |

Triggers:

- news, no date given
- report, no date given
- price_below, SEK 200
- price_below, SEK 202

## Decision for the owner

Step 9 stopped: model decision price SEK 202 at a 25% margin vs SEK 658 at the run, a price about 2.4x the weighted value. Decide whether Lundin Gold stays on the watchlist given the gold price and Ecuador flags.

## Sources

- LUG-RUN (other): LUG manual 12-step run doc (Claude Docs), run 2026-11-18; verbatim extract in docs/manual-runs/LUG.md <https://claude.ai/artifact/XbXzt8CY9Nakpjoha4pc9N>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
