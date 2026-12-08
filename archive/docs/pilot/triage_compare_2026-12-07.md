# Triage model comparison, 2026-12-07

> In this public copy the models' written reasons are left out, because they quote Börsdata figures.

A comparison of two models on the same Steps 1-2 triage prompt. The companies come from the saved inputs in `data/triage/inputs/all_2026-12-01/` (screen v1), so this compares models; it is not a selection of companies. Verdicts are the models' text judgments on pipeline-computed inputs.

- Models: `claude-haiku-5-5` and `claude-sonnet-5-5`, same prompt (`triage-v0`), effort `medium`, adaptive thinking (model default), no refusal fallback.
- Companies sent: 153 (only those that passed the corrected validation gate).
- Replies are validated against `TriageResult`; one retry on a schema failure.
- Backend: Claude Code CLI (`claude -p`) under a Claude subscription, so the runs are not billed per call. Cost is the CLI's API-equivalent `total_cost_usd`, and token counts may include CLI overhead.

## Summary

- All four fields: 47 of 123 agree (38%)
- Step 1 verdict: 57 of 123 agree (46%)
- Step 2 verdict: 116 of 123 agree (94%)
- Proceed to full analysis: 114 of 123 agree (93%)
- Binary outcome flag: 122 of 123 agree (99%)

| Model | Valid | Schema failures | Refusals | Errors | Retries used | Input tokens | Output tokens | Cost (USD) | Cost per company | Time (s) | Time per company (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `claude-haiku-5-5` | 123 | 30 | 0 | 0 | 61 | 713394 | 794843 | 0.5091 | 0.0033 | 3606.2 | 23.6 |
| `claude-sonnet-5-5` | 152 | 1 | 0 | 0 | 15 | 556132 | 282348 | 5.0473 | 0.0330 | 2014.8 | 13.2 |

## Reading the result

- **Neither model filters much with this prompt.** Haiku lets 121 of its 123 valid replies proceed and Sonnet 144 of
  152. The session baseline let 20 of 153 proceed. High agreement on "proceed" mostly means that both say yes.
- **Haiku misses 30 of Sonnet's 144 proceeds (21%).** 28 of these are replies that failed the schema twice; in the
  other two (BIOA B, NCC B) Haiku said no.
- **Haiku costs about a tenth as much** per company, but used more retries and took longer.

## Agreement with the session baseline

The baseline is the 153 triage replies written earlier in a Claude Code session (20 proceed). It is another model's judgment, not a correct answer, so this measures consistency, not accuracy.

| Model | Compared | Step 1 | Step 2 | Proceed | Binary | All four | Baseline proceeds also proceeding | Extra proceeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `claude-haiku-5-5` | 123 | 34 (28%) | 115 (93%) | 18 (15%) | 123 (100%) | 9 (7%) | 16 of 16 | 105 |
| `claude-sonnet-5-5` | 152 | 82 (54%) | 149 (98%) | 26 (17%) | 151 (99%) | 17 (11%) | 19 of 20 | 125 |

- `claude-haiku-5-5` stops these baseline proceeds: none.
- `claude-sonnet-5-5` stops these baseline proceeds: HEXA B.


Costs are the CLI's reported API-equivalent figures.

## Per company

| Rank | Company | Gate | claude-haiku-5-5 S1 / S2 / proceed | claude-sonnet-5-5 S1 / S2 / proceed | Agreement |
| --- | --- | --- | --- | --- | --- |
| 1 | Zinzino (ZZ B) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 2 | Hacksaw (HACK) | passed | schema_error | pass / conditional / yes | n/a |
| 3 | Upsales (UPSALE) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 4 | Nordrest (NREST) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 5 | Scandic Hotels (SHOT) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 6 | Guldbrev (GULD) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 7 | Generic Sweden (GENI) | passed | pass / pass / yes | pass / conditional / yes | differ: step2 |
| 8 | LumenRadio (LUMEN) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 9 | Veteranpoolen (VPAB B) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 10 | Betsson (BETS B) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 11 | Evolution (EVO) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 12 | Qualisys (QSYS) | passed | schema_error | unclear / conditional / yes | n/a |
| 13 | Softronic (SOF B) | passed | schema_error | unclear / conditional / yes | n/a |
| 14 | CombinedX (CX) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 15 | Björn Borg (BORG) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 16 | I-Tech (ITECH) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 17 | Proact IT (PACT) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 18 | Hemnet (HEM) | passed | schema_error | pass / conditional / yes | n/a |
| 19 | Micro Systemation (MSAB B) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 20 | Avtech (AVT B) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 21 | Byggpartner (BYGGP) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 22 | eWork (EWRK) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 23 | Synsam (SYNSAM) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 24 | Clas Ohlson (CLAS B) | passed | pass / pass / yes | pass / conditional / yes | differ: step2 |
| 25 | Arla Plast (ARPL) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 26 | Prevas (PREV B) | passed | schema_error | unclear / conditional / yes | n/a |
| 27 | Boliden (BOL) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 28 | Kopparbergs (KOBR B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 29 | Mycronic (MYCR) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 30 | Lime Technologies (LIME) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 31 | Bahnhof (BAHN B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 32 | Volvo B (VOLV B) | passed | schema_error | unclear / conditional / yes | n/a |
| 33 | C-RAD (CRAD B) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 34 | Railcare (RAIL) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 35 | Tele2 B (TEL2 B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 37 | Sweco B (SWEC B) | passed | schema_error | unclear / conditional / yes | n/a |
| 38 | Bravida (BRAV) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 39 | BioGaia (BIOG B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 40 | Kabe (KABE B) | passed | unclear / conditional / yes | pass / conditional / yes | differ: step1 |
| 41 | Truecaller (TRUE B) | passed | unclear / conditional / yes | pass / conditional / yes | differ: step1 |
| 42 | Arctic Falls (ARFA) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 43 | Engcon (ENGCON B) | passed | schema_error | unclear / conditional / yes | n/a |
| 44 | CAG Group (CAG) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 45 | Axfood (AXFO) | passed | pass / conditional / yes | unclear / conditional / no | differ: step1, proceed |
| 46 | Ericsson B (ERIC B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 47 | Loomis (LOOMIS) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 48 | RugVista (RUG) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 49 | Hexagon (HEXA B) | passed | pass / conditional / yes | unclear / conditional / no | differ: step1, proceed |
| 50 | Sectra (SECT B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 51 | AAK (AAK) | passed | schema_error | unclear / conditional / yes | n/a |
| 52 | Skanska (SKA B) | passed | schema_error | unclear / conditional / yes | n/a |
| 53 | Momentum Group (MMGR B) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 54 | RVRC Holding (RVRC) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 55 | Hexpol (HPOL B) | passed | schema_error | unclear / conditional / yes | n/a |
| 56 | Rusta (RUSTA) | passed | pass / pass / yes | unclear / conditional / yes | differ: step1, step2 |
| 57 | Invisio (IVSO) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 58 | Cedergrenska (CEDER) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 59 | Coor Service Management (COOR) | passed | schema_error | unclear / conditional / yes | n/a |
| 60 | MEKO (MEKO) | passed | unclear / conditional / yes | pass / conditional / yes | differ: step1 |
| 61 | Terranor Group (TERNOR) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 62 | Electrolux Professional B (EPRO B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 63 | AcadeMedia (ACAD) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 64 | Epiroc B (EPI B) | passed | schema_error | unclear / conditional / yes | n/a |
| 65 | MedCap (MCAP) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 66 | OEM International (OEM B) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 67 | Cloetta (CLA B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 68 | Atlas Copco A (ATCO A) | passed | schema_error | unclear / conditional / yes | n/a |
| 69 | Plejd (PLEJD) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 70 | Dedicare (DEDI) | passed | schema_error | unclear / conditional / yes | n/a |
| 71 | Alfa Laval (ALFA) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 72 | Absolent Air Care (ABSO) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 73 | Thule (THULE) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 74 | Sleep Cycle (SLEEP) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 75 | AQ Group (AQ) | passed | schema_error | unclear / conditional / yes | n/a |
| 76 | CellaVision (CEVI) | passed | schema_error | unclear / conditional / yes | n/a |
| 77 | New Wave (NEWA B) | passed | schema_error | unclear / conditional / yes | n/a |
| 78 | Addtech (ADDT B) | passed | pass / pass / yes | unclear / conditional / yes | differ: step1, step2 |
| 80 | SSAB B (SSAB B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 81 | Inission (INISS B) | passed | schema_error | unclear / conditional / yes | n/a |
| 82 | Assa Abloy (ASSA B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 83 | Lifco (LIFCO B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 84 | Bilia (BILI A) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 85 | Cheffelo (CHEF) | passed | unclear / conditional / yes | pass / conditional / yes | differ: step1 |
| 86 | Peab (PEAB B) | passed | schema_error | unclear / conditional / yes | n/a |
| 87 | BTS Group (BTS B) | passed | schema_error | unclear / conditional / yes | n/a |
| 88 | CTT Systems (CTT) | passed | schema_error | unclear / conditional / yes | n/a |
| 89 | SKF B (SKF B) | passed | pass / pass / yes | unclear / conditional / yes | differ: step1, step2 |
| 90 | Alligo (ALLIGO B) | passed | schema_error | unclear / conditional / yes | n/a |
| 91 | Hennes & Mauritz (HM B) | passed | pass / pass / yes | pass / conditional / yes | differ: step2 |
| 92 | Saab (SAAB B) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 93 | Apotea (APOTEA) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 94 | Attendo (ATT) | passed | schema_error | unclear / conditional / yes | n/a |
| 95 | Nelly Group (NELLY) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 96 | Byggmax (BMAX) | passed | pass / conditional / yes | pass / conditional / yes | agree |
| 97 | Lagercrantz (LAGR B) | passed | schema_error | unclear / conditional / yes | n/a |
| 98 | Berner Industrier (BERNER B) | passed | schema_error | schema_error | n/a |
| 99 | Gränges (GRNG) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 100 | Sandvik (SAND) | passed | schema_error | unclear / conditional / yes | n/a |
| 101 | AFRY (AFRY) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 102 | Alleima (ALLEI) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 103 | RaySearch Laboratories (RAY B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 104 | Essity B (ESSITY B) | passed | unclear / conditional / yes | unclear / conditional / no | differ: proceed |
| 105 | Paradox Interactive (PDX) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 107 | Ambea (AMBEA) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 109 | Midsona B (MSON B) | passed | unclear / conditional / yes | pass / conditional / yes | differ: step1 |
| 110 | Camurus (CAMX) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 111 | SkiStar (SKIS B) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 112 | Indutrade (INDT) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 113 | G5 Entertainment (G5EN) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 114 | NCAB Group (NCAB) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 115 | Sotkamo Silver (SOSI) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 116 | Arjo (ARJO B) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 117 | Nederman (NMAN) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 118 | Coffee Stain (COFFEE B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 119 | Eniro (ENRO) | passed | unclear / conditional / yes | unclear / conditional / no | differ: proceed |
| 120 | Mips (MIPS) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 121 | Elanders (ELAN B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 122 | Lyko (LYKO A) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 123 | Husqvarna B (HUSQ B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 124 | Elon (ELON) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 125 | Inwido (INWI) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 126 | Scandi Standard (SCST) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 127 | Rejlers (REJL B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 128 | Getinge (GETI B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 129 | NOTE (NOTE) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 130 | VBG Group (VBG B) | passed | schema_error | unclear / conditional / yes | n/a |
| 131 | Bufab (BUFAB) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 132 | Lindab (LIAB) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 133 | Instalco (INSTAL) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 134 | NCC B (NCC B) | passed | unclear / conditional / no | unclear / conditional / yes | differ: proceed |
| 135 | Enea (ENEA) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 136 | Bonesupport (BONEX) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 137 | FM Mattsson (FMM B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 138 | Nolato (NOLA B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 139 | Yubico (YUBICO) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 140 | Bergman & Beving (BERG B) | passed | schema_error | unclear / conditional / no | n/a |
| 141 | Medicover (MCOV B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 142 | Genovis (GENO) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 144 | Ependion (EPEN) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 145 | Boozt (BOOZT) | passed | schema_error | unclear / conditional / yes | n/a |
| 147 | Asmodee (ASMDEE B) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 148 | Holmen B (HOLM B) | passed | unclear / conditional / yes | unclear / conditional / no | differ: proceed |
| 150 | Telia Company (TELIA) | passed | unclear / conditional / yes | unclear / conditional / no | differ: proceed |
| 151 | Troax Group (TROAX) | passed | unclear / conditional / yes | unclear / conditional / no | differ: proceed |
| 152 | Fagerhult (FAG) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 153 | Duni (DUNI) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 154 | Studsvik (SVIK) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 155 | Elekta (EKTA B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 156 | Ferronordic (FNM) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 157 | BioArctic (BIOA B) | passed | unclear / stop / no | unclear / conditional / yes | differ: step2, proceed, binary |
| 158 | SCA B (SCA B) | passed | pass / conditional / yes | unclear / conditional / yes | differ: step1 |
| 159 | JM (JM) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |
| 160 | Billerud (BILL) | passed | unclear / conditional / yes | unclear / conditional / yes | agree |

## Failures

- Hacksaw (`claude-haiku-5-5`): schema_error; not JSON: Expecting ',' delimiter: line 1 column 4135 (char 4134); schema: 1 validation error for TriageResult step1.confidence_note_for_step1   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Qualisys (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1._note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 2 validation errors for TriageResult step1.confidence_reason_placeholder   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden claims   List should have at most 12 it
- Softronic (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step2.stop_reason   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; reply contains recommendation wording (buy/sell/hold)
- Hemnet (`claude-haiku-5-5`): schema_error; not JSON: Expecting ':' delimiter: line 1 column 1050 (char 1049); schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Prevas (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult step1._note   Extra inputs are not permitted [type=extra_forbidden, input_value='placeholder', input_type=str]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Volvo B (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; reply contains recommendation wording (buy/sell/hold)
- Sweco B (`claude-haiku-5-5`): schema_error; schema: 2 validation errors for TriageResult step1.claims   Extra inputs are not permitted [type=extra_forbidden, input_value=[{'tag': 'FACT', 'text': ...facts were extracted.'}], input_type=list]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden step1.unknowns   E; schema: 1 validation error for TriageResult step2.stop_reason   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Engcon (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.verdict_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult step2.stop_reason   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- AAK (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.verdict_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; not JSON: Expecting ':' delimiter: line 1 column 1037 (char 1036)
- Skanska (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.confidence   Extra inputs are not permitted [type=extra_forbidden, input_value='medium', input_type=str]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Hexpol (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step2.stop_reason   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Coor Service Management (`claude-haiku-5-5`): schema_error; schema: 2 validation errors for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden claims   List should have at most 12 items after vali; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Epiroc B (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.confidence   Extra inputs are not permitted [type=extra_forbidden, input_value='medium', input_type=str]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; reply contains recommendation wording (buy/sell/hold)
- Atlas Copco A (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult claims   List should have at most 12 items after validation, not 13 [type=too_long, input_value=[{'tag': 'FACT', 'text': ...gures are unverified.'}], input_type=list]     For further information visit https://errors.pydantic.dev/2.14/v/too_long; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Dedicare (`claude-haiku-5-5`): schema_error; not JSON: Expecting ':' delimiter: line 1 column 1005 (char 1004); schema: 2 validation errors for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden step2_binary_note   Extra inputs are not permitted [t
- AQ Group (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step2.stop_reason   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult step1.}   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- CellaVision (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- New Wave (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult claims   List should have at most 12 items after validation, not 13 [type=too_long, input_value=[{'tag': 'FACT', 'text': ...entified in the data.'}], input_type=list]     For further information visit https://errors.pydantic.dev/2.14/v/too_long; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Inission (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult claims   List should have at most 12 items after validation, not 13 [type=too_long, input_value=[{'tag': 'FACT', 'text': ...cannot be identified.'}], input_type=list]     For further information visit https://errors.pydantic.dev/2.14/v/too_long
- Peab (`claude-haiku-5-5`): schema_error; schema: 2 validation errors for TriageResult step1.pass_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden step1_note   Extra inputs are not permitted [type=extra_for; schema: 2 validation errors for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden binary_reason   Extra inputs are not permitted [type=
- BTS Group (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step2.stop_reason   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult claims   List should have at most 12 items after validation, not 13 [type=too_long, input_value=[{'tag': 'FACT', 'text': ...fied against filings.'}], input_type=list]     For further information visit https://errors.pydantic.dev/2.14/v/too_long
- CTT Systems (`claude-haiku-5-5`): schema_error; schema: 2 validation errors for TriageResult step1.could_price_be_wrong_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden claims   List should have at most 12 items ; schema: 1 validation error for TriageResult step1.what_price_assumes_placeholder   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Alligo (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step2.verdict_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; reply contains recommendation wording (buy/sell/hold)
- Attendo (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Lagercrantz (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; not JSON: Expecting ':' delimiter: line 1 column 849 (char 848)
- Berner Industrier (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 2 validation errors for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden step2.stop_reason   Extra inputs are not permitted [t
- Berner Industrier (`claude-sonnet-5-5`): schema_error; reply contains recommendation wording (buy/sell/hold); reply contains recommendation wording (buy/sell/hold)
- Sandvik (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult step1.verdict_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- VBG Group (`claude-haiku-5-5`): schema_error; reply contains recommendation wording (buy/sell/hold); schema: 1 validation error for TriageResult step1.confidence   Extra inputs are not permitted [type=extra_forbidden, input_value='medium', input_type=str]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Bergman & Beving (`claude-haiku-5-5`): schema_error; not JSON: Expecting ':' delimiter: line 1 column 964 (char 963); schema: 1 validation error for TriageResult confidence_note   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
- Boozt (`claude-haiku-5-5`): schema_error; schema: 1 validation error for TriageResult step1.confidence_note_placeholder   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden; schema: 1 validation error for TriageResult step2.stop_reason   Extra inputs are not permitted [type=extra_forbidden, input_value=None, input_type=NoneType]     For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden

---
Generated by `src.analysis.triage_compare`. Raw replies are in data/triage/ (gitignored).
