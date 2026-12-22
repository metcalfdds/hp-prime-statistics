# CorrLab_beta_ver04: changes (22 December 2026)

Round 118: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `CorrLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round118/fix_CorrLab.py` builds this version from beta ver03.

## What changed

1. **The answer page says in words what the r means,** for example "Downhill, fairly close to a line.", and "You guessed uphill." or "You had the direction right." A miss of 0.50 or more earns 0 points either way, and nothing said so.
2. **"Least squares" is explained,** on help page 2; the answer page no longer names it.
3. **r squared is the proportion of the spread measured in squares.** The answer page and help page 2 said "the spread" alone.
4. **With a seed, every plot has its own random numbers.** A look at Many changed the next plots, so that two students with one seed no longer had the same ones, and Again showed the same picture. Plot 1 of a seed is the same as in beta ver03; the later plots are others.
5. **Seed 0 after a seed starts from the clock.** The numbers went on from the last seed, the same on every calculator that had used it.
6. **Points times plots on Many can be at most 6,000,** about 25 s on a G1. 200 plots of 100 points took about 81 s. Help page 4 now proposes 10 points, then 60.
7. **Help opens at the page about the screen in sight,** page 4 from Many and page 2 at the answer; the left key goes back. Forms come back with what was typed after a refusal, and a key or a tap without a job draws nothing.
8. **The opening page says that the program is not validated for forensic or legal use.** Only help page 6 did.

r, the line, the points, Fisher's limits and the charts are the same as before.

## For the book and the pages

- Where the text gives the second or a later plot of a seed, the numbers are others now; the first is the same.
- Where the text says to try Many with 100 points, the plots can be at most 60.
- A picture of the answer page, the opening page or help needs a new capture.
- The version number `beta ver03` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_CorrLab.py`: 67 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round118/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round118/calculator_check.md` has the steps.
- Limits: The history (Galton, Wagih), Cleveland and others and Fisher were not opened again.

## Choices that the screen explains

- The words for how close the points keep to a line: help page 2 gives their limits and says that they are this program's.
- 100 points less 2 for each 0.01, never below 0: help page 1 says so.
