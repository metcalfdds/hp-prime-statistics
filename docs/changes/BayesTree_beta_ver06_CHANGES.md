# BayesTree_beta_ver06: changes (22 December 2026)

Round 123: the choices of this program that were Roger's. He was asked about eleven of them on 22 December 2026 and answered "Make all 11". Everything in `BayesTree_beta_ver05_CHANGES.md` still holds, its calculator steps too. `verify/round123/fix_BayesTree.py` builds this version from beta ver05.

## What changed

1. **A value just below 1 reads "> 0.999".** A PPV, an NPV or another proportion such as 0.99989 was printed as 1.000, which says that the result is certain. It now reads "> 0.999", on the tree, the number pages, the tables, the plots and in Home. A value of exactly 1 still reads 1.000. Where a line multiplies by 1 - prior, it shows the decimals it takes (0.9999).

No number is worked out in another way, and "< 0.001" is as it was.

## For the book and the pages

- A screen picture or an example with NPV = 1.000 or PPV = 1.000 now shows "> 0.999".
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_BayesTree.py`: 182 checks, 0 failed. A few numbers were compared with R (`verify/round123/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round123/calculator_check.md` has the steps.
- Limits: The exact fractions and formulas made by the calculator's algebra system were not run.
