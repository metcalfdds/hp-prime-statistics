# Round 113 (22 December 2026): the four-point standard for LRLab, TrendTest, GaltonBoard and DescribeLab

The next batch after round 112, lowest scores first. **All of them pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| LRLab | Another example kept the clavicle's odds, 231 to 113 | One example set the odds and no other one set them back |
| LRLab | The words of the old example stood over the student's own numbers | The forms changed the numbers and left the words |
| LRLab | "Too large to draw" of an LR far below 1 | One sentence was written for both ends |
| LRLab | A value far from both curves got the strongest words and no warning | The words were read off the LR alone |
| TrendTest | Scores close together divided by 0 | The variance was a difference of two large sums, which came out as 0 in 12 digits |
| TrendTest | One wrong number threw all the typed numbers away | All three forms were checked at the end, and the program went back to the menu |
| TrendTest | The letter p had two meanings on one page | The proportion and the p-value are both written p in textbooks |
| TrendTest | The 0 key did nothing and the 1 key restored | The wrong key number |
| TrendTest | The slope with midranks was cut to one digit | At most six decimals |
| GaltonBoard | An arrow key at the end of its range cleared all the balls | The board was cleared whether or not the number had changed |
| GaltonBoard | "There is no exact limit" over the limit itself | A p that the program cannot write as a fraction was taken for one without a limit |
| GaltonBoard | "Too many paths to draw" for one path | The rule looks at the number of rows, and the message spoke of the paths |
| GaltonBoard | The 0 key did nothing and the 1 key poured | The wrong key number |
| GaltonBoard | A finger still down after a menu dropped a ball | Only the keys were emptied, not the touch screen |
| GaltonBoard | The tallest bar's count was crossed by two dotted lines and a square | Inside a bar nothing kept its place free |
| DescribeLab | Every move of the red marker took seconds | The same steps were counted again for each picture |
| DescribeLab | A sentence gave the wrong rule for the mode | One sentence was written for four statistics |
| DescribeLab | s and IQR were explained nowhere | They were taken as known |
| DescribeLab | A long list stood still without a word | It had been tried with the 432 men only |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

`check.R` works a few numbers of these programs out with R's own functions; all of them agree (`REPO=. Rscript verify/round113/check.R`).
