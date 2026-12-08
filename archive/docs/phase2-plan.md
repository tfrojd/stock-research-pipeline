# Phase 2 plan: pilot on about 30 companies

Status 2026-11-24: screen, validation gate and stage logging are built and have been run once live. Triage was drafted but not run at that point; later results are in `docs/pilot/`. The screen uses a **provisional** Q-score, because the project brief does not define one (see open questions).

## What the original project brief said

- Phase 2: "Pilot (about 30 companies): run the funnel on the Q-score top decile. Measure cost and time per stage, extraction error rates and pass rates."
- Screen layer: "Liquidity, quality, valuation filters. Reuse the Börsdata Q-score and multifactor work."
- Funnel: universe (about 1,000 Swedish listings) → quant screen (about 150–200) → AI triage, Steps 1–2 (about 40) → full pipeline → watchlist.
- Triage: "Short prompt, fixed JSON output, cheap model allowed."
- Validation "runs before screening or AI. Failures block the company."
- Valuation is never EBITDA-based. All arithmetic happens in code.

## Scope

- **Universe:** Börsdata instruments with countryId 1 (Sweden) and instrument type 0 (shares), excluding market 7 (Index). That gives 903 companies across Large Cap, Mid Cap, Small Cap, First North, Spotlight, NGM and Pepins.
- **Pilot:** the top 30 of the Q-score top decile.

## Quant screen (src/screen/screen_v0.yaml, src/screen/screen.py)

| Part | v0 (provisional) | Source |
| --- | --- | --- |
| Liquidity | Average daily traded value (close × volume) over the last 60 trading days; companies with no trading are excluded; **no floor** | Floor not stated: open question |
| Quality | Börsdata F-Score (KPI 167, last/point); ROIC (KPI 37, last/latest) | Stand-in for the undefined Q-score |
| Valuation | EBIT/EV % (KPI 17, last/latest) | Stand-in; not EBITDA-based, per the method |
| Score | Equal-weight mean of percentile ranks (0–1) within the eligible set | Stand-in |
| Eligibility | All score components present | — |
| Decile | ceil(10% × eligible) | "Q-score top decile" |
| Pilot | First 30 of the decile | "about 30 companies" |
| Context only | Market cap, EV/EBIT, Magic Formula rank, 3-year revenue CAGR | Not scored |

Endpoints confirmed live: `/v1/instruments/kpis/{kpi}/{group}/{calc}` (one KPI for all instruments; F-Score needs `last/point`, Magic Formula `last/rank`) and `/v1/instruments/stockprices?instList=` (50 per call). No trading-volume KPI responded, so liquidity is computed from prices.

### Live run 2026-11-24 (pilot-20261124-114819)

- 903 in the universe; 666 eligible; 237 excluded (no trading in the window, or a missing component; reasons are in `data/screen/2026-11-24/screen_full.json`).
- 67 in the decile, 30 in the pilot. Committed list: `docs/pilot/shortlist_2026-11-24.csv` (rank, ids, ticker, name, market; no Börsdata values).
- Cost: universe ingest 28 Börsdata calls, 52 s; screen 0.02 s.

## Validation gate (src/screen/gate.py)

For each pilot company: ingest reports (year, r12, quarter), 3 years of prices and the report calendar, then V1–V9, raw and corrected. Cost: 150 Börsdata calls, 48 s for 30 companies.

Result: 2 not blocked (Hacksaw and Lundin Gold), 28 blocked.
- **V1 blocks all 28:** they have no company-reported EPS or profit in `companies/<ticker>/reference.yaml`, so the currency check cannot run.
- **Further blocks:** V3 balance-sheet identity (G2M, TAGM B), V2 zero cash (NILS), V5 EPS/profit sign flip (NITRO).

V1 needs company facts for every screened company. Getting those at scale means extracting them from report PDFs, which is an AI step (an open question below).

## Triage, Steps 1–2 (src/analysis/triage.py), drafted 2026-11-24

- **Inputs (computed in code):** screen rank and score; screen KPIs; implied perpetual growth g, where EV = EBIT × (1 − 20.6%) / (10% − g), which assumes full distribution; up to 5 years of yearly figures (revenue, EBIT, profit, EPS, FCF, net debt, currency); and the validation summary.
- **Prompt:** a fixed system prompt (Step 1 and Step 2 questions; use only input data; no new numbers; tag every claim; no recommendation wording; reply with JSON only). The user message carries the JSON schema and the company input. It is deterministic.
- **Output:** a `TriageResult` (Pydantic, strict, no numeric fields):
  - `step1`: verdict pass/fail/unclear, what the price assumes, could the price be wrong.
  - `step2`: verdict pass/conditional/stop, 1–5 key drivers, operating leverage, binary outcome and reason.
  - Overall: `proceed_to_full_analysis`, `stop_reason`, confidence, unknowns, and tagged claims.
- **Rejected replies:** invalid JSON, schema errors, a mismatched company, or buy/sell/hold wording. These are re-asked or counted as extraction errors.
- **Size measured on the 30 pilot prompts:** about 4,700 characters, about 1,350 input tokens.

### Cost estimate per company (needs approval)

Assumes about 1,400 input tokens and up to about 3,000 output tokens (thinking plus a JSON reply), at Anthropic list prices from the 2026-11-03 model table.

| Model | Price in / out per MTok | Per company | 30 companies | With Batch API (−50%) |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (`claude-haiku-5-5`) | $0.10 / $0.50 | about $0.002 | about $0.05 | about $0.03 |
| Claude Sonnet 5.5 (`claude-sonnet-5-5`) | $2 / $10 | about $0.03 | about $1.0 | about $0.5 |
| Claude Opus 5.5 (`claude-opus-5-5`) | $4 / $20 | about $0.07 | about $2.0 | about $1.0 |

These are estimates. The stage logger records actual token counts and computes cost in code once a model is approved.

**Key:** put `ANTHROPIC_API_KEY=...` in `.env` in the repo root. That file is gitignored, and the pre-push hook refuses any commit containing its value or any `sk-ant-` key. The `anthropic` SDK (2.13.0) is a dependency.

### Model comparison (built 2026-11-24, run 2026-12-07)

The owner chose to compare `claude-haiku-5-5` and `claude-sonnet-5-5` on the pilot. The runner is `src/analysis/triage_compare.py`:
- Both models get an identical prompt, at effort `medium`, with adaptive thinking and no refusal fallback.
- Replies are validated against `TriageResult`, with one retry on a schema failure.
- Tokens, cost, latency and status go to `stage_runs`. Raw replies go to `data/triage/` (gitignored).
- The report goes to `docs/pilot/triage_compare_<date>.md`.

By default it sends only companies that pass the corrected validation gate (currently LUG and HACK). `--include-blocked` sends all 30.

**Exception, this comparison only:** on 2026-11-24 the owner approved sending all 30 pilot companies, including the 28 the validation gate blocks, as a one-off model test. The gate still blocks real records, and no triage result from this comparison feeds a company record.

**Backends:**
- `--backend sdk` (default): needs `ANTHROPIC_API_KEY` in `.env`.
- `--backend cli`: uses the Claude Code CLI (`claude -p`) under a Claude subscription, with no API key.
  - Each call runs in an empty temporary folder with no tools, no MCP servers and no saved session.
  - Cost is the CLI's API-equivalent `total_cost_usd`, and token counts may include CLI overhead.
  - A login or usage-limit error stops the run.

```sh
uv run python -m src.analysis.triage_compare --date 2026-11-24 --include-blocked
```

## Cost and time measurement

`src/pipeline/stages.py` writes one row per stage and company to the DuckDB table `stage_runs`. Each row holds the run id, stage, ticker, start, end, duration, Börsdata calls (counted by the client), model, input and output tokens, cost in USD (computed from a price table) and status (ok, blocked or error).

Pilot metrics to report:
- Time and cost per stage.
- Pass rate per stage (screen, gate, triage).
- Extraction error rate: triage replies rejected by the schema, and facts that fail V1 against company PDFs.
- Börsdata calls per company.

## Acceptance criteria

1. The screen definition is approved by the owner and versioned (v1 replaces the v0 stand-in).
2. The pilot runs end to end on about 30 companies: screen → validation gate → triage → full pipeline for those that proceed, all logged in `stage_runs`.
3. Every company reaching triage has passed the corrected validation gate.
4. Triage replies validate against `TriageResult`; the schema error rate is reported.
5. A pilot report gives per-stage pass rates, time, cost and extraction error rates.

## Open questions at the time (2026-11-24)

The screen questions were answered on 2026-11-25 (`docs/qscore-proposal.md`) and the validation question on 2026-12-01 (below).

1. **Q-score:** what is it exactly? It isn't in the project brief or Börsdata's KPI list. Is it a formula from the "Börsdata Q-score and multifactor work"? Which KPIs, weights and directions does it use? v0 uses F-Score, ROIC and EBIT/EV with equal weight as a stand-in.
2. **Top decile of what:** the whole universe (903, decile 67) or the screened set (150–200, decile 15–20)? v0 uses the eligible universe and caps the pilot at 30.
3. **Liquidity floor:** a minimum average daily traded value, in SEK? v0 has none.
4. **Markets:** keep First North, Spotlight, NGM and Pepins? Exclude foreign-domiciled companies and SEK-quoted foreign listings (for example Lundin Mining)?
5. **Validation at scale:** V1 needs company-reported EPS and profit per company. Should these be extracted from report PDFs by an AI step (cost per company to be measured), or should V1 not block in triage, with a warning instead?
6. **Triage model:** which model, Batch API or not, and approval of the key.

---
Generated by Claude on 2026-11-24.

## Gate rule for the all-eligible triage (decided by the owner, 2026-12-01)

The triage of every company that passes screen v1's eligibility filters (about 160, run
2026-12-01, `src.analysis.triage_all`) uses a relaxed gate, for triage only:

- V1-V9 run raw and corrected on fresh Börsdata data, and the corrected results go into the
  triage input.
- V1 failing only because no company-reported facts have been extracted (no
  `companies/<ticker>/reference.yaml`) counts as a warning, `V1-no-facts`, not a block.
- Any other blocking failure (V1 checked against facts, or V2-V9) excludes the company from triage.

Full Steps 3-12 still require a clean gate, including V1 checked against extracted company facts.
A company that proceeds from this triage needs its reference facts extracted and the gate passed
before a full run.
