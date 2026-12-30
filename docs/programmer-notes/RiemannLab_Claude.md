# RiemannLab_Claude: notes for programmers

`math-theory-claude/RiemannLab_Claude.txt`. PPL only, Home side only, in 12-digit arithmetic. Its notes file, `RiemannLab_Claude_notes.txt`, describes every screen and gives check values; the web page goes much further.

## What it does

The Riemann hypothesis: every nontrivial zero of the zeta function lies on the line with real part 1/2. The lab draws zeta along that line (Hardy's Z(t), which crosses 0 at each zero), finds the zeros up to T = 300, and checks their count against Riemann's estimate, and rebuilds the staircase of the prime count from the zeros.

## How it is built

- **Z(t) by the Riemann-Siegel formula with its five correction terms, C0 to C4.** The coefficients are stored in the program (`RL_Coef`). For t from 10 to 1,000 the error in Z(t) is below 0.00002, and the zeros are right to about 0.000003, so they are shown to 5 decimals. Below t = 10 the formula is not reliable, so the lab starts at 10 (the first zero is at 14.13).
- **The zero search steps one twelfth of the average gap** and looks for a change of sign. Below 1,000 the closest two zeros are 0.31 apart (near t = 750.6), so at that step none are missed.
- **The count is checked against Riemann's estimate, theta(T)/pi + 1.** A search that agrees with the estimate has found them all.
- **The prime count uses up to 50 zeros in Riemann's formula.** Each pair of zeros contributes 2 Re li(x^rho), with li of a complex number from its asymptotic series. Complex numbers are kept as pairs of real numbers.
- **The picture has at least 8 points for each zero** in the window, whatever the window.
- **Home is left in radians,** with the three other settings that the book uses, as after every other program.

## Decisions, and why

- **A window is at most 50 of t wide, T at most 300, and K at most 50.** A wider window would have too few points for each zero; higher would take minutes; the lab holds the first 50 zeros.
- **"None were missed" is said only below a difference of 0.99.** Zeros are missed two at a time, and up to T = 300 the true count less the estimate lies between -1.007 and 1.007. So a count with a missing pair is at least 0.99 too low.
- **The two rows for 10^11 and 10^12 use published differences.** In 12-digit arithmetic those rows lost about 1.

## What we learned

- **A fixed number of points fails where the function is busy.** A window from 800 to 1,000 has 158 zeros and had 155 points. The curve did not cross 0 at the red marks, and the spiral view was a star of straight lines.
- **A safety limit that was not safe.** The page said "none were missed" for any difference under 1.5 between the count and the estimate. A missed pair could give that.
- **12 digits run out at 10^11.** A difference of two numbers that large is right to about 1 and no better.
- **A test and its message must agree.** A window from 10 to 11 was refused by a sentence that allows it.
- **Putting a setting back is not enough.** The lab used to put the old angle setting back when it ended, but not after On or an error. Every program now leaves Home in the same known state.
- **A sentence shortened until it was false.** About said that the energy levels of heavy nuclei "look the same" as the zeros; their gaps follow a related curve, not this one.
- **Cancel must not throw work away.** New and then Cancel lost the zeros found in a long search.

## Limits, and what is not done

- Tested on the Virtual Calculator on 18 December 2026: the zeros agree with the known values to 0.000003, and T = 300 finds 138 zeros in under 5 seconds there. Not run on a G1 or a G2; the times in the notes (about 7 seconds for the zeros up to 100, where it was 24) are estimates from the simulation.
- In the test, zeros above t = 300 were compared by counting sign changes only.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58 (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.02, 1,206 lines, 47,870 characters, 31 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 12 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_RiemannLab.py`** (90 lines): 68 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.02: Check, the first page, and the page after it, 23 Dec 2026 (1.01: 3 of 3 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
