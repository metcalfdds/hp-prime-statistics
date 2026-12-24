# PvsNPLab_Claude: notes for programmers

`math-theory-claude/PvsNPLab_Claude.txt`. PPL only, Home side only. Its notes file, `PvsNPLab_Claude_notes.txt`, describes every screen and gives check values.

## What it does

The P versus NP problem, by way of the Subset Sum puzzle: given a list of whole numbers and a target, is there a group of them that adds up to exactly the target? Checking a proposed group takes at most n additions. Searching every group takes up to 2^n tries, and each extra item doubles that. The lab checks an answer, shows the search group by group, and times searches of growing size to fit the doubling.

## How it is built

- **Groups are numbered 0 to 2^n - 1.** In binary, the last digit is item 1, the digit before it item 2, and so on. Group 0 is the empty group. A search with no answer tries exactly 2^n groups.
- **The search moves from one group to the next like a binary counter,** so the running sum changes by only a few items each step. That brought a group down to about 4 steps from 14.
- **Time It repeats a short search until 0.3 seconds have passed** and shows the average. On the Virtual Calculator, 4 to 10 items took less than a millisecond, the clock showed 0.00, and the fitted factor was nonsense. Repeating makes the fit right on a fast machine too.
- **Random puzzles have an answer by construction:** the target is the sum of a random group.

## Decisions, and why

- **At most 15 items** (32,768 groups): one more item doubles the wait. Time It stops at 14.
- **The search stays a plain search, in the same order.** It was made cheaper for each group, not cleverer. A cleverer search would hide the doubling that the lab is there to show.
- **It says about how long a search takes before it starts, and Esc stops it.**

## What we learned

- **A time that was guessed, not worked out.** The page said the timed searches take "several seconds". They took about 52 seconds on the older calculator by the simulation's count. They take about 15 now, and the page says so.
- **One text for two outcomes.** Watch the Search said "Tried all 8 groups. No answer." at the end of a search that had found answers. And after a search with no answer, the page still spoke of checking the answer.
- **A finger still on the key reads as the next key.** Run on Watch stopped at once: it read the finger still on the Run key as Stop. The same fault as in GoldbachLab, found the same day.
- **Going on is not starting over.** After a match, Enter and the Right key started the search again from group 0. They go on now. Found on the Virtual Calculator.
- **A list inside the list of items stopped the program.**
- **`LOCAL` takes at most 8 names on a line on this firmware.**

## Limits, and what is not done

- Tested on the Virtual Calculator on 18 December 2026; later versions Checked there and run in the PC runner. Not run on a G1 or a G2: the times (15 items: about 21 seconds on a G1, where it was 78) are estimates from the simulation.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58 (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.02, 954 lines, 36,044 characters, 24 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 15 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_PvsNPLab.py`** (60 lines): 73 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.02: passes Check, and every change is seen on the screen, 23 Dec 2026 (1.01: 5 of 5 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
