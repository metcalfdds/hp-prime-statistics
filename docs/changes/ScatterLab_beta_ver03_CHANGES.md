# ScatterLab_beta_ver03: changes (22 December 2026)

Round 105 of 22 December 2026: a reading of the whole program, line by line, with its numbers worked again, found the faults below. `verify/round105/fix/fix_ScatterLab.py` builds this version from beta ver02 by 33 exact, counted replacements. The file has 2,806 lines (beta ver02 had 2,755).

## What changed

1. **The version**: the banner, line 4, and the version notes.
2. **High leverage with few points (lines 1364 to 1368, help page 4 at line 2437)**: with 3 points and the far-out one, h = 0.83 and the note said "Low leverage: little pull on the slope.", because h > 4/n cannot be met when 4/n is 1. h of 0.5 or more counts as high too: "High leverage (h ≥ 0.5): it swings the slope." Help 4 says "above 4/n (twice the average), or 0.5, is high."
3. **An arrow key moves one number (lines 1688 to 1693)**: Right took point 1 of Anscombe's set 1 from (10, 8.04) to (12, 8.0): the other number was rounded to the plot's grid with no word. It goes to (12, 8.04).
4. **Points exactly on a line (line 1085)**: in 12-digit arithmetic 225 of 825 exact lines through 3 points left an SSE of about 1E-22, and the inference page gave a t of 1E10 or more and "reject H₀". An SSE no larger than n times the square of 2E-11 of the largest number in the fit is 0 now, and the page says "Every point is on the line". 400 real scatters, some very tight, keep every number.
5. **The inference page says what it found (lines 2346 to 2360)**: "The slope is clearly not 0: y tends to rise as x rises." (or fall), or "The points do not show a clear straight-line relation."
6. **Help page 7 (lines 2484, 2485)** names SE (standard error), df (degrees of freedom) and α. Its first paragraph is one line shorter to make room, and its lines are 13 pixels apart.
7. **The label of a data set (line 1519)** gets ", changed" once a point is added, moved or deleted. "Your points" stays.
8. **Frames (lines 1446, 2665 to 2688, 2778 to 2791)**: a tap or a drag drew its last frame twice; the 95% bands took most of the time. The bands wait until the finger lifts, the last frame is not drawn again, and a key with no use draws nothing. A new point with the bands on takes 1.4 s for 2.1, without them 0.4 for 0.6 (estimates for a G1).

No line, r, SSE of a real scatter, test or interval changed.

## For the book

New pictures: the inference page; help pages 4 and 7; a data set shown after a point was moved, added or deleted; the far-out point with 5 points or fewer; the Program Catalog.

## For the book and the pages

`docs/scatterlab-guide.md` said "High leverage (h > 4/n)" and nothing of the arrow keys' rounding: four places of it were brought up to date. Nothing else in `docs/book/`, the README files or the web pages states the old behaviour. Program pages that name the version, `program-index/index.html`, the README files, the starter pack and the Prime Loader, still carry beta ver02.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_ScatterLab.py`, its output beside it: 29 passed, 0 failed. It plays the entries that showed each fault on beta ver02 and on this version in the runner `ppl2.py`, and compares the numbers with R or with a count in Python. The runner has no CAS, so the calculus page was not run.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No new routine name is used by another program.

## On a G1 or a G2

1. Tap three points on a rising line, Menu, Add a far-out point, Up twice: "High leverage (h ≥ 0.5)".
2. Data, Anscombe set 1, +, Right: the note shows (12.0, 8.0); Menu, Save to C1, C2, and look in Statistics 2Var: y is 8.04. The label ends ", changed".
3. Menu, Type a point: (0, 1), (1, 1.5), (4, 3). Menu, Inference: "Every point is on the line".
4. Data, Poverty vs crime, Menu, Bands, then drag a point: the bands go away during the drag and come back.
5. Menu, Help, page 7: the last line stays clear of the footer.

## A choice for Roger

- **Esc in Add mode quits at once**, and the typed points are gone at the next start. The note line and help page 6 say "Esc = quit", so it is on purpose; a question before leaving would be new.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version. Item 4's remainder was found by 12-digit arithmetic on a PC, not on a calculator.
- Fisher's z is named on the inference page and not explained there.
