# HotSpotLab_beta_ver03: changes (22 December 2026)

Round 119: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `HotSpotLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round119/fix_HotSpotLab.py` builds this version from beta ver02.

## What changed

1. **The page of 200 maps gives a verdict on the student's own map.** It ended with the rule "Fewer than 10 of 200 (5%) is a sign of real hot spots." for every map. Now, for example, "Not rare: random scatter could well give this map." or "Both are rare (under 10 of 200): a sign of real hot spots."
2. **A false alarm is named.** About 6 random maps in 100 pass the rule on one of the two numbers (simulation). With the slider at 0 the page says "Rare (under 10 of 200), yet no hot spot is here: a false alarm.", and help page 3 tells how often.
3. **Help page 1 says that one square often has 5, 6 or more dots.** It said that one has; in 10.6% of random maps the busiest square has 4 or fewer.
4. **"One dot of the 72 is in a hot spot."** With 1 or 2 dots the map said "Three hot spots hold 1 of the 72 dots."
5. **With a seed, every map has its own random numbers.** A look at Many changed the next map, so that two students with one seed no longer had the same ones. Map 1 of a seed is the same as in beta ver02; the later maps and the 200 maps are others.
6. **Seed 0 after a seed starts from the clock.** The numbers went on from the last seed, the same on every calculator that had used it.
7. **Help opens at the page about the screen in sight,** and the left key goes back. The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.
8. **The opening page says what to do first,** and that the program is not validated for forensic or legal use.

The dots, the counts, variance / mean and the chart are worked out as before.

## For the book and the pages

- Where the text quotes "Fewer than 10 of 200 (5%) is a sign of real hot spots.", the page now gives a verdict.
- Where the text gives the second or a later map of a seed, or its 200 maps, the numbers are others now.
- A picture of the page of 200 maps, of the opening page or of help pages 1 and 3 needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_HotSpotLab.py`: 27 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round119/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round119/calculator_check.md` has the steps.
- Limits: The 6 in 100 is from a simulation of 4,000 maps, not an exact number. The textbook was not opened.

## Choices that the screen explains

- The line is drawn at 5%, under 10 of 200 maps: help page 3 says so.
- One grid of 36 squares: help page 3 warns that another grid can change the answer.
