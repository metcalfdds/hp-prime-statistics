# RegressLab_beta_ver03: changes (22 December 2026)

Round 105 of 22 December 2026: a reading of the whole program, line by line, with its numbers worked again, found the faults below. `verify/round105/fix/fix_RegressLab.py` builds this version from beta ver02 by 31 exact, counted replacements. The file has 2,142 lines (beta ver02 had 2,094).

## What changed

1. **The version**: the banner, line 4, the version notes, and the opening page, line 2061.
2. **Help page 3 (lines 1949 to 1953)** said that when the probability above F is large "the new term earned nothing, and the degree before it is enough". Along an S-shaped curve that is false: 13 points of y = x³/20 - x/2 with small noise give x² 0.9374 above F and x³ below 0.0001 (R: 0.9374, 3E-15). It says "the data give no sign that the new term is needed.  Look at the next degree too before you stop: along an S-shaped curve x^2 adds little and x^3 a great deal." The lines below it moved down 11 pixels.
3. **Data (lines 1757 to 1766)** offered "In my lists (C0-C9, D0-D9)" and "An example", and asked for one x only, unless Menu, Several predictors, had been chosen first. It offers "My lists: a curve, one x", "My lists: several predictors" and "An example". Cancel, or lists that cannot be used, leave the model as it was.
4. **The marker's ends (lines 1842 to 1846)**: with x from 8.3 to 22.0 the message said "from 6.9 to 23.4" and refused 6.9 (the end is 6.93). The ends are compared as they are shown, and the form names them: "A value of x from 6.9 to 23.4" (it said "that the chart shows").
5. **R² below 1 (line 264 and its seven uses)**: the quintic on Galileo's seven points printed "R² 1.0000"; it is 0.9999621. It prints "R² > 0.9999". A fit through every point keeps 1.0000.
6. **"Working ..."** shows while a fit is made: + and -, new lists, an example, a level, a change of model, a degree tapped on the Model page (2.0 to 3.2 s on Galileo, an estimate for a G1).
7. **View (lines 520, 822, 1011)**: the bands and the curve's range are worked out after a new fit only. On the quintic the residuals take 0.2 s for 1.4, the fit 0.9 for 2.7.
8. **Help page 6 (line 1996)** promised that "a very small probability keeps its digits", and every page prints "< 0.0001". It says "because 1 minus a tail loses a small tail's digits".
9. **Help page 5 (line 1976)**: "The band for the mean: where the true curve plausibly runs."

No coefficient, test, interval or band changed.

## For the book

New pictures: the opening page; the Data menu; help pages 3, 5 and 6; any page with Galileo's degree 5 (chart, Model, Every number, and the line in the catalog's box); the marker's form; the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the README files and the web pages for the old words and for "R² 1.0000". Only `docs/changes/RegressLab_beta_ver01_CHANGES.md` has it, for a fit through every point, where it stands. Program pages that name the version, `program-index/index.html`, the README files, the starter pack and the Prime Loader, still carry beta ver02.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_RegressLab.py`, its output beside it: 24 passed, 0 failed. It plays the entries that showed each fault on beta ver02 and on this version in the runner `ppl2.py`, and compares the numbers with R or with a count in Python.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No new routine name is used by another program.

## On a G1 or a G2

1. Press + four times: "Working ..." shows each time, and at degree 5 the chart says "R² > 0.9999".
2. View four times: the pictures come faster from the second time on.
3. Put three lists of the same length in C1, C2, C3. Data, My lists: several predictors: it asks for predictor 1, then predictor 2.
4. Data, My lists: several predictors, Esc at the first question: the chart is as it was.
5. Tap the numbers at the right: the form names the two ends; type the lower one: it is taken.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- With 500 points one + still takes 15 to 18 s on a G1, now with a word.
- s, the typical miss, is explained on no page.
