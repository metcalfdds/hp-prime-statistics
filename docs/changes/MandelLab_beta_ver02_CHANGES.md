# MandelLab_beta_ver02: changes (22 December 2026)

Round 118: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `MandelLab_beta_ver01_CHANGES.md` still holds, its calculator steps too. `verify/round118/fix_MandelLab.py` builds this version from beta ver01.

## What changed

1. **Back brings back the steps with the place.** After Seahorse Valley (256 steps) Back showed the whole set with 256 steps where it had 64: 312 pixels different, and 1.7 times the work.
2. **A picture that was stopped can be finished.** Help, the menu or a refusal during the drawing left it unfinished for good. After these it is drawn again, and after another key a tap on the line at the top finishes it; the line says so.
3. **The magnification says "about" where it is rounded:** "about 1,540 times" for 1,536.
4. **A sentence says what is seen:** "Black points never run away.  Tap a place to look closer." under the first picture, and the name of each of the six places.
5. **"Drawing" warns when it takes longer,** from 256 steps on, and when PPL draws, which takes minutes.
6. **MicroPython rounds the whole numbers that it reads.** int() cuts, and the Virtual Calculator had given it 1,999 for 2,000 in another program.
7. **Help opens at page 1, and at page 3 (Try it) once you have moved;** the left key goes back. The opening page says what to do first, and a key without a job draws nothing.

No point of a picture is worked out in another way, and the colors are the same.

## For the book and the pages

- The programmers' section may show the first picture with its second line: it reads otherwise now.
- The version number stands in `extras/showcase/README.md`.
- The checked zip in `extras/showcase/` is still beta ver01's.

## Checks

- `verify/standard/tests/test_MandelLab.py`: 53 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round118/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round118/calculator_check.md` has the steps.
- Limits: The MicroPython part ran in Python on a PC, not in the calculator's MicroPython. The speed on a calculator was not measured.

## Choices that the screen explains

- Colors draws the whole picture again: help page 3 says so.
- PPL draws no picture narrower than 3E-7, MicroPython none narrower than 1E-10: the note "This is as far in as the calculator's numbers can go.".
