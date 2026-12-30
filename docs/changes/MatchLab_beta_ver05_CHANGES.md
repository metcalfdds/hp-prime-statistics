# MatchLab_beta_ver05: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver04 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 7 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `2. Tap Claims.  Read what the lab, the prosecutor and the` | `2. Tap Claims.  Read what the lab, the prosecutor, and the` |
| `We chose 10 for Weak, 100 for Moderate and 10,000 for` | `We chose 10 for Weak, 100 for Moderate, and 10,000 for` |
| `other evidence's LR and quiz score.` | `other evidence's LR, and quiz score.` |
| `Applied Statisticles, Volume III, Chapters 2, 3 and 9.` | `Applied Statisticles, Volume III, Chapters 2, 3, and 9.` |
| `The city, the match rate and the quotes are made up.  MatchLab` | `The city, the match rate, and the quotes are made up.  MatchLab` |
| `Moderate and Strong (10, 100 and 10,000). Values can vary.` | `Moderate, and Strong (10, 100, and 10,000). Values can vary.` |
| `forensic or legal use.` | `forensic, or legal use.` |

## Checks

- `verify/standard/tests/test_MatchLab.py`: 68 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver04 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver04 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
