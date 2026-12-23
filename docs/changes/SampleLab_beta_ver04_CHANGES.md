# SampleLab_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_SampleLab.py` builds this version from beta ver03.

## What changed

"Off by" is now the difference of the two means as they stand on the page (4.54 and 4.36 gave +0.19).

## Checks

- `verify/standard/tests/test_SampleLab.py`: 175 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
