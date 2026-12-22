# CICatcher_beta_ver03: changes (22 December 2026)

Round 115: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `CICatcher_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round115/fix_CICatcher.py` builds this version from beta ver02.

## What changed

1. **The live screen says in a sentence what the level promises,** "Promise: in the long run about 95 of 100 lines catch μ (blue)."; it follows the level. The two lines there held key hints with equals signs.
2. **A picked line is in words:** "mean 101.2, SD 14.2: 91.1 to 111.4, caught" and "proportion 1/20 = 0.05". It used x-bar, s and p-hat, which no page explained.
3. **The help says what x-bar, s, p-hat, SE and α are** on the page that uses them first.
4. **Help 5 uses the percentage that was chosen.** It said "the middle 90 %" also for a run with 95 % or 99 %.
5. **A new help page names where the methods come from,** and the opening page shows the version and says what to do first.
6. **A percentage that is not 0 or 100 never reads as 0.0 or 100.0.** "holds > 99.9 %" where it said 100.0 %.
7. **With more than 10 lines, +1 draws 4 frames instead of 9.** With 50 lines it took 3.5 to 4.8 s on a G1 by the count of steps.
8. **A tolerance run counts lines that "hold it",** not lines that "caught".
9. **The form for n comes back after a refusal.** A key or a tap without a job draws nothing.

No interval, critical value, tolerance factor or count changed for the same samples.

## For the book and the pages

- If the text quotes a picked line with x-bar, s or p-hat, it now has the words mean, SD and proportion.
- The help has 8 pages, not 7.
- A picture of the live screen, the opening page or a picked line needs a new capture. `docs/cicatcher-guide.md` is brought up to date.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_CICatcher.py`: 105 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round115/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round115/calculator_check.md` has the steps.
- Limits: Dragging the level with 50 lines redraws about twice a second on a G1 by the count of steps. The articles on the new help page are named from general knowledge and were not opened.

## Choices that the screen explains

- The green line is the truth, which a real study never knows: help page 1 says so.
- A proportion's interval can catch more or less often than its level promises: help pages 3 and 4 give the exact numbers.
