# Fundamental stock research pipeline

A system that looks for undervalued Swedish companies. It was built with a coding agent.

## The idea

A language model is good at reading reports and arguing about a business. It is unreliable with arithmetic, and it can sound sure
when it is wrong. So the work is split, and the cheap steps come first:

- **The model** reads the reports, copies figures with their page, and states assumptions and reasons.
- **Code** checks the data first, looks up the copied figures on the cited pages, and computes every valuation number.
- **A person** sets the rules and makes the decisions. The rules are currently a 6% required return per year and a price at least 15%
  below the estimated value (the margin of safety).
- **Only a few companies get the full analysis.** Having a model read and analyse company reports is expensive. So code first filters
  all companies on figures from Börsdata, a financial data service, and a short model call (the triage) picks the candidates
  worth a full analysis.

## What it does: from 903 companies to two

| Stage | What happens | Companies left |
| --- | --- | --- |
| Start | All Swedish listings | 903 |
| 1. Filter | Code removes companies that are based abroad, in finance or real estate, hard to trade, loss-making or with inconsistent data | 160 |
| 2. Data checks | Code compares the figures with each other and, where available, with the company's reports | 153 |
| 3. Triage | A short model call: could the price be wrong, and can the business be understood? | 20 |
| 4. Full analysis | The 12 steps below, with a spreadsheet model and a red team | 20 |
| **Result** | The share price is at or below the method's limit, the decision price | **2** |

Sources: [screen](archive/docs/qscore-proposal.md), [triage](archive/docs/pilot/triage_all_2026-12-01.md).

## The 12 steps

The full analysis asks these questions in order, and any step can stop a company:

| Steps | Question |
| --- | --- |
| 1-2 | Could the price be wrong, and what drives the result? |
| 3-5 | Is the business good, is management realistic, and what could break it? |
| 6-8 | What do bear, base and bull look like, what matters most, and does cash match profit? |
| 9 | Is the price at or below the **decision price**? That is the probability-weighted value less a margin of safety |
| 10 | What is the strongest case against? Asked in a separate call that did not write the analysis |
| 12 | Which future figures would prove the analysis wrong? |

Step 11 is left out on purpose. The full rules are in the [method prompt](src/analysis/prompts/full_run_v1.md).

## The result

<!-- results:start -->
| Company | Result | Price 2026-12-04, SEK | Decision price, SEK | Difference | Files |
| --- | --- | --- | --- | --- | --- |
| Hacksaw | **Buy candidate** | 61.70 | 66.00 | +7% | [report](companies/HACK/report.md), [workbook](companies/HACK/model.xlsx) |
| I-Tech | **Buy candidate** | 69.00 | 70.50 | +2% | [report](companies/ITECH/report.md), [workbook](companies/ITECH/model.xlsx) |

No other company clearly passed.
<!-- results:end -->

**See how it works on a real company: [Hacksaw, from wrong source data to buy candidate](docs/walkthrough.md)**

[All results](docs/results.md) · [What does not work yet](docs/limitations.md)

## Design choices

| Choice | Why |
| --- | --- |
| **The model never produces a valuation number.** Its reply has no field for one | Arithmetic in code can be tested and repeated |
| **Data is checked before a model sees it.** Nine checks, and a serious failure stops the company | A good argument built on wrong figures is still wrong. Five companies had mislabelled currencies |
| **Every fact needs a source.** Code looks up figures on the cited page and sends the reply back if they are not there | Models misread tables and cite the wrong page |
| **The critic starts cold.** The red team sees the finished analysis and the cited pages, nothing else | A model that reviews its own work tends to agree with itself |
| **Cheap steps come first.** Code filters, a short model call sorts, and only a few companies get the full analysis | Most companies can be ruled out for almost nothing |

More: [safeguards and the mistakes they caught](docs/safety-rails.md) · [who decided what, and why](docs/decisions.md)

## Technical overview

```
Börsdata REST API            company reports (PDF)
       |                            |
       v                            v
  1. Ingest  ------------->  reference facts, with source and page
  append-only snapshots,            |
  DuckDB                            |
       |                            |
       v                            v
  2. Validation V1-V9, on raw and on corrected data  <---  sourced corrections
       |  (a blocking failure stops the company)
       v
  3. Quant screen: filters, then a weighted Q-score             code only
       v
  4. Triage, Steps 1-2                                          LLM, fixed JSON reply
       v
  5. Full analysis, Steps 3-9 and 12                            LLM judgment + Python model
       v
  6. Red team, Step 10                                          separate LLM call, no shared context
       v
  record.json  +  model.xlsx (live formulas)  +  report.md
       v
  7. Monitoring: checks, price trigger and next report date in each record
```

Each analysis ends in three files: a record that must fit a strict schema, a workbook with live formulas and a readable report. Tests
recalculate the workbook and compare it with Python. They also check the code against seven analyses made by hand; six
reproduce, and the seventh did not state all its inputs.

### Prompts

All prompt text is in [src/analysis/prompts/](src/analysis/prompts):

| File | Used for |
| --- | --- |
| [full_run_v1.md](src/analysis/prompts/full_run_v1.md) | **The method prompt:** all 12 steps, the gates, and the evidence and valuation rules |
| [full_run_call_v3.md](src/analysis/prompts/full_run_call_v3.md), [full_run_v2_user.md](src/analysis/prompts/full_run_v2_user.md), [full_run_v2_retry.md](src/analysis/prompts/full_run_v2_retry.md) | Full run as a single call: rules added to the method prompt, message template and the text added on a retry |
| [triage_v2.md](src/analysis/prompts/triage_v2.md), [triage_v2_user.md](src/analysis/prompts/triage_v2_user.md), [triage_v2_retry.md](src/analysis/prompts/triage_v2_retry.md) | Triage: system prompt, message template and the line added on a retry |
| [red_team_v1.md](src/analysis/prompts/red_team_v1.md), [red_team_v1_user.md](src/analysis/prompts/red_team_v1_user.md), [red_team_v1_retry.md](src/analysis/prompts/red_team_v1_retry.md) | Red team: system prompt, message template and the line added on a retry |

Earlier versions are in [archive/prompts/](archive/prompts). The exact text sent and every raw reply are saved locally under `data/`,
which is not in git.

## How this was built

A coding agent (Claude Code) wrote the code, tests and documentation. The owner set the goals, approved the plans and made the
decisions.

- **Approval gates.** The pilot and the screen started as written proposals. The owner approved the screen, the valuation settings,
  the model choice and which companies to run. [decisions.md](docs/decisions.md) lists who decided what, and why.
- **Standing rules.** [CLAUDE.md](CLAUDE.md) holds the boundaries the agent works within.
- **Test small, then scale.** New prompts ran on a few companies first. Their errors became checks and tests.
- **Failures are kept.** [safety-rails.md](docs/safety-rails.md) shows each safeguard with evidence, and the mistakes that were
  caught. [limitations.md](docs/limitations.md) lists what is still weak, how much answers vary and what a company costs.

## Run it

`uv sync` and `make test` work without keys or data. The rest needs the following.

You need Python 3.12 and [uv](https://docs.astral.sh/uv/), a Börsdata API key for live data, and `pdftotext` (Poppler)
for full runs and the red team. Every LLM step uses the model and backend in [config/llm.yaml](config/llm.yaml): `cli` is a signed-in
Claude Code CLI, `sdk` needs `ANTHROPIC_API_KEY` in `.env`.

```sh
uv sync
cp .env.example .env            # then add BORSDATA_API_KEY
scripts/install_hooks.sh        # secret check before every push
make test                       # offline; `uv run pytest -m live` makes one real Börsdata call
```

```sh
# Data and validation for one company (exits 1 if a blocking check fails)
uv run python -m src.ingest.borsdata --ticker HACK

# Quant screen
uv run python -m src.screen.v1 --help

# Triage inputs for every company that passes the screen's filters
uv run python -m src.analysis.triage_all --screen-date 2026-11-25 --as-of 2026-12-01 --out-date 2026-12-01

# Triage with the model in config/llm.yaml (resumes if stopped)
uv run python -m src.analysis.triage_run --screen-date 2026-11-25 --set all_2026-12-01

# Compare two models on saved triage inputs (resumes if stopped)
uv run python -m src.analysis.triage_compare --models MODEL_A MODEL_B --backend cli --inputs data/triage/inputs/all_2026-12-01 \
    --baseline data/triage/session/all_2026-12-01

# Value finished analyses again with the current rules, then update the results table (no model call)
uv run python -m src.models.rerun --date 2026-12-08 --all
uv run python -m src.analysis.results

# Full run as one model call (needs reference.yaml and the saved reports); --dry-run only writes the prompt
uv run python -m src.analysis.full_run --ticker NREST --date 2026-12-08 --dry-run

# Red team: --dry-run writes the exact prompts without calling a model
uv run python -m src.analysis.red_team --all --dry-run
uv run python -m src.analysis.red_team --ticker HACK
```

After changing the record models, regenerate the JSON Schema with `uv run python -m src.analysis.schemas.export`.

## Repo layout

| Path | Content |
| --- | --- |
| `src/ingest/` | Börsdata client (key redaction, rate limit), snapshots, DuckDB store |
| `src/validate/` | Checks V1-V9 and the corrections layer |
| `src/screen/` | Quant screen and its config (`screen_v1_1.yaml`; v0 and v1 are kept for comparison) |
| `src/analysis/` | Prompts, triage, model comparison, full-run runner, red team, report renderer, record schema |
| `src/models/` | Scenario model, mine-life model, workbook export, record builder |
| `src/pipeline/` | Time, token and cost log per stage |
| `companies/<ticker>/` | The current analysis: `report.md`, `model.xlsx` and `record.json`, and the inputs they are made from |
| [docs/](docs) | [Results](docs/results.md), [walkthrough](docs/walkthrough.md), [decisions](docs/decisions.md), [safety rails](docs/safety-rails.md) and [limitations](docs/limitations.md) |
| [archive/](archive/README.md) | Earlier runs, pilot notes and old prompt versions |
| `tests/` | Offline tests: valuation, workbook formulas, checks, schemas, prompts, LLM runners with fake callers |
| [CLAUDE.md](CLAUDE.md) | Rules for agents: hard boundaries, data pitfalls, working style |
