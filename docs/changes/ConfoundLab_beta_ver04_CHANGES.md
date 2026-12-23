# ConfoundLab_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_ConfoundLab.py` builds this version from beta ver03.

## What changed

With Hold on, the three lines keep their ends while a finger drags a slider (they went a little longer and came back when the finger lifted).

## Checks

- `verify/standard/tests/test_ConfoundLab.py`: 74 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
