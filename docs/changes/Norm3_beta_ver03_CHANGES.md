# Norm3_beta_ver03: changes (22 December 2026)

Round 105 of 22 December 2026: a reading of the whole program, line by line, with its numbers worked again, found the faults below. `verify/round105/fix/fix_Norm3.py` builds this version from beta ver02 by 21 exact, counted replacements. The file has 1,178 lines (beta ver02 had 1,147). Seconds are estimates for a G1, 0.17 ms a statement. Line numbers are those of this version.

## What changed

1. **The version**: the banner, line 4, and the version notes under it (line 26).
2. **x₀, z and the probability agree (routine `n3_Dc` at line 432, used on lines 942, 943, 946 and 1169)**: x₀ and z were always shown with 2 decimals, so `Norm3(3.1, 0.02, 3.115)` read "x₀ = 3.12, z = 0.75 ... P(X ≤ 3.12) = 0.7734". R gives 0.7734 for 3.115, and 0.8413 for the 3.12 that was shown. It reads "x₀ = 3.115, z = 0.75 ... P(X ≤ 3.115) = 0.7734". The decimals follow σ: enough that the x₀ and the z on the screen give the probability on the screen, to its last digit; zeros after the second decimal are dropped. In 260 random problems beta ver02 had 119 that did not agree; this version has none.
   - A small x₀: `Norm3(0, 1, 0.004)` gives "P(X ≤ 0.004) = 0.5016". It said "P(X ≤ x₀) = 0.5016 with x₀ < 0.01".
   - The inverse, p = 0.900: "x₀ = 1.2816, z = 1.2816". It said 1.28 for both, and 1.28 gives 0.8997.
   - Round numbers read as before: "x₀ = 1.00, z = 1.00".
3. **The keys for σ (lines 577, 665 to 796)**: each press drew four full pictures, 7.05 s. The pictures on the way draw every second column, and the last one is complete: 4.7 s. The last picture is the old one, dot for dot, but for the words changed here.
4. **A key with no use (line 987)** drew the whole picture again, 1.27 s. It does nothing now.
5. **The menu is named (line 958)**: "Ent = menu" stands beside the two areas. Nothing on the picture said that Enter opens a menu.
6. **What 0 does (lines 545, 934 and 1121)**: the hint and the help say "0 = fit window", and the menu "Fit the window to the bell". They said "re-center", but the key also sets the width of the window, to μ ± 4σ.

No formula changed.

## For the book

A picture of Norm3's main screen needs a new capture ("Ent = menu", "0 = fit window", and x₀ and z where they have more than 2 decimals). So do its help page, its menu and the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words and numbers. No book page states the old behavior. `docs/book/Appendix_F_For_HP_programmers_Draft105.md` (line 96) gives its length as 1,132 lines, already the length of an older version. `docs/README-history.md` (line 144) describes beta ver02. Pages that name the version and still carry beta ver02: `program-index/index.html`, `starter-pack/README.md`, the Prime Loader page. None was edited.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_Norm3.py`, its output beside it: 15 passed, 0 failed. It plays the entries that showed each fault on beta ver02 (read from git) and on this version in the runner `ppl2.py`, and prints the old answer once. The probabilities are compared with R (`pnorm`, `qnorm`).
- Random keys: 12 random students of 120 events, plain, and 12 with lists typed into number fields, through a small wrapper that gives Norm3 its three numbers: no stop and no text past an edge. `ppl2.py` by itself cannot start Norm3, old or new, because it is called with three numbers; it prints "missing 3 required positional arguments", which is the runner's message and not a fault of the program.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No routine is called before the line where it is defined, and no new routine name is used by another program.

## On a G1 or a G2

1. Home: `Norm3(3.1,0.02,3.115)`. The picture reads "x₀ = 3.115, z = 0.75" and the line that Home gets reads "P(X ≤ 3.115) = 0.7734".
2. Home: `Norm3(0,1,1)`. It reads "x₀ = 1.00, z = 1.00", as before.
3. Press Vars: the picture must not blink.
4. Press the key for a larger σ: the pictures on the way are coarse, the last one is smooth.
5. Press Enter: the menu says "Fit the window to the bell". The picture says "Ent = menu".
6. Choose the inverse, p = 0.9: "x₀ = 1.2816, z = 1.2816".

## A choice for Roger

- **Question D14 is still open** (`docs/changes/Norm3_v2.4b_CHANGES.md`): the title shows μ and σ with three decimals, so a σ of 0.0004 reads 0.000 there. It was left as it is. The "x₀ < 0.01" words of v2.4b were a stopgap while D14 was open, and item 2 replaces them.
- **The four pictures for each step of σ** are v2.4's own animation, so they were kept and made faster. One picture a step would take about 1.5 s.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
