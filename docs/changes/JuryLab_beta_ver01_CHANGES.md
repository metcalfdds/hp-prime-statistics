# JuryLab beta ver01: would random picking do this? (25 December 2026)

*The second of the five court statistics programs for Volume III in Gemini's plan of 25 December 2026. Roger, 25 December 2026: "Start the other four".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the plan for the five programs was written with Gemini (Google); the design of the pages, the program, the reading of the sources and the checks were done with Claude (Anthropic).*

JuryLab is a candidate for Volume III (`candidates/README.md`). It is not one of the *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. **It has run in simulation on a PC only.** It has not been Checked or run on the Virtual Calculator, a G1, a G2 or an iPhone or iPad.

## What it teaches

A jury is made in three steps. The court calls a pool, the lawyers strike some of the eligible people, and the rest can sit on the jury. At each step JuryLab asks one question: if this had been done at random, how often would it come out this way?

| Page | What the student does and sees |
|---|---|
| **Pool** (first page) | A made-up county where half of the adults are women, and a pool of 60 with 21 women. The people are drawn. The number to expect, the two percents, and the probability of 21 or fewer. |
| **Strikes** | 36 eligible people, 10 strikes, 7 of them on women. Those struck have a red X. |
| **Jury** | 12 people, 3 of them women, against the 36 eligible. |
| **Deal** | Picks at random, 1, 100 or 500 times at a tap, up to 5,000. The bars grow beside the exact numbers. |
| **How It Is Worked Out** | The gap in percentage points (absolute disparity) and as a part (comparative disparity), or the two rates and their ratio; the exact probability of the number, of its side, and of both sides. |
| **Cases** | Whitus v. Georgia (1967), J.E.B. v. Alabama (1994), Miller-El v. Dretke (2005), Berghuis v. Smith (2010) and Flowers v. Mississippi (2019), each with a page on what happened and what the Court decided. |
| **Quiz** | Six statements to sort: OK, or it goes too far. Three of each, in a new order each time. |
| **Help** | 10 pages, with what judges do with such a number, what the lab leaves out, where to go next, and the sources. |

Up and Down change the real number on any page, and a form takes the student's own numbers. `JB_VALS` in Home keeps the step, the real number, how many were picked, the number to expect, the probability, the deals and the quiz score.

**Every main page says what its number cannot show.** The strikes page says, "This cannot show why anyone was struck. Ask for the reasons."

## The design, and what was chosen

Gemini's plan has one line for JuryLab: "Venire vs. seated jury representation and peremptory-strike disparities (hypergeometric / Fisher's exact, disparity ratios, and 'deal 500 juries at random')". No longer design was in Drive on 25 December, so these choices are ours, for Roger to change:

1. **Three steps and not two.** The pool against the community comes first, because the law asks for a fair pool and does not ask for a jury that mirrors the community (*Taylor v. Louisiana*, 1975).
2. **The first example is about women in a made-up county.** The real cases about race are one tap further, each with its own page.
3. **"Unusual" is below 5% and "very unusual" below 1%.** The page shows the limit beside the word, and Help says that we chose them.
4. **One side first.** The page adds the numbers on the side where the real one fell. Both sides stand on the page of the math.
5. **No standard deviations and no 80% rule.** They belong to DisparityLab. *Castaneda v. Partida* stays in FitCheck and BayesLab, and Help points to FitCheck.
6. **No comparison of 6 and 12 jurors.** It is a different question and would make the program longer.

## The math

- **Pool:** the binomial distribution, because the community is much larger than the pool.
- **Strikes and jury:** the hypergeometric distribution. The probability is one side of Fisher's exact test.
- **Both sides:** every number that is no more probable than the real one is added, as R's `binom.test` and `fisher.test` do.

| Case | Real number | One side |
|---|---|---|
| Whitus | 7 of 90, community 27% | 0.00045% |
| J.E.B., strikes | 9 of 10 on men, 10 men among 33 | 0.00025% |
| Miller-El, strikes | 10 of 14 on Black people, 11 among 42 | 0.00066% |
| Miller-El, jury | 1 of 12 | 9.7% |
| Berghuis | 3 of 100, community 7.28% | 6.1% |
| Flowers, strikes | 5 of 6 on Black people, 6 among 26 | 0.053% |
| Flowers, jury | 1 of 12 | 11.7% |

In *Miller-El* and *Flowers* the jury alone is not unusual, but the strikes are. A help page is about that.

## Four places for Roger to look at

1. **The Court's number in *Whitus*.** Footnote 2 gives .000006 for 7 of 90 at 27%. The exact binomial gives .0000045 for 7 or fewer and .0000035 for exactly 7. The case page says that the two differ and that we cannot say why. The article that the footnote cites (Finkelstein, 1966) could not be opened.
2. **Berghuis.** The opinion gives a panel of "between 60 and 100" people with "at most" 3 African Americans. The lab uses 3 of 100 and says so. *Corrected on 25 December 2026, after ChatGPT's review: this note and the case page of beta ver01 called it "the widest gap" that the numbers allow. It is not, because "at most 3" also allows fewer than 3. Beta ver02 calls it one example.*
3. **Miller-El.** The sum of 42 eligible people (11 and 31) and the jury of 12 are ours. The case page says that we take a jury of 12.
4. **J.E.B.** No opinion says how many people sat on the jury, so that step has no numbers.

## The sources, and how much of each was read

The opinions were read on 25 December 2026 through a web reading tool, which returns short passages and not the printed page. **Please have somebody hold the case pages against the opinions before a class relies on them.** What was taken from each is in `verify/jurylab_ver01/source_facts.json`. Only passages were read of *Whitus*, *Taylor*, *Duren*, *Batson*, *J.E.B.*, *Miller-El* (both), *Berghuis* and *Flowers*, and the ends of three long opinions (*Batson*, *Miller-El v. Dretke* and *Flowers*) were not read at all. Volume III, Draft 28a, has no section on jury selection yet. Its Chapter 11 has the hypergeometric distribution.

## Checks, all in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_JuryLab.py`: 105 checks, 0 failed. 1,128 pools, strikes and juries against exact fractions, and a part of them again with 12-digit numbers; every number and sentence of the main page and of the math for the cases, 61 sets of typed numbers and 72 steps of the arrow keys; 20,000 deals for each of 13 settings, and the far ends with 200,000; unusual entries in every field; 21 quizzes.
- **`verify/verify_JuryLab_beta_ver01.py`**: 24 checks, 0 failed. Names, layout at the calculator's measured letter widths, message boxes, contrast on the tinted boxes, the time that dealing takes by count, and 60 random students with 24,060 taps, keys and typed numbers.
- **The gate**: steps 2, 3 and 5 pass. **Steps 1 and 4 have not been run**, and neither has the usual monkey test of 1,000 runs. They need hp-prime-kit, which was not on the computer.
- **The Virtual Calculator, a G1, a G2, an iPhone or iPad: not run.** The steps are in [`verify/jurylab_ver01/calculator_check.md`](../../verify/jurylab_ver01/calculator_check.md). So there is no checked file yet.

## Faults that the checks found, mended before this version

1. The page about *Berghuis* said "about 7% of the time". The number is 6.1%, and it says 6% now.
2. Four short names clashed with commands of the calculator (CAS, CAT, DET and INV).
3. The page of deals was called by a routine that stood above it.
4. Four lines were too wide at the largest numbers, and the line returned to Home took six lines in one case.
5. "Unusual" was decided on the exact number and not on the rounded one that the page shows.

## For ChatGPT, who copyedits the wording

All of the words are new. Help, the case pages and the quiz are in `verify/jurylab_ver01/words.py`, in plain sentences. The other screens are in `verify/jurylab_ver01/JuryLab_template.txt`, in the lines with `jbWr`, `jbSay`, `TEXTOUT_P` and `jbMsg`. These carry the most weight:

- The opening page (`jbWelcome`).
- The answer box and the red line under it on the three main pages (`jbBox`, `jbDraw`).
- The six case pages, above all what the Court decided.
- Help 4, "What It Cannot Show", and Help 7, "What Judges Do With It".
- The six statements of the quiz and their reasons.

A line on a page holds about 58 letters, and a statement takes at most three lines. After a change, `python3 verify/jurylab_ver01/make_jurylab.py` writes the program again and wraps the text. The saved tests check the numbers that the words quote.

## Left alone, because round 141 has them locked

`programs/`, the starter pack, the Prime Loader, `candidates/README.md`, the front README, `verify/README.md` and the results table of the standard. They need a line for JuryLab later.
