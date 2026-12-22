# ChiTable_beta_ver03: changes (22 December 2026)

Round 110: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `ChiTable_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round110/fix_ChiTable.py` builds this version from beta ver02.

## What changed

1. **The × 10 key says what the table shows.** After "every count times 10" the page always read "p collapses. A tiny effect", also when p had been small before or V is large. The words follow from the table now.
2. **A refusal names the right limit.** A count above 100,000 was refused with "10,000,000". The arrows and a drag stop at 100,000 too.
3. **No strength without evidence.** With H₀ not rejected the page still called a V of 0.50 a large effect. It reads "V = 0.50 in this sample, too few cases to be sure" now.
4. **Numbers far from 1.** A risk ratio of 0.0004 read 0.000; ratios have up to six decimals now, with "> 1,000,000" and "< 0.000001" past that.
5. **Large counts fit.** Counts of 10,000 or more ran into the next column of the corner table, and the axis labels of the bars into each other.
6. **The Fisher plot keeps its tables.** A key took about 2.9 s on a G1, now about 0.65 s, and "Working ..." shows while it counts.
7. **The forms name 0 to 100,000,** and C and G² are labelled as what other software shows.
8. **An opening page, eight help pages with the words, the limits and the sources, and Help in the results menu.** Esc leaves the help at once, and the version is on the screen.

No χ², p, V, RR, OR or Fisher p changed.

## For the book and the pages

- A picture of page 5, of the corner table or of the Fisher plot needs a new capture.
- The program opens with a page before the menu: a step list that starts at the menu needs "press any key" first.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ChiTable.py`: 101 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round110/calculator_check.md` has the steps.
- Limits: The times are worked out from the number of statements, not measured on a calculator.

## Choices that the screen explains

- Counts stop at 100,000: the sums and the pictures stay readable.
- χ² is given with and without the Yates correction: books differ.
