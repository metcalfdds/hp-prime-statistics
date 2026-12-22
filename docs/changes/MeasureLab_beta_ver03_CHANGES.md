# MeasureLab_beta_ver03: changes (22 December 2026)

Round 116: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `MeasureLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round116/fix_MeasureLab.py` builds this version from beta ver02.

## What changed

1. **Help says what reliability is a proportion of: the variance.** It said "the proportion of the spread of a measured score that is true score". On the first page the spread is the standard deviation, and with that meaning the proportion at a reliability of 0.60 is 0.77.
2. **Scattered shots around the bullseye are "Valid: only on average".** The page said "Reliable: no" and "Valid: yes", while help page 2 said that a measure that is not reliable cannot be trusted as valid. MS_VALS still holds 1 for valid: its middle is within 0.3 rings.
3. **The page of noise says other things at the ends of its sliders.** At a reliability of 1.00 it still said that noise hides part of the tie, and at a true r of 0 that there was a tie to hide.
4. **"About" stands where the product is rounded:** "0.55 × 0.55, about 0.30".
5. **The page of noise says that r is a correlation, 0 no tie and 1 a perfect tie.** No screen said so.
6. **The aim and the spread are in rings,** on the page too, not only in help.
7. **Seed 0 starts the random numbers from the clock,** and its note no longer says "with the new seed".
8. **The opening page comes at once.** About 1.5 s of numbers are made after it, with a box that says so; the same box shows after Settings and New.
9. **Help opens at the page about the screen in sight,** and the left key goes back. The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.

No shot, score or r is worked out in another way.

## For the book and the pages

- If the text calls reliability a proportion of the spread, it should say variance.
- Where the text says that scattered shots around the bullseye are "Valid: yes", the page now says "only on average".
- A picture of the target, of the page of noise or of help needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_MeasureLab.py`: 60 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round116/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round116/calculator_check.md` has the steps.
- Limits: Spearman's paper of 1904 was not read. The times were worked out from the number of steps, not measured.

## Choices that the screen explains

- The limits 0.5 and 0.3 rings for reliable and valid: help page 2 says that they are only the program's choice.
- The shots and the people are drawn so that the numbers on the page are exact: help page 4 says so.
- Both traits are measured with the same reliability: help page 3 says "for both measures".
