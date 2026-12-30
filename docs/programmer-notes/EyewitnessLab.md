# EyewitnessLab: notes for programmers

`programs/EyewitnessLab_beta_ver05.txt`. PPL only. One exported routine, `EyewitnessLab()`, one exported list, `EY_VALS`, and 53 private routines, all named `ey...`.

It is a program of Volume III, written on 25 December 2026 and taken into `programs/` on 28 December 2026 (round 143; Roger: "Put them all in please"). Beta ver02 has the wording that ChatGPT edited ([its change note](../changes/EyewitnessLab_beta_ver02_CHANGES.md)), and beta ver03 the corrections of its source audit ([its change note](../changes/EyewitnessLab_beta_ver03_CHANGES.md)). Beta ver02 has run on the Virtual Calculator, and so has beta ver03, on 28 December 2026 on Roger's PC, 9 of 9 steps as listed (`verify/eyewitnesslab_ver03/calculator_check.md`). Neither has run on a real Prime.

## What it does

It takes one witness who chose the suspect and works out what that choice is worth, from the counts of three published lineup studies, under any percent before the lineup. A second page does the same for a witness who gets sure later, in court. [The change note](../changes/EyewitnessLab_beta_ver01_CHANGES.md) has the pages, the numbers, and the sources.

## How it is built

- **A script writes the file.** `verify/eyewitnesslab_ver03/make_eyewitnesslab.py` puts it together from a template, a file of words, the studies' counts in `studies.json`, 13 helpers taken from PhotoGramLab, and 11 small routines taken from MatchLab, renamed. No count is typed into the program by hand, and the three likelihood ratios in the help and the quiz are worked out from the same file.
- **One routine, `eyRate`, gives every rate.** It takes how much of each group counts: 1, 0, 0 for the sure witnesses at the lineup, and 1, w, w for "I am sure" in court.
- **Odds are kept as one number and a side**, as in MatchLab, so nothing is divided by a number near 0 and the two percents always add up to 100.
- **The chart keeps its still parts in `G2`.** Only the red line, the three squares, and the panel are drawn again while a finger moves.

## Decisions, and why

- **Each number comes from the rounded ones on the page.** The rates keep four digits and the likelihood ratio three. A test shows that every likelihood ratio is also the exact one to three digits.
- **The interval is the usual one for a ratio of two proportions**, by its logarithm. Where it includes 1, the page says that an LR of 1 (no change) also fits.
- **The chart does not wait for the finger to lift**; the other pages do.

## What we learned

- **A tie can round one way on a PC and the other way on the calculator.** 84 × 9.54 ÷ 16 is exactly 50.085. In the PC's binary numbers it falls a hair below and becomes 50.08; in 12 decimal digits it becomes 50.09. The test runs those cases with the calculator's digits.
- **Say who is who before you count.** "Each witness chose the suspect" and "2 chose someone else" contradicted each other on the first draft of the first page.
- **A new sentence can run into its neighbor.** The edited question on the first page was 20 pixels longer and touched "Up, Down", which is another line of code. The layout check compares every pair of texts on a page, and it found this.
- **To show that only the words changed, let the same random student use both versions** (`only_words.py`). The simulator's clock counts statements, and longer words take more of them, so the quotes of the quiz came in another order until both versions got the same clock.
- **A label belongs with the data it names.** "0 to 60" was one text for three studies, and it was wrong for the one whose scale began at 10. The range now stands in `studies.json` beside the counts, and `eyStudy` sets both.

## Limits, and what is not done

- Not run on a real Prime. Whether the red line keeps up with a finger on a G1 is not known.
- The court page is a what-if: right and wrong witnesses get surer equally often. A help page says so.
