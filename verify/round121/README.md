# Round 121 (22 December 2026): the four-point standard for RateLab, SeriesLab, ChaosLab and SpatterLab

The next batch after round 120, lowest scores first. **All of them pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| RateLab | The page named one city as the highest when two were equal | Only the first of two equal cities was named |
| RateLab | "1 burglary for every 2 people" stood for 1.5 to 2.4 | The number was rounded to a whole one, however small |
| SeriesLab | Students were told to compare a number with one that had gone | A note took the place of the truth after each tap on New |
| SeriesLab | Help said that the real effect is 0, whatever the slider held | The sentence was written for the start alone |
| ChaosLab | Three menu items cleared the picture without saying so | No note was written for them |
| ChaosLab | "Each color is one of its four moves" on a fern with all points blue | The sentence did not look at the setting of the colors |
| SpatterLab | The hidden source was printed when the student left | The last sentence and SX_VALS did not look at whether it is hidden |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

`check.R` works a few numbers of these programs out with R's own functions; all of them agree (`REPO=. Rscript verify/round121/check.R`).
