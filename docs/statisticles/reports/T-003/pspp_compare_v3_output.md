| Procedure | Program | Statistic | PSPP calls it | PSPP | The program | Decimals | Same | Kind of value | Note |
| --- | --- | --- | --- | --- | --- | ---: | --- | --- | --- |
| independent t | TTestLab | t (Equal variances assumed) | t | -2.737319 | -2.737319 | 6 | yes | read |  |
| independent t | TTestLab | df (Equal variances assumed) | df | 10.000000 | 10.000000 | 6 | yes | read |  |
| independent t | TTestLab | p, two-tailed (Equal variances assumed) | Sig. (2-tailed) | 0.021 | 0.021 | 3 | yes | read |  |
| independent t | TTestLab | SE of the difference (Equal variances assumed) | Std. Error Difference | 1.400397 | 1.400397 | 6 | yes | read |  |
| independent t | TTestLab | t (Equal variances not assumed) | t | -2.737319 | -2.737319 | 6 | yes | read |  |
| independent t | TTestLab | df (Equal variances not assumed) | df | 9.976861 | 9.976861 | 6 | yes | read |  |
| independent t | TTestLab | p, two-tailed (Equal variances not assumed) | Sig. (2-tailed) | 0.021 | 0.021 | 3 | yes | read |  |
| independent t | TTestLab | SE of the difference (Equal variances not assumed) | Std. Error Difference | 1.400397 | 1.400397 | 6 | yes | read |  |
| independent t | SciPy (no program) | Levene's F for A and B | Levene's Test, F | 0.056818 | 0.056818 | 6 | yes | reference | a reference: SciPy measuring from the mean gives PSPP's value; TTestLab, which works from typed means and SDs, has no Levene test |
| one-way ANOVA | AnovaLab | SS between | Sum of Squares | 161.444444 | 161.444444 | 6 | yes | read |  |
| one-way ANOVA | AnovaLab | SS within | Sum of Squares | 96.333333 | 96.333333 | 6 | yes | read |  |
| one-way ANOVA | AnovaLab | F | F | 12.569204 | 12.569204 | 6 | yes | read |  |
| one-way ANOVA | AnovaLab | p | Sig. | 0.001 | 0.001 | 3 | yes | read |  |
| one-way ANOVA | AnovaLab | Levene's statistic | Levene Statistic | 0.104167 | 0.101351 | 6 | NO: a different method | read | AnovaLab: deviations from the median (Brown-Forsythe), 0.101351; from the mean (PSPP): 0.104167 |
| Mann-Whitney | RankLab | U | Mann-Whitney U | 4.000000 | 4.000000 | 6 | yes | read |  |
| Mann-Whitney | RankLab | W (the rank sum of A) | Wilcoxon W | 25.000000 | 25.000000 | 6 | yes | read |  |
| Mann-Whitney | RankLab | z | Z | -2.257637 | -2.177008 | 6 | NO: a different method | read | RankLab moves U 0.5 toward its expected value before standardizing (a continuity correction); PSPP does not (SciPy: z -2.177008 with, -2.257637 without) |
| Mann-Whitney | RankLab | p, two-tailed, normal (rkPn) | Asymp. Sig. (2-tailed) | 0.024 | 0.029 | 3 | NO: a different method | read | the data have ties, so RankLab has no exact p here (rkEx = 0) |
| Kruskal-Wallis | RankLab | H, corrected for ties | Chi-Square | 10.994629 | 10.994629 | 6 | yes | read |  |
| chi-square, 2 x 2 | ChiTable | Pearson chi-square | Pearson Chi-Square | 5.769596 | 5.769596 | 6 | yes | read |  |
| chi-square, 2 x 2 | ChiTable | its p | Asymptotic Sig. (2-tailed) | 0.016 | 0.016 | 3 | yes | read |  |
| chi-square, 2 x 2 | ChiTable | likelihood ratio G2 | Likelihood Ratio | 5.921101 | 5.921101 | 6 | yes | read |  |
| chi-square, 2 x 2 | ChiTable | Yates's chi-square | Continuity Correction | 4.322120 | 4.322120 | 6 | yes | read |  |
| chi-square, 2 x 2 | ChiTable | Fisher's exact p, two-sided | Fisher's Exact Test, Exact Sig. (2-tailed) | 0.025 | 0.025 | 3 | yes | read |  |
| chi-square, 2 x 2 | ChiTable | phi | Phi | 0.384628 | 0.384628 | 6 | yes | read |  |
| chi-square, 2 x 2 | ChiTable | Cramer's V | Cramer's V | 0.384628 | 0.384628 | 6 | yes | read |  |
| chi-square, 2 x 2 | ChiTable | contingency coefficient | Contingency Coefficient | 0.358989 | 0.358989 | 6 | yes | read |  |
| linear regression | RegressLab | residual SS | Sum of Squares, Residual | 5671.206340 | 5671.206340 | 6 | yes | read |  |
| linear regression | RegressLab | R squared | R Square | 0.926369 | 0.926369 | 6 | yes | derived | worked out here as 1 - rgSSE/rgSST from the two sums of squares RegressLab keeps |
| linear regression | RegressLab | SE of the constant | Std. Error, (Constant) | 24.312391 | 24.312391 | 6 | yes | read |  |
| linear regression | RegressLab | SE of the slope | Std. Error, h | 0.042028 | 0.042028 | 6 | yes | read |  |
| Wilcoxon signed-rank | RankLab | z | Z | -2.232275 | -2.125976 | 6 | NO: a different method | read | RankLab moves T 0.5 toward its expected value before standardizing (SciPy: p 0.033505 with the correction, 0.025597 without) |
| Wilcoxon signed-rank | RankLab | p, two-tailed, normal (rkPn) | Asymp. Sig. (2-tailed) | 0.026 | 0.034 | 3 | NO: a different method | read | RankLab also has the exact p here (rkEx = 1): 0.031250 |
| sign test | RankLab | p, two-sided, exact (rkPe) | Exact Sig. (2-tailed) | 0.031 | 0.031 | 3 | yes | read | SciPy's exact binomial p: 0.031250 |
| paired t | TTestLab | t | t | -12.473501 | -12.473501 | 6 | yes | read |  |
| paired t | TTestLab | p, two-tailed | Sig. (2-tailed) | 0.000 | 0.000 | 3 | yes | read |  |
| Friedman | RankLab | chi-square, corrected for ties | Chi-Square | 9.478261 | 9.478261 | 6 | yes | read |  |
| one-way ANOVA, post hoc | AnovaLab | Tukey HSD, groups 1 and 2 | Sig. | 0.048 | 0.048 | 3 | yes | derived | AnovaLab's own av_SRCDF, called for each pair as av_TukeyP calls it (av_TukeyP first asks how long to wait) |
| one-way ANOVA, post hoc | AnovaLab | Tukey HSD, groups 1 and 3 | Sig. | 0.000 | 0.000 | 3 | yes | derived | AnovaLab's own av_SRCDF, called for each pair as av_TukeyP calls it (av_TukeyP first asks how long to wait) |
| one-way ANOVA, post hoc | AnovaLab | Tukey HSD, groups 2 and 3 | Sig. | 0.073 | 0.073 | 3 | yes | derived | AnovaLab's own av_SRCDF, called for each pair as av_TukeyP calls it (av_TukeyP first asks how long to wait) |
| one-way ANOVA, post hoc | AnovaLab | Bonferroni, groups 1 and 2 | Sig. | 0.058 | 0.058 | 3 | yes | read |  |
| one-way ANOVA, post hoc | AnovaLab | Bonferroni, groups 1 and 3 | Sig. | 0.000 | 0.000 | 3 | yes | read |  |
| one-way ANOVA, post hoc | AnovaLab | Bonferroni, groups 2 and 3 | Sig. | 0.091 | 0.091 | 3 | yes | read |  |
| normality | FitCheck | Shapiro-Wilk W | Shapiro-Wilk, Statistic | 0.981242 | 0.981242 | 6 | yes | read | read from FitCheck's variable fcW |
| descriptives | FitCheck | skewness | Skewness | 0.067190 | 0.061456 | 6 | NO: a different method | read | FitCheck's g1 is the moment form; PSPP's G1 = g1 sqrt(n(n - 1))/(n - 2) = 0.067190 |
| descriptives | FitCheck | kurtosis | Kurtosis | -0.567104 | -0.737167 | 6 | NO: a different method | read | FitCheck's g2 is the moment form; PSPP's G2 = ((n + 1) g2 + 6)(n - 1)/((n - 2)(n - 3)) = -0.567104 |
| descriptives | FitCheck | SE of skewness | Skewness, Std. Error | 0.536278 | 0.490511 | 6 | NO: a different method | read | FitCheck: sqrt(6(n - 2)/((n + 1)(n + 3))), D'Agostino's; PSPP's: sqrt(6n(n - 1)/((n - 2)(n + 1)(n + 3))) = 0.536278 |
| Cohen's kappa | AgreeLab | kappa | Kappa, Value | 0.576707 | 0.576707 | 6 | yes | read |  |
| Cohen's kappa | AgreeLab | its asymptotic SE | Asymp. Std. Error | 0.087596 | 0.087487 | 6 | NO: a formula that differs | read | AgreeLab: p_ij (p.i + pj.)^2 off the diagonal, as Fleiss, Cohen and Everitt (1969) are cited, 0.087487, which the delta method, worked numerically here, also gives (0.087487); PSPP 2.0's source (crosstabs.c) adds the row total of i to the column total of j, p_ij (pi. + p.j)^2, 0.087596 |
| Cohen's kappa | AgreeLab | z under H0 | Approx. T | 6.317867 | 6.317867 | 6 | yes | read |  |
| Cronbach's alpha | AgreeLab | alpha, as ICC(3,k), agIC(6) | Cronbach's Alpha | 0.909316 | 0.909316 | 6 | yes | read | AgreeLab's six ICCs in its declared order ICC(1,1), ICC(2,1), ICC(3,1), ICC(1,k), ICC(2,k), ICC(3,k): [0.165742, 0.289764, 0.714841, 0.442797, 0.620051, 0.909316] |
| 2 x 2 risks | ChiTable | odds ratio | Odds Ratio, Value | 5.142857 | 5.142857 | 6 | yes | read |  |
| 2 x 2 risks | ChiTable | its 95% CI, lower | Lower | 1.299026 | 1.299059 | 6 | NO: a rounded constant | read | both the log (Woolf) interval: ChiTable takes z = 1.959964 (1.299059); PSPP's value is z = 1.96 exactly (1.299026) |
| 2 x 2 risks | ChiTable | its 95% CI, upper | Upper | 20.360627 | 20.360112 | 6 | NO: a rounded constant | read |  |
| 2 x 2 risks | ChiTable | relative risk (row 1 over row 2) | For cohort c = 1, Value | 2.218487 | 2.218487 | 6 | yes | read |  |
| 2 x 2 risks | ChiTable | its 95% CI, lower | Lower | 1.119042 | 1.119056 | 6 | NO: a rounded constant | read | both the log interval with Katz's SE: ChiTable takes z = 1.959964, PSPP 1.96 |
| 2 x 2 risks | ChiTable | its 95% CI, upper | Upper | 4.398125 | 4.398070 | 6 | NO: a rounded constant | read |  |

56 comparisons with a program (52 read from the program, 4 derived from it), 43 printing alike at the stated decimals; 13 different: 8 a different method, 1 a formula that differs, 4 a rounded constant; and 1 reference row with no program
PSPP's 75th percentile of the 18 scores: EXAMINE (Weighted Average) 21.000000, EXAMINE (Tukey's Hinges) 21.000000, FREQUENCIES 20.750000
PSPP 2.0 and NONPAR CORR (Spearman, Kendall): not implemented
PSPP 2.0 EXAMINE /PLOT=NPPLOT gives: Shapiro-Wilk
