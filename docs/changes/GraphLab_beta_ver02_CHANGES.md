# GraphLab_beta_ver02: changes (22 December 2026)

Round 119: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `GraphLab_beta_ver01_CHANGES.md` still holds, its calculator steps too. `verify/round119/fix_GraphLab.py` builds this version from beta ver01.

## What changed

1. **With two equal numbers no page says that the bars exaggerate.** It said so in red under "The two numbers are equal, and so are the two bars." Now: "With no change between the numbers, no bar can exaggerate."
2. **The size of the picture is exact:** 1.41 times as tall and 2.00 times the area, beside "100.0% more". It was worked out from whole pixels: 1.42, 2.01, and at 3.0 times 3.06.
3. **The lie factor has two decimals.** With the axis at 20 it said 1.0, an honest graph, over "the bars exaggerate"; it is 1.02.
4. **"The eye takes in a picture's whole area, not only its height."** The page said that the eye judges a picture by its area, as a fact, and help page 2 that twice the area looks about twice as big. People see big areas as somewhat too small, and help says so.
5. **Help opens at the page about the screen in sight,** and the left key goes back. A key or a tap without a job draws nothing.
6. **The opening page says what to do first.** It also says that the numbers are made up and that the program is not validated for forensic or legal use.

The bars, the pictures and the two lie factors are worked out as before.

## For the book and the pages

- Where the text gives 1.42 or 2.01 for the picture, it is 1.41 and 2.00 now.
- A picture of either page, of the opening page or of help page 2 needs a new capture.
- The version number `beta ver01` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_GraphLab.py`: 23 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round119/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round119/calculator_check.md` has the steps.
- Limits: Tufte's and Huff's books were not opened. That people see big areas as somewhat too small is general knowledge of the literature on judging size, not looked up.

## Choices that the screen explains

- The axis starts at most 20 below the smaller number: help page 1 says so.
- The lie factor of a picture goes by its area: the line itself and help page 3 say so.
