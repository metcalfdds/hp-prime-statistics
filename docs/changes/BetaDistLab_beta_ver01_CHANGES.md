# BetaDistLab beta ver01: a new candidate for Volume IV (24 December 2026)

*Round 140. Roger, 24 December 2026, asked "Do you want me to build BetaDistLab for Volume IV from ChatGPT's note in the BUS, starting with the overlap review of the existing programs?": "Yes".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the idea, the direction and the decisions are the author's; the teaching design was written with ChatGPT (OpenAI); the program, the reading of the sources and the checks were done with Claude (Anthropic).*

BetaDistLab is a candidate (`candidates/README.md`). It is not one of the 65 *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. It goes into `programs/` in a round of its own after Roger has run it on a calculator and says so. Since 25 December 2026 [beta ver02](BetaDistLab_beta_ver02_CHANGES.md), the same math in other words, stands in its place there, and beta ver01 is kept in `verify/round140/`.

## What it is

Test scores have a lowest and a highest value. The normal curve has neither, so it puts some people at scores that the test cannot give. A beta curve ends where the scale ends. The program fits a beta curve to the same mean and SD, draws both curves on one scale, and shows how the choice of model changes one answer: what proportion of people score at or below a cutoff?

It opens with the GRE verbal scores of 1975–76 (scale 200 to 800, mean 492, SD 127) and a cutoff of 700. The normal curve says 0.9493 at or below 700, the beta curve 0.9477, and the normal curve puts 184 of 10,000 people off the scale. For a made-up quiz of 20 points with most scores near the top, the two models are far apart: 0.7282 and 0.6359 at or below 18, and the normal curve puts 1,341 of 10,000 people off the scale.

| Page | What it shows |
|---|---|
| **The main page** | Both curves on one scale, with the part of the normal curve that lies off the scale shaded light red. A table gives P(X ≤ c), P(X > c) and the proportion off the scale for each model. The arrow keys and a finger move the cutoff. **CDF** turns the picture into the two cumulative curves. |
| **Preset** and **Set** | Five examples (GRE verbal, GRE quantitative, GRE combined, an IQ test's limits, a made-up quiz), or the student's own lowest score, highest score, mean, SD and cutoff. |
| **Math** | The method of moments, step by step, with the numbers on the screen: t, a and b, a check that gives back the mean and the SD, and the largest SD that any curve on this scale can have. |
| **Percentiles** | Nine percentiles, from 0.1% to 99.9%, by both models. A red star marks each percentile of the normal curve that is a score the test cannot give. |
| **Number-correct scores** | A test of n questions with a mean and an SD. The binomial model (every student has the same chance p) beside the beta-binomial (p differs from student to student). For a made-up test of 40 questions, mean 26 and SD 7.5, P(X ≥ 32) is 0.0303 by the binomial and 0.2646 by the beta-binomial. |
| **Floor and ceiling** | A normal model of ability, and a test that reports nothing below a floor or above a ceiling. Three views: no limits; **censored** (everyone beyond a limit is piled up on it); **truncated** (everyone beyond a limit is left out). With limits 70 and 130 on a mean of 100 and an SD of 15, the SD becomes 14.39 censored and 13.19 truncated. |
| **Your own scores** | A made-up quiz of 30 students, or the student's lists (D1 and D2, or C1 and C2). The scores' own cumulative steps are drawn beside both models, with the largest gap between the steps and each curve. |

There are 11 help pages. `BD_VALS` in Home holds a, b, the two proportions at or below the cutoff, and the proportion that the normal curve puts off the scale.

**It says plainly that every number is an estimate from a model, not a published norm.** The sentence is on the opening page, under the main page's table, on the page of percentiles and in the help. Help page 11 says what the program cannot tell: which model is right, a test's real percentile ranks, or anything about one person's score. The page Floor and ceiling says that a test's limits are not the limits of ability.

## The method

The scale runs from L to U, the mean is m and the SD is s.

- **The beta curve, by the method of moments:** t = (m − L)(U − m)/s² − 1, a = t (m − L)/(U − L), b = t (U − m)/(U − L). A beta curve exists only when s² is below (m − L)(U − m).
- **P(X ≤ c) by the beta curve** is the regularized incomplete beta function at (c − L)/(U − L), by the continued fraction of *Numerical Recipes* 6.4 with the log-gamma of Lanczos. Both are written out in the program, as StatDist and AnovaLab carry them; the calculator's own log-gamma is in the CAS only.
- **P(X ≤ c) by the normal curve** is `NORMALD_CDF`. An upper tail is the lower tail of the mirror point, never 1 minus a lower tail.
- **Number-correct scores:** the binomial has p = M/n. The beta-binomial takes the share of the spread that comes from students differing, r = (S²/(n p (1 − p)) − 1)/(n − 1), and from it a + b = 1/r − 1. Its terms are built one from the last, with no factorials.
- **Floor and ceiling:** the truncated mean and variance of a normal curve by the usual formulas in φ and Φ; the censored variance as a sum of squares around the censored mean, with no subtraction.
- **Your own scores:** the mean, the SD with (n − 1), and the largest gap between the scores' own CDF and each model's, taken just before and on each score.

The formulas are in the program's header.

## What is a choice, and where the program departs from the note in the BUS

- **The combined GRE scores use an SD of 233.35**, the two decimals that the screen keeps. The note's 233.348666 gives 0.934190 at or below 1,360, and 233.35 gives 0.934188. The screen shows 0.9342 for both. Help page 10 says that no source gives this SD and that it assumes a correlation of 0.55.
- **The beta-binomial uses the plain beta from 0 to 1.** Lord's model (1964) has four parameters. Only the abstract of Lord's bulletin was read, and the header says so.
- **The page of your own scores describes; it does not test.** It gives the largest gap for each model and no *p*-value.
- **The limits of the form:** scores from −99,999 to 99,999, kept to two decimals; a mean at least 1% of the range inside each end; an SD from 1% of the range up to ((m − L)(U − m)/1.01)^0.5. Below the lower limit a and b pass 2,500 and the arithmetic gets slow. Above the upper limit no beta curve exists.
- **The IQ example uses 40 and 160**, the minimum and the maximum in the NIH data dictionary for the WAIS-IV full scale score. The same entry's note speaks of z scores from −3 to 3, which would be 55 to 145.
- **Two examples are additions:** the made-up quiz of 30 students (the fifth example) and the made-up test of 40 questions.
- **The page Math shows as many decimals as its own arithmetic needs.** Three do for the GRE verbal scores. A scale 100,000 wide can need nine.

Screen wording that is new and waits for ChatGPT's reading is listed in the round's note in the BUS. Every text of every page, menu, form and message box is in `verify/round140/screen_wording.md`.

## The sources

Every fact was read in the source itself (`verify/round140/source_facts.json`).

- National Center for Education Statistics. *Digest of Education Statistics 2021*, Table 327.10: the GRE general test of the academic year ending 1976, 299,292 takers, verbal 492 (SD 127), quantitative 510 (SD 138).
- Lord, F. M. (1964). *True-score theory: The four-parameter beta model with binomial errors* (Research Bulletin RB-64-06). Educational Testing Service. Its abstract only.
- National Institutes of Health, Parkinson's Disease Biomarkers Program. Data dictionary, WAIS-IV full scale composite score (version 1.2): mean 100, SD 15, minimum 40, maximum 160.
- Press, W. H., and others. *Numerical Recipes*, section 6.4, for the continued fraction (as StatDist and AnovaLab already carry it).

## Checks

- **The overlap review** came first, as the note asked: nothing like it among the 65 programs or in the collection of 936 programs by others.
- **A prototype** in a model of the calculator's 12 digits, before any PPL was written: the incomplete beta is within 6.8E-08 of SciPy in 4,000 random cases (`verify/round140/prototype_12_digits.py`).
- **The gate**: PASS (`verify/round140/gate_output.txt`). The case scan found nothing, the names of its 82 routines clash with no other program's, and the scan of screen texts found nothing against the rules.
- **`verify/verify_BetaDistLab_beta_ver01.py`**: 79 checks, 0 failed. Every number on every page is compared with SciPy: 1,500 beta curves, 7,500 cutoffs, 501 tests of number-correct scores, 406 models with a floor and a ceiling, 301 sets of scores. The three benchmarks of the note come out: 0.947726, 0.834578 and 0.934190. Every key, every Cancel, every refusal and every list that cannot be used is driven, and 1,500 random forms are checked against the rules written out a second time in Python.
- **The four-point standard**, `verify/standard/tests/test_BetaDistLab.py`: 178 checks, 0 failed, in the second runner. It works the pages out again from the numbers that they show.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The widest lines** (`verify/round140/widest_lines.py`): with the longest numbers that the forms take, 592 texts on 109 screens, none over another and none off the screen. The widest line of the main page is 304 pixels of 310.
- **The decimals of the page Math** (`verify/round140/digits12.py`): over 20,005 scales, in 12 digits and in 16, the page's arithmetic always comes out as shown.
- **The Virtual Calculator**: Check says "No errors in the program". Every page, every form, every refusal and all 11 help pages were seen on its screen, 107 pictures in all, and the checked file runs on a factory-clean calculator with no Check (`verify/round140/calculator_check.md`).
- **Time**: on the Virtual Calculator every page is there at once. By a count of its statements, the CDF view takes about 4 seconds on a G1 and the page of percentiles 3 to 15 seconds, so each shows a box first. No calculator has timed it yet.

## Faults that the checks found, mended before this version

Each has a saved test.

1. **Two proportions of one row did not add up to 1 on the screen.** With 2 questions, a mean of 0.69, an SD of 0.68 and a cutoff of 1, the row read 0.5658 and 0.4343, because both numbers end on a half. The second is now 1 minus the first as written. The four-point standard found it.
2. **A very small a or b read 0.000**, which no beta curve can have: "Beta(0.020, 0.000)". Such a number now gets more decimals, until two digits that count show: 0.00021. The Virtual Calculator showed it.
3. **With those decimals the main page's last line could pass the right edge** (316 pixels of 310). The line now has three shorter endings. The widest-lines script found it.
4. **A local variable was named `maP`**, which the calculator reads as its own command `map`. The gate found it.

## Device checklist (what to look at first on a calculator)

1. The opening page: "BetaDistLab", "beta ver01", and the red sentence that every number is an estimate from a model.
2. The main page: two curves, the table, 0.9493 and 0.9477. Left and Right move the cutoff by 10; Up and Down by 50.
3. **CDF**: a box says that it is working. **Time it on a G1** (about 4 seconds expected).
4. Preset, each of the five examples. Set, with a number that is out of range: a sentence says why, and nothing changes.
5. Math: the check line gives back the mean and the SD.
6. Menu, Percentiles: **time it on a G1** (3 to 15 seconds expected). The red stars.
7. Menu, Number-correct scores: the bars and the blue line. Set, Reset.
8. Menu, Floor and ceiling: View three times, Narrow, Widen.
9. Menu, Your own scores, Data, with your own lists in D1 and D2.
10. Help, all 11 pages. Quit, and `BD_VALS` in Home.

## Unresolved

- Not run on a G1, a G2, an iPhone or an iPad.
- The two times above are counts of statements, not measurements.
- The text of Volume IV does not mention the program yet. That is ChatGPT's part.
- The screen wording is Claude's first draft from the note. ChatGPT has not read it yet.
