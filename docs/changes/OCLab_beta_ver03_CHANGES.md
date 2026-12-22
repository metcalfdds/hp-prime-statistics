# OCLab_beta_ver03: changes (22 December 2026)

Round 115: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `OCLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round115/fix_OCLab.py` builds this version from beta ver02.

## What changed

1. **The Power (or OC) key only draws the curves again.** It worked all of them out again, 7.7 s for the t-test on a G1 by the count of steps, though both sets of heights were kept.
2. **A steep curve is drawn as steep as it is.** Every curve had 33 points spread over the whole chart. With n = 4 and n = 10,000 the line for 10,000 stood near 0.73 at a mean of 100.6, where the true value is 0.02. The points now stand where each curve falls. The dot at the marker and the numbers were right.
3. **The curve of a small lot ends inside the chart.** In a lot of 10 with a narrow chart the last whole item lay beyond the right edge, and the line ran over the numbers.
4. **A typed marker is kept as typed,** up to six decimals. p = 0.0125 became 0.013. In a lot it goes to the nearest whole item.
5. **H0 is named as the null hypothesis** on the opening page and at the top of help 1. No page said what H0 is.
6. **The Tails page says what z crit and t crit are:** "z crit: H0 is rejected when z is farther from 0 than this."
7. **Find n says that the t-test needs the same n or more.** It said "the same n or a little more"; for a mean of 130 in the opening example it is 5 beside 2.
8. **A curve or a plan that takes the place of another is named.** With five curves on the chart, Find n replaced the fifth without a word.
9. **"Working" shows from the start of every wait.** With a lot of 1,000,000 the old screen stood still for up to about 9 s first.
10. **Help opens at the page about the screen,** and Right opens it from Tails, Find n and Find. The noncentral t is "worked out by adding small areas", not "exactly".
11. **The forms give their limits and come back after a refusal.** A key without a job draws nothing. The line that Home gets says which probability OC_PA holds.

No probability, critical value, sample size or plan changed for the same entries.

## For the book and the pages

- If the text says that the t-test needs "a little more" than the z-test, it can be 5 beside 2.
- A picture of two or more curves with very different n needs a new capture, and so do the opening page, Tails and help 1.
- The line that Home shows has other words.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_OCLab.py`: 123 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round115/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round115/calculator_check.md` has the steps.
- Limits: With a lot of 1,000,000 and plans near n = 2,000 the chart takes over a minute on a G1 by the count of steps, with "Working" on the screen, and a move of the marker 1 to 2 s. The HP manuals were not opened again: the credits rest on the program's own notes.

## Choices that the screen explains

- A plan is searched with the binomial (type B), even when a lot is set: the page of the plan says so and when it is close.
- α is from 0.001 to 0.2 and n from 2 to 10,000: the forms and help page 3 say so.
