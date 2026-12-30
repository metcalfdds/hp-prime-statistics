# PrimeSpiralLab_Claude: notes for programmers

`math-theory-claude/PrimeSpiralLab_Claude.txt`. PPL only, Home side only. Its notes file, `PrimeSpiralLab_Claude_notes.txt`, describes every screen and gives check values.

## What it does

The Ulam spiral. The whole numbers are wound outward in a square spiral from a center number, and the primes are marked. Many primes fall on diagonals, and each diagonal holds the values of a quadratic. The lab draws the spiral, counts the primes that a quadratic gives (Euler's n^2 + n + 41 and a student's own) beside the number that the 1923 formula of Hardy and Littlewood predicts, and tests a real spiral against random ones.

## How it is built

- **The spiral is drawn arm by arm from the list of primes,** not number by number. That takes about a fourteenth of the steps of the first version.
- **Real vs Random is a simulation test.** Random spirals with the same number of dots are made, and p = (random spirals at least that uneven + 1) / (all of them + 1), the usual count for a simulation.
- **The prediction uses the primes below 2,000.** The full product for Euler's formula is 6.640, and these primes give 6.646.
- **At most 1,000 values, each answer below 100,000,000.** Larger ones take too long to test for primes.

## Decisions, and why

- **Real vs Random starts with 25 random spirals of 49 by 49** (it was 50 of 99 by 99), so that the first answer comes quickly.
- **A formula that factors gets no prediction.** The 1923 formula leaves such formulas out. The page says "It factors: 4 primes at most, no prediction": each of the two factors is 1 or -1 for two values of n at most, and only there can the product be prime.
- **A prediction above the number of values is marked "(n too small)".** The formula is meant for many values.

## What we learned

- **A condition of a formula that was never tested.** For n^2 + 2n + 1 the page set "about 50 primes" beside "0 of the 500 values are prime". The 1923 formula requires that b^2 - 4ac is not a square, and the program did not ask. Found on the Virtual Calculator, by trying a formula of one's own.
- **Something cut without a word.** A formula with large answers got fewer values than were asked for, to stay below 100,000,000, and only the title showed it.
- **Division by a count of 0.** A 7 by 7 spiral with no prime in it stopped the program (found in the new version before it was finished).
- **Numbers on one screen must agree.** The expected number was rounded to one decimal whatever its size, so it did not give the ratio shown beside it. The same fault as in GoldbachLab.
- **A word wider than its key:** "Formula" lost its last letter on the calculator. The key is "Choose".
- **A coefficient of 1 is not written:** n^2, not 1n^2.

## Limits, and what is not done

- Tested on the Virtual Calculator on 18 December 2026 (the 199 by 199 spiral took under 5 seconds there, Real vs Random under 10), and every later version was Checked and run there. Not tried on a real calculator.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58 (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.05, 1,292 lines, 50,390 characters, 28 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 15 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_PrimeSpiralLab.py`** (74 lines): 118 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.05: Check, the first page, and the page after it, 23 Dec 2026 (1.04: passes Check, and every step as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
