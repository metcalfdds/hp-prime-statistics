# RRLab_beta_ver03: changes (22 December 2026)

Round 119: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `RRLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round119/fix_RRLab.py` builds this version from beta ver02.

## What changed

1. **With the real question at 100% the page says that a yes gives the person away.** It said "Nobody can tell why a person said yes." right under "Of the people who say yes, about 100% have the trait."
2. **The line under the title follows the second slider:** "70 people in 100 get the real question; the others say yes." It spoke of heads and tails at every setting, and a coin gives 50 in 100.
3. **"Give or take: none, all agree"** when all 200 people say yes, or none do. The page said 0.0, as if the survey were exact. RR_VALS holds −1 then.
4. **"Missed the truth by 3.0"** stands where the true proportion stood a second time.
5. **With a seed, every set of people has its own random numbers.** A look at Many changed the next people. Set 1 of a seed is the same as in beta ver02; later sets and the 100 surveys are others.
6. **Seed 0 after a seed starts from the clock.** The numbers went on from the last seed, the same on every calculator that had used it.
7. **Help opens at the page about the screen in sight,** and the left key goes back; page 3 says when the margin is rough. The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.
8. **The opening page says what to do first,** and that the program is not validated for forensic or legal use.

The people, the estimate, the margin and the chart are worked out as before.

## For the book and the pages

- Where the text quotes "Nobody can tell why a person said yes." for 100%, or a margin of 0.0, the page reads otherwise now.
- Where the text gives the second or a later set of people of a seed, or its 100 surveys, the numbers are others now.
- A picture of the survey page, of the opening page or of help pages 3 and 4 needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_RRLab.py`: 27 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round119/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round119/calculator_check.md` has the steps.
- Limits: Warner's article was not read.

## Choices that the screen explains

- The version with a coin whose tails mean yes, not Warner's own: help page 4 says so.
- A margin of 1.96 standard errors: help page 3 says what it means and when it is rough.
