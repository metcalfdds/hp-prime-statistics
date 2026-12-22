# SampDist_beta_ver02: changes (22 December 2026)

Round 110: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `SampDist_beta_ver01_CHANGES.md` still holds, its calculator steps too. `verify/round110/fix_SampDist.py` builds this version from beta ver01.

## What changed

1. **Numbers keep the decimals they need.** With σ = 0.004 the page read "σ = 0.00,  σx̄ = 0.00/√40 = 0.0006", and the label on the curve "population (σ = 0.00)". μ, σ, the bounds and σ/√n now have as many decimals as it takes, so σ/√n can be worked out by hand from the line: 0.004/√40 = 0.0006325.
2. **The bounds that the form offers are taken.** With μ = 10,000 the form filled in b = μ + σ/√n and then refused it, because bounds stopped at 10,000. They go from -20,000 to 20,000 now.
3. **Words in place of a second equals sign.** "z = 1.6449 = 5.000%" said that z equals a percentage. It is "z = 1.6449;  shaded area = 5.000%" now, and a sentence says what the number means: "About 72 of 1,000 samples have a mean in the shaded part."
4. **Areas near 0 and 1.** The area between 500 and 600 on a curve around 0 read "= 0.000000"; it reads "< 0.000001" now, and an area just below 1 "> 0.999999". Only an empty region (a = b) is exactly 0.
5. **Tail brings back no old bound.** With one bound at 97 moved to 96, pressing Tail twice gave "between 96 and 97": the 97 was the bound from before the move. The pair is symmetric about μ again.
6. **A bound far away leaves the picture alone.** A bound of 500 on N(0, 1) stretched the axis until the curve was a line. The picture keeps its width now, and a note says that the bound is outside it.
7. **The forms say every limit and ask again.** A number that is not allowed went back to the menu with everything typed lost. The two-tailed α says that it is both tails together.
8. **Messages while it works** when Watch or the opening of Compare is skipped (up to 7 s on a G1), and at a new n.
9. **An opening page, a third help page (words, limits with their reasons, version), and Help on the graph** behind Enter. Esc leaves the help at once.
10. **Layout.** The last label under the axis of Compare could run off the right edge, and a line of its panel lay on the frame.

No probability, critical value or standard error changed.

## For the book and the pages

- A picture of the result graph, of Compare or of help 1 and 2 needs a new capture: the panel has a sentence now, and the help says 1/3 and 2/3.
- A step that says "a bound from -10,000 to 10,000" must say 20,000.
- The program opens with a page before the menu: a step list that starts at the menu needs "press any key" first.
- The version number `beta ver01` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_SampDist.py`: 251 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round110/calculator_check.md` has the steps.
- Limits: The way a finger drags a bound was tried by sending positions, not with a finger.

## Choices that the screen explains

- Watch draws each mean straight from the blue curve when n is above 100: drawing every value would take too long.
- α from 0.001 to 0.2: real-world values (Roger, 2 November 2026).
- μ to ±10,000, σ to 1,000, n to 10,000: reasonable limits (Roger, 5 November 2026).
