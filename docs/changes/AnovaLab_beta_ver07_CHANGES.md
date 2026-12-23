# AnovaLab_beta_ver07: changes (22 December 2026)

Round 126: pull request 132 mended the same programs, and it had something that beta ver06 had not. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix2_AnovaLab.py` builds this version from beta ver06.

## What changed

1. **"Tukey p for this pair" asked a question before it showed its answer.** After the p was worked out, the program asked whether to work out q crit too, which nobody had asked for and which takes 14 to 41 seconds on a G1. The page with the p now opens at once. Where q crit is missing, the page says where to get it: More, Tukey p.

No number changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_AnovaLab.py`: 84 checks, 0 failed. The new checks fail on beta ver06.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". The Dots page names Tukey and shows 0.8985 at once, 0.1746 for the next pair, and the same again after "Next method". Esc during the wait, and the start from Table, Checks, F and Dunnett, were seen in beta ver06 and tested on the PC here. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
