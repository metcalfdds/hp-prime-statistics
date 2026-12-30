# PiDigitsLab_Claude: notes for programmers

`math-theory-claude/PiDigitsLab_Claude.txt`. PPL only, Home side only. Its notes file, `PiDigitsLab_Claude_notes.txt`, describes every screen and gives check values.

## What it does

Are the digits of pi random? Pi is believed to be a normal number, but nobody has proved it. The lab runs five classic tests of randomness (digit counts, pairs, poker, gaps, runs) and a random walk on the decimals of pi, and compares them with e, the square root of 2, the fraction 22/7, `RANDINT`, and a poor generator.

## How it is built

- **The digits are in the program.** 10,000 decimals of pi and 5,000 each of e and the square root of 2 are stored ten digits to a number (1415926535 is decimals 1 to 10). A number with fewer than ten digits stands for one with leading zeros, and the unpacking routine puts them back. Most of the file is these digits.
- **Ten digits to a number, because the Prime keeps 12.** A stored number is exact, and a list of 1,000 numbers holds 10,000 digits.
- **The poor generator is chosen to fail in a way a student can see:** x becomes (21x + 1) MOD 100, and the digit is the tens digit of x. It has a full cycle of 100, so every digit appears exactly 10 times a cycle: its digit counts are too good, and its pairs give it away.
- **22/7 is 142857 again and again,** by long division.
- **Compare All Six keeps its table** until the number of digits changes, and stops at Esc.

## Decisions, and why

- **The lab starts with 1,000 digits, which is too few for the poker test** (it needs 1,840). The other four tests are quick and right at 1,000, and the poker test says how many digits it needs.
- **Compare All Six uses at most 5,000 digits,** because no more are stored for e and the square root of 2.
- **The stored digits were checked three ways:** against Python's mpmath to 100,000 places, against a second computation by other formulas (Machin's formula, the factorial series, an integer square root), and by unpacking the program's own numbers with a copy of its own routine.
- **The counting routines were ported line for line to Python** and compared with reference statistics at 500, 1,000, and 5,000 digits.

## What we learned

- **A fixed sentence, written for one case, was shown for all.** Compare All Six said that the poor generator "fails pairs" under a p-value of 1.000 when only 100 digits were used.
- **A warning on one page was missing on another.** P-values that rest on too few digits (poker at 1,000 digits) had a warning on the single test's page and none in the table of all six. The table now marks them with a star.
- **A line joined things that have nothing between them.** The expected values on the charts were joined by a line across separate groups. They are separate marks now.
- **A list typed into a number field stopped the program.**
- **`LOCAL` takes at most 8 names on a line on this firmware.** Found at the first Check, as in the other labs.

## Limits, and what is not done

- Tested on the Virtual Calculator on 18 December 2026. Not run on a G1 or a G2; the times in the notes are estimates from the simulation (Compare All Six at 1,000 digits: about 18 seconds on a G1, where it was 28).

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58 (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.04, 1,640 lines, 75,748 characters, 46 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 18 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_PiDigitsLab.py`** (130 lines): 273 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.04: Check, the first page, and the page after it, 23 Dec 2026 (1.03: passes Check, and every change is seen on the screen, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
