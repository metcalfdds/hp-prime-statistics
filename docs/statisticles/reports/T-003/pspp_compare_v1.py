#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pspp_compare_v1.py -- T-003: the same data through GNU PSPP 2.0 and through five Statisticles in the PC harness.

One small data set (three groups of six scores, with ties), one 2 x 2 table and Galileo's ramp (RegressLab's first example) go
through PSPP's T-TEST, ONEWAY, NPAR TESTS, CROSSTABS, REGRESSION and EXAMINE, and through TTestLab, AnovaLab, RankLab, ChiTable
and RegressLab, each called at its own routine in the PC harness (tools/ppl_run_v3e.py).  Each number PSPP prints is set beside
the program's, at PSPP's printed decimals, and SciPy says which convention a difference comes from.  The harness counts in 16
digits where the Prime keeps 12, which does not matter at PSPP's 3 to 6 decimals.

    python3 pspp_compare_v1.py REPO OUT_DIR          (needs pspp, scipy and the hp-prime-kit at $HPKIT; prints the table)
"""
import csv, io, os, subprocess, sys
import numpy as np
from scipy import stats

REPO, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, 'tools'))
from ppl_run_v3e import Harness  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()

A = [12, 15, 11, 18, 14, 15]; B = [16, 19, 15, 21, 17, 20]; C = [22, 18, 25, 21, 24, 19]
T22 = [[12, 5], [7, 15]]
GAL_H = [1000, 800, 600, 450, 300, 200, 100]; GAL_D = [573, 534, 495, 451, 395, 337, 253]


def pspp(name, syntax):
    sps = os.path.join(OUT, name + '.sps'); out = os.path.join(OUT, name + '.csv')
    open(sps, 'w').write(syntax)
    subprocess.run(['pspp', sps, '-o', out], capture_output=True)
    tables, cur = {}, None
    for line in open(out, encoding='utf-8').read().split('\n'):
        if line.startswith('Table: '):
            cur = line[7:]
            k = 2
            while cur in tables: cur = line[7:] + ' #%d' % k; k += 1
            tables[cur] = []
        elif cur and line.strip():
            tables[cur].append(next(csv.reader(io.StringIO(line))))
    return tables


def num(s):
    s = s.strip().replace('%', '')
    return float(s) if s not in ('', '.') else None


def harness(prog):
    h = Harness(os.path.join(REPO, 'programs', prog), idle_key=4)
    return h


def key(h, n):
    for k in h.globals_:
        if k.lower() == n.lower(): return k
    return n


def G(h, n): return h.globals_.get(key(h, n))
def S(h, n, v): h.globals_[key(h, n)] = v


ROWS = []


def row(proc, prog, what, label, p_val, our, dec, note=''):
    agree = (p_val is not None and our is not None and abs(round(our, dec) - round(p_val, dec)) <= 10 ** -dec * 1.01)
    ROWS.append((proc, prog, what, label, p_val, our, dec, 'yes' if agree else 'NO', note))


# ---------------------------------------------------------------- PSPP
syn = 'SET FORMAT=F12.6.\nDATA LIST LIST /g y.\nBEGIN DATA\n' + ''.join('%d %d\n' % (g + 1, v) for g, grp in enumerate((A, B, C)) for v in grp) + \
      "END DATA.\nTEMPORARY.\nSELECT IF g < 3.\nT-TEST GROUPS=g(1,2) /VARIABLES=y.\n" \
      "ONEWAY y BY g /STATISTICS=HOMOGENEITY.\nNPAR TESTS /M-W = y BY g(1,2).\nNPAR TESTS /K-W = y BY g(1,3).\n" \
      "EXAMINE y /PERCENTILES(25,50,75)=HAVERAGE /PLOT=NPPLOT.\nFREQUENCIES y /FORMAT=NOTABLE /PERCENTILES=25 50 75.\n"
P1 = pspp('groups', syn)
syn = 'SET FORMAT=F12.6.\nDATA LIST LIST /r c w.\nBEGIN DATA\n1 1 12\n1 2 5\n2 1 7\n2 2 15\nEND DATA.\nWEIGHT BY w.\n' \
      'CROSSTABS /TABLES=r BY c /STATISTICS=CHISQ PHI CC RISK.\n'
P2 = pspp('table22', syn)
syn = 'SET FORMAT=F12.6.\nDATA LIST LIST /h d.\nBEGIN DATA\n' + ''.join('%d %d\n' % hd for hd in zip(GAL_H, GAL_D)) + \
      'END DATA.\nREGRESSION /VARIABLES=h /DEPENDENT=d /STATISTICS=COEFF R ANOVA.\nNONPAR CORR /VARIABLES=h d.\n'
P3 = pspp('galileo', syn)
nonpar_corr = subprocess.run(['pspp', os.path.join(OUT, 'galileo.sps'), '-o', os.devnull], capture_output=True, text=True)

# ---------------------------------------------------------------- t-tests: TTestLab
ind = P1['Independent Samples Test']
eq, ne = ind[3], ind[4]
h = harness('TTestLab_beta_ver01.txt'); h.execute('tt_Init()')
for ty, prow, lab in ((1, eq, 'Equal variances assumed'), (2, ne, 'Equal variances not assumed')):
    S(h, 'ttTY', float(ty)); S(h, 'ttSRC', 1.0); S(h, 'ttTL', 0.0)
    S(h, 'ttM1', float(np.mean(A))); S(h, 'ttS1', float(np.std(A, ddof=1))); S(h, 'ttN1', 6.0)
    S(h, 'ttM2', float(np.mean(B))); S(h, 'ttS2', float(np.std(B, ddof=1))); S(h, 'ttN2', 6.0)
    h.execute('tt_Calc()')
    row('independent t', 'TTestLab', 't (%s)' % lab, 't', num(prow[4]), G(h, 'ttT'), 6)
    row('independent t', 'TTestLab', 'df (%s)' % lab, 'df', num(prow[5]), G(h, 'ttDF'), 6)
    row('independent t', 'TTestLab', 'p, two-tailed (%s)' % lab, 'Sig. (2-tailed)', num(prow[6]), G(h, 'ttP'), 3)
    row('independent t', 'TTestLab', 'SE of the difference (%s)' % lab, 'Std. Error Difference', num(prow[8]), G(h, 'ttSE'), 6)
lev_ab = num(eq[2])
row('independent t', '(none)', "Levene's F for A and B", "Levene's Test, F", lev_ab, stats.levene(A, B, center='mean')[0], 6,
    'PSPP takes the deviations from the mean')
# ---------------------------------------------------------------- one-way ANOVA: AnovaLab
an = P1['ANOVA']; hv = P1['Test of Homogeneity of Variances']
h = harness('AnovaLab_beta_ver01.txt'); h.execute('av_Init()')
S(h, 'avOY', [float(v) for v in A + B + C]); S(h, 'avOG', [1.0] * 6 + [2.0] * 6 + [3.0] * 6); S(h, 'avOK', 3.0); S(h, 'avOSh', ['A', 'B', 'C'])
h.execute('av_OCompute()')
row('one-way ANOVA', 'AnovaLab', 'SS between', 'Sum of Squares', num(an[1][2]), G(h, 'avSSB'), 6)
row('one-way ANOVA', 'AnovaLab', 'SS within', 'Sum of Squares', num(an[2][2]), G(h, 'avSSW'), 6)
row('one-way ANOVA', 'AnovaLab', 'F', 'F', num(an[1][5]), G(h, 'avFF'), 6)
row('one-way ANOVA', 'AnovaLab', 'p', 'Sig.', num(an[1][6]), G(h, 'avPP'), 3)
row('one-way ANOVA', 'AnovaLab', "Levene's statistic", 'Levene Statistic', num(hv[1][1]), G(h, 'avLvF'), 6,
    'AnovaLab: deviations from the median (Brown-Forsythe), %.6f; from the mean (PSPP): %.6f'
    % (stats.levene(A, B, C, center='median')[0], stats.levene(A, B, C, center='mean')[0]))
# ---------------------------------------------------------------- rank tests: RankLab
out = open(os.path.join(OUT, 'groups.csv'), encoding='utf-8').read()
mwrow = P1['Test Statistics'][1]          # the first Test Statistics table is the Mann-Whitney test's
assert P1['Test Statistics'][0][1] == 'Mann-Whitney U'
kwH = P1['Test Statistics #2'][1]         # the second is the Kruskal-Wallis test's
assert kwH[0] == 'Chi-Square'
h = harness('RankLab_beta_ver01.txt'); h.execute('rk_Init()')
S(h, 'rkGV', [float(v) for v in A + B]); S(h, 'rkGG', [1.0] * 6 + [2.0] * 6); S(h, 'rkMa', 1.0); S(h, 'rkMb', 2.0)
S(h, 'rkTest', 3.0); S(h, 'rkGNm', ['A', 'B', 'C']); S(h, 'rkGK', 2.0)
h.execute('rk_Compute()')
row('Mann-Whitney', 'RankLab', 'U', 'Mann-Whitney U', num(mwrow[1]), G(h, 'rkSt'), 6)
row('Mann-Whitney', 'RankLab', 'W (the rank sum of A)', 'Wilcoxon W', num(mwrow[2]), G(h, 'rkKR')[0], 6)
row('Mann-Whitney', 'RankLab', 'z', 'Z', num(mwrow[3]), G(h, 'rkZ2'), 6,
    'RankLab corrects z by 0.5 toward the mean; PSPP does not (SciPy: %.6f with, %.6f without)'
    % (-abs(stats.norm.isf(stats.mannwhitneyu(A, B, use_continuity=True, method='asymptotic').pvalue / 2)),
       -abs(stats.norm.isf(stats.mannwhitneyu(A, B, use_continuity=False, method='asymptotic').pvalue / 2))))
row('Mann-Whitney', 'RankLab', 'p, two-tailed, from z', 'Asymp. Sig. (2-tailed)', num(mwrow[4]), 2 * stats.norm.cdf(-abs(G(h, 'rkZ2'))), 3)
h = harness('RankLab_beta_ver01.txt'); h.execute('rk_Init()')
S(h, 'rkGV', [float(v) for v in A + B + C]); S(h, 'rkGG', [1.0] * 6 + [2.0] * 6 + [3.0] * 6); S(h, 'rkTest', 4.0)
S(h, 'rkGNm', ['A', 'B', 'C']); S(h, 'rkGK', 3.0)
h.execute('rk_Compute()')
row('Kruskal-Wallis', 'RankLab', 'H, corrected for ties', 'Chi-Square', num(kwH[1]), G(h, 'rkSt'), 6)
# ---------------------------------------------------------------- crosstabs: ChiTable
ct = P2['Chi-Square Tests']; sm = P2['Symmetric Measures']
h = harness('ChiTable_beta_ver01.txt'); h.execute('csInit()')
h.globals_.update({'csNR': 2.0, 'csNC': 2.0, 'csO': [float(v) for r in T22 for v in r], 'csHas': 1.0}); h.execute('csCompute()')
d = {r[0]: r for r in ct}
row('chi-square, 2 x 2', 'ChiTable', 'Pearson chi-square', 'Pearson Chi-Square', num(d['Pearson Chi-Square'][1]), G(h, 'csX2'), 6)
row('chi-square, 2 x 2', 'ChiTable', 'its p', 'Asymptotic Sig. (2-tailed)', num(d['Pearson Chi-Square'][3]), G(h, 'csP'), 3)
row('chi-square, 2 x 2', 'ChiTable', 'likelihood ratio G2', 'Likelihood Ratio', num(d['Likelihood Ratio'][1]), G(h, 'csG2'), 6)
row('chi-square, 2 x 2', 'ChiTable', "Yates's chi-square", 'Continuity Correction', num(d['Continuity Correction'][1]), G(h, 'csYat'), 6)
row('chi-square, 2 x 2', 'ChiTable', "Fisher's exact p, two-sided", "Fisher's Exact Test, Exact Sig. (2-tailed)", num(d["Fisher's Exact Test"][4]), G(h, 'csFish'), 3)
dm = {r[1]: r for r in sm if len(r) > 2}
row('chi-square, 2 x 2', 'ChiTable', 'phi', 'Phi', num(dm['Phi'][2]), G(h, 'csPhi'), 6)
row('chi-square, 2 x 2', 'ChiTable', "Cramer's V", "Cramer's V", num(dm["Cramer's V"][2]), G(h, 'csV'), 6)
row('chi-square, 2 x 2', 'ChiTable', 'contingency coefficient', 'Contingency Coefficient', num(dm['Contingency Coefficient'][2]), G(h, 'csCC'), 6)
# ---------------------------------------------------------------- regression: RegressLab, Galileo's ramp
ms = P3['Model Summary (d)']; av = P3['ANOVA (d)']; co = P3['Coefficients (d)']
h = harness('RegressLab_beta_ver01.txt'); h.execute('rgInit()'); h.execute('rgLoadEx(1)'); h.execute('rgFit()')
row('linear regression', 'RegressLab', 'residual SS', 'Sum of Squares, Residual', num(av[2][1]), G(h, 'rgSSE'), 6)
row('linear regression', 'RegressLab', 'R squared', 'R Square', num(ms[1][1]), 1 - G(h, 'rgSSE') / G(h, 'rgSST'), 6)
row('linear regression', 'RegressLab', 'SE of the constant', 'Std. Error, (Constant)', num(co[2][2]), G(h, 'rgSE')[0], 6)
row('linear regression', 'RegressLab', 'SE of the slope', 'Std. Error, h', num(co[3][2]), G(h, 'rgSE')[1], 6)
# ---------------------------------------------------------------- what PSPP prints for quartiles
pc = P1['Percentiles']
fq = [r for r in csv.reader(io.StringIO(out)) if r and r[:2] == ['', '75']]
srt = sorted(A + B + C)

print('| Procedure | Program | Statistic | PSPP calls it | PSPP | The program | Same at PSPP\'s decimals | Note |')
print('| --- | --- | --- | --- | --- | --- | --- | --- |')
for proc, prog, what, label, pv, our, dec, ok, note in ROWS:
    print('| %s | %s | %s | %s | %s | %s | %s | %s |' % (proc, prog, what, label, ('%.*f' % (dec, pv)) if pv is not None else '-',
                                                       ('%.*f' % (dec, our)) if our is not None else '-', ok, note))
print('\n%d numbers compared, %d the same at PSPP\'s printed decimals' % (len(ROWS), sum(1 for r in ROWS if r[7] == 'yes')))
print("PSPP's 75th percentile of the 18 scores: EXAMINE (Weighted Average) %s, EXAMINE (Tukey's Hinges) %s, FREQUENCIES %s"
      % (pc[2][4], pc[3][4], fq[0][2] if fq else '?'))
print('PSPP 2.0 and NONPAR CORR (Spearman, Kendall):', 'not implemented' if 'not yet implemented' in (nonpar_corr.stdout + nonpar_corr.stderr) else 'ran')
print('PSPP 2.0 EXAMINE /PLOT=NPPLOT gives:', ', '.join(r for r in P1['Tests of Normality'][0] if r))
