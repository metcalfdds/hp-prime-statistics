# The Classic 12C solver and Beyond the 12C: technical review (T-016)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Reviewed: `CLASSIC_12C_UI_MOCKUP.md` (commit eaba85f) and `BEYOND_THE_12C_HANDOFF.md` (commit 927130f), on 6 December 2026. The numbers below come from `tvm_reference_v1.py`, beside this file, whose output is `tvm_reference_v1_output.txt`: 62 checks, 0 failed.

A few words used throughout:

- **TVM** (time value of money): the arithmetic that connects a loan or an investment's five quantities, which the HP-12C keeps in five *registers* (storage places) named after its keys: **n**, the number of periods; **i**, the interest rate for one period, in per cent; **PV**, the present value (the money at the start); **PMT**, the payment made each period; and **FV**, the future value (the money at the end). Give any four, and the calculator works out the fifth.
- **Periodic rate** (the 12C's **i**): the interest rate for one period, such as one month. **Nominal annual rate** (the Prime's **I%YR**): the periodic rate times the number of periods in a year, so 0.4375 % a month is a nominal 5.25 % a year.
- **End mode and Begin mode**: whether each payment falls at the end of its period (an ordinary loan) or at its beginning (rent, a lease, or a deposit made on the first of the month).
- **The sign convention**: on both calculators, money that comes to you is a positive number and money that you pay out is a negative number.

## The short answer

1. **There is no FinanceLab to reuse.** No program called FinanceLab, and no finance code of any kind, exists in either repository, in the Project's documents, or in the library index of D:\HP-Prime (about 72,000 files, searched 6 December 2026). The Classic 12C solver will be the first page of a new candidate program, `FinanceLab_beta_ver01` (task T-017).
2. **The mockup's payment is wrong by 36 cents, and the right one is +1,380.51.** For PV = −250,000, 360 monthly periods at a nominal 5.25 % a year, FV = 0 and End mode, the payment is 1,380.51 (check M1); the picture's 1,380.87 is not the answer (M2). The note in the mockup file already says this, and the script confirms it.
3. **"Classic 12C" should mean the 12C's rules**, which differ from the Prime's own Finance app in four ways (section 2): the rate is per period, the number of periods is rounded up to a whole number, a fraction of a period means an "odd first period", and some problems are refused with "Error 5". The approved layout shows "I/YR" and "P/YR", which are the Prime's and the HP-10BII's way. My recommendation: keep the 12C's **i** in the register and show the yearly rate beside it, worked out in plain sight, so that no unit is ever changed in silence (section 2, row 1).
4. **The layout fits the Prime's screen**, 320 by 240 pixels, as a full screen of six rows over the six soft keys; the left-hand menu of the concept picture does not fit beside it, and the mockup note already allows a full-screen menu instead (section 4).
5. **Every worked example of the 12C's guide that the Classic 12C page would do came out to the cent** (checks H1 to H12), and so did the Prime User Guide's Finance app examples (P1 to P4) and the four Finance commands that hp-prime-kit read on the Virtual Calculator (P5 to P8). The 12C guide's amortization, net present value and internal rate of return examples also came out (A1 to A8, C1 to C3), for the pages that come after the Classic 12C.

## 1. What exists to reuse

| Looked for | Where | Found |
|---|---|---|
| FinanceLab, or any TVM, loan, NPV or IRR code | `hp-prime-statistics` (all 36 programs and 14 candidates), `statisticles-manuscript`, a search of the Project's documents and of past chats, and `libsearch_v1.py` over D:\HP-Prime | none |
| The Prime's own Finance commands | HP Prime User Guide (D:\Library\Books\Computing & Calculators\HP_Prime_User_Guide_EN.pdf, pages 287-295 and 372); hp-prime-kit's notes, read on the Virtual Calculator 2.4 | `TvmPMT`, `TvmPV`, `TvmFV`, `TvmNbPmt`, `TvmIPYR` and `DoFinance` |
| Programs by others that call them | hpcalc.org's `CARPMT` and `ADVPMT` (2018), in the library | each calls `Finance.TvmPMT` or `Finance.TvmPV` from Home |
| The HP-12C's own rules | *hp 12c platinum financial calculator user's guide*, Edition 4, HP part number F2232-90001 (2005), Roger's copy: D:\Library\Books\Computing & Calculators\HP12C_bpia5184.pdf | sections 3 and 4, Appendix D (errors) and Appendix E (formulas) |

**Should FinanceLab call the Prime's own Finance commands?** Not for its answers, for four reasons; the commands are still useful as an independent check.

- **The PC harness cannot run them.** `ppl_run_v3e.py` has no Finance commands, so a program that relied on them could not be put through the verify script or the monkey test, the checks every program in the fleet passes before it goes near a calculator.
- **They answer the Prime's question, not the 12C's.** They take a yearly rate with payments a year (P/YR) and compounding periods a year (C/YR), and `TvmNbPmt` answers a fraction (11.9995657754 in hp-prime-kit's reading, where the 12C would show 12; check P8).
- **Their names changed.** The 2013 and 2015 editions of the Prime User Guide call them `CalcPMT`, `CalcFV` and so on; the firmware that hp-prime-kit read, and `CARPMT` of 2018, call them `TvmPMT` and `TvmFV`. A calculator with old firmware may know only the old names.
- **The Finance app changes how numbers become text.** While the Finance app is the current app, `STRING` writes every number with two decimals (hp-prime-kit, rule `apps.finance-shows-two-decimals`, measured on the Virtual Calculator), so a program that switched to it would change the look of every number it writes.

So FinanceLab works out its answers with its own routines, which the harness can run, and its tour on the Virtual Calculator puts the same problems to `TvmPMT` and its siblings, with one payment a year and one compounding period a year, so that their answers can be compared with FinanceLab's. A later page could show a student the same problem in the Prime's own Finance app; that would show off the Prime, and it is listed in section 8.

## 2. Where the 12C and the Prime's Finance app differ, and what the Classic 12C page should do

| | HP-12C (guide, Edition 4) | Prime's Finance app (User Guide) | Recommended for the Classic 12C page |
|---|---|---|---|
| **1. The rate** | **i** is "expressed in terms of the basic compounding period" (page 45); the keys 12× and 12÷ multiply years by 12 into **n** and divide a yearly rate by 12 into **i** | **I%YR** is the nominal annual rate, divided by P/YR "to compute the nominal interest rate per compounding period" (page 290) | The register is **i**, a rate per period, as on the 12C. Beside it, a second line shows the yearly rate worked out: "= 5.25 % a year (12 periods a year)". A menu item, "Type a yearly rate", divides by the periods a year and shows the division on the screen, as 12÷ does; "Type a number of years" multiplies, as 12× does. The number of periods a year is a setting (12 at the start), shown on the screen. |
| **2. The sign of money** | received is +, paid out is − (page 46) | the same (page 372) | The same, and the answer keeps its sign: with PV = −250,000 (the lender's side: the bank pays out the loan), PMT = +1,380.51 (the bank receives the payments). With PV = +250,000 (the borrower's side) the answer is −1,380.51. The student text should say which side the mockup's example takes. |
| **3. End and Begin** | g END, g BEG (pages 46-47) | the End box (page 290) | A setting, shown on the screen as "End" or "Begin". Begin mode changes the mockup's payment to 1,374.50 (check M3). |
| **4. Solving for n** | the answer is "round[ed] up to the next higher integer", unless its fraction is less than 0.005, when it is rounded down (page 50 and its footnote); the other registers are not changed | a fraction (P8) | As the 12C: a whole number, rounded by the 12C's rule, with a line that says what happened: "n was 327.44; the 12C rounds it up to 328: 327 full payments and a smaller last one". A menu item, "The last, smaller payment", works out that payment as the guide does on page 51: FV at the rounded n, plus PMT (check H1d: −143.11). |
| **5. A fraction of a period** | a fraction in **n** means an "odd first period" before the first full one, with simple interest for it, or compound interest when the C indicator is on (pages 63-67; formulas, Appendix E, page 251) | not offered | Offered, as the 12C does: a setting, "Odd first period: simple" or "compound", shown as a "C" on the screen as the 12C shows it. Both guide examples came out (H11: −135.17; H12: 1.16 % a month, 13.95 % a year). Solving for n ignores the fraction and says so, as the 12C's footnote on page 64 says it does. |
| **6. When there is no answer** | "Error 5" (Appendix D, page 247) | an error message | A sentence that names the one rule that was broken (section 6), as every program of the fleet does. |
| **7. A rate with two answers** | not described for TVM | not described | Both rates are shown, with a sentence that says why there are two (check R1: 10 % and 20 %). This is a teaching moment that a 12C cannot offer. |

## 3. The numbers, checked

Each check works out the answer at 50 digits (Python's mpmath) and compares it, to the cent, with the number the guide prints.

| Checks | What | Result |
|---|---|---|
| H1 to H12 | the twelve TVM examples of the 12C guide, section 3 (pages 50 to 67): solving for n (two examples, with their rounded n and the last, smaller payment), for i (two, one with an odd period), for PV (two), for PMT (three, one with an odd period), and for FV (three, one in Begin mode and one at −2 %) | all to the cent |
| P1 to P8 | the Prime User Guide's car loan (−315.17 and 15,705.85) and its `CalcPMT` and `CalcFV` examples; the four Finance commands that hp-prime-kit read on the Virtual Calculator, to their 12 digits | all |
| M1 to M3 | the mockup's loan: 1,380.51, not 1,380.87; 1,374.50 in Begin mode | as stated |
| E1 to E6 | the 12C's Error 5 for n: the guide's condition (page 247) is exactly the set of problems for which no n exists, in 20,000 random problems; the rounding of n (318.15 becomes 319; 360.004 stays 360) | all |
| R1 to R4 | a problem with two rates (10 % and 20 %), one with none (every amount positive), the mockup's loan solved back to 5.25 % a year, and a rate of exactly 0 | all |
| A1 to A8 | the guide's amortization example (page 70): interest, principal and balance after 12 and 24 payments. A8 shows that the 12C's rule of rounding each month's interest to the cent (Appendix E, page 251) is needed: without it the first year's interest comes to 13,006.52 and the balance to 245,029.08, a cent off each | all |
| C1 to C3 | the guide's net present value examples (212.18 at 13 %, 907.77 at 13.5 %) and its internal rate of return (13.72 %) | all |
| D1 to D5 | a model of the Prime's 12-digit arithmetic (see below) | all |

**Twelve digits.** The Prime keeps 12 significant digits. Written the plain way, (1 + i)^−n loses digits when i is small, because 1 + i rounds away most of i: at a rate of one millionth of a per cent a month the payment came out wrong in its 7th digit (check D4), and at ordinary rates it kept 9 or 10 digits (D3: an error of 7 in 10 billion). The Prime has two commands made for this, `LNP1(x)`, which is ln(1 + x), and `EXPM1(x)`, which is eˣ − 1, both read on the Virtual Calculator by hp-prime-kit. Written with them, (1 + i)^−n − 1 = EXPM1(−n × LNP1(i)) kept 12 digits at every rate tried (D1 to D5). FinanceLab will use them. The harness has neither command yet, so the round that builds FinanceLab adds them to `tools/prime_facts_v1.py`, the file of device facts that the harness applies, as the fleet's rules ask.

## 4. How the screen fits

The Prime's screen is 320 pixels wide and 240 high; the soft keys take the bottom 22 pixels (y = 218 to 239), six of them, each 53.4 pixels wide. Widths below are measured, from `verify/round11/glyph_widths_vc.json` (the widths of the Prime's characters, read on the Virtual Calculator); "font 2" and "font 3" are the Prime's middle and large text sizes.

| Band | Height | Holds |
|---|---|---|
| Title | y 0 to 18 | "Classic 12C" and the settings in a few words ("End · 12 a year · C") |
| Five registers | y 20 to 135, 23 pixels each | n, i, PV, PMT, FV: the name (font 3, at most 27 pixels for "PMT"), the value right-aligned at about x = 205 (font 3: "−9,999,999,999.99" is 120 pixels, the widest money a 12-digit register can show with cents), and a short note to the right ("% a month": 58 pixels in font 2) |
| The yearly rate | y 138 to 154 | "= 5.25 % a year (12 periods a year)", 162 pixels in font 2 |
| The answer | y 157 to 197 | a green panel: "Solved: PMT = 1,380.51" (125 pixels in font 2), and one more line for what the answer means or what the 12C did ("n was 327.44; rounded up to 328"; the longest such line is about 290 pixels in font 2, so it is written to fit in two lines or shortened in the verify script) |
| Footer | y 200 to 215 | the fleet's footer in dodger blue: "Tap a row = choose, Ent = menu, Esc = quit" |
| Soft keys | y 218 to 239 | N, i, PV, PMT, FV, SOLVE |

- **The concept picture's left-hand menu does not fit** beside five registers whose values need 120 pixels; the mockup note offers a full-screen menu instead, and that is what FinanceLab does: its first screen is a menu (the fleet's `CHOOSE` list, at most 30 characters an item), whose first item is "Classic 12C", and, for now, its only one besides Help. The other five items of the concept (TVM Timeline, Loans & Amortization, NPV / IRR, Bonds, Risk & Simulation) are added as their pages are built; a menu never lists a page that does not exist yet.
- **Six soft keys are exactly enough**, so the fleet's "More" key is not needed. Clear, the settings, Help and Quit go in the Enter menu and the Esc key, as in every program of the fleet.
- **Colors follow the house palette**: the register being solved for is lit in light orange with an orange frame; the answer's panel is green; the yearly rate, a number derived from another, is magenta.
- **The design is not final until Roger has seen a screenshot from the Virtual Calculator**, as the mockup note asks. The concept picture is not a screenshot and should not be printed as one.

## 5. How a student uses it

The mockup note leaves the details to this review. What I propose, and will build unless ChatGPT or Roger sees a problem:

1. **Tap a register's soft key** (N, i, PV, PMT or FV), **or tap its row on the screen**: that register is lit, and its value shows "?" if it has not been worked out. This chooses what to solve for, like the highlighted unknown of the picture.
2. **Tap the lit row again, or press Enter and choose "Type a value for PV"**: a box asks for the value, with a help line that gives the sign rule ("Money paid out is negative"). Every register always holds a number, 0 after Clear, as on the 12C; only the lit one, if not yet worked out, shows "?". So zero and "not yet known" are never confused.
3. **Tap SOLVE**: the lit register is worked out from the other four, written in the green panel, and stored, so that it can be used in the next problem, as the 12C keeps it.
4. **Enter opens the menu**: type a value; type a yearly rate (÷ periods a year); type a number of years (× periods a year); End or Begin; periods a year; odd first period simple or compound; the last, smaller payment (after solving for n); Clear all five; Help; Quit.

## 6. What the page refuses, and how it says so

Each refusal is a sentence that names the one rule broken and leaves everything else as it was. These come from the 12C's Error 5 (guide, Appendix D, page 247) and from the arithmetic:

| When | The 12C | FinanceLab says, in substance |
|---|---|---|
| solving for n, i = 0 and PMT = 0 | Error 5 | "With no interest and no payments, the balance never changes, so no number of periods reaches FV." |
| solving for n, PMT between FV × d and −PV × d, d = i ÷ (1 + i × S), S = 0 in End mode and 1 in Begin | Error 5 | "The payment is too small to pay off this balance at this rate: each period's interest is more than the payment." (Check E1 shows that the guide's condition is exactly "no n exists".) |
| solving for n, the answer is negative | not stated in the guide | "The answer would be a negative number of periods, so these four values do not describe one loan or one investment; check the signs." (5,880 of 20,000 random problems that pass the 12C's test give a negative n.) |
| i of −100 % or less | Error 5 | "A rate of −100 % or less would lose more than all the money in one period." |
| solving for i or PMT with n = 0 | Error 5 | "With no periods there are no payments to work with." |
| solving for i, n of 10,000,000,000 or more, or n below 0 | Error 5 | "n must be at least 0 and less than 10,000,000,000." |
| solving for i, PV, PMT and FV all of one sign | Error 5 ("Cash flows all have same sign") | "Every amount is money coming in (or every amount is going out), so no interest rate balances them: one of them needs the other sign." |
| solving for i, two rates balance the problem | not described | Both rates are shown, with "Two rates balance this problem, because its money changes direction twice." |

## 7. How it will be computed and tested

- **PV, PMT and FV** from the 12C's equation (Appendix E, page 251) in closed form, with the odd-period factor and the Begin-mode factor; **n** from its logarithm, then rounded by the 12C's rule; **i** by looking for every sign change of the equation over rates from −99.99 % to 10,000 % a period on a grid of log(1 + i), then closing in on each by bisection and Newton's method. A rate of exactly 0 is handled by the equation's limit, PV + n × PMT + FV = 0, where the closed forms would divide by zero.
- **Tests**, as for every candidate: the gate; `case_scan_v3.py --strict`; a verify script with every check of `tvm_reference_v1.py` run through the program in the harness, every Cancel and refusal driven, every message box set at its widest values and counted to five lines, and every line on the page measured; the monkey test; a model of the 12 digits for the routines; a Check, a run and a tour on the Virtual Calculator, which also puts the same problems to the Prime's own `TvmPMT` and its siblings; and a change note with a device checklist for Roger's G1 and G2.

## 8. Beyond the 12C: what we have, what is missing, and the order to build it

The handoff's twelve topics, against the programs as their sources describe them (each read from the program's header, 6 December 2026):

| Topic | Programs that already do part of it | What is missing |
|---|---|---|
| 1. From the 12C to the Prime | none | FinanceLab's Classic 12C page (T-017) |
| 2. Time value of money | none | the same page; a timeline page that draws the money as arrows up and down, as the 12C guide's cash-flow diagrams do (page 44) |
| 3. Loans, mortgages, amortization | none | an amortization page with the 12C's rounding (checks A1 to A8 ready), drawn as a graph of interest and principal in each payment |
| 4. NPV, IRR, cash flows | none | an NPV and IRR page with the cash flows as a timeline, every IRR shown when there are several (checks C1 to C3 ready) |
| 5. Bonds, yields, rates | none | a bond page; it needs the 12C's day counts (actual days and the 30/360 calendar), so it comes after the others |
| 6. Business statistics, descriptive analytics | DescribeLab (frequency tables, histograms, the statistics from grouped data), DataLoad (columns pasted from Excel, SPSS or a CSV file, through the Data Loader page), StatDist (27 distributions) | business examples, which are writing |
| 7. Probability, risk, uncertainty | StatDist, BayesTree, DiceLab and CoinLab (two candidates, games about chance) | a Monte Carlo page for a business decision |
| 8. Forecasting and regression | RegressLab (multiple and polynomial regression), ScatterLab (a line through points you place) | time-series forecasting (moving averages, exponential smoothing). TrendTest is a chi-square test for a trend in proportions, not a forecast. |
| 9. Quality control | OCLab (operating characteristic curves for a test of a mean and for a sampling plan, which is acceptance sampling) | control charts: no program draws one |
| 10. Operations, inventory, queues | none | a queue page (arrivals and service at random) and the economic order quantity |
| 11. Decision analysis, Monte Carlo | BayesTree (a probability tree for one diagnostic test, or two in a row), ResampLab (the permutation test and the bootstrap), SampleLab (random samples and synthetic data) | a decision tree with expected values; a Monte Carlo of a business plan |
| 12. Optimization | none | linear programming with two variables, drawn as the corner of a region |

**The order I propose for the technical work** (the topics' place in a book is ChatGPT's and Roger's question, not this review's):

1. FinanceLab beta ver01: Classic 12C (T-017, now).
2. FinanceLab: amortization, as a table and a graph, with the 12C's rounding.
3. FinanceLab: NPV and IRR on a cash-flow timeline.
4. A control-chart program (the fleet has none, and it serves the business and the criminal justice readers alike).
5. FinanceLab: bonds, then the Prime's own Finance app shown beside FinanceLab's answer.
6. Forecasting, queues and the rest, as the book's plan asks for them.

Each page's verification cases come from the 12C guide or the Prime User Guide, as in section 3, before any code is written.

## 9. For ChatGPT

- The student text should say that the Classic 12C page follows the 12C's own rules, and that the Prime's built-in Finance app follows different ones: a yearly rate, and a number of periods that may be a fraction. A student who uses both will otherwise get two answers for n and think one is wrong.
- The mockup's example is a loan seen from the lender's side (PV negative, PMT positive). Most students borrow; the text should say which side an example takes and why the signs come out as they do.
- The rounding of n up to a whole number, the last smaller payment, and the problem with two interest rates are good subjects for worked examples; the numbers in section 3 are checked and can be used as they stand.
- Please do not describe FinanceLab's features until T-017 is READY_FOR_REVIEW; this review describes what will be built, not what has been run.

## Sources

- Hewlett-Packard, *hp 12c platinum financial calculator user's guide*, Edition 4, HP part number F2232-90001, 2005 (Roger's copy, D:\Library\Books\Computing & Calculators\HP12C_bpia5184.pdf): section 3, pages 44-70; section 4, pages 73-78; Appendix D, page 247; Appendix E, pages 250-251.
- Hewlett-Packard, *HP Prime Graphing Calculator User Guide* (D:\Library\Books\Computing & Calculators\HP_Prime_User_Guide_EN.pdf, and the 2015 edition beside it): the Finance app, pages 287-295; Finance app functions, page 372.
- hp-prime-kit (github.com/JordiRigau/hp-prime-kit), `docs/commands/finance/` and `docs/topics/apps.md`, readings of the Virtual Calculator 2.4.
- `tvm_reference_v1.py` and its output, beside this file.
