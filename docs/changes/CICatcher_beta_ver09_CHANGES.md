# CICatcher_beta_ver09: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver08 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 7 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `, a smaller n or a` | `, a smaller n, or a` |
| `No intervals yet.  Tap +1, +10 or +50 to draw samples.` | `No intervals yet.  Tap +1, +10, or +50 to draw samples.` |
| `value, so EVERY line grows, red lines turn blue and the` | `value, so EVERY line grows, red lines turn blue, and the` |
| `Conf changes the level: 80, 90, 95 or 99 %.` | `Conf changes the level: 80, 90, 95, or 99 %.` |
| `Menu has a new setup, reset counts, help and quit.` | `Menu has a new setup, reset counts, help, and quit.` |
| `Home after quitting: CQ_TOTAL, CQ_HITS and` | `Home after quitting: CQ_TOTAL, CQ_HITS, and` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |

## Checks

- `verify/standard/tests/test_CICatcher.py`: 108 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver08 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver08 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
