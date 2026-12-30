# RegressLab_beta_ver09: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver08 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 8 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `HP called them x, y and z.  Four points for three` | `HP called them x, y, and z.  Four points for three` |
| `The Prime's Statistics 2Var app fits a quadratic, a cubic` | `The Prime's Statistics 2Var app fits a quadratic, a cubic,` |
| `, the band for the mean and the band for one` | `, the band for the mean, and the band for one` |
| `Coefs: each coefficient, its SE and its interval.` | `Coefs: each coefficient, its SE, and its interval.` |
| `with its book, HP's answer and RegressLab's.` | `with its book, HP's answer, and RegressLab's.` |
| `HP-41 Stat Pac (1984):  pages 41, 47 and 49` | `HP-41 Stat Pac (1984):  pages 41, 47, and 49` |
| `no HP program is in RegressLab.  The tests, the bands and` | `no HP program is in RegressLab.  The tests, the bands, and` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |

## Checks

- `verify/round105/test/test_RegressLab.py`: 24 checks, 0 failed.
- `verify/standard/tests/test_RegressLab.py`: 206 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver08 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver08 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
