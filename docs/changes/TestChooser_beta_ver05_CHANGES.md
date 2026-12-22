# TestChooser_beta_ver05: changes (22 December 2026)

Round 123: the choices of this program that were Roger's. He was asked about eleven of them on 22 December 2026 and answered "Make all 11". Everything in `TestChooser_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round123/fix_TestChooser.py` builds this version from beta ver04.

## What changed

1. **Quiz case 7 accepts Mann-Whitney too.** The blood alcohol of stopped drivers has many zeros and a long tail, so a rank test is a fair answer beside the t-test. Picking it now counts as right, and a green line says why: skewed measurements may go to ranks. Help page 2 says that four cases accept a second test.

The other 19 cases, the guide, the table and the details pages are as they were.

## For the book and the pages

- An answer key for the quiz needs Mann-Whitney as a second answer for case 7.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TestChooser.py`: 43 checks, 0 failed.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round123/calculator_check.md` has the steps.
- Limits: Whether the suggested test is the best choice for a real study was judged by reading, not by a calculation.
