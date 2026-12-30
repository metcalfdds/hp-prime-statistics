# ErrorRate_beta_ver11: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver10 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 7 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Buttons: n, k sets n, k and` | `Buttons: n, k sets n, k, and` |
| `Help, Menu and Quit.  Tap More again for the` | `Help, Menu, and Quit.  Tap More again for the` |
| `Bayes, Sim and Trawl have buttons and help of their own.` | `Bayes, Sim, and Trawl have buttons and help of their own.` |
| `PPL draws every screen, reads every touch and computes every` | `PPL draws every screen, reads every touch, and computes every` |
| `ErrorRate help 11/11: Words, limits and sources` | `ErrorRate help 11/11: Words, limits, and sources` |
| `Set n, k and` | `Set n, k, and` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |

## Checks

- `verify/standard/tests/test_ErrorRate.py`: 95 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver10 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver10 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
