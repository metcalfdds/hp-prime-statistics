# FieldLab_beta_ver03: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver02 still holds, except where a line here says otherwise. `verify/round127/fix_FieldLab.py` builds this version from beta ver02.

## What changed

After Delete the note says that the letters after the charge that went have moved up; a letter beside a disc stands on a white ground, so that it can be read on field lines; and Help in the menu opens at the page about the screen, as the touch key does.

## Checks

- `verify/standard/tests/test_FieldLab.py`: 73 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
