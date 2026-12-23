# For the Virtual Calculator: the ten programs of pull request 133

For each: put the `.txt` into the calculator, press Check ("No errors in the program" expected), open it from a freshly started calculator, and follow its steps. Look for text that is cut off or on top of other text, and note any difference from what the step says.

## StudRange_beta_ver06

`programs/StudRange_beta_ver06.txt`; `docs/changes/StudRange_beta_ver06_CHANGES.md`

1. Critical value, α 0.01, k 40, df 120: q crit = 6.3156. Write down the seconds.
2. Critical value, α 0.05, k 100, df 1,000: 6.1077. With k 3 and df 12: 3.7729.
3. Tukey HSD, α 0.01, k 40, m 4, MSE 1, df 0: "ν = 120", q crit 6.3156, HSD 3.1578.
4. p-value from q, q 7, k 100, df 3: 0.32896. Write down the seconds. With q 3.5, k 3, df 12: 0.07000.
5. Quit: the box ends "(Python)", whole.
6. Distribution plot, Menu, 5, m = 5 on a calculator that was just reset (or a new one). Reset it and do the same again: the two percentages differ.

## TDist3D_beta_ver06

`programs/TDist3D_beta_ver06.txt`; `docs/changes/TDist3D_beta_ver06_CHANGES.md`

1. Press ν− until it stops: ν = 0.5, t crit 164.558, beyond ±2: 0.446. No error.
2. Menu, Set ν: 0.99: t crit 13.014, beyond ±2: 0.297. Then 1: t crit 12.706, beyond ±2: 0.295.
3. Curves: tap the top of the lowest curve: ν = 0.5.

## StatDist_beta_ver06

`programs/StatDist_beta_ver06.txt`; `docs/changes/StatDist_beta_ver06_CHANGES.md`

1. Student's t, df 0.5, P(X ≤ x) with x = 2: 0.777243. Then P(X > x) with x = 2: 0.222757. df 0.9, P(X ≤ x) with x = −2: 0.158017, and a curve.
2. Normal, μ 0, σ 1, x = −10,000: the bell curve is there with "<< x is off the plot". The Right arrow, Zoom+, Zoom− and 0: the curve stays.
3. Between, a = −9,000 and b = 9,000: "<< a is off the plot" and "b is off the plot >>".
4. x = 60: "x is off the plot >>". x = 1.96: 0.975002, with the line of x as before.

## AnovaLab_beta_ver07

`programs/AnovaLab_beta_ver07.txt`; `docs/changes/AnovaLab_beta_ver07_CHANGES.md`

1. One-way ANOVA with the first example (attractiveness and sentence), Dots, the Right arrow (it picks Beautiful and Average), Menu, "Tukey p for this pair": after the wait the page says "Tukey p = 0.8985", with no question before it.
2. The Right arrow (Beautiful and Unattractive), Menu, "Tukey p for this pair": 0.1746.
3. Menu, Next method, then "Tukey p for this pair" once more: Tukey again, at once.

## NormExplorer_beta_ver04

`programs/NormExplorer_beta_ver04.txt`; `docs/changes/NormExplorer_beta_ver04_CHANGES.md`

1. Set μ 100 and σ 15. Compare curves, power picture, μ₂ 115, α 0.05, then any key: "x₀ = 124.67 z = 1.64", "P(X > x₀) = 0.0500" and "power = 0.2595" stand between the title and the box, whole and clear of each other.
2. Turn the S-curve on (menu 9, then 6) and take a right tail at 130: the numbers stand above the box, and the S-curve is whole up to 1, with its dot and dotted line. Tap the picture for the Explorer: the numbers stand above the box there too. Press More, then Bnd A: the hint "arrows move: lower bound" stands in the place of the title.
3. With numbers in list D1: Sample histogram, normal probability plot: the box says that NormExplorer ends. After OK the app Statistics 1Var is open under a box that says what to press. Close the box and follow it: the normal probability plot comes up.
4. Sample from N(100, 15) with n 5,000 on a calculator that was just reset (or a new one): write down mean and SD. Reset it and do the same again: they differ.

## ResampLab_beta_ver07

`programs/ResampLab_beta_ver07.txt`; `docs/changes/ResampLab_beta_ver07_CHANGES.md`

1. Load an example, make a bootstrap interval, open the BCa details before anything else: the page opens, no error.
2. The same after the CIs page: the same numbers as when the BCa page is opened first.
3. Your data 1, 2, 2, 2, 3, the median, x1000, BCa details: a = 0/0 is said, and z₀ is the normal quantile of the proportion beside it (0.506 gives +0.0150, 0.4955 gives −0.0113).

## FinanceLab_beta_ver15

`programs/FinanceLab_beta_ver15.txt`; `docs/changes/FinanceLab_beta_ver15_CHANGES.md`

1. Break-even: type PRICE 200 (COST is 250): UNITS = −3,200.00. Plot: refused, and the box says that UNITS came out below 0.
2. The key PROFIT, then Plot: refused again, and the box says that UNITS is below 0.
3. Forecasting, clear all pairs, then insert x = 20261201, 20261202, 20261203 with y = 3, 5, 4, and touch Model: the menu opens. LOG and PWR say "x too close for 12 digits".
4. Forecasting with the pairs it opens with, Model: the menu as before.

## ErrorRate_beta_ver06

`programs/ErrorRate_beta_ver06.txt`; `docs/changes/ErrorRate_beta_ver06_CHANGES.md`

1. n, k: 1 test, 0 errors, rate 0.05. Bayes, then a, b: 1 and 99: "95 %" can be read, and "density" is not under it. With the prior Beta(1, 1) "density" is there.
2. Start the simulation on a calculator that was just reset (or a new one) and write down its numbers. Reset it and do the same again: the numbers differ.

## GaltonBoard_beta_ver05

`programs/GaltonBoard_beta_ver05.txt`; `docs/changes/GaltonBoard_beta_ver05_CHANGES.md`

1. Menu line 5 (the fast run) on a calculator that was just reset (or a new one): write down the counts of a few bins. Reset it and do the same again: the counts differ.

## PowerViz_beta_ver04

`programs/PowerViz_beta_ver04.txt`; `docs/changes/PowerViz_beta_ver04_CHANGES.md`

1. Two means, unequal σ and n: 100.5, 105.2, 10.5, 20.3, 37, 22, α 0.05. Menu, "Where n comes from": the line with the numbers goes on in a second line and ends in "^2/22". Touch Tails (2-sided): n₁ = 285.43 below it. The last line, "tiny extra power changes nothing here.", is there and clear of "any key or tap = back".
2. The same with −9999.5, −9989.5, 999.9, 888.8, 4999, 4888, 1-sided and 2-sided: the green line has its end, "> 5,000", and all 18 lines can be read.
3. First test, the numbers it opens with, touch key Pow-n: "formula: 55.6 → 56" stands under the dotted 0.80 line, clear of the curve.

## PrimeSpiralLab_Claude 1.04

`math-theory-claude/PrimeSpiralLab_Claude.txt`; `math-theory-claude/PrimeSpiralLab_Claude_notes.txt`

1. Prime-Rich Formulas, Choose, your own 1, 2, 1: "0 of the 500 values are prime (0.0%).", "It factors: 4 primes at most, no prediction.   z = −7.6", no green line, and the line below the picture does not name Green.
2. Your own 1, 1, 41, right after it: 326 of the 500 values are prime, "The 1923 formula predicts about 333.0.", with the green line, as on Euler's page.
3. Your own 1, −1, −30: 0 primes, "It factors: 4 primes at most, no prediction.   z = −7.4".
