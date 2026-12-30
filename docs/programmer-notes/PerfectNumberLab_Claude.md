# PerfectNumberLab_Claude: notes for programmers

`math-theory-claude/PerfectNumberLab_Claude.txt`. PPL only, Home side only. Its notes file, `PerfectNumberLab_Claude_notes.txt`, describes every screen and gives check values.

## What it does

Perfect, abundant, and deficient numbers. The lab lists one number's divisors and compares their sum with the number; classifies every number from 1 to N; shows Euclid's and Euler's link between perfect numbers and Mersenne primes; and follows aliquot chains (the sum of the divisors, again and again).

## How it is built

- **Classify 1 to N is a sieve on whole lists.** It does not factor each number. It adds each divisor to all of its multiples, as list arithmetic, which takes about a sixth of the steps of the first version.
- **Limits are set by time and by the longest list the calculator holds:** n to 100,000,000, N to 10,000, and a chain to 1,000,000,000 or 80 steps.
- **Routine names begin with `PNL`.** The first names clashed with PvsNPLab_Claude's.

## Decisions, and why

- **Classify starts at N = 5,000,** not 10,000, for speed; 10,000 can still be typed.
- **A chain stops at 1,000,000,000.** The chain from 276 passes it at step 35, and nobody knows where that chain ends. The limit is where the page says so.

## What we learned

- **A ratio just under 2 rounds to 2.000.** 8,192 is deficient, and the page said "2.000 times n" beside it, as if it were perfect. It says "just under 2n".
- **A word wider than its key.** The touch key "Patterns" lost its last letter on the calculator. It is "Pattern".
- **`LOCAL` takes at most 8 names on a line on this firmware.** The same Syntax Error as in EuclidLab, found at the same first Check.
- **Labels made for short numbers** were cut off for large ones on the One Number bar.
- **Two labs, one name.** All programs on a calculator share their routine names. Two labs written the same day had routines of the same name.

## Limits, and what is not done

- Tested on the Virtual Calculator on 18 December 2026, including Classify for N = 10,000. Not run on a G1 or a G2; the numbers of steps in the notes are counts, not times.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58 (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.04, 1,242 lines, 46,241 characters, 29 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 13 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_PerfectNumberLab.py`** (49 lines): 97 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.04: Check, the first page, and the page after it, 23 Dec 2026 (1.03: every step as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
