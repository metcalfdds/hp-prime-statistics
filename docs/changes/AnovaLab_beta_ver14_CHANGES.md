# AnovaLab_beta_ver14: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver13 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 9 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `3 here (the PPL engine). Use Bonferroni, Holm or Scheffe.` | `3 here (the PPL engine). Use Bonferroni, Holm, or Scheffe.` |
| `use Bonferroni, Holm or Scheffe.` | `use Bonferroni, Holm, or Scheffe.` |
| `The arrow keys, the + and − keys and Enter can do all a tap does.` | `The arrow keys, the + and − keys, and Enter can do all a tap does.` |
| `BONFRNI, SDHYP, SDINT, STDTEST, STDEVCI and` | `BONFRNI, SDHYP, SDINT, STDTEST, STDEVCI, and` |
| `Powell & Konnerth 1977, with a u` | `Powell, & Konnerth 1977, with a u` |
| `clinical or legal use.` | `clinical, or legal use.` |
| `SST, SSTr, SSE = the total, treatment and error sums of` | `SST, SSTr, SSE = the total, treatment, and error sums of` |
| `Put y in D1, the A codes in D2 and the B codes in D3: three lists of the same length.` | `Put y in D1, the A codes in D2, and the B codes in D3: three lists of the same length.` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |

## Checks

- `verify/round105/test/test_AnovaLab.py`: 20 checks, 0 failed.
- `verify/standard/tests/test_AnovaLab.py`: 100 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver13 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver13 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
