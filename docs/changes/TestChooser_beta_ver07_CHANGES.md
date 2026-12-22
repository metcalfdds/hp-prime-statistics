# TestChooser_beta_ver07: changes (22 December 2026)

Round 125: what the Virtual Calculator showed in beta ver06 (1 of 3 steps as listed and two in part, 22 Dec 2026). Everything in `TestChooser_beta_ver06_CHANGES.md` still holds, except where a line here says otherwise. `verify/round125/fix_TestChooser.py` builds this version from beta ver06.

## What changed

1. **The soft keys after a right answer in the quiz.** Any tap opened the details, a tap on Back, Quit, Guide or Table too. Those keys now do what they say.
2. **The orange frame** of the chosen path has no inner line any more; it touched the tall letters.

No test, case or answer changed.

## For the book and the pages

- A picture of the Guide with a chosen path needs a new capture.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TestChooser.py`: 53 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round125/calculator_check.md` has the steps.
- Limits: Whether the suggested test is the best choice for a real study was judged by reading.
