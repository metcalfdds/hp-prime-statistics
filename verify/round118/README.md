# Round 118 (22 December 2026): the four-point standard for FishLab, NetLab, MandelLab and CorrLab

The next batch after round 117, lowest scores first. **All of them pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| FishLab | Help said of every pond what holds up to 500 fish | The sentence was written for the ponds of the game, and Many takes larger ones |
| FishLab | Many changed the next ponds of a seeded game | One stream of random numbers served both |
| NetLab | Steps spoke of odds and showed none | The page was written with percents, and the sentence came from the help |
| NetLab | A tap beside a table closed the page | Only a tap on a table kept it open |
| MandelLab | Back returned to a place with the steps of another one | The list of views held the middle and the width only |
| MandelLab | Help during the drawing left the picture unfinished, and nothing finished it | Any press ended the drawing, and only a new view started another |
| MandelLab | A whole number could lose 1 on its way to MicroPython | int() cuts a number that arrives a hair below itself |
| CorrLab | A guess on the wrong side of 0 and a far guess on the right side looked the same | The points stop at 0, and no line named the direction |
| CorrLab | Many changed the next plots of a seeded game | One stream of random numbers served both |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

`check.R` works a few numbers of these programs out with R's own functions; all of them agree (`REPO=. Rscript verify/round118/check.R`).
