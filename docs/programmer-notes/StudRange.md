# StudRange: notes for programmers

`programs/StudRange_beta_ver08.txt`. PPL with a MicroPython block inside. One exported routine, `StudRange()`.

`docs/implementation-notes.md` already tells how this program is built, at length: state in globals, drawing off screen, the input loop, the bridge to Python, and the numerical choices. `docs/studrange-guide.md` is the user's guide. This page is the short account, and what has happened since those were written.

## What it does

StudRange works out the studentized range (Tukey's q): a critical value, a p-value, the Tukey HSD for a set of means, and a plot of the distribution with its tail shaded. Menu items load worked examples from Hewlett-Packard's own books, with credit.

## How it is built

- **Two engines in one file.** The MicroPython block is the fast path: native `erf` and `lgamma`, df from 1 up, a critical value in about 1.5 seconds on a G2. The PPL routines (`sr_BuildZ` to `sr_SRCrit`) are the fallback: df from 3 up, about a minute, and no Python needed.
- **Every result is tried in Python first.** The answer is then checked by using it. If the check fails, the PPL engine answers.
- **The program says which engine answered.** Every result page and the plot carry a badge, and a Diagnostics item tests the bridge live.
- **The method** is after Dunlap, Powell, and Konnerth (1977). Their polynomial approximations are replaced by the Prime's own distribution commands, and a substitution of u squared makes the integrand smooth at 0.
- **It is delivered as text, to be pasted.** The Python block depends on its indentation, so the file must not be retyped.

## Decisions, and why

- **Why a fallback at all.** A Python failure is silent on this calculator: PPL sees no error, only the Terminal shows a traceback. A program that trusted the bridge would print a wrong number or none. So the output is cleared first, and the answer is tested.
- **Why a badge.** The fallback hides a broken bridge. Without the badge, nobody would know that the slow engine had been answering all along. For the same reason the Virtual Calculator cannot prove the bridge: it has to be tried on a calculator with the Terminal open.
- **The slower engine says how far off it can be.** For more than 10 means its critical value can miss by up to 8% below alpha 0.005. A finer grid would take about four times as long. The page where it happens gives the size of the miss.
- **Alpha is limited to real-world values,** and so are k and df. Roger: "for alpha we dont need like 0.00001 or something--use real world values". Before that, a typed 5 (for 5%) became 0.5 without a word.

## What we learned

- **The test tool can share the program's mistake.** The 0 key did nothing, and the 1 key did its work. The program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number, so every test passed.
- **Tests stop where the tables stop.** With about 36 means or more, q crit could be far too large (alpha 0.01, k = 40, df = 120: 7.0748 for 6.3156). The secant search could leave the answer and, after 30 rounds, handed back its last guess without a word. The first tests tried up to 20 means, because the usual tables end there. It was found on the Virtual Calculator. The new search keeps the answer between two values and needs at most 15 rounds.
- **A number can change on its way to Python.** 2,000 arrived a little too small, the part after the point was cut off, and 1,999 was left. So the simulation never ran where MicroPython answers.
- **MicroPython's `urandom` starts with the same numbers each time.** The first simulation after the calculator was started was always the same. It is now seeded from PPL.
- **A limit applied without a word is a fault.** A typed 100 was drawn and labeled as 60; a df with decimals was cut to a whole number; alpha was shown rounded and the plot used it rounded. Each now says what it did, or refuses.
- **A grid checked at a few points is not checked.** The PPL engine's outer grid of 32 nodes lost the density at some df; an independent review found it by sweeping df 8 to 101 against SciPy.

## Limits, and what is not done

- The PC runner has no MicroPython, so every number on its pages is the PPL engine's. The Python part is run by itself with the PC's Python.
- One page names Harter 1959, another Harter 1960. The source is still to be looked up.
- The PPL program ran on a G2 and a G1 through beta 12, and the MicroPython twin on a G2 through beta 14b. The versions since then have run in the PC runner and on the Virtual Calculator.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 30 September 2026, 22:21 (commit `26682b7`, "Initial commit").
- **Now:** beta ver08, 3,114 lines, 134,073 characters, 39 PPL routines, and 24 Python functions.
- **Changed on 19 days** (30 September, 1 October, 11 October, 17 October, 19 October, 22 October, 28 October, 2 November, 3 November, 5 November, 9 November, 17 November, 22 November, 23 November, 28 November, 7 December, 13 December, 22 December, 23 December), in 34 commits that touch a file of its name.
- **22 notes of changes**, one for each version: `docs/changes/StudRange_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_StudRange.py`** (159 lines): 261 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Tests of single rounds** that still run with the others: `verify/round105/test/test_StudRange.py` (27 checks).
- **Older verify scripts**, one for a version, each with its saved output beside it: 7 (`verify_StudRange_beta15f.py`, `verify_StudRange_beta15g.py`, `verify_StudRange_beta15i.py`, the newest three).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 3.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver08: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver07: Check, and all 3 of HP's published examples as listed, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
