# Walkthrough

One company from start to finish, the safeguards, and what does not work yet.

The idea and the 12 steps are in the [README](../README.md#the-idea). This page shows them at work.

## One company: Hacksaw

Hacksaw develops online casino games and is paid a share of what they earn. It is one of two buy candidates in the
[results](results.md).

1. **The data was wrong, and code found it.** The data provider had labelled Hacksaw's figures as euro when they were kronor. The
   check compares them with the company's own report, so the company was blocked until a
   [sourced correction](../companies/HACK/corrections.yaml) was in place.
2. **The business.** Operating margins are about 82% and there is no debt. But ten games bring in 52% of revenue, the company has a
   short public history, and Brazil closed its market in October 2026. Four steps were marked "conditional" for such reasons.
3. **Three cases.** The model set the assumptions, and code computed the values.

   | | Bear | Base | Bull |
   | --- | --- | --- | --- |
   | Probability | 30% | 50% | 20% |
   | Revenue in 2029, EUR million | 190 | 290 | 380 |
   | Exit P/E the model proposed | 7 | 10 | 13 |
   | Exit P/E used, capped at today's 9 | 7 | 9 | 9 |
   | Value per share today | SEK 44 | SEK 85 | SEK 110 |

4. **Valuation.** The weighted value is SEK 77.51. Less a 15% margin of safety, the decision price is SEK 66. The price was SEK 61.70
   on 2026-12-04, so Hacksaw passed.
5. **The case against.** The red team reviewed the analysis before this last valuation. It found that revenue fell from Q2 to Q3 2026,
   that the base case needs growth to return, and that no case has flat revenue. It wanted more weight on the bear case. If revenue
   stays flat, it wrote, neither the base nor the bull case describes the business.
6. **Output.** A [report](../companies/HACK/report.md), a [record](../companies/HACK/record.json) that must fit a strict schema, and a
   [workbook](../companies/HACK/model.xlsx) with live formulas.

So "buy candidate" means worth a closer look by a person. The numbers pass, and a serious objection is still open.

## The safeguards

| Risk | What stops it |
| --- | --- |
| Wrong source data | Nine checks before any model call. They found mislabelled currencies in five companies |
| Invented or misread figures | Code looks up each figure on its cited page and sends the reply back if it is not there |
| Arithmetic by the model | The reply has no field for a value or a decision price |
| A review that agrees with itself | The red team is a separate call that sees only the result and the cited pages |
| An agent that goes too far | [Standing rules](../CLAUDE.md), a person's approval for key choices, and a secret check before every push |

More, with evidence and the mistakes that were caught: [safety-rails.md](safety-rails.md).

## What does not work yet

**The answer can depend on the run.** Upsales was analysed twice with identical inputs. The decision prices were SEK 25.0 and 28.8,
with the share price at 25.40. One run stops and the other passes. The difference came from the model's growth and margin
assumptions. [The comparison](../archive/docs/pilot/upsales_exit_pe_cap_2026-12-07c.md) shows every input. A likely next step is to run each
company several times and show the spread.

Also:

- **No track record.** Nothing has been compared with what happened later, so there is no evidence yet that the values are right.
- **Reasons can be required, not judged.** The model often lands on the same probabilities, 35/45/20, for different companies.
- **The result depends on the rules.** With the pilot's stricter margin and required return, no company passed, Hacksaw included.
- **It misses what is not in the saved reports.** Nordrest's Q3 report, for example, was not found.

The full list is in [limitations.md](limitations.md).

## Where to look next

| To see | Open |
| --- | --- |
| Who decided what, and why | [decisions.md](decisions.md) |
| The text the model gets | [The method prompt](../src/analysis/prompts/full_run_v1.md) |
| How replies are checked | [full_run.py](../src/analysis/full_run.py), [page_check.py](../src/analysis/page_check.py) |
| The valuation | [scenario.py](../src/models/scenario.py) |

This is a research project, not investment advice.
