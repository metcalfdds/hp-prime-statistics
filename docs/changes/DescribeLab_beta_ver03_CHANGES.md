# DescribeLab_beta_ver03: changes (22 December 2026)

Round 113: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `DescribeLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round113/fix_DescribeLab.py` builds this version from beta ver02.

## What changed

1. **Each row of the statistics says what it is,** and by which rule the table gives it: "s, the standard deviation: a typical distance from the mean." "Here: every value is put at its class's mark." Until now no screen and no help page said what s and IQR stand for.
2. **The red marker follows the finger.** The gray steps behind the ogive were counted again for 276 columns at every move, about 2.7 s on a G1. They are counted once for each set of classes.
3. **The mode is no longer said to come from an even spread.** The note under the statistics put it with the median and the quartiles; it leans to the larger neighbor of the fullest class.
4. **A box says so while the program works,** for example "Counting 5,000 values ...", where the old page stood still for a quarter of a minute.
5. **The form of the classes shows its limits,** "From 1 to 270, a whole number", and both forms come back with what was typed when a number is refused.
6. **Help opens at the page of the view,** and has a ninth page with the limits and the sources. The menu has "Help from page 1" too.
7. **The opening page says what to do first,** with an example from the data that comes with the program.
8. **A key or a tap without a job draws nothing.** It drew the page again.

No count, boundary, statistic or percentile changed.

## For the book and the pages

- The lines under the statistics changed.
- Help has nine pages, not eight, and the menu has two lines for it.
- A picture of the statistics, the menu or the help needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_DescribeLab.py`: 83 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round113/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round113/calculator_check.md` has the steps.
- Limits: How long the ogive takes was worked out from the number of steps, not measured. Urroz (2000), Sturges (1926) and Sheppard (1898) were not opened again.

## Choices that the screen explains

- The first classes follow Sturges' rule: help pages 2 and 9 say that it is a starting point.
- A mode with a tie is called "tie" and not worked out on page 4: its work page says why.
- 40 classes at most: the form, its refusal and help page 9 say so.
