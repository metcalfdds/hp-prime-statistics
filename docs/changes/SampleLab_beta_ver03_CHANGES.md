# SampleLab_beta_ver03: changes (22 December 2026)

Round 114: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `SampleLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round114/fix_SampleLab.py` builds this version from beta ver02.

## What changed

1. **Lab 4 puts a red dash on every bar, at the count that the model gives it.** The red curve was called "the count that the model gives each bar on average". It is not when bars are wide: at the start the curve's top stood at 26.6 over two bars whose own count is 20.4, so every sample looked too low. The curve is pale blue now and only shows the shape.
2. **Seed 0 starts the random numbers from the clock.** A class that used seed 42 and then set seed 0 went on from the same place, with the same samples on every calculator, while the box said "no two calculators draw the same".
3. **100 samples are taken by a shuffle** when N is 400 or less, and in the town. 100 samples of 100 of 100, or 100 convenience samples of 100 homes, took about 5 minutes; now about 15 s by the count of steps. Every set is still as likely, and help page 8 says how it is done.
4. **Order keeps the counts.** A press after x100 threw the counts of up to 1,000 samples away without a word. It now shows the last sample, and x100 goes on from there.
5. **"New" and "Again" are "Draw", and "Back" is "Menu".** One word for one act in the four labs, and the last key says where it goes.
6. **Lab 4 says that x-bar and s are the sample's mean and SD, and that mu and sigma are the model's.** Help page 7 also spells out SD and lambda.
7. **A box says "Drawing ..."** when many values are made (up to about 19 s for 2,000 Poisson values).
8. **Help opens at the page of the chart on the screen,** and one key goes back. A ninth page says what the program does not do, with its limits.
9. **Every form comes back with what was typed,** after a sentence with the limits.
10. **The opening page says what to do first.** A key or a tap without a job draws nothing; in lab 4 with 2,000 values it cost up to 2 s.

No mean, SD, probability or count of possible samples is worked out in another way.

## For the book and the pages

- The keys "New", "Again" and "Back" are "Draw", "Draw" and "Menu".
- With a seed, x100 and the town give other samples than beta ver02 did, so a printed example that names a seed and a result needs a new run.
- Help has nine pages, not eight.
- If the text calls the curve of lab 4 red, it is pale blue now, with red dashes on the bars.
- A picture of lab 4, of the opening page or of the help needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_SampleLab.py`: 174 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round114/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round114/calculator_check.md` has the steps.
- Limits: The town's 400 numbers were checked for their sum, not against the script that made them. The Rossi rows were not checked again against the R package carData. The times were worked out from the number of steps, not measured.

## Choices that the screen explains

- A single sample is still drawn with RANDINT and its repeats skipped, as the book does it: help page 2 and the line under the picture say so.
- The town is made up: help pages 5 and 9 say so.
