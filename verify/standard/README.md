# The standard: what a program must pass

Roger asked on 21 December 2026 for one written standard, after a reading of every program by hand found faults that earlier rounds of testing had missed ("Yes, use that standard"). Those rounds had mostly checked that a program runs, that its screens fit, and that ordinary examples agree with R. This standard also asks about the entries nobody types in a demonstration.

A program passes when it passes all four points, in one version, on one date. A new version starts again at "not checked". No testing can show that a program has no errors. The table says exactly what was checked.

## Point 1. Unusual entries

Every number, list and choice that a student can enter is tried with the unusual entries of its kind, in the table below. **Pass:** for each one the program either gives the right answer (compared with R, with exact fractions, or with a calculation by hand) or refuses it with a sentence that says which numbers are allowed. It never stops, never shows a wrong number, and never changes a typed number without saying so.

| Kind of program | Entries that must be tried |
|---|---|
| All | The smallest and largest number of each form, and one step past each end; 0; a negative number; a decimal where a whole number is wanted; a list typed into a number field; Cancel at every form and menu, with the old numbers still right afterwards |
| Counts and tables | A cell, a row and a column of 0; all counts equal; one count very large; a total of 1 |
| Proportions and rates | 0, 1, and values within 0.001 of them; no successes; all successes |
| Lists of data | Empty; 1, 2 and 3 values; all values equal; ties; one far-out value; two lists of different lengths; values of 1,000,000 and of 0.0001; a list at the program's largest size |
| Distributions and tests | A statistic of 0; far tails, where p prints as 0 or 1; the smallest degrees of freedom; an SD much smaller than the mean; alpha at its ends |
| Regression and correlation | A straight line with no scatter; a slope of 0; all x equal; as few points as the model allows |
| Simulations | The smallest and largest number of runs; stopping early; the same seed twice |
| Forensic | A repeated allele or tooth; evidence that fits neither hypothesis; frequencies that add up to 1; priors of 0 and 1; LRs below 1 |
| Money | A rate of 0; a payment of 0; flows that never change sign; amounts with more than two decimals |
| Number theory and codes | 1, 2, a prime, a square, the largest number; an empty message; signs that the code does not know |
| Games | Every first hand or bet at its ends; the last chip; two aces; every payout against its exact probability |

## Point 2. The screen matches the math

**Pass:** each number on a screen is the number that the program used, or its rounding, so that a student who does the arithmetic with the numbers shown gets the answer shown, to the digits shown. After any change of the entries, no old number, label or title stays on the screen. Each sentence about the result is true for every result that brings it up, including the borderline ones. Numbers quoted in help and examples agree with an independent source.

## Point 3. Choices are explained

**Pass:** each cap, floor, allowance, rounding rule, default or rule of thumb that can change an answer is named on the screen where it acts, or on the help page one key away from it, with its size and its reason or source. The choice itself belongs to Roger. Where the screen does not explain a choice, the program does not pass, and the choice goes on the list for him with suggested words.

## Point 4. Saved tests

**Pass:** each fault that was found in the program has a saved test, run with the entries that showed it, and so do the unusual entries of point 1. All of them pass on the version in the table with one command:

    python3 verify/standard/run_all.py            all of them
    python3 verify/standard/run_all.py BayesTree  one program, or several names

## What the results do not say

- These checks run in a small PPL runner on a PC (`verify/round105/test/ppl.py` and `ppl2.py`). It is a simulation, not the calculator: it does not run the CAS or MicroPython, its text is a little different in width, and its times are counts of steps.
- So the Virtual Calculator and a real HP Prime have their own columns, filled in only from a run there of the version in the table.
- The reading and the testing were done by an AI assistant. A person has not checked the results line by line.

## The files

- `results.json`: one entry for each program. It is the only place where a result is written.
- `make_table.py`: writes `RESULTS.md` from it, so that the table and the web page cannot differ.
- `run_all.py`: runs all saved tests.
- `tests/`: the tests of the unusual entries, one file for each program, and the kits that they share (`kit_*.py`).

"Not checked" stands wherever nothing was run for this standard. A score from another check, or a result of an earlier round, never counts as a pass.
