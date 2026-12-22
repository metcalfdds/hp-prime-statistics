# Round 117 (22 December 2026): the four-point standard for ConfoundLab, FieldLab, Sudoku and TippettLab

The next batch after round 116, lowest scores first. **All of them pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| ConfoundLab | The page of the ecological fallacy showed people with the same pattern as their districts (r = 0.76 and 1.00) | The districts were set so far apart that they decided the r of all the people |
| ConfoundLab | Town size was named as the cause of an r that was as large inside one size | The sentence only asked whether the pull was above 0 |
| FieldLab | Field lines ran past the point where the field is 0 and shook there | The steps have a length of up to 6 pixels, so one of them jumped over the point, and the next one jumped back |
| FieldLab | Any key during the drawing started it all over | Every press was kept for the main loop, also one without a job |
| FieldLab | Help said that each line starts on a + charge | The sentence was written for the opening picture |
| Sudoku | The panel named a key that was not on the screen | More had turned the soft keys over to Watch and Solve, and nothing turned them back |
| Sudoku | Undo made a hole in a finished puzzle that could not be filled again | The list of changes was not closed when the puzzle was finished |
| Sudoku | Hint and Check were silent after a finished game | They only asked whether a game is on |
| TippettLab | The form refused the lower end of the chart that it printed itself | The end was compared with ten digits and printed with four |
| TippettLab | Nothing told the student that the program was working, for up to half a minute | No routine drew a message |
| TippettLab | A note spoke of curves while the bars were on the screen | The note was chosen by the style only |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

`check.R` works a few numbers of these programs out with R's own functions; all of them agree (`REPO=. Rscript verify/round117/check.R`).
