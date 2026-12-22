# Round 119 (22 December 2026): the four-point standard for GraphLab, HotSpotLab, MontyLab and RRLab

The next batch after round 118, lowest scores first. **All of them pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| GraphLab | "The bars exaggerate" with two equal numbers | The line looked at the axis and not at the numbers |
| GraphLab | 2.01 times the area beside 100.0% more | The size was read from the whole pixels of the drawing |
| HotSpotLab | The rule for a real hot spot stood under every map, whatever its numbers | The line was fixed text |
| HotSpotLab | "Three hot spots hold 1 of the 72 dots." | The sentence was written for 3 dots or more |
| MontyLab | One seed gave students different games when they picked different doors | The host's pick took a random number only in some games, and all games shared one stream |
| MontyLab | A tap on "Start a new game" emptied the record | Its name did not say so, and nothing asked |
| RRLab | "Nobody can tell why a person said yes" when everyone got the real question | The line was fixed text, and the slider goes to 100% |
| RRLab | "Give or take: 0.0" when all 200 people said the same | The formula gives 0 there, and 0 was printed |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

`check.R` works a few numbers of these programs out with R's own functions; all of them agree (`REPO=. Rscript verify/round119/check.R`).
