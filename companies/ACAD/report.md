# AcadeMedia (ACAD)

Record `ACAD-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 139.40 on 2026-12-04. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/ACAD/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 135.6 the price is about 12.9 times R12 EPS of SEK 10.52; the price may already discount a profit ban. (Written 2026-12-01, at SEK 135.6 and a 10% required return.) |
| 2 | conditional | Normal drivers (students, school funding, staff costs) are understandable; the Swedish school-profit policy is a binary outcome no outsider can assess. |
| 3 | pass | Scale across preschool, compulsory, upper-secondary and adult education in four countries; school funding is set by municipalities, so pricing power is limited. |
| 4 | pass | Reports quality and reading results and adjusted EBITA excluding IFRS 16; items affecting comparability are small (SEK -8m in Q1 2026/27). |
| 5 | conditional | Net debt SEK 2.1bn excluding leases (1.0 times adjusted EBITDA) but SEK 14.6bn including property leases; long school leases are fixed while political risk is irreversible. |
| 6 | pass | Base case EPS about SEK 12.8 in fiscal 2028/29 on SEK 24.5bn net sales at a 9.7% EBIT margin. |
| 7 | pass | Each 1 point of EBIT margin is about SEK 245m of EBIT, about 16% of base pre-tax profit; the profit-ban outcome dominates all other sensitivities. |
| 8 | pass | Cash flow is seasonal and largely prepaid by municipalities; EBIT includes lease depreciation and lease interest sits in financial items. |
| 9 | stop (valuation) | Weighted value about SEK 97.05 and decision price SEK 82.00 after a 15% margin, against SEK 139.4. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: AcadeMedia's earnings depend on political permission, and the record itself calls the policy outcome one that no outsider can assess. The base case still assumes that regulation tightens while the EBIT margin rises to 9.7% from an R12 level of 9.5%. Funding is set by municipalities, so the company has little means of passing on a funding squeeze. Costs are largely staff and long property leases: lease liabilities are SEK 12,504m, up from 11,242m. A modest cut in funding would therefore fall mostly on profit. Growth also looks weaker than the headline. Net sales rose 14.1%, but organic growth slowed to 4.8% from 6.4%, and that figure already includes bolt-on acquisitions. Meanwhile net debt excluding IFRS 16 rose to SEK 2,102m from 1,244m. The company is adding leases, buildings and debt just as the political risk to its Swedish schools rises. The bear case does not fully show this. It keeps net sales above today's level after the schools are gone, adds disposal proceeds, and shows no separate cost for leases left without students. A real ban could leave owners with less than the bear case shows, and a funding squeeze without a ban could bring earnings well below the base case. |
| 12 | pass | The Q2 2026/27 report on 2027-02-01 and any government programme on independent schools. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 4.31 | pe 8.8x (capped, was 10x) | 56.73 |
| base | 40% | 12.80 | pe 8.8x (capped, was 11x) | 108.37 |
| bull | 25% | 16.19 | pe 8.8x (capped, was 13x) | 135.37 |

Exit multiples are capped at 8.8x, the lower of the current P/E and the median of the company's own history. The cap applied to: bear, base, bull.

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

- Weighted value: SEK 97.05
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 82 (rounded to 1)
- The price used (SEK 139.40) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 25%.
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
| delta | net_sales | 1.96% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 16.05% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 16.30% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 95.82 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 97.05) |
| rho | required_return | -1.84% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 139.4 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Net sales rose 14.1% in Q1 2026/27, of which 4.8% organic; EBIT was SEK 343m (292). [ACAD-Q1-2627 p2]
- FACT: In the September 2026 election the four opposition parties won 176 of 349 seats. [WEB-AJC-SE-ELECTION-2026]
- FACT: The Social Democrats campaigned on banning profits in schools. [WEB-REALTID-S-PROFIT-BAN]
- INFERENCE: The probability of a profit ban or cap is higher than at the Phase 1 run, but its form and timing are not known. [WEB-AJC-SE-ELECTION-2026, WEB-REALTID-S-PROFIT-BAN]
- ASSUMPTION: The fiscal 2028/29 EPS is used as the "2029" EPS; scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [ACAD-RUN-2026-12-01]
- INFERENCE: No net cash is added to the value. Net debt (SEK 2 [RERUN-2026-12-08]
- INFERENCE: No exit P/E above 8.8 is used. The current P/E is 13.6, and the median of its own history is 8.8. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Which government is formed after the 2026 election and what it agrees on independent schools. How to find out: Government declaration and budget; Riksdag documents.
- Whether the AGM on 2026-12-02 approves the SEK 2.80 dividend (a shareholder proposes SEK 0). How to find out: AGM press release on 2026-12-02.
- The price the Swedish schools would fetch in a sale under a profit ban. How to find out: Not knowable in advance; the SEK 20 a share is the Phase 1 estimate.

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
- price_below, SEK 82

## Decision for the owner

Step 9 stopped: decision price SEK 82.00 against SEK 139.4 on 2026-12-04. Decide whether AcadeMedia is on the watchlist with a price trigger at SEK 82.00 and a rerun after the report on 2027-02-01.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, AcadeMedia, close 2026-12-04 (snapshot 2026-12-08)
- ACAD-RUN-2026-12-01 (other): AcadeMedia pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/ACAD/runs/2026-12-01/model_inputs.yaml
- ACAD-YE2526 (company_pdf): AcadeMedia Year-end report July 2025 - June 2026 <https://storage.mfn.se/69ce2060-38c2-42fc-970e-33cee36425c8/academedia-interim-report-2526-q4.pdf>
- ACAD-AGM2026 (press_release): Notice of Annual General Meeting of AcadeMedia AB (publ), 22 October 2026 <https://storage.mfn.se/0f91bb53-702d-4db8-9fde-1c12f70fb6dc/notice-of-annual-general-meeting-of-academedia-ab-publ.pdf>
- ACAD-Q1-2627 (company_pdf): AcadeMedia Interim report July 2026 - September 2026 (Q1 2026/27) <https://storage.mfn.se/c29b4f5a-93d7-4a6b-88a2-eae2ad6d1837/academedia-interim-report-2026-27-q1.pdf>
- WEB-AJC-SE-ELECTION-2026 (web): AP via AJC, Complete vote count in Swedish election shows a narrow majority for the left-leaning opposition <https://www.ajc.com/news/2026/09/complete-vote-count-in-swedish-election-shows-a-narrow-majority-for-the-left-leaning-opposition/>
- WEB-REALTID-S-PROFIT-BAN (web): Realtid, Socialdemokraterna går till val på att förbjuda vinster i skolan <https://www.realtid.se/samhalle/socialdemokraterna-gar-till-val-pa-att-forbjuda-vinster-i-skolan/>
- RERUN-2026-12-08 (other): AcadeMedia rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
