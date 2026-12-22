# BiNorm3D_beta_ver04: changes (22 December 2026)

Round 112: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `BiNorm3D_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round112/fix_BiNorm3D.py` builds this version from beta ver03.

## What changed

1. **Nothing false at zero correlation.** At ρ = 0 the page from above said "The magenta line is flatter than the ridge", and the target said that the ellipse holds half of the pairs "in less area". A round bell has no ridge, and there the ellipse is the circle. Both pages now say what holds for the ρ on the screen.
2. **A sentence under the surface** says what it shows: "High where pairs (x, y) are common: high x goes with high y." With the slice on: "REGRESSION TO THE MEAN: x is 1.50 SD out, average y only 0.90".
3. **"The average y" stands beside E[Y | x],** which a first-year student has not met.
4. **Turned and seen from** where two Greek letters stood without a word.
5. **A message while a new ρ is worked out** (about 1.4 s on a G1), while the pictures are timed, and at the start. Frame timing puts the surface back where it was; it left it turned by 20 degrees.
6. **Help opens at the page of the view on the screen,** and has two more pages: the words, and the limits and the sources. Regression to the mean is said "on average", and the ridge along y = x is no longer claimed for every ρ.
7. **The slice says where it stops (2.9),** and a new ρ says that it cleared the shots. A key without a job draws nothing.
8. **The surface is drawn 8% lower,** to make room for the sentence. The scale is still the same for every ρ.

No density, ellipse, CEP or slice changed.

## For the book and the pages

- A picture of the surface, the target or the help needs a new capture.
- Help has eight pages, not six.
- The version number `beta ver03` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_BiNorm3D.py`: 151 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round112/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round112/calculator_check.md` has the steps.
- Limits: The touch was tested with a finger that the runner moves, not on a real screen. How long a frame takes was not measured on a G1.

## Choices that the screen explains

- ρ stops at 0.9 and −0.9: at 1 the bell collapses onto a line; the refusal and help page 8 say so.
