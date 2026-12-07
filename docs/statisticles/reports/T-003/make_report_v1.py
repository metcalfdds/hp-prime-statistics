#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_report_v1.py -- writes the table of programs for T-003's report from inventory.json (inventory_v1.py).

    python3 make_report_v1.py INVENTORY_JSON  > table.md
"""
import json, sys

R = json.load(open(sys.argv[1], encoding='utf-8'))

DESC = {
    'AgreeLab': "Agreement between raters: Cohen's and Fleiss's kappa (and weighted kappa), ICCs, Cronbach's alpha, Bland-Altman",
    'AnovaLab': 'One-way ANOVA with its checks, Welch, post hoc tests (Tukey, Bonferroni, Scheffe, Dunnett) and power',
    'BayesLab': 'A prior, the data and the posterior, for a proportion and for a mean',
    'BayesTree': "Bayes's rule as a tree: base rate, sensitivity, specificity, PPV and NPV",
    'BiNorm3D': 'The bivariate normal as a surface, its ellipses and the circular error probable',
    'BurrLab': 'Fitting a Burr XII and other curves to long-tailed data (the time to identify remains)',
    'CICatcher': 'Many confidence intervals drawn at once, and how many catch the true value',
    'CentralLimit': 'The central limit theorem (an app): sample means from any population',
    'ChiTable': "Chi-square for a two-way table, with Yates, the likelihood ratio, Fisher's exact test, risks and odds",
    'DNAMixLR': 'Likelihood ratios for a two-person DNA mixture',
    'DataLoad': 'Puts data from the Data Loader web page into the Statistics app',
    'DescribeLab': 'Grouped data: a frequency table and its statistics, beside those of the raw values',
    'EpiStats': 'Epidemiology: 2 x 2 tables, risks, odds, McNemar, Mantel-Haenszel, kappa, sample sizes',
    'ErrorRate': 'Error rates of a forensic method from a black-box study, with their uncertainty',
    'ExhibitLab': 'How many seized items to test: the hypergeometric sampling plan for drug exhibits',
    'FitCheck': 'Does a model fit the data: normality tests, Q-Q plots and a lineup, Dixon, Poisson and binomial fits',
    'GaltonBoard': 'The Galton board: falling balls build the binomial and the normal curve',
    'Norm3': 'Three normal curves at once, and the areas between them',
    'NormExplorer': 'Normal probabilities and their inverses, with bounds a finger drags',
    'OCLab': 'Operating characteristic and power curves',
    'PowerViz': 'Power and sample size for t- and z-tests, drawn as two curves',
    'RankLab': 'Rank tests: sign, Wilcoxon, Mann-Whitney, Kruskal-Wallis, Friedman, Spearman, Kendall, Page, runs',
    'RegressLab': 'Multiple regression, with its intervals, residuals and leverage',
    'ResampLab': 'The bootstrap, permutation tests and the jackknife',
    'RiskLab': 'Risk assessment instruments: ROC curves and the AUC (COMPAS, Rossi)',
    'SampDist': 'Sampling distributions of a mean or a proportion',
    'SampleLab': 'Random samples, random assignment and synthetic data',
    'ScatterLab': "A scatter plot, Pearson's r and its line, with residuals and Anscombe's sets",
    'StatDist': '27 probability distributions, their curves and their probabilities',
    'StudRange': "The studentized range (Tukey's q): its curve, probabilities and table",
    'SurvLab': 'Survival: Kaplan-Meier curves, the log-rank test and hazards',
    'TDist3D': 'The t family as a surface that turns',
    'TTestLabG': 'The t-test in five steps, general version',
    'TTestLab': 'The t-test and z-test in five steps, beside the printed t-table',
    'TestChooser': 'A flowchart that a finger taps: which test fits the question',
    'TrendTest': 'A trend in proportions: the Cochran-Armitage test',
    'BenfordLab': "Benford's law for the first digits of amounts (fraud in accounts)",
    'CheckLab': 'Works out again a p-value or a table value that a paper printed',
    'CoinLab': 'A game: real or made-up coin flips, by the longest run and the switches',
    'ConfoundLab': 'A third variable behind a correlation, and what controlling for it does',
    'CorrLab': 'A game: guess the correlation of a scatter plot',
    'DesignChooser': 'From a research question to a research design',
    'DiceLab': 'A game: is the die fair or loaded? Chi-square, false accusations and misses',
    'FDAES': "Roger's Forensic Dental Age Estimation System",
    'FinanceLab': 'Beyond the Iconic 12C: time value of money and nine pages from the 12C, 17BII, 19BII and 10bII+',
    'FishLab': 'A game: capture and recapture with two nets',
    'GlassLab': 'Glass evidence: the match intervals of the ASTM standards, element by element',
    'GraphLab': 'Misleading graphs: a cut axis and the lie factor',
    'HotSpotLab': 'Crime hot spots, and how much random points cluster by chance',
    'IDLab': 'Positive identification: the likelihood ratios of five pieces of evidence (Steadman, Adams and Konigsberg)',
    'LRLab': 'What a likelihood ratio is: two curves and the ratio of their heights',
    'LineupLab': 'Eyewitness identification: the ROC curves of two kinds of lineup',
    'MeasureLab': 'Reliability and validity, as shots at a target',
    'MetaLab': 'Meta-analysis: a forest plot, fixed and random effects',
    'MontyLab': 'A game: the Monty Hall problem, with 3 to 10 doors',
    'NetLab': 'Bayesian networks for evidence: boxes, arrows and the chance of each state',
    'NetworkLab': 'A social network: who has the most ties, and who connects two groups',
    'ProfileLab': 'How rare a DNA profile is: the product rule and theta, locus by locus',
    'RRLab': 'Randomized response: asking a sensitive question honestly',
    'RTMLab': 'Regression to the mean in crime counts',
    'RateLab': 'Counts and rates: populations of different sizes',
    'SeriesLab': 'An interrupted time series: a trend and a jump',
    'TankLab': 'A game: the German tank problem',
    'TippettLab': 'Tippett plots: how well likelihood ratios separate same and different sources',
    'FieldLab': 'Showcase, physics: the electric field of charges a finger drags',
    'MandelLab': 'Showcase, mathematics: the Mandelbrot set (MicroPython)',
    'TrussLab': 'Showcase, engineering: forces in a bridge truss as a load moves',
    'Sudoku': 'The bonus: a Sudoku solver',
}
CABLE = {  # prime-loader/usb/README.md, "What ran afterwards": the program was started from the Program Catalog after a cable load
    'ChiTable': 'G2', 'DataLoad': 'G2', 'NormExplorer': 'G2', 'ScatterLab': 'G2', 'TestChooser': 'G2',
    'EpiStats': 'G1', 'ErrorRate': 'G1', 'TrendTest': 'G1', 'AgreeLab': 'G1', 'BurrLab': 'G1', 'SurvLab': 'G1', 'TTestLab': 'G1'}
NEW5 = {'OCLab', 'BayesLab', 'RegressLab', 'SampleLab', 'DescribeLab'}
GROUP = {'Statisticle': 'one of the 36', 'candidate': 'candidate', 'showcase': 'showcase', 'bonus': 'bonus'}


def hw(r):
    if r['kind'] == 'Statisticle' and r['name'] not in NEW5:
        s = 'an earlier version: cursory checks'
        if r['name'] in CABLE:
            s += '; started on the %s after a cable load, 18 Nov' % CABLE[r['name']]
        return s
    return 'none recorded'


def short_verify(r):
    if not r['verify']: return 'none of its own'
    v = r['verify'].split('/')[-1][len('verify_'):-3]
    res = r['verify_result'].split('(')[0].strip()
    return '%s: %s' % (v.replace(r['name'] + '_', ''), res)


print('| Program | Group | What it does | Lines | Its newest own verify script | Monkey test | G1 or G2 |')
print('| --- | --- | --- | ---: | --- | --- | --- |')
for r in R:
    print('| %s | %s | %s | %s | %s | %s | %s |' % (
        r['label'], GROUP[r['kind']], DESC.get(r['name'], ''), '{:,}'.format(r['lines']), short_verify(r),
        (r['monkey'] or 'none (an app)').replace(' (', ', ').replace(')', ''), hw(r)))
missing = [r['name'] for r in R if r['name'] not in DESC]
if missing: sys.exit('no description for %s' % missing)
