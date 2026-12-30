# RankLab_beta_ver13: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver12 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 9 texts below changed. One line of a Help page was broken one word earlier, so that it still fits. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Rossi, Berk & Lenihan 1980 (via Allison 1995)` | `Rossi, Berk, & Lenihan 1980 (via Allison 1995)` |
| `page 123; also in HP's books for the HP-65, HP-67/HP-97` | `page 123; also in HP's books for the HP-65, HP-67/HP-97,` |
| `page 115; also in HP's books for the HP-65, HP-67/HP-97` | `page 115; also in HP's books for the HP-65, HP-67/HP-97,` |
| `Left and right pick the next dot, group, cell, point or pair` | `Left and right pick the next dot, group, cell, point, or pair` |
| `*Tap a dot, group, cell, point, bar or pair:` | `*Tap a dot, group, cell, point, bar, or pair:` |
| `*the panel says what it is, its value, group and midrank, and for a` | `*the panel says what it is, its value, group, and midrank, and for` |
| `*tie which ranks were averaged.  The 4th button's label shows` | `*a tie which ranks were averaged.  The 4th button's label shows` |
| `number of runs, keyed in, and gave the mean, the SD` | `number of runs, keyed in, and gave the mean, the SD,` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |

## Checks

- `verify/round105/test/test_RankLab.py`: 16 checks, 0 failed.
- `verify/standard/tests/test_RankLab.py`: 65 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver12 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver12 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
