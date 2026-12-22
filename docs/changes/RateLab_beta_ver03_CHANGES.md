# RateLab_beta_ver03: changes (22 December 2026)

Round 121: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `RateLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round121/fix_RateLab.py` builds this version from beta ver02.

## What changed

1. **Two cities with the same count or the same rate are called a tie:** "Most burglaries: Alder, 4,000 (a tie)." The page, and the sentence at the end, named the first of them alone.
2. **"1 burglary for every N people" has one decimal when N is below 10.** "Every 2 people" stood for anything from 1.5 to 2.4, and 1.4 people for each burglary was called "about as many burglaries as people".
3. **Help page 3 explains the scale across:** each step to the right is ten times as many people. No page said so.
4. **Help page 3 says what a small town is:** one with fewer than 30,000 people. It stood on help page 4 alone, and page 4 now says that a rate above 1,200 is drawn at the top edge.
5. **Seed 0 after a seed starts from the clock.** The numbers went on from the last seed, the same on every calculator that had used it.
6. **Help opens at page 3 from the page of the 40 towns, and the left key goes back.** The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.
7. **The opening page says what to do first,** and that the program is not validated for forensic or legal use.

The five cities, their rates, the 40 towns and every number in RT_VALS are the same as before, also with a seed.

## For the book and the pages

- Where the text says that help page 4 defines a small town, it is help page 3 now.
- A picture of the opening page or of help pages 3 or 4 needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_RateLab.py`: 30 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round121/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round121/calculator_check.md` has the steps.
- Limits: Wainer (2007) was not read again. Dragging was tried as single taps in the simulation.

## Choices that the screen explains

- A town is small below 30,000 people: help page 3 says so.
- Bars are drawn against the longest on their side: help page 2 says so.
