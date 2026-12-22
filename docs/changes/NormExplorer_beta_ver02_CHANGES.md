# NormExplorer_beta_ver02: changes (22 December 2026)

Round 110: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `NormExplorer_beta_ver01_CHANGES.md` still holds, its calculator steps too. `verify/round110/fix_NormExplorer.py` builds this version from beta ver01.

## What changed

1. **The 0 key works.** It centers the window. The program asked for key 42, which is the 1 key; the 0 key is 47 (Virtual Calculator, 22 December 2026).
2. **No area reads 0.0000 or 1.0000.** The area below 190 on N(100, 15) read 1.0000; it reads "> 0.9999" now. An area is never exactly 0 or 1.
3. **Numbers as typed.** σ = 0.125 read 0.13 on the picture, and a σ of 0.0025 read "< 0.01". The worked line of the z-solver rounded what was typed to two decimals, so that it did not give the answer beside it.
4. **The line left in Home belongs to the last result.** After the z-solver it gave the new z and x with the area of an earlier page.
5. **The power picture asks for μ₂** in the same form as α. It used whatever second mean was left over.
6. **Every result in a sentence,** such as "That is about 2 of 100 values above x."
7. **The standardize animation can be seen.** For N(100, 15) the curve was a flat line, and at the end a spike. The window and the height go with σ now, so the shape stays and the axis changes, which is what standardizing does. A key or a tap ends it, the last picture stays until a key, and N(0,1) says that there is nothing to do.
8. **"N(0,1) reference does not fit at this scale"** stood on nearly every picture. It shows once, when Ref is switched on.
9. **With an area on the picture its numbers stand at the top,** where the bands block pushed them onto the curve.
10. **Limits.** In the Explorer μ stops at ±10,000, σ at 1,000 and a boundary at the edge of the window, each with a word. Two equal boundaries are asked for again. A solver that changes the curve says so, and so does a new curve that clears the histogram.
11. **"Working ..."** while 1,000 or 5,000 values are drawn (12 s on a G1 without MicroPython), and MicroPython rounds the number of values and does not cut it.
12. **An opening page, seven help pages with the words, the limits and the sources, and Help on a third row of soft keys in the Explorer.** Esc leaves the help at once, and the version is on the screen.

No area, critical value, percentile or z changed.

## For the book and the pages

- A picture of a result, of the animation or of the help needs a new capture.
- The program opens with a page before the menu: a step list that starts at the menu needs "press any key" first.
- The Power picture asks for two numbers now: μ₂ first, then α.
- The version number `beta ver01` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_NormExplorer.py`: 86 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round110/calculator_check.md` has the steps.
- Limits: The MicroPython sampler did not run here; the slower one of the program did. A drag was tried by sending positions, not with a finger.

## Choices that the screen explains

- α from 0.001 to 0.2: real-world values (Roger, 2 November 2026).
- μ to ±10,000, σ to 1,000: reasonable limits (Roger, 5 November 2026).
- The bars cover μ ± 4σ: values further out are counted in n but have no bar; help 7 says so.
