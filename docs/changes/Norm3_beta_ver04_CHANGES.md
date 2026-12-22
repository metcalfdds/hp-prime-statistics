# Norm3_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `Norm3_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/Norm3.diff`.

## What changed

1. **A far tail (routine `n3_Pr` at line 411)** read "= 0.0000" and "= 1.0000", and no normal probability is 0 or 1. It reads "< 0.0001" and "> 0.9999": `Norm3(0, 1, 8)`.
2. **The title's μ and σ (routine `n3_Dt` at line 465)**: three decimals were too few to work out z. With σ = 0.4096 the title said 0.410, and the z shown did not follow from it. The title shows as many decimals as z needs. A value that rounds to 0 at three decimals still reads "< 0.001" (question D14, below).
3. **Limits (lines 647 to 661)**: a μ or x₀ of 20 digits ran off the screen. Both go from -1E12 to 1E12, and x₀ is at most 1,000,000 σ away from μ. The refusal of a small σ names the smallest σ. Each limit is said in the message that refuses.
4. **p = 0.5 on the S-curve (line 1126)** gave x₀ a trace beside μ ("> -0.01" for 0). It gives μ.
5. **A density of 1,000 or more (line 1003)** has no decimals, so its row stays inside the screen.
6. **Help has a second page (line 585)**: the size of each step, the limits and the rounding, with the reason for each.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- The 0 key did nothing, and the 1 key did its work. Cause: the program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number.

## For the book

A picture of Norm3's main screen needs a new capture ("Ent = menu", "0 = fit window", and x₀ and z where they have more than 2 decimals). So do its two help pages, its menu and the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words and numbers. No book page states the old behavior. `docs/book/Appendix_F_For_HP_programmers_Draft105.md` (line 96) gives its length as 1,132 lines, already the length of an older version. `docs/README-history.md` (line 145) describes beta ver02. Pages that name the version and still carry beta ver02: `program-index/index.html`, `starter-pack/README.md`, the Prime Loader page. None was edited.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_Norm3.py`, its output beside it: 15 passed, 0 failed. It plays the entries that showed each fault on beta ver02 (read from git) and on this version in the runner `ppl2.py`, and prints the old answer once. The probabilities are compared with R (`pnorm`, `qnorm`).
- Random keys: 12 random students of 120 events, plain, and 12 with lists typed into number fields, through a small wrapper that gives Norm3 its three numbers: no stop and no text past an edge. `ppl2.py` by itself cannot start Norm3, old or new, because it is called with three numbers; it prints "missing 3 required positional arguments", which is the runner's message and not a fault of the program.
- `verify/standard/tests/test_Norm3.py`: 104 passed, 0 failed, 495 entries. It is the test of the four-point standard (`verify/standard/README.md`): the unusual entries, the screen against the mathematics, and what the program says about its own choices. Its probabilities are R's.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No routine is called before the line where it is defined, and no new routine name is used by another program.

## On a G1 or a G2

1. Home: `Norm3(0,1,8)`: "P(X ≤ x₀) > 0.9999", "P(X > x₀) < 0.0001".
2. Home: `Norm3(0,1,2000000)`: it is refused, and the words name 1,000,000 σ.
3. The help has two pages, and no line of the second passes the right edge.

## A choice for Roger

- **Question D14 is still open** (`docs/changes/Norm3_v2.4b_CHANGES.md`): a μ or σ nearer 0 than 0.0005 reads "< 0.001" in the title. It was left as it is, and help page 2 says so. The "x₀ < 0.01" words of v2.4b were a stopgap while D14 was open, and item 2 of beta ver03's note replaces them.
- **The four pictures for each step of σ** are v2.4's own animation, so they were kept and made faster. One picture a step would take about 1.5 s.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
