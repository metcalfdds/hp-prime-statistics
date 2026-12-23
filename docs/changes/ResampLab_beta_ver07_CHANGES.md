# ResampLab_beta_ver07: changes (22 December 2026)

Pull request 133. Beta ver06 came with pull request 132 and mended the same faults in its own way. This version takes its place, because it has been played on the Virtual Calculator. It is built from beta ver05, by `fix_ResampLab.py` and `fix3_ResampLab.py` in `verify/round126b/`. The list below is everything that changed since beta ver05. The change notes up to beta ver05 still hold, except where a line here says otherwise.

## What changed since beta ver05

1. **"BCa details" stopped the program** when the data had not been through the jackknife yet, because the calculator refuses to search in an empty text. The page now opens.
2. **z₀ on that page.** Once the page opened, it could show the z₀ of an earlier run (0.0000 at first). This happened when the acceleration a cannot be worked out, for example with the median of 1, 2, 2, 2, 3. z₀ needs only the proportion beside it, and it is now worked out from that every time.

No other number changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ResampLab.py`: 53 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". The BCa page opens before anything else (z₀ +0.1257, a +0.0119, BCa 95% 149.04 to 161.47), and it says the same after the CIs page. Before the number was raised, the same day: the BCa page opens at once, with the mean and the median. With 1, 2, 2, 2, 3 and the median z₀ was +0.0088 at a proportion of 0.5035 in a program just opened, and +0.0050 at 0.5020 after a run with other data, both right. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
