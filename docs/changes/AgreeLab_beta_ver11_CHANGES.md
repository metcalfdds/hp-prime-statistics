# AgreeLab_beta_ver11: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver10 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 16 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `AgreeLab help 2/9: SE, CI and the test` | `AgreeLab help 2/9: SE, CI, and the test` |
| `There are two (Fleiss, Cohen & Everitt 1969):` | `There are two (Fleiss, Cohen, & Everitt 1969):` |
| `PABAK = (k po - 1)/(k - 1) (Byrt, Bishop & Carlin 1993) is po` | `PABAK = (k po - 1)/(k - 1) (Byrt, Bishop, & Carlin 1993) is po` |
| `Report po, the margins and kappa together, not kappa alone.` | `Report po, the margins, and kappa together, not kappa alone.` |
| `for kappa (Fleiss, Cohen & Everitt 1969).` | `for kappa (Fleiss, Cohen, & Everitt 1969).` |
| `only (Fleiss, Nee & Landis 1979,` | `only (Fleiss, Nee, & Landis 1979,` |
| `Report the kappa, its CI, po and the table.` | `Report the kappa, its CI, po, and the table.` |
| `forensic, clinical or legal use.  AgreeLab beta ver10, 2026.` | `forensic, clinical, or legal use.  AgreeLab beta ver10, 2026.` |
| `no SE, CI or p:` | `no SE, CI, or p:` |
| `No SE, CI or p here:` | `No SE, CI, or p here:` |
| `no SE, CI or p` | `no SE, CI, or p` |
| `1.96 SE, SE from Fleiss, Cohen & Everitt (1969). A large-sample interval: rough for small N.` | `1.96 SE, SE from Fleiss, Cohen, & Everitt (1969). A large-sample interval: rough for small N.` |
| `PABAK = (k po - 1)/(k - 1), Byrt, Bishop & Carlin (1993): po rescaled. 1 = perfect; 0 = what guessing evenly among the` | `PABAK = (k po - 1)/(k - 1), Byrt, Bishop, & Carlin (1993): po rescaled. 1 = perfect; 0 = what guessing evenly among the` |
| `(Fleiss, Nee & Landis 1979)` | `(Fleiss, Nee, & Landis 1979)` |
| `The SE of Fleiss, Nee & Landis (1979) is right only when kappa = 0, so it gives a test of 'no better than coincidence' but no CI.` | `The SE of Fleiss, Nee, & Landis (1979) is right only when kappa = 0, so it gives a test of 'no better than coincidence' but no CI.` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |

## Checks

- `verify/standard/tests/test_AgreeLab.py`: 141 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver10 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver10 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
