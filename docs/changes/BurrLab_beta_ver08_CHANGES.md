# BurrLab_beta_ver08: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver07 still holds, except where a line here says otherwise. `verify/round127/fix_BurrLab.py` builds this version from beta ver07.

## What changed

The red line of "How rare is this?" no longer runs through its own label: near the right edge the label stands on the line's other side.

## Checks

- `verify/standard/tests/test_BurrLab.py`: 76 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
