# ChaosLab_beta_ver04: changes (22 December 2026)

Round 121: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `ChaosLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round121/fix_ChaosLab.py` builds this version from beta ver03.

## What changed

1. **Three menu items say that the points start again:** Colors, Probabilities and Corners. They cleared up to 20,000 points without a word.
2. **The page of the fern says "All points are blue" when they are.** It said that each color is one of its four moves, and the menu offered "one for each corner" for a fern that has none.
3. **Help page 4:** each move shrinks the picture, and most of them also turn and shift it. It said that each move does all three; the move of the stem does not.
4. **Help opens at the page about the picture in sight:** page 3 from the bars, page 4 from the fern. The left key goes back.
5. **A key or a tap without a job draws nothing.** The page was drawn again.
6. **The opening page says what to do first:** tap Step five times, and then +1,000.

The rules, the moves, the picture and KG_VALS are the same as before.

## For the book and the pages

- A picture of the opening page or of help page 4 needs a new capture.
- The checked zip in `extras/showcase/` is still beta ver03's.

## Checks

- `verify/standard/tests/test_ChaosLab.py`: 43 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round121/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round121/calculator_check.md` has the steps.
- Limits: Barnsley (1988) and Sierpinski (1915) were not read, as the notes at the top of the program say.

## Choices that the screen explains

- 20,000 points at most: the note at the limit says so.
- The rule with no corner twice and the fern keep their own probabilities: a note says so when Menu, Probabilities is tapped.
