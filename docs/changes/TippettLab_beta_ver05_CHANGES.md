# TippettLab_beta_ver05: changes (22 December 2026)

Round 117: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `TippettLab_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round117/fix_TippettLab.py` builds this version from beta ver04.

## What changed

1. **The form of the red line takes the ends that it prints.** On a chart from log₁₀ LR = −1.5 it says "An LR from 0.03162 to 31.62", and 0.03162 was refused with a sentence that said the same.
2. **A box says what the program is doing.** Nothing on the screen moved during Calibrate (14 to 31 s by the count of steps), Show every number (9 to 14 s), or a new set, shift or list (6 to 7 s).
3. **The opening page comes at once,** and the first practice set is made while it is read. The screen was empty for about 5 s.
4. **Calibrate does no work twice.** After Show every number the best shift and stretch are known. LRs that are calibrated already are left alone, and a note says so.
5. **Going between the plot and the Cost page draws nothing again.** Each is kept in a graphic of its own; it took 1 to 2 s each time.
6. **Style on the bars says what it changes there:** the numbers at the right. The note spoke of "both curves" with no curve on the screen.
7. **Help opens at the page about the screen in sight,** page 5 for the Cost page, 3 for the bars or Morrison's style, 7 when a shift or a stretch is on; the left key goes back.
8. **The three forms come back with what was typed after a refusal,** and a key or a tap without a job draws nothing.

No cost, no Cllr and no proportion is worked out in another way.

## For the book and the pages

- A picture of the opening page needs a new capture. No number changed.
- The version number `beta ver04` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TippettLab.py`: 85 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round117/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round117/calculator_check.md` has the steps.
- Limits: The Handbook's pages were not opened again. The times were worked out from the number of steps, not measured.

## Choices that the screen explains

- At most 500 LRs in each list: the refusal says why.
- The practice sets are made from the quantiles of bell curves: help page 8 says so.
