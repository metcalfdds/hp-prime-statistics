# AgreeLab_beta_ver05: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver04 still holds, except where a line here says otherwise. `verify/round127/fix_AgreeLab.py` builds this version from beta ver04.

## What changed

"pe" and "po" under the bar no longer lie on each other when both are near 1; the number of a category with a negative kappa stands above the zero line and not inside its bar; Clear the table takes the names of the example's raters and categories away with its counts; the line "magenta = trend" stands only when there is a trend line; and the three lines under the null curve stand further apart.

## Checks

- `verify/standard/tests/test_AgreeLab.py`: 141 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
