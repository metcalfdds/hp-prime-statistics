# PrimeRaceLab_Claude: notes for programmers

`math-theory-claude/PrimeRaceLab_Claude.txt`. PPL only, Home side only. Its notes file, `PrimeRaceLab_Claude_notes.txt`, describes every screen and gives check values.

## What it does

Prime number races and Chebyshev's bias. Sort the primes into classes: 4k + 1 against 4k + 3, or by last digit 1, 3, 7, 9. In the long run every class gets an equal proportion of the primes, and yet one class stays in front almost all the time. The lab draws the races, and tests whether a prime's last digit depends on the last digit of the prime before it.

## How it is built

- **A sieve on odd numbers in blocks of 10,000,** run again only when N changes. All screens share the same N and the same list of primes.
- **N stops at 100,000 because a list holds 10,000 items** and there are 9,592 primes up to 100,000. The limit comes from the calculator, not from the mathematics.
- **A race already counted is kept** (`PR_LeadL`, also left in Home). Log, Linear, Zoom, Full, and Help draw from it and do not count again.
- **`CHISQUARE_CDF` gives the lower tail.** This was confirmed on the Virtual Calculator before the p-value was built on it.

## Decisions, and why

- **N starts at 30,000,** not 100,000. The first race then comes up after about a tenth of the steps. 100,000 can still be typed.
- **A thin lead is drawn at least 3 pixels wide and 6 deep.** At full N the lead of one class in the race mod 4 is so small beside the count that it would not show.
- **One word for a group of primes on every page:** "team".

## What we learned

- **A label with one place for all views.** With Zoom, a red line ran through the label "3s ahead by 4".
- **A p-value without its warning.** Neighbor Pairs gave a p for N = 100 without saying that it is only rough: some cells expect fewer than 5. It now says "(rough: under 5 a cell)".
- **What is left out must be said.** Neighbor Pairs said "a prime and the next one" and did not say that 2 and 5 are left out, though no other prime ends in 2 or 5.
- **A key that does nothing still cost time.** Before the race was kept, even a key without a job counted the whole race again.
- **A fault that only the PC runner had.** This lab and TwinPrimeLab call `POS` on a list. That works on the calculator; the PC runner (`tools/ppl_run_v3e.py`) treated the list as a string, so random use of this lab stopped with "index out of range". Round 138 measured `POS` on the Virtual Calculator with 18 cases (`verify/round138/probe/`) and mended the runner to match all 18.

## Limits, and what is not done

- Tested on the Virtual Calculator on 18 December 2026; the sieve to 100,000 took about 2 seconds there. Not run on a G1 or a G2.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58 (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.04, 1,012 lines, 38,748 characters, 24 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 14 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_PrimeRaceLab.py`** (48 lines): 85 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.04: Check, the first page, the race mod 4, and the new first page of Help, 23 Dec 2026 (1.03: every step as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
