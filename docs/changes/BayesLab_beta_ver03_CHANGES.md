# BayesLab_beta_ver03: changes (22 December 2026)

Round 112: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `BayesLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round112/fix_BayesLab.py` builds this version from beta ver02.

## What changed

1. **A sentence under every chart says what the picture means:** "With 95% probability p lies from 0.39 to 0.89 (shaded).", "Probability 0.9750 that p₁ is smaller than p₂."
2. **Narrow curves reach their full height.** With a prior of 100 (SD 0.5) and 100 scores that average 150, the posterior was drawn at a fourteenth of its height, because it fell between two of the 65 points of the curve. The numbers beside the chart were right.
3. **The legend says when two curves are one.** With a flat prior the data's curve lies exactly under the posterior, and the green curve that the help promised was never seen.
4. **The z-test stands in the order of the two probabilities above it,** with a line that says what a small P(Z < z) means. It seemed to contradict them.
5. **Two proportions without data** says "No data yet: press Data and type the two groups." and names a group that has no data.
6. **Refusals and forms name the limits that hold.** An SD that is too small beside its mean is refused with the smallest one that is taken. The marker's form names the two ends of the chart.
7. **One more case is drawn in half the time,** about 0.6 s on a G1 where it was 1.2 s. A key without a job draws nothing.
8. **Ten help pages.** New: a mean, two proportions, one page for each "Every number" page, and the limits and sources. The menu has "Help on this screen", and Enter on an "Every number" page explains its numbers.

No posterior, interval, probability or test number changed.

## For the book and the pages

- A picture of any chart, of an "Every number" page or of the help needs a new capture.
- If the text says that each case makes the curve narrower, it needs "over many cases".
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_BayesLab.py`: 108 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round112/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round112/calculator_check.md` has the steps.
- Limits: Times are worked out from the number of statements, not measured on a calculator.

## Choices that the screen explains

- a and b are whole numbers or end in .5: the calculator's F commands need that; the form, the refusal and help page 10 say so.
