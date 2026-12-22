# FitCheck_beta_ver06: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `FitCheck_beta_ver05_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver05 with `verify/round107/patch/FitCheck.diff`.

## What changed

1. **Small numbers kept no digits (routines at lines 651 and 682, line 1971)**: for values such as 0.0002 the pages read "s = 0.000" and the bins were labeled 0, 0, 0. A p₀ of 0.00001 read 0.0000, and an expected count of 0.003 read 0.00. Each has enough decimals now to redo the arithmetic on the page.
2. **The exact test's arithmetic**: Castaneda's "(339 - 688.2)/11.99 = -29.11" does not give -29.11. It reads "(339 - 688.17)/11.99281 = -29.11".
3. **Large numbers (routines at lines 1903 and 1916)**: a count of 10,000 or more was cut at the axis and in the table. A number that does not fit is written with a power of ten. A bin's label too long for the table reads "bin 7" there (line 2056).
4. **Large values that lie close together (line 2801)**: every label of the Q-Q and ECDF axes read 1E6 for 1,000,001 and 1,000,002. They read apart.
5. **A p of 0.04996 (line 663)** read "p = 0.0500" beside "reject". It reads 0.049960.
6. **"10 of 49 cells (20%)" (line 2239)** stood beside "breaks the rule of at most 20%". It reads 20.4%.
7. **A refused fit (lines 1229 and 1319)** changed the words on the pages of the last fit. They stay.
8. **A probability just below 1 (routine at line 3595)** read 1.0000. It reads "> 0.9999".
9. **The ECDF at the finger (line 2982)**: the x on the screen was rounded, and F(x) belonged to another x. Both belong to the x shown.
10. **Sentences**: the points of a Q-Q plot "tend to" bend (line 3029; they need not); "or more so" is added to the exact test's rate (line 3756); a list left out because of a number of more than 50 digits is no longer called empty as well (line 4117); the refusal of a p₀ gives an example (line 4199).
11. **Rules of thumb are named**: skewed from 0.5, heavy or light tails from 1 (line 3027), red from 2 away from 0 (line 2079), and Sturges' rule for the bins (line 1397).

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- With one value left out, a box said "1 of the values are below 10". Cause: one sentence for every count.

## For the book

New captures for a picture of the lineup, of its Why page, of the Bars and Table pages, of the page of words of a normal test, of the exact test's page of words, of "Check amounts" and "Rossi ages", and of the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words and numbers. No book page states the old behavior. `docs/book/Appendix_F_For_HP_programmers_Draft105.md` (line 94) gives its length as 3,913 lines, already the length of an older version. `docs/README-history.md` (line 253; "cheques" there and at line 74) describes beta ver04. Pages that name the version and still carry beta ver04: `program-index/index.html`, `starter-pack/README.md`, the Prime Loader page. None was edited.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_FitCheck.py`, its output beside it: 30 passed, 0 failed. It plays the entries that showed each fault on beta ver04 (read from git) and on this version in the runner `ppl2.py`, and prints the old answer once. The exact test's rates are compared with R's `binom.test`.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `verify/standard/tests/test_FitCheck.py`: 298 passed, 0 failed, 293 entries. It is the test of the four-point standard (`verify/standard/README.md`): the unusual entries, the screen against the mathematics, and what the program says about its own choices. Its numbers are compared with R, from `ref_FitCheck.txt`, which `ref_FitCheck.R` makes.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver04 did not have. No routine is called before the line where it is defined, and no new routine name is used by another program.

## On a G1 or a G2

1. The exact test, Castaneda: "z = (x - E)/SD = (339 - 688.17)/11.99281 = -29.11 SDs", whole on the screen.
2. Type 0.0001, 0.0002, 0.0002, 0.0005 into D1 and test normality: s is not 0.000, and the labels of the bins differ.

## A choice for Roger

- **The rules of thumb** (at most 20% of the E below 5 and none below 1; skew 0.5; tails 1; red from 2) and the limits (5,000 values, 120 cells, 500 values for a lineup) were left as they are. Each is said on the screen.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- Making the lineup's 19 random samples of 432 values still takes about 27 s. It counts them on the screen while it works. Fewer or smaller samples would change what the lineup shows.
