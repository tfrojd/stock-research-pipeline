# Q-score v1: APPROVED 2026-11-25

Approved by the owner on 2026-11-25, with weights as proposed, to be calibrated in the paper test.

**Final v1 decisions (2026-11-25):**
- The pilot is the top 30 by score.
- Real estate (branches 75–76) is excluded.
- Domicile uses the ISIN-SE / no-SDB rule plus `src/screen/domicile_overrides.yaml` (include and exclude lists, each needing a reason and a source). Fenix Outdoor (Swiss AG, seat in Zug) and Kambi (Malta plc, C49768) were checked and listed as candidates, not included.
- **ROIC = pre-tax EBIT / capital employed**, where capital employed = equity + interest-bearing debt, cash not netted, and debt is derived as net debt + cash. This replaces equity + net debt, whose denominator is near zero or negative for net-cash companies. "Operating capital excluding cash" would not fix that, because by the balance-sheet identity it equals equity + net debt. Years with capital employed ≤ 0 are skipped, and ROIC is needed for min(3, years available) years.
  - Effect: Zinzino's median ROIC is 55% (lowest 41%), and it ranks 1st, up from 32nd. Veteranpoolen's is 88% (lowest 57%), and it ranks 9th, up from 85th.

**Final live run (2026-11-25):**
- Funnel: 903 → 856 (domicile) → 701 (financials and real estate) → 324 (liquidity) → 308 (consistency) → 160 (hard filters). The decile is 16 and the pilot is 30 (`docs/pilot/shortlist_v1_2026-11-25.csv`).
- Validation gate on the 30: 1 passes (Hacksaw) and 29 are blocked by V1 (no company-reported EPS or profit facts). Guldbrev and Hemnet are also blocked by V3.

Original proposal text follows; where it differs, the decisions above apply.

Status (proposal stage): proposed by Claude. Config: `src/screen/screen_v1.yaml`; code: `src/screen/v1.py`; tests: `tests/test_screen_v1.py`. Screen v0 (`screen_v0.yaml`) is kept for comparison. Scores are ranks within the eligible universe, not a selection.

## Inputs from the owner (2026-11-25)

- Markets: Sweden only. This is read as Swedish-domiciled companies on Swedish venues.
- Liquidity: at least SEK 600,000 traded per day on average over one year (250 trading days).
- Q-score: to be proposed for the owner's review (this document).
- Minimum history (2026-11-25, answer to question 5): 1 fiscal year plus r12 data, instead of 5 fiscal years.

## Universe and gates (applied in this order)

| Stage | Rule | Data source |
| --- | --- | --- |
| Universe | Börsdata listing country Sweden, shares, markets Large/Mid/Small Cap, First North, Spotlight, NGM | `/v1/instruments` |
| Domicile | ISIN country code SE; Swedish depository receipts (ticker contains "SDB") excluded | Instrument ISIN and ticker. **Börsdata has no domicile field**, so this is a proxy: SDBs carry SE ISINs for foreign issuers (Autoliv, ShaMaran), and a foreign ISIN can belong to a company with its main office in Sweden |
| Financials | Exclude Börsdata branches 68–74: banks, niche banks, credit and finance, asset management, fund management, investment companies, insurance. Config flag `financials.exclude`. Real estate (75–76) is kept for now: open question | Instrument `branchId` |
| Liquidity | Mean of daily close × volume over the last 250 trading days ≥ SEK 600,000; fewer than 200 trading days of history counts as ineligible | `/v1/instruments/stockprices` (batch) |
| Consistency | At least 1 fiscal year (config `consistency.min_fiscal_years`) and an r12 report; companies with fewer than 5 years are kept and flagged `short_history` with their year count; no two consecutive years with identical revenue, EBIT, profit and total assets; r12 report present; KPI ROIC > 0 with r12 EBIT < 0 excluded; KPI EV/EBIT > 0 with r12 EBIT ≤ 0 excluded; computed market cap (latest close × r12 shares) within 25% of Börsdata's market-cap KPI | `/v1/instruments/reports` (batch, year and r12); KPIs 37, 10, 50 as cross-checks only |
| Hard filters | r12 EBIT > 0; cumulative FCF > 0 over the years available (up to 5); EV > 0 | Year and r12 reports |

The consistency gate addresses the problems the first triage found: positive returns beside losses, very low EV/EBIT beside near-zero EBIT, and duplicated years. The screen now computes its inputs from report rows rather than KPI snapshots.

## Score: weighted percentile ranks (0 = worst, 1 = best) within the eligible set

| Group | Factor | Weight | Definition | Source |
| --- | --- | --- | --- | --- |
| Quality 50% | ROIC, median | 20% | Pre-tax EBIT / (equity + net debt) per fiscal year; median over the years available, up to 5. Needs ROIC for at least min(3, years available) years; years with capital ≤ 0 are not usable | Year reports |
| | ROIC stability | 10% | Lowest yearly ROIC over the same years | Year reports |
| | FCF conversion | 10% | Sum of FCF / sum of net income over the years available (up to 5), capped at 1.5; 0 if cumulative profit ≤ 0 | Year reports |
| | Piotroski F-Score | 10% | Börsdata F-Score (KPI 167, last/point) | Börsdata KPI |
| Balance sheet 10% | Net debt / EBIT | 10% | r12 net debt / r12 EBIT, lower is better; net cash clamped to 0 (best) | r12 report |
| Value 30% | EBIT / EV | 20% | r12 EBIT / (market cap + r12 net debt) | r12 report, prices |
| | FCF yield | 10% | r12 FCF / market cap | r12 report, prices |
| Growth durability 10% | Revenue CAGR | 10% | Over the years available (up to 5), capped to ±30%. Scores 0 if revenue rose in fewer than 75% of the year-on-year changes (3 of 4 with 5 years; rounded up). With fewer than 2 fiscal years it gets a neutral rank of 0.5 | Year reports |

A missing factor value ranks 0. The top decile is ceil(10% × eligible).

## Rationale (12-step method)

- **Quality first (50%).** The method asks whether the business earns high returns durably, so the median and the minimum ROIC over five years reward consistency, not one good year. FCF conversion tests that profit turns into cash (Step 8 forensics). The F-Score adds Börsdata's independent quality and trend check.
- **Price second (30%).** EBIT/EV and FCF yield measure what the buyer gets for the enterprise and equity price. Per the method, no EBITDA-based measure is used.
- **Balance sheet (10%).** Net debt / EBIT covers the fragility question in Step 5. Net cash counts as best rather than rewarding hoarding.
- **Growth durability (10%).** A small weight on multi-year revenue growth, with zero credit for erratic revenue, so the screen leans towards compounders without paying for one-off jumps.
- **Hard filters.** These keep loss-makers and cash burners out of the ranks rather than merely ranking them low.

## Live run 2026-11-25, minimum 1 fiscal year (current)

About 43 Börsdata calls and 80 s of ingest. The first run with a 5-year minimum is kept below for comparison.

| Stage | Companies left | Removed | Main reasons |
| --- | --- | --- | --- |
| Universe | 903 | — | — |
| After domicile | 856 | 47 | Foreign ISIN 36; SDBs 11 |
| After financials | 767 | 89 | Investment companies 63, other financial branches 26 |
| After liquidity | 363 | 404 | Below SEK 600,000 per day 389; fewer than 200 trading days 15 |
| After consistency | 345 | 18 | Market cap mismatch 11; KPI EV/EBIT positive with EBIT ≤ 0, 5; KPI ROIC positive with r12 EBIT negative 1; identical years 1 |
| After hard filters | 163 | 182 | Cumulative FCF not positive 96; r12 EBIT not positive 86 |
| Top decile | 17 | — | — |

Shortening the minimum history let 20 more companies through the consistency gate. 8 of them pass the hard filters, all flagged `short_history`: Hacksaw (2 years, rank 1), Nordrest (4, rank 2), Guldbrev (4, rank 5), Qualisys (4, rank 14), Arctic Falls (49), Terranor Group (57), Coffee Stain (117) and Asmodee (146).

The top 30 now include Hacksaw, Nordrest, Guldbrev and Qualisys. Zinzino (now 32), Lime Technologies (31), RugVista (33) and NYAB (34) moved out.

## First run 2026-11-25, minimum 5 fiscal years (superseded)

43 Börsdata calls, 83 s ingest, 0.09 s screen.

| Stage | Companies left | Removed | Main reasons |
| --- | --- | --- | --- |
| Universe | 903 | — | — |
| After domicile | 856 | 47 | Foreign ISIN 36 (FI 9, CA 7, DK 5, GB 4, MT 4, others); SDBs 11 |
| After financials | 767 | 89 | Investment companies 63, credit 8, asset management 6, niche banks 5, banks 4, fund management 2, insurance 1 |
| After liquidity | 363 | 404 | Below SEK 600,000 per day 389; fewer than 200 trading days 15 |
| After consistency | 325 | 38 | Fewer than 5 fiscal years 20; market cap mismatch 11 (mostly recent share issues); KPI EV/EBIT positive with EBIT ≤ 0, 5 (biotech); KPI ROIC positive with r12 EBIT negative 1; identical years 1 (Botnia Gold) |
| After hard filters | 155 | 170 | 5-year FCF not positive 90; r12 EBIT not positive 80 |
| Top decile | 16 | — | — |

Committed list: `docs/pilot/shortlist_v1_2026-11-25.csv` (decile; rank, ids, names only). Full values are in gitignored `data/screen/2026-11-25/screen_v1_full.json`.

## Known weaknesses

1. **The decile is only 16.** It's below "about 30" for the pilot. Either take the top 30 by score (beyond the decile) or keep 16 (open question).
2. **Domicile is a proxy.** ISIN and SDB are not legal domicile. Companies such as Fenix Outdoor and Kambi are excluded, and some SE-ISIN companies may be foreign-domiciled.
3. **Short histories score on fewer years.** A company with 2 years has its median and lowest ROIC over 2 years. That is less demanding than 5, so the "lowest ROIC" factor favours short histories. All such companies are flagged `short_history`, and 4 of the current top 30 carry the flag.
3a. **ROIC is unstable when capital is near zero.** Equity + net debt can be tiny or negative for net-cash, asset-light companies. Years with capital ≤ 0 are skipped, and at least min(3, years) usable years are required, otherwise the factor ranks 0. Without that rule, a single near-zero year gave one company a median ROIC above 100x. Asset-light compounders with net cash (for example Zinzino) are therefore penalised. Alternatives: EBIT / operating capital excluding cash, or a ROIC cap (open).
4. **ROIC is pre-tax, on book capital.** Asset-light and lease-heavy businesses (for example hotels under IFRS 16) can look better or worse than their economics. Acquisitive companies carry goodwill in capital.
5. **Börsdata currency labels.** Values were found to be in SEK despite EUR/USD labels for some companies. Ratios within a company are unaffected, but V1 has not verified them against company reports.
6. **F-Score is a Börsdata KPI.** It's the one factor not recomputed from reports.
7. **One year of liquidity and r12 values are point-in-time.** Ranks move with prices, and snapshots are kept for back-testing.
8. **Weights are judgments.** They are to be calibrated in the paper test against the screen alone.

## Open questions for the owner

1. Approve, change or replace the factors and weights.
2. Pilot size: top 30 by score (ranks 17–30 sit outside the decile) or the 16 in the decile?
3. Exclude real estate companies (branches 75–76)?
4. Domicile: is the ISIN/SDB proxy acceptable, or should specific companies be included or excluded by hand?
5. Answered 2026-11-25: minimum 1 fiscal year, with short histories flagged.
6. ROIC for net-cash companies: keep skipping years with capital ≤ 0 (current), switch to operating capital excluding cash, or cap ROIC?
