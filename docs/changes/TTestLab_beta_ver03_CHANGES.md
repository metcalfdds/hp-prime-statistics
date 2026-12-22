# TTestLab_beta_ver03: changes (22 December 2026)

Round 105 of 22 December 2026: a reading of the whole program, line by line, with its numbers worked again, found the faults below. `verify/round105/fix/fix_TTestLab.py` builds this version from beta ver02 by 40 exact, counted replacements. The file has 2,646 lines (beta ver02 had 2,553).

## What changed

1. **The version**: the banner, line 4, and the version notes under it.
2. **Help page 2, the printed table (line 2465)**: it said "a df the table lacks uses the next smaller row: df 73 uses row 60". The program takes the closest row, the lecture's own rule (the comment above `tt_TabDF`), so df 100 uses row 120. The help says "uses the closest row: 73 uses 60, 100 uses 120". The rule was not changed.
3. **A p that rounds to alpha, two means (lines 1573, 1605 and below)**: "p = 0.050" stood beside "RETAIN H₀" with no word. The page gives the digits, "(p = 0.05000: just above α = 0.050.)" in the form TTestLabG has, and where the note on the table's row takes that line it carries them: "(p = 0.05006.  Table row 40, ±2.021, decides the other way.)". That second form is on the one-sample page too (line 1916).
4. **"Pooled or separate?" with the same N and the same s (line 1993)**: it said "N₁ = N₂: the same t either way; only df differs." under a table that shows df 18 and 18.00, which is what the form's own starting numbers give. It says "N₁ = N₂ and s₁ = s₂: the two tests are the same."
5. **An SD too small to show (lines 1077, 1151, 1158, 2223, 2307, 2358)**: an SD above 0 and below 0.00001 was taken, shown as 0 and divided by on step 4 ("= 0.00002/0 = 0.00", while step 5 said t = 17.54). It is refused: "An SD above 0 must be at least 0.00001. Choose Edit the numbers to change it." The forms' help lines name the lowest SD: "SD 1 (N - 1): 0, or 0.00001 to 1,000" (they said "at most 1,000"). An SD of 0 in one of two groups is still taken.
6. **Typed numbers with more than 5 decimals (routine at line 1345, used on steps 2 and 4)**: found while the fault above was mended. A typed number is shown with 5 decimals at most, and steps 2 and 4 work from the numbers shown, so means of 1.518456 and 1.518433 with SDs of 0.00004 gave t = 1.19 on step 4 and 0.91 on step 5; R gives 0.909. Where the numbers shown cannot give the answer, a line now says "The numbers above are rounded.  Exact: t obt = 0.91". It did not come in 150 random problems of at most 5 decimals.
7. **A negative second mean (line 1534)**: "(5 - -3)/0.8165" is "(5 - (-3))/0.8165". The routine that writes the brackets, `tt_Par`, stands higher in the file, unchanged.
8. **A rare event (lines 1856, 1933, 1936)**: step 5 said "REJECT H₀" over "Difference: p̂ - p₀ = 0.000" (x = 1, n = 1,000,000, p₀ = 0.00001). A difference below 0.001 has 3 significant digits now: "-0.000009". From 0.001 up it reads as before.
9. **Long lists of pairs (lines 297, 420, 479, 709, 2321, 2343, 2352, 2392)**: with 1,000 pairs step 1 took 7.6 s and step 4 took 6.9 s, and the same again after every key. The decimals of the two columns are counted once, when the pairs are read, and a value that the decimals found so far already hold is passed over; "Working ..." shows while more than 100 values are read. Step 1 takes 1.0 s and step 4 takes 0.2 s. The count is the old one for 400 random lists. The seconds are estimates for a G1, 0.17 ms a statement.
10. **A key or a tap that does nothing (lines 2566 to 2602)** drew the step again, 0.9 to 1.1 s on steps 3 and 5. A step is drawn when the step changed or after the menu.
11. **What Esc does (line 1258)**: every step says "Esc = quit" at the right of its title. Esc itself is as it was (below).

No formula changed, and no number but the ones named above.

## For the book

- Every picture of a step (1 to 5) needs a new capture: the title line has "Esc = quit". So does "Pooled or separate?" if it shows equal N and s, and help page 2, and the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words. No page states the old behaviour. `docs/README-history.md` (TTestLabG, "the hand shortcut") and Lessons Learned (tables past df 30) stay true. The line counts in Appendix F (Draft 105) were already those of older versions. Program pages that name the version, `program-index/index.html`, the README files, the starter pack and the Prime Loader, still carry beta ver02.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_TTestLab.py`, its output beside it: 39 passed, 0 failed. It plays the entries that showed each fault on beta ver02 and on this version in the runner `ppl2.py`, and compares the numbers with R or with a count in Python.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No new routine name is used by another program.

## On a G1 or a G2

1. Choose the test, Two means, Yes, Yes, Run, Type each group's mean: press OK on the form as it opens, two-tailed, 0.05. Menu, Pooled or separate?: "the two tests are the same."
2. Edit the numbers: means 5 and -3, SDs 2 and 2, N 12 and 12. Step 4: "(5 - (-3))/0.8165".
3. Edit the numbers: SD 1 of 0.000002. The message names 0.00001.
4. Choose the test, One proportion: x 1, n 1,000,000, p₀ 0.00001. Step 5: "Difference: ... = -0.000009".
5. On step 5 press a key with no use there, such as Vars: the picture must not blink.
6. Edit the numbers: means 10 and 8.72, SDs 2, N 20 and 20. Step 5: "(p = 0.05006.  Table row 40, ±2.021, decides the other way.)"

## A choice for Roger

- **Esc on a step ends the program.** The reading would have Esc go to the step before. The program's notes (31 October) and its key list say that Esc quits, and round 99 kept that for the steps, so it was left and the steps say it. The typed numbers are not lost on the calculator: they are kept between runs, and the form shows them again.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- The steps are still not explained in help (df in words, what p means): a new help page would be an addition, not a mend.
