# Zinzino (ZZ B)

Record `ZZ B-2026-11-26` (schema 0.5.0). Analysis date 2026-11-26, data cutoff 2026-11-25.
Price used: SEK 109.80 on 2026-11-24. Report currency SEK, price currency SEK.
Model: `src.models.scenario`, commit `efd2d22357`, workbook `companies/ZZ B/model.xlsx`.

## Gates

The run stopped at Step 9 (valuation).

| Step | Status | Reason |
| --- | --- | --- |
| 1 | pass | At SEK 109.8 the price implies after-tax operating profit shrinking from the Q1-Q3 2026 run rate (triage implied growth -0.0435); a 10% return needs 2029 EPS near SEK 11 at an 11x exit. |
| 2 | conditional | Results swing with distributor activity and acquired networks; understandable in outline, but network health is not visible from outside. |
| 3 | conditional | Test-based subscription model with a recurring base, but growth is bought by acquiring other direct-sales networks, several of them distressed. |
| 4 | conditional | Candid on Turkey, India and slowing growth; heavy use of share issues and distributor warrants dilutes owners. |
| 5 | conditional | No borrowings and SEK 1,019m cash, but SEK 640m other current liabilities, regulatory exposure of direct sales and reliance on a few distributor organisations. |
| 6 | pass | Base case EPS reaches about SEK 11 in 2029 on SEK 4.0bn net sales at a 14% EBIT margin. |
| 7 | pass | A 1% sales change moves base EPS about 1.8%; the probability mix matters more than any single driver. |
| 8 | conditional | Operating cash flow exceeds profit, but acquisitions paid in new shares bypass the cash-flow statement and goodwill plus intangibles rose to SEK 616m. |
| 9 | stop (valuation) | Weighted value about SEK 108 and decision price SEK 76 after a 30% margin, against SEK 109.8. |
| 10 | pass | Red team complete (separate call, fresh context): Zinzino may be at a margin and growth peak that it did not fully earn. Management says the Q3 2026 gross margin gain came primarily from cheaper raw materials as the US dollar weakened, plus sales mix and normalised distributor remuneration. None of these is shown to be durable. Growth leans on acquired direct-sales networks paid for largely in new shares, and at least one came out of Chapter 11. The record puts October 2026 growth at 1%, with North America up 46% and the Nordics, East Europe, South and West Europe and the Baltics all falling. If those regions keep shrinking, the company must keep adding networks just to stand still, and a lower share price makes each share-paid deal more dilutive. From February 2027 It Works! enters the comparison base and that support for reported growth fades. The base scenario still assumes SEK 4,000m of net sales at a 14% EBIT margin, above the 12.3% operating margin reported for FY2025, a year of 51% growth. Slower sales, a currency reversal and higher distributor pay to stop departures could arrive together. The record treats them mostly as separate risks, yet they share one cause: weakening distributor activity. |
| 12 | pass | The Q4 report on 2027-02-25 and the monthly sales reports test organic growth after the It Works! anniversary. |

## Scenarios

| Scenario | Probability | EPS (SEK) | Exit | Value per share, PV (SEK) |
| --- | --- | --- | --- | --- |
| bear | 35% | 5.64 | pe 9x | 47.94 |
| base | 45% | 10.98 | pe 11x | 109.75 |
| bull | 20% | 17.13 | pe 14x | 209.93 |

Scenario inputs:

| Driver | bear | base | bull |
| --- | --- | --- | --- |
| Net sales, exit year (millions) | 3000 | 4000 | 5300 |
| EBIT margin, exit year (decimal) | 0.1000 | 0.1400 | 0.1650 |
| Net financial cost, exit year (millions) | 0.0000 | -10 | -15 |
| Cumulative dividends per share to exit (per share) | 7 | 12 | 15 |
| Shares, exit year (scenario-specific) (millions) | 41.5000 | not set | not set |

## Valuation

- Weighted value: SEK 108.15
- Required return: 10.0%
- Margin of safety: 30%
- Decision price: SEK 76 (rounded to 1)
- The price used (SEK 109.80) is above the decision price.
- Margin of safety rationale: One 30% margin on final value. Net cash limits ruin risk, but revenue depends on distributor networks that can leave or shrink quickly (Turkey 2025), growth is partly bought with new shares, and insiders who control most votes know far more about network health than outsiders.
  - uncertainty: Organic growth turned flat in October 2026 and acquired networks make the trend hard to read.
  - irreversibility: Low; no borrowings, though cash is partly owed to distributors and suppliers.
  - information asymmetry: High; the Saele family and Peter Sörensen control most votes and see network data daily.

## Sensitivities

| Metric | Driver | Value | Unit | Definition |
| --- | --- | --- | --- | --- |
| delta | net_sales | 1.55 | x | Operating leverage: incremental margin 25.0% / current EBIT margin 16.1% (% change in EBIT per 1% change in sales) |
| delta | net_sales | 1.79 | x | Operating leverage at the base exit-year margin: incremental margin 25.0% / 14.0% |
| gamma | net_sales | 1.65 | x | Operating leverage at -10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| gamma | net_sales | 1.48 | x | Operating leverage at +10% sales from the current EBIT margin: incremental margin / EBIT margin after the sales change |
| delta | net_sales | 1.75% | % per step | % change in base EPS for +1% sales in every scenario, EBIT at the incremental margin |
| delta | net_sales | 1.60% | % per step | % change in weighted value for +1% sales in every scenario, EBIT at the incremental margin |
| delta | ebit_margin | 7.02% | % per step | % change in base EPS for +1 pt EBIT margin in every scenario |
| delta | ebit_margin | 6.40% | % per step | % change in weighted value for +1 pt EBIT margin in every scenario |
| vega | scenario_probabilities | 110.07 | SEK | Weighted value with 10% probability moved from the middle scenario(s) to the tails, half each (base 108.15) |
| rho | required_return | -1.79% | % per 100 bp | % change in weighted value for +100 bp required return |
| rho | interest_rate | -0.00 | SEK EPS per 100 bp | Financing rho: EPS change for +100 bp on floating-rate debt = -(net debt 0m x floating share 100% x 1% x (1 - tax) / shares) |
| rho | interest_rate | -0.00% | % of base EPS per 100 bp | Financing rho as % of base EPS |
| theta | time | not set | % per year | Stated input, not computed: % change in weighted value per year the thesis takes longer to play out (exit one year later, same exit values) |

## Macro and binary flags

- Direct-sales regulation (earnings claims, pyramid rules) in the US and EU (regulatory): Not forced into the scenarios; a severe ruling would sit below the bear case. Monitored qualitatively.

## Key facts and claims

- net_sales, FY2025: 3172194 SEK thousands [ZZ-Q3-2026 p21]
- net_sales, Q1-Q3 2026: 2637288 SEK thousands [ZZ-Q3-2026 p21]
- operating_profit, Q1-Q3 2026: 424189 SEK thousands [ZZ-Q3-2026 p21]
- operating_profit, FY2025: 409586 SEK thousands [ZZ-Q3-2026 p21]
- eps_basic, Q1-Q3 2026: 8.62 SEK units [ZZ-Q3-2026 p21]
- eps_basic, Q4-2025: 3.41 SEK units [ZZ-YE2025 p35]
- gross_margin_pct, Q1-Q3 2026: 37.40 units [ZZ-Q3-2026 p5]
- cash_and_bank, 2026-09-30: 1019054 SEK thousands [ZZ-Q3-2026 p22]
- other_current_liabilities, 2026-09-30: 640106 SEK thousands [ZZ-Q3-2026 p22]
- goodwill, 2026-09-30: 370038 SEK thousands [ZZ-Q3-2026 p22]
- other_intangible_assets, 2026-09-30: 246256 SEK thousands [ZZ-Q3-2026 p22]
- shares_outstanding, 2026-09-30: 39399346 units [ZZ-Q3-2026 p18]
- warrant_shares_if_exercised, 2026-09-30: 2707571 units [ZZ-Q3-2026 p19]
- new_share_issues_equity, Q1-Q3 2026: 381940 SEK thousands [ZZ-Q3-2026 p23]
- dividends_paid, Q1-Q3 2026: 233317 SEK thousands [ZZ-Q3-2026 p23]
- dividend_per_share, FY2025: 6 SEK units [ZZ-YE2025 p3]
- operating_cash_flow, Q1-Q3 2026: 447 SEK millions [ZZ-Q3-2026 p5]
- itworks_issue_shares, 2026: 1843840 units [ZZ-Q3-2026 p16]
- itworks_issue_price, 2026: 145.62 SEK units [ZZ-Q3-2026 p16]
- group_revenue_october, 2026-10: 328.70 SEK millions [ZZ-OCT2026]
- north_america_revenue_october, 2026-10: 72.20 SEK millions [ZZ-OCT2026]
- FACT: The price is SEK 109.8 at the 2026-11-24 close, down from SEK 136.1 at the end of October 2026. [BORSDATA-PRICE]
- FACT: October 2026 group revenue rose 1% to SEK 328.7m; North America rose 46% while the Nordics fell 20%, East Europe 24%, South and West Europe 13% and the Baltics 33%. [ZZ-OCT2026]
- FACT: The 2026-2028 goal is average sales growth of at least 20% with an EBITDA margin above 11%, and a dividend of at least 50% of net earnings. [ZZ-Q3-2026 p5]
- FACT: It Works! was combined into Zinzino on 2026-01-26 for USD 30m in new B shares, with more than USD 60m of added 2026 revenue expected. [ZZ-YE2025, WEB-NUTRAING-ITWORKS p9]
- FACT: Zurvita's assets were bought after its Chapter 11 process, with Zinzino as debtor-in-possession lender. [ZZ-YE2025 p36]
- FACT: Turkey revenue fell after a major distributor organisation left in 2025. [ZZ-Q3-2026 p8]
- FACT: The gross margin gain in 2026 came partly from lower raw-material costs as the US dollar weakened. [ZZ-Q3-2026 p10]
- FACT: The Saele family and Peter Sörensen together control most of the votes through A shares. [WEB-INDERES-OWNERS]
- FACT: Several US direct-sales companies reported falling revenue in 2025 as distributor participation shrank. [WEB-DSN-2025]
- INFERENCE: Much of 2026 growth is acquired; organic growth in Zinzino's own networks is close to zero or negative from October 2026. [ZZ-OCT2026, ZZ-Q3-2026]
- INFERENCE: Once It Works! laps its first anniversary in February 2027, reported group growth will slow sharply. [ZZ-OCT2026, ZZ-YE2025]
- INFERENCE: Part of the SEK 1,019m cash is matched by SEK 640m of other current liabilities, such as distributor commissions and earn-outs. [ZZ-Q3-2026 p22]
- ASSUMPTION: Scenario sales, margins, multiples, share counts and dividends are Claude's estimates. [ZZ-RUN-2026-11-26]

## Unknowns

- Organic growth excluding acquisitions; the company does not report it. How to find out: Ask investor relations for revenue from acquired networks in 2026, or rebuild it from the monthly regional sales reports.
- What the SEK 640m of other current liabilities contains (commissions, earn-outs, customer prepayments). How to find out: Annual report 2025 notes on other liabilities and contingent considerations.
- Active distributors and subscription customers over time. How to find out: Annual report and capital-markets presentations; ask investor relations.
- Regulatory or legal proceedings involving the acquired US networks. How to find out: Search US court and FTC records for It Works!, Zurvita, Truvision and Valentus.

## Red team (Step 10)

Run on 2026-12-07 as a separate call with no shared context (model `claude-opus-5-5`, backend cli, prompt `red-team-v1`). It changes no number in this record.

Strongest case against: Zinzino may be at a margin and growth peak that it did not fully earn. Management says the Q3 2026 gross margin gain came primarily from cheaper raw materials as the US dollar weakened, plus sales mix and normalised distributor remuneration. None of these is shown to be durable. Growth leans on acquired direct-sales networks paid for largely in new shares, and at least one came out of Chapter 11. The record puts October 2026 growth at 1%, with North America up 46% and the Nordics, East Europe, South and West Europe and the Baltics all falling. If those regions keep shrinking, the company must keep adding networks just to stand still, and a lower share price makes each share-paid deal more dilutive. From February 2027 It Works! enters the comparison base and that support for reported growth fades. The base scenario still assumes SEK 4,000m of net sales at a 14% EBIT margin, above the 12.3% operating margin reported for FY2025, a year of 51% growth. Slower sales, a currency reversal and higher distributor pay to stop departures could arrive together. The record treats them mostly as separate risks, yet they share one cause: weakening distributor activity.

Challenges:

- FACT: The bull case is easier than its rationale says. The rationale is that the company 'keeps the Q1-Q3 2026 margin', but the input is 0.165 on net sales while the record's own current EBIT margin is 16.1%. So the bull case needs margin expansion on top of 20% average growth and a 14x multiple. It also cites acquisitions, yet shares_m is null for bull and base alike, while the bear case has an explicit 41.5m. Growth through share-paid deals should carry a higher share count than the base case. The rationale also leans on organic growth in Asia, for which the record contains no revenue fact. [ZZ-RUN-2026-11-26]
- FACT: The record softens the source on gross margin. It says the 2026 gain came 'partly' from lower raw-material costs as the dollar weakened. The page says the Q3 improvement was 'primarily attributable' to this, combined with geographical sales mix and 'normalised levels of distributor remuneration'. The record leaves out the remuneration effect, which matters because distributor pay may have to rise if networks weaken. The page also explains only Q3 2026, while the claim extends it to the whole year. [ZZ-Q3-2026 p10]
- FACT: The unknowns list says the company does not report organic growth, but the year-end report gives a partial route to it. Note 5 states that Zurvita contributed SEK 247,497 thousand of 2025 sales and a result of approximately SEK 16,900 thousand. The record cites this page only for the Chapter 11 history. The figures show that acquired sales were material and earned far less per krona than the 14% EBIT margin in the base case, even allowing for the result possibly being after tax. Similar notes for the other deals should be collected before organic growth is treated as unknowable. [ZZ-YE2025 p36]
- INFERENCE: The record repeats the expectation of more than USD 60m of added 2026 revenue from It Works! without testing it. Q3 2026 revenue for all of North America was SEK 198.5m against 126.2m, and that increase also includes Sanki, other acquired businesses and claimed organic growth. It looks small next to the It Works! expectation alone. Some It Works! revenue falls in Europe, but European regions were weak too. Either the acquired network is running below plan or the older business is shrinking more than reported growth shows. The pipeline should convert and compare the figures. [ZZ-Q3-2026, ZZ-YE2025 p8]
- INFERENCE: The case for organic decline rests heavily on one month, and no text from the October report was supplied, so its regional figures cannot be checked here. The Q3 page is more mixed than the record suggests: South and West Europe grew 7% with positive trends in France and Spain, and the existing North American business is said to show organic growth. The same page does support weakness in Eastern Europe, down 14% across all its countries. The October comparison is also against a quarter that grew 45%. The claim of near-zero or negative organic growth is plausible but stated too firmly. [ZZ-Q3-2026, ZZ-OCT2026, ZZ-YE2025 p8]
- INFERENCE: The treatment of cash is incomplete in both directions. The record sets SEK 640m of other current liabilities against SEK 1,019m of cash but omits SEK 289,824 thousand of accrued costs and deferred revenues and SEK 120,321 thousand of accounts payable. Total current liabilities of SEK 1,120,429 thousand exceed cash. On the other side, the scenarios value the company on an earnings multiple plus dividends, with no visible separate credit for surplus cash, although there are no borrowings and equity is SEK 1,218,329 thousand. How much cash is truly free is unresolved and could move value either way. [ZZ-Q3-2026 p22]
- FACT: The warrant risk is overstated and the share-issue risk understated. The record lists 2.7m outstanding warrants as dilution without exercise prices. The page shows that the three larger and later programmes are struck at SEK 271.60 and SEK 207.2, far above the SEK 109.8 price; only the SEK 56 programmes expiring in May 2027 are in the money. The real dilution is from share-settled deals: SEK 381,940 thousand of new equity in Q1-Q3 2026, with further earn-outs payable in shares. At a lower share price, earn-outs fixed in money would need more shares. [ZZ-Q3-2026 p19]
- FACT: The step 7 gate says the probability mix matters more than any single driver, but the record's own sensitivities do not show this. Moving 10% of probability from the base case to the tails shifts weighted value only from 108.15 to about 110.07, while one point of EBIT margin moves it by about 6.4%. That test splits the shift evenly, so it hides the effect of a one-sided move. Separately, the gates describe base EPS as a 2029 figure, while the horizon is about 2.1 years from November 2026. If the multiple is applied to earnings not yet reported at exit, the record should say so and justify 11x on that basis. [ZZ-RUN-2026-11-26]

- Weakest assumption: The base case assumes a 14% EBIT margin on SEK 4,000m of net sales in the exit year, after the currency tailwind fades and It Works! has entered the comparison base. The base case carries the largest probability, and one margin point moves weighted value by about 6.4%. Support comes from a short, favourable period: the reported operating margin was 10.6% in Q1-Q3 2025 and 12.3% in FY2025, against 15.2% in Q1-Q3 2026. Those figures are on total revenue, so they are somewhat higher on net sales, but the gap to the recent level remains. Management credits the Q3 gross margin gain primarily to a weaker dollar. Its own 2026-2028 goal is only an EBITDA margin above 11%. The record does not split the gain into currency, mix, distributor pay and scale, so the lasting part is unknown. How to test it: Split the gross margin change from 33.5% in FY2025 to 37.4% in Q1-Q3 2026 into currency, mix, distributor remuneration and scale, using annual report notes and questions to investor relations. Then compare Q4 2026 and the first quarters of 2027 with the base margin on one consistent revenue definition, and check whether staff and external costs flex when sales growth slows.
- Scenario probabilities: should change (more bear). The bull weight looks generous. It needs at least 20% average growth, a margin above the current 16.1%, a 14x multiple and no visible extra dilution, all at once, when the latest month showed 1% growth and several regions falling. The bear case is poor but not extreme: its 10% EBIT margin is close to the 10.6% reported for Q1-Q3 2025, when sales were growing 54%, so a real contraction could go lower. A severe regulatory ruling is also left outside the scenarios. Some weight should move from bull toward bear. The counter-evidence is real and argues for a modest shift: October is a single month against a strong comparison, base EPS already sits below recent earnings power, there are no borrowings, and surplus cash gets no separate credit.

What would end the thesis:

- Group revenue falls year on year for several consecutive months after It Works! enters the comparison base in February 2027, with North America also declining. Where to see it: Monthly preliminary sales reports from February 2027 onward, group and North America lines.
- Quarterly EBIT margin drops below the record's 12% contradiction level without a one-off cause that management can quantify. Where to see it: Income statement in the Q4 report on 2027-02-25 and later interim reports, using one consistent revenue definition.
- Gross margin returns toward the FY2025 level of 33.5%, showing that the 2026 gain was mainly currency and temporary distributor pay effects. Where to see it: Key figures table and the results commentary on gross profit in each interim report.
- Another major distributor organisation leaves, as in Turkey in 2025, and revenue in a large region such as Central Europe or the Nordics falls sharply afterwards. Where to see it: Regional commentary in interim reports and the regional table in the monthly sales reports.
- The share count keeps rising through share-paid acquisitions and earn-outs while group sales stay flat or fall, so that earnings per share decline. Where to see it: Share capital section, statement of changes in equity and earnings per share in interim reports.
- Goodwill or acquired intangibles are written down, or a regulator or court acts against the sales practices of Zinzino or an acquired network. Where to see it: Impairment and acquisition notes in the annual report, company press releases, and US court and FTC records.

Numbers in this review that were not found in its input, to be checked by hand: 207.2.

## Monitoring (Step 12)

The monthly sales reports are the fastest test. The Q4 report on 2027-02-25 shows whether the October slowdown was a one-off. From February 2027 It Works! is in the comparison base, so reported growth then reflects organic trends.

| Check | Confirms | Contradicts | Status |
| --- | --- | --- | --- |
| Organic growth | Monthly sales outside North America grow again in early 2027 | Nordic, Baltic and East European sales keep falling | open |
| North America after the anniversary | Sales stay above the 2026 level after February 2027 | Sales fall once It Works! is in the comparison base | open |
| Gross margin | Stays near 37% as the dollar moves | Falls back toward the 2025 level of 33.5% | open |
| Dilution | Share count grows less than 2% a year | More share-paid acquisitions or warrant issues | open |
| Distributor organisations | No major organisation leaves | A large organisation leaves, as in Turkey | open |
| Cash | Operating cash flow stays above net profit | Cash falls while other current liabilities rise | open |
| Regulation | No action against direct-sales practices in key markets | Regulator or court action involving Zinzino or an acquired network | open |

Numeric checks:

| Metric | Field | Rule | Contradicts | Period | Status | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EBIT margin | `operating_income / revenues` | >= 14 % | below 12 | quarter | open | Base case 14% EBIT margin on net sales; Börsdata revenues include other revenue, so compare like with like. |

Triggers:

- report, 2027-02-25
- rerun, 2027-02-25
- news, no date given
- price_below, SEK 76

## Decision for the owner

Step 9 stopped: decision price SEK 76 against SEK 109.8 on 2026-11-24. Decide whether Zinzino goes on the watchlist with a price trigger at SEK 76 and a rerun after the Q4 report on 2027-02-25.

Recorded decision (2026-11-26): The owner answered yes on 2026-11-26: on the watchlist with a price trigger at the decision price and a rerun after the next report.

## Sources

- BORSDATA-PRICE (borsdata_api): Börsdata daily price, Zinzino B, close 2026-11-24 (snapshot 2026-11-25)
- ZZ-RUN-2026-11-26 (other): Zinzino pipeline full run v1 (Claude, session), 2026-11-26; scenario inputs in companies/ZZ B/model_inputs.yaml
- ZZ-YE2025 (company_pdf): Zinzino AB (publ) Year-End Report 2025 <https://mb.cision.com/Main/10976/4312176/3950640.pdf>
- ZZ-Q3-2026 (company_pdf): Zinzino AB (publ) Interim Report Q3 2026 <https://mb.cision.com/Main/10976/4425294/4375284.pdf>
- ZZ-OCT2026 (press_release): Zinzino AB (publ): Preliminary sales report October 2026 (2026-11-04), MFN page saved as HTML <https://mfn.se/cis/a/zinzino/zinzino-ab-publ-preliminary-sales-report-october-2026-5c352f49>
- WEB-NUTRAING-ITWORKS (web): NutraIngredients: Zinzino bolsters US presence with $30M It Works! merger (2026-02-11) <https://www.nutraingredients.com/Article/2026/02/11/zinzino-bolsters-us-presence-with-30m-it-works-merger>
- WEB-INDERES-OWNERS (web): Inderes, Zinzino ownership table (undated snapshot) <https://www.inderes.fi/en/companies/Zinzino/ownership>
- WEB-DSN-2025 (web): Direct Selling News: Pivots, pressures and the path ahead (2025-09-16) <https://www.directsellingnews.com/2025/09/16/pivots-pressures-and-the-path-ahead/>

---
Generated from record.json by `src.analysis.report`. Do not edit by hand.
