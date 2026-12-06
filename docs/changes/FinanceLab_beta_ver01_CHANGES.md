# FinanceLab beta ver01: a new candidate (6 December 2026, round 56)

*The first program for Beyond the 12C, which Roger made a section of its own in the one Statisticles book on 6 December 2026 ("Its own section"). Roger approved the Classic 12C screen (`docs/statisticles/CLASSIC_12C_UI_MOCKUP.md`, on the `statisticles-development` branch) and, at 08:48, answered the plan to build it with "Great! Go!".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FinanceLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. It has run in the PC harness and **on the Virtual Calculator** (2.4.2, build 2026-09-09, in the cloud workspace, 6 December 2026): Checked and toured six times, its checked file collected before anything ran (`candidates/FinanceLab_beta_ver01_checked.zip`), and every number on its screens read (`verify/round56/vc_record_FinanceLab.txt`). **It has not run on a G1 or a G2.**

No program called FinanceLab, and no finance code of any kind, existed before this one: not in this repository, the manuscript's repository, the Project's documents or the library index of D:\HP-Prime (`docs/statisticles/beyond12c/CLASSIC_12C_TECHNICAL_REVIEW_v1.md`, section 1, on the `statisticles-development` branch).

## What it is

**Classic 12C**, the first page. HP's 12C financial calculator keeps the five numbers of a loan or a savings plan in five *registers* (storage places), each named after its key: **n**, the number of periods; **i**, the interest rate for one period, in per cent; **PV**, the present value (the money at the start); **PMT**, the payment in each period; and **FV**, the future value (the money at the end). Given any four, it works out the fifth. Money that comes to you is positive and money you pay out is negative.

- **The top line reads "Adapted from the Classic 12C and HP 95/100/200 LX Financial Solver"**, in Roger's words (6 December 2026, 10:01, after seeing the first tour's screenshot: "please have the top line say Adapted from the Classic 12C and HP 95/100/200 Financial Solver"; and at 10:40: "Aw, shoot--I should have said 95/100/200 LX Financial Solver"). The line is 318 pixels wide at the smallest font, so it starts at the screen's second pixel, and it shows whole on the Virtual Calculator. The line under it gives the settings in words, gray in End mode and orange in Begin mode: "End mode, 12 periods a year", and ", odd period: compound (C)" when that is chosen.
- The page shows the five registers in rows, with the one that Solve will work out in orange (a "?" until it is worked out, and its answer in green). A tap on a register's soft key or on its row chooses it; a second tap types its value. Solve works it out. Up and Down move the orange row.
- A line under the registers shows the yearly rate, worked out in plain sight: "Yearly rate: 0.4375% × 12 = 5.25% a year". The register holds the 12C's **rate per period**; nothing is changed from one unit to another without the student seeing it.
- A green panel says what the answer means ("Positive: money that comes to you in each period"), what the 12C did ("n was 327.4393; the 12C rounds it up to 328, so the last payment is smaller"), and which settings were used.
- **The 12C's rules**, from HP's *12c platinum user's guide*, Edition 4 (2005): n is rounded up to a whole number, or down when its fraction is below 0.005 (page 50); a fraction in n is an odd first period, with simple interest, or compound interest when the title shows C (pages 63 to 67); solving for n ignores that fraction (page 64); End or Begin (pages 46 and 47); and each of the guide's "Error 5" conditions (Appendix D, page 247) becomes a sentence that names what is wrong and changes nothing.
- **Beyond the 12C**: where two interest rates balance a problem (the money changes direction twice), both are shown and the lower one is kept; the 12C shows one. The last, smaller payment after n is rounded up is worked out on request (menu item 6), as on page 51 of the guide.
- **Enter's menu** (eight items, all in sight): type a value; type a yearly rate (divided by the periods a year into i, as the 12C's divide-by-12 key does); type the number of years (multiplied into n); Settings (End or Begin, periods a year from 1 to 365, odd period simple or compound); six Examples (the approved mockup's mortgage, and five of the guide's worked examples, each naming its page); the last payment; Help (six pages); Clear all five registers.
- **FinanceLab's own menu**, which Esc opens: Classic 12C (money over time), Help, Quit. The concept's other pages (TVM Timeline, Loans and Amortization, NPV/IRR, Bonds, Risk and Simulation) are added as they are built; a menu never lists a page that does not exist yet.
- **FIN_VALS** in Home: {n, i, PV, PMT, FV, Begin (1) or End (0), periods a year}. The program returns, for example, "FinanceLab: last answer, PMT 1,380.51; the five registers are in FIN_VALS".

## How it works out the answers

The 12C's equation (guide, Appendix E, page 251), with i as a decimal, S = 0 for End and 1 for Begin, N the whole part of n and f its fraction:

0 = PV × A + (1 + i S) × PMT × [1 − (1 + i)^−N] / i + FV × (1 + i)^−N,

where A = 1 with no odd period, 1 + i f with simple interest for it, and (1 + i)^f with compound interest. At i = 0 the bracket over i is N.

- **PV, PMT and FV** in closed form. (1 + i)^−N − 1 is worked out as EXPM1(−N × LNP1(i)) with the Prime's own LNP1 (ln(1 + x)) and EXPM1 (e^x − 1), which keep the calculator's 12 digits at small rates, where 1 + i would round most of i away. A problem whose (1 + i)^N would pass 10^260 either way, or whose answer would be 10^15 or more, is refused with a sentence.
- **n** from LNP1 of the ratio's distance from 1, then rounded by the 12C's rule.
- **i**: the equation's sign at 301 rates from −99.99% to 10,000% a period, evenly spaced in LN(1 + i), written so that no number in it can pass the calculator's range; each change of sign closed in on by halving; and, when no sign changes, a golden-section search in each dip toward 0, for two rates closer together than the grid's step (these problems have two at most).
- **Digits**: each money answer comes with a bound on how far it may be from the exact answer, worked out from the size of its terms and of N × LNP1(i). Money shows two decimals only when the bound is at most 0.0003, a whole number when it is at most 0.03, and otherwise a power of ten with the digits that are known (Lessons Learned rule 56). For the guide's examples and for ordinary loans the cents show; for a balance of millions over thousands of periods they may not. A typed value is exact and shows whole.

## Checks

**The gate** (`tools/ppl_gate_v1e.py`): PASS; the kit linter 0 errors, no hard errors of `ppl_check_v5` (its three E7 are the Home settings, as in every program). `case_scan_v3 --strict`: nothing. `fleet_names_v2` over `programs/`, `candidates/` and FinanceLab: 0 collisions. The record is `verify/round56/gate_FinanceLab_beta_ver01.txt`.

**`verify/verify_FinanceLab_beta_ver01.py`**: 59 checks, 0 failed (`verify/verify_FinanceLab_beta_ver01_output.txt`), in the PC harness with `tools/prime_facts_v1.py`, whose new fact 14 gives the harness LNP1 and EXPM1, and Z1, the checked file.

- **S** (12): the header, the Home settings, ASCII code, LOCAL lines, number fields, names against the built-ins and every word of the other 50 programs, the helpers that are MontyLab's word for word, every routine defined before its first call, the soft keys after the page, the rate search's constants.
- **H, P, M** (6): the twelve worked examples of the guide's section 3, pages 50 to 67, to the cent; its two last payments (−143.11 and −22.73); its yearly rates 6.44 and 13.95; the Prime User Guide's Finance examples (pages 288 and 372); the four Finance commands that hp-prime-kit read on the Virtual Calculator, to their 12 digits; the mockup's 1,380.51 (not 1,380.87) and 1,374.50 in Begin mode.
- **A** (9): 1,119 random problems for PV, PMT and FV against mpmath at 50 digits, each within the program's own bound, and 381 refused as the rules say; 467 random problems for n, with the 12C's rounding, and the guide's Error 5 condition holding exactly where no n exists; 379 last payments against the guide's own way and a payment-by-payment balance; 500 rate problems against the roots of a polynomial in 1/(1 + i) that numpy finds (an independent way), and 40 with odd periods against mpmath; the program's numbers as text; a model of the Prime's 12 digits (`verify/round56/digits12_model_v1.py`: in 8,071 random problems the error was at most 0.50 of the program's bound, and no text it would write differed from the exact answer's; A7b, the problem that a larger run found, below; and the model's own run of 27,031 problems, `verify/round56/digits12_model_v1_output.txt`: the error at most 0.573 of the bound, no text different); the rate search's scaled equation; every number of the help pages worked again.
- **B** (15): every soft key, row and arrow; typing with Cancel and seven refusals; every menu item with Cancel; the yearly rate and years with refusals; every setting; the six examples solved through the keys; the last payment in its three cases; twelve refusals of Solve, each changing nothing; a stale answer shown as "?"; Clear; the help pages; FinanceLab's menu, FIN_VALS and the returned line; the page and the boxes at their widest numbers.
- **D** (11): `text_overlap_v1` over 1,000 screens; `label_fit_v1`; menu titles within 31 characters; every text within its width and the screen at the measured glyph widths; dialogs (items within 30 characters, eight at most; labels within 14; help lines within 47); every message box in five lines, none with a line ending in a sign; no run ended in an error; the returned line in the Program Catalog's box; soft keys' labels; `screen_text_v1`; commas.

**The monkey test** (`tools/monkey_v1b.py`, 1,000 runs of 120 events): 1,000 OK (`verify/round56/monkey_FinanceLab_beta_ver01.txt`), on the file as it is.

**The Virtual Calculator** (`verify/round56/vc_record_FinanceLab.txt`, the captures in `verify/round56/vc_financelab/`): six Checks, each "No errors in the program", and six tours. Every answer on the screens is the one the harness gives: 1,380.51 and 1,374.50 (Begin); n = 328 from 327.4393 and the last payment −143.11; i = 1.609139% (6.436558% a year); FV = 1,281.34 (Begin); PMT = −135.17 (compound odd period); the two rates 10.00% and 20.00%; a yearly rate of 6 typed into i = 0.50; 15 years into n = 180 and PMT = 2,109.64; both refusals of the tour in five lines; the six help pages whole; the returned line in four lines of the box. Solve took about 2 s on that computer for every unknown, Solve for i included, counted to the moment the screen settled.

**The Prime's own commands** (`diagnostics/FinProbe_beta1.txt` and `FinProbe_beta2.txt`, `verify/round56/finprobe_compare.py` and its output): LNP1 and EXPM1 are the exact values to their 12 digits (fact 14 now rests on our own reading too). The User Guide's names `CalcPMT`, `CalcFV`, `CalcPV`, `CalcNbPmt` and `CalcIPYR` were refused on this firmware; `TvmPMT` and its siblings answered, and agree with FinanceLab: `TvmPMT(360,5.25,-250000,0)` = 1380.50925535, `TvmNbPmt` 327.439265283, `TvmIPYR` 6.43655796891 for example 3. Their seventh argument, which the guide calls BEG with 0 for End, gave the Begin answer for 0 and the End answer for 1 (left out, End); `TvmIPYR` refused example 6, which has two rates; and `TvmPMT` takes n = 36.5333 as it stands, −133.04 where the 12C's odd period gives −135.17. These are for the book's Beyond the 12C section, if it shows the Finance app's functions; FinanceLab does not call them.

**The reference script** for the technical review, `tvm_reference_v1.py` (62 checks, 0 failed), is kept in `verify/round56/` with its output.

## What was found and fixed while it was built

- **Two rates closer together than the grid's step were missed**, and the program then said that no rate balanced the problem (a loan of 13,841.09 with an odd period, 35 periods, rates of 2.58% and 4.48%, which the mpmath check A5 found). The search now looks into each dip of the equation toward 0 when no sign changes.
- **Cents that 12 digits cannot keep.** A model of the 12 digits showed that an answer of tens of millions over thousands of periods could print a wrong last digit. Money now shows only the digits its bound allows (above).
- **A last digit that the bound does not decide** (found after the first two tours). A run of the model with 4,000 problems of each kind found one whole number, 93,724,829, whose exact answer is 93,724,828.4984: the 12 digits gave 93,724,828.5012, within its bound of 0.0201 and on the other side of the half. A bound says how far a value may be from the exact answer, so a last digit is decided only when the value is farther than that from the digit's half-way point. `fyHalf` measures that distance, and `fyMoney` and `fyNumE` drop a digit that is not decided (that problem now shows 9.37248E7; check A7b). Run again with 10,000 problems of each kind, the model found no text different in 27,031.
- **The last payment** was first worked out as the guide does (FV at the rounded n, a small difference of two large numbers); it now comes from the balance after the full payments, which gives the guide's −143.11 with more of its digits.
- `siN` (SIN), `seC` (SEC) and `exP` (EXP) were names of built-ins, and `siFV` beside `siFv` differed only in case; the gate and `case_scan_v3` found them, and they were renamed.
- `CONCAT(list, number)` is not modelled by the harness; the program writes `CONCAT(list, {number})`.
- Every routine is defined before its first call (`fyType` before `fyPick`, `fyHelp` before `fyMenu`, `fyVals` and `fyDraw` before their callers), as the house rules require.

## After the first tour on the Virtual Calculator

Roger asked for the top line (above). The settings, which stood at the right of the old title "Classic 12C", moved to the second line, in words; the five rows are 23 pixels apart from y = 26 (24 from y = 22 before), and a tap on a row is read with the same geometry; help pages 4 and 5 say "the page's second line" where they said "the title", and help page 6 and the header credit the page as the top line does: "Adapted from the Classic 12C and HP 95/100/200 LX Financial Solver; written new, by the rules of HP's 12c platinum user's guide (Edition 4, 2005); none of HP's code." Then `fyHalf` (above), Roger's "LX" (10:40), and the review below. The file stayed beta ver01, because none of this has left the pull request. Each change was Checked on the Virtual Calculator and toured again: six Checks in all.

## Codex's review of pull request #80

An automatic review by Codex (OpenAI) of the first commit found four faults, each with an example. Each was run in the harness first, where three of them showed (the fourth needs the calculator's 12 digits), and each is mended; checks C1 to C5 of the verify script hold the examples, and the Virtual Calculator ran all four (`verify/round56/vc_financelab/tour4/`).

- **C1, the factor (1 + i)^−N.** The rate search worked it out as EXPM1 + 1, which rounds to 0 when the factor is tiny, so FV times it was lost beside a small PV: n 100, PV −0.000000001, PMT 0, FV 1,000,000,000 gave i = 45.397252% where the answer is 51.356125%. `fySgnF` now takes the factor from EXP, and gives 0 below EXP(−1,140) (the Prime's smallest number is about EXP(−1,149)). The Virtual Calculator: 51.356125.
- **C2, n when the ratio is near 0.** n was worked out from LNP1(u), with 1 + u the ratio of the two sides; FV + PV, inside u, rounds a small FV away beside a large PV, and the program refused a problem that has an answer: i −1%, PV 1,000,000,000, PMT 0, FV −0.0001, whose n is 2,978.3687. Below a ratio of 0.5, `fySolveN` now works the ratio out directly and takes its LN, with a bound for that way. The PC harness, in 16 digits, did not refuse it; in the calculator's 12 digits FV + PV is exactly 1,000,000,000, so the old way made u exactly −1 and refused it. The Virtual Calculator now gives n = 2,979 from 2,978.3687.
- **C3, amounts that balance at every rate.** With one whole period, the payment falls with PV in Begin mode and with FV in End mode; when it cancels that one and the other is 0, every rate balances them, and the search had kept −99.99%. `fySolveI` now says so in a sentence and changes nothing (five lines, shown whole).
- **C4, two rates at the end of the grid.** 9,800% and 9,900% lie in the last step of the grid, where the equation's size is smallest at the end itself, so the search for dips, which looked only between the ends, missed them and said that no rate works. The two ends are searched too.
- **And a fault that the Virtual Calculator then found:** for those two rates it wrote 9,800.000001% and 9,899.999987%, because where two rates nearly touch the equation is flat, and its rounding moves the rate far. A rate found by Solve now shows only the decimals that a bound on its error decides (`fyRtErr`, `fyRateE`): "9,800.0% a period (kept), or 9,900.0%". An ordinary rate keeps its six decimals (C5: 1.609139).

## Device checklist

On the **Virtual Calculator** (2.4.2, build 2026-09-09), when Roger's computer is back on the bridge:

1. Check it (Program Catalog, Edit, Check) and collect the file the calculator writes back, before anything runs, into `candidates/FinanceLab_beta_ver01_checked.zip`; then run the verify script without `--no-zip` (Z1).
2. A tour: the opening page; Solve on the mortgage (1,380.51 in green); a screenshot of that page for Roger (the mockup note asks for one before the layout is final); each of the six examples and its answer; the last payment of example 2 (−143.11); Begin and compound in the title; a yearly rate and a number of years; two refusals (Error 5 for n, one sign for i); the help pages; FinanceLab's menu and Quit with the returned line. Read every number on the screens (`vc_numbers.py` as in rounds 24 to 43).
3. Type `LNP1(0.5)` and `EXPM1(0.5)` in Home and compare with hp-prime-kit's 0.405465108108 and 0.6487212707 (fact 14 of `prime_facts_v1.py` rests on its reading).
4. Put the same problems to the Prime's own `TvmPMT`, `TvmPV`, `TvmFV`, `TvmNbPmt` and `TvmIPYR` (with one payment and one compounding period a year, so that the rate is the 12C's i) and compare their answers with FinanceLab's.
5. Time Solve for i on the Virtual Calculator, to estimate a G1 (301 sign readings and the halving).

On a **G1 or a G2**, when Roger runs it: the same tour; how long Solve for i takes; whether a tap on a row and a soft key both register.

## Unresolved

- Not yet run on a G1 or a G2; how long Solve for i takes on a G1 is for Roger's run.
- Items 1 to 5 of the Virtual Calculator's checklist below are done (`verify/round56/vc_record_FinanceLab.txt`).
- The bound on a rate (`fyRtErr`) is worked out, not modelled: a model of the 12 digits covers PV, PMT and FV, and the Virtual Calculator ran the one problem with close rates. A model of Solve for i is for a later version.
- The credit to the HP 95LX, 100LX and 200LX is Roger's; nothing of those calculators' code or manuals was read for this version.
- Where FinanceLab's pages go in the book's Beyond the 12C section is ChatGPT's and Roger's to decide; this note describes the program, not the text.
