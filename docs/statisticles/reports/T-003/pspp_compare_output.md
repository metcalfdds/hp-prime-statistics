| Procedure | Program | Statistic | PSPP calls it | PSPP | The program | Same at PSPP's decimals | Note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| independent t | TTestLab | t (Equal variances assumed) | t | -2.737319 | -2.737319 | yes |  |
| independent t | TTestLab | df (Equal variances assumed) | df | 10.000000 | 10.000000 | yes |  |
| independent t | TTestLab | p, two-tailed (Equal variances assumed) | Sig. (2-tailed) | 0.021 | 0.021 | yes |  |
| independent t | TTestLab | SE of the difference (Equal variances assumed) | Std. Error Difference | 1.400397 | 1.400397 | yes |  |
| independent t | TTestLab | t (Equal variances not assumed) | t | -2.737319 | -2.737319 | yes |  |
| independent t | TTestLab | df (Equal variances not assumed) | df | 9.976861 | 9.976861 | yes |  |
| independent t | TTestLab | p, two-tailed (Equal variances not assumed) | Sig. (2-tailed) | 0.021 | 0.021 | yes |  |
| independent t | TTestLab | SE of the difference (Equal variances not assumed) | Std. Error Difference | 1.400397 | 1.400397 | yes |  |
| independent t | (none) | Levene's F for A and B | Levene's Test, F | 0.056818 | 0.056818 | yes | PSPP takes the deviations from the mean |
| one-way ANOVA | AnovaLab | SS between | Sum of Squares | 161.444444 | 161.444444 | yes |  |
| one-way ANOVA | AnovaLab | SS within | Sum of Squares | 96.333333 | 96.333333 | yes |  |
| one-way ANOVA | AnovaLab | F | F | 12.569204 | 12.569204 | yes |  |
| one-way ANOVA | AnovaLab | p | Sig. | 0.001 | 0.001 | yes |  |
| one-way ANOVA | AnovaLab | Levene's statistic | Levene Statistic | 0.104167 | 0.101351 | NO | AnovaLab: deviations from the median (Brown-Forsythe), 0.101351; from the mean (PSPP): 0.104167 |
| Mann-Whitney | RankLab | U | Mann-Whitney U | 4.000000 | 4.000000 | yes |  |
| Mann-Whitney | RankLab | W (the rank sum of A) | Wilcoxon W | 25.000000 | 25.000000 | yes |  |
| Mann-Whitney | RankLab | z | Z | -2.257637 | -2.177008 | NO | RankLab corrects z by 0.5 toward the mean; PSPP does not (SciPy: -2.177008 with, -2.257637 without) |
| Mann-Whitney | RankLab | p, two-tailed, from z | Asymp. Sig. (2-tailed) | 0.024 | 0.029 | NO |  |
| Kruskal-Wallis | RankLab | H, corrected for ties | Chi-Square | 10.994629 | 10.994629 | yes |  |
| chi-square, 2 x 2 | ChiTable | Pearson chi-square | Pearson Chi-Square | 5.769596 | 5.769596 | yes |  |
| chi-square, 2 x 2 | ChiTable | its p | Asymptotic Sig. (2-tailed) | 0.016 | 0.016 | yes |  |
| chi-square, 2 x 2 | ChiTable | likelihood ratio G2 | Likelihood Ratio | 5.921101 | 5.921101 | yes |  |
| chi-square, 2 x 2 | ChiTable | Yates's chi-square | Continuity Correction | 4.322120 | 4.322120 | yes |  |
| chi-square, 2 x 2 | ChiTable | Fisher's exact p, two-sided | Fisher's Exact Test, Exact Sig. (2-tailed) | 0.025 | 0.025 | yes |  |
| chi-square, 2 x 2 | ChiTable | phi | Phi | 0.384628 | 0.384628 | yes |  |
| chi-square, 2 x 2 | ChiTable | Cramer's V | Cramer's V | 0.384628 | 0.384628 | yes |  |
| chi-square, 2 x 2 | ChiTable | contingency coefficient | Contingency Coefficient | 0.358989 | 0.358989 | yes |  |
| linear regression | RegressLab | residual SS | Sum of Squares, Residual | 5671.206340 | 5671.206340 | yes |  |
| linear regression | RegressLab | R squared | R Square | 0.926369 | 0.926369 | yes |  |
| linear regression | RegressLab | SE of the constant | Std. Error, (Constant) | 24.312391 | 24.312391 | yes |  |
| linear regression | RegressLab | SE of the slope | Std. Error, h | 0.042028 | 0.042028 | yes |  |

31 numbers compared, 28 the same at PSPP's printed decimals
PSPP's 75th percentile of the 18 scores: EXAMINE (Weighted Average) 21.000000, EXAMINE (Tukey's Hinges) 21.000000, FREQUENCIES 20.750000
PSPP 2.0 and NONPAR CORR (Spearman, Kendall): not implemented
PSPP 2.0 EXAMINE /PLOT=NPPLOT gives: Shapiro-Wilk
