# TDist3D_beta_ver06: changes (22 December 2026)

Pull request 133. Beta ver05 came with pull request 132 and mended the same faults in its own way. This version takes its place, because it has been played on the Virtual Calculator. It is built from beta ver04, by `fix_TDist3D.py` and `fix3_TDist3D.py` in `verify/round126b/`. The list below is everything that changed since beta ver04. The change notes up to beta ver04 still hold, except where a line here says otherwise.

## What changed since beta ver04

1. **Every ν below 1 stopped the program** with "Error: Invalid input": the key ν−, a tap on the lowest curve, and 0.5 typed. The calculator's own STUDENT_CDF and STUDENT_ICDF refuse fewer than 1 degree of freedom. Below 1 the program now works out the tail and the critical value itself.
2. The help says so: "below ν = 1 the program's own tails".

From ν = 1 on nothing changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TDist3D.py`: 81 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". ν = 0.5 with the ν− key and with a tap on the lowest curve (164.558 and 0.446), 0.99 (13.014 and 0.297) and 1 (12.706 and 0.295); four of the six help pages were looked at. Before the number was raised, the same day: ν = 0.5 opens all three ways (the ν− key, a tap on the lowest curve, typed) and gives 164.558 and 0.446; eight values of ν from 0.5 to 1 agree with SciPy. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
