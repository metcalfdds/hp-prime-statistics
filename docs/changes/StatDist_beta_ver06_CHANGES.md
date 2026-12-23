# StatDist_beta_ver06: changes (22 December 2026)

Round 126: pull request 132 mended the same programs, and it had some things that beta ver05 had not. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix2_StatDist.py` builds this version from beta ver05.

## What changed

1. **A value far from the curve was not to be seen, and nothing said so.** Beta ver05 kept the curve whole but left the line of x out without a word. The plot now says "<< x is off the plot" or "x is off the plot >>", and the same for a and b.
2. **The arrows and the zoom lost the curve** in that case, because they followed the far value. They stay with the curve now.
3. **A value counts as far from 5 windows on** (beta ver05: from 10). With x = 60 on the standard Normal the curve had been a tenth of the plot wide.

No probability changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StatDist.py`: 314 checks, 0 failed. The new checks fail on beta ver05.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge. 8 of them ended early, where the program asks the calculator's algebra (CAS), which the PC does not have.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". Normal with x = −10,000: "<< x is off the plot", also after the Right arrow, Zoom+, Zoom− and 0. With a = −9,000 and b = 9,000 both are named. x = 60 and x = 1.96 are right, and Student t with df 0.5 and 0.9 is as in beta ver05. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
