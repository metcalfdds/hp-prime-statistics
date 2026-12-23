# TrendTest_beta_ver05: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver04 still holds, except where a line here says otherwise. `verify/round127/fix_TrendTest.py` builds this version from beta ver04.

## What changed

With very large tables: the numbers on the axis of the OR plot keep clear of each other; the last score under a plot stays on the screen; an odds ratio from 10,000,000 up is shown as 1.2E9, one from 100,000 up without decimals; and two long lines (Pearson = trend + departure, and an exact fraction) are whole. Scores that stand close together (1, 2 and 1,000) are no longer written on each other under the plots: one that would lie on another is left out, and the last score is always written.

## Checks

- `verify/standard/tests/test_TrendTest.py`: 87 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
