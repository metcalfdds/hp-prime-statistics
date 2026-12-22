# RankLab_beta_ver05: changes (22 December 2026)

Round 123: the choices of this program that were Roger's. He was asked about eleven of them on 22 December 2026 and answered "Make all 11". Everything in `RankLab_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round123/fix_RankLab.py` builds this version from beta ver04.

## What changed

1. **The judges' p is called rough.** The example "US judges: 3 criteria" treats the 43 judges as independent blocks. The values are lawyers' mean ratings, and one lawyer may have rated several judges, so the blocks are not quite independent. The result page now says in red: One lawyer may have rated several judges: p is rough. Help page 5 says the same.

No statistic, p-value or other example changed.

## For the book and the pages

- An example that reports the p-value of "US judges: 3 criteria" needs the same sentence.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_RankLab.py`: 43 checks, 0 failed.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round123/calculator_check.md` has the steps.
- Limits: How far the lawyers overlap was not looked up.
