# EuclidLab_Claude: notes for programmers

`math-theory-claude/EuclidLab_Claude.txt`. PPL only, Home side only (no CAS). Its notes file, `EuclidLab_Claude_notes.txt`, describes every screen and gives check values; `EuclidLab_Claude_web.html` is the web page, which takes numbers of up to 30 digits.

## What it does

Euclid's algorithm for the greatest common divisor: the steps written out, the picture of squares cut from a rectangle, the worst cases (neighboring Fibonacci numbers), random pairs with a test of the proportion that are coprime (6 over pi squared), and a dot for every coprime pair up to N.

## How it is built

- **Each division is one step, and the larger number goes first.** That convention is stated in the notes, because other books count differently and the table of worst cases depends on it.
- **The worst-case table goes to 57 steps,** because F(59) = 956,722,026,041 is the last Fibonacci number that fits in 12 digits.
- **"Every Pair up to N" does not run Euclid for each pair.** It uses the prime factors of each row: two numbers are coprime when no prime divides both. That is far fewer steps than N squared runs of Euclid.
- **No special characters.** Pi appears as the number 0.607927101854 (6 over pi squared) and as the text "pi".

## Decisions, and why

- **Random Pairs draws at least 30 pairs.** With 30, at least 10 pairs of each kind are expected, so the z test and the interval hold. With 10 pairs the interval for pi could end at 0.000.
- **Every Pair stops at N = 180,** the most dots that fit on the screen.
- **The proportion has five decimals and pi three,** so that SQRT(6 / p-hat) can be checked by hand from what the screen shows.

## What we learned

- **`LOCAL` takes at most 8 names on a line on this firmware.** A longer line is a Syntax Error. Found at the first Check on the Virtual Calculator, in several labs at once.
- **An off-by-two in "the largest".** F(57) was taken for the last Fibonacci number with 12 digits; it is F(59). The table stopped two rows early, and the notes repeated the mistake.
- **A rule shortened until it was false.** "Every quotient of 89 and 55 is 1": the last one is 2. "The smallest pair that takes 1 step is 2 and 1": it is 1 and 1, because the Fibonacci rule starts at 2 steps.
- **A picture that was not worked out.** About said that 1,000,000 and 1 make one giant square. They make a million small ones.
- **The letter p, twice.** The proportion and the p-value stood on one page under the same letter. The p-value is now called "p-value".

## Limits, and what is not done

- Tested on the Virtual Calculator on 18 December 2026 (every screen, every check value); later versions Checked there and run in the PC runner. Not run on a G1 or a G2, so speeds there are unknown.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58 (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.03, 1,006 lines, 40,858 characters, 22 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 15 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_EuclidLab.py`** (72 lines): 66 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.03: Check, the first page, and the page after it, 23 Dec 2026 (1.02: 6 of 6 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
