# Upsales with capped exit multiples, 2026-12-07

Two full runs on `claude-haiku-5-5` with prompt `full-run-v3` and the same inputs. Required return 6%, margin of safety 15%, price
SEK 25.40 (close 2026-12-04). Only the first run has a red team.

## Result

| Run | Weighted value | Decision price | Price | Step 9 |
| --- | --- | --- | --- | --- |
| `2026-12-07b`, before this change | SEK 34.95 | SEK 29.70 | SEK 25.40 | Pass |
| Discarded reply from that test | | SEK 24.80 | SEK 25.40 | Stop |
| `2026-12-07c` | SEK 29.36 | SEK 25.00 | SEK 25.40 | Stop |
| `2026-12-07c-repeat` | SEK 33.89 | SEK 28.80 | SEK 25.40 | Pass |

**The two new runs fall on opposite sides of the price.** The cap does not settle Upsales. A single run's pass or stop should not
be relied on here.

## What changed

- **Cap.** The model uses no exit P/E above the lower of today's P/E (15.7) and the median of the company's own history (35.6).
  It applies to all three scenarios. The record keeps the run's own multiple and shows where the cap applied.
- **Aira, which was distributed to shareholders in May 2026.** It had no revenue in 2025, so the sales base of SEK 152.0 million
  was right. It did have costs: FY2025 EBIT was SEK 32.8 million without it, against 28.2 million reported. That is a margin
  of 21.6%, not 18.6%. The pro forma figure is the company's own and unaudited.
- **Dividend.** The earlier runs started from SEK 0.75 a share, which the board had proposed in February. The annual general meeting
  decided on no cash dividend for 2025, and the Aira shares were distributed instead. The model now starts from zero.

Sources, with pages: [reference.yaml](../../../companies/UPSALE/reference.yaml).

## Assumptions, bear / base / bull

| Run | Probabilities, % | Sales growth a year, % | EBIT margin, % | Haiku's exit P/E | Used in the model |
| --- | --- | --- | --- | --- | --- |
| `2026-12-07b` | 35 / 45 / 20 | 1 / 5 / 10 | 15 / 22 / 28 | 12 / 18 / 26 | 12 / 18 / 26 |
| `2026-12-07c` | 35 / 45 / 20 | 3 / 6 / 10 | 18 / 25 / 30 | 11 / 15 / 20 | 11 / 15 / 15.7 |
| `2026-12-07c-repeat` | 35 / 45 / 20 | 3 / 8 / 13 | 19 / 27 / 33 | 11 / 15 / 18 | 11 / 15 / 15.7 |

The multiples in the model are now the same in both runs. The difference comes from sales growth and margins, in about equal parts.

## Decision price if one thing is different

| | `2026-12-07b` | `2026-12-07c` | `2026-12-07c-repeat` |
| --- | --- | --- | --- |
| As saved | 29.7 | 25.0 | 28.8 |
| No cap | 29.7 | 27.0 | 30.1 |
| Cap at 15.7 | 23.7 | 25.0 | 28.8 |
| Cap at 11.8, see below | 19.3 | 20.7 | 23.7 |
| Dividend of 0.75 a share in 2027 and 2028 | 29.7 | 26.2 | 30.0 |

## What is still weak

- **The cap may be too high for Upsales.** Today's P/E of 15.7 uses twelve months of earnings that still carry Aira's costs. Without
  Aira's losses in the first half of 2026 and the separation costs, those earnings are SEK 2.15 a share instead of 1.61, and
  the P/E is about 11.8. The scenarios use margins without Aira but a cap that includes it. At 11.8, all three runs
  are below the price. Aira's loss in Q4 2025 is not printed and is not in this figure.
- **Zero dividends may be too low.** The company paid SEK 1.50 a share for 2024. With a starting point of zero, no growth rate
  gives a dividend, and the model counts no cash built up until 2028.
- **35 / 45 / 20 is a default in practice.** Both new Upsales runs, the last one and Boliden's all have it.
- **The red team's main objections:** sales grow faster than recurring revenue (10.9% against 4.7% in Q3), no scenario tests
  rising churn, and the cap partly restates the market price. It wants more weight on the bear case. No scenario was changed.
- **An unexplained line.** The cash flow statement shows SEK 17.2 million as dividend paid in 2026, although no cash dividend was
  decided. It may be the cash that left with Aira. The reports do not say.

## Cost and time (API-equivalent)

| Run | Analysis replies rejected | Cost | Model time |
| --- | --- | --- | --- |
| `2026-12-07c`, with red team | 1 of 2 | USD 0.11 | 10 min |
| `2026-12-07c-repeat` | 1 of 2 | USD 0.06 | 5 min |

Both rejections were for figures cited to the wrong page or period.
