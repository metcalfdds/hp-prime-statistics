# NetLab_beta_ver05: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver04 still holds, except where a line here says otherwise. `verify/round127/fix_NetLab.py` builds this version from beta ver04.

## What changed

Two message boxes needed six lines and the calculator shows five, so what to do next was cut off; and Help in the menu opens at the page about the screen, as the touch key does.

## Checks

- `verify/standard/tests/test_NetLab.py`: 59 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
