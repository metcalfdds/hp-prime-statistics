# LineupLab_beta_ver04: changes (22 December 2026)

Round 114: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `LineupLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round114/fix_LineupLab.py` builds this version from beta ver03.

## What changed

1. **The page of every number no longer names a winner.** It said "The larger area belongs to the lineup that helped the witnesses more" of 0.0598 against 0.0561, where the order turns round in 40% of the resamples of the same data. Now: "The larger one did better here; a small gap can be luck."
2. **With a typed percent of guilty suspects the counts are named as the study's,** "study: 39 culprit". At 1% guilty the panel read "8.7% right, 39 culprit, 4.2 innocent", and nothing said why 39 and 4.2 do not give 8.7%.
3. **Up and Down keep to 1% and 99%, as the form does.** From 99% the Up key gave 95%, and from 1% the Down key gave 5%. At either end a line says that nothing changed.
4. **With your own counts the panel and the menu say "as in your counts".** They said "As in the study, about half", whatever the counts were.
5. **Each chart keeps its picture.** Going from Sure back to the ROC curve drew the same chart again, about 1.8 s on a G1. A box says "Drawing the curves ..." when one is drawn.
6. **Sure has a Help key,** and Help opens at the page of the chart. The key Every, which was there, is on the ROC page and in the menu.
7. **A form comes back with what was typed** when a number or a list is refused, and its help lines show the limits.
8. **The tables explain Correct, False and Ratio** in the two lines above and below them.
9. **A ninth help page says what a study can and cannot tell,** with the limits of your own counts. The opening page says what to do first. A key or a tap without a job draws nothing.

No rate, ratio, area or proportion changed for the same counts.

## For the book and the pages

- The key Every on the page of the sure witness is Help now.
- Help has nine pages, not eight.
- If the text says that the simultaneous lineup helped the witnesses more in the look-alike study, it needs the same care as the screen.
- A picture of the page of the sure witness, of every number or of the help needs a new capture.
- The version number `beta ver03` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_LineupLab.py`: 107 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round114/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round114/calculator_check.md` has the steps.
- Limits: How long a chart takes was worked out from the number of steps, not measured. The two articles and the Handbook were not opened again; the counts are those that were checked for beta ver01.

## Choices that the screen explains

- The innocent suspect of the 2016 study is counted as the choices of anyone, divided by the size of the lineup: help page 3 and the page of every number say so.
- The areas end where the shorter curve ends: help page 5 says so.
