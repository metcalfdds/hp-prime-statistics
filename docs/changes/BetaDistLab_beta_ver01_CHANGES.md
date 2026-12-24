# BetaDistLab beta ver01: a new candidate for Volume IV (24 December 2026)

*Round 140. Roger, 24 December 2026, asked in the Claude session whether BetaDistLab should be built for Volume IV from ChatGPT's note of that day, starting with a review of the existing programs: "Yes". The yes covers building and testing the program as a candidate. It does not cover the website, the student downloads or the books.*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the idea, the direction and the decisions are the author's; the teaching design was written with ChatGPT (OpenAI); the program, the reading of the sources and the checks were done with Claude (Anthropic).*

BetaDistLab is a candidate (`candidates/README.md`). It is not one of the 65 *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. It goes into `programs/` in a round of its own after Roger has run it on a calculator and says so.

## What it is

Can a normal curve fit scores that have a lowest and a highest possible value? The program fits two curves to the same mean and SD: a normal curve, which has no ends, and a beta curve, which lives between the lowest and the highest score. It shades in red the part of the normal curve that lies where no score can be, and it gives the percent of scores at or below a cutoff, and above it, under each curve. A finger drags the cutoff across the plot.

| Page | What it shows |
|---|---|
| **The two curves** (the main page) | The normal curve (blue), the beta curve (green), the cutoff (orange), and in red the normal curve's part outside the scale. Seven lines of words: the scale, the mean and the SD; the beta curve's two shapes; the percent at or below the cutoff and above it under each curve; the percent of the normal curve outside the scale; and a reminder that these are a model's estimates. **CDF** shows the same two curves as running totals from 0% to 100%. |
| **Preset** | GRE verbal, 1975-76 (200 to 800, mean 492, SD 127, cutoff 700); GRE quantitative, 1975-76 (mean 510, SD 138, cutoff 660); GRE V + Q with an assumed correlation of 0.55 (400 to 1,600, mean 1,002, SD 233.35, cutoff 1,360); an IQ scale with an example test from 40 to 160 (mean 100, SD 15, cutoff 130); and an easy quiz with made-up numbers (0 to 100, mean 85, SD 12, cutoff 90). |
| **Edit** | The lowest and the highest score, the mean, the SD and the cutoff. A number outside its limits is refused with a sentence that gives the limits, nothing changes, and the form comes back. |
| **Items** (number-correct scores) | A test of 5 to 60 items with a mean and an SD. Blue bars: the binomial model, in which every student has the same probability *p* of answering an item correctly. Green bars: the beta-binomial model, in which each student has a *p* of their own. The page gives the probability of a score at the cutoff or above, and below it, under each model. |
| **Floor and ceiling** (from the menu) | Ability modeled as a normal curve with mean 100 and SD 15, and an example test that reports scores only from a floor to a ceiling. **Censored**: the people beyond a limit are reported at the limit (an orange bar). **Truncated**: they are left out, and green is the curve of the scores that remain. The page gives the percent of people beyond each limit and the mean and SD of the scores either way. A finger drags a limit. |
| **Your own scores** (from the menu) | 2 to 1,000 scores in list D1. Their mean and their sample SD become the two curves' own, the page counts the scores at or below the cutoff, and CDF draws them as black steps. |

There are a first Help page on how to read the result and six more help pages. `BD_VALS` in Home holds the lowest and the highest score, the mean, the SD, the cutoff, the two shapes, the normal and the beta proportions at or below the cutoff, and the normal proportion outside the scale.

**It says plainly that every percent is an estimate from a model**, not a count of real scores and not a historical percentile rank: on the opening page, on the last line of the main page, in the note after a preset, on the first Help page and on help page 3. Help page 5 says that the range of a test is not the range of ability, and that the far tails of a normal curve are a model's guess.

## The review of the existing programs, done first

ChatGPT's note asked for a review of the existing programs for overlap before any code. `verify/round140/README.md` has it in full. In short:

| Program | What it does with a beta curve | Why BetaDistLab is not a copy of it |
|---|---|---|
| StatDist | Beta(α, β) from 0 to 1 is one of its 27 families: density, areas, quantiles | No scale from a lowest to a highest score, no fit from a mean and SD, nothing beside a normal curve |
| BayesLab, ErrorRate | A beta curve as the prior and posterior of a proportion | Bayesian updating, not a model of scores |
| DrugSampLab | The beta-binomial for the untested units of a seizure (Aitken, 1999) | A sampling question in forensic chemistry |
| NormExplorer, Norm3 | Areas under a normal curve | No bounds, no second model |
| SurvLab | Censored survival times | Kaplan-Meier, not a test's floor and ceiling |

Among the programs by other authors in Roger's collection (`D:\HP-Prime\Community_Library`), one library of distribution functions has a beta density and a beta CDF from 0 to 1 as plain functions. No program there fits a bounded scale, compares it with a normal curve, or treats number-correct scores or a floor and a ceiling.

BetaDistLab uses StatDist's own incomplete beta (its continued fraction, its logarithms and its log-gamma), word for word under the letters `bd`, and the fleet's small helpers.

## The method

The scores run from L to U, and W = (U − L). With m = (mean − L) / W and v = (SD / W)², the method of moments gives t = m (1 − m) / v − 1, a = m t and b = (1 − m) t. A beta curve with those shapes, stretched from L to U, has the same mean and the same SD. Its part at or below a score c is the regularized incomplete beta at (c − L) / W. The smaller of the two parts is worked out directly and the other is 1 minus it. The normal curve's upper part is the lower part of its mirror image, never 1 − CDF.

Number-correct scores: with *p* = mean / n and r = (SD² / (n p (1 − p)) − 1) / (n − 1), the students' *p* follows Beta(a, b) with a + b = 1 / r − 1, a = p (a + b) and b = (1 − p)(a + b). Each list of probabilities is built from positive terms, each from the one before it.

Floor and ceiling: the truncated and the censored mean and SD of a normal curve, by the formulas in the program's header, worked out in z units.

## Choices that Roger may want to change

Each is named on the screen or on a help page (help pages 2 and 6), as the four-point standard asks. They are this program's own, and they are his to change.

| Choice | Why |
|---|---|
| Every number of the main form is kept to 2 decimals, and the page says so when a typed number had more | So that the numbers on the page are the numbers used |
| L from −1,000 to 9,999; U at least 1 above L and at most 10,000 | Test scores; the lines of the page fit at their widest |
| The mean at least 1% of W inside each end | Closer to an end the beta curve is a spike that the page cannot draw |
| The SD from 1% of W up to 90% of the largest SD that the mean allows | Below it the shapes pass 2,499; above it the curve is all at the two ends |
| The cutoff inside the plot's window, from L − W/5 to U + W/5 | So that the orange line is on the page |
| Items: 5 to 60; *p* from 0.05 to 0.95; r from 0.01 to 0.9 | 61 bars fit the plot; an SD at or below the binomial model's own has no beta-binomial |
| Floor 40 to 95, ceiling 105 to 160, whole numbers; ability fixed at mean 100 and SD 15 | An illustration; ChatGPT's note gave 40 and 160 as the example |
| Own scores: 2 to 1,000, the sample SD with (n − 1) | About 2.4 seconds on a G1 at 1,000 scores |
| Percents with 2 decimals; "under 0.01%" and "over 99.99%" where 2 decimals would print 0 or 100; 4 decimals for a small percent on the floor page | A proportion that is not 0 never prints as 0% |
| The orange bar of a censored limit: 4 pixels for each 1% | A point of probability has no height on the curve's scale; help page 6 says so |

## Where the program departs from ChatGPT's note, for ChatGPT's review

1. **The V + Q preset's SD is 233.35**, on the screen and in the arithmetic, where the note has 233.348666, because the form keeps 2 decimals. The beta proportion at 1,360 is then 0.934188 where the note's benchmark is 0.934190. The routine itself gives 0.934190 with the note's SD (the verify script, A1), and the screen shows 93.42% either way.
2. **A fifth preset was added: an easy quiz with made-up numbers** (0 to 100, mean 85, SD 12). The normal curve then puts 10.56% of scores above 100, which a student sees at once. The page calls it made-up. It is ChatGPT's to keep or strike.
3. **The program names no real IQ test.** The NIH page for the WAIS-IV limits that the note cites could not be read here (the fetch service's limit for that site), and the publisher's page gives no range in numbers. So the third page speaks of "this example test", with 40 and 160 at the start. The note's caution is on the page and in help: the range of the test is not the range of ability, and far tails are a model's guess.
4. **The student's own data are raw scores in D1 only.** A second list of frequencies is not read. The scores are drawn in the CDF view as steps; the view of the curves has no histogram.
5. **The beta-binomial page has its own test**: items, mean, SD and cutoff, with made-up numbers at the start (40 items, mean 26, SD 6.5, cutoff 32), marked "(Made-up numbers.)". It is the simplest case of Lord's (1964) model: a beta curve from 0 to 1, not his four-parameter one. Only the title and the abstract of Lord's report were read.
6. **The floor-and-ceiling page keeps ability at mean 100 and SD 15.** The student changes the two limits, by the form or by a finger, and switches between censored and truncated.
7. **All the wording on the screens is Claude's first draft**, written to the first-run standard of 23 December: the opening page asks the question, names the supplied example, and says what to read. Every text is in `verify/round140/screen_wording.md`, page by page, for copyediting.

## Checks

| Check | Result |
|---|---|
| The gate (`tools/ppl_gate_v1e.py`) | PASS (`verify/round140/gate_output.txt`); `case_scan_v3 --strict` finds nothing; `fleet_names_v2` over `programs/` and `candidates/`: 66 files, 0 collisions |
| `verify/verify_BetaDistLab_beta_ver01.py` | 56 checks, 0 failed, before the checked file exists (`--no-zip`) (its saved output is beside it). The three benchmark values of the note; the beta curve's two parts against SciPy at 1,500 points over every shape the form allows, and in a model of the calculator's 12 digits against mpmath at 420 points; the form's limits in exact hundredths; the number-correct scores against SciPy's binomial and beta-binomial for 500 tests; the floor and the ceiling against SciPy's truncated normal and a numerical integral for 1,200 pairs of limits; each page as drawn, line by line and column by column; every soft key, menu item, Cancel, refusal, drag and arrow key; the layout |
| The four-point standard, second runner (`verify/standard/tests/test_BetaDistLab.py`) | 187 checks, 0 failed |
| The monkey test (`tools/monkey_v1b.py`, 1,000 runs with random lists) | 1,000 of 1,000 OK (`verify/monkey_BetaDistLab_beta_ver01_output.txt`) |
| `tools/screen_text_v1.py` | 0 places against the rules |
| The Virtual Calculator 2.4.2 | **Not yet.** In the cloud workspace HP's installer opens its licence dialog at the first start, and that click waits for Roger's yes (asked on 24 December 2026). So the program has no checked file yet, and the verify script was run with `--no-zip`. |

**Time on a G1**, by a count of the statements at 0.17 ms each (a floor): a new fit with its page 0.5 second; the running totals 1.0 second, and 2.4 seconds with 1,000 scores of the student's; one step of a dragged cutoff 0.1 second; either other page 0.3 second.

## Device checklist (least risky first)

1. Program Catalog: move the highlight to `BetaDistLab_beta_ver01` with the up and down arrow keys and tap **Run**. (A tap on the name opens the program's text; press Esc, then tap Run.) The opening page shows; any key starts.
2. The main page shows GRE verbal, 1975-76: "At or below 700: normal 94.93%, beta 94.77%", "Normal curve outside 200 to 800 (red): 1.84%."
3. Drag a finger across the plot: the orange line follows in steps of 5, and the two lines of percents change with it. The left and right arrow keys move it one step.
4. **CDF**, then **Curves**: the running totals and back. Is the wait acceptable?
5. **Preset**, each of the five in turn. The easy quiz shows a large red area on the right: 10.56%.
6. **Edit**: type 0, 100, 50, 10, 60 and OK. Then type an SD of 60: the refusal names the limits, and the form comes back. Cancel.
7. **Items**: the bars; drag the orange line; **Edit** with 20, 12, 4, 15; **Back**.
8. **Menu**, Floor and ceiling: **Edit** with 40 and 130: "Above 130: 2.28%", an orange bar at 130. **Trunc**: a green curve. Drag a limit. **Back**.
9. **Menu**, Your own scores, with a few scores between 200 and 800 in D1 (the GRE verbal preset first), then **CDF**: black steps.
10. **Help**: the first page, then six pages with the right arrow; Esc.
11. Esc on the main page: the box shows the returned line whole, and `BD_VALS` in Home is a list of ten.
12. On a G1: how long do the first page, CDF, and a drag take? Does the line follow the finger?

## Not done, and not known

- **It has not been Checked or run on the Virtual Calculator yet** (see the table above). Until it has, nothing here is evidence from a calculator, and the candidate is not finished.
- It has not run on a G1, a G2, an iPhone or an iPad.
- The NIH page on the WAIS-IV limits was not read (see departure 3).
- Lord's report itself was not read, only its title and abstract.
- The website, the student downloads, the books and the count of programs are unchanged. The text about the program in Volume IV is ChatGPT's.
