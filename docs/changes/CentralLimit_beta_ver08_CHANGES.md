# CentralLimit_beta_ver08: changes (22 December 2026)

Round 123: the choices of this program that were Roger's. He was asked about eleven of them on 22 December 2026 and answered "Make all 11". Everything in `CentralLimit_beta_ver07_CHANGES.md` still holds, its calculator steps too. `verify/round123/fix_CentralLimit.py` builds this version from beta ver07.

## What changed

1. **A run draws less, so it is faster.** A run of 200 samples used to draw the page 55 times, about 73 seconds on a G1 by the count of steps. It now draws after each of the first 5 samples, then at 10, 20, 50, 100, 200, 500 and 1,000, and at the end: 10 times for 200 samples, about 15 seconds by the same count. If 3 seconds pass without a drawing, one is made, so the page never looks stuck.

The samples, the means and every number at the end are the same for the same random numbers. Esc still stops a run at any sample.

## For the book and the pages

- A sentence that says that the first 20 means land one by one, or how long a run takes, needs the new numbers: the first 5, and about 15 seconds.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_CentralLimit.py`: 176 checks, 0 failed.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round123/calculator_check.md` has the steps.
- Limits: The time was estimated from the count of steps, not measured.
