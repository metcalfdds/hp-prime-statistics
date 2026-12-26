# DamagesLab beta ver01: how much money today replaces lost pay? (25 December 2026)

*The fourth of five court statistics programs for Volume III. The plan of 25 December 2026, by Gemini, gives it one line: "Legal-economics bridge to FinanceLab: lost earnings, wage growth, discount rate, and present-value lump sum." There was no design for it, so this one is Claude's, in MatchLab's shape. Roger, 25 December 2026: "Start the other four".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the plan was written with Gemini (Google); the design, the program, the reading of the sources and the checks were done with Claude (Anthropic).*

DamagesLab is a candidate for Volume III (`candidates/README.md`). It is not one of the *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. **It has run in simulation on a PC only.** It has not been Checked or run on the Virtual Calculator, a G1, a G2 or an iPhone or iPad.

## What it teaches

An injury ends a job that pays $50,000 a year. The worker could have worked for 20 more years. With raises of 3% a year the lost pay adds up to $1,383,824. If money can earn 5% a year, a lump sum of $822,186 today replaces it. Change the two rates a little and the answer moves a lot, so two honest experts can be far apart.

| Page | What the student does and sees |
|---|---|
| **The first page** | Changes pay growth (−5% to 10%) and the discount rate (0% to 15%) with the arrow keys or by touch. A bar for each year shows the pay, and the part of it that it is worth today. |
| **Experts** | Two experts, the same worker, two sets of rates: $1,000,000 and $748,931. The page swaps one rate at a time, to show how much each one matters. |
| **Rates** | The lump sum against the discount rate, as a curve. One more point on each rate, in dollars and percent. |
| **Bank** | The lump sum in the bank, year by year: interest in, lost pay out, and $0 after the last year. |
| **When each payment falls** (menu) | The end, the middle or the start of each year, with all three lump sums. |
| **Check it in FinanceLab** (menu) | The five numbers to type in FinanceLab's Classic 12C, and what it will answer. |
| **Quiz** (menu, Experts) | Six changes. Does the lump sum go up, stay the same or go down? |
| **Help** | 10 pages: the arithmetic of two years, inflation, why experts disagree, rules that differ by court, what is left out, and the sources. |

`DMG_VALS` in Home keeps the case, the pay added up, the lump sum, the net discount rate, both experts' lump sums and the quiz score.

## FinanceLab, and what is not repeated

FinanceLab already works out a present value from level payments (Classic 12C) and from a list of amounts (Cash flows). It asks no courtroom question, it has no pay growth, and its user chooses the registers. DamagesLab starts from the worker and the two rates. It sends the student to FinanceLab to check the answer: with n = the years, i = the net discount rate, PMT = the pay a year today and FV = 0, Classic 12C gives the same number. The test runs FinanceLab beta ver18 on those numbers and compares.

## Choices to look at

1. **When the pay grows.** A payment has grown for as many years as it is away. With payments at the end of each year, the first one is $51,500 and not $50,000. Some experts start the growth a year later. The page and Help say what this lab does.
2. **When the payments fall.** The lab starts with the end of each year, as FinanceLab and the book's cash-flow chapter do. The student can choose the middle or the start.
3. **Both rates include inflation**, and Help says so. Economists call such rates nominal. The book's chapter on interest rates uses that word for a yearly rate before compounding, so Help tells the two apart.
4. **The rates of Expert A (4% and 4%) and Expert B (2.5% and 5.5%) are made up.** The program does not say which side hired which expert, or which one is better.
5. **No rule of law is given as a rule for every court.** Help has four examples with their years, and tells the student to look up the rule for the court in question.
6. **The warning has both sentences**: the approved one for all programs, and "Not financial or legal advice" from the plan.
7. **Text colors are darker** than the house red, green and orange, so that all text but the light blue footers has at least 4.5 to 1.

## The math

W is the pay a year today, g the pay growth and r the discount rate, as decimals. A payment t years from today is W(1 + g)^t. It is worth W(1 + g)^t / (1 + r)^t today. The lump sum is the sum over the N payments, with t = k at the end of year k, k − 1/2 in the middle and k − 1 at the start.

With the net discount rate j = (1 + r)/(1 + g) − 1, the lump sum is the present value of N level payments of W at the rate j. If g = r, then j = 0 and the lump sum is N × W.

## The sources, and how much of each was read

They were read on 25 December 2026 through a web reading tool, which returns passages and not the printed page. **Please have somebody hold them against the program before a class relies on them.** What was taken from each is in `verify/damageslab_ver01/source_facts.json`.

| Source | Read | Used for |
|---|---|---|
| *Jones & Laughlin Steel Corp. v. Pfeifer*, 462 U.S. 523 (1983) | passages of the opinion and the syllabus | yearly installments, each discounted, then added; no single rule for inflation; what an ideal estimate would include |
| *Monessen Southwestern Ry. Co. v. Morgan*, 486 U.S. 330 (1988) | passages of Part III | an instruction that no reduction to present value is needed was an error in a FELA case |
| *Kaczkowski v. Bolubasz*, 491 Pa. 561, 421 A.2d 1027 (1980) | passages on the holding | Pennsylvania's presumption that inflation and interest cancel out |
| 40 P.S. § 1303.510 | a summary on FindLaw | medical malpractice is different in Pennsylvania |
| Texas Civil Practice and Remedies Code § 18.091 | summaries on FindLaw and texas.public.law. **The state's own site did not show the section.** | lost earnings are shown net of federal income tax |
| Allen, Hall and Lazear (2011). *Reference Manual on Scientific Evidence*, 3rd ed., 425–502 | the pages on discounting and inflation | nominal with nominal, real with real; the table where growth and discounting cancel out |
| The same chapter in the 4th edition (2025) | **not read**: only its title could be opened | nothing |
| *Applied Statisticles*, Volume III, the business chapters | Chapters 1 and 3, part of 5 | the book's terms |

## Checks, all in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_DamagesLab.py`: 106 checks, 0 failed. 73 sessions through every page and every year of the bank, against 50-digit decimals that discount each payment on its own date and against an account carried forward; 26 of them with every result rounded to the calculator's 12 digits. 124 comparisons with FinanceLab beta ver18, run on the numbers that the page gives. Unusual entries in every field. Every number in Help, in the quiz and on the opening page, worked out again.
- **`verify/verify_DamagesLab_beta_ver01.py`**: 23 checks, 0 failed. Names, 499 pages at the calculator's measured letter widths, message boxes, contrast, and 60 random students with 24,060 taps, keys and typed numbers.
- **The gate**: steps 2, 3 and 5 pass. **Steps 1 and 4 have not been run**, and neither has the usual monkey test of 1,000 runs. They need hp-prime-kit, which was not on the computer.
- **The Virtual Calculator, a G1, a G2, an iPhone or iPad: not run.** The steps are in [`verify/damageslab_ver01/calculator_check.md`](../../verify/damageslab_ver01/calculator_check.md). So there is no checked file yet.

## Faults that the checks found, mended before this version

1. With a discount rate of 0%, the bank page could show interest of −$1, from rounding.
2. The page for FinanceLab promised cents that FinanceLab does not show for very large amounts.
3. That page ran over its footer when the payments fall in the middle of the year.
4. A quiz reason said $749,917 where the answer is $749,919.
5. A parameter was named `roW`, which the calculator reads as ROW.

## For ChatGPT, who copyedits the wording

All of the words are new. Help and the quiz are in `verify/damageslab_ver01/words.py`, in plain sentences. The other screens are in `verify/damageslab_ver01/DamagesLab_template.txt`, in the lines with `djWr`, `djSay`, `TEXTOUT_P`, `djCell` and `djMsg`. These carry the most weight:

- The opening page (`djWelcome`).
- The first page's two labels, "Pay growth: the raise each year" and "Discount rate: the interest money can earn".
- The page of the experts (`djExDr`), above all "Both did the arithmetic right. They chose different rates."
- Help 5, on inflation, and Help 7, on the courts.
- The six questions of the quiz and their reasons.

A line on a page holds about 58 letters. After a change, `python3 verify/damageslab_ver01/make_damageslab.py` writes the program again and wraps the text, and the test says whether a number was changed by mistake.

## Left alone, because round 141 has them locked

`programs/`, the starter pack, the Prime Loader, `candidates/README.md`, the front README, `verify/README.md` and the results table of the standard. They need a line for DamagesLab later.
