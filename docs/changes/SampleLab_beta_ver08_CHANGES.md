# SampleLab_beta_ver08: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 10 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Rossi, Berk and Lenihan` | `Rossi, Berk, and Lenihan` |
| `differ only at random, in age, in health and in all else.` | `differ only at random, in age, in health, and in all else.` |
| `in health, in effort and in everything else, measured or` | `in health, in effort, and in everything else, measured or` |
| `group, and followed for a year (Rossi, Berk and Lenihan` | `group, and followed for a year (Rossi, Berk, and Lenihan` |
| `Its parts, from the top: Downtown, Riverside, Westgate and` | `Its parts, from the top: Downtown, Riverside, Westgate, and` |
| `Draw, Method and n choose.  Tap a home to read it.` | `Draw, Method, and n choose.  Tap a home to read it.` |
| `sine or cosine.  Binomial, Poisson and table values come` | `sine or cosine.  Binomial, Poisson, and table values come` |
| `The idea comes from Urroz's SIMUL, SIMH and SIMUC for the` | `The idea comes from Urroz's SIMUL, SIMH, and SIMUC for the` |
| `A teaching aid, not validated for forensic, clinical or` | `A teaching aid, not validated for forensic, clinical, or` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |

## Checks

- `verify/standard/tests/test_SampleLab.py`: 175 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver07 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
