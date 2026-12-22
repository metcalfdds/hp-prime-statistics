# TDist3D_beta_ver05: changes (22 December 2026)

Round 126: found on the Virtual Calculator. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix_TDist3D.py` builds this version from beta ver04.

## What changed

1. **Every ν below 1 stopped the program** with "Error: Invalid input": the key ν−, a tap on the lowest curve, and 0.5 typed. The calculator's own STUDENT_CDF and STUDENT_ICDF refuse fewer than 1 degree of freedom. Below 1 the program now works out the tail and the critical value itself.
2. The help says so: "below ν = 1 the program's own tails".

From ν = 1 on nothing changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TDist3D.py`: 76 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". ν = 0.5 opens all three ways (the ν− key, a tap on the lowest curve, typed) and gives 164.558 and 0.446; eight values of ν from 0.5 to 1 agree with SciPy. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
