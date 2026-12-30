# ResampLab_beta_ver12: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver11 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 11 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Needs two groups: load MockJury, Rossi or 5 v 5, or put group B in D2.` | `Needs two groups: load MockJury, Rossi, or 5 v 5, or put group B in D2.` |
| `Needs two groups of 2 or more: load MockJury, Rossi or 5 v 5, or use D1 and D2.` | `Needs two groups of 2 or more: load MockJury, Rossi, or 5 v 5, or use D1 and D2.` |
| `Tap Once, x10, x100 or x1000.` | `Tap Once, x10, x100, or x1000.` |
| `, A > B or A < B.  Decide it first.` | `, A > B, or A < B.  Decide it first.` |
| `Buttons: Once, x10, x100, x1000, Reset, More.  More shows Ha, Stat, Exact, Info, CIs, BCa, Level (90/95/99%) and Help.  The + key does what Once does, Enter opens the menu, and Esc goes back or stops a long run.` | `Buttons: Once, x10, x100, x1000, Reset, More.  More shows Ha, Stat, Exact, Info, CIs, BCa, Level (90/95/99%), and Help.  The + key does what Once does, Enter opens the menu, and Esc goes back or stops a long run.` |
| `Tap a dot, a bar or the red line to be told what it is; tap the lines at the bottom for the details.` | `Tap a dot, a bar, or the red line to be told what it is; tap the lines at the bottom for the details.` |
| `Home: RS_P (plus-one p), RS_PX (exact p or -1), RS_NB (B), RS_OBS (observed), RS_PCT and RS_BCA (interval ends), RS_STAR (the bootstrap values).` | `Home: RS_P (plus-one p), RS_PX (exact p or -1), RS_NB (B), RS_OBS (observed), RS_PCT, and RS_BCA (interval ends), RS_STAR (the bootstrap values).` |
| `DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical or legal use; do not rely on its results for legal purposes.` | `DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical, or legal use; do not rely on its results for legal purposes.` |
| `Rossi, Berk & Lenihan (1980) Money, Work,` | `Rossi, Berk, & Lenihan (1980) Money, Work,` |
| `Compare the percentile, BCa and t-intervals.` | `Compare the percentile, BCa, and t-intervals.` |
| `Teaching aid only. Not validated for clinical, forensic or legal use. Do not rely on its results for legal purposes.` | `Teaching aid only. Not validated for clinical, forensic, or legal use. Do not rely on its results for legal purposes.` |

## Checks

- `verify/round105/test/test_ResampLab.py`: 24 checks, 0 failed.
- `verify/standard/tests/test_ResampLab.py`: 53 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver11 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver11 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
