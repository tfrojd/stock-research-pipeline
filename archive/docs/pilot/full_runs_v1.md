# Full runs v1 (Steps 3-12), pilot 2026-11-26

The four medium-confidence companies from the v1 triage (docs/pilot/triage_v1_2026-11-26.md), in the
order the owner chose. Each run was written in a Claude Code session (model `claude-opus-5-5`): facts from
the company reports in data/raw/documents/<ticker>/ (SHA-256 in the record's sources), web sources
cited for qualitative steps, all arithmetic in `src.models.scenario`. Records, workbooks and reports
are in companies/<ticker>/. The red team ran in the same session, not in a fresh context; each record
says so.

Wall time is logged per step in `stage_runs` (run id `full-v1-<ticker>-2026-11-26`, backend session,
tokens and cost null). It counts active session time only; a usage-limit pause is excluded.

| Order | Company | Result | Weighted value | Decision price | Price used | Main uncertainties | Wall time |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Zinzino (ZZ B) | Stop at Step 9 (valuation) | SEK 108.15 | SEK 76 (30% MoS) | SEK 109.8 (2026-11-24) | Organic growth near zero from October 2026; acquired distributor networks; share-settled deals; direct-sales regulation | 394 s |
| 2 | Generic Sweden (GENI) | Stop at Step 9 (valuation) | SEK 34.87 | SEK 28.0 (20% MoS) | SEK 35.1 (2026-11-24) | Growth slowed to 2.4% in Q3 2026; Minicall (operator solutions) shrinking; SMS commoditisation; new management team | 149 s |
| 3 | Veteranpoolen (VPAB B) | Stop at Step 9 (valuation) | SEK 47.17 | SEK 35.5 (25% MoS) | SEK 53.3 (2026-11-24) | Political tax rules (RUT, ROT, employer fees for pensioners); weaker private demand; dividend above 2025 EPS; Danish start-up losses | 193 s |
| 4 | Betsson (BETS B) | Stop at Step 9 (valuation) | SEK 107.89 | SEK 76 (30% MoS) | SEK 92.2 (2026-11-24) | Gaming regulation and taxes (Brazil ban, EU levy, point-of-supply exits); margin fall from 22.6% to 14.1%; one shrinking B2B customer; EUR/SEK | 228 s |
| 5 | Hacksaw (HACK), run 2026-12-01 | Stop at Step 9 (valuation) | SEK 78.53 | SEK 55 (30% MoS) | SEK 60.05 (2026-11-30) | Revenue per game falling while rounds grow; hit concentration (top 10 = 52%); market closures (Brazil); 2 fiscal years of history | 108 s |
| 6 | Nordrest (NREST) | Stop at Step 9 (valuation) | SEK 243.63 | SEK 171 (30% MoS) | SEK 261.0 (2026-11-30) | Defence catering concentration (304.6 of 723.3 MSEK in Q2 2026); contract re-tenders; 4 fiscal years of history; Q3 2026 PDF not found | 312 s (usage-limit pause excluded) |
| 7 | Scandic Hotels (SHOT) | Stop at Step 9 (valuation) | SEK 88.10 | SEK 66 (25% MoS) | SEK 106.4 (2026-11-30) | Fixed rents and high operating leverage; Dalata integration and new acquisition debt; hotel cycle near high occupancy | 78 s |
| 8 | Guldbrev (GULD) | Stop at Step 9 (valuation) | SEK 17.24 | SEK 12.0 (30% MoS) | SEK 13.8 (2026-11-30) | Volumes tied to the gold price and attention to it (flagged commodity); Q3 2026 margin fell to 15.1%; 4 fiscal years of history | 64 s |
| 9 | Evolution (EVO) | Stop at Step 9 (valuation) | SEK 971.26 | SEK 680 (30% MoS) | SEK 898.8 (2026-11-30) | About half of revenue from markets without local regulation (Asia); flat growth; Brazil closure; EUR/SEK | 68 s |
| 10 | I-Tech (ITECH) | Stop at Step 9 (valuation) | SEK 76.69 | SEK 53.5 (30% MoS) | SEK 63.3 (2026-11-30) | EU non-renewal of medetomidine (EU about 4% of sales) and possible spill-over; one product, few paint-maker customers | 82 s |
| 11 | Hemnet (HEM) | Stop at Step 9 (valuation) | SEK 57.57 | SEK 40.5 (30% MoS) | SEK 50.65 (2026-11-30) | Listing moat under attack (paid listings -29.6% in Q3 2026); free-listing pivot untested; debt from buybacks | 77 s |
| 12 | Avtech (AVT B) | Stop at Step 9 (valuation) | SEK 3.29 | SEK 2.30 (30% MoS) | SEK 3.145 (2026-11-30) | ARR fell from 51.2 to 43.2 MSEK as a larger customer cut usage; staff nearly doubled; very small company | 59 s |
| 13 | Byggpartner (BYGGP) | Stop at Step 9 (valuation) | SEK 35.61 | SEK 25.0 (30% MoS) | SEK 36.8 (2026-11-30) | Fixed-price project risk in a record order book; thin margins; losses in 2022-2023 | 60 s |
| 14 | Synsam (SYNSAM) | Stop at Step 9 (valuation) | SEK 61.13 | SEK 46.0 (25% MoS) | SEK 58.8 (2026-11-30) | Leverage (net debt SEK 3.2bn incl. leases); growth from store openings in a flat optical market | 54 s |
| 15 | Hexagon (HEXA B) | Stop at Step 9 (valuation) | SEK 71.09 | SEK 53 (25% MoS) | SEK 108.55 (2026-11-30) | About 30 times adjusted EPS after the Octave separation; slow software growth; large adjustments; EUR/SEK | 74 s |
| 16 | AAK (AAK) | Stop at Step 9 (valuation) | SEK 206.18 | SEK 155 (25% MoS) | SEK 169.8 (2026-11-30) | Operating profit per kilo falling in all three areas (SEK 2.27 vs 2.47 in Q3 2026); chocolate demand; Food Ingredients price pressure; flagged commodity inputs | 199 s |
| 17 | AcadeMedia (ACAD), run 2026-12-01 | Stop at Step 9 (valuation) | SEK 114.70 | SEK 86 (25% MoS) | SEK 135.6 (2026-11-30) | Swedish school-profit policy after the 2026 election (flagged political, 35% bear weight); SEK 12.5bn property leases; AGM dividend vote on 2026-12-02 | 125 s |
| 18 | Cheffelo (CHEF) | Stop at Step 9 (valuation) | SEK 78.47 | SEK 59.0 (25% MoS) | SEK 80.5 (2026-11-30) | Active customers -9.0% and new-customer acquisition -34% in Q3 2026; meal-kit churn; small company | 71 s |
| 19 | Attendo (ATT) | Stop at Step 9 (valuation) | SEK 115.08 | SEK 86 (25% MoS) | SEK 136.5 (2026-11-30) | Whether the 2026 margin recovery lasts under public budget pressure and Finnish wage rises (flagged regulatory); SEK 13.5bn real-estate leases | 82 s |
| 20 | Nelly Group (NELLY) | Stop at Step 9 (valuation) | SEK 28.57 | SEK 20.0 (30% MoS) | SEK 30.1 (2026-11-30) | Fashion relevance after two report-day falls of about 40%; CEO and CFO leaving; R12 EPS lifted by a tax credit | 84 s |

The decision price is weighted value x (1 - margin of safety), rounded to the stated step. A price
above the decision price is a Step 9 stop. These results feed the company records only; any watchlist
decision is the owner's.

All 20 runs (the first four on 2026-11-26 and 16 on 2026-12-01) stopped at Step 9 with the price above the decision price. Political, regulatory and commodity variables are flagged in the records (AcadeMedia school-profit policy, Attendo public care funding, AAK raw materials, Guldbrev gold price) rather than forced into a normal case. Betsson is reported in EUR and
converted at EUR/SEK 11.34, the rate implied by Börsdata's Q3 2026 data (not a market rate).
