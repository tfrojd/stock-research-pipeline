# Triage, one-model session fallback, 2026-11-24

> In this public copy the models' written reasons are left out, because they quote Börsdata figures.

**What this is:** a one-model fallback. The Steps 1-2 triage was written in a Claude Code session (model `claude-opus-5-5`, as configured for the session) because no Anthropic API key was available and the Claude Code CLI was not signed in. The companies are the 30 pilot companies from the **provisional** v0 screen (docs/phase2-plan.md). This is not a selection of companies, and it is not the Haiku 5.5 vs Sonnet 5.5 comparison, which can still run once Claude Code is signed in.

- **Inputs:** the exact runner inputs in `data/triage/inputs/`, dumped with `src.analysis.triage`, with the same system prompt (`triage-v0`). The session used only those inputs, with no browsing or extra data.
- **Checks:** each reply is validated against `TriageResult`, the company id must match, and recommendation wording is rejected.
- **Logging:** `stage_runs` rows use backend `session`. Token and cost fields are null (not measured); wall time per company is the session's elapsed time divided by the number of companies.
- **Exception (approved by the owner, 2026-11-24, this test only):** 28 of the 30 are blocked by the validation gate and were included as a one-off test. The gate still blocks real records, and no triage result here feeds a company record.

## Summary

- Companies: 30; valid replies: 30; failures after the one allowed retry: 0
- First-attempt check failures (recovered on retry): 1; TagMaster: reply contains recommendation wording (banned word)
- Step 1: pass 4, unclear 17, fail 9
- Step 2: pass 1, conditional 24, stop 5
- Proceed to full analysis: yes 13, no 17
- Binary outcome flagged: 7
- Gate status: passed 2, blocked 28

## Per company

| Rank | Company | Gate | Step 1 | Step 2 | Proceed | Binary | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Byggpartner (BYGGP) | blocked V1 | pass | conditional | yes | no | low |
| 2 | Hexagon (HEXA B) | blocked V1 | unclear | conditional | yes | no | low |
| 3 | CombinedX (CX) | blocked V1 | unclear | conditional | no | no | low |
| 4 | Zinzino (ZZ B) | blocked V1 | pass | conditional | yes | no | medium |
| 5 | Cheffelo (CHEF) | blocked V1 | unclear | conditional | yes | no | low |
| 6 | Botnia Gold (BOTX) | blocked V1 | unclear | stop | no | yes | low |
| 7 | Nordrest (NREST) | blocked V1 | unclear | conditional | yes | no | low |
| 8 | Lundin Mining (LUMI) | blocked V1 | unclear | stop | no | yes | low |
| 9 | SEHED Byggmästargruppen (SEHED B) | blocked V1 | pass | conditional | yes | no | low |
| 10 | Flowscape (FLOWS) | blocked V1 | unclear | conditional | no | no | low |
| 11 | Lundin Gold (LUG) | passed | fail | conditional | no | yes | medium |
| 12 | Nordic Flanges (NFGAB) | blocked V1 | fail | conditional | no | no | low |
| 13 | ShaMaran Petroleum (SNM SDB) | blocked V1 | unclear | stop | no | yes | low |
| 14 | Boliden (BOL) | blocked V1 | unclear | conditional | yes | no | low |
| 15 | TagMaster (TAGM B) | blocked V1,V3 | unclear | conditional | no | no | low |
| 16 | Tele2 B (TEL2 B) | blocked V1 | fail | pass | no | no | medium |
| 17 | Angler Gaming (ANGL) | blocked V1 | unclear | conditional | no | yes | low |
| 18 | Premium Snacks (SNX) | blocked V1 | unclear | conditional | yes | no | low |
| 19 | Hacksaw (HACK) | passed | pass | conditional | yes | no | medium |
| 20 | Gentoo Media (G2M) | blocked V1,V3 | unclear | conditional | no | no | low |
| 21 | Ogunsen (OGUN B) | blocked V1 | fail | conditional | no | no | low |
| 22 | LumenRadio (LUMEN) | blocked V1 | unclear | conditional | yes | no | low |
| 23 | Nitro Games (NITRO) | blocked V1,V5 | fail | stop | no | yes | low |
| 24 | Nilsson Special Vehicles (NILS) | blocked V1,V2 | fail | conditional | no | no | low |
| 25 | ProfilGruppen (PROF B) | blocked V1 | unclear | conditional | yes | no | low |
| 26 | Kabe (KABE B) | blocked V1 | fail | conditional | no | no | low |
| 27 | Fluicell (FLUI) | blocked V1 | fail | stop | no | yes | low |
| 28 | Vuxen Group (VUXEN) | blocked V1 | unclear | conditional | yes | no | low |
| 29 | Linjemontage (LMGAB) | blocked V1 | unclear | conditional | yes | no | low |
| 30 | Wonderful Times (WTG) | blocked V1 | fail | conditional | no | no | low |

## Companies that proceed past Step 2

- Byggpartner (BYGGP): Step 1 pass, Step 2 conditional; drivers: project margins, order intake, construction cycle, cost overruns on fixed-price contracts.
- Hexagon (HEXA B): Step 1 unclear, Step 2 conditional; drivers: software and sensor demand, operating margin, organic growth, acquisitions.
- Zinzino (ZZ B): Step 1 pass, Step 2 conditional; drivers: distributor count and productivity, new markets, product mix, currency.
- Cheffelo (CHEF): Step 1 unclear, Step 2 conditional; drivers: customer retention, order frequency, food and delivery costs, marketing spend.
- Nordrest (NREST): Step 1 unclear, Step 2 conditional; drivers: acquisitions, restaurant like-for-like sales, staff and food costs.
- SEHED Byggmästargruppen (SEHED B): Step 1 pass, Step 2 conditional; drivers: housing and construction demand, project margins, order book.
- Boliden (BOL): Step 1 unclear, Step 2 conditional; drivers: zinc, copper and precious metal prices, smelter margins, capital spending, energy costs.
- Premium Snacks (SNX): Step 1 unclear, Step 2 conditional; drivers: volume growth, raw material costs, retail customer terms.
- Hacksaw (HACK): Step 1 pass, Step 2 conditional; drivers: hit games, operator distribution, regulated markets, take rates.
- LumenRadio (LUMEN): Step 1 unclear, Step 2 conditional; drivers: wireless module design wins, customer concentration, R&D spending.
- ProfilGruppen (PROF B): Step 1 unclear, Step 2 conditional; drivers: aluminium demand, volume, metal price pass-through, capital spending.
- Vuxen Group (VUXEN): Step 1 unclear, Step 2 conditional; drivers: recruitment demand, consultant volumes, acquisitions.
- Linjemontage (LMGAB): Step 1 unclear, Step 2 conditional; drivers: grid and infrastructure contracts, project margins, capacity.

Proceeding means only that the triage found the company worth a full Steps 3-10 analysis on pipeline data. Every blocked company would first need its validation gate cleared.

---
Generated by `src.analysis.triage_session`. Replies are in data/triage/session/ (gitignored).
