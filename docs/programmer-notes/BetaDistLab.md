# BetaDistLab: notes for programmers

`programs/BetaDistLab_beta_ver04.txt`. PPL only. One exported routine, `BetaDistLab()`, one exported list, `BD_VALS`, and 81 private routines, all named `bd...`.

It is a program of Volume IV: written and checked on 24 December 2026 (round 140), given ChatGPT's wording on 25 December (beta ver02, the same math), and taken into `programs/` on 28 December 2026 (round 143; Roger: "Put them all in please"), before a real calculator had run it. The last parts of this page, its history and its tests, were written by hand while it was a candidate.

## What it does

Test scores have a lowest and a highest value. The normal curve has neither. BetaDistLab fits a beta curve to the same mean and SD, draws both on one scale, and shows how the choice of model changes the proportion of people at or below a cutoff.

- **The main page:** both curves, or both cumulative curves, a cutoff that the arrows and a finger move, and a table with both tails for each model and the proportion that the normal curve puts off the scale.
- **Five examples** (two sets of GRE scores from 1975–76, their sum, an IQ test's limits, a made-up quiz) and a form for the student's own scale, mean, SD, and cutoff.
- **Math** works the fit out step by step. **Percentiles** gives nine for each model.
- **Number-correct scores** compares the binomial with the beta-binomial. **Floor and ceiling** shows what censoring and truncation do to a normal model. **Your own scores** draws a list's own cumulative steps beside both models.
- It leaves `BD_VALS` in Home: a, b, the two proportions at or below the cutoff, and the proportion off the scale.

## How it is built

- **State is in file-level variables, in blocks.** The scale and the scores; the fitted curve; the test of n questions; the floor and the ceiling; the student's scores. Each page reads its block and draws. A second run starts as the first one did, because `bdInit` sets every block.
- **One routine for each number, and every page calls it.** `bdBLow` and `bdBUp` are the two tails of the beta curve, `bdNLow` and `bdNUp` those of the normal curve, `bdOut` the proportion off the scale. The table, the picture, `BD_VALS` and the returned line cannot disagree.
- **The incomplete beta is written out** (`bdBInc`, with `bdBCF` and `bdLGam`): the continued fraction of *Numerical Recipes* 6.4 and Lanczos's log-gamma, as StatDist and AnovaLab carry them. `LNGAMMA` is a command of the CAS only.
- **The fit is three lines** (`bdFitAB`): t = (m − L)(U − m)/s² − 1, a = t (m − L)/(U − L), b = t (U − m)/(U − L).
- **The curves are drawn once into `G2`** (`bdMkCurve`, `bdMkCdf`) and kept until the scale or the scores change. Moving the cutoff copies the picture, draws one green line, and writes the table again, so an arrow key answers at once.
- **The percentiles are kept too.** The beta ones come from Newton's steps (`bdBQ`), started at the normal curve's percentile and held inside a bracket: a step that would leave the bracket goes to its middle.
- **The beta-binomial's terms are built one from the last** (`bdNcFit`): P(k + 1) = P(k) (n − k)(k + a)/((k + 1)(n − k − 1 + b)). No factorials and no gamma function.
- **Text is placed by its measured width.** `bdTW` adds up the pixel widths that GlyphProbe measured on the Virtual Calculator, so a table with −99,999.99 in it still lines up.
- **The student's lists are read, never written.** `bdRead` takes `D1` and `D2` or `C1` and `C2` from the two statistics apps, asks `TYPE` before it compares anything with a number, and leaves all four as they were.

## Decisions, and why

- **Numbers are kept to two decimals, as the screen shows them.** A typed 233.348666 becomes 233.35, and the curve is fitted to 233.35. A student who does the arithmetic with the numbers on the screen gets the answer on the screen.
- **The form has limits, and each has a reason.** The mean stays 1% of the range inside each end. The SD goes from 1% of the range (below that, a and b pass 2,500 and the continued fraction gets slow) up to ((m − L)(U − m)/1.01)^0.5 (above ((m − L)(U − m))^0.5 no beta curve exists; the 1.01 keeps a + b at 0.01 or more). A refusal names the range.
- **A probability that is not 0 or 1 never reads 0 or 1.** "< 0.0001" and "> 0.9999" stand for the far tails. The beta curve's exact 0 below the lowest score and exact 1 at the highest read "0" and "1".
- **No tail is 1 minus another tail.** The normal curve's upper tail is the lower tail of the mirror point. The beta curve's upper tail is worked out from the other end of the scale.
- **The arrows' step is 1, 2, or 5 times a power of ten,** the smallest that is at least a 60th of the range: 10 on the GRE scale, 0.5 on a quiz of 20 points.
- **Where a or b is below 1 the curve climbs without limit at an end.** The picture cuts it at 2.5 times the height of the normal curve, and a line under the table says that it rises at one end or at both.
- **A slow page shows a box first.** By a count of its statements, the CDF view (50 incomplete betas) takes about 4 seconds on a G1 and the percentiles 3 to 15.
- **Help opens where the student is.** From the three working pages it opens at that page's own help page (7, 8, or 9 of 11).
- **The page of your own scores does not test.** It gives the largest gap between the scores' own CDF and each curve. With a mean and an SD taken from the same scores, a *p*-value from the usual table would be wrong, so none is shown.
- **The beta-binomial is the plain one.** Lord's model of 1964 has four parameters. The plain beta from 0 to 1 shows the idea, and the header says which one this is.

## What we learned

- **Two numbers that each end on a half do not add up to 1 after rounding.** 0.56575 and 0.43425 read 0.5658 and 0.4343. In a row that shows both parts of one whole, `bdPr2` rounds the first and writes the second as 1 minus the first as written. The four-point standard's test found it, because it adds up what a row shows.
- **A fixed count of decimals can write a number as 0.** With a mean 1% from an end and the largest SD, b is 0.00021, and three decimals gave "0.000", which no beta curve can have. `bdSh` now adds decimals until two digits that count show. The Virtual Calculator showed it; no test had asked for a number that small. Five such forms are in the tests now.
- **A longer number makes a longer line.** The mended line reached 316 pixels of 310. Its three endings were shortened, and the widest-lines script now runs the forms with the smallest a and b.
- **1 − x loses digits near the ends.** With a small a or b, the incomplete beta needs both x and 1 − x to full precision. `bdBInc` takes both from its caller, which knows the distance of a score from each end of the scale exactly.
- **A sum of squares does not cancel.** The censored variance is written as squares around the censored mean. The textbook form is a difference of two large numbers, and it loses digits when a limit lies far out. The proportion between two limits on the same side of the mean is a difference of two small tails, for the same reason.
- **A limit shown at the edge must not be past it.** Widen stops 4.5 SDs from the mean. The stop is rounded inward to two decimals (`bdZLim`), so the form takes every pair of limits that Narrow and Widen leave.
- **A sentence must go by the numbers on the screen.** Whether the curve "rises at one end" is decided by a and b as shown, not by the longer numbers behind them.
- **The page Math chooses its own decimals** (`bdMDig`). It shows t, a, and b with the fewest decimals with which its own lines come out: a and b from the t shown, and the mean and the SD from the a and b shown. Three do for the GRE verbal scores; a scale 100,000 wide can need nine. One more rule was tried and dropped, that a and b as shown add up to the t shown. Two rounded numbers can miss the rounded sum by one in the last place at any count of decimals, so that rule only asked for more. The page says "Before rounding, t = a + b." instead.
- **A PC and the calculator round an exact half differently.** A PC's binary number for 0.56575 lies a hair below it. The tests round in a model of the calculator's 12 decimal digits (Python's `Decimal`) wherever a page's last digit hangs on that.
- **New words are measured like new numbers.** ChatGPT's wording for beta ver02 had been measured line by line before it came. The project's warning came after it and added two lines to the opening page, so nine other lines had to move, and the page was measured again.
- **A name in another case is the same name.** A local variable `maP` is the calculator's own `map`. The gate found it.
- **On the Virtual Calculator:** a menu and a message box are drawn over the Program Catalog, not over the program's page, as in the other programs. The boxes that say "working" were over in 23 to 200 milliseconds there, too quick for a film at 24 milliseconds a look. On a factory-clean calculator, the first tap on Run did nothing for a file that had never been checked, and the second ran it; the checked file ran at the first tap.

## Limits, and what is not done

- Scores from −99,999 to 99,999, to two decimals. 2 to 100 questions. 3 to 100 scores in a list, each counted up to 9,999 times.
- The incomplete beta is within 6.8E-08 of SciPy in a model of the calculator's 12 digits, at its worst, in 4,000 cases (the worst had a near 660 and b near 1,180). The page shows four decimals.
- Not run on a G1, a G2, an iPhone, or an iPad. The times above are counts of statements.
- It cannot say which model is right, and help page 11 says so.

## How long it took

One session of Claude Code on 24 December 2026, about three and a half hours from the first look to the pull request. The times are those of the work files, not of a stopwatch.

- **About half an hour** (09:01 to 09:35) for the overlap review, the prototype of the arithmetic in 12 digits (09:12), and the first whole source through the gate.
- **About an hour and fifty minutes** (to 11:24) for the verify script and the four-point test, the first runs on the Virtual Calculator, and the mending of what they found.
- **About an hour** after that for the whole tour on the Virtual Calculator, played twice at ten minutes each, one comment mended and every check run again on that file, the records and these notes.
- **About three quarters of an hour** more, once the pull request was open (to about 13:00), for the file that lists every screen text, one more build of the program, and every check, the Check on the Virtual Calculator and the whole tour run a third time on that build.

**Beta ver02** took about two hours more on 25 December: a table of the 258 approved texts, a script that puts each one in its line, the tests with their new texts, and the Check and the whole tour on a Virtual Calculator in the cloud.

In the same hours of 24 December the session also played 14 open steps of earlier calculator checks on a second calculator, so the hours are not BetaDistLab's alone.

The teaching design came ready from ChatGPT's note in the BUS, and several helpers came from TankLab and PhotoGramLab. Without those the first half hour would have been longer.

## Its tests

- **`verify/verify_BetaDistLab_beta_ver02.py`** (81 checks, 0 failed; about 300 seconds). It runs the program's own text on a PC, key by key. S, 14 checks of the source. A, 21 checks of the arithmetic and of every number on every page against SciPy. B, 30 checks of behaviour: every key, Cancel, refusal, and list, and 1,500 random forms against the rules written out again in Python. D, 13 checks of the layout of every screen it met. W, 2 checks that the build made the program and that only words differ from beta ver01. Z, the checked file.
- **`verify/standard/tests/test_BetaDistLab.py`** (178 checks, 0 failed), in the second runner, with `verify/standard/tests/kit_lab.py`. It works each page out again from the numbers that the page shows. This is the test that found the row which did not add up.
- **`verify/round95/monkey_win.py`**: 1,000 runs of 120 random keys, taps, and typed values each, with lists in the apps. No stop.
- **`verify/betadistlab_ver02/widest_lines.py`**: the longest numbers that the forms take, on every page. 594 texts on 109 screens; none over another, none off the screen.
- **`verify/round140/digits12.py`**: the rule of `bdMDig` in 12 digits and in 16, over 20,005 scales. The page's arithmetic comes out every time.
- **`verify/betadistlab_ver02/make_wording.py`**: runs the program through each page on a PC and writes every text of every page, menu, form, and message box into `screen_wording.md` beside it, for the copyeditor.
- **`verify/betadistlab_ver02/only_words.py`**: with every text and comment taken out, beta ver01 and beta ver02 are the same lines of code.
- **`verify/round140/prototype_12_digits.py`**: the incomplete beta by the program's steps in a model of 12 digits, against SciPy, before the PPL was written.
- **The gate** (`tools/ppl_gate_v1e.py`), the case scan, the names of all programs, and the scan of screen texts: `verify/betadistlab_ver02/gate_output.txt`.
- **On the Virtual Calculator:** Check, then every page, form, refusal, and help page with the checked file on a clean calculator, 121 pictures. The steps are in `verify/betadistlab_ver02/vc/tour_steps.txt`, `vc_tour.py` beside them plays them, and what was seen is in `verify/betadistlab_ver02/calculator_check.md`. Beta ver01's own tour, played three times, is in `verify/round140/calculator_check.md`.
- **On a real HP Prime:** not run yet.
