# DataLoad_beta_ver03: changes (22 December 2026)

Round 105 of 22 December 2026: a reading of the whole program, line by line, with its numbers worked again, found the faults below. `verify/round105/fix/fix_DataLoad.py` builds this version from beta ver02 by 24 exact, counted replacements. The file has 1,327 lines (beta ver02 had 1,266). Seconds are estimates for a G1, 0.17 ms a statement. Line numbers are those of this version.

## What changed

1. **The version**: the banner, line 4, and the version notes under it (line 24).
2. **What a list holds, on the lists page (line 1035)**: the words were cut after 14 characters, so "M1 col 12 = 100" read "M1 col 12 = 10". The whole text shows now. A text too long for its place loses "M1 " first, then "col 12 ", and never a digit: "col 12 = 1,000", "= 123,456".
3. **Numbers of 100,000 or more under a histogram (line 1132)** ran past the right edge ("max 455,2" for 455,250). They stand on two lines when they fit, else on three. A number on the axis stays inside the screen, and is left out if it would touch the one before it (line 1118).
4. **One value has no SD (line 1133)**: "s --". It said "s 0".
5. **Rounding (routine `dd_Num`, line 307)**: a number of 1,000 or more that is not whole keeps one decimal, and a number below 0.1 keeps four figures. 1240.5 read 1,241, and 0.0004875 read 0.0005 (so did the minimum, both quartiles, the median and the maximum of that list).
6. **What a list held in an earlier run (line 1316)**: a list typed over since then still said "M1 col 1". It says "(earlier data)" now.
7. **Columns of different lengths (line 797)** loaded with no word, though in pairs a value is then missing. A box says so: "D1 has 10 values and D2 has 9. That is fine for separate groups. In pairs (before and after) a value is missing: add it or take out its row in M1, then load again."
8. **Time (lines 759, 998)**: the numbers of all the lists were worked out again after every histogram, 2.3 s for five lists of 432. They are kept while the page is in use: 0.06 s. "Reading 432 rows ..." and "Working ..." show before long work.
9. **The colors are named (line 1044)**: "red line = median, green square = mean" at the foot of the lists page.

The values that are loaded, and the quartiles, are as they were.

## For the book

A picture of the lists page needs a new capture (its foot has one more line), and so does a histogram with numbers of 1,000 or more, or below 0.1, and the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words and numbers. No book page states the old behavior. `docs/book/Appendix_F_For_HP_programmers_Draft105.md` (line 89) gives its length as 1,101 lines, already the length of an older version. `docs/README-history.md` (line 260) describes beta ver02. Pages that name the version and still carry beta ver02: `program-index/index.html`, `starter-pack/README.md`, the Prime Loader page, `prime-loader/README.md`, `data-loader/README.md`, `data-loader/DataLoader_v11.html` and `CLAUDE.md`. The Data Loader page names DataLoad as the Program Catalog shows it, so it needs a new build (`data-loader/build_page_v11.py` reads the name from `programs/`). None was edited.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_DataLoad.py`, its output beside it: 19 passed, 0 failed. It plays the entries that showed each fault on beta ver02 (read from git) and on this version in the runner `ppl2.py`, and prints the old answer once. The five numbers of a list are compared with R.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No routine is called before the line where it is defined, and no new routine name is used by another program.

## On a G1 or a G2

1. In M1, type or load a column whose numbers include 212,400 and 455,250. Run DataLoad, load it, and open its histogram: every number is whole, on three lines.
2. Load by groups, with group numbers of 100 or more in column 12: the lists page says "M1 col 12 = 100".
3. Load two columns, one a value shorter than the other: the box names both lengths.
4. Load the Rossi data, open a histogram and press a key: the lists come back at once.
5. Leave, type new numbers into D1, and run DataLoad again: D1 says "(earlier data)".

## A choice for Roger

- **A blank above a value.** DataLoad still asks about pairs only when a blank stands above a value in the column. Beta 1i chose that, and help page 3 says so. Item 7 adds the box for a blank at the end.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- Loading five lists of 432 still takes about 8 s, with its message on the screen. The time goes into reading the matrix cell by cell.
- A number of 1,000 or more with two decimals is still shown with one (1238.25 reads 1,238.3). The list itself holds the number as typed.
