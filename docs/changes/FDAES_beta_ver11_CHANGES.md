# FDAES_beta_ver11: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver10 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 17 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Willems, Liversidge and M3 tables;` | `Willems, Liversidge, and M3 tables;` |
| `Johanson and Bang & Ramm use` | `Johanson, and Bang & Ramm use` |
| `table, forest plot and report.` | `table, forest plot, and report.` |
| `Demirjian, Goldstein & Tanner's` | `Demirjian, Goldstein, & Tanner's` |
| `South Korea and Sweden.` | `South Korea, and Sweden.` |
| `% at least 18 by grade, sex and jaw,` | `% at least 18 by grade, sex, and jaw,` |
| `root height RH (mm), P and T. FDAES` | `root height RH (mm), P, and T. FDAES` |
| `TEST (Lucy, Pollard & Roberts 1995):` | `TEST (Lucy, Pollard, & Roberts 1995):` |
| `Prince-Ubelaker, Johanson and` | `Prince-Ubelaker, Johanson, and` |
| `era and health: Leuven children,` | `era, and health: Leuven children,` |
| `for clinical, forensic or legal use.` | `for clinical, forensic, or legal use.` |
| `The authors: grades E, F and G are` | `The authors: grades E, F, and G are` |
| `By hand: 9.29, 0.65 and 1.11 yr.` | `By hand: 9.29, 0.65, and 1.11 yr.` |
| `Lamendin, P-U, Johanson and Bang` | `Lamendin, P-U, Johanson, and Bang` |
| `Results, report, threshold table` | `Results, report, threshold table,` |
| `Demirjian, Goldstein & Tanner` | `Demirjian, Goldstein, & Tanner` |
| `independent testing and error` | `independent testing, and error` |

## Checks

- `verify/round105/test/test_FDAES.py`: 33 checks, 0 failed.
- `verify/standard/tests/test_FDAES.py`: 105 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver10 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver10 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
