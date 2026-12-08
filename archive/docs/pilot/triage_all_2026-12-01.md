# Triage, all screen-v1 eligible companies, 2026-12-01

> In this public copy the models' written reasons are left out, because they quote Börsdata figures.

**What this is:** a one-model Steps 1-2 triage written in a Claude Code session (model `claude-opus-5-5`) of every company that passes the approved screen v1's eligibility filters (domicile, financials and real estate, liquidity, consistency, hard filters). It feeds no company record; Steps 3 and later need a full analysis and a clean gate.

- **Inputs:** exact runner inputs in `data/triage/inputs/all_2026-12-01/`, built with `src.analysis.triage_all` (via `triage_v1` and `triage.build_inputs`), prompt `triage-v0`. Only the input was used: no browsing, no outside knowledge.
- **Gate rule for this run only:** V1-V9 ran on fresh Börsdata data; V1 failing only because no company facts are extracted counts as a warning (`V1-no-facts`). Any other blocking failure excludes the company. Full Steps 3-12 still need a clean gate with V1 checked against extracted facts (docs/phase2-plan.md).
- **Reuse:** 29 pilot companies triaged on 2026-11-26 had unchanged inputs and reuse that reply.
- **Checks:** each reply validated against `TriageResult`, company id must match, recommendation wording rejected; one retry allowed. `stage_runs` rows use backend `session`, tokens and cost null.

## Funnel

- Universe: 903
- After domicile: 856; after financials and real estate: 701; after liquidity: 324; after consistency: 308; after hard filters (eligible): 160
- Excluded by the validation gate: 7
- Triaged: 153 valid
- Proceed to full analysis: 20

Time: Börsdata ingest and validation 9.5 min; writing and checking 124 new replies 5.2 min (2.5 s per company). Reused replies took no new time. Per-company wall time is in `stage_runs`.

## Summary

- Step 1: pass 12, unclear 85, fail 56
- Step 2: pass 2, conditional 150, stop 1
- Binary outcome flagged: 1
- Short history (fewer than 5 fiscal years): 8
- First-attempt check failures recovered on retry: 0

## Companies that proceed, by Q-score rank

- 1. Zinzino (ZZ B): Step 1 pass, Step 2 conditional, confidence medium
- 2. Hacksaw (HACK): Step 1 pass, Step 2 conditional, confidence medium
- 4. Nordrest (NREST): Step 1 pass, Step 2 conditional, confidence low
- 5. Scandic Hotels (SHOT): Step 1 unclear, Step 2 conditional, confidence low
- 6. Guldbrev (GULD): Step 1 unclear, Step 2 conditional, confidence low
- 7. Generic Sweden (GENI): Step 1 pass, Step 2 conditional, confidence medium
- 9. Veteranpoolen (VPAB B): Step 1 pass, Step 2 conditional, confidence medium
- 10. Betsson (BETS B): Step 1 pass, Step 2 conditional, confidence medium
- 11. Evolution (EVO): Step 1 unclear, Step 2 conditional, confidence low
- 16. I-Tech (ITECH): Step 1 pass, Step 2 conditional, confidence low
- 18. Hemnet (HEM): Step 1 unclear, Step 2 conditional, confidence low
- 20. Avtech (AVT B): Step 1 pass, Step 2 conditional, confidence low
- 21. Byggpartner (BYGGP): Step 1 pass, Step 2 conditional, confidence low
- 23. Synsam (SYNSAM): Step 1 unclear, Step 2 conditional, confidence low
- 49. Hexagon (HEXA B): Step 1 unclear, Step 2 conditional, confidence low
- 51. AAK (AAK): Step 1 pass, Step 2 conditional, confidence low
- 63. AcadeMedia (ACAD): Step 1 unclear, Step 2 conditional, confidence low
- 85. Cheffelo (CHEF): Step 1 pass, Step 2 conditional, confidence low
- 94. Attendo (ATT): Step 1 unclear, Step 2 conditional, confidence low
- 95. Nelly Group (NELLY): Step 1 pass, Step 2 conditional, confidence low

## Excluded by the validation gate

| Rank | Company | Failed checks |
| --- | --- | --- |
| 36 | NYAB (NYAB) | V3, V5 |
| 79 | Systemair (SYSR) | V3 |
| 106 | Pierce Group (PIERCE) | V5 |
| 108 | ITAB Group (ITAB) | V3 |
| 143 | XANO Industri (XANO B) | V5 |
| 146 | Eltel (ELTEL) | V5 |
| 149 | Actic Group (ATIC) | V5 |

## Per company

| Rank | Company | Gate | Step 1 | Step 2 | Proceed | Binary | Short history |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Zinzino (ZZ B) | pass (warn V6) | pass | conditional | yes | no | - |
| 2 | Hacksaw (HACK) | pass (warn V3, V6) | pass | conditional | yes | no | 2 fiscal years |
| 3 | Upsales (UPSALE) | pass | unclear | conditional | no | no | - |
| 4 | Nordrest (NREST) | pass (warn V6) | pass | conditional | yes | no | 4 fiscal years |
| 5 | Scandic Hotels (SHOT) | pass (warn V3, V6) | unclear | conditional | yes | no | - |
| 6 | Guldbrev (GULD) | pass (warn V6) | unclear | conditional | yes | no | 4 fiscal years |
| 7 | Generic Sweden (GENI) | pass (warn V3) | pass | conditional | yes | no | - |
| 8 | LumenRadio (LUMEN) | pass (warn V3) | unclear | conditional | no | no | - |
| 9 | Veteranpoolen (VPAB B) | pass | pass | conditional | yes | no | - |
| 10 | Betsson (BETS B) | pass (warn V6) | pass | conditional | yes | no | - |
| 11 | Evolution (EVO) | pass | unclear | conditional | yes | no | - |
| 12 | Qualisys (QSYS) | pass | unclear | conditional | no | no | 4 fiscal years |
| 13 | Softronic (SOF B) | pass (warn V4) | unclear | conditional | no | no | - |
| 14 | CombinedX (CX) | pass (warn V3) | unclear | conditional | no | no | - |
| 15 | Björn Borg (BORG) | pass | unclear | conditional | no | no | - |
| 16 | I-Tech (ITECH) | pass (warn V3, V6) | pass | conditional | yes | no | - |
| 17 | Proact IT (PACT) | pass (warn V6) | unclear | conditional | no | no | - |
| 18 | Hemnet (HEM) | pass (warn V6) | unclear | conditional | yes | no | - |
| 19 | Micro Systemation (MSAB B) | pass (warn V3, V6) | unclear | conditional | no | no | - |
| 20 | Avtech (AVT B) | pass (warn V3, V6) | pass | conditional | yes | no | - |
| 21 | Byggpartner (BYGGP) | pass (warn V3, V6) | pass | conditional | yes | no | - |
| 22 | eWork (EWRK) | pass | unclear | conditional | no | no | - |
| 23 | Synsam (SYNSAM) | pass (warn V3, V6) | unclear | conditional | yes | no | - |
| 24 | Clas Ohlson (CLAS B) | pass | fail | conditional | no | no | - |
| 25 | Arla Plast (ARPL) | pass (warn V6) | unclear | conditional | no | no | - |
| 26 | Prevas (PREV B) | pass (warn V3) | unclear | conditional | no | no | - |
| 27 | Boliden (BOL) | pass | unclear | conditional | no | no | - |
| 28 | Kopparbergs (KOBR B) | pass (warn V4) | fail | conditional | no | no | - |
| 29 | Mycronic (MYCR) | pass | unclear | conditional | no | no | - |
| 30 | Lime Technologies (LIME) | pass | unclear | conditional | no | no | - |
| 31 | Bahnhof (BAHN B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 32 | Volvo B (VOLV B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 33 | C-RAD (CRAD B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 34 | Railcare (RAIL) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 35 | Tele2 B (TEL2 B) | pass (warn V1-no-facts, V3) | fail | pass | no | no | - |
| 37 | Sweco B (SWEC B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 38 | Bravida (BRAV) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 39 | BioGaia (BIOG B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 40 | Kabe (KABE B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 41 | Truecaller (TRUE B) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 42 | Arctic Falls (ARFA) | pass (warn V1-no-facts) | unclear | conditional | no | no | 4 fiscal years |
| 43 | Engcon (ENGCON B) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 44 | CAG Group (CAG) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 45 | Axfood (AXFO) | pass (warn V1-no-facts) | fail | pass | no | no | - |
| 46 | Ericsson B (ERIC B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 47 | Loomis (LOOMIS) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 48 | RugVista (RUG) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 49 | Hexagon (HEXA B) | pass (warn V1-no-facts, V3) | unclear | conditional | yes | no | - |
| 50 | Sectra (SECT B) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 51 | AAK (AAK) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 52 | Skanska (SKA B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 53 | Momentum Group (MMGR B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 54 | RVRC Holding (RVRC) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 55 | Hexpol (HPOL B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 56 | Rusta (RUSTA) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 57 | Invisio (IVSO) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 58 | Cedergrenska (CEDER) | pass (warn V1-no-facts, V3, V6) | unclear | conditional | no | no | - |
| 59 | Coor Service Management (COOR) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 60 | MEKO (MEKO) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 61 | Terranor Group (TERNOR) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | 2 fiscal years |
| 62 | Electrolux Professional B (EPRO B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 63 | AcadeMedia (ACAD) | pass (warn V1-no-facts, V3) | unclear | conditional | yes | no | - |
| 64 | Epiroc B (EPI B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 65 | MedCap (MCAP) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 66 | OEM International (OEM B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 67 | Cloetta (CLA B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 68 | Atlas Copco A (ATCO A) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 69 | Plejd (PLEJD) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 70 | Dedicare (DEDI) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 71 | Alfa Laval (ALFA) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 72 | Absolent Air Care (ABSO) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 73 | Thule (THULE) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 74 | Sleep Cycle (SLEEP) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 75 | AQ Group (AQ) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 76 | CellaVision (CEVI) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 77 | New Wave (NEWA B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 78 | Addtech (ADDT B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 80 | SSAB B (SSAB B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 81 | Inission (INISS B) | pass (warn V1-no-facts, V3, V6) | unclear | conditional | no | no | - |
| 82 | Assa Abloy (ASSA B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 83 | Lifco (LIFCO B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 84 | Bilia (BILI A) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 85 | Cheffelo (CHEF) | pass (warn V1-no-facts, V3) | pass | conditional | yes | no | - |
| 86 | Peab (PEAB B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 87 | BTS Group (BTS B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 88 | CTT Systems (CTT) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 89 | SKF B (SKF B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 90 | Alligo (ALLIGO B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 91 | Hennes & Mauritz (HM B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 92 | Saab (SAAB B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 93 | Apotea (APOTEA) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 94 | Attendo (ATT) | pass (warn V1-no-facts) | unclear | conditional | yes | no | - |
| 95 | Nelly Group (NELLY) | pass (warn V1-no-facts, V3, V6) | pass | conditional | yes | no | - |
| 96 | Byggmax (BMAX) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 97 | Lagercrantz (LAGR B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 98 | Berner Industrier (BERNER B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 99 | Gränges (GRNG) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 100 | Sandvik (SAND) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 101 | AFRY (AFRY) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 102 | Alleima (ALLEI) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 103 | RaySearch Laboratories (RAY B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 104 | Essity B (ESSITY B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 105 | Paradox Interactive (PDX) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 107 | Ambea (AMBEA) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 109 | Midsona B (MSON B) | pass (warn V1-no-facts, V3, V6) | unclear | conditional | no | no | - |
| 110 | Camurus (CAMX) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 111 | SkiStar (SKIS B) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 112 | Indutrade (INDT) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 113 | G5 Entertainment (G5EN) | pass (warn V1-no-facts, V3, V6) | unclear | conditional | no | no | - |
| 114 | NCAB Group (NCAB) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 115 | Sotkamo Silver (SOSI) | pass (warn V1-no-facts, V3, V6) | unclear | conditional | no | no | - |
| 116 | Arjo (ARJO B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 117 | Nederman (NMAN) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 118 | Coffee Stain (COFFEE B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | 3 fiscal years |
| 119 | Eniro (ENRO) | pass (warn V1-no-facts, V3, V6) | unclear | conditional | no | no | - |
| 120 | Mips (MIPS) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 121 | Elanders (ELAN B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 122 | Lyko (LYKO A) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 123 | Husqvarna B (HUSQ B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 124 | Elon (ELON) | pass (warn V1-no-facts, V6) | unclear | conditional | no | no | - |
| 125 | Inwido (INWI) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 126 | Scandi Standard (SCST) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 127 | Rejlers (REJL B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 128 | Getinge (GETI B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 129 | NOTE (NOTE) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 130 | VBG Group (VBG B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 131 | Bufab (BUFAB) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 132 | Lindab (LIAB) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 133 | Instalco (INSTAL) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 134 | NCC B (NCC B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 135 | Enea (ENEA) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 136 | Bonesupport (BONEX) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 137 | FM Mattsson (FMM B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 138 | Nolato (NOLA B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 139 | Yubico (YUBICO) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 140 | Bergman & Beving (BERG B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 141 | Medicover (MCOV B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 142 | Genovis (GENO) | pass (warn V1-no-facts, V7) | fail | conditional | no | no | - |
| 144 | Ependion (EPEN) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 145 | Boozt (BOOZT) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 147 | Asmodee (ASMDEE B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | 3 fiscal years |
| 148 | Holmen B (HOLM B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 150 | Telia Company (TELIA) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 151 | Troax Group (TROAX) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 152 | Fagerhult (FAG) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 153 | Duni (DUNI) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 154 | Studsvik (SVIK) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 155 | Elekta (EKTA B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 156 | Ferronordic (FNM) | pass (warn V1-no-facts, V6) | unclear | conditional | no | no | - |
| 157 | BioArctic (BIOA B) | pass (warn V1-no-facts, V6) | fail | stop | no | yes | - |
| 158 | SCA B (SCA B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 159 | JM (JM) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 160 | Billerud (BILL) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |

Proceeding means only that the triage found the company worth a full Steps 3-10 analysis. Which companies get one is the owner's decision.

---
Generated by `src.analysis.triage_all --report`. Replies are in data/triage/session/all_2026-12-01/ (gitignored).
