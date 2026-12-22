# FishLab_beta_ver05: changes (22 December 2026)

Round 118: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `FishLab_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round118/fix_FishLab.py` builds this version from beta ver04.

## What changed

1. **Help says for which ponds the rule is close to the truth.** Pages 3 and 4 said it of nets of 40 and 40, and Many takes ponds of up to 2,000 fish: there the average with those nets is about 1,150. They now say "up to 500 fish".
2. **The page of many ponds names its two lines also when the nets are small:** "These nets are small, so the average (magenta) is below red."
3. **With a seed, every pond has its own random numbers.** A look at Many changed the next ponds, so that two students with one seed no longer had the same ones, and Again on Many showed the same picture. Pond 1 of a seed is the same as in beta ver04; the later ponds are others.
4. **Seed 0 after a seed starts from the clock.** The numbers went on from the last seed, the same on every calculator that had used it.
5. **Help page 1 gives the nets and the largest pond that are set.** It always said 40, 40 and 500.
6. **The form of the guess says its limit,** "Up to 99,999", and the three forms come back with what was typed after a refusal.
7. **Help opens at the page about the screen in sight,** page 4 from Many and page 2 at the guess; the left key goes back. A key or a tap without a job draws nothing.
8. **The opening page says what to do first.** Help page 6 names what the game leaves out.

The rule, the points, the exact probabilities and the chart are the same as before.

## For the book and the pages

- Where the text gives the second or a later pond of a seed, the numbers are others now; the first is the same.
- A picture of the opening page or of help needs a new capture.
- The version number `beta ver04` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FishLab.py`: 53 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round118/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round118/calculator_check.md` has the steps.
- Limits: The history (Petersen, Lincoln, Ball) was not opened again.

## Choices that the screen explains

- No birth, death or fear of nets in the pond: help pages 3 and 6 say so.
- A guess earns 100 less its error in percent: help page 1 and the record say so.
