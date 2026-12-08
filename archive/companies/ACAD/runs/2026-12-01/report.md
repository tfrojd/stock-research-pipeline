# AcadeMedia (ACAD)

Record `ACAD-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 135.60 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/ACAD/runs/2026-12-01/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 135.6 the price is about 12.9 times R12 EPS of SEK 10.52; the price may already discount a profit ban. |
| 2 | conditional | Normal drivers (students, school funding, staff costs) are understandable; the Swedish school-profit policy is a binary outcome no outsider can assess. |
| 3 | pass | Scale across preschool, compulsory, upper-secondary and adult education in four countries; school funding is set by municipalities, so pricing power is limited. |
| 4 | pass | Reports quality and reading results and adjusted EBITA excluding IFRS 16; items affecting comparability are small (SEK -8m in Q1 2026/27). |
| 5 | conditional | Net debt SEK 2.1bn excluding leases (1.0 times adjusted EBITDA) but SEK 14.6bn including property leases; long school leases are fixed while political risk is irreversible. |
| 6 | pass | Base case EPS about SEK 12.8 in fiscal 2028/29 on SEK 24.5bn net sales at a 9.7% EBIT margin. |
| 7 | pass | Each 1 point of EBIT margin is about SEK 245m of EBIT, about 16% of base pre-tax profit; the profit-ban outcome dominates all other sensitivities. |
| 8 | pass | Cash flow is seasonal and largely prepaid by municipalities; EBIT includes lease depreciation and lease interest sits in financial items. |
| 9 | stop (valuation) | Weighted value about SEK 114.7 and decision price SEK 86 after a 25% margin, against SEK 135.6. |
| 10 | pass | Red team complete (separate call, fresh context): AcadeMedia's earnings depend on political permission, and the record itself calls the policy outcome one that no outsider can assess. The base case still assumes that regulation tightens while the EBIT margin rises to 9.7% from an R12 level of 9.5%. Funding is set by municipalities, so the company has little means of passing on a funding squeeze. Costs are largely staff and long property leases: lease liabilities are SEK 12,504m, up from 11,242m. A modest cut in funding would therefore fall mostly on profit. Growth also looks weaker than the headline. Net sales rose 14.1%, but organic growth slowed to 4.8% from 6.4%, and that figure already includes bolt-on acquisitions. Meanwhile net debt excluding IFRS 16 rose to SEK 2,102m from 1,244m. The company is adding leases, buildings and debt just as the political risk to its Swedish schools rises. The bear case does not fully show this. It keeps net sales above today's level after the schools are gone, adds disposal proceeds, and shows no separate cost for leases left without students. A real ban could leave owners with less than the bear case shows, and a funding squeeze without a ban could bring earnings well below the base case. |
| 12 | pass | The Q2 2026/27 report on 2027-02-01 and any government programme on independent schools. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 4.31 | pe 10x | 56.96 |
| base | 40% | 12.80 | pe 11x | 123.62 |
| bull | 25% | 16.19 | pe 13x | 181.27 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 23000 | 24500 | 26000 |
| EBIT margin, exit year (decimal) | 0.0600 | 0.0970 | 0.1050 |
| Net financial cost, exit year (millions) | 850 | 850 | 820 |
| Cumulative dividends per share to exit (per share) | 5.6000 | 9 | 9.6000 |
| Shares, exit year (scenario-specific) (millions) | 95.9000 | not set | 92 |
| Extra value per share at exit (sum of parts) (per share) | 20 | 0.0000 | 0.0000 |

## Valuation

- Weighted value: SEK 114.70
- Required return: 10.0%
- Margin of safety: 25%
- Decision price: SEK 86 (rounded to 1)
- The price used (SEK 135.60) is above the decision price.
- Margin of safety rationale: One 25% margin on final value. The political outcome is carried in the scenarios as a 35% bear weight, so the margin is not raised further for it.
  - uncertainty: High; school-profit policy after the September 2026 election.
  - irreversibility: High; a profit ban would be hard to reverse and long property leases remain.
  - information asymmetry: Moderate; political negotiations are not public.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.26 | x | Operating leverage: incremental margin 12.0% / current EBIT margin 9.5% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.24 | x | Operating leverage at the base exit-year margin: incremental margin 12.0% / 9.7% |
| gamma | net_sales | 1.30 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.23 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.93% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.95% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 16.05% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 16.26% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 114.25 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 114.70) |
| rho | required_return | -1.80% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.18 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 2102m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -1.38% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Swedish school profit ban or cap after the 2026 election (political): Binary-like policy outcome carried as the bear scenario (Swedish school profit lost to shareholders, about SEK 20 a share from a sale of the schools); not a normal DCF driver.

## Key facts and claims

- net_sales_r12, Oct 2025-Sep 2026: 20939 SEK millions [ACAD-Q1-2627 p15]
- ebit_r12, Oct 2025-Sep 2026: 1998 SEK millions [ACAD-Q1-2627 p15]
- eps_r12, Oct 2025-Sep 2026: 10.52 SEK units [ACAD-Q1-2627 p15]
- net_financial_items_r12, Oct 2025-Sep 2026: -715 SEK millions [ACAD-Q1-2627 p15]
- organic_growth_pct, Q1-2026/27: 4.80 units [ACAD-Q1-2627 p2]
- net_debt_excl_ifrs16, 2026-09-30: 2102 SEK millions [ACAD-Q1-2627 p6]
- net_debt_incl_ifrs16, 2026-09-30: 14605 SEK millions [ACAD-Q1-2627 p6]
- dividend_per_share, FY2025/26: 2.80 SEK units [ACAD-AGM2026 p4]
- FACT: The price is SEK 135.6 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: Net sales rose 14.1% in Q1 2026/27, of which 4.8% organic; EBIT was SEK 343m (292). [ACAD-Q1-2627 p2]
- FACT: In the September 2026 election the four opposition parties won 176 of 349 seats. [WEB-AJC-SE-ELECTION-2026]
- FACT: The Social Democrats campaigned on banning profits in schools. [WEB-REALTID-S-PROFIT-BAN]
- INFERENCE: The probability of a profit ban or cap is higher than at the Phase 1 run, but its form and timing are not known. [WEB-AJC-SE-ELECTION-2026, WEB-REALTID-S-PROFIT-BAN]
- ASSUMPTION: The fiscal 2028/29 EPS is used as the "2029" EPS; scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [ACAD-RUN-2026-12-01]

## Unknowns

- Which government is formed after the 2026 election and what it agrees on independent schools. How to find out: Government declaration and budget; Riksdag documents.
- Whether the AGM on 2026-12-02 approves the SEK 2.80 dividend (a shareholder proposes SEK 0). How to find out: AGM press release on 2026-12-02.
- The price the Swedish schools would fetch in a sale under a profit ban. How to find out: Not knowable in advance; the SEK 20 a share is the Phase 1 estimate.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: AcadeMedia's earnings depend on political permission, and the record itself calls the policy outcome one that no outsider can assess. The base case still assumes that regulation tightens while the EBIT margin rises to 9.7% from an R12 level of 9.5%. Funding is set by municipalities, so the company has little means of passing on a funding squeeze. Costs are largely staff and long property leases: lease liabilities are SEK 12,504m, up from 11,242m. A modest cut in funding would therefore fall mostly on profit. Growth also looks weaker than the headline. Net sales rose 14.1%, but organic growth slowed to 4.8% from 6.4%, and that figure already includes bolt-on acquisitions. Meanwhile net debt excluding IFRS 16 rose to SEK 2,102m from 1,244m. The company is adding leases, buildings and debt just as the political risk to its Swedish schools rises. The bear case does not fully show this. It keeps net sales above today's level after the schools are gone, adds disposal proceeds, and shows no separate cost for leases left without students. A real ban could leave owners with less than the bear case shows, and a funding squeeze without a ban could bring earnings well below the base case.

Challenges:

- INFERENCE: The bear case contradicts itself. Its rationale says the Swedish schools are disposed of and only preschool, adult education and international units remain. Yet it uses net sales of SEK 23,000m, above R12 net sales of SEK 20,939m for the whole group, and then adds SEK 20 a share of disposal proceeds. It also uses the same SEK 850m net financial cost as the base case, although leases should either leave with the schools or remain as a stranded cost. If the schools go, net sales should move down sharply and lease costs need explicit treatment. If they stay, the SEK 20 should be removed. [ACAD-RUN-2026-12-01, ACAD-Q1-2627 p15]
- FACT: The claim that 4.8% of Q1 growth was organic leaves out a qualifier. The page says "Organic growth, including bolt-on acquisitions, was 4.8 percent (6.4)". Growth without any acquisitions is therefore not shown on the cited page and may be lower. The record also omits the slowdown from 6.4%. The base rationale then lists organic growth and add-on acquisitions as separate sources of growth, which risks counting bolt-on deals twice. [ACAD-Q1-2627 p2]
- INFERENCE: Base net sales of SEK 24,500m in fiscal 2028/29 look too high for the stated growth of about 5% a year, starting from SEK 20,360m in 2025/26 or SEK 20,939m R12. Either the growth text or the net sales input is wrong, and the pipeline should reconcile them. If 5% is the real view, base net sales should move down. If faster growth is intended, it probably depends on acquisitions, and their funding should be visible in debt and financial cost. [ACAD-RUN-2026-12-01, ACAD-Q1-2627 p2]
- INFERENCE: The base net financial cost of SEK 850m looks light. Q1 financial expenses were already SEK 212m against 186m a year earlier, and the company attributes the rise to larger lease liabilities and higher interest rates. R12 financial expenses are SEK 795m before financial income. The base case adds several years of expansion, which normally brings more leases and debt. Unless financial income stays high, this input should move up, which lowers base EPS. [ACAD-Q1-2627 p6]
- FACT: Recent earnings had help from below the operating line. Q1 financial income was SEK 41m against 1m a year earlier, and R12 financial income is SEK 80m against 40m for full-year 2025/26. This lowers the R12 net financial cost to SEK 715m and lifts the R12 EPS of SEK 10.52 used in the Step 1 multiple. The record does not mention it. The cited pages do not explain the income or show that it recurs; note 6 of the report is the place to check. [ACAD-Q1-2627 p15]
- FACT: The balance sheet gate quotes net debt of 1.0 times adjusted EBITDA but not its direction. Net debt excluding IFRS 16 rose to SEK 2,102m from 1,244m in a year, and the ratio rose from 0.7. Buildings rose to SEK 1,650m from 1,155m and property loans to SEK 903m from 612m. Leverage is still well inside the company's 3.0 target, so this is not distress. It does show more capital being tied to property while the policy risk is open. [ACAD-Q1-2627 p6]
- UNKNOWN: The policy evidence is thin for the weight it carries. Neither web source has saved text, so the seat count and the campaign pledge could not be checked here. The record names only the Social Democrats as campaigning for a ban. It gives nothing on the positions of the other three opposition parties, whether they can form a government, or how long legislation and transition would take. A completed ban and disposal within the model horizon is asserted, not shown. [WEB-AJC-SE-ELECTION-2026, WEB-REALTID-S-PROFIT-BAN]
- INFERENCE: The record may also be too harsh, because political risk appears to be charged more than once. It has a 35% bear weight. The base exit multiple is 11.0, below the current 12.9 times R12 EPS, with no stated reason. The 25% margin of safety then cites school-profit policy under both uncertainty and irreversibility, although its rationale says the margin is not raised for politics. If the base case means no profit ban, the lower multiple needs its own justification or should move up. [ACAD-RUN-2026-12-01]

- Weakest assumption: The base case EBIT margin of 9.7% in fiscal 2028/29, above the R12 level of 9.5%, in a scenario defined as tighter regulation of funding and value transfers. The scenario text points to margin pressure while the input assumes a small improvement. The record's own sensitivity shows that one point of margin in every scenario moves weighted value by about 16%. Q1 gives little support: full-time employees rose 8.3% against 7.4% for students, and the R12 adjusted EBITA margin was flat at 7.4%. EBIT under IFRS 16 also excludes lease interest, so it can look stable while property costs rise. No supplied page gives margins by segment or the effect of any funding proposal. How to test it: Split EBIT and adjusted EBITA by segment from the company reports and identify the part exposed to Swedish school funding. Compare funding increases with wage and rent increases for the same schools. Then run the base case with a margin below the R12 level and see whether it still differs clearly from the bear case. Track the adjusted EBITA margin alongside the EBIT margin.
- Scenario probabilities: no change suggested. The base weight is not excessive, and the bear and bull weights are both material. The supplied evidence does not justify moving them: the political sources have no saved text and the government is not yet known. The larger fault is in what the scenarios contain. The bear case mixes a disposal of the schools with group-level net sales, and the base case assumes tighter rules at no margin cost. A funding squeeze or partial cap without a ban has no scenario of its own. Fix these inputs first, then review the weights once a government programme exists. The record says the profit-ban outcome dominates all other sensitivities, but no sensitivity row shows a shift between bear and bull; the only probability test moves weight equally to both tails.

What would end the thesis:

- A government agreement or bill proposes a ban or cap on profits in Swedish independent schools with a stated start date. The base and bull cases would then no longer describe the business. Where to see it: Government declaration, budget and Riksdag documents; company press releases in response.
- A government agreement explicitly leaves profits in independent schools in place. This would invalidate the 35% bear weight and the record's cautious valuation, so the case against would need to be rebuilt. Where to see it: Government declaration and the published agreement between the governing parties.
- R12 EBIT margin falls below 8.5%, or the R12 adjusted EBITA margin falls clearly below 7.4% while net sales still grow. Either would show that funding is not covering staff and property costs. Where to see it: Q2 2026/27 report on 2027-02-01 and later interim reports, key figures table and income statement.
- Student numbers fall in Swedish compulsory schools while property-related lease liabilities keep rising above SEK 12,504m. Fixed costs would then be growing against a shrinking base. Where to see it: Segment student numbers and the financial position table in the interim reports.
- Organic growth, including bolt-on acquisitions, keeps slowing from 4.8% while net debt excluding IFRS 16 keeps rising from SEK 2,102m. Growth would then depend on debt-funded acquisitions. Where to see it: Summary table and financial position section of the Q2 2026/27 report and later reports.

## Monitoring (Step 12)

The Q2 2026/27 report on 2027-02-01 and any government statement on independent schools are the next checks.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| School-profit policy | The government agreement leaves profits in independent schools in place | A profit ban or cap is agreed or proposed | open |
| Student numbers | Students keep growing (121,436 in Q1 2026/27, +7.4%) | Students fall in Swedish compulsory schools | open |
| Dividend | The AGM approves SEK 2.80 | The dividend is cut or withdrawn | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 9.50 % | below 8.50 | r12 | open | Base case 9.7%; R12 EBIT margin 9.5% at Q1 2026/27. |

Triggers:

- report, 2027-02-01
- rerun, 2027-02-01
- price_below, SEK 86

## Decision for the owner

Step 9 stopped: decision price SEK 86 against SEK 135.6 on 2026-11-30, with the school-profit policy as a flagged political outcome. Decide whether AcadeMedia goes on the watchlist with a price trigger at SEK 86 and a rerun after the Q2 report on 2027-02-01 or a government statement on independent schools.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, AcadeMedia, close 2026-11-30 (snapshot 2026-12-01)
- ACAD-RUN-2026-12-01 (other): AcadeMedia pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/ACAD/runs/2026-12-01/model_inputs.yaml
- ACAD-YE2526 (company_pdf): AcadeMedia Year-end report July 2025 - June 2026 <https://storage.mfn.se/69ce2060-38c2-42fc-970e-33cee36425c8/academedia-interim-report-2526-q4.pdf>
- ACAD-AGM2026 (press_release): Notice of Annual General Meeting of AcadeMedia AB (publ), 22 October 2026 <https://storage.mfn.se/0f91bb53-702d-4db8-9fde-1c12f70fb6dc/notice-of-annual-general-meeting-of-academedia-ab-publ.pdf>
- ACAD-Q1-2627 (company_pdf): AcadeMedia Interim report July 2026 - September 2026 (Q1 2026/27) <https://storage.mfn.se/c29b4f5a-93d7-4a6b-88a2-eae2ad6d1837/academedia-interim-report-2026-27-q1.pdf>
- WEB-AJC-SE-ELECTION-2026 (web): AP via AJC, Complete vote count in Swedish election shows a narrow majority for the left-leaning opposition <https://www.ajc.com/news/2026/09/complete-vote-count-in-swedish-election-shows-a-narrow-majority-for-the-left-leaning-opposition/>
- WEB-REALTID-S-PROFIT-BAN (web): Realtid, Socialdemokraterna går till val på att förbjuda vinster i skolan <https://www.realtid.se/samhalle/socialdemokraterna-gar-till-val-pa-att-forbjuda-vinster-i-skolan/>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
