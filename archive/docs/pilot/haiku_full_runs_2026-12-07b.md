# Full runs on Haiku with the new valuation step, 2026-12-07

Nordrest, Upsales and Boliden again, with prompt `full-run-v2` and separate red teams, all on `claude-haiku-5-5`. Prices are
the close on 2026-12-04 and the margin of safety is 15%, as in the [first runs](haiku_full_runs_2026-12-07.md). **The
required return is now 6%. The first runs used 8%.**

## Result

| Company | Weighted value | Decision price | Price | Step 9 |
| --- | --- | --- | --- | --- |
| Nordrest | SEK 253.66 | SEK 216 | SEK 270.00 | Stop |
| Upsales | SEK 34.95 | SEK 29.70 | SEK 25.40 | Pass |
| Boliden | SEK 364.59 | SEK 310 | SEK 499.70 | Stop |

Upsales passes because of its exit multiples, not because of the required return. See "What is still weak".

## Decision price at 8%, 7% and 6%

The scenarios are the same across each row, so the difference along a row comes from the rate alone.

| | 8% | 7% | 6% |
| --- | --- | --- | --- |
| Nordrest, 2026-12-01 run, with a 15% margin of safety | 215 | 219 | 223 |
| Nordrest, first Haiku run | **246** | 251 | 256 |
| Nordrest, new run | 208 | 212 | **216** |
| Upsales, first Haiku run | **18.4** | 18.7 | 19.1 |
| Upsales, new run | 28.7 | 29.2 | **29.7** |
| Boliden, first Haiku run | **385** | 393 | 400 |
| Boliden, new run | 299 | 304 | **310** |

Bold is the saved run. The 2026-12-01 run was saved at 171, with 10% and a 30% margin of safety; its row uses the price date and
scenarios of that run.

## What moved the decision price

| Step, one change at a time | Nordrest | Upsales | Boliden |
| --- | --- | --- | --- |
| First Haiku run, 8% | 246 | 18.4 | 385 |
| Required return 6% | 256 | 19.1 | 400 |
| Net cash always in | 263 | 20.8 | 400 |
| New exit P/Es | 205 | 28.0 | 317 |
| New probabilities | 206 | 27.2 | 307 |
| New sales, margins and dividends | 216 | 29.7 | 310 |

The exit P/E moves the result more than everything else together.

## Assumptions, bear / base / bull

| | Run | Probabilities, % | Exit P/E | EBIT margin, % |
| --- | --- | --- | --- | --- |
| Nordrest | 2026-12-01 | 30 / 50 / 20 | 11 / 14 / 16 | 7.5 / 9.5 / 10.5 |
| | First Haiku | 30 / 50 / 20 | 11 / 15 / 20 | 8 / 10 / 12 |
| | New | 32 / 46 / 22 | 9 / 12 / 14 | 8 / 10 / 12 |
| Upsales | First Haiku | 30 / 50 / 20 | 9 / 13 / 18 | 12 / 20 / 28 |
| | New | 35 / 45 / 20 | 12 / 18 / 26 | 15 / 22 / 28 |
| Boliden | First Haiku | 30 / 50 / 20 | 8 / 12 / 14 | 8 / 14 / 17 |
| | New | 35 / 45 / 20 | 11 / 10 / 8.5 | 10 / 15 / 18 |

## Exit P/E against the company's own history

| | Next-year basis: p25 / median / p75 | Months | Trailing basis: p25 / median / p75 | Trailing P/E now | New exit P/E |
| --- | --- | --- | --- | --- | --- |
| Nordrest | 9.7 / 11.5 / 12.4 | 20 | 16.6 / 19.2 / 20.9 | 16.1 | 9 / 12 / 14 |
| Upsales | 27.1 / 35.6 / 41.9 | 52 | 22.3 / 26.0 / 32.1 | 15.7 | 12 / 18 / 26 |
| Boliden | 8.2 / 10.1 / 11.3 | 52 | 9.7 / 10.7 / 12.8 | 9.9 | 11 / 10 / 8.5 |

The anchor is the next-year basis: the price at each month-end divided by the EPS of the four quarters that followed. The model
applies its exit multiple the same way, at the end of 2028 to 2029 EPS. A trailing multiple is not comparable with that.

## Are the inputs defensible now?

- **Boliden: yes, for the multiples.** They are inside the company's range, and the highest goes with the weakest earnings, as
  fits a cyclical company. The margins still have no metal price path behind them, and Nexa is left out.
- **Nordrest: more than before.** The bull multiple fell from 20 to 14. But the range rests on 20 months in which earnings
  rose fast, which pulls it down, so the value may now be too low.
- **Upsales: no.** See below.
- **Evidence: clearly better.** Of 175 figures in claims and step findings that appear in the reports, 171 are on the cited
  page. The other four are model inputs, or a line written by code. In the first runs it was 175 of 194. Periods were read
  from the table for 80 of 95 listed facts.

## What is still weak

- **Upsales passes Step 9 on its exit P/E.** The old range, 27 to 42, pulls the multiples up even though the prompt warns
  against it. The base case assumes 18, above today's 15.7. With every multiple capped at 15.7, the decision price is 23.7,
  below the price.
- **The answer depends on the draw.** A discarded Upsales reply gave 11 / 16 / 22 and a decision price of 24.8, also
  below the price. A discarded Nordrest reply gave 208 against 216.
- **Upsales' figures include a business it no longer owns.** Aira was distributed to shareholders in May 2026. The red team
  found this; no code check would. *Corrected later the same day: this text said that the sales base was too high. Aira had no
  revenue in 2025. It lowered EBIT instead. See the [next Upsales runs](upsales_exit_pe_cap_2026-12-07c.md).*
- **Probabilities may have a new default.** Upsales and Boliden both got 35 / 45 / 20, and so did the discarded Upsales reply.
  The reasons are specific and quoted, but the numbers do not follow from them. Code can require an argument, not
  judge it.
- **Some driver quotes are thin.** A table row label such as "Organisk tillväxt, %" passes the check.
- **The red team wants more weight on the bear side** for Nordrest and Upsales, and more on the tails for Boliden. No scenario
  was changed.
- **Missing sources are still missing:** Nordrest's Q3 report and the outcome of Boliden's meeting on Nexa (2026-11-23).

## Retries, cost and time (API-equivalent)

| Company | Analysis replies rejected | Red-team replies rejected | Cost | Model time | First run, cost and time |
| --- | --- | --- | --- | --- | --- |
| Nordrest | 0 of 1 | 0 of 1 | USD 0.07 | 8 min | USD 0.10, 11 min |
| Upsales | 0 of 1 | 0 of 1 | USD 0.09 | 9 min | USD 0.06, 7 min |
| Boliden | 1 of 2 | 0 of 1 | USD 0.31 | 11 min | USD 0.22, 10 min |

The checks were corrected while the test ran. They took "p25" and "75th" for a page and a figure, did not know "Jul-Sep" as a
quarter, and refused a percent sign. The Upsales reply was rejected for "p25" at first and was accepted unchanged after the
fix. Two other replies were discarded (USD 0.08, 9 min), and three calls were stopped midway, with no cost logged. Boliden's
rejection had two causes: the excluded word "hold", and capital employed, a balance at quarter-end that the check read as a
quarterly figure. The second was a false alarm and is not fixed.
