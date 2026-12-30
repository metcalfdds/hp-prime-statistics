# FirstDigitLab_Claude: notes for programmers

`math-theory-claude/FirstDigitLab_Claude.txt`. PPL only, Home side only. Its notes file, `FirstDigitLab_Claude_notes.txt`, describes every screen and gives check values. Until 20 December 2026 it was called BenfordLab_Claude; it was renamed so that it is not mixed up with BenfordLab, the Statisticle of Volume III.

## What it does

Benford's law: how often each leading digit appears. The lab counts first digits of powers, Fibonacci numbers, factorials, or a student's own list, draws the bars beside Benford's line, and gives chi-square with each digit's contribution, a p-value, and the mean absolute deviation (MAD).

## How it is built

- **The program never forms 2^2000 or 2000!.** It keeps only the mantissa, a value from 1 up to 10: multiply, then divide by 10 until below 10. For Fibonacci numbers both running terms are divided by 10 together. With 12 digits this gives the exact first-digit counts, and the test checks that it does.
- **A student's own data comes from the lists L0 to L9 or from D1** of the Statistics 1Var app.
- **Results stay in Home:** `FDG_N`, `FDG_Counts`, `FDG_Chi2`, `FDG_P`, `FDG_MAD`.

## Decisions, and why

- **Nigrini's words for the MAD stand only beside 1,000 numbers or more.** The limits (close, acceptable, marginally acceptable, nonconformity) are meant for large sets. BenfordLab has the same rule.
- **For powers, Fibonacci numbers, and factorials the page does not call the test valid.** They follow a rule and are no random sample, so p only says how close the fit is.
- **Expected counts have two to four decimals,** so that each contribution to chi-square can be checked by hand.

## What we learned

- **Limits meant for large sets were used at any size.** Of honest sets that follow the law, 90% of those with 110 numbers and 33% of those with 300 were called "nonconformity". This was measured by simulation, not argued.
- **A rename has a tail.** The Home variables changed from `BL_...` to `FDG_...`, and the Prime Loader had to learn to move the old program off a calculator when it puts the new one on.
- **A list can hold something that is not a number.** A list with a word or another list in it stopped the program. It now refuses the list and says which item it is.
- **The wrong app was named.** An empty D1 is filled in the Statistics 1Var app. The message named the List Editor, which holds L0 to L9 only.

## Limits, and what is not done

- Reading the list D1 of the Statistics app was not tried in the PC runner; the lists L0 to L9 were.
- Not run on a G1 or a G2.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58, under its first name, BenfordLab_Claude (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator"). It took its present name on 20 December 2026 (commit `0a1ec12`).
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.05, 759 lines, 29,968 characters, 22 PPL routines.
- **Changed on 4 days** (20 December, 21 December, 22 December, 23 December), in 19 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_FirstDigitLab.py`** (74 lines): 90 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.05: Check, the first page, and the page after it, 23 Dec 2026 (1.04: passes Check, and every change is seen on the screen, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
