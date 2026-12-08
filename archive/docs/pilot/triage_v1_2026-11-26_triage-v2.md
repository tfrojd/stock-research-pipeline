# Triage, the 30-company pilot, 2026-11-26

> In this public copy the models' written reasons are left out, because they quote Börsdata figures.

**What this is:** a one-model Steps 1-2 triage, one call per company through the cli backend (model `claude-haiku-5-5`), of the pilot companies (the top of screen v1), used to calibrate the prompt. It feeds no company record; Steps 3 and later need a full analysis and a clean gate.

- **Inputs:** exact runner inputs in `data/triage/inputs/v1_2026-11-26/`, built with `src.analysis.triage_all` (via `triage_v1` and `triage.build_inputs`), prompt `triage-v2`. Only the input was used: no browsing, no outside knowledge.
- **Gate rule for this run only:** V1-V9 ran on fresh Börsdata data; V1 failing only because no company facts are extracted counts as a warning (`V1-no-facts`). Any other blocking failure excludes the company. Full Steps 3-12 still need a clean gate with V1 checked against extracted facts (docs/phase2-plan.md).
- **Checks:** each reply validated against the reply schema, company id must match, recommendation wording rejected; one retry allowed. Calls: 30; API-equivalent cost USD 0.05; model time 5 min over 4 parallel workers.

## Funnel

- Universe: 903
- After domicile: 856; after financials and real estate: 701; after liquidity: 324; after consistency: 308; after hard filters (eligible): 160
- Excluded by the validation gate: 0
- Triaged: 30 valid
- Proceed to full analysis: 10

## Summary

- Step 1: pass 10, unclear 6, fail 14
- Step 2: pass 0, conditional 30, stop 0
- Binary outcome flagged: 0
- Short history (fewer than 5 fiscal years): 4
- First-attempt check failures recovered on retry: 0

## Agreement with the session baseline

The baseline is the 30 triage replies written earlier in a Claude Code session (14 proceed). It is another model's judgment, not a correct answer, so this measures consistency, not accuracy.

| Model | Compared | Step 1 | Step 2 | Proceed | Binary | All four | Baseline proceeds also proceeding | Extra proceeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `claude-haiku-5-5` | 30 | 10 (33%) | 30 (100%) | 22 (73%) | 30 (100%) | 8 (27%) | 8 of 14 | 2 |

- `claude-haiku-5-5` stops these baseline proceeds: HACK, BETS B, EVO, HEM, AVT B, BYGGP.

## Companies that proceed, by Q-score rank

- 1. Zinzino (ZZ B): Step 1 pass, Step 2 conditional
- 3. Upsales (UPSALE): Step 1 pass, Step 2 conditional
- 4. Nordrest (NREST): Step 1 pass, Step 2 conditional
- 5. Scandic Hotels (SHOT): Step 1 pass, Step 2 conditional
- 6. Guldbrev (GULD): Step 1 pass, Step 2 conditional
- 7. Generic Sweden (GENI): Step 1 pass, Step 2 conditional
- 9. Veteranpoolen (VPAB B): Step 1 pass, Step 2 conditional
- 16. I-Tech (ITECH): Step 1 pass, Step 2 conditional
- 23. Synsam (SYNSAM): Step 1 pass, Step 2 conditional
- 27. Boliden (BOL): Step 1 pass, Step 2 conditional

## Excluded by the validation gate

| Rank | Company | Failed checks |
| --- | --- | --- |

## Per company

| Rank | Company | Gate | Step 1 | Step 2 | Proceed | Binary | Short history |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Zinzino (ZZ B) | pass (warn V6) | pass | conditional | yes | no | - |
| 2 | Hacksaw (HACK) | pass (warn V3, V6) | unclear | conditional | no | no | 2 fiscal years |
| 3 | Upsales (UPSALE) | pass | pass | conditional | yes | no | - |
| 4 | Nordrest (NREST) | pass (warn V6) | pass | conditional | yes | no | 4 fiscal years |
| 5 | Scandic Hotels (SHOT) | pass (warn V3, V6) | pass | conditional | yes | no | - |
| 6 | Guldbrev (GULD) | pass (warn V6) | pass | conditional | yes | no | 4 fiscal years |
| 7 | Generic Sweden (GENI) | pass (warn V3) | pass | conditional | yes | no | - |
| 8 | LumenRadio (LUMEN) | pass (warn V3) | fail | conditional | no | no | - |
| 9 | Veteranpoolen (VPAB B) | pass | pass | conditional | yes | no | - |
| 10 | Betsson (BETS B) | pass (warn V6) | unclear | conditional | no | no | - |
| 11 | Evolution (EVO) | pass | unclear | conditional | no | no | - |
| 12 | Qualisys (QSYS) | pass | fail | conditional | no | no | 4 fiscal years |
| 13 | Softronic (SOF B) | pass (warn V4) | fail | conditional | no | no | - |
| 14 | CombinedX (CX) | pass (warn V3) | fail | conditional | no | no | - |
| 15 | Björn Borg (BORG) | pass | fail | conditional | no | no | - |
| 16 | I-Tech (ITECH) | pass (warn V3, V6) | pass | conditional | yes | no | - |
| 17 | Proact IT (PACT) | pass (warn V6) | fail | conditional | no | no | - |
| 18 | Hemnet (HEM) | pass (warn V6) | unclear | conditional | no | no | - |
| 19 | Micro Systemation (MSAB B) | pass (warn V3, V6) | fail | conditional | no | no | - |
| 20 | Avtech (AVT B) | pass (warn V3, V6) | unclear | conditional | no | no | - |
| 21 | Byggpartner (BYGGP) | pass (warn V3, V6) | fail | conditional | no | no | - |
| 22 | eWork (EWRK) | pass | fail | conditional | no | no | - |
| 23 | Synsam (SYNSAM) | pass (warn V3, V6) | pass | conditional | yes | no | - |
| 24 | Clas Ohlson (CLAS B) | pass | fail | conditional | no | no | - |
| 25 | Arla Plast (ARPL) | pass (warn V6) | unclear | conditional | no | no | - |
| 26 | Prevas (PREV B) | pass (warn V3) | fail | conditional | no | no | - |
| 27 | Boliden (BOL) | pass | pass | conditional | yes | no | - |
| 28 | Kopparbergs (KOBR B) | pass (warn V4) | fail | conditional | no | no | - |
| 29 | Mycronic (MYCR) | pass | fail | conditional | no | no | - |
| 30 | Lime Technologies (LIME) | pass | fail | conditional | no | no | - |

Proceeding means only that the triage found the company worth a full Steps 3-10 analysis. Which companies get one is the owner's decision.

---
Generated by `src.analysis.triage_run`. Replies are in data/triage/runs/v1_2026-11-26/ (gitignored).
