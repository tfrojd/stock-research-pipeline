# Safety rails, with evidence

How the system keeps a language model from putting a wrong number or an unsupported claim into a result, and what the
rails have caught.

## The rails

| Rail | What it does | Code | Evidence |
| --- | --- | --- | --- |
| Validation V1-V9 | Nine checks on raw and corrected data before any LLM step. A blocking failure stops the company | [checks.py](../src/validate/checks.py) | Mislabelled currency found in five companies. [Gate status](../archive/docs/pilot/gate_status_v1.md) |
| Corrections layer | A data fix needs a reason, a source and a page. Raw data stays as it was | [corrections.py](../src/validate/corrections.py) | `companies/*/corrections.yaml` |
| Step gates | Any step can stop a company. Code decides the valuation step | [full_run.py](../src/analysis/full_run.py) | All 20 pilot runs stopped at Step 9. [Results](../archive/docs/pilot/full_runs_v1.md) |
| No field for a result | The reply schema has no value, EPS or decision price, so the model cannot supply one | [full_run.py](../src/analysis/full_run.py) | `test_reply_schema_has_no_result_fields` |
| Figure checks | Each listed fact must be on its cited page, with the right period and unit where the table can be read. Figures in claims and findings must be on a cited page or in the input | [page_check.py](../src/analysis/page_check.py) | 171 of 175 figures on the cited page, against 175 of 194 before. [Comparison](../archive/docs/pilot/haiku_full_runs_2026-12-07b.md) |
| Scenario checks | Each exit P/E is placed against the company's own history. Each probability needs its own quoted drivers. Common default sets need a reason | [full_run.py](../src/analysis/full_run.py) | 30/50/20 in all three first runs, in none of the reruns |
| Exit P/E cap | No scenario uses a multiple above the lower of today's P/E and the company's own median. The record shows where it applied | [full_run.py](../src/analysis/full_run.py) | Applied to the bull case in both [Upsales runs](../archive/docs/pilot/upsales_exit_pe_cap_2026-12-07c.md) |
| Red team | A separate call that sees only the record and the cited pages. A review of an older record is refused | [red_team.py](../src/analysis/red_team.py) | Found that Upsales' figures include a business it no longer owns |
| Reproduction tests | Seven analyses done by hand before the code existed | [test_manual_runs.py](../tests/test_manual_runs.py) | Six reproduce. The seventh did not state all its inputs, and the test says so |
| Workbook tests | The exported formulas are recalculated and compared with Python | [test_models.py](../tests/test_models.py) | Run with every `make test` |
| Wording check | Replies with recommendation wording are rejected | [red_team.py](../src/analysis/red_team.py) | All 10 rejected replies in the latest triage |
| Secret check | A pre-push hook looks for keys in every outgoing commit | [check_secrets.sh](../scripts/check_secrets.sh) | Runs on every push |

## Failures that were caught and fixed

| What went wrong | How it was found | Fix |
| --- | --- | --- |
| Börsdata labelled SEK figures as EUR or USD for five companies | Check V1, against the company's own EPS | Sourced currency corrections |
| A P/E valuation ignored net cash | Listed as a known limitation, then taken up in tuning | Net cash is added once, on its own line |
| The red team ran in the session that wrote the analysis | Review of the design | Separate call with no shared context |
| The triage prompt let nearly every company through | Comparison of two models on the same inputs | Triage v2, where code derives the verdict |
| 30 of 153 Haiku triage replies failed their checks twice | The same comparison | New prompt. 1 of 171 failed in the next full triage |
| Some tools still defaulted to larger models after the switch to Haiku | A search through the code, asked for by the owner | One config file. The comparison tools need an explicit model |
| Sales started from total income instead of net sales, which raised Upsales' decision price from 18.4 to 20.3 | Review of the first Haiku runs | Printed net sales come first |
| Figures were cited to the wrong page | Red team, and a script that looked up every figure | Code rejects the reply and says where the figure is |
| Two-column pages were read straight across, which hid an explanation in Nordrest's report | Review against the PDF | Pages of prose are sent in reading order |
| All three first Haiku runs used the probabilities 30/50/20 | Comparison between the runs | Probabilities need quoted drivers |
| The new checks rejected correct replies: "p25" was read as page 25 | Reading each rejection during the test | Checks corrected, with tests |
| The agent reported a dividend error that was not one | The new period check found the figure in a second table | Report corrected, with a note |
| The agent wrote that Upsales' sales base was too high because of a business that had left | Looking up the company's pro forma figures: that business had costs but no revenue | Text corrected, sourced notes in the inputs |
| Upsales' model started from a dividend that was proposed but never paid | Same search, in the report from the annual general meeting | The dividend that was decided comes first |

The wrong alarms matter as much as the others: checks and reviewers are also wrong sometimes, so their findings are checked against
the source too.
