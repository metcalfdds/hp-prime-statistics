# Round 120 (22 December 2026): the four-point standard for RTMLab, LorenzLab, TrussLab and DesignChooser

The next batch after round 119, lowest scores first. **All of them pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| RTMLab | Help told students to judge a program by which half came back more | The sentence left out luck, the subject of the program |
| RTMLab | "part of every high count was bad luck" | What holds for the group was written of every place |
| LorenzLab | Help gave the cloud half its size | 0.001 is the most for each of x, y and z, not for the distance |
| LorenzLab | A line of text about a magenta line that was not drawn | The text did not ask whether the line is drawn |
| TrussLab | Help described the Pratt's forces, and the page showed others | The sentence held for the inner bars only |
| TrussLab | A force of the wrong sign on the scale of the plot | The largest size was printed with both signs |
| DesignChooser | The commonest quasi-experiment could not be reached from its own situation | Question 5 asked only for a long record |
| DesignChooser | Regression to the mean told as a fact about every place | It holds on average |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

`check.R` works a few numbers of these programs out with R's own functions; all of them agree (`REPO=. Rscript verify/round120/check.R`).
