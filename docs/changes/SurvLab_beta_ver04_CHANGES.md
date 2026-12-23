# SurvLab_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_SurvLab.py` builds this version from beta ver03.

## What changed

In the life table's plot the tallest bar covered the feet of the line above it; the sentence under the table says that its percentage is an estimate when people left the study before the end; one person still followed "counts", not "count"; and on the median page a tap on the plot speaks of the bars only when there are bars.

## Checks

- `verify/standard/tests/test_SurvLab.py`: 62 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
