# Limitations and a small evaluation

## Limitations

**Judgment**

- **The valuation depends on the exit P/E.** In the three Haiku reruns it moved the decision price more than all other changes
  together. It is now capped, but the cap uses reported earnings, which for Upsales include a business that has left.
- **Code can require an argument, not judge it.** Four of the last five saved runs used 35/45/20, which looks like a new default.
- **Nothing is scored against outcomes yet.** Agreement with an earlier model shows consistency, not accuracy.
- **The cap follows reported earnings.** A one-off profit makes today's P/E low, and the cap with it. Hexagon is valued too low for
  that reason, and Upsales perhaps too high.
- **Red-team findings change nothing by themselves.** No scenario has been changed because of one.

**Sources and data**

- **Haiku reads only the saved reports.** It has no web access. Nordrest's Q3 report and the outcome of Boliden's meeting on the
  Nexa deal are missing.
- **Changes in what a company owns are not detected by code.** Upsales' FY2025 figures include a business that was distributed to
  shareholders in 2026. Such changes are added by hand, with sources, as `basis_notes` in `reference.yaml`.
- **P/E histories are short,** at most about five years and 20 months for Nordrest.
- **Periods cannot always be checked.** Code could read the period from the table for 80 of 95 facts in the three reruns. It
  can also misread a quarter-end balance in a table of quarters.
- **Full runs need a price and reports in the same currency,** and assume calendar fiscal years.

**Funnel**

- **The two triages disagree about the buy candidates.** Hacksaw and I-Tech passed the pilot's triage and were stopped by the newer
  one, which let 30 of 170 companies through. 17 of those have no full analysis yet. A company the triage stops never gets a full analysis, so such misses are normally not seen.
- **Step 2 of triage filters nothing.** It was "conditional" for all 170 companies, so Step 1 decides alone.
- **Triage was run at 8%, before the move to 6%.** The rate feeds the growth that the price implies, so the 30 companies that
  proceed could change.
- **The Q-score weights are judgment.** They have not been calibrated.
- **Not built:** automatic reruns when a report comes out, and scoring of the probabilities.

## Repeat runs

Same prompt, same inputs, same model, unless noted. These samples are small and show that answers vary, not by how much in
general.

| Test | Result |
| --- | --- |
| Triage, 30 companies run twice | 3 changed between proceed and stop (Avtech, Boliden, Scandic) |
| Upsales full run, two replies | Decision price 29.7 and 24.8, with the share price at 25.4 between them |
| Upsales full run with the cap, two saved runs | Decision price 25.0 and 28.8, again on both sides of 25.4 |
| Nordrest full run, two replies | Decision price 216 and 208, both below the share price of 270 |

In the two pairs without the cap, the second reply was discarded because it failed a check, and it was valued here only for comparison. For
that Upsales pair, one line of the prompt, about page references, changed between the two replies.

## Cost and time per company

Haiku through the Claude Code CLI. Cost is what the same tokens would cost on the API. Time is model time.

| Step | Cost | Time |
| --- | --- | --- |
| Triage, average of 171 companies | USD 0.002 | 11 s |
| Full run and red team, Nordrest | USD 0.07 | 8 min |
| Full run and red team, Upsales | USD 0.09 | 9 min |
| Full run and red team, Boliden, including one retry | USD 0.31 | 11 min |

Not included: extracting the reference facts from the reports, which was done in coding sessions and not measured.

Sources: [triage](../archive/docs/pilot/triage_v1_1_2026-12-07_triage-v2.md), [model comparison](../archive/docs/pilot/triage_compare_2026-12-07.md),
[first Haiku runs](../archive/docs/pilot/haiku_full_runs_2026-12-07.md), [reruns](../archive/docs/pilot/haiku_full_runs_2026-12-07b.md),
[Upsales with the cap](../archive/docs/pilot/upsales_exit_pe_cap_2026-12-07c.md).
