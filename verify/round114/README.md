# Round 114 (22 December 2026): the four-point standard for LineupLab, ProfileLab, SampleLab and AgreeLab

The next batch after round 113, lowest scores first. **All of them pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| LineupLab | A lineup was named as the better one where the difference is within the luck of the sample | The sentence looked at which area is larger, not at how much |
| LineupLab | The Up key could lower the percent of guilty suspects, and the Down key could raise it | The keys had limits of 5% and 95%, the form 1% and 99% |
| LineupLab | Counts stood under a percent that they do not give | The percent was changed and the counts were not named |
| LineupLab | "As in the study, about half" with the student's own counts | The words were written for the two studies |
| ProfileLab | A profile of one locus that everyone shares stopped the program | ln(1 - p) with p = 1 is ln(0) |
| ProfileLab | OK in the form "1 in", with nothing typed, made a very rare profile a million times more common, or worse | The form could not hold the number, so it offered 1,000,000 |
| SampleLab | The red curve of lab 4 did not show the count it was said to show | The curve is n times the bar's width times the density at one point; the count of a wide bar needs the area under the curve |
| SampleLab | Seed 0 after a seed gave the same samples on every calculator | Nothing was done for seed 0, so the numbers went on from the seed |
| SampleLab | Order threw the counts away | The key was written for the page of one sample |
| SampleLab | The first bar of a binomial or Poisson histogram could count one value too many for the model, less than 0.2 of a count | IP cuts toward 0, so a value just below the first bar went into it |
| AgreeLab | A result of one analysis stood on the page of another | The line for notes was not emptied when the page of two raters opened |
| AgreeLab | PABAK was said to run from -1 to 1 for any number of categories | The sentence was written for 2 categories |
| AgreeLab | A slope and an SE of 1.353E14 were shown where every mean is the same | The test for "all the same" looked at a sum of squares, which rounding keeps a hair above 0 |
| AgreeLab | Large counts lost digits on their tiles | The tiles are 21 to 34 pixels wide, and 99,999 needs 33 |
| AgreeLab | A formula was credited to the wrong paper | The 1986 paper gives an approximation; the formula used is in the paper of 1999 |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

`check.R` works a few numbers of these programs out with R's own functions; all of them agree (`REPO=. Rscript verify/round114/check.R`).
