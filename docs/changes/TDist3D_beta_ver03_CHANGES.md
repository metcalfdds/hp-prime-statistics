# TDist3D_beta_ver03: changes (22 December 2026)

Round 111: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `TDist3D_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round111/fix_TDist3D.py` builds this version from beta ver02.

## What changed

1. **A sentence under each view.** "ν = 3: 13.9% of t-values fall beyond ±2 (normal curve: 4.6%)." The first screen had only numbers in a corner.
2. **The numbers can be read at every angle.** They stand on a white ground; before, after two or three presses of an arrow the surface ran through them.
3. **Numbers on the axes,** the name of the normal curve on the screen at every angle, and the two angles in words: "Turned 35°, seen from 30° up".
4. **"By ν = 30, close to normal"** replaces "by ν = 10 the curve is nearly normal", which stood under 7.3% against 4.6% beyond ±2.
5. **The Curves view answers faster.** Its eleven curves are drawn once and kept: the first picture takes about 1.3 s on a G1, each one after it a quarter of that. A key without a job draws nothing.
6. **The opening page appears at once,** says what the program is for and what to do first, and shows "Working out the curves ..." while it works.
7. **Frame timing puts the surface back.** It left it turned by 20°, and said nothing while it ran.
8. **Six help pages:** the words, and the limits and sources, are new. "ν− and ν+ move the red slice up the ladder" was right for ν+ only and is gone.

No height, peak, t crit or probability changed.

## For the book and the pages

- A picture of the 3-D view, of the Curves view or of the opening page needs a new capture.
- `docs/tdist3d-guide.md` is brought up to date with this version.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TDist3D.py`: 76 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round111/calculator_check.md` has the steps.
- Limits: The times are worked out from the number of statements, not measured on a calculator.

## Choices that the screen explains

- The surface stops at ν = 10: beyond it the curves lie within a pixel of each other; the Curves view shows any ν up to 1,000.
