# TrussLab_beta_ver03: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver02 still holds, except where a line here says otherwise. `verify/round127/fix_TrussLab.py` builds this version from beta ver02.

## What changed

Beside the plot stand the largest pull and the largest push of the picked bar, each at its own height (both numbers were the larger of the two); and the forces of the two supports add up to the load in every place (28.13 and 21.88 made 50.01).

## Checks

- `verify/standard/tests/test_TrussLab.py`: 27 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
