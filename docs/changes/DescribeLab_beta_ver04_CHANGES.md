# DescribeLab_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_DescribeLab.py` builds this version from beta ver03.

## What changed

Under the histogram a boundary's label was left out though there was room for it (13.5 between 11.5 and 15.5); s corrected for grouping (Sheppard) is right to its last digit, and so is the interquartile range, because the lines of their work take one decimal more when rounding would change that digit; and the title of page 1 no longer says "Table: Table C2, C3".

## Checks

- `verify/standard/tests/test_DescribeLab.py`: 90 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
