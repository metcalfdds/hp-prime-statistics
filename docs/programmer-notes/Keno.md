# Keno: notes for programmers

`extras/games/Keno_beta_ver08.txt`. PPL only. One exported routine, `Keno()`. A bonus game. See `Roulette.md` for what the three games share and for how long they took.

## What it does

A student taps 1 to 10 of the 80 numbers (or Quick), and watches the house draw 20. The pages of statistics show the hypergeometric distribution of the catches, the pay table as an expected value row by row, and a skewed distribution of many players' nets, where the mean and the median differ.

## How it is built

- **The probability of c catches with k spots is hypergeometric,** C(k, c) C(80 - k, 20 - c) / C(80, 20), which the program works out with `COMB`.
- **The pay table is the program's own, made by a model** (`extras/games/build/keno_model.py`) in exact fractions and written into the file by the build script, never typed. Each row returns about 0.71 to 0.75 chips for each chip bet.
- **Many players draws each game's catches from that distribution,** not 20 numbers out of 80.
- **The histogram stops at the outer fence:** the upper quartile plus 3 interquartile ranges, kept between the 90th and the 98th percentile. The page counts the players past the end.

## Decisions, and why

- **Why the chart stops.** A few big winners would squeeze all other bars together. Help page 6 gives both limits.
- **The interval is called "rough 95% CI".** For so skewed a net it holds the expected net less often than 95%.
- **Our own pay table, not any casino's,** so that nobody's table is copied and every row's return is known exactly.

## What we learned

- **A median needs a look for ties.** "Half the players did worse" could stand beside the worst result possible.
- **Rounded numbers do not add up to the rounded sum.** The pay table called the return the sum of its column, and the column's rounded numbers can add up to 0.0001 more or less. The sum is taken before rounding, and the page now says so.
- **A bar holds several values.** Help said that the gray bar was "for 0", though it could hold players who were behind. Found on the Virtual Calculator.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 17 December 2026, 09:26 (commit `c5eae3b`, "Round 91: Roulette, Blackjack and Keno, three bonus casino games (extras/games)").
- **Now:** beta ver06, 1,197 lines, 49,196 characters, 48 PPL routines.
- **Changed on 3 days** (17 December, 22 December, 23 December), in 12 commits that touch a file of its name.
- **6 notes of changes**, one for each version: `extras/games/Keno_*`.
- What was recorded about the time it took is told above.

## Its tests

- **`verify/standard/tests/test_Keno.py`** (113 lines): 106 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Tests of single rounds** that still run with the others: `verify/round105/test/test_Keno.py` (7 checks).
- **Older verify scripts**, one for a version, each with its saved output beside it: 1 (`verify_Keno_beta_ver01.py`).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 1.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver06: Check, the first page, and the page after it, 23 Dec 2026 (beta ver05: passes Check, and every change is seen on the screen, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
