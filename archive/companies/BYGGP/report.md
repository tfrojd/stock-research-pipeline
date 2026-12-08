# Byggpartner (BYGGP)

Record `BYGGP-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 36.80 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/BYGGP/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 36.8 the price is about 9 times trailing earnings with net cash of SEK 336m; the triage implied growth is -0.0389 despite a record order book. |
| 2 | conditional | Drivers are clear (order intake, project margins), but project outcomes in fixed-price contracts cannot be judged from outside. |
| 3 | conditional | Regional builder with three segments and long customer relationships, but contracting has thin margins and no structural moat. |
| 4 | pass | Reports order intake, order book and segment margins each quarter; candid about the weak segment Flodéns. |
| 5 | conditional | Net cash, but contractor net cash is partly customer advances, and the group made operating losses in 2022 and 2023. |
| 6 | pass | Base case EPS about SEK 4.4 in 2029 on SEK 7.0bn net sales at a 3.5% margin. |
| 7 | conditional | A 1 pt change in margin moves base EPS by about 28%; project margin is the key sensitivity. |
| 8 | conditional | Strong cash flow in 2026 rests partly on working capital from a growing order book, which reverses when growth slows. |
| 9 | stop (valuation) | Weighted value about SEK 35.6 and decision price SEK 25.0 after a 30% margin, against SEK 36.8. |
| 10 | pass | Red team complete (separate call, fresh context): Earnings are at a record on a thin margin, and the base case treats that level as normal. Group EBITA margin of 4.4% in Q3 2026 is the highest so far, according to the CEO. Profit leans on one segment: ByggPartner earned 5.2%, against 3.7% at Åhlin & Ekeroth and 1.7% at Flodéns. The reports link ByggPartner's growth to data centre construction in Dalarna, and the year-end report names one customer, EcoDataCenter. The record never mentions this. If that work slows, the best-margin volume shrinks while the group starts many large projects in its weaker segments, with margins nobody outside can see. Cash flatters the picture too: operating cash flow over twelve months was 551 Mkr against EBITA of 242 Mkr, and the CEO says cash flow in contracting swings sharply between quarters. A slowdown could therefore hit volume, margin and net cash together. The base case still applies a P/E of 10.0, above today's roughly 9 times trailing earnings, plus much higher dividends. Base value is only slightly above the price even with those supports, so a small margin miss removes the case. |
| 12 | pass | The year-end report on 2027-02-11 shows Q4 margins and the dividend. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 1.53 | pe 9x | 11.79 |
| base | 50% | 4.38 | pe 10x | 38.35 |
| bull | 20% | 6.23 | pe 12x | 64.51 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 5500 | 7000 | 7800 |
| EBIT margin, exit year (decimal) | 0.0150 | 0.0350 | 0.0450 |
| Net financial cost, exit year (millions) | -5 | -5 | -5 |
| Cumulative dividends per share to exit (per share) | 0.5000 | 2.7000 | 3.5000 |

## Valuation

- Weighted value: SEK 35.61
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 25 (rounded to 0.50)
- The price used (SEK 36.80) is above the decision price.
- Margin of safety rationale: One 30% margin on final value. Thin contracting margins mean small project errors swing profit, and the group made losses only three years ago.
  - uncertainty: Moderate; margins have improved but are thin.
  - irreversibility: Moderate; project losses are realised over long contracts.
  - information asymmetry: Moderate; project-level margins are not disclosed.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.62 | x | Operating leverage: incremental margin 6.0% / current EBIT margin 3.7% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.71 | x | Operating leverage at the base exit-year margin: incremental margin 6.0% / 3.5% |
| gamma | net_sales | 1.74 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.53 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.68% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.66% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 28.00% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 27.65% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 35.59 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 35.61) |
| rho | required_return | -1.81% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- order_book, 2026-09-30: 7241 SEK millions [BYGGP-Q3-2026 p1]
- order_intake, Q1-Q3 2026: 7234 SEK millions [BYGGP-Q3-2026 p1]
- net_sales, Q1-Q3 2026: 4532 SEK millions [BYGGP-Q3-2026 p1]
- net_cash, 2026-09-30: 336 SEK millions [BYGGP-Q3-2026 p1]
- eps, Q1-Q3 2026: 3 SEK units [BYGGP-Q3-2026 p1]
- eps, FY2025: 2.78 SEK units [BYGGP-YE2025 p13]
- dividend_per_share, FY2025: 0.75 SEK units [BYGGP-YE2025 p2]
- shares, Q3-2026: 45342434 units [BYGGP-Q3-2026 p12]
- FACT: The price is SEK 36.8 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: The order book rose to about SEK 7.2bn, an increase of 60% since year-end 2025, with large projects in all three segments. [BYGGP-Q3-2026 p2]
- FACT: The ByggPartner segment's EBITA margin was 5.2% (4.8%) in Q3 2026; Flodéns improved but remains at a low margin. [BYGGP-Q3-2026 p2]
- INFERENCE: Part of the net cash is customer advances tied to the order book. [BYGGP-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [BYGGP-RUN-2026-12-01]

## Unknowns

- Margins on the large projects in the order book. How to find out: Not disclosed; watch segment margins quarter by quarter.
- Share of net cash that is customer advances. How to find out: Balance-sheet note on contract liabilities in the annual report.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Earnings are at a record on a thin margin, and the base case treats that level as normal. Group EBITA margin of 4.4% in Q3 2026 is the highest so far, according to the CEO. Profit leans on one segment: ByggPartner earned 5.2%, against 3.7% at Åhlin & Ekeroth and 1.7% at Flodéns. The reports link ByggPartner's growth to data centre construction in Dalarna, and the year-end report names one customer, EcoDataCenter. The record never mentions this. If that work slows, the best-margin volume shrinks while the group starts many large projects in its weaker segments, with margins nobody outside can see. Cash flatters the picture too: operating cash flow over twelve months was 551 Mkr against EBITA of 242 Mkr, and the CEO says cash flow in contracting swings sharply between quarters. A slowdown could therefore hit volume, margin and net cash together. The base case still applies a P/E of 10.0, above today's roughly 9 times trailing earnings, plus much higher dividends. Base value is only slightly above the price even with those supports, so a small margin miss removes the case.

Challenges:

- FACT: The record omits dependence on data centre work. The year-end report says expanding data centre production for EcoDataCenter contributes strongly to ByggPartner's growth, and the Q3 2026 report (page 2) says data centre building in Dalarna continues at a high level. This is the segment with the highest margin, and the bull case cites its 5.2%. Neither the risk list, the unknowns nor the monitoring checks cover customer or sector concentration. [BYGGP-YE2025, BYGGP-Q3-2026 p2]
- INFERENCE: The record calls the order book a fixed-price risk in the risk list, the bear rationale and gate step 2, but no supplied page gives the contract mix. The year-end report says the group prioritises partnering contracts (samverkansentreprenader) with early customer involvement. That could mean less pricing risk than the record assumes, though partnering does not by itself rule out a fixed or target price. The fixed-price label should be an assumption until the mix is known. [BYGGP-YE2025 p2]
- UNKNOWN: The operating losses in 2022 and 2023 anchor the bear case, the margin of safety and gate step 5, but they are not among the facts and no supplied page shows them. The supplied income statements cover 2024 onwards. The size and cause of the losses, and which segment they came from, cannot be checked here. Without that, a repeat cannot be given a well-founded probability. [BYGGP-YE2025 p13]
- INFERENCE: The bear case does not match its own story. Its rationale cites a repeat of years with operating losses, yet it uses a positive EBIT margin of 1.5% in the exit year, a P/E of 9.0 and a dividend. It also keeps the same -5.0 net financial cost as the base and bull cases, which the model treats as income. If projects fail and advances unwind, that income should shrink or reverse. The bear inputs describe a weak year, not project failure, and should move lower if that is the intended scenario. [BYGGP-RUN-2026-12-01]
- INFERENCE: Volume may be too cautious in the base and bull cases. Order intake over twelve months was 8 560 Mkr, above the exit-year sales of both the base case (7000) and the bull case (7800). The order book is 7 241 Mkr, with a further 3.5bn or so in phase 1 work. The counterpoint is that phase 1 volume was about 5bn at year-end 2025, so the early pipeline has shrunk as projects converted. The record uses neither phase 1 figure, though they are the best lead indicator of order intake on the supplied pages. [BYGGP-Q3-2026, BYGGP-YE2025 p2]
- ASSUMPTION: The base case relies on a higher multiple and higher dividends without evidence. It exits at a P/E of 10.0 while gate step 1 puts the price at about 9 times trailing earnings, and the record has no peer or historical multiples. Cumulative dividends of 2.7 per share in a horizon of about two years compare with 0.75 for FY2025, and no payout policy is cited. On the other side, a pure P/E exit gives no separate credit for net cash of 336 Mkr. The record should state how much of that cash is surplus rather than leave it implicit. [BYGGP-RUN-2026-12-01, BYGGP-YE2025 p2]
- INFERENCE: The housing emphasis looks misplaced. The risk list, the bear case and the bull case all turn on residential building, but the Q3 2026 report names public-sector properties and industry as the largest market categories. Housing appears as a somewhat improved market with just over 500 new-build apartments in the order book. Municipal budgets and industrial investment, including data centres, look like the more relevant demand drivers, and the record tracks neither. [BYGGP-Q3-2026 p2]
- FACT: The bull rationale that all three segments keep improving leaves out context. The Q3 2026 report says Åhlin & Ekeroth reached 3.7% after two quarters of somewhat lower profitability, and the year-end report shows 4.0% for Q4 2025. Flodéns is at 1.7%, still in a transition period with many newly started projects and cautious profit recognition. That caution could release profit later, but the evidence does not show steady improvement in every segment. [BYGGP-Q3-2026, BYGGP-YE2025 p2]

- Weakest assumption: The base case EBIT margin of 3.5% in the exit year, applied to 7000 Mkr of sales that will come largely from projects now starting or not yet signed. The record's own sensitivity shows that 1 pt of margin moves weighted value by about 28%, far more than sales or the required return. Support is short: the LTM margin of about 3.7% is a record period, and the FY2025 and FY2024 operating results on the year-end income statement imply lower margins than 3.5%. The record lists margins on the large projects as unknown. The assumption could also be too low, since Q3 2026 EBITA margin was 4.4% and the company aims for 5% over time. The evidence does not settle which way it errs. How to test it: Track EBITA margin by segment each quarter as the large Flodéns and Åhlin & Ekeroth projects move into production. Look for project write-downs and for how much profit comes from project close-outs. Ask the company for the split between partnering and fixed-price contracts, the data centre share of ByggPartner's sales, and the causes of the 2022 and 2023 losses.
- Scenario probabilities: should change (more spread). A 0.5 weight on the base case is too confident when gate step 2 says project outcomes cannot be judged from outside and the key margins are listed as unknown. Both tails have support. On the downside: record margins, unexamined data centre dependence and many project starts in the weaker segments. On the upside: order intake over twelve months above even the bull case sales, and a Q3 EBITA margin of 4.4%. The record's own test shows that moving weight evenly to the tails barely changes weighted value, so the gain is an honest range rather than a new central value. The bear inputs matter more than its weight: a true project-failure case would be worse than the one modelled.

What would end the thesis:

- EBIT margin over twelve months falls below 3.5% while sales are still growing, showing that the new order book was won at weaker margins. The record's current contradiction level of 2.0% is too lenient, because the base case fails well before that. Where to see it: Group income statement, R12 column, in each quarterly report, starting with the year-end report on 2027-02-11.
- The company reports material write-downs on one or more large projects, or Flodéns returns to a loss as its newly started projects progress. Where to see it: CEO comment and segment sections of the quarterly reports.
- EcoDataCenter or other data centre work in Dalarna is paused, completed without follow-on orders or cut back, and ByggPartner's EBITA margin falls below the 4.6% reported for full-year 2025. Where to see it: ByggPartner segment commentary, order announcements and segment margin in the quarterly reports.
- Net cash of 336 Mkr turns back into net debt without an acquisition or an extra dividend to explain it, showing that the cash was mostly customer advances and project timing. Where to see it: Key figures table, cash flow statement and contract liabilities in the quarterly and annual reports.
- Order intake stays below net sales for several quarters in a row while phase 1 volume keeps falling from about SEK 3.5bn, so the order book drops below SEK 6bn with no early-stage work to refill it. Where to see it: Order intake and order book in the key figures table, and phase 1 volume in the CEO comment.

Numbers in this review that were not found in its input, to be checked by hand: 4.6.

## Monitoring (Step 12)

The year-end report on 2027-02-11 shows Q4 margins and the first effects of the large new projects.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Project margins | Segment margins stay steady as large projects start | Write-downs on projects | open |
| Order book | Order intake keeps the book above SEK 6bn | Order book shrinks quickly | open |
| Cash | Net cash holds as the order book is worked off | Net cash falls sharply as advances unwind | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 3.50 % | below 2 | r12 | open | LTM EBIT margin at Q3 2026 was about 3.7%. |

Triggers:

- report, 2027-02-11
- rerun, 2027-02-11
- price_below, SEK 25

## Decision for the owner

Step 9 stopped: decision price SEK 25.0 against SEK 36.8 on 2026-11-30. Decide whether Byggpartner goes on the watchlist with a price trigger at SEK 25.0 and a rerun after the year-end report on 2027-02-11.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Byggpartner, close 2026-11-30 (snapshot 2026-12-01)
- BYGGP-RUN-2026-12-01 (other): Byggpartner pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/BYGGP/model_inputs.yaml
- BYGGP-YE2025 (company_pdf): Byggpartnergruppen Bokslutskommuniké januari-december 2025 (kvartalsrapport Q4 2025) <https://storage.mfn.se/4d64ef65-d969-48bc-ab5a-c577b31926cd/kvartalsrapport-q4-2025.pdf>
- BYGGP-Q3-2026 (company_pdf): Byggpartnergruppen Delårsrapport Q3 2026 <https://storage.mfn.se/41066827-d60a-4e57-86f8-165c848703d9/kvartalsrapport-q3-2026.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
