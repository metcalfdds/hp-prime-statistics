# AnovaLab_beta_ver07: changes (22 December 2026)

Pull request 133. Beta ver06 came with pull request 132 and mended the same faults in its own way. This version takes its place, because it has been played on the Virtual Calculator. It is built from beta ver05, by `fix_AnovaLab.py` and `fix2_AnovaLab.py` in `verify/round126b/`. The list below is everything that changed since beta ver05. The change notes up to beta ver05 still hold, except where a line here says otherwise.

## What changed since beta ver05

1. **"Tukey p for this pair" worked the p out, and the page went on showing Holm's.** The page now changes to Tukey's method, as it already did after "Tukey p for every pair". From a page that shows no Tukey p (Table, Checks, F, Dunnett) it also goes to the Dots page, where the pair is. After Esc the method stays as it was. The page opens at once, and where q crit is missing it says where to get it: More, Tukey p.

No number changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_AnovaLab.py`: 85 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". The Dots page names Tukey and shows 0.8985 at once, 0.1746 for the next pair, and the same again after "Next method". Esc during the wait, and the start from Table, Checks, F and Dunnett, were seen the same day in the version this one is built from, and are tested on the PC. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
