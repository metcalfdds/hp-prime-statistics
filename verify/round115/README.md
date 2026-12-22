# Round 115 (22 December 2026): the four-point standard for CheckLab, MetaLab, OCLab and CICatcher

The next batch after round 114, lowest scores first. **All of them pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| CheckLab | A printed p = .05 was judged as not significant, so the page could say "the verdict changes" where it does not | The rule asked for a p-value below 0.05, not 0.05 or less |
| CheckLab | A small p-value was shown as 0.0000 | Only the first of three lines looked for a value too small for four decimals |
| CheckLab | The page spoke of a blue area where none was drawn | The picture stops at 12, and the sentence did not know it |
| MetaLab | A prediction interval wider than the plot looked as if it ended at the plot's edge | Its two ends were held inside the plot, and the end bars were drawn there |
| MetaLab | A formula on the screen did not give the number beside it (z of a ratio) | The words were written for a difference; a ratio is worked out in logarithms |
| MetaLab | One study with nearly all the weight stopped the program | A subtraction of two numbers that agree to 12 digits gave 0, and then came a division by it |
| OCLab | A large sample's curve beside a small one was drawn many times too wide | Each curve had 33 points over the whole width of the chart, whatever its own width |
| OCLab | A small lot's curve could run out of the chart, over the numbers | The whole number of defective items was rounded up past the chart's end |
| OCLab | A typed marker was changed without a word | It was rounded to what one pixel is worth, which is right for a finger only |
| CICatcher | Help 5 spoke of 90 % in a run for 95 % or 99 % of the population | The page was written for the first choice and not built from the setting |
| CICatcher | A line that holds a little less than the whole population was said to hold 100.0 % | Rounding to one decimal |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

`check.R` works a few numbers of these programs out with R's own functions; all of them agree (`REPO=. Rscript verify/round115/check.R`).
