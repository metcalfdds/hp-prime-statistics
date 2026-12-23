# For the Virtual Calculator: the 26 programs and 5 Labs of round 107

For each: put the `.txt` into the calculator, press Check ("No errors in the program" expected), open it, and follow its steps. Look for text that is cut off or on top of other text on each changed screen, and note any difference from what the steps say. These versions replace those of rounds 104 and 105, so the steps of `../round105/calculator_check.md` for the same program belong to the check too, if they have not been done. The change note named under each program gives, for each fault, the entries that showed it.

## DNAMixLR_beta_ver06

`programs/DNAMixLR_beta_ver06.txt`; `docs/changes/DNAMixLR_beta_ver06_CHANGES.md`

1. New case, one locus: alleles 12, 13, 14, victim 1 and 0 (0 = outside the mixture), suspect 2 and 3. Every page says "No combined LR", whole and in red.
2. A locus with 2.7 alleles: refused.
3. After the first check: Start the calculator again (or reset it), open the program, load the worked example and choose Plot: LR against θ first: the plot comes.

## FDAES_beta_ver03

`programs/FDAES_beta_ver03.txt`; `docs/changes/FDAES_beta_ver03_CHANGES.md`

1. Bayesian Combination, Age, 500: refused, and the line stays at 18.0. Age, 18.25: the box says 18.3. Age, 110, then Right: the line stays at 110.
2. The combination page: the lines with "95% CI (2 SD)" and with the 1.25 are whole.

## BayesTree_beta_ver05

`programs/BayesTree_beta_ver05.txt`; `docs/changes/BayesTree_beta_ver05_CHANGES.md`

1. Enter values: prior 0.01, sens and spec 0.95, N 1,000. "shown rounded" stands clear of the numbers near it, and the odds line reads "0.01010 × LR+ = 0.1919", whole.
2. Enter counts 8.7, 2, 1, 9: refused, and the tree is as it was.
3. Help, page 2: the four lines on the limits and on "shown rounded" are on the screen.

## AnovaLab_beta_ver04

`programs/AnovaLab_beta_ver04.txt`; `docs/changes/AnovaLab_beta_ver04_CHANGES.md`

1. Put 1000000.001, 1000000.003, 1000000.002 in D1 and 1000000.002, 1000000.005, 1000000.004 in D2, one-way: F = 2.500.
2. After the first check: The help line of the form for alpha is whole.

## BenfordLab_beta_ver04

`programs/BenfordLab_beta_ver04.txt`; `docs/changes/BenfordLab_beta_ver04_CHANGES.md`

1. Put 4, 4, 4, 9, 4, 4, 4, 9, 4, 4, 4, 9 in D1 (the program needs at least 10 values), choose it, open the units page and press the right arrow ten times: the bars are the first digits of those four values times the factor that the title shows. Work them by hand.
2. On the same page, with this few values, "(only a rough guide)" stands whole beside p.
3. After the first check: Units: a tap on the printed 10 gives × 10.00.

## Blackjack_beta_ver03

`extras/games/Blackjack_beta_ver03.txt`; `extras/games/Blackjack_beta_ver03_CHANGES.md`

1. The table and the page Why say "First bets" and "the first bets", whole.
2. Help pages 1, 2, 4, 5, 6 and 9: every line is whole.
3. After the first check: Help page 5: the lines on standing and doubling are whole.

## BurrLab_beta_ver05

`programs/BurrLab_beta_ver05.txt`; `docs/changes/BurrLab_beta_ver05_CHANGES.md`

1. Put 50.213, 50.258, 50.773, 50.329, 50.296, 50.073 in D1 and fit My data: C = 951.0, K = 0.2836, ln L = 1.74, each of C, K, S with its SE.
2. Put 1, 2, 3, 4, 5, each divided by 10,000, in D1, fit, Esc, Exact moments: the page opens.
3. After the first check: Fit the BJS data, Explr, Esc: the touch keys are A-D, Data, Rare, Explr, Menu, More again. In the explorer, mode, median and mean can be read, and the 0 key works.

## CentralLimit_beta_ver07

`programs/CentralLimit_beta_ver07.txt`; `docs/changes/CentralLimit_beta_ver07_CHANGES.md`

1. The form for the means: N = 20.9 is refused, then 200.9 samples is refused; each sentence is whole and says that nothing changed.
2. Put a text, "abc", in D1 and choose D1 as the population: the sentence "D1 holds something that is not a number, so the population did not change." is whole.
3. Choose a skewed population, n = 2, 500 samples, and tap the last bar on the right: the box says "or more".
4. The opening page: "The means form a bell when n is large," is whole. Time one run of 200 samples of 30.
5. After the first check: On the plot, 0 shows and hides the curve.

## DataLoad_beta_ver04

`programs/DataLoad_beta_ver04.txt`; `docs/changes/DataLoad_beta_ver04_CHANGES.md`

1. Type 1000.001, 1000.003, 1000.004, 1000.006 and 1000.009 into column 1 of M1, load it and open its histogram: the smallest and the largest read apart, and so do the labels of the axis.
2. Help pages 1 to 3: the new last lines are whole.

## DiceLab_beta_ver05

`programs/DiceLab_beta_ver05.txt`; `docs/changes/DiceLab_beta_ver05_CHANGES.md`

1. Many: the note with 1,000 rolls ("so that the bars fit: time to decide") is whole.
2. Help pages 2 and 4 are whole. Press Esc in the middle of Many: it stops.

## EpiStats_beta_ver05

`programs/EpiStats_beta_ver05.txt`; `docs/changes/EpiStats_beta_ver05_CHANGES.md`

1. 2×2 Table, 4, 8, 2, 10, the NNT page: "6.00", and no "round up: 7".
2. After the first check: PPV against prevalence: the numbers under the plot, the two lines of words and the slider stand clear of each other; 0 goes back to your sample. 2×2 table, page 5, tap a row: no heading above the box.

## FinanceLab_beta_ver13

`programs/FinanceLab_beta_ver13.txt`; `docs/changes/FinanceLab_beta_ver13_CHANGES.md`

1. Classic 12C: type PV = 100.005. It is refused. n 2, i 1.25, PMT 50, solve FV: -100.625.
2. Break-even: PRICE 3, COST 0, FIXED 100, PROFIT 0, solve UNITS, then PROFIT: 0.00. Plot: "no profit and no loss".
3. The new help lines: nothing is cut at the right edge or under the last line.
4. After the first check: Just after the start, go to Amortization: "PMT is ? on the Classic 12C page: not worked out yet."

## FitCheck_beta_ver06

`programs/FitCheck_beta_ver06.txt`; `docs/changes/FitCheck_beta_ver06_CHANGES.md`

1. The exact test, Castaneda: "z = (x - E)/SD = (339 - 688.17)/11.99281 = -29.11 SDs", whole on the screen.
2. Type 0.0001, 0.0002, 0.0002, 0.0005 into D1 and test normality: s is not 0.000, and the labels of the bins differ.
3. After the first check: First two digits with one value below 10: "One value is below 10."

## Keno_beta_ver03

`extras/games/Keno_beta_ver03.txt`; `extras/games/Keno_beta_ver03_CHANGES.md`

1. The pay table for 5 spots: "the sum of Adds before rounding" is whole.
2. Help page 6 is whole.

## Norm3_beta_ver04

`programs/Norm3_beta_ver04.txt`; `docs/changes/Norm3_beta_ver04_CHANGES.md`

1. Home: `Norm3(0,1,8)`: "P(X ≤ x₀) > 0.9999", "P(X > x₀) < 0.0001".
2. Home: `Norm3(0,1,2000000)`: it is refused, and the words name 1,000,000 σ.
3. The help has two pages, and no line of the second passes the right edge.
4. After the first check: Move the mean ten times, then 0: the window fits again.

## RankLab_beta_ver04

`programs/RankLab_beta_ver04.txt`; `docs/changes/RankLab_beta_ver04_CHANGES.md`

1. Put 1, 1.00000000001, 1.00000000003, 1.00000000002 in D1 and 1, 2, 3, 4 in D2, compare them, and look at each picture: each is drawn at once and the program goes on.
2. Put 20000, 30000, 45000 in D1 and 25000, 41000, 52000 in D2: the numbers under the axis are whole and none lies on another.
3. Help page 8 is whole.
4. After the first check: Rossi, Plot: every letter of the line above the strip can be read.

## RegressLab_beta_ver04

`programs/RegressLab_beta_ver04.txt`; `docs/changes/RegressLab_beta_ver04_CHANGES.md`

1. Tap the numbers at the right: the form names the two ends; type the lower one: it is taken. Type 550.25: the page says At x = 550.25.
2. Put 1, 2, 3, 4, 5 in C1 and 2, 1, 3, 1, 2 in C2. Data, My lists: a curve, y = C2, x = C1, then Coefs: b of x is 0.
3. Help pages 5 and 6 fit inside their frames.

## ResampLab_beta_ver04

`programs/ResampLab_beta_ver04.txt`; `docs/changes/ResampLab_beta_ver04_CHANGES.md`

1. Put 1/3 in D1 seven times (as the number 0.333333333333) and run the test on one mean: refused with a sentence that is whole.
2. Put 200000000 in D1 with three other values: refused, and the sentence names the limits.
3. Help has 6 pages; page 5, "Limits and rules", is whole.
4. Ask for many resamples with ×100 and press Esc before it ends: "stopped by Esc" does not lie on the line of the BCa interval.

## Roulette_beta_ver03

`extras/games/Roulette_beta_ver03.txt`; `extras/games/Roulette_beta_ver03_CHANGES.md`

1. The histogram for 10 spins on red: its right end is +10 when a player won all ten spins, and otherwise the best result that came up, mostly +8.
2. Help pages 2, 4, 5 and 6 are whole.
3. After the first check: Many, 10 spins on one number: the ends of the picture are nets that can be had, such as −10 and +62.

## ScatterLab_beta_ver04

`programs/ScatterLab_beta_ver04.txt`; `docs/changes/ScatterLab_beta_ver04_CHANGES.md`

1. Put 1, 2, 3, 4, 5, 6 in C1 and 1, 3, 2, 5, 4 in C2. Data, Load: a red line names both lengths.
2. After the first check: Zoom, then 0: the window fits again.

## StatDist_beta_ver03

`programs/StatDist_beta_ver03.txt`; `docs/changes/StatDist_beta_ver03_CHANGES.md`

1. Gamma, lower tail, the form as it opens: "Working ..." and then the plot in about 8 s on a G1. Press 0: the plot comes back at once.
2. Turn on the cumulative curve: about 10 s on a G1, once.
3. Hypergeometric, lower tail, N 50, K 40, n 15, k 3: "k must be from 5 to 15 with these numbers."
4. χ², lower tail, df 1, x 0: "f(x) is infinite". With df 2: 0.5.
5. Normal, Between: the form for a and b comes up on a clean screen.
6. Help page 5 of 5: no line passes the right edge.
7. Uniform, a = 2, b = 200: the last number on the axis, 200, is whole.
8. After the first check: The touch keys Values and Math are whole. Zoom, then 0: the window fits again.

## StudRange_beta_ver04

`programs/StudRange_beta_ver04.txt`; `docs/changes/StudRange_beta_ver04_CHANGES.md`

1. p-value page: k = 87, df = 60, q = 10. p is about 0.000006 (R: 0.00000607). Write down how many seconds the page takes.
2. Critical value with df = 12.9: refused.
3. The yardstick with a difference of 1.365 and an HSD of 1.3652: the two can be told apart.
4. Help pages 4 and 5 are whole.
5. After the first check: Plot, menu item 5: the simulation runs where MicroPython answers, and the counts are out of 2,000. On the plot, 0 sets q obs to q crit, and .025 and .01 do not touch.

## TankLab_beta_ver04

`programs/TankLab_beta_ver04.txt`; `docs/changes/TankLab_beta_ver04_CHANGES.md`

1. The main page: "A line past the end of the scale is drawn at its end." is whole.
2. Help pages 1, 4, 5, 6 and 7 are whole.

## TestChooser_beta_ver04

`programs/TestChooser_beta_ver04.txt`; `docs/changes/TestChooser_beta_ver04_CHANGES.md`

1. Take the quiz, case 1 (sentence lengths), and answer Mann-Whitney: the green line says "Accepted too: skewed measurements may go to ranks."

## TTestLab_beta_ver04

`programs/TTestLab_beta_ver04.txt`; `docs/changes/TTestLab_beta_ver04_CHANGES.md`

1. One sample, typed numbers, N = 10.5: refused, and the sentence is whole.
2. One sample with a very large t (mean 100, μ₀ 50, SD 5, N 30): the picture says "(off the plot)".
3. "Pooled or separate?" names df, t crit and p.
4. Help page 2 is whole.

## TTestLabG_beta_ver04

`programs/TTestLabG_beta_ver04.txt`; `docs/changes/TTestLabG_beta_ver04_CHANGES.md`

1. One sample, typed numbers, N = 10.5: refused, and the sentence is whole.
2. One sample with a very large t (mean 100, μ₀ 50, SD 5, N 30): the picture says "(off the plot)".
3. "Pooled or separate?" names df, t crit and p.
4. Help page 2 is whole.

## GoldbachLab_Claude 1.02

`math-theory-claude/GoldbachLab_Claude.txt`; `math-theory-claude/GoldbachLab_Claude_notes.txt`

1. One Even Number, 8: "expects about 1.570" and "= 0.64" in one line, whole.
2. The Goldbach Comet, 4 to 5,000, Ratio: "mean 0.95 (0.72 to 1.17)".
3. Help on One Even Number and on the Comet: the last lines are whole.

## PerfectNumberLab_Claude 1.03

`math-theory-claude/PerfectNumberLab_Claude.txt`; `math-theory-claude/PerfectNumberLab_Claude_notes.txt`

1. One Number, 8,192: "(just under 2n)". 67,108,864: the line "Its 27 divisors ..." is whole.
2. Euclid and Mersenne: the key reads "Pattern", whole.
3. Help on One Number, Classify and Aliquot Chains: every line whole.

## PrimeRaceLab_Claude 1.03

`math-theory-claude/PrimeRaceLab_Claude.txt`; `math-theory-claude/PrimeRaceLab_Claude_notes.txt`

1. The Race Mod 4, Zoom: "3s ahead by 4" stands at the right, clear of the line.
2. Neighbor Pairs, New, 100: "(rough: under 5 a cell)" beside p, on the screen and clear of it.
3. Help on all four screens: every line whole.

## PrimeSpiralLab_Claude 1.02

`math-theory-claude/PrimeSpiralLab_Claude.txt`; `math-theory-claude/PrimeSpiralLab_Claude_notes.txt`

1. Prime-Rich Formulas: the key reads "Choose", whole.
2. Values 1,000, then Choose, Your own, 100, 10000, 1000000: a box says "this formula gets 947 values, not 1,000".
3. Values 10, Euler: "predicts about 15.9 (n too small)", with z beside it, whole.
4. Help on Prime-Rich Formulas: every line whole.

## TwinPrimeLab_Claude 1.02

`math-theory-claude/TwinPrimeLab_Claude.txt`; `math-theory-claude/TwinPrimeLab_Claude_notes.txt`

1. Number Grid, 1,101: "12 primes,  1 twin pair".
2. Count vs Prediction, 10: "about 4.836 predicted", and the ratio 0.414.
3. Gaps, 101: "Most common gap: 2 and 4 (8)". Help on Gaps: every line whole.
