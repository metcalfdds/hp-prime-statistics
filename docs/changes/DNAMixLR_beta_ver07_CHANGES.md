# DNAMixLR_beta_ver07: changes (22 December 2026)

Round 123: the choices of this program that were Roger's. He was asked about eleven of them on 22 December 2026 and answered "Make all 11". Everything in `DNAMixLR_beta_ver06_CHANGES.md` still holds, its calculator steps too. `verify/round123/fix_DNAMixLR.py` builds this version from beta ver06.

## What changed

1. **Too few contributors is no longer called an exclusion.** An LR of 0 has two causes. When a known person has an allele that the mixture does not show, the page still says "Excluded". When every allele fits and there are only too few people under Hp to bring all the alleles, each page now says "LR = 0 with this number of people" and how many more unknowns to try. The results, both plots, the ladder, the locus page, the page on the prosecutor's fallacy, the menu's title and the line in Home all follow the same rule.

No probability, LR or formula changed. `DM_LR` is still 0 in both cases.

## For the book and the pages

- A sentence that says that an LR of 0 always means "excluded" needs the second case: too few contributors, so try one more unknown.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_DNAMixLR.py`: 149 checks, 0 failed. A few numbers were compared with R (`verify/round123/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round123/calculator_check.md` has the steps.
- Limits: The formula view made by the calculator's algebra system was not run.
