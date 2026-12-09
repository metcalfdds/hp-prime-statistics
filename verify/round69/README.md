# Round 69 (8 December 2026): probabilities in the frequency column of Statistics 1Var, run on our Virtual Calculator

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Round 67 wrote Lessons Learned v7zzzh rule 130 ("With probabilities in a frequency column, only x̄ and σX are read") from HP's Command Tree and from the screens printed in Larry Schroeder's *HP Prime Guide: Finite Mathematics* (2022), and said that it had not yet been run on our Virtual Calculator. The book's next draft has a Caution paragraph in Appendix F and a paragraph in Chapter 5 that rest on it, and the list of corrections for that draft asked for the run first. Roger, 8 December 2026, 08:17: "Yes go back to work". This round is that run. It changes no program.

## What was run

`diagnostics/FreqSeed_beta1.txt` puts three small probability distributions into the Statistics 1Var app's lists, each as its values and their probabilities:

| Lists | Values | Probabilities | Their sum, worked out exactly |
|---|---|---|---|
| D1, D2 | 1 to 6 (a fair die) | 1/6 each, which 12 digits hold as 0.166666666667 | 1.000000000002, a hair over 1 |
| D3, D4 | 0, 1, 2, 3 | 0.1, 0.2, 0.3, 0.4 | exactly 1 |
| D5, D6 | 1, 2, 3 | 1/3 each, held as 0.333333333333 | 0.999999999999, a hair under 1 |

On the Virtual Calculator 2.4.2 (build 2026-09-09), the program was copied in, Checked in the Program Catalog, and run. Its returned line, which adds each list of probabilities in a PPL loop, was "FreqSeed: D2 adds to 0+1, D4 to 0+1, D6 to -0.000000000001+1": the loop's 12-digit sum of the die's six probabilities rounded to exactly 1. Then, in the app's Symbolic view, H1 was set to D1 with the frequency D2, H2 to D3 with D4, and H3 to D5 with D6, and Stats was tapped in the Numeric view. The two screens are `diagnostics/FreqSeed_beta1_vc_stats1.png` and `FreqSeed_beta1_vc_stats2.png`.

## What the app showed

| Row | H1: the die | H2: 0 to 3 | H3: 1 to 3 | The distribution's own value |
|---|---|---|---|---|
| n | 1 | 1 | 1.00000000 | (the sum of the probabilities) |
| Min, Q1, Med, Q3, Max | 1, 2, 3.5, 5, 6 | 0, 1, 2, 3, 3 | 1, 1, 2, 3, 3 | the same, each |
| ΣX | 3.50000000 | 2 | 2 | 3.5, 2, 2 (the mean) |
| ΣX² | 15.1666667 | 5 | 4.66666667 | 91/6, 5, 14/3 |
| x̄ | 3.5 | 2 | 2 | 3.5, 2, 2 |
| sX | 1,207,614.73 | +Inf | NaN | none: no sample here |
| σX | 1.70782513 | 1 | 0.81649658 | √(35/12) = 1.70782513, 1, √(2/3) = 0.81649658 |
| serrX | 1,207,614.73 | +Inf | NaN | none |
| ssX | 2.91666667 | 1 | 0.66666667 | the variance: 35/12, 1, 2/3 |

## What it means

1. **x̄ and σX are the distribution's mean and standard deviation, in all three columns.** Rule 130 stands, and is now a fact seen on our own Virtual Calculator, not only in a book's screens.
2. **sX and serrX are worthless here, in three different ways.** The sample formulas divide by n − 1, where n is the sum of the probabilities. Where that sum was a hair over 1 (the die), sX was 1,207,614.73, which means that the app's n − 1 was about 2E-12 (35/12 divided by the square of 1,207,614.73). Where the sum was exactly 1, sX was +Inf, a division by 0. Where it was a hair under 1, sX was NaN ("not a number"), the square root of a negative number. serrX, which is sX divided by the square root of n, showed the same three values, because n is 1.
3. **The app's sum is not the program's sum.** The PPL loop added the die's six probabilities to exactly 1 in 12 digits, yet the app's sX shows that the app's own n was about 1 + 2E-12, as the exact sum is. So which of the three values a student sees cannot be told from adding the probabilities on the calculator; only that it will be one of them.
4. **ssX was the variance in every column**, to the eight decimals shown, because the sums were within 1E-12 of 1. Round 67's note stands: ssX is the variance only when the probabilities add to 1, and a table of rounded probabilities (percentages that add to 101.68%, in the book) moves it away from σX².
5. **The quartiles and the median were the distribution's own** (checked by hand from the cumulative probabilities). But the die's median, 3.5, lies where the cumulative probability is exactly one half, so a rounding of the probabilities could have moved it to 3 or 4. The rule still names only x̄ and σX.
6. **n shows "1" or "1.00000000"**, and ΣX shows "3.50000000" beside x̄'s "3.5": a value that is not exactly a short decimal is shown with eight decimals in the app's narrow column. A student may read that as a sign that something is off; it is only the display.

A program copied in as a file did nothing at Run in the Program Catalog until it was Checked (four presses); after the Check it ran. Lessons Learned already has this (ChiTable, §16), so it is a confirmation, not a new rule.

## Changed in this round

- `diagnostics/FreqSeed_beta1.txt` (new), with the two screens beside it.
- Lessons Learned v7zzzi: §10's paragraph and rule 130 now say what our Virtual Calculator showed, with these numbers; the links in `README.md`, `docs/README.md` and `START_HERE.md` follow it.
- The book's list of corrections (held with the manuscript, not here) gets these results for its two paragraphs, which said to try them first.
