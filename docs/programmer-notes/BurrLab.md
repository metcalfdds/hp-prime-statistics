# BurrLab: notes for programmers

`programs/BurrLab_beta_ver10.txt`. PPL with a MicroPython block inside, and one page that asks the CAS. The largest PPL part of the collection after EpiStats: 146 routines, all named `bu_...`.

`docs/burrlab-guide.md` is the user's guide. This page is about how the program is made.

## What it does

BurrLab is about the Burr XII distribution as a model for a long right tail.

- **Explore:** the density and the CDF, with C, K, and S on soft keys, a marker to drag, the mode, median, and mean marked, and the tail shaded.
- **Family tree:** the Lomax (C = 1), the log-logistic (K = 1), and the Weibull limit (K to infinity), on a map of shapes that can be tapped.
- **Fit:** maximum likelihood for a student's own values or a preset, with standard errors, five rivals (exponential, lognormal, Weibull, gamma, Lomax), AIC and BIC, a Q-Q plot, the Anderson-Darling statistic, and a simulation.
- **How rare is this?** The tail probability of a value under the fit, as "1 in N".

## How it is built

- **The fit is a Nelder-Mead search** (`bu_NM`) over ln C and ln S, with K taken out by a profile (`bu_ProfT`, `bu_LLProf`): for given C and S the best K has a closed form, so the search is over two numbers, not three. It climbs from the best of 18 starting points.
- **Two engines carry the same fit.** A MicroPython block holds the same search, the same tolerances, and the same rules as the PPL routines. A setting picks Auto, PPL only, Python only, or Both. The bridge is guarded in the way of StudRange: the output is cleared before the call and the answer is tested after it. Once a Python call has failed in a session, the program stops trying.
- **The rivals are fitted before the standard errors,** so that the Weibull limit can be recognized by its definition.
- **Explore is drawn in three layers** kept in graphics variables. The frame is rebuilt only when the window changes; the curve when C, K, S, or the view change; the marker's layer on every move. An arrow press copies layers instead of drawing everything.
- **A layout table for every plot page.** The frame ends at y = 153, tick labels have their own row, the status rows and the footer have fixed places. Nothing is placed by eye.
- **Its own special functions.** `bu_LnGam`, `bu_Digam`, `bu_Trigam`, `bu_Log1p`, `bu_Expm1` and the incomplete gamma (`bu_GamP`, `bu_GamQ`) are written in PPL, because the fit needs them at every step and the Home commands do not offer them all.

## Decisions, and why

- **Why a Python engine.** On the first run on a G1 the fit of 300 values took 45 seconds in PPL. The Python block was a trial to cut that.
- **Why three layers.** On a G2 an arrow press on Explore took about 2 seconds, and no less than on a G1. So the time went into drawing calls, not arithmetic. A small probe (SpeedProbe) was written to measure such things.
- **A fit is called "the Weibull limit" when its ln L is within 1 part in 10,000 of the Weibull's.** A numerical search never quite reaches a limit. Help gives the rule.
- **No p-value for Anderson-Darling.** No table exists for fitted values. The page says so.
- **Limits that are there for speed or for reading are named as such:** 5 to 1,000 values; 2,000 draws in the simulation; C and K from 0.2 to 50 in Explore.
- **HP's Weibull example is worked in HP's way,** a straight line through the median ranks, beside BurrLab's own maximum likelihood, so that a reader sees why the two differ.

## What we learned

- **ln(1 + z) loses its digits for small z.** For values close together the fit ran K up to 4,100,000,000,000, with an ln L up to 76 units too high and an AIC to match: a fit that does not exist. Both engines had it. A series is now used below 0.0001.
- **The first version missed the Weibull limit** on light-tailed samples and printed "K = 376000000" and "not positive definite". An independent second review found it.
- **A limit of the search was read as a kind of data.** Values very close together were said to have a "Pareto floor". Now the page says that no best fit was reached.
- **Two pages shared one set of numbers.** "How rare is this?" used the shape left over from Explore under the data's name: 1 in 10,000 where the fit gives 1 in 35.
- **A step wider than the data.** Standard errors were called impossible where they exist, because the step of the numerical second derivative was wider than the data's spread.
- **"1 in N" must not round N.** A probability of 0.4 read "1 in 3". It is 1 in 2.5.
- **Two decimals can contradict a sentence.** "K x C = 2.00" stood beside a sentence for a value above 2. The number now has the decimals that tell the side.
- **A special case that a sentence did not know.** The hazard page said that the risk falls where, at the Weibull limit, its curve only rises.
- **The same wrong key number as in StudRange** (42 for the 0 key), in the program and in the PC runner alike.

## Limits, and what is not done

- The Python engine's text is run by the PC's Python through a small stand-in for `hpprime`, not by the calculator's MicroPython.
- The exact answers of the CAS and the true speed are not tested on the PC.
- The PC runner rounds every step to 12 digits here, as the calculator's Home arithmetic does. That is a model, not the calculator.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 29 October 2026, 15:42 (commit `b4fa487`, "Add BurrLab beta 1i (replaces Burr3), SpeedProbe and a README speed section").
- **Now:** beta ver10, 5,023 lines, 224,118 characters, 146 PPL routines, and 23 Python functions.
- **Changed on 16 days** (29 October, 2 November, 3 November, 5 November, 7 November, 9 November, 15 November, 17 November, 22 November, 23 November, 28 November, 30 November, 7 December, 21 December, 22 December, 23 December), in 30 commits that touch a file of its name.
- **27 notes of changes**, one for each version: `docs/changes/BurrLab_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_BurrLab.py`** (249 lines): 81 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Tests of single rounds** that still run with the others: `verify/round105/test/test_BurrLab.py` (19 checks).
- **Older verify scripts**, one for a version, each with its saved output beside it: 4 (`verify_BurrLab_beta1j.py`, `verify_BurrLab_beta1k.py`, `verify_BurrLab_beta1l.py`, the newest three).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 4.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver10: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver09: Check, and HP's published example as listed, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
