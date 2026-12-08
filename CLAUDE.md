# Rules for agents

Rules for anyone, human or AI, changing this repo. What the system is, how it is built and how to run it is in
[README.md](README.md). The 12-step method, its gates and its evidence, valuation and wording rules are in
[full_run_v1.md](src/analysis/prompts/full_run_v1.md): read that file before analysing a company.

## Hard boundaries

- No broker, bank or exchange credentials in this repo, and no code that places orders. The system ranks and flags;
  decisions stay with a human.
- Keys stay in `.env`, which is gitignored. Never commit, print or log one.
- This repo is public. Push only through the pre-push hook (`scripts/install_hooks.sh`). Never bypass it.
- Never commit `data/raw/`, the database or other licensed source data. Börsdata allows publishing one's own
  analysis, not its API data, so test data is made up.
- Börsdata's terms allow this use, including sending data to an AI model (confirmed by the owner 2026-11-19). Check
  again before using the data in a new way.
- Get the owner's approval before calling a paid LLM API.
- All arithmetic happens in code. The AI reads, extracts and judges; it never produces a final number.
- Never invent a number. Every company fact needs a source: document, page or URL, and retrieval date. Mark gaps
  UNKNOWN and say how to find out.
- Never say buy, sell or hold in a model reply, record or report. The one exception is the label "buy candidate" in the results
  table, which code sets when the saved price is at or below the decision price. Never set it by hand.
- Validation runs before any AI step, and a blocking failure stops the company. Never weaken a check to get a company
  through.

## Known data pitfalls

- **Currency labels:** Börsdata labelled SEK values as EUR or USD (Hacksaw, Lundin Gold). Compare with the company's
  reported EPS.
- **Zero balance sheets:** the Börsdata MCP connector returned zeros for assets, equity, cash and share count. Use the
  REST API, and company reports where a field is still missing.
- **Net debt:** Börsdata's figure contradicted Lundin Gold's own report. Compare with reported cash and debt.
- **Basic or diluted EPS:** Börsdata sometimes carries diluted EPS where the company leads with basic (MSAB).
- **Share counts:** period-end, average and split-adjusted counts get mixed. Check the basis before comparing EPS.
- **Trailing or fiscal year:** "latest" KPIs use trailing twelve months. Do not compare them with full-year figures
  without saying so.
- **KPI ids:** KPIs arrive as numbers. Use the stored id-to-name map.
- **Insider transactions:** entries can be unclear. Never infer intent without a source.
- **Transcripts:** web transcripts are often machine-generated and contain errors. Prefer company PDFs.

## Working style

- Start a task with the plan and what it costs to undo. Work in small, testable steps.
- Write tests for valuation code and validation checks. Run `uv run pytest` before every commit.
- Commit and push after each finished company or step.
- Fix data only through a sourced entry in `companies/<ticker>/corrections.yaml`. Never edit raw snapshots.
- Never edit `record.json`, `model.xlsx`, `report.md`, `docs/results.md` or the README results table by hand. Change the inputs
  and rerun the generators.
- `companies/` holds only the current analysis of each company. Move an older one to `archive/companies/`.
- Prompt text lives in `src/analysis/prompts/`, never inline in code. Changed text gets a new version.
- Use neutral language, and keep personal details out of tracked files: write "the owner".
- Step 11 (position sizing) is intentionally out of scope; decisions stay with a human.
