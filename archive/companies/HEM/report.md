# Hemnet (HEM)

Record `HEM-2026-12-01` (schema 0.5.0). Analysis date 2026-12-01, data cutoff 2026-12-01.
Price used: SEK 50.65 on 2026-11-30. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `da69e308e0`, workbook `companies/HEM/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 50.65 the price is about 13 times LTM EPS of SEK 3.81, after earnings fell; the price assumes the platform keeps much of its position (triage implied growth 0.0322). |
| 2 | conditional | Drivers are clear (paid listings times ARPL), but the outcome depends on whether agents and sellers keep listing on Hemnet as competitors gain listings, which is hard to judge from outside. |
| 3 | conditional | Brand awareness of 97% among sellers and twice the sessions of the nearest competitor, but the listing moat is weakening: paid listings fell 29.6% in Q3 2026. |
| 4 | conditional | A new board was elected in September 2026 and the buyback paused; management is candid about the pivot but the strategy is changing fast. |
| 5 | conditional | Net debt 717.5 MSEK (1.3 times LTM EBITDA) taken on for buybacks while revenue falls. |
| 6 | pass | Base case EPS about SEK 4.6 in 2029 on SEK 1.3bn net sales at a 42% margin. |
| 7 | conditional | Very high operating leverage: most costs are fixed, so listing volume moves profit far more than sales. |
| 8 | pass | Operating cash flow SEK 340.9m in Jan-Sep 2026; revenue recognition for 'Sell first, pay later' shifts timing. |
| 9 | stop (valuation) | Weighted value about SEK 57.6 and decision price SEK 40.5 after a 30% margin, against SEK 50.65. |
| 10 | pass | Red team complete (separate call, fresh context): The base case is a recovery presented as stabilisation. It needs net sales of 1300 against LTM 1268.5, yet that LTM figure still contains a Q4 2025 quarter of 348.1, while the latest quarter was 301.5 and falling 17.8%. Since then Hemnet has launched a free listing tier, folded the previous Plus features into Bas at no extra cost, and begun to index agency websites. Each step lowers the reason to pay for a basic listing, and no reported quarter yet shows the effect. Giving away the entry product suggests that full inventory no longer comes to Hemnet by default, which was the basis of its pricing. If paid volume shrinks and ARPL stalls together, the cost base offers little protection: the record uses an 80.0% incremental margin, and Jan-Sep 2026 operating profit fell 38.6% on a 21.9% sales decline. Net debt rose to 717.5 from 516.4 at year-end while SEK 413.6 million went to share repurchases, so the company enters this test with less room. The weighted value also leans on a bull case with sales above the FY2025 peak and an EBIT margin above any full-year level on the cited pages. |
| 12 | pass | The Q4 report on 2027-01-28 shows the first months of free listings and the new agent compensation model. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 2.09 | pe 12x | 22.36 |
| base | 45% | 4.63 | pe 15x | 60.58 |
| bull | 20% | 7.30 | pe 18x | 112.39 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 900 | 1300 | 1650 |
| EBIT margin, exit year (decimal) | 0.3000 | 0.4200 | 0.5000 |
| Net financial cost, exit year (millions) | 35 | 30 | 25 |
| Cumulative dividends per share to exit (per share) | 2 | 4 | 5.1000 |
| Shares, exit year (scenario-specific) (millions) | 89.4000 | not set | 87 |

## Valuation

- Weighted value: SEK 57.57
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 40.50 (rounded to 0.50)
- The price used (SEK 50.65) is above the decision price.
- Margin of safety rationale: One 30% margin on final value. The listing moat is under attack from agent-owned and other portals while the company has taken on debt, and the new strategy is untested.
  - uncertainty: High; paid listings fell 29.6% in Q3 2026.
  - irreversibility: Moderate; lost network position is hard to win back.
  - information asymmetry: Moderate; competitor listing shares are reported only by third parties.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 2.19 | x | Operating leverage: incremental margin 80.0% / current EBIT margin 36.6% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.90 | x | Operating leverage at the base exit-year margin: incremental margin 80.0% / 42.0% |
| gamma | net_sales | 2.52 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.97 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 2.02% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.90% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 2.52% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 2.37% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 58.25 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 57.57) |
| rho | required_return | -1.81% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.06 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 717.5m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -1.39% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Key facts and claims

- net_sales_ltm, Oct 2025-Sep 2026: 1268.50 SEK millions [HEM-Q3-2026 p1]
- operating_profit_ltm, Oct 2025-Sep 2026: 464 SEK millions [HEM-Q3-2026 p1]
- eps_ltm, Oct 2025-Sep 2026: 3.81 SEK units [HEM-Q3-2026 p1]
- paid_listings_growth_pct, Q3-2026: -29.60 units [HEM-Q3-2026 p1]
- arpl, Q3-2026: 8986 SEK units [HEM-Q3-2026 p1]
- net_debt, 2026-09-30: 717.50 SEK millions [HEM-Q3-2026 p17]
- shares_outstanding, 2026-09-30: 89436236 units [HEM-Q3-2026 p15]
- dividend_per_share, FY2025: 1.90 SEK units [HEM-YE2025 p1]
- FACT: The price is SEK 50.65 at the 2026-11-30 close. [BORSDATA-PRICE]
- FACT: Hemnet launched a free entry-level listing option on 20 October 2026, will index listings from agency websites, introduced a new agent compensation model on 1 November, and announced a restructuring with SEK 80-85m of annual savings. [HEM-Q3-2026 p2]
- FACT: A new board was elected on 2 September 2026 and the buyback was paused from 14 September. [HEM-Q3-2026 p1]
- FACT: Competing portals showed more listings than Hemnet, and Booli signed a partnership with a large agent chain in 2026. [WEB-REALTID-HEM, WEB-OLM-BOOLI]
- INFERENCE: Hemnet's pricing power over listings is weakening. [HEM-Q3-2026, WEB-REALTID-HEM]
- ASSUMPTION: Scenario sales, margins, multiples and dividends are Claude's estimates. [HEM-RUN-2026-12-01]

## Unknowns

- Share of Swedish listings on Hemnet versus competitors. How to find out: Third-party listing counts (Booli, Boneo, Hemnet) month by month.
- How the free listing option affects paid conversion. How to find out: Q4 2026 and Q1 2027 reports.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: The base case is a recovery presented as stabilisation. It needs net sales of 1300 against LTM 1268.5, yet that LTM figure still contains a Q4 2025 quarter of 348.1, while the latest quarter was 301.5 and falling 17.8%. Since then Hemnet has launched a free listing tier, folded the previous Plus features into Bas at no extra cost, and begun to index agency websites. Each step lowers the reason to pay for a basic listing, and no reported quarter yet shows the effect. Giving away the entry product suggests that full inventory no longer comes to Hemnet by default, which was the basis of its pricing. If paid volume shrinks and ARPL stalls together, the cost base offers little protection: the record uses an 80.0% incremental margin, and Jan-Sep 2026 operating profit fell 38.6% on a 21.9% sales decline. Net debt rose to 717.5 from 516.4 at year-end while SEK 413.6 million went to share repurchases, so the company enters this test with less room. The weighted value also leans on a bull case with sales above the FY2025 peak and an EBIT margin above any full-year level on the cited pages.

Challenges:

- INFERENCE: The base case exits at net sales of 1300, above LTM 1268.5. The LTM figure is flattered by Q4 2025 at 348.1; Q3 2026 was 301.5, down 17.8%, and Jan-Sep was down 21.9%. The rationale says paid listings 'stabilise at a lower level', but sales above LTM require growth from the current quarterly pace. That growth must come from ARPL or B2B, and 'Other services' revenue also fell in Q3, to 44.1 from 46.9. The base sales input should move down or be justified by an explicit paid listings times ARPL build, which the record does not show. [HEM-Q3-2026, HEM-YE2025 p15]
- FACT: The record leans on the 29.6% fall in paid listings as proof of a weakening moat but omits context that softens it. Published listings fell 13.0% in Q3. Page 2 says net sales and paid listings were partly affected by the deferred-payment option, where revenue is recognised only when the property changes hands. Point-in-time revenue rose to 102.1 from 5.7. The published decline also eased from 18.9% for Jan-Sep. Part of the headline drop is therefore timing, not lost share. This cuts against an overly harsh reading of Q3, and the record should show both listing measures. [HEM-Q3-2026 p1]
- INFERENCE: The bull case is too easy at a probability of 0.2. It needs sales of 1650, above the FY2025 figure of 1,526.8, and an EBIT margin of 0.5, when FY2025 operating margin was 44.1%. A margin near that level appears on the cited pages only as EBITDA margin (50.3% in FY2025). It also assumes an exit multiple of 18 and fewer shares (87.0) although repurchases are paused. New highs in sales and margin just over two years after introducing free listings is a stack of favourable outcomes, and its value of 112.39 lifts the weighted value materially. [HEM-Q3-2026, HEM-YE2025 p17]
- INFERENCE: The bear case is not fully bad. It describes agents leaving and pricing power eroding, yet applies a multiple of 12, close to the roughly 13 times LTM EPS at today's price. A platform that has lost its network position would probably not keep nearly the same multiple. The 0.3 margin on sales of 900 also looks generous beside the record's own 80.0% incremental margin: it appears to need most or all of the SEK 80-85m savings to be retained, with no extra agent compensation or marketing to defend share. Multiple and margin should both be tested lower. [HEM-Q3-2026, HEM-RUN-2026-12-01]
- INFERENCE: The record contradicts itself on pricing. One claim infers that pricing power over listings is weakening, while the base rationale says 'ARPL keeps rising'. Page 1 shows ARPL up 9.2% in Q3, slower than 11.3% for Jan-Sep. ARPL was redefined in Q1 2026 to count only paid listings, so it can rise while more listings generate no revenue. Page 2 adds that Bas now includes the previous Plus feature set at no extra cost, which may weaken the case for upgrading. The record omits both the redefinition and the Bas change. [HEM-Q3-2026 p2]
- UNKNOWN: The competitor evidence cannot be verified. The claim that rival portals show more listings and that Booli signed a large agent chain is tagged FACT, but neither web source has a saved document. Listing counts, dates, counting method and any exclusivity terms are all missing. This is the central question for the moat, the bear probability and the 'Agents' check. Until the pages are saved and read, the claim deserves lower confidence, and Hemnet's share of listings stays unknown, as the record's own unknowns list admits. [WEB-REALTID-HEM, WEB-OLM-BOOLI]
- INFERENCE: Dividend inputs look high. The year-end report describes the SEK 1.90 dividend as in line with policy and approximately one third of EPS, set when EPS was 5.49. LTM EPS is now 3.81. Base cumulative dividends of 4.0 over a horizon of just over two years imply payouts at or above the FY2025 level from lower earnings, while the board paused repurchases to preserve 'full financial flexibility during a transformative phase'. The base and bull dividend inputs should move down unless a higher payout ratio is argued. [HEM-YE2025, HEM-Q3-2026 p1]
- FACT: Some model details are unclear. Gate step6 dates base EPS to 2029, but the horizon is just over two years from 2026-12-01, so it is not clear whether the 15 multiple applies to trailing or forward earnings; the 13 times quoted for today's price is trailing. Base shares_m is null, so the share count behind base EPS is not visible, and with repurchases paused it should not sit below the 89,436,236 outstanding. Separately, the SEK 80-85m savings figure is cited to page 2 but appears on page 1. [HEM-Q3-2026, HEM-RUN-2026-12-01 p15]

- Weakest assumption: Base exit-year net sales of 1300: after a free tier is introduced, enough property owners still pay, at a rising ARPL, for revenue to end above the LTM level of 1268.5. No reported period includes the free tier, launched on 20 October, or the agent compensation model of 1 November. The current trend points the other way, with Q3 net sales down 17.8% and listing services revenue at 257.4 against 319.8. The only support is management's stated strategy and an input the record itself labels as Claude's estimate. Base carries the largest probability, and with an 80.0% incremental margin a sales shortfall also undermines the 0.42 margin, so one error hits both drivers. The base margin is better supported, through the announced savings, but only if sales arrive. How to test it: Build base sales from published listings, the paid share of published listings, and ARPL, plus other services. Then compare each element with the Q4 2026 and Q1 2027 reports. Check whether paid listings fall relative to published listings beyond what the deferred-payment option explains, whether ARPL still grows after the Bas change, and whether listing services revenue stops declining year on year.
- Scenario probabilities: should change (more bear). Base at 0.45 describes a recovery in sales and margin that no reported quarter yet supports, and bull at 0.2 needs sales and EBIT margin above any full-year level on the cited pages. Weight should move from bull, and to a lesser extent base, towards bear. There is a real counterweight: part of the paid listings decline is revenue timing, the fall in published listings eased in Q3, ARPL still grew, and the savings plan is concrete. That argues for a moderate shift, not an extreme one. If the base sales input is lowered to match a true stabilisation, less probability needs to move. The bear inputs should be reviewed at the same time, since the multiple of 12 softens that outcome.

What would end the thesis:

- Paid listings keep falling at a rate below the record's -25.0% contradiction level in the first full quarter after the free tier launch, while published listings are stable or rising. That would show free listings replacing paid ones, not a weak market or revenue timing. Where to see it: Paid and published listings in the key figures table of the Q1 2027 report, with an early reading in the Q4 report on 2027-01-28.
- ARPL declines year on year while paid listings are also still declining. The base case needs price to offset lower volume, so both falling together removes its revenue path. Where to see it: ARPL and paid listings on page 1 of the quarterly reports, checked for any further change in the ARPL definition.
- A large agent chain stops publishing on Hemnet or moves its listings exclusively to a competitor, so that Hemnet depends on indexing agency websites for that inventory. Where to see it: Announcements from agent chains, Booli or Boneo; monthly third-party listing counts; company comments on the share of agent-published listings.
- Administration and commission compensation rises as a share of net sales after the 1 November model, absorbing the SEK 80-85m savings so that operating margin fails to improve on the LTM level of 36.6%. Where to see it: Note 3 (other external expenses) and operating margin in the group key ratios of the 2027 quarterly reports.
- Net debt/EBITDA rises above 2x even though share repurchases are paused, showing that falling earnings and not capital returns are driving leverage. Where to see it: Group key ratios table in the quarterly reports (1.3 times at 2026-09-30).

## Monitoring (Step 12)

The Q4 report on 2027-01-28 is the first test of free listings and the new agent compensation model.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Listings | Published and paid listings stabilise in 2027 | Paid listings keep falling after free listings launch | open |
| Agents | More agent chains join partnerships such as 'Under the radar' | Large chains move exclusively to competitors | open |
| Restructuring | SEK 80-85m of savings show in costs | Costs stay flat | open |
| Debt | Net debt falls with the buyback paused | Net debt/EBITDA rises above 2x | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Paid listings growth | `company report (paid listings)` | >= -10 % | below -25 | quarter | open | Q3 2026 was -29.6%; Börsdata has no listings field. |

Triggers:

- report, 2027-01-28
- rerun, 2027-01-28
- news, no date given
- price_below, SEK 40.50

## Decision for the owner

Step 9 stopped: decision price SEK 40.5 against SEK 50.65 on 2026-11-30. Decide whether Hemnet goes on the watchlist with a price trigger at SEK 40.5 and a rerun after the Q4 report on 2027-01-28.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Hemnet, close 2026-11-30 (snapshot 2026-12-01)
- HEM-RUN-2026-12-01 (other): Hemnet pipeline full run v1 (Claude, session), 2026-12-01; inputs in companies/HEM/model_inputs.yaml
- HEM-YE2025 (company_pdf): Hemnet Group AB (publ) Quarterly report Q4 2025 (January-December 2025) <https://storage.mfn.se/829de8ce-642f-4286-b129-9697ed025da0/hemnet-quarterly-report-q4-2025-eng.pdf>
- HEM-Q3-2026 (company_pdf): Hemnet Group AB (publ) Quarterly report Q3 2026 <https://storage.mfn.se/756c70d9-d5ab-418d-b1be-c0392061788f/hemnet-quarterly-report-q3-2026-eng.pdf>
- WEB-REALTID-HEM (web): Realtid: Konkurrenterna visar fler annonser än Hemnet – trendbrott <https://www.realtid.se/fastigheter/konkurrenterna-visar-fler-annonser-an-hemnet-trendbrott/>
- WEB-OLM-BOOLI (web): Online Marketplaces: Swedish challenger Booli secures powerful partnership ahead of Hemnet showdown <https://www.onlinemarketplaces.com/articles/swedish-challenger-booli-secures-powerful-partnership-ahead-of-hemnet-showdown/>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
