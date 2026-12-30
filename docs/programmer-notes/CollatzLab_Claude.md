# CollatzLab_Claude: notes for programmers

`math-theory-claude/CollatzLab_Claude.txt`. PPL only, Home side only (no CAS). The smallest of the twelve Math Labs. Its own notes file, `CollatzLab_Claude_notes.txt`, describes every screen and gives check values; `CollatzLab_Claude_web.html` is a web page on the same ideas with larger limits.

## What it does

The Collatz (3n + 1) problem: if a number is even, halve it; if odd, multiply by 3 and add 1. The lab plots one number's path to 1 with its steps and peak, walks a path step by step with the rule written out, and counts the steps for a range of starting numbers (a dot plot or a histogram, with mean, median, and SD).

## How it is built

- **Plain integer arithmetic within 12 digits.** Starting numbers go up to 1,000,000. Below that, the highest value any path reaches is 56,991,483,520 (start 704,511), which the Prime holds exactly. That fact is what sets the limit.
- **A path is worked out once and kept** as a list; the plot, the Log view, and the List pages all read it.
- **A range that starts at 1 uses the paths already counted.** A path that falls below its start goes on as one already counted, so its remaining steps are looked up. 1 to 300 takes about 2 seconds on a G1 by a count of statements, where it took 11.
- **Results stay in Home:** `CL_N`, `CL_Steps`, `CL_Peak`, `CL_Path`, `CL_Times`.

## Decisions, and why

- **The limit is where exactness ends,** not where the screen ends. A larger start could reach a value with more than 12 digits, and the path would go wrong without a sign.
- **Any other range says about how long it will take, and Esc stops it.**
- **Cancel in a form keeps the numbers and the picture that were there.**

## What we learned

- **A rule of thumb printed as a fact.** A Range of Numbers said "Mean > median: skewed right" whenever the mean was above the median. For 6 to 15 the counts are skewed left. It now says only which of the two is larger.
- **Work done again after every key.** One Number worked its path out again after each key press: 1.6 seconds each time for 837,799. It is worked out once now.
- **Ties need a word.** When several numbers share the most steps, all of them are red and the page says "first at n =".
- **One job for each key.** In Step by Step only Next, Enter, and Right take a step; New asks for another number.

## Limits, and what is not done

- Checked on the Virtual Calculator ("No errors in the program") and run in the PC runner. Not tried on a G1 or a G2.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58 (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.02, 730 lines, 28,350 characters, 18 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 13 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_CollatzLab.py`** (52 lines): 66 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.02: Check, the first page, and the page after it, 23 Dec 2026 (1.01: 5 of 5 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
