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
| Wilcoxon signed-rank | RankLab | z | Z | -2.232275 | -2.125976 | NO | RankLab corrects z by 0.5 toward the mean (SciPy: p 0.033505 with the correction, 0.025597 without) |
| Wilcoxon signed-rank | RankLab | p, two-tailed, from z | Asymp. Sig. (2-tailed) | 0.026 | 0.034 | NO |  |
| sign test | RankLab | p, two-sided, exact | Exact Sig. (2-tailed) | 0.031 | 0.031 | yes | RankLab: the exact binomial p, 0.03125; its own value, rkSt = 0.0 |
| paired t | TTestLab | t | t | -12.473501 | -12.473501 | yes |  |
| paired t | TTestLab | p, two-tailed | Sig. (2-tailed) | 0.000 | 0.000 | yes |  |
| Friedman | RankLab | chi-square, corrected for ties | Chi-Square | 9.478261 | 9.478261 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Tukey HSD, groups 1 and 2 | Sig. | 0.048 | 0.048 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Tukey HSD, groups 1 and 3 | Sig. | 0.000 | 0.000 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Tukey HSD, groups 2 and 3 | Sig. | 0.073 | 0.073 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Bonferroni, groups 1 and 2 | Sig. | 0.058 | 0.058 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Bonferroni, groups 1 and 3 | Sig. | 0.000 | 0.000 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Bonferroni, groups 2 and 3 | Sig. | 0.091 | 0.091 | yes |  |
| normality | FitCheck | Shapiro-Wilk W | Shapiro-Wilk, Statistic | 0.981242 | 0.981242 | yes |  |
| descriptives | FitCheck | skewness | Skewness | 0.067190 | 0.061456 | NO | FitCheck's g1 is the moment form; SPSS's and PSPP's G1 = g1 sqrt(n(n - 1))/(n - 2) = 0.067190 |
| descriptives | FitCheck | kurtosis | Kurtosis | -0.567104 | -0.737167 | NO | FitCheck's g2 is the moment form; SPSS's and PSPP's G2 = -0.567104 |
| descriptives | FitCheck | SE of skewness | Skewness, Std. Error | 0.536278 | 0.490511 | NO | FitCheck: sqrt(6(n - 2)/((n + 1)(n + 3))), D'Agostino's; SPSS's and PSPP's: sqrt(6n(n - 1)/((n - 2)(n + 1)(n + 3))) = 0.536278 |
| Cohen's kappa | AgreeLab | kappa | Kappa, Value | 0.576707 | 0.576707 | yes |  |
| Cohen's kappa | AgreeLab | its asymptotic SE | Asymp. Std. Error | 0.087596 | 0.087487 | NO | AgreeLab: Fleiss, Cohen and Everitt (1969), p_ij (p.i + pj.)^2 off the diagonal, 0.087487; PSPP's value is that formula with the two margins exchanged, p_ij (pi. + p.j)^2, 0.087596 |
| Cohen's kappa | AgreeLab | z under H0 | Approx. T | 6.317867 | 6.317867 | yes |  |
| Cronbach's alpha | AgreeLab | alpha, as ICC(3,k) | Cronbach's Alpha | 0.909316 | 0.909316 | yes | AgreeLab's ICCs: [0.165742, 0.289764, 0.714841, 0.442797, 0.620051, 0.909316] |
| 2 x 2 risks | ChiTable | odds ratio | Odds Ratio, Value | 5.142857 | 5.142857 | yes |  |
| 2 x 2 risks | ChiTable | its 95% CI, lower | Lower | 1.299026 | 1.299059 | NO | both Woolf's interval: ChiTable takes z = 1.959964 (1.299059); PSPP's value is z = 1.96 exactly (1.299026) |
| 2 x 2 risks | ChiTable | its 95% CI, upper | Upper | 20.360627 | 20.360112 | NO |  |
| 2 x 2 risks | ChiTable | relative risk (row 1 over row 2) | For cohort c = 1, Value | 2.218487 | 2.218487 | yes |  |
| 2 x 2 risks | ChiTable | its 95% CI, lower | Lower | 1.119042 | 1.119056 | NO |  |
| 2 x 2 risks | ChiTable | its 95% CI, upper | Upper | 4.398125 | 4.398070 | NO |  |

57 numbers compared, 44 the same at PSPP's printed decimals
PSPP's 75th percentile of the 18 scores: EXAMINE (Weighted Average) 21.000000, EXAMINE (Tukey's Hinges) 21.000000, FREQUENCIES 20.750000
PSPP 2.0 and NONPAR CORR (Spearman, Kendall): not implemented
PSPP 2.0 EXAMINE /PLOT=NPPLOT gives: Shapiro-Wilk
