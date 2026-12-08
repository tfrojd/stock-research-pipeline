# Evolution (EVO)

Record `EVO-2026-12-08` (schema 0.7.0). Analysis date 2026-12-08, data cutoff 2026-12-08.
Price used: SEK 877.60 on 2026-12-04. Report currency EUR, price currency SEK.
FX: EUR/SEK 11.3400 on 2026-09-30 (source EVO-FX-IMPLIED).
Model: `src.models.scenario`, commit `366c29760b`, workbook `companies/EVO/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 898.8 the price is about 15 times LTM EPS of EUR 5.39 at the implied rate, for a business with a 65.8% adjusted EBITDA margin; the triage implied growth is 0.028. (Written 2026-12-01, at SEK 898.8 and a 10% required return.) |
| 2 | conditional | Economics are clear (commission on operators' live-casino revenue), but about half of revenue comes from markets without local regulation, whose future an outsider cannot assess. |
| 3 | pass | Market leader in live casino with 800+ operators, scale in studios and content (Hasbro, Ice Fishing), and very high returns. |
| 4 | conditional | Shareholder returns are large (EUR 1,127m of buybacks in Jan-Sep 2026, shares cancelled), but disclosure of revenue by regulated status and of Asia is limited. |
| 5 | conditional | Net cash and no debt, but regulatory exposure is high: Brazil studio closed in October 2026, and Asia (EUR 192.1m Q3 revenue) is largely unregulated. |
| 6 | pass | Base case EPS about EUR 7.9 in 2029 on EUR 2.25bn revenue at a 58% EBIT margin with 150m shares. |
| 7 | pass | Low operating leverage (about 1.2x); regulation and share count matter more than margin. |
| 8 | pass | Operating cash flow EUR 366.1m in Q3 2026 against profit 243.3m; capitalised development EUR 15.8m. |
| 9 | stop (valuation) | Weighted value about SEK 1,005.7 and decision price SEK 855.0 after a 15% margin, against SEK 877.6. |
| 10 | not_run | Not repeated for this valuation. The red team reviewed the 2026-12-01 analysis, with the same growth, margins and probabilities. Its case against: The core business is barely growing and is becoming less profitable, and the base case turns this into strong EPS growth through favourable inputs. Over January-September 2026 revenue rose 0.3%, Live revenue fell to EUR 1,315.2m from 1,334.0m, and the operating margin fell to 56.6% from 58.4% while headcount rose. Europe by player IP is below its level a year earlier. The base case still assumes about 3% yearly growth, a 58% EBIT margin, net financial income and a much lower share count. Its EPS also appears to rest on a tax rate below the 15.6% the company reports. Asia is the largest region by player IP, and the record itself says its legal status cannot be assessed. Brazil shows that a regulatory framework can be reversed by one political decision, so more regulation is not a one-way path to safety. The weighted value of about SEK 971 is only modestly above the SEK 898.8 price before any margin of safety. Correcting tax and margin alone would narrow or remove that gap. The bear case is not a true regulatory shock either: it keeps a 52% margin, continued share count reduction and most of today's revenue. |
| 12 | pass | The Q4 report on 2027-02-04 shows Brazil's impact and Europe and Asia growth. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 56.39 | pe 10x | 499.97 |
| base | 50% | 89.47 | pe 14x | 1110.65 |
| bull | 20% | 114.45 | pe 14.8x (capped, was 17x) | 1501.93 |

Exit multiples are capped at 14.8x, the lower of the current P/E and the median of the company's own history. The cap applied to: bull.

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 1700 | 2250 | 2600 |
| EBIT margin, exit year (decimal) | 0.5200 | 0.5800 | 0.6000 |
| Net financial cost, exit year (millions) | 0.0000 | -10 | -10 |
| Cumulative dividends per share to exit (per share) | 0.0000 | 0.0000 | 0.0000 |
| Shares, exit year (scenario-specific) (millions) | 160 | not set | 140 |

## Valuation

- Weighted value: SEK 1005.70
- Required return: 6.0%
- Margin of safety: 15%
- Decision price: SEK 855 (rounded to 5)
- The price used (SEK 877.60) is above the decision price.
- Margin of safety rationale: Flat 15%, the default the owner set on 2026-12-07. The run of 2026-12-01 used 30%.
  - uncertainty: Moderate; revenue was flat in 2025-2026.
  - irreversibility: Moderate; regulatory closures remove revenue at once.
  - information asymmetry: High; revenue by country and operator is not disclosed.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.19 | x | Operating leverage: incremental margin 70.0% / current EBIT margin 59.0% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.21 | x | Operating leverage at the base exit-year margin: incremental margin 70.0% / 58.0% |
| gamma | net_sales | 1.21 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.17 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.20% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.21% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 1.71% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 1.73% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 994.73 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 1005.70) |
| rho | required_return | -1.92% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | EUR EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Gaming regulation, including enforcement against unregulated markets (Asia, Europe) and closures (Brazil) (regulatory): Covered by the bear case and qualitative checks; not forced into the base case.

## Key facts and claims

- net_revenues_ltm, Oct 2025-Sep 2026: 2071159 EUR thousands [EVO-Q3-2026 p1]
- eps_basic_ltm, Oct 2025-Sep 2026: 5.39 EUR units [EVO-Q3-2026 p1]
- adjusted_ebitda_margin_pct, Q3-2026: 65.80 units [EVO-Q3-2026 p1]
- share_regulated_markets_pct, Q3-2026: 49 units [EVO-Q3-2026 p5]
- revenue_asia, Q3-2026: 192.10 EUR millions [EVO-Q3-2026 p5]
- revenue_europe, Q3-2026: 173.70 EUR millions [EVO-Q3-2026 p5]
- buybacks, Jan-Sep 2026: 1127.10 EUR millions [EVO-Q3-2026 p4]
- shares_after_cancellation, 2026-09: 183058121 units [EVO-Q3-2026 p6]
- cash, 2026-09-30: 656.40 EUR millions [EVO-Q3-2026 p4]
- operating_cash_flow, Q3-2026: 366.10 EUR millions [EVO-Q3-2026 p4]
- FACT: The price is SEK 877.6 at the 2026-12-04 close. [BORSDATA-PRICE]
- FACT: Brazil's regulatory framework was rolled back in October 2026 and Evolution's Brazilian studio is temporarily closed; Brazil is well below half of LatAm revenue by player IP. [EVO-Q3-2026 p2]
- FACT: In Q3 2026 all regions grew quarter on quarter for the first time since 2024; Europe grew 0.4% and Asia 0.8% quarter on quarter. [EVO-Q3-2026 p2]
- FACT: No dividend was paid in 2026; cash was returned through buybacks of EUR 1,127.1m in Jan-Sep 2026. [EVO-Q3-2026 p4]
- ASSUMPTION: Buybacks at the current pace reduce the share count to about 150m by 2029. [EVO-RUN-2026-12-01]
- ASSUMPTION: Scenario revenue, margins, multiples and share counts are Claude's estimates; EUR/SEK 11.34 is used for conversion. [EVO-RUN-2026-12-01, EVO-FX-IMPLIED]
- INFERENCE: No net cash is added to the value. The scenarios already spend cash flow and cash on buybacks (shares fall from 183m to 140-160m). [RERUN-2026-12-08]
- INFERENCE: No exit P/E above 14.8 is used. The current P/E is 14.8, and the median of its own history is 18.2. [BORSDATA-PRICE]
- ASSUMPTION: Scenario sales, margins, dividends and probabilities are those of the 2026-12-01 run, and so are multiples below the cap. [RERUN-2026-12-08]

## Unknowns

- Revenue by country and the legal status of the Asian revenue. How to find out: Not disclosed; ask investor relations and follow regulatory news.
- Year-end report 2025 (not found on MFN); Q4-2025 figures not extracted. How to find out: Company website.

## Monitoring (Step 12)

The Q4 report on 2027-02-04 shows the Brazil impact and whether the Q3 return to growth lasted.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Growth | Year-on-year revenue growth above 3% in Q4 and Q1 | Revenue falls with Brazil and flat Europe and Asia | open |
| Regulated share | Share of regulated markets keeps rising | Enforcement against unregulated markets in Asia or Europe | open |
| Buybacks | Buybacks continue and shares are cancelled | Buybacks stop without a dividend | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Adjusted EBITDA margin | `company report (adjusted EBITDA margin)` | >= 64 % | below 60 | quarter | open | Q3 2026 was 65.8%; Börsdata has no adjusted EBITDA field. |

Triggers:

- report, 2027-02-04
- rerun, 2027-02-04
- news, no date given
- price_below, SEK 855

## Decision for the owner

Step 9 stopped: decision price SEK 855.0 against SEK 877.6 on 2026-12-04. Decide whether Evolution is on the watchlist with a price trigger at SEK 855.0 and a rerun after the report on 2027-02-04.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Evolution, close 2026-12-04 (snapshot 2026-12-08)
- EVO-RUN-2026-12-01 (other): Evolution pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/EVO/model_inputs.yaml
- EVO-FX-IMPLIED (borsdata_api): EUR/SEK implied by Börsdata's Q3 2026 SEK values against Evolution's EUR figures (correction EVO-C1); not a market rate
- EVO-Q3-2026 (company_pdf): Evolution AB (publ) Interim report January-September 2026 <https://storage.mfn.se/396d6c9e-e7ca-4ecd-928c-bfc2b7a5416b/evo-q3-2026-eng-2026-10-23-final.pdf>
- RERUN-2026-12-08 (other): Evolution rerun with new valuation defaults, 2026-12-08 (config/valuation.yaml, src/models/rerun.py)

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
