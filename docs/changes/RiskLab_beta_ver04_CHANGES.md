# RiskLab_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_RiskLab.py` builds this version from beta ver03.

## What changed

On the page of the fitted curve the red line of a predictor with few values, such as 0 and 1, starts at a value that occurs, and Left and Right go from one such value to the next (it stood at -0.06, 0.94 and 1.06, never at 0 or 1). While Rossi's data are fitted, the page says "6 steps and a last look", as the table does after it.

## Checks

- `verify/standard/tests/test_RiskLab.py`: 82 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
