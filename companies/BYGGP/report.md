# Byggpartner (BYGGP)

Record `BYGGP-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 39 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/BYGGP/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 36.8 the price is about 9 times trailing earnings with net cash of SEK 336m; the triage implied growth is -0.0389 despite a record order book. (Written 2026-12-01, at SEK 36.80 and a 10% required return.) |
| 2 | conditional | Drivers are clear (order intake, project margins), but project outcomes in fixed-price contracts cannot be judged from outside. |
| 3 | conditional | Regional builder with three segments and long customer relationships, but contracting has thin margins and no structural moat. |
| 4 | pass | Reports order intake, order book and segment margins each quarter; candid about the weak segment Flodéns. |
| 5 | conditional | Net cash, but contractor net cash is partly customer advances, and the group made operating losses in 2022 and 2023. |
| 6 | pass | Base case EPS about SEK 4.4 in 2029 on SEK 7.0bn net sales at a 3.5% margin. |
| 7 | conditional | A 1 pt change in margin moves base EPS by about 28%; project margin is the key sensitivity. |
| 8 | conditional | Strong cash flow in 2026 rests partly on working capital from a growing order book, which reverses when growth slows. |
| 9 | stop (valuation) | Weighted value about SEK 37.65 and decision price SEK 32.00 after a 15% margin, against SEK 39.00. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: Earnings are at a record on a thin margin, and the base case treats that level as normal. Group EBITA margin of 4.4% in Q3 2026 is the highest so far, according to the CEO. Profit leans on one segment: ByggPartner earned 5.2%, against 3.7% at Åhlin & Ekeroth and 1.7% at Flodéns. The reports link ByggPartner's growth to data centre construction in Dalarna, and the year-end report names one customer, EcoDataCenter. The record never mentions this. If that work slows, the best-margin volume shrinks while the group starts many large projects in its weaker segments, with margins nobody outside can see. Cash flatters the picture too: operating cash flow over twelve months was 551 Mkr against EBITA of 242 Mkr, and the CEO says cash flow in contracting swings sharply between quarters. A slowdown could therefore hit volume, margin and net cash together. The base case still applies a P/E of 10.0, above today's roughly 9 times trailing earnings, plus much higher dividends. Base value is only slightly above the price even with those supports, so a small margin miss removes the case. |
| 12 | pass | The year-end report on 2027-02-11 shows Q4 margins and the dividend. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 1.44 | pe 9x | 15.41 |
| base | 50% | 4.29 | pe 9.6x (capped, was 10x) | 42.46 |
| bull | 20% | 6.15 | pe 9.6x (capped, was 12x) | 59.01 |

Exit multiples are capped at 9.6x, the lower of the current P/E and the median of the company's own history. The cap applied to: base, bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 5500 | 7000 | 7800 |
| EBIT margin, exit year (decimal) | 0.0150 | 0.0350 | 0.0450 |
| Net financial cost, exit year (millions) | -5 | -5 | -5 |
| Cumulative dividends per share to exit (per share) | 0.5000 | 2.7000 | 3.5000 |

## Valuation

- Weighted value: SEK 37.65
- Net cash included in that value: SEK 3.39 per share
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 32 (rounded to 0.50)
- The price used (SEK 39) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 30%.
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
| delta | net_sales | 1.71% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.57% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 28.57% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 26.15% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 37.13 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 37.65) |
| rho | required_return | -1.69% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 39 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: The order book rose to about SEK 7.2bn, an increase of 60% since year-end 2025, with large projects in all three segments. [BYGGP-Q3-2026 p2]
- FACT: The ByggPartner segment's EBITA margin was 5.2% (4.8%) in Q3 2026; Flodéns improved but remains at a low margin. [BYGGP-Q3-2026 p2]
- INFERENCE: Part of the net cash is customer advances tied to the order book. [BYGGP-Q3-2026]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [BYGGP-RUN-2026-12-01]
- INFERENCE: Net cash of SEK 3.39 a share is added to each scenario's present value: cash 397.2m less debt 0.0m and cash owed to others 243.4m (SEK, 2026-09-30). [BYGGP-Q3-2026]
- INFERENCE: No exit P/E above 9.6 is used. The current P/E is 9.8, and the median of its own history is 9.6. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Margins on the large projects in the order book. How to find out: Not disclosed; watch segment margins quarter by quarter.
- Share of net cash that is customer advances. How to find out: Balance-sheet note on contract liabilities in the annual report.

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
- price_below, SEK 32

## Decision for the owner

Step 9 stopped: decision price SEK 32.00 against SEK 39.00 on 2026-12-04. Decide whether Byggpartner is on the watchlist with a price trigger at SEK 32.00 and a rerun after the report on 2027-02-11.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Byggpartner, close 2026-12-04 (snapshot 2026-12-08)
- BYGGP-RUN-2026-12-01 (other): Byggpartner pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/BYGGP/model_inputs.yaml
- BYGGP-YE2025 (company_pdf): Byggpartnergruppen Bokslutskommuniké januari-december 2025 (kvartalsrapport Q4 2025) <https://storage.mfn.se/4d64ef65-d969-48bc-ab5a-c577b31926cd/kvartalsrapport-q4-2025.pdf>
- BYGGP-Q3-2026 (company_pdf): Byggpartnergruppen Delårsrapport Q3 2026 <https://storage.mfn.se/41066827-d60a-4e57-86f8-165c848703d9/kvartalsrapport-q3-2026.pdf>
- RERUN-2026-12-08 (other): Byggpartner rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
