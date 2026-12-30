# Historical Cross-Checks

*Worked examples from Hewlett-Packard's statistics programs of 1974 to 1988, used as a second check on these programs*

## What this is

Most accuracy claims in this repository were checked against SciPy. Some were also checked against something much older: the worked examples HP printed in the manuals for its statistics programs, written for its calculators between 1974 and 1988.

Those manuals are useful test material:

- Each program came with its equations, its references, and a fully worked example: the inputs, the keystrokes, and the number the calculator showed.
- HP's engineers and the modern library worked independently, so where a fifty-year-old answer and SciPy agree, a program that matches both has been checked twice.

StudRange was already checked this way, against Harter's 1960 tables of the studentized range (see the [StudRange guide](studrange-guide.md)). This page adds the cases for NormExplorer and BayesTree, and general reference cases anyone can use to test a program of their own. The part added on 22 December 2026, [HP's examples in thirteen of our programs](#hps-examples-in-thirteen-of-our-programs), types the data of 64 HP examples into our programs and compares the answers.

**How the numbers were obtained.** In the first three parts (NormExplorer, BayesTree, and the general reference cases), each HP value was transcribed by reading the scanned page, not from OCR (optical character recognition, a computer's reading of a picture of text). Each was then recomputed exactly in Python (SciPy, and statsmodels for power). The full set of 35 checks passes. Every HP answer in those parts agrees with the exact value at the precision HP printed, with one instructive exception, described under NormExplorer.

**Sources.** The scans are from the Museum of HP Calculators documentation collection. The manuals are © Hewlett-Packard. Only numbers and formulas are quoted here, with page references.

**Hardware status.** The values below are expected results, computed off-device. Runs on the G1 and G2 are pending. The results in the December 2026 part come from our programs themselves, run on a PC in the test harness (a program that acts as the calculator), not on a calculator.

---

## NormExplorer: normal and inverse normal

**Source:** *HP-41 Stat Pac*, "Normal and Inverse Normal Distribution", pp. 66–68.

Set μ = 0, σ = 1.

| HP printed | Exact | Where to check | NormExplorer should show |
|---|---|---|---|
| Q(1.18) = 0.12 | 0.119000 | 3 Probability from x → P(X > x) | **0.1190** |
| Q(−2.28) = 0.99 | 0.988696 | same | **0.9887** |
| f(1.18) = 0.20 | 0.198863 | Home: `NORMALD(1.18)` | 0.1989 |
| x for Q = 0.12: **1.18** | **1.174987** | 4 x from probability → Critical value, α = 0.12 | **1.1750** |
| x for Q = 0.95: **−1.65** | **−1.644854** | same, α = 0.95 | **−1.6449** |

**The exception: HP's two inverse answers are off by one in the last digit.** The exact values round to 1.17 and −1.64, but HP printed 1.18 and −1.65. The error is in HP's method, not the transcription. The manual prints the formula it used: Abramowitz & Stegun 26.2.23, a rational approximation accurate to about 4.5×10⁻⁴.

- That formula gives 1.175091 and −1.645211, which round to exactly what HP showed.
- The Prime's `NORMALD_ICDF` has no such error, so **a correct program should not reproduce HP's digits here.**

The forward direction used A&S 26.2.17, which is accurate to 7.5×10⁻⁸. HP's forward answers are fine.

For anyone who wants to show students how a 1979 calculator did this:

```
Q(x), x ≥ 0:  t = 1/(1 + 0.2316419 x)
              Q = f(x)·(b1 t + b2 t² + b3 t³ + b4 t⁴ + b5 t⁵)
              b = 0.319381530, −0.356563782, 1.781477937,
                  −1.821255978, 1.330274429         |error| < 7.5e-8

x(Q), 0 < Q ≤ 0.5:  t = √(−2 ln Q)
              x = t − (c0 + c1 t + c2 t²)/(1 + d1 t + d2 t² + d3 t³)
              c = 2.515517, 0.802853, 0.010328
              d = 1.432788, 0.189269, 0.001308      |error| < 4.5e-4
```

---

## BayesTree: Bayes' formula

**Source:** *HP-55 Statistics Programs*, "Bayes' Formula", pp. 10–11.

HP's example: P[E₁] = 0.95, P[A|E₁] = 0.005, P[E₂] = 0.05, P[A|E₂] = 0.995. HP printed **P[E₁|A] = .09**.

Read it as a screening test:

- E₂ is having the condition, with prevalence 0.05.
- A is a positive result.
- Sensitivity and specificity are both 0.995.
- HP's answer is the probability that a positive is a **false** positive: 1 − PPV.

In BayesTree: Enter values → prior 0.05, sens 0.995, spec 0.995, N 100000.

| Readout | Expected |
|---|---|
| PPV | **0.913** (exact 0.9128; 1 − PPV = 0.0872, HP's .09) |
| NPV | 1.000 (exact 0.99974) |
| LR+ / LR− | 199.000 / 0.005 |
| Tree | D+ 5000 → TP 4975, FN 25; D− 95000 → FP 475, TN 94525 |

A test that is 99.5% sensitive and 99.5% specific, and still one positive in eleven is false. HP picked this example in 1975 for the same reason BayesTree exists.

---

## General reference cases

These come from the same manuals and are verified the same way. They are offered for checking any program that does these calculations.

### Fisher's exact test, 2×2

**Source:** *HP-65 Stat Pac 2*, program Stat 2-24A, pp. 92–94.

HP's table is 7 10 / 8 5. HP's program needed the smallest count top-left, so the example rearranges it to 5 8 / 10 7, then reports one tail.

| Quantity | HP printed | Exact |
|---|---|---|
| Probability of the observed table | 0.16 | 0.161359 |
| Next two more-extreme tables | 0.06, 0.01 | 0.057046, 0.011409 |
| One-tailed p | 0.23 | 0.231069 |
| Two-sided p (sum of tables no more probable than observed) | none | 0.462137 |

- Both column totals are 15, so the distribution is symmetric and the two-sided p is exactly twice the one-tailed.
- Pearson X² = 1.2217 (p = 0.26902).
- Yates X² = 0.5430 (p = 0.46120), close to Fisher's two-sided p, which is what the continuity correction is for.

### Chi-square test of independence, 2×2

**Source:** *HP-67/97 Stat Pac 1*, "Contingency Table", Example 1, pp. 17-04 to 17-05. A poll of 250 men and 250 women on wanting a television set: 80 120 / 170 130.

| Quantity | HP printed | Exact |
|---|---|---|
| Pearson χ² | 13.33 | 13.3333 (p = 0.00026) |
| χ²₀.₉₉ critical value, df 1 | 6.63 | 6.6349 |

Also: Yates χ² = 12.6750 (p = 0.00037), Fisher two-sided p = 0.000359, φ = −0.1633, odds ratio 0.5098.

### Larger tables and goodness of fit

**Source:** *HP-41 Stat Pac*, pp. 56–61.

| Case | HP printed | Exact |
|---|---|---|
| Goodness of fit. O = 8, 50, 47, 56, 5, 14; E = 9.6, 46.75, 51.85, 54.4, 8.25, 9.15 | χ² = 4.84 | 4.8444 |
| 2×3 table: 2 5 4 / 3 8 7 | χ² = 0.02, C = 0.03 | 0.0221, 0.0276 |
| 3×4 table: 36 67 49 58 / 31 60 49 54 / 58 87 80 68 | χ² = 3.36, C = 0.07 | 3.3574, 0.0692 |

C is Pearson's contingency coefficient, √(χ²/(N + χ²)).

### Acceptance sampling (operating characteristic curves)

**Source:** *HP-67/97 Stat Pac 1*, pp. 20-01 to 20-06. The table gives the probability of accepting a lot, by fraction defective p.

| Plan | p → HP (exact) |
|---|---|
| Finite lot (hypergeometric): N 200, n 20, accept on 0 defectives | 0.02 → 0.65 (0.6539); 0.06 → 0.27 (0.2718); 0.10 → 0.11 (0.1085); 0.14 → 0.04 (0.0415) |
| Infinite lot (binomial): n 200, accept on ≤ 1 defective | 0.01 → 0.40 (0.4046); 0.02 → 0.09 (0.0894); 0.04 → 2.656338303×10⁻³ (exact to all ten digits) |

### No shared birthday

**Source:** *HP-55 Statistics Programs*, "Probability of No Repetitions in a Sample", pp. 12–13. The probability that n people, with 365 possible birthdays, share none:

| n | HP printed | Exact |
|---|---|---|
| 4 | .98 | 0.9836 |
| 23 | .49 | 0.4927 |
| 48 | .04 | 0.0394 |

---

## HP's examples in thirteen of our programs

*Added 22 December 2026.*

The check has two steps. First, HP's answer is worked out again with SciPy and NumPy. Then HP's data are typed into our program, as a user would type them, and the program's answer is compared with the exact one. The script is `verify/hp_examples/check_hp_examples_v1.py`, and its full output is saved beside it.

**The result: 149 numbers from 13 programs, given the data of 64 HP examples, and all 149 are right.** No fault was found in any of our programs.

**You can open these examples in the programs.** Since 23 December 2026 (round 129), twelve programs have worked examples from HP's books in their menus, 59 menu items in all: RegressLab, TTestLab, TTestLabG, RankLab, AnovaLab, TrendTest, BayesLab, OCLab, EpiStats, StudRange, BiNorm3D, and BurrLab. Each one has a page that names the book and the page, and shows HP's printed answer beside the program's own. `verify/round129/README.md` lists them.

Our program's number is not the same as HP's in every row, for one of two reasons:

- **HP's printed number is not the exact one.** This is so for 10 numbers. They are listed under [HP's own mistakes](#hps-own-mistakes).
- **Our program answers with another version of the quantity.** This is so for 26 numbers. The table names the version. For example, HP gives a variance, and StatDist gives the standard deviation, which is its square root. The script checks our program's number against the exact value of the version that the program uses.

### The table

The short names of the books are explained under [The books](#the-books). Some books print the same answer with more digits than others; the table gives the answer with the most digits. RegressLab's coefficients are read from the list `RG_B`, which the program leaves in Home.

#### AnovaLab

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| One-way analysis of variance, four schools | HP-41 p. 21; HP-67/97 p. 06-06; HP-75 p. 47 | sum of squares between = 930.44; sum of squares within = 3599.562; F = 1.55092; R squared (eta²) = .20539; omega squared = .06988 | sum of squares between = 930.44; sum of squares within = 3,599.6; F = 1.551; R squared (eta²) = 0.205; omega squared = 0.070 |
| One-way analysis of variance, three treatments | HP-55 p. 87 | sum of squares between = 66.93; sum of squares within = 106.00; F = 3.79 | sum of squares between = 66.93; sum of squares within = 106.00; F = 3.789 |
| Two-way table without repeats, 3 × 4 | HP-41 pp. 24–25; HP-65 no. 2 p. 44; HP-67/97 p. 07-05 | sum of squares, rows = 26.00; sum of squares, columns = 3.33; sum of squares, error = 6.67; F for rows = 11.70; F for columns = 1.00 | sum of squares, rows = 26.00; sum of squares, columns = 3.333; sum of squares, error = 6.667; F for rows = 11.700; F for columns = 1.000 |
| Two-way analysis of variance with unequal cells | HP-75 Test pp. 58–60 | sum of squares, A = 99.28205; sum of squares, B = 1.94872; sum of squares, A × B = .10256; sum of squares within = 18.66667 | sum of squares, A = 99.28; sum of squares, B (Type III) = 2.107; sum of squares, A × B (Type III) = 0.1071; sum of squares within = 18.67 |
| Two-way analysis of variance, two per cell | HP-41 Applied p. 4 (data from Philippe, p. 197) | sum of squares, first factor = 30.42; F, first factor = 48.29; F, second factor = 64.286; sum of squares, A × B = 0.18; p, A × B = 0.39; sum of squares, total = 73.62 | sum of squares, first factor = 30.42; F, first factor = 48.286; F, second factor = 64.286; sum of squares, A × B = 0.1800; p, A × B = 0.6213; sum of squares, total = 73.62 |
| Two-way analysis of variance, three per cell | HP-41 Applied p. 5 (data from Philippe, p. 133) | sum of squares, first factor = 0.270; sum of squares, second factor = 11.603; sum of squares, A × B = 3.853; F, A × B = 9.838; p, A × B = 0.014; sum of squares, error = 3.133 | sum of squares, first factor = 0.2700; sum of squares, second factor = 11.60; sum of squares, A × B = 3.853; F, A × B = 9.838; p, A × B = 0.0139; sum of squares, error = 3.133 |

#### RankLab

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Kruskal-Wallis test, four samples | HP-55 p. 123 | H = 2.29 | H = 2.123 |
| The same test from HP's printed ranks | HP-55 p. 123; HP-65 no. 2 p. 77; HP-67/97 Test p. 19; HP-41 Test pp. 23–24 | H = 2.29 | H = 2.289 |
| Kruskal-Wallis test with tied values | HP-75 Test pp. 32–34 (data from Conover, p. 258) | H = 25.46437 | H, corrected for ties = 25.629 |
| Kruskal-Wallis test, three samples | HP-41 Applied p. 58 | H = 7.90; p = .019 | H = 7.896; p = 0.0193 |
| Mann-Whitney test, 9 and 10 values | HP-55 p. 125; HP-65 no. 1 p. 77 | U = 66.00; z = 1.71 | U = 66; z, with the continuity correction = 1.674 |
| Mann-Whitney test, two training methods | HP-75 Test pp. 42–43 | U = 1.5; z = 2.08207 | U = 1.5; z, with both corrections = 1.968 |
| Mann-Whitney test, small samples | HP-41 Applied p. 56 (data from Siegel, p. 120) | U = 9 | U = 9 |
| Mann-Whitney test, 16 and 23 values | HP-41 Applied p. 56 (data from Siegel, p. 122) | U = 64; z = 3.43; p, two-sided = .000927 | U = 64; z, with both corrections = 3.437; its p, two-sided = 0.0006 |
| Wilcoxon signed-rank test, 8 pairs | HP-41 Applied p. 57 (data from Siegel, p. 79) | T = 4 | T = 4 |
| Wilcoxon signed-rank test, 26 pairs | HP-41 Applied p. 57 (data from Siegel, p. 82) | T = 53; z = 3.11; p, two-sided = .00230 | T = 53; z, with both corrections = 3.116; its p, two-sided = 0.0018 |
| Friedman test, 18 blocks | HP-41 Applied p. 59 (data from Siegel, p. 171) | chi-square = 8.58; p = .014 | Q, corrected for ties = 8.704; its p = 0.0129 |
| Kendall's coefficient of concordance, three judges | HP-75 Test pp. 8–9 (data from Siegel, p. 230) | W = .1619; chi-square = 2.4286 | W = 0.162; chi-square = 2.429 |
| Spearman's rank correlation, 15 students | HP-55 p. 115; HP-65 no. 1 p. 75; HP-67/97 pp. 18-04 to 18-05; HP-41 pp. 63–64 | rs = .76 | rs = 0.7607 |

#### TTestLab and TTestLabG

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Paired t test, five pairs | HP-55 p. 89; HP-65 no. 1 p. 65; HP-67/97 p. 15-04; HP-33E p. 39; HP-34C p. 49; HP-41 p. 53; HP-75 pp. 24–25; HP-28C pp. 62–63; HP-28S pp. 61–62 | t = 7.16; p, two-sided = .00201 | t = 7.155; p, two-sided = 0.002 |
| t test for two means | HP-55 p. 92; HP-65 no. 1 p. 67; HP-67/97 p. 15-05; HP-34C p. 50; HP-41 p. 53; HP-75 p. 31; HP-28C p. 66 | t = 1.73 | t = 1.732 |
| Behrens-Fisher statistic: two means, unequal spreads | HP-55 p. 109; HP-65 no. 2 p. 74; HP-67/97 Test p. 14 | d = 1.73 | d = 1.734 |
| One-sample t test, 16 values against 2 | HP-55 p. 95; HP-65 no. 2 p. 67; HP-67/97 Test p. 2; HP-33E p. 45 | mean = 1.86; s = .82; t = .6919 | mean = 1.859; s = 0.8166; t = 0.692 |
| One-sample t test, five IQ scores against 100 | HP-75 Test p. 2 | t = 3.5781 | t = 3.578 |

#### ScatterLab

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Straight line, seven points | HP-55 p. 39; HP-65 no. 1 p. 51 | intercept = 121.04; slope, sign left off = 1.03; standard error of estimate = 6.34; standard error of slope = .14 | intercept = 121.0; slope, sign left off = 1.035; standard error of estimate = 6.340; standard error of slope = 0.1399 |
| Straight line, reading score from mathematics score | HP-75 pp. 55–56 | intercept = 48.7638; slope = .4429; r = .6477; F = 3.6134 | intercept = 48.76; slope = 0.4429; r = 0.648; t, whose square is F = 1.901 |

#### RegressLab

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Cubic curve, five points | HP-41 p. 47; HP-28C p. 57; HP-28S p. 56 | coefficient 0 = 47.94; coefficient 1 = −9.76; coefficient 2 = −41.07; coefficient 3 = 20.83; R squared = .87 | coefficient 0 = 47.9428571; coefficient 1 = −9.76190476; coefficient 2 = −41.0714286; coefficient 3 = 20.8333333; R squared = 0.8685 |
| Parabola, seven points | HP-41 p. 49 | coefficient 0 = −4.00; coefficient 1 = 6.64; coefficient 2 = 1.64; R squared = .98 | coefficient 0 = −4; coefficient 1 = 6.64285714; coefficient 2 = 1.64285714; R squared = 0.9828 |
| Regression on three variables | HP-41 p. 41; HP-28C pp. 51–52; HP-28S pp. 50–51 | coefficient 0 = 103.4473; coefficient 1 = −1.2841; coefficient 2 = −1.0369; coefficient 3 = −1.3395; R squared = .9989 | coefficient 0 = 103.447317; coefficient 1 = −1.2840965; coefficient 2 = −1.03692762; coefficient 3 = −1.33948794; R squared = 0.9989 |
| Regression on two variables | HP-41 p. 43; HP-65 no. 1 p. 61; HP-67/97 p. 13-04 | coefficient 0 = −.10; coefficient 1 = .79; coefficient 2 = 1.63 | coefficient 0 = −0.0970721059; coefficient 1 = 0.791438754; coefficient 2 = 1.62685325 |

#### ChiTable

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Fisher's exact test, 7 10 / 8 5 | HP-65 no. 2 pp. 92–94; HP-67/97 Test p. 39; HP-41 Test pp. 47–48 | p, one side = .23 | p, two-sided = 0.4621 |
| 2 × 2 table with Yates' correction, 9 21 / 17 13 | HP-55 p. 105 | chi-square = 3.33 | chi-square = 3.326 |
| 2 × 3 table | HP-41 p. 60; HP-65 no. 1 p. 71 | chi-square = .02; contingency coefficient = .03 | chi-square = 0.022; contingency coefficient = 0.028 |
| Differences among three proportions | HP-65 no. 2 p. 71 | chi-square = 6.47 | chi-square = 6.473 |
| 2 × 2 table, a television poll | HP-67/97 pp. 17-04 to 17-05 | chi-square = 13.33 | chi-square = 13.333 |
| Fisher's exact test, 1 6 / 4 1 | HP-41 Applied p. 68 (data from Siegel, p. 98) | p, two-sided = .0909 | p, two-sided, by the other rule = 0.0720 |
| 2 × 2 table with Yates' correction, 90 10 / 97 3 | HP-41 Applied p. 69 (data from Philippe, p. 47) | chi-square = 2.96; p = .085 | chi-square = 2.962; p = 0.0853 |

#### AgreeLab

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Intraclass correlation, eight pairs | HP-65 no. 2 pp. 89–90; HP-67/97 Test pp. 33–34; HP-41 Test p. 41; HP-75 Test pp. 22–24 | r = .697446 | r = 0.697 |

#### BiNorm3D

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Bivariate normal density at its center, ρ = 0.7 | HP-55 p. 59; HP-65 no. 1 p. 37 | f, spreads 1.5 and 0.5 = .30 | f, spreads 1 and 1 = 0.223 |

#### DescribeLab

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Mean and spread of grouped data, n = 23 | HP-75 p. 2 | mean = 3.52173; s = 1.80578; variance = 3.26086 | mean = 3.522; s = 1.806; variance = 3.261 |
| Mean and spread of grouped data, n = 15 | HP-41 p. 17 | mean = 3.13; second moment = 1.98 | mean = 3.133; s², dividing by n − 1 = 2.1238 |
| Standard deviation of 11 scores | HP-55 p. 43 | s = 10.54 | s = 10.54 |
| Mean and spread of eight values | HP-75 Test pp. 79–80 | mean = 17.625; s = 7.51561 | mean = 17.63; s, dividing by n − 1 = 8.035 |

#### StatDist

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Normal curve above 1.18 | HP-75 p. 18; HP-41 pp. 66–68 | area = .119; height = .20 | area = 0.119000; height = 0.1989 |
| Normal curve above −2.28 | HP-41 pp. 66–68 | area = .99 | area = 0.988696 |
| F with 7 and 6 degrees of freedom, above 4.21 | HP-55 p. 54; HP-65 no. 1 p. 35 | area = .05 | area = 0.049913 |
| The same F on the HP-75 | HP-75 pp. 18–19 | area = .051 | area = 0.049913 |
| F with 4 and 20 degrees of freedom, above 2.25 | HP-55 p. 54; HP-65 no. 1 p. 35; HP-34C p. 43 | area = .10 | area = 0.099878 |
| F with 3 and 5 degrees of freedom, above 0.907 | HP-65 no. 2 p. 18 | area = .50 | area = 0.500058 |
| F with 1 and 15 degrees of freedom, above 3.07 | HP-65 no. 2 p. 18 | area = .10 | area = 0.100161 |
| t with 11 degrees of freedom, 2.201 | HP-55 p. 57; HP-65 no. 1 p. 33 | area between −2.201 and 2.201 = .95 | area above 2.201 = 0.024999 |
| The same t on the HP-75 | HP-75 pp. 18–19 | area beyond ±2.201 = .048 | area above 2.201 = 0.024999 |
| t with 30 degrees of freedom, 2.75 | HP-55 p. 57; HP-65 no. 1 p. 33 | area between −2.75 and 2.75 = .99 | area above 2.75 = 0.005000 |
| Chi-square with 20 degrees of freedom, above 31.41 | HP-75 p. 18 | area = .05 | area = 0.050005 |
| Chi-square with 20 degrees of freedom, up to 9.591 | HP-55 pp. 49 and 51; HP-65 no. 1 p. 31 | area = .03; height = .02 | area = 0.025003; height = 0.0153 |
| Chi-square with 20 degrees of freedom, up to 15 | HP-41 p. 72; HP-67/97 p. 10-03 | area = .22; height = .06 | area = 0.223592; height = 0.0572 |
| Binomial, n = 6, p = 0.49 | HP-55 p. 65; HP-65 no. 1 p. 43 | exactly 4 = .22; at most 4 = .90 | exactly 4 = 0.224914; at most 4 = 0.899721 |
| Poisson, mean 3.2 | HP-55 p. 67; HP-65 no. 1 p. 48 | exactly 7 = .03; at most 7 = .98 | exactly 7 = 0.027789; at most 7 = 0.983170 |
| Negative binomial, r = 4, p = 0.9 | HP-55 p. 69; HP-65 no. 1 p. 45 | exactly 1 = .26; at most 1 = .92; mean = .44 | exactly 1 = 0.262440; at most 1 = 0.918540; mean = 0.4444 |
| Hypergeometric, 6 drawn from 20, of which 8 count | HP-55 p. 72; HP-65 no. 1 p. 47 | exactly 3 = .32; at most 3 = .86; mean = 2.40; variance = 1.06 | exactly 3 = 0.317853; at most 3 = 0.862745; mean = 2.4; standard deviation = 1.0301 |
| Lognormal, μ = 1, σ = 1 | HP-55 p. 61; HP-65 no. 1 p. 39 | mean = 4.48; variance = 34.51; height at 1 = .24 | mean = 4.4817; standard deviation = 5.8747; height at 1 = 0.2420 |

#### FitCheck

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Goodness of fit, six cells | HP-55 pp. 101–102; HP-65 no. 1 p. 68; HP-67/97 p. 16-02; HP-33E p. 36; HP-34C p. 54; HP-41 p. 56 | chi-square = 4.84 | chi-square = 4.84 |
| Goodness of fit, a die thrown 120 times | HP-65 no. 1 p. 69; HP-67/97 p. 16-03; HP-34C p. 54; HP-41 p. 57 | chi-square = 5.00 | chi-square = 5.00 |
| Goodness of fit, boys in 2,000 families of four children | HP-41 Applied p. 68 | G = 1.685; p = .794 | χ² = 1.684; its p = 0.7936 |
| Mean, skewness, and kurtosis, nine values | HP-55 p. 36; HP-41 p. 16 | mean = 4.21; skewness = .24; kurtosis = 2.84 | mean = 4.211; skewness = 0.236; excess kurtosis = −0.158 |

#### BayesTree

| Example | HP printed it in | HP’s answer | The program shows |
|---|---|---|---|
| Bayes' formula: .95 and .005 against .05 and .995 | HP-55 pp. 10–11 | P(first cause, given the event) = .09 | PPV, for the second cause = 0.913 |

### Where the method is different

Neither side is wrong in these cases. A reader who compares the two answers should know why they differ.

- **Tied values.** When two values are the same, they share a rank, and the usual formulas for the Kruskal-Wallis, Mann-Whitney, Wilcoxon, and Friedman tests then need a small correction. RankLab makes it. The HP programs did not.
- **The continuity correction.** The Mann-Whitney U and the Wilcoxon T move in steps, but the normal curve is smooth. RankLab moves the statistic half a step toward the middle before it uses the normal curve. HP did not.
- **Two-way analysis of variance with unequal cells.** The HP-75 program used the cell means as if every cell had the same count (the unweighted means method). AnovaLab uses regression (Type III sums of squares); its page has "Type III SS" in the heading.
- **Fisher's exact test, two-sided.** HP doubled the one-sided probability. ChiTable adds the probability of every table that is no more likely than the one observed. This is also what SciPy and R do.
- **Dividing by n or by n − 1.** Two HP examples divide the sum of squares by n. DescribeLab divides by n − 1.
- **Kurtosis.** HP's number is 3 for a normal curve. FitCheck shows the excess kurtosis, which is 3 less, so it is 0 for a normal curve.
- **Goodness of fit for the 2,000 families.** HP used the statistic G (the likelihood ratio). FitCheck uses Pearson's χ². The two are nearly equal here, 1.685 and 1.684.

### HP's own mistakes

Each of these was checked on a picture of the printed page.

- **The Kruskal-Wallis example** (HP-55, p. 123). HP gave the values 1.79 and 1.83 the ranks 11 and 12. Their right ranks are 18 and 19, and seven other values have ranks that are two too high. HP's H is 2.29, and the right H is 2.12. Given HP's printed ranks instead of the values, RankLab shows HP's 2.29. The conclusion of the test does not change: p is 0.51 with HP's H and 0.55 with the right one. Three later HP books print the same ranks without the values, so a reader of those books could not see the mistake.
- **Kendall's coefficient of concordance** (HP-41 Test, pp. 73–74). HP cut a table of ten rows to four, to save the reader some typing, but kept ranks that run up to 9. The page shows W = 10.00, and W cannot be more than 1. The full table is in the HP-55 book, p. 120, where W = .69 is right.
- **Fisher's exact test** (HP-75 Test, p. 51). For the table 7 10 / 8 5 the page shows an exact probability of .01467. The right value is .1614, which three other HP books give correctly, as 0.16. The next number on the page, .05705, is right, and the four after it are wrong.
- **A probability in an analysis of variance** (HP-41 Applied, p. 4). For F = 0.29 with 1 and 4 degrees of freedom the page shows P = 0.39. The right value is 0.62.
- **Two probabilities from the normal curve** (HP-41 Applied, pp. 56 and 57). The page shows .000927 and .00230 where the exact values are .000612 and .00186. HP's digits are exactly those of a short formula for the normal curve that can be wrong by as much as 0.00025.
- **Digits cut off or rounded early.** The HP-75 shows 3.52173 for a mean of 3.521739, and does the same with s and the variance. The HP-28C book gives the probability .00201, which belongs to t rounded to 7.16; for t = 7.1554 it is .00202.
- **Two probabilities on the HP-75** (HP-75, pp. 18–19), .051 and .048, are both .050 when worked out exactly. HP's book says that its program uses approximations.

### Examples that do not fit our programs

- The 3 × 4 table under [Larger tables and goodness of fit](#larger-tables-and-goodness-of-fit): the largest table that ChiTable takes is 2 × 3 or 3 × 2.
- Kendall's coefficient for ten objects: RankLab takes up to nine lists.
- Bartlett's test from a list of variances: AnovaLab needs the data themselves.
- The correlation matrix in the HP-75 book: none of the thirteen programs makes one.

### The books

All of these are © Hewlett-Packard Company. The part number and the revision are as printed on the scans.

| Short name | Book | HP part number | Year |
|---|---|---|---|
| HP-55 | *HP-55 Statistics Programs* | 00055-90004, Rev. C 5/75 | 1974 |
| HP-65 no. 1 | *HP-65 Stat Pac 1* | 00065-90212, Rev. B 1/75 | 1974 |
| HP-65 no. 2 | *HP-65 Stat Pac 2* | 00065-67053 (on the back cover of the scan) | 1975 |
| HP-67/97 | *HP-67/HP-97 Stat Pac I* | 00097-90021, Revised 8-77 | 1976 |
| HP-67/97 Test | *HP-67/HP-97 Users' Library Solutions: Test Statistics* | 00097-90183, Revision B 12-77 | 1977 |
| HP-33E | *HP-33E Statistics Applications* | 00033-90031 | 1978 |
| HP-34C | *HP-34C Statistics Applications* | 00034-90033, Rev. D 3/82 | 1979 |
| HP-41 | *HP-41 Stat Pac* | 00041-90030, Rev. E 8/84 | 1984 (this printing) |
| HP-41 Test | *HP-41 Users' Library Solutions: Test Statistics* | 00041-90082, Rev. B 7/82 | 1982 (this printing) |
| HP-41 Applied | *HP-41C Users' Library Solutions: Applied Statistics II* | 00041-90292 | none printed |
| HP-75 | *HP-75 Users' Library Solutions: Statistics* | 00075-90067 | 1982 (from its program listings) |
| HP-75 Test | *HP-75 Users' Library Solutions: Test Statistics* | 00075-90076 | 1982 (from its program listings) |
| HP-28C | *Step-by-Step Examples for Your HP-28C: Probability and Statistics* | 00028-90043, printed 8/87 | 1987 |
| HP-28S | *Step-by-Step Solutions: Probability and Statistics* (HP-28S and HP-28C) | 00028-90104, Edition 2 | 1988 |

George and Richard Rankin wrote the programs in the two HP-75 books.

HP took some of its data from textbooks, and named them:

- S. Siegel, *Nonparametric Statistics for the Behavioral Sciences* (McGraw-Hill, 1956): the data marked "Siegel" in the table.
- W. J. Conover, *Practical Nonparametric Statistics* (Wiley, 1971): the Kruskal-Wallis example with tied values.
- Philippe: the two examples of a two-way analysis of variance, and the table 90 10 / 97 3. The HP-41 book gives only this name and the page numbers. We have not found the title.

---

## Credit and terms

The idea of checking against HP's historical programs, the source material, and the hardware testing are Roger Metcalf's. Claude did the transcription, the recomputation, and this page. The worked examples are Hewlett-Packard's, from the books named on this page, and the authors whose data HP used are named under [The books](#the-books). The scans for the December 2026 part are in the collection of files that Eric Rechlin prepared for the 2026 conference of HP calculator users (HHC 2026). The normal approximations are from Abramowitz & Stegun, *Handbook of Mathematical Functions* (National Bureau of Standards; the HP-41 manual cites the 1970 printing).

**Free for educational and personal use.** Share it, teach with it, quote it with attribution. Not for sale or commercial redistribution. Provided as is, with no warranty.
