# MetaLab_beta_ver03: changes (22 December 2026)

Round 115: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `MetaLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round115/fix_MetaLab.py` builds this version from beta ver02.

## What changed

1. **The forest plot says in a sentence what the combined number means:** "Risk ratio below 1: fewer events in group 1 (vaccine)." or "The 95% CI holds 1 (no effect): the direction is not settled." It had numbers only. "95% CI" now stands before the interval.
2. **A line that runs off the plot ends in an arrowhead.** With trials 1 to 5 of the CBT set dropped, the prediction interval runs from 0.011 to 32.0; it was cut at 0.032 and 6.8 with an end bar at each cut, as if it ended there.
3. **On the page of a ratio and its CI, z is "ln(estimate)/SE".** It said "estimate/SE" beside an estimate of 0.810 and an SE of 0.0752, which would be 10.8, not -2.80.
4. **Where 0.5 was added, the page says that RD is not exactly the difference of the two percentages.** 0 of 10 and 0 of 100 show 0.0% and 0.0% and an RD of 0.041.
5. **One study with nearly all the weight no longer stops the program.** An SE of 0.000000001 beside ordinary ones gave a division by 0. The number C of tau-squared is now worked out from the pairs of studies, without a subtraction.
6. **A percentage that is not 0 or 100 never reads as 0.0 or 100.0:** "more than 99.9% of group 2", "< 0.1%". A correlation of 0.9999 no longer reads 1.000.
7. **The prediction interval is where a new study's true effect would fall 95 times in 100, if the model holds.** Help 6 said that it would fall there.
8. **The funnel plot says what Egger's test found,** with 10 studies or more: "The test finds the funnel uneven." or "The test does not find the funnel uneven."
9. **Help opens at the page about the screen:** Enter on the funnel plot, the table and the seven pages of One study, and a tap on the lines of results. Help explains df, SE, z and Fisher's z.
10. **The forms give their limits and come back after a refusal.** An SD or an SE below 0.000000001 and a p-value below 1E-99 are refused. r is from -0.999999 to 0.999999.
11. **A key or a tap without a job draws nothing.** The opening page says what to do first.

No estimate, interval, Q, tau-squared, weight or p-value changed for the same entries.

## For the book and the pages

- If the text gives the four lines under the forest plot, there is a new one in words, and the interval now reads "95% CI 0.601 to 0.704".
- If it copies "z = estimate/SE" for a ratio, that is ln(estimate)/SE.
- A picture of the forest plot, the funnel plot or a page of One study needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_MetaLab.py`: 282 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round115/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round115/calculator_check.md` has the steps.
- Limits: From 2 to 15 studies. The articles were not opened again: the credits rest on the program's own notes. The CBT counts have one source only, the R package metadat, as help page 10 says.

## Choices that the screen explains

- A table with a 0 has 0.5 added to each of its four counts, for RD too, as the R package metafor does: the page says so and what it does to RD; help page 3 repeats it.
- Tau-squared is by the method of DerSimonian and Laird (1986): help page 6 names it and gives the formula.
