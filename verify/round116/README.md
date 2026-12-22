# Round 116 (22 December 2026): the four-point standard for CoinLab, IDLab, MeasureLab and NetworkLab

The next batch after round 115, lowest scores first. **All of them pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| CoinLab | Help called a run of six the mark of a real list, and the program's own fakes mostly have one | The text described people's lists (Hill, 1999), not the program's |
| CoinLab | Many changed the next rounds of a game with a seed | It set the random numbers back to the seed |
| IDLab | The product was given without a word that two of its LRs are not independent | The program follows the paper, and the help page on independence named only the two joints |
| IDLab | A what-if stood under "W. Johnson's case" | The title was set once, when the case was loaded |
| IDLab | W. Johnson's case did not bring back N | idCase set everything but N |
| MeasureLab | Reliability was called a proportion of the spread | The word stands for the standard deviation elsewhere in the program |
| MeasureLab | "Valid: yes" for a measure that help calls not valid | The verdict looked only at the middle of the shots |
| MeasureLab | The sentences on noise were wrong at 1.00 and at 0 | They did not depend on the sliders |
| NetworkLab | Home was told that A had the most ties in a network without a tie | The line used the first person on the list, not everyone who is level |
| NetworkLab | A go-between "between 0% of pairs" | A percent below one half was rounded to 0 |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

`check.R` works a few numbers of these programs out with R's own functions; all of them agree (`REPO=. Rscript verify/round116/check.R`).
