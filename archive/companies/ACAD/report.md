# AcadeMedia (ACAD)

Record `ACAD-2026-11-18` (schema 0.5.0). Analysis date 2026-11-18, data cutoff 2026-11-18.
Price used: SEK 124.20 on 2026-11-18. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `db72ce918d`, workbook `companies/ACAD/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | 10.6% FCF yield, but political risk dominates. |
| 2 | conditional | The operations are clear; the policy outcome is a binary-like event. |
| 3 | pass |  |
| 4 | pass |  |
| 5 | conditional | One law could remove most Swedish profit. |
| 6 | pass |  |
| 7 | conditional | A 1% voucher cut costs about 6% of EBITA. |
| 8 | pass |  |
| 9 | stop (valuation) | Price is above the weighted value. |
| 10 | pass |  |
| 12 | pass | Government formation and any school-profit bill. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 4.86 | pe 10x | 59.86 |
| base | 45% | 10.50 | pe 11x | 101.99 |
| bull | 25% | 13.69 | pe 13x | 153.04 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Cumulative dividends per share to exit (per share) | 4.2000 | 8.4000 | 8.4000 |
| Extra value per share at exit (sum of parts) (per share) | 20 | 0.0000 | 0.0000 |
| EPS, exit year, given as an input (not computed) (per share) | 4.8600 | 10.5000 | 13.6900 |

## Valuation

- Weighted value: SEK 102.12
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 77 (rounded to 1)
- The price used (SEK 124.20) is above the decision price.
- Margin of safety rationale: 25% margin: the risk is irreversible, and the parties negotiating know much more about the likely policy than outside investors.
  - irreversibility: a profit ban would be irreversible
  - information asymmetry: negotiating parties know more about the likely policy

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| vega | scenario_probabilities | 102.56 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 102.12) |
| vega | scenario_probabilities | 111.43 | SEK | Weighted value, vega case 'tilt_up': probabilities bear/base/bull = 20%/45%/35% |
| vega | scenario_probabilities | 95.35 | SEK | Weighted value, vega case 'tilt_down': probabilities bear/base/bull = 40%/40%/20% |
| rho | required_return | -1.84% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.19 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 2300m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -1.80% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Swedish school and preschool profit ban (political): Binary-like policy outcome carried as the bear scenario (exposed EBITA 0 to shareholders, plus about SEK 20/share from a sale of the Swedish schools at 2x EBITA); not a normal DCF driver.

## Key facts and claims

- dividend_per_share, FY2025/26: 2.80 SEK units [ACAD-AGM2026 p4]
- dividends_paid, FY2025/26: 233 SEK millions [ACAD-YE2526 p6]
- dividends_paid, FY2025/26: 223 SEK millions [ACAD-YE2526 p18]
- ordinary_shares_outstanding, 2026-10-22: 95866206 units [ACAD-AGM2026 p2]
- redemption_program_max, FY2025/26: 430 SEK millions [ACAD-AGM2026 p18]
- ASSUMPTION: EPS (4.86/10.50/13.69) is an input from the doc, not computed; the doc's P&L notes (SEK 110m net financial cost, 21% tax) are not used. [ACAD-RUN]
- FACT: The Board proposes a FY2025/26 dividend of SEK 2.80 per share (AGM notice p4), record date 4 December 2026 and expected payment 9 December 2026 (p5). The AGM on 2 December 2026 has not resolved; a shareholder proposes SEK 0 (p5). [ACAD-AGM2026 p4]
- FACT: The year-end report gives two totals for dividends paid in FY2025/26: SEK 233m in the cash-flow commentary (p6) and SEK 223m in the cash flow statement (p18; also p19 and p26). Both are the FY2024/25 dividend paid during the year, not the FY2025/26 proposal. [ACAD-YE2526 p6]
- INFERENCE: Dividends are modelled as SEK 2.80 on 9 December 2026, 2027 and 2028 in base and bull (2027 and 2028 a flat projection), and SEK 1.40 on the same dates in bear: halved in the profit-ban case, the owner's choice 2026-11-19. PVs are 59.9/102.0/153.0 vs the doc's 59/99/151, weighted 102.1 vs 100, and a 25% decision price of 77 vs 75. Bear now matches; base and bull are SEK 3.0 and 2.0 above the doc, which implies the doc assumed less than SEK 2.80 a year there too. [ACAD-RUN, ACAD-AGM2026]

## Unknowns

- Whether the AGM on 2 December 2026 approves the SEK 2.80 dividend, and dividends after FY2025/26 (flat SEK 2.80 assumed in base and bull, SEK 1.40 in the profit-ban bear case). How to find out: AGM bulletin after 2 December 2026; dividend policy and later year-end reports.
- Which dividends the run doc assumed in its PVs (they imply less than SEK 2.80 a year). How to find out: Read the run doc's Step 9 workings.
- Per-share amount of the proposed voluntary redemption program (maximum SEK 430m, at most 4,168,095 ordinary shares; AGM notice p17-18). Not in the model. How to find out: Board decision after the AGM on 2 December 2026, and the information brochure.

## Monitoring (Step 12)

The next test is the government agreement, then any inquiry or bill on school profits. A price near SEK 75 with policy unresolved, or clear evidence that no ban will be enacted, would be the signal to re-run Step 9.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Government agreement | No profit ban, or only reporting and quality rules | Profit ban included for existing operators | open |
| Voucher policy | Vouchers keep pace with costs | A deduction for independent schools | open |
| Legal form | No ban on limited companies | Inquiry into banning limited companies | open |
| Transition | Long phase-in and fair compensation | Short timeline and no compensation | open |
| International growth | Organic growth and margins hold abroad | Acquisitions dilute returns | open |
| Pupils | Utilization rises in Sweden | Falling enrollment or school closures | open |
| Capital return | Buybacks continue at low valuations | Cash diverted to defensive acquisitions | open |

Triggers:

- news, no date given
- price_below, SEK 75
- price_below, SEK 77

## Decision for the owner

Step 9 stopped: model decision price SEK 77 (doc 75) vs SEK 124.2 at the run; the Swedish school-profit policy dominates. Decide whether to keep AcadeMedia on the watchlist through government formation, and whether dividends should be cut in the profit-ban scenario.

## Sources

- ACAD-RUN (other): ACAD manual 12-step run doc (Claude Docs), run 2026-11-18; verbatim extract in docs/manual-runs/ACAD.md <https://claude.ai/artifact/Vq9m3eJu2XLx1Ry9sz5BXz>
- ACAD-AGM2026 (press_release): Notice of Annual General Meeting of AcadeMedia AB (publ), 22 October 2026 <https://storage.mfn.se/0f91bb53-702d-4db8-9fde-1c12f70fb6dc/notice-of-annual-general-meeting-of-academedia-ab-publ.pdf>
- ACAD-YE2526 (company_pdf): AcadeMedia Year-end report July 2025 - June 2026 <https://storage.mfn.se/69ce2060-38c2-42fc-970e-33cee36425c8/academedia-interim-report-2526-q4.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
