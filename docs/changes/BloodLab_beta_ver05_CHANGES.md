# BloodLab_beta_ver05: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver04 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 10 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `edge and small stains nearby.` | `edge, and small stains nearby.` |
| `W/L, add them and take the square root to estimate the SD of` | `W/L, add them, and take the square root to estimate the SD of` |
| `A folded, curved or absorbent surface can distort the outline.` | `A folded, curved, or absorbent surface can distort the outline.` |
| `One angle cannot establish what happened, who was there or` | `One angle cannot establish what happened, who was there, or` |
| `measurements, Math for calculations and Cannot when the` | `measurements, Math for calculations, and Cannot when the` |
| `In Settings and Quit, choose smooth, rough or random.` | `In Settings and Quit, choose smooth, rough, or random.` |
| `limits in degrees, number saved, mean signed error and SD of` | `limits in degrees, number saved, mean signed error, and SD of` |
| `Width, length and tail shape cannot` | `Width, length, and tail shape cannot` |
| `Tap Mark for the right end, top and bottom. Skip the tail.` | `Tap Mark for the right end, top, and bottom. Skip the tail.` |
| `forensic or legal use. Do not use for casework.` | `forensic, or legal use. Do not use for casework.` |

## Checks

- `verify/standard/tests/test_BloodLab.py`: 141 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver04 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver04 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
