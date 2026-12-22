# NetLab_beta_ver04: changes (22 December 2026)

Round 118: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `NetLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round118/fix_NetLab.py` builds this version from beta ver03.

## What changed

1. **Steps shows the odds beside each percent.** It said "Each step multiplies the odds by its LR" and showed "LR 3.5", 38.0% and 68.2%, and 38.0% times 3.5 is not 68.2%. It now reads "38.0%, odds 1 to 1.6316" and "68.2%, odds 2.1452 to 1".
2. **A refusal that rests on what is known says the way out:** Forget. The form of a table comes back with the numbers that were typed; they were lost.
3. **On the page of the tables a tap beside a table keeps the page.** The line at the bottom says "Tap a table to type its numbers", and a tap on that line closed the page. Any key closes it.
4. **Help opens at the page about the screen in sight:** page 1 at the start, page 7 on the DNA match, page 4 (odds and the LR) once something is known; the left key goes back.
5. **The opening page says what to do first,** and a key without a job draws nothing. Help page 10 names the limits.

No probability, no LR and no odds is worked out in another way.

## For the book and the pages

- A picture of Steps, of the opening page or of help needs a new capture. No number changed.
- The version number `beta ver03` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_NetLab.py`: 56 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round118/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round118/calculator_check.md` has the steps.
- Limits: The two books were not opened again; their numbers were taken from the record of round 38.

## Choices that the screen explains

- Two states for each box: help pages 1 and 10 say so.
- A probability above 0 is at least 1E-40: the refusal says why.
