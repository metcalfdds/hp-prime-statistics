# SeriesLab_beta_ver03: changes (22 December 2026)

Round 121: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `SeriesLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round121/fix_SeriesLab.py` builds this version from beta ver02.

## What changed

1. **The truth stays on the last line after New.** Help page 2 asks students to compare the jump with it and to tap New; New put "Forty-eight new counts." there, and so did a new seed and Back to the start. The note now stands under the title.
2. **The page says that the orange line gives the two parts:** "By the orange line, the trend made ... of that change, and the jump at the red line made the other ...". It gave the trend's part as a fact, about 2 either way with a trend of 0.
3. **Help page 2 says how far the jump strays:** usually within 4 of the truth. It said "near the truth".
4. **Help page 1 speaks of the start.** It said "the real effect is 0" with any real effect on the slider.
5. **Help page 3:** with a trend of 0 the change and the jump are "usually within 4 of each other"; it said that they nearly agree. It says that the two sliders and the red line need a finger.
6. **Seed 0 after a seed starts from the clock.** The numbers went on from the last seed, the same on every calculator that had used it.
7. **The left key goes back in help.** The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.
8. **The opening page says what to do first,** and that the program is not validated for forensic or legal use.

The counts, the averages, the change, the trend's part, the jump and IT_VALS are the same as before, also with a seed.

## For the book and the pages

- Where the text quotes "The trend that was already under way" or "What is left is the jump", the page reads otherwise now.
- A picture of the page, of the opening page or of help pages 1 to 3 needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_SeriesLab.py`: 25 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round121/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round121/calculator_check.md` has the steps.
- Limits: Bachman and Schutt (2024) was not opened. How far the jump strays was found with 40,000 series in Python.

## Choices that the screen explains

- The counts have a trend and no season: the notes at the top of the program say so.
- Month 7 to 42 for the red line, so that each side has at least six months: help page 3 gives the limits.
