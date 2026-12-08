# Triage, all screen-v1.1 eligible companies, 2026-12-07

> In this public copy the models' written reasons are left out, because they quote Börsdata figures.

**What this is:** a one-model Steps 1-2 triage, one call per company through the cli backend (model `claude-haiku-5-5`), of every company that passes screen v1.1's eligibility filters (domicile, financials and real estate, liquidity, consistency, hard filters). It feeds no company record; Steps 3 and later need a full analysis and a clean gate.

- **Inputs:** exact runner inputs in `data/triage/inputs/v1_1_2026-12-07/`, built with `src.analysis.triage_all` (via `triage_v1` and `triage.build_inputs`), prompt `triage-v2`. Only the input was used: no browsing, no outside knowledge.
- **Gate rule for this run only:** V1-V9 ran on fresh Börsdata data; V1 failing only because no company facts are extracted counts as a warning (`V1-no-facts`). Any other blocking failure excludes the company. Full Steps 3-12 still need a clean gate with V1 checked against extracted facts (docs/phase2-plan.md).
- **Checks:** each reply validated against the reply schema, company id must match, recommendation wording rejected; one retry allowed. Calls: 180; API-equivalent cost USD 0.29; model time 30 min over 4 parallel workers.

## Funnel

- Universe: 903
- After domicile: 856; after financials and real estate: 701; after liquidity: 324; after consistency: 308; after hard filters (eligible): 178
- Excluded by the validation gate: 7
- Triaged: 170 valid, 1 failed checks after the retry
- Proceed to full analysis: 30

## Summary

- Step 1: pass 30, unclear 24, fail 116
- Step 2: pass 0, conditional 170, stop 0
- Binary outcome flagged: 0
- Short history (fewer than 5 fiscal years): 8
- First-attempt check failures recovered on retry: 9

## Agreement with the session baseline

The baseline is the 153 triage replies written earlier in a Claude Code session (20 proceed). It is another model's judgment, not a correct answer, so this measures consistency, not accuracy.

| Model | Compared | Step 1 | Step 2 | Proceed | Binary | All four | Baseline proceeds also proceeding | Extra proceeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `claude-haiku-5-5` | 152 | 75 (49%) | 149 (98%) | 129 (85%) | 151 (99%) | 71 (47%) | 11 of 20 | 14 |

- `claude-haiku-5-5` stops these baseline proceeds: HACK, BETS B, EVO, ITECH, HEM, BYGGP, HEXA B, CHEF, NELLY.

## Companies that proceed, by Q-score rank

- 1. Zinzino (ZZ B): Step 1 pass, Step 2 conditional
- 3. Upsales (UPSALE): Step 1 pass, Step 2 conditional
- 4. Nordrest (NREST): Step 1 pass, Step 2 conditional
- 5. Scandic Hotels (SHOT): Step 1 pass, Step 2 conditional
- 6. Guldbrev (GULD): Step 1 pass, Step 2 conditional
- 8. Generic Sweden (GENI): Step 1 pass, Step 2 conditional
- 9. Veteranpoolen (VPAB B): Step 1 pass, Step 2 conditional
- 20. Avtech (AVT B): Step 1 pass, Step 2 conditional
- 23. Synsam (SYNSAM): Step 1 pass, Step 2 conditional
- 25. Boliden (BOL): Step 1 pass, Step 2 conditional
- 34. Sweco B (SWEC B): Step 1 pass, Step 2 conditional
- 45. AAK (AAK): Step 1 pass, Step 2 conditional
- 47. Loomis (LOOMIS): Step 1 pass, Step 2 conditional
- 65. AcadeMedia (ACAD): Step 1 pass, Step 2 conditional
- 66. Cloetta (CLA B): Step 1 pass, Step 2 conditional
- 68. Alfa Laval (ALFA): Step 1 pass, Step 2 conditional
- 79. Assa Abloy (ASSA B): Step 1 pass, Step 2 conditional
- 84. Securitas (SECU B): Step 1 pass, Step 2 conditional
- 93. Hennes & Mauritz (HM B): Step 1 pass, Step 2 conditional
- 97. Gränges (GRNG): Step 1 pass, Step 2 conditional
- 98. Attendo (ATT): Step 1 pass, Step 2 conditional
- 101. Beijer Alma (BEIA B): Step 1 pass, Step 2 conditional
- 102. Berner Industrier (BERNER B): Step 1 pass, Step 2 conditional
- 106. Essity B (ESSITY B): Step 1 pass, Step 2 conditional
- 112. Ambea (AMBEA): Step 1 pass, Step 2 conditional
- 122. Svedbergs Group (SVED B): Step 1 pass, Step 2 conditional
- 130. Rejlers (REJL B): Step 1 pass, Step 2 conditional
- 137. Addnode (ANOD B): Step 1 pass, Step 2 conditional
- 148. Bergman & Beving (BERG B): Step 1 pass, Step 2 conditional
- 165. Alimak (ALIG): Step 1 pass, Step 2 conditional

## Excluded by the validation gate

| Rank | Company | Failed checks |
| --- | --- | --- |
| 37 | NYAB (NYAB) | V3, V5 |
| 78 | Systemair (SYSR) | V3 |
| 109 | Pierce Group (PIERCE) | V5 |
| 111 | ITAB Group (ITAB) | V3 |
| 152 | XANO Industri (XANO B) | V5 |
| 157 | Eltel (ELTEL) | V5 |
| 164 | Actic Group (ATIC) | V5 |

## Per company

| Rank | Company | Gate | Step 1 | Step 2 | Proceed | Binary | Short history |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Zinzino (ZZ B) | pass (warn V6) | pass | conditional | yes | no | - |
| 2 | Hacksaw (HACK) | pass (warn V3, V6) | unclear | conditional | no | no | 2 fiscal years |
| 3 | Upsales (UPSALE) | pass | pass | conditional | yes | no | - |
| 4 | Nordrest (NREST) | pass (warn V6) | pass | conditional | yes | no | 4 fiscal years |
| 5 | Scandic Hotels (SHOT) | pass (warn V3, V6) | pass | conditional | yes | no | - |
| 6 | Guldbrev (GULD) | pass (warn V6) | pass | conditional | yes | no | 4 fiscal years |
| 7 | LumenRadio (LUMEN) | pass (warn V3) | fail | conditional | no | no | - |
| 8 | Generic Sweden (GENI) | pass (warn V3) | pass | conditional | yes | no | - |
| 9 | Veteranpoolen (VPAB B) | pass | pass | conditional | yes | no | - |
| 10 | Betsson (BETS B) | pass (warn V6) | unclear | conditional | no | no | - |
| 11 | Evolution (EVO) | pass | unclear | conditional | no | no | - |
| 12 | Qualisys (QSYS) | pass | fail | conditional | no | no | 4 fiscal years |
| 13 | CombinedX (CX) | pass (warn V3) | fail | conditional | no | no | - |
| 14 | Softronic (SOF B) | pass (warn V4) | fail | conditional | no | no | - |
| 15 | Björn Borg (BORG) | pass | unclear | conditional | no | no | - |
| 16 | Proact IT (PACT) | pass (warn V6) | unclear | conditional | no | no | - |
| 17 | I-Tech (ITECH) | pass (warn V3, V6) | unclear | conditional | no | no | - |
| 18 | Hemnet (HEM) | pass (warn V6) | unclear | conditional | no | no | - |
| 19 | Micro Systemation (MSAB B) | pass (warn V3, V6) | unclear | conditional | no | no | - |
| 20 | Avtech (AVT B) | pass (warn V3, V6) | pass | conditional | yes | no | - |
| 21 | Byggpartner (BYGGP) | pass (warn V3, V6) | fail | conditional | no | no | - |
| 22 | eWork (EWRK) | pass | fail | conditional | no | no | - |
| 23 | Synsam (SYNSAM) | pass (warn V3, V6) | pass | conditional | yes | no | - |
| 24 | Arla Plast (ARPL) | pass (warn V6) | unclear | conditional | no | no | - |
| 25 | Boliden (BOL) | pass | pass | conditional | yes | no | - |
| 26 | Clas Ohlson (CLAS B) | pass | fail | conditional | no | no | - |
| 27 | Prevas (PREV B) | pass (warn V3) | fail | conditional | no | no | - |
| 28 | Kopparbergs (KOBR B) | pass (warn V4) | fail | conditional | no | no | - |
| 29 | Lime Technologies (LIME) | pass | unclear | conditional | no | no | - |
| 30 | Mycronic (MYCR) | pass | fail | conditional | no | no | - |
| 31 | Volvo B (VOLV B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 32 | C-RAD (CRAD B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 33 | Tele2 B (TEL2 B) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 34 | Sweco B (SWEC B) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 35 | Railcare (RAIL) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 36 | Bahnhof (BAHN B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 38 | Bravida (BRAV) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 39 | Kabe (KABE B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 40 | Arctic Falls (ARFA) | pass (warn V1-no-facts) | fail | conditional | no | no | 4 fiscal years |
| 41 | BioGaia (BIOG B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 42 | RugVista (RUG) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 43 | CAG Group (CAG) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 44 | Hexagon (HEXA B) | pass (warn V3) | fail | conditional | no | no | - |
| 45 | AAK (AAK) | pass | pass | conditional | yes | no | - |
| 46 | Truecaller (TRUE B) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 47 | Loomis (LOOMIS) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 48 | Engcon (ENGCON B) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 49 | Ericsson B (ERIC B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 50 | Axfood (AXFO) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 51 | Skanska (SKA B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 52 | Sectra (SECT B) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 53 | Momentum Group (MMGR B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 54 | Hexpol (HPOL B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 55 | RVRC Holding (RVRC) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 56 | Cedergrenska (CEDER) | pass (warn V1-no-facts, V3, V6) | unclear | conditional | no | no | - |
| 57 | Rusta (RUSTA) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 58 | Electrolux Professional B (EPRO B) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 59 | Invisio (IVSO) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 60 | Coor Service Management (COOR) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 61 | MedCap (MCAP) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 62 | MEKO (MEKO) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 63 | Epiroc B (EPI B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 64 | Terranor Group (TERNOR) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | 2 fiscal years |
| 65 | AcadeMedia (ACAD) | pass (warn V3) | pass | conditional | yes | no | - |
| 66 | Cloetta (CLA B) | pass (warn V1-no-facts, V3) | pass | conditional | yes | no | - |
| 67 | Thule (THULE) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 68 | Alfa Laval (ALFA) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 69 | Absolent Air Care (ABSO) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 70 | OEM International (OEM B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 71 | Dedicare (DEDI) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 72 | Plejd (PLEJD) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 73 | Atlas Copco A (ATCO A) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 74 | HMS Networks (HMS) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 75 | New Wave (NEWA B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 76 | AQ Group (AQ) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 77 | Inission (INISS B) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 79 | Assa Abloy (ASSA B) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 80 | Sleep Cycle (SLEEP) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 81 | CellaVision (CEVI) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 82 | Addtech (ADDT B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 83 | Lifco (LIFCO B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 84 | Securitas (SECU B) | pass (warn V1-no-facts, V3, V6) | pass | conditional | yes | no | - |
| 85 | SSAB B (SSAB B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 86 | Bilia (BILI A) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 87 | SKF B (SKF B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 88 | Cheffelo (CHEF) | pass (warn V3) | unclear | conditional | no | no | - |
| 89 | BTS Group (BTS B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 90 | Peab (PEAB B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 91 | Alligo (ALLIGO B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 92 | Saab (SAAB B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 93 | Hennes & Mauritz (HM B) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 94 | CTT Systems (CTT) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 95 | Lagercrantz (LAGR B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 96 | Apotea (APOTEA) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 97 | Gränges (GRNG) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 98 | Attendo (ATT) | pass | pass | conditional | yes | no | - |
| 99 | Byggmax (BMAX) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 100 | Sandvik (SAND) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 101 | Beijer Alma (BEIA B) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 102 | Berner Industrier (BERNER B) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 103 | Nelly Group (NELLY) | pass (warn V3, V6) | unclear | conditional | no | no | - |
| 104 | Alleima (ALLEI) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 105 | AFRY (AFRY) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 106 | Essity B (ESSITY B) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 107 | Bulten (BULTEN) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 108 | RaySearch Laboratories (RAY B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 110 | Paradox Interactive (PDX) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 112 | Ambea (AMBEA) | pass (warn V1-no-facts, V3) | pass | conditional | yes | no | - |
| 113 | Midsona B (MSON B) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 114 | Camurus (CAMX) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 115 | Surgical Science (SUS) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 116 | Indutrade (INDT) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 117 | NCAB Group (NCAB) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 118 | SkiStar (SKIS B) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 119 | G5 Entertainment (G5EN) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 120 | Sotkamo Silver (SOSI) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 121 | Nederman (NMAN) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 122 | Svedbergs Group (SVED B) | pass (warn V1-no-facts, V6) | pass | conditional | yes | no | - |
| 123 | Husqvarna B (HUSQ B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 124 | Mips (MIPS) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 125 | Eniro (ENRO) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 126 | Coffee Stain (COFFEE B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | 3 fiscal years |
| 127 | Arjo (ARJO B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 128 | Elanders (ELAN B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 129 | Elon (ELON) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 130 | Rejlers (REJL B) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 131 | Inwido (INWI) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 132 | VBG Group (VBG B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 133 | Scandi Standard (SCST) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 134 | Getinge (GETI B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 135 | Lyko (LYKO A) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 136 | NOTE (NOTE) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 137 | Addnode (ANOD B) | pass (warn V1-no-facts, V6) | pass | conditional | yes | no | - |
| 138 | Bufab (BUFAB) | pass (warn V1-no-facts) | invalid | invalid | - | - | - |
| 139 | Instalco (INSTAL) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 140 | NIBE Industrier (NIBE B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 141 | Lindab (LIAB) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 142 | Careium (CARE) | pass (warn V1-no-facts) | unclear | conditional | no | no | - |
| 143 | Enea (ENEA) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 144 | NCC B (NCC B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 145 | Nolato (NOLA B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 146 | Bonesupport (BONEX) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 147 | Swedish Orphan Biovitrum (SOBI) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 148 | Bergman & Beving (BERG B) | pass (warn V1-no-facts) | pass | conditional | yes | no | - |
| 149 | FM Mattsson (FMM B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 150 | Genovis (GENO) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 151 | Medicover (MCOV B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 153 | Yubico (YUBICO) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 154 | Ependion (EPEN) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 155 | Boozt (BOOZT) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 156 | Trelleborg (TREL B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 158 | CTEK (CTEK) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 159 | Storytel (STORY B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 160 | Asmodee (ASMDEE B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | 3 fiscal years |
| 161 | Holmen B (HOLM B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 162 | Exsitec (EXS) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 163 | BHG Group (BHG) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 165 | Alimak (ALIG) | pass (warn V1-no-facts, V3, V6) | pass | conditional | yes | no | - |
| 166 | AddLife (ALIF B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 167 | Telia Company (TELIA) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 168 | Fagerhult (FAG) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 169 | Troax Group (TROAX) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 170 | Duni (DUNI) | pass (warn V1-no-facts, V3) | unclear | conditional | no | no | - |
| 171 | Studsvik (SVIK) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 172 | Elekta (EKTA B) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 173 | BioArctic (BIOA B) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 174 | Ferronordic (FNM) | pass (warn V1-no-facts, V6) | fail | conditional | no | no | - |
| 175 | Sinch (SINCH) | pass (warn V1-no-facts, V3) | fail | conditional | no | no | - |
| 176 | SCA B (SCA B) | pass (warn V1-no-facts) | fail | conditional | no | no | - |
| 177 | Billerud (BILL) | pass (warn V1-no-facts, V3, V6) | fail | conditional | no | no | - |
| 178 | JM (JM) | pass (warn V1-no-facts) | fail | conditional | no | no | - |

Proceeding means only that the triage found the company worth a full Steps 3-10 analysis. Which companies get one is the owner's decision.

---
Generated by `src.analysis.triage_run`. Replies are in data/triage/runs/v1_1_2026-12-07/ (gitignored).

## Reading the result

- The baseline used prompt v0 and a 10% required return. This run uses prompt v2, 8% and newer data, so the two are not
  like for like. A lower required return makes the price assume less growth, which lets more companies pass.
- The prompt was calibrated on the 30 pilot companies. On those it agrees with the baseline on proceed for 22 of 30; on
  the other companies in both sets, for 107 of 122.
- Repeating the pilot run with the same prompt and inputs changed the answer for 3 of 30 companies (AVT B, BOL, SHOT).
- All 10 rejected replies used an excluded word. No reply failed on its JSON format.
- Step 2 was "conditional" for every company, so Step 1 alone decided who proceeds.
