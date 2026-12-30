# GoldbachLab_Claude: notes for programmers

`math-theory-claude/GoldbachLab_Claude.txt`. PPL only, Home side only. Its notes file, `GoldbachLab_Claude_notes.txt`, describes every screen and gives check values.

## What it does

Goldbach's conjecture: every even number above 2 is a sum of two primes. The lab lists the pairs for one even number, tries each prime in turn on a strip, and draws the Goldbach comet (the number of pairs for each even n) with the Hardy-Littlewood curves and the ratio of the count to what the formula expects.

## How it is built

- **One table of primes,** made once. n stops at 20,000, and the comet at 5,000, because the table ends there and more would be slow.
- **The comet's counting adds up whole lists at once** instead of looping over pairs. It takes about an eighth of the steps it took.
- **"Run" on Try Each Prime takes at most about 100 steps, whatever n is.** For a large n it tries the primes in between without showing them, and still marks each one on the strip. Before, n = 20,000 (1,229 primes) would have run for many minutes.
- **The expected numbers are read off a table between 41 points** and interpolated.
- **Routine names begin with `GDB`,** so that they cannot clash with GlassLab's.

## Decisions, and why

- **The mean ratio is taken over the right half of the comet.** The formula is for large n. Help says why.
- **The expected number keeps the digits that give the ratio beside it.** A student who divides the two numbers on the screen must get the third.

## What we learned

- **A finger still on the key reads as the next key.** Run on Try Each Prime stopped at once: it read the finger that was still on the Run key as Stop. Found on the Virtual Calculator on the first day.
- **Numbers on one screen must agree with each other.** For n = 8 the page read "about 1.6" and "0.64"; 1/1.6 is 0.63. The expected number was rounded to one decimal whatever its size.
- **A table a little too coarse.** The smallest ratio of the comet from 4 to 5,000 read 0.71; it is 0.72.
- **Drawing order.** The gray curves were hidden under the dots; they are drawn on top now.
- **Two programs may not share a routine name.** All programs on a calculator share one set of names. The lab's routines were renamed after GlassLab arrived.

## Limits, and what is not done

- The first version was tested on the Virtual Calculator on 18 December 2026; the comet from 4 to 5,000 took under 10 seconds there. Not run on a G1 or a G2, so the numbers of steps in the notes are counts, not times.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58 (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.03, 919 lines, 35,619 characters, 25 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 12 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_GoldbachLab.py`** (57 lines): 75 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.03: Check, the first page, and the page after it, 23 Dec 2026 (1.02: every step as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
