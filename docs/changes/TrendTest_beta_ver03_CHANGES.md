# TrendTest_beta_ver03: changes (22 December 2026)

Round 113: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `TrendTest_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round113/fix_TrendTest.py` builds this version from beta ver02.

## What changed

1. **An opening page** that says what the test is for and what to do first. The program opened with a menu of seven lines and no word of explanation.
2. **One sentence from the two tests together,** on the results and under the plot: "The proportion rises steadily with the score." "The levels differ, but there is no clear steady rise or fall."
3. **p is the p-value, and nothing else.** On the first page it was also the head of the column of proportions and the left side of the line. These say "prop." and "proportion".
4. **A wrong number brings its own form back,** with everything that was typed, and names the level: "Level 2 has 20 cases and a total of 10." Until now up to 18 numbers were gone.
5. **Scores that lie close together work.** 999.999 and 1,000 were accepted, and then the program divided by 0.
6. **"2 expected counts are below 5, so the p-values are rough."** Nothing said so before.
7. **The two formulas explain their letters,** and a sentence reads the odds ratio: "At level 4 the odds are 7.561 times those at level 1."
8. **The slope with large scores is written for 1,000 units of score,** where midranks gave "0.000001 * score". A score of 0.125 is shown as 0.125, not 0.13. The sum on page 2 has three decimals, so that it adds up.
9. **The 0 key restores.** The program looked for key 42, which is the 1 key; the 0 key is 47.
10. **Help opens at the page of the view last seen,** and has two more pages: the odds ratios and the words, and the limits and the sources. Results comes back to the page last seen. "ref" no longer stands on the axis of the odds ratio plot. A key without a job draws nothing.

No χ², p-value, limit, odds ratio or slope changed for the tables that worked before.

## For the book and the pages

- The first results page changed: "prop." heads the column, the line reads "proportion = ...", and the scores are named at the top right.
- The program opens with a page, not with its menu: a key comes first.
- Help has five pages, not three.
- A picture of a results page, a plot or the help needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TrendTest.py`: 85 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round113/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round113/calculator_check.md` has the steps.
- Limits: The lines that the CAS writes on page 4 were not run: the simulation has no CAS and showed the page of decimals. They did not change.

## Choices that the screen explains

- The program prints Mantel's (N−1) form, where R and SAS print Armitage's N form: help page 3 says so, with both numbers for the snoring data.
- 0.5 is added to every count when one is 0: page 3 and help page 4 say so.
