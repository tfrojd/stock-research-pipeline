# Decisions

What was decided, by whom and why. "Owner" means the owner chose or approved it. "Agent" means the coding agent chose it
while building, within an approved task. New decisions go at the bottom.

| Date | Decision | By | Why | Cost or risk |
| --- | --- | --- | --- | --- |
| 2026-11-18 | Corrections are separate, sourced files. Raw data is never edited | Owner | Börsdata labelled SEK figures as EUR. Each fix can be traced and undone | Someone has to find the source |
| 2026-11-18 | Python computes the valuation and exports a workbook with live formulas | Owner | The numbers can be tested, and followed cell by cell | Two versions of the model to keep equal. Tests compare them |
| 2026-11-19 | A check can be downgraded to a warning if the company's own figures disagree | Owner | Overriding a value would have hidden a real conflict (Hacksaw Q1-2025) | A warning is easier to overlook than a stop |
| 2026-11-25 | Screen v1 and its Q-score ([proposal](../archive/docs/qscore-proposal.md)) | Owner, on the agent's proposal | The brief named a Q-score without defining it | The weights are judgment, not fitted to outcomes |
| 2026-12-01 | Missing company facts only warn in triage. Full runs still need them | Owner | Extracting facts for 160 companies before triage would cost more than the triage | Triage can run on data with an unseen label error |
| 2026-12-07 | The red team is a separate call with no shared context | Owner | A session that reviews its own work tends to agree with itself | It sees only the record and the cited pages |
| 2026-12-07 | Screen v1.1: negative five-year cash flow passes if at least half of the years were positive | Owner asked for a looser screen; the agent implemented it | One heavy investment year should not exclude a company | 18 more companies to triage (160 to 178) |
| 2026-12-07 | Flat 15% margin of safety, before 20-30% per company | Owner | All 20 pilot companies stopped at the valuation step | Less room for error in the scenarios |
| 2026-12-07 | Net cash is added once, and net debt is not subtracted | Owner approved the tuning it was part of | A P/E does not see cash, but interest on debt is already in EPS | Cash set aside for acquisitions counts in full |
| 2026-12-07 | Haiku for every LLM step, set in one file ([llm.yaml](../config/llm.yaml)) | Owner | Saves usage limits during development | More format errors and retries. Code checks have to do more |
| 2026-12-07 | Triage v2: the model answers four criteria and code derives the verdict | Owner asked for a tighter prompt; the agent designed it | With the old prompt, Haiku let 121 of 123 companies through | Calibrated on 30 companies against another model's answers |
| 2026-12-07 | Sales start from the company's printed net sales | Agent | Börsdata's revenues can be total income, with capitalised work included | Needs the fact from the report. Otherwise Börsdata is used |
| 2026-12-07 | Required return 6%, before 10% and then 8% | Owner | The owner's choice; no reason is recorded | Raises every value. In three runs, 8% to 6% raised decision prices by about 4% |
| 2026-12-07 | Exit P/Es are argued against the company's own history, and probabilities from quoted drivers | Owner | The first three Haiku runs all used 30/50/20, and no multiple had a source | A high old range can pull multiples up (Upsales) |
| 2026-12-07 | That history uses the next four quarters' EPS | Agent | The model applies its exit multiple to the following year's EPS | Uses hindsight, and is low for a company that grew fast |
| 2026-12-07 | Exit P/Es are capped at today's P/E, or at the median of the company's own history if that is lower | Owner | Upsales passed the valuation step only because its multiples were above today's | Ties the value to the market price. Today's P/E can itself be distorted (Upsales) |
| 2026-12-07 | The cap applies in code to all three scenarios, and the run's own multiple stays in the record | Agent | Their order can never be reversed, and the effect can be seen | The base and bull cases can get the same multiple |
| 2026-12-07 | The dividend the shareholders' meeting decided replaces the board's proposal | Agent | Upsales proposed 0.75 a share and then paid no cash dividend | After a year without a dividend, the model has none |
| 2026-12-08 | All finished analyses are valued with the current rules, the cap included | Agent, after the owner asked for visible results | The results used four different sets of rules and could not be compared | The business analyses are up to two weeks older than the valuations |
| 2026-12-08 | The results table may say "buy candidate". Reports and model replies still may not | Owner asked for it; the agent set the limit | A reader should see what the method found | Can be read as advice. The table says that it is not |

## Plans and proposals

Kept as they were approved, with later changes marked:

- [phase2-plan.md](../archive/docs/phase2-plan.md): the pilot plan, its acceptance criteria and the questions put to the owner.
- [qscore-proposal.md](../archive/docs/qscore-proposal.md): the screen proposal, with the owner's final decisions at the top.

## Open

- Should today's P/E be adjusted for businesses that have left before it is used as the cap? For Upsales it would be about 11.8, not 15.7.
- Should a full run be repeated, and how should differing answers be combined?
- When should the other 17 companies get a full run on Haiku?
- Should triage be rerun at 6%?
