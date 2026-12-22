# TestChooser_beta_ver06: changes (22 December 2026)

Round 124: what the Virtual Calculator showed in beta ver05 (2 of 3 steps as listed, and in the third the list was wrong, not the program, 22 Dec 2026). Everything in `TestChooser_beta_ver05_CHANGES.md` still holds, except where a line here says otherwise. `verify/round124/fix_TestChooser.py` builds this version from beta ver05.

## What changed

1. **The reason stays.** In the quiz the reason for a right answer stood for 0.6 seconds. It now stays until a key or a tap: "Right!  Any key or tap = its details, Back = menu".
2. **The orange frame** of the chosen path in the Guide no longer touches the first line of text.
3. **Signed ranks need symmetry.** The pages of the paired and the one-sample t-test sent skewed data to the Wilcoxon signed-rank test. That test assumes symmetry, as its own page says. The two pages now say: "Signed ranks?  Check symmetry of the diffs." and "Signed ranks?  Check symmetry first." ChatGPT pointed this out in its review of the book.

No test, case or answer changed.

## For the book and the pages

- Where the text says that the details come by themselves after a right answer, say that a key or a tap opens them.
- Where the text sends skewed differences to signed ranks, it needs the new words.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TestChooser.py`: 47 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round124/calculator_check.md` has the steps.
- Limits: Whether the suggested test is the best choice for a real study was judged by reading.
