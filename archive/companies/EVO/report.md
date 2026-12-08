# Evolution (EVO)

Record `EVO-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 898.80 on 2026-11-30. Report currency EUR, price currency SEK.
FX: EUR/SEK 11.3400 on 2026-09-30 (source EVO-FX-IMPLIED).
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/EVO/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 898.8 the price is about 15 times LTM EPS of EUR 5.39 at the implied rate, for a business with a 65.8% adjusted EBITDA margin; the triage implied growth is 0.028. |
| 2 | conditional | Economics are clear (commission on operators' live-casino revenue), but about half of revenue comes from markets without local regulation, whose future an outsider cannot assess. |
| 3 | pass | Market leader in live casino with 800+ operators, scale in studios and content (Hasbro, Ice Fishing), and very high returns. |
| 4 | conditional | Shareholder returns are large (EUR 1,127m of buybacks in Jan-Sep 2026, shares cancelled), but disclosure of revenue by regulated status and of Asia is limited. |
| 5 | conditional | Net cash and no debt, but regulatory exposure is high: Brazil studio closed in October 2026, and Asia (EUR 192.1m Q3 revenue) is largely unregulated. |
| 6 | pass | Base case EPS about EUR 7.9 in 2029 on EUR 2.25bn revenue at a 58% EBIT margin with 150m shares. |
| 7 | pass | Low operating leverage (about 1.2x); regulation and share count matter more than margin. |
| 8 | pass | Operating cash flow EUR 366.1m in Q3 2026 against profit 243.3m; capitalised development EUR 15.8m. |
| 9 | stop (valuation) | Weighted value about SEK 971 and decision price SEK 680 after a 30% margin, against SEK 898.8. |
| 10 | pass | Red team complete (separate call, fresh context): The core business is barely growing and is becoming less profitable, and the base case turns this into strong EPS growth through favourable inputs. Over January-September 2026 revenue rose 0.3%, Live revenue fell to EUR 1,315.2m from 1,334.0m, and the operating margin fell to 56.6% from 58.4% while headcount rose. Europe by player IP is below its level a year earlier. The base case still assumes about 3% yearly growth, a 58% EBIT margin, net financial income and a much lower share count. Its EPS also appears to rest on a tax rate below the 15.6% the company reports. Asia is the largest region by player IP, and the record itself says its legal status cannot be assessed. Brazil shows that a regulatory framework can be reversed by one political decision, so more regulation is not a one-way path to safety. The weighted value of about SEK 971 is only modestly above the SEK 898.8 price before any margin of safety. Correcting tax and margin alone would narrow or remove that gap. The bear case is not a true regulatory shock either: it keeps a 52% margin, continued share count reduction and most of today's revenue. |
| 12 | pass | The Q4 report on 2027-02-04 shows Brazil's impact and Europe and Asia growth. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 30% | 56.39 | pe 10x | 462.32 |
| base | 50% | 89.47 | pe 14x | 1027.01 |
| bull | 20% | 114.45 | pe 17x | 1595.27 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 1700 | 2250 | 2600 |
| EBIT margin, exit year (decimal) | 0.5200 | 0.5800 | 0.6000 |
| Net financial cost, exit year (millions) | 0.0000 | -10 | -10 |
| Cumulative dividends per share to exit (per share) | 0.0000 | 0.0000 | 0.0000 |
| Shares, exit year (scenario-specific) (millions) | 160 | not set | 140 |

## Valuation

- Weighted value: SEK 971.26
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 680 (rounded to 5)
- The price used (SEK 898.80) is above the decision price.
- Margin of safety rationale: One 30% margin on final value. Net cash and strong cash flow limit financial risk, but about half of revenue comes from markets without local regulation and Asian revenue is opaque.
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
| delta | ebit_margin | 1.72% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 971.44 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 971.26) |
| rho | required_return | -1.87% | % per 100 bp | % change in weighted value for +100 bp required return |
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
- FACT: The price is SEK 898.8 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: Brazil's regulatory framework was rolled back in October 2026 and Evolution's Brazilian studio is temporarily closed; Brazil is well below half of LatAm revenue by player IP. [EVO-Q3-2026 p2]
- FACT: In Q3 2026 all regions grew quarter on quarter for the first time since 2024; Europe grew 0.4% and Asia 0.8% quarter on quarter. [EVO-Q3-2026 p2]
- FACT: No dividend was paid in 2026; cash was returned through buybacks of EUR 1,127.1m in Jan-Sep 2026. [EVO-Q3-2026 p4]
- ASSUMPTION: Buybacks at the current pace reduce the share count to about 150m by 2029. [EVO-RUN-2026-12-01]
- ASSUMPTION: Scenario revenue, margins, multiples and share counts are Claude's estimates; EUR/SEK 11.34 is used for conversion. [EVO-RUN-2026-12-01, EVO-FX-IMPLIED]

## Unknowns

- Revenue by country and the legal status of the Asian revenue. How to find out: Not disclosed; ask investor relations and follow regulatory news.
- Year-end report 2025 (not found on MFN); Q4-2025 figures not extracted. How to find out: Company website.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The core business is barely growing and is becoming less profitable, and the base case turns this into strong EPS growth through favourable inputs. Over January-September 2026 revenue rose 0.3%, Live revenue fell to EUR 1,315.2m from 1,334.0m, and the operating margin fell to 56.6% from 58.4% while headcount rose. Europe by player IP is below its level a year earlier. The base case still assumes about 3% yearly growth, a 58% EBIT margin, net financial income and a much lower share count. Its EPS also appears to rest on a tax rate below the 15.6% the company reports. Asia is the largest region by player IP, and the record itself says its legal status cannot be assessed. Brazil shows that a regulatory framework can be reversed by one political decision, so more regulation is not a one-way path to safety. The weighted value of about SEK 971 is only modestly above the SEK 898.8 price before any margin of safety. Correcting tax and margin alone would narrow or remove that gap. The bear case is not a true regulatory shock either: it keeps a 52% margin, continued share count reduction and most of today's revenue.

Challenges:

- INFERENCE: Scenario EPS appears to use too low a tax rate. Page 4 gives an effective rate of 15.6 percent for the quarter (15.2 a year earlier) and cites Pillar II top-up tax. The stated sales, EBIT margin, financial items, share counts and EUR/SEK rate only reproduce the EPS outputs if tax is clearly below that level. The tax rate is not listed among the scenario inputs or key drivers, so a reader cannot see it. Using the reported rate would lower EPS and value in all three scenarios, and so the weighted value and decision price. [EVO-Q3-2026, EVO-RUN-2026-12-01 p4]
- FACT: The base rationale says margins stay near 2025-2026 levels, but the 58% EBIT margin is above the latest evidence. Page 4 reports an operating margin of 56.6 percent for January-September 2026, down from 58.4. Operating expenses rose to EUR 676.3m from 645.9m on almost flat revenue. The settlement and Galaxy Gaming costs explain only part of the decline. The sensitivities start from a 59.0% current margin, which is higher still. The base case therefore assumes a margin recovery without saying so, and the input should move down or be justified. [EVO-Q3-2026 p4]
- INFERENCE: The LTM EPS of EUR 5.39 behind the step 1 multiple of about 15 times is flattered. Page 1 shows EUR 51,667 thousand of other operating revenues in the LTM period and in full-year 2025, but none in January-September of either year, so it arose in Q4 2025. LTM adjusted EBITDA is below reported EBITDA, which suggests the company also treats the item as non-recurring. The record does not mention it and lists Q4-2025 figures as not extracted. On underlying earnings the starting multiple is higher than stated. [EVO-Q3-2026 p1]
- FACT: The growth claim is selective. It cites quarter-on-quarter growth of 0.4% in Europe and 0.8% in Asia but omits the trend on page 5. Europe by player IP was EUR 173.7m against 182.2m a year earlier, so it is shrinking rather than flat as the base rationale says. Asia at EUR 192.1m is below the 197.8m of January-March 2026. Group growth was 0.3% over nine months. In fairness, Q3 grew 3.7% year on year and North America, LatAm and Africa are growing well, but one quarter is thin support for about 3% a year to 2029. [EVO-Q3-2026 p5]
- INFERENCE: "Current pace" is a poor basis for 150m shares. Page 6 shows the EUR 1,127.1m was spent only from 19 May 2026, and page 4 shows EUR 823.9m of it fell in Q3, against operating cash flow of EUR 366.1m. That rate drew down cash and cannot continue from cash flow alone. Nine-month cash flow was also helped by collection of receivables. The programme is capped at EUR 2 billion, so later years need new decisions. A slower pace could still reach the target, but only if the share price stays low and no dividend returns. A rise towards the base value would itself make the target harder to reach. [EVO-Q3-2026, EVO-RUN-2026-12-01 p6]
- INFERENCE: The bear case is milder than its own rationale. It describes stricter enforcement in Asia or Europe, yet revenue of EUR 1,700m against LTM revenue of EUR 2,071m removes far less than a year of Asian revenue at the Q3 rate of EUR 192.1m. It also keeps a 52% margin and cuts shares to 160m, so EPS ends not far below today's. A severe enforcement event would probably also restrict repurchases. The multiple of 10 is a real penalty, but the operating inputs describe a setback, not the loss of a major region. [EVO-Q3-2026, EVO-RUN-2026-12-01 p5]
- FACT: The record frames regulatory risk almost entirely as unregulated-market risk. Page 4 discloses a EUR 5.6m settlement fee with the UK Gambling Commission, and page 6 says the legal situation in regulated markets is of particular interest. Neither is in the risk list. Brazil was also a rollback of a regulatory framework. A rising regulated share is therefore not a clean confirmation of the thesis. In the other direction, Brazil's direct revenue effect looks limited, since it is well below half of LatAm's EUR 49.0m by player IP. [EVO-Q3-2026 p4]
- UNKNOWN: The legal status and country mix of Asian revenue are not in the input. Step 5 says Asia is "largely unregulated", but page 5 gives only a group-wide regulated share of 49% and no split by region. The statement may be right, but the cited pages do not establish it, and the size of the exposure cannot be measured from this record. [EVO-Q3-2026 p5]

- Weakest assumption: Asian revenue, EUR 192.1m in Q3 2026 and the largest region by player IP, stays roughly flat through 2029 at group-level profitability, without material enforcement, blocking or loss of operators. The base case needs this revenue to persist while other regions supply the growth. The record lists revenue by country and the legal status of Asian revenue as unknown, and step 2 says an outsider cannot assess the future of unregulated markets. Page 5 shows that only EUR 19.1m of revenue comes from customers located in Asia, so most Asian play runs through operators based elsewhere. That leaves little visibility on who carries the licence risk. Asian revenue has also been uneven over the last five quarters. No cited page supports its durability. How to test it: Ask investor relations for Asian revenue by country, operator concentration and licence status. Compare Asia by player IP with Asia by customer location each quarter. Read the risk section of the 2025 Annual Report. Have the pipeline run a scenario in which a large part of Asian revenue is lost and repurchases stop.
- Scenario probabilities: should change (more bear). The base case needs growth above the 0.3% of the first nine months, a margin above the reported 56.6% and continued large repurchases, all together. That is closer to a favourable outcome than a central one, so 50% looks generous. The bull case relies partly on LatAm regulation opening markets just after Brazil's framework was rolled back, so 20% also looks full. Symmetric spreading does not address this: the record's own test moves the weighted value only from 971.26 to about 971.44. Evidence the other way is Q3 growth of 3.7% and a regulated share up from 46% to 49%, so the shift should be moderate. The tax and margin inputs should be corrected first, because probabilities should not be used to offset input errors.

What would end the thesis:

- Asian revenue by player IP falls clearly below the EUR 189.1m of Q3 2025 for two quarters in a row, or the company attributes a decline to enforcement, blocking or operator withdrawals. Where to see it: Interim reports, table of net revenues by players' IP addresses, and the CEO's comments; first the Q4 report on 2027-02-04.
- Group revenue falls year on year in both Q4 2026 and Q1 2027, showing that the Q3 2026 return to growth did not last and that other regions do not offset Europe and Brazil. Where to see it: Summary table on page 1 of the Q4 report on 2027-02-04 and of the following Q1 report.
- The reported operating margin for full-year 2026 and the first quarters of 2027 stays at or below the 56.6% of January-September 2026 without new one-off costs, so the 58% base margin has no support. Where to see it: Profitability section of the interim and year-end reports. Use operating margin, not only adjusted EBITDA margin, which excludes settlement and legal costs.
- A regulator in a major licensed market suspends, restricts or places conditions on an Evolution licence, or requires it to stop supplying operators active in unregulated markets. Where to see it: Company press releases, regulator announcements, and the risk and other operating expenses sections of the reports.
- Repurchases stop or slow sharply before the EUR 2 billion programme is completed, with no dividend in their place, or they are continued with new borrowing while operating cash flow declines. Where to see it: Sections on acquisitions of own shares and on cash, financing and financial position in the interim reports, and general meeting resolutions.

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
- price_below, SEK 680

## Decision for the owner

Step 9 stopped: decision price SEK 680 against SEK 898.8 on 2026-11-30. Decide whether Evolution goes on the watchlist with a price trigger at SEK 680 and a rerun after the Q4 report on 2027-02-04.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Evolution, close 2026-11-30 (snapshot 2026-12-01)
- EVO-RUN-2026-12-01 (other): Evolution pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/EVO/model_inputs.yaml
- EVO-FX-IMPLIED (borsdata_api): EUR/SEK implied by Börsdata's Q3 2026 SEK values against Evolution's EUR figures (correction EVO-C1); not a market rate
- EVO-Q3-2026 (company_pdf): Evolution AB (publ) Interim report January-September 2026 <https://storage.mfn.se/396d6c9e-e7ca-4ecd-928c-bfc2b7a5416b/evo-q3-2026-eng-2026-10-23-final.pdf>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
