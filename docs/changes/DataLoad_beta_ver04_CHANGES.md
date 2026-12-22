# DataLoad_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `DataLoad_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/DataLoad.diff`.

## What changed

1. **Values that lie close together (line 1111)**: 1000.001 to 1000.009 all read "1,000" under the histogram, and so did each label of its axis. They show the figures that tell them apart, up to 10.
2. **Very large and very small numbers (line 325)**: one of 1E11 or more, or below 0.0001, was written with up to 12 figures and cut at the edge. It shows four figures and a power of ten: 1.235E-5.
3. **"med" (line 1165)**, the word at the median's line, stays inside the screen.
4. **A column number such as 1.5 (line 885)** was rounded to 2 without a word. It is refused: "Choose two different columns, whole numbers from 1 to ...".
5. **A matrix with blank cells only (line 800)** emptied the lists. Nothing is loaded, a box says so, and the lists keep their values.
6. **Group numbers 1.23456 and 1.23457 (line 925)** read alike on the lists page. They read apart.
7. **Help (lines 1253, 1272 and 1290)** says that the SD divides by (n - 1), how many bars there are and where a value on an edge goes, how many figures are shown, that a matrix of one cell that holds 0 counts as empty, and that Scores by group leaves out a row with a blank.

## For the book

A picture of the lists page needs a new capture (its foot has one more line), and so does a histogram with numbers of 1,000 or more, or below 0.1, and the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words and numbers. No book page states the old behavior. `docs/book/Appendix_F_For_HP_programmers_Draft105.md` (line 89) gives its length as 1,101 lines, already the length of an older version. `docs/README-history.md` (line 262) describes beta ver02. Pages that name the version and still carry beta ver02: `program-index/index.html`, `starter-pack/README.md`, the Prime Loader page, `prime-loader/README.md`, `data-loader/README.md`, `data-loader/DataLoader_v11.html` and `CLAUDE.md`. The Data Loader page names DataLoad as the Program Catalog shows it, so it needs a new build (`data-loader/build_page_v11.py` reads the name from `programs/`). None was edited.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_DataLoad.py`, its output beside it: 19 passed, 0 failed. It plays the entries that showed each fault on beta ver02 (read from git) and on this version in the runner `ppl2.py`, and prints the old answer once. The five numbers of a list are compared with R.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `verify/standard/tests/test_DataLoad.py`: 115 passed, 0 failed, 251 entries. It is the test of the four-point standard (`verify/standard/README.md`): the unusual entries, the screen against the mathematics, and what the program says about its own choices. Its means, SDs and quartiles were worked out apart from the program.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No routine is called before the line where it is defined, and no new routine name is used by another program.

## On a G1 or a G2

1. Type 1000.001, 1000.003, 1000.004, 1000.006 and 1000.009 into column 1 of M1, load it and open its histogram: the smallest and the largest read apart, and so do the labels of the axis.
2. Help pages 1 to 3: the new last lines are whole.

## A choice for Roger

- **A blank above a value.** DataLoad still asks about pairs only when a blank stands above a value in the column. Beta 1i chose that, and help page 3 says so. Item 7 of beta ver03's note adds the box for a blank at the end.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- Loading five lists of 432 still takes about 8 s, with its message on the screen. The time goes into reading the matrix cell by cell.
- A number is shown with at least four figures and one decimal, so 12345.67 can read 12,345.7. The list itself holds the number as typed.
