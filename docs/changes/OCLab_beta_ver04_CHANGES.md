# OCLab_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_OCLab.py` builds this version from beta ver03.

## What changed

Find n says "β < 0.0001", not "β = < 0.0001"; and the last help page no longer offers a next one.

## Checks

- `verify/standard/tests/test_OCLab.py`: 125 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
