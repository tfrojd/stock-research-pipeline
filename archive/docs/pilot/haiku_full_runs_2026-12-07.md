# Full runs on Haiku: test on three companies, 2026-12-07

Steps 1-9 and 12 in one call (`src/analysis/full_run.py`), then a separate red team, all on `claude-haiku-5-5`. Required
return 8%, margin of safety 15%. Prices are the close on 2026-12-04. All three stopped at Step 9 (valuation).

| Company | Weighted value | Decision price | Price | Price above decision price |
| --- | --- | --- | --- | --- |
| Nordrest | SEK 289.59 | SEK 246 | SEK 270.00 | 9.8% |
| Upsales | SEK 21.61 | SEK 18.40 | SEK 25.40 | 38.0% |
| Boliden | SEK 453.20 | SEK 385 | SEK 499.70 | 29.8% |

## Nordrest against the 2026-12-01 run

| | 2026-12-01 run | Haiku run |
| --- | --- | --- |
| Probabilities, bear / base / bull | 30 / 50 / 20% | 30 / 50 / 20% |
| 2029 net sales, SEK m | 2,800 / 3,600 / 4,300 | 2,545 / 3,463 / 4,452 |
| EBIT margin | 7.5 / 9.5 / 10.5% | 8 / 10 / 12% |
| Exit P/E | 11 / 14 / 16 | 11 / 15 / 20 |
| Present value, SEK | 126 / 258 / 384 | 123 / 279 / 565 |
| Main uncertainty | Re-tendering of defence contracts | Timing of defence orders, and the margin |

| Step | Weighted value | Decision price |
| --- | --- | --- |
| 2026-12-01 run (10%, 30% margin of safety) | 243.6 | 171 |
| New date and 8% required return | 253.1 | 177 |
| 15% margin of safety | 253.1 | 215 |
| Haiku's scenarios (the saved run) | 289.6 | 246 |

Haiku left net cash out because it saw the cash as partly committed to acquisitions. With net cash added (SEK 8.46 a share),
the decision price would be 222 with the old scenarios and 253 with Haiku's. Almost all of Haiku's increase comes from the
bull case (P/E 20 and a 12% margin).

## Quality

Checked by code and against the PDFs:

- No invented figures were found. Code checked that every listed fact is printed on its cited page. In claims and findings,
  a separate check found the figures in the reports or the input, apart from Haiku's own assumptions. Some have the wrong page.
- Confirmed errors: Nordrest's hospital and elderly-care decline is called unexplained, but the page explains it (a kitchen taken back
  in-house). Upsales' headcount of 69 is cited to the year-end report, which says 67.
- Corrected later: Nordrest's first-half dividends of SEK 108.2m were listed here as an error. The figure is right for the
  parent's shareholders. The cash flow statement shows 124.9m because it includes 16.7m to minority owners.
- Probabilities are 30 / 50 / 20 for all three companies, so they look like a default and not a judgment.
- The exit P/E has no source in any run. The red team named it the weakest assumption for Nordrest and Boliden.
- The runs read only the saved reports. Nordrest's Q3 report is missing, and so is the outcome of Boliden's meeting on
  the Nexa deal (2026-11-23). Boliden is valued without Nexa.
- Boliden's value depends on metal prices. Haiku did not stop it for that.
- The red team asked for more weight on the bear side in all three. No scenario was changed.

Two errors in the runner were found and fixed during the test. Sales started from Börsdata's revenues, which can be total
income; they now start from the company's printed net sales (decision price 251 to 246 for Nordrest, 20.3 to 18.4 for
Upsales). Net cash could have missed debt lines; no saved run was affected. The runs were rebuilt from the same replies and
got new red teams. The Upsales record still has a claim that the sales base needs correcting; that is now done.

## Cost and time (API-equivalent)

| Company | Final analysis and red team | Including repeated red teams |
| --- | --- | --- |
| Nordrest | USD 0.10, 11 min | USD 0.20, 22 min |
| Upsales | USD 0.06, 7 min | USD 0.10, 11 min |
| Boliden | USD 0.22, 10 min | the same |

Rejected replies: one of four analysis replies, and three of eight red-team replies. Two used an excluded word and two broke
the format before the reply schema was enforced.

The rerun with the new valuation step is in [haiku_full_runs_2026-12-07b.md](haiku_full_runs_2026-12-07b.md).
