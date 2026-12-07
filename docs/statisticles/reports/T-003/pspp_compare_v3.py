#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pspp_compare_v3.py -- T-003: the same data through GNU PSPP 2.0 and through seven Statisticles in the PC harness.

Version 3 (7 Dec 2026) answers ChatGPT's review of version 2 (reports/T-003_chatgpt_review_2026-12-07_v1.md): two numbers are
"the same" only when they print alike at the stated decimals (three for a Sig., six for a statistic), with a check that
neighbouring values do not; each row says whether the program's value was read from the program, derived from a value it read,
or is a reference outside the programs; RankLab's p-values are read from RankLab (rkPn, rkPe); Cronbach's alpha is AgreeLab's
sixth ICC, ICC(3,k), by its declared order; PSPP's return code is checked and its old output removed first; the unsupported
NONPAR CORR is tried in a file of its own; and each difference is put in its kind (a different method, a rounded constant, or
a formula that differs).

Version 2 (7 Dec 2026) is version 1 with a second batch (Roger, 07:09: "add the new comparisons for PSPP"): the Wilcoxon
signed-rank and sign tests and the paired t, Friedman, Tukey and Bonferroni after an ANOVA, Shapiro-Wilk and the shape statistics
(FitCheck), Cohen's kappa and Cronbach's alpha (AgreeLab), and the odds ratio and relative risk with their intervals (ChiTable).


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
    if os.path.exists(out): os.remove(out)                       # no stale output
    r = subprocess.run(['pspp', sps, '-o', out], capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(out):
        sys.exit('PSPP failed on %s (return code %d): %s' % (name, r.returncode, (r.stdout + r.stderr)[:400]))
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


def same(a, b, dec):
    """the same when the two print alike at dec decimals (minus zero printed as zero)"""
    if a is None or b is None: return False
    fa, fb = '%.*f' % (dec, a), '%.*f' % (dec, b)
    return fa.replace('-0.' + '0' * dec, '0.' + '0' * dec) == fb.replace('-0.' + '0' * dec, '0.' + '0' * dec)


assert same(0.0213, 0.0209, 3) and not same(0.021, 0.022, 3) and not same(0.0214, 0.0216, 3) and not same(5.769596, 5.769597, 6)


def row(proc, prog, what, label, p_val, our, dec, note='', kind='read', cat=''):
    """kind: read (the program's own variable), derived (worked out here from a value the program gave), reference (no program)"""
    ROWS.append((proc, prog, what, label, p_val, our, dec, 'yes' if same(p_val, our, dec) else 'NO', note, kind, cat))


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
      'END DATA.\nREGRESSION /VARIABLES=h /DEPENDENT=d /STATISTICS=COEFF R ANOVA.\n'
P3 = pspp('galileo', syn)
open(os.path.join(OUT, 'nonpar_corr.sps'), 'w').write(syn.replace('REGRESSION /VARIABLES=h /DEPENDENT=d /STATISTICS=COEFF R ANOVA.', 'NONPAR CORR /VARIABLES=h d.'))
nonpar_corr = subprocess.run(['pspp', os.path.join(OUT, 'nonpar_corr.sps'), '-o', os.devnull], capture_output=True, text=True)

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
row('independent t', 'SciPy (no program)', "Levene's F for A and B", "Levene's Test, F", lev_ab, stats.levene(A, B, center='mean')[0], 6,
    'a reference: SciPy measuring from the mean gives PSPP\'s value; TTestLab, which works from typed means and SDs, has no Levene test',
    kind='reference')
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
    % (stats.levene(A, B, C, center='median')[0], stats.levene(A, B, C, center='mean')[0]), cat='a different method')
# ---------------------------------------------------------------- rank tests: RankLab
out = open(os.path.join(OUT, 'groups.csv'), encoding='utf-8').read()
mwrow = P1['Test Statistics'][1]          # the first Test Statistics table is the Mann-Whitney test's
assert P1['Test Statistics'][0][1] == 'Mann-Whitney U'
kwH = P1['Test Statistics #2'][1]         # the second is the Kruskal-Wallis test's
assert kwH[0] == 'Chi-Square'
h = harness('RankLab_beta_ver01.txt'); h.execute('rk_Init()')
S(h, 'rkGV', [float(v) for v in A + B]); S(h, 'rkGG', [1.0] * 6 + [2.0] * 6); S(h, 'rkMa', 1.0); S(h, 'rkMb', 2.0)
S(h, 'rkTest', 3.0); S(h, 'rkGNm', ['A', 'B', 'C']); S(h, 'rkGK', 2.0); S(h, 'rkTail', 0.0)  # two-tailed, set here and not left to rk_Init
h.execute('rk_Compute()')
row('Mann-Whitney', 'RankLab', 'U', 'Mann-Whitney U', num(mwrow[1]), G(h, 'rkSt'), 6)
row('Mann-Whitney', 'RankLab', 'W (the rank sum of A)', 'Wilcoxon W', num(mwrow[2]), G(h, 'rkKR')[0], 6)
row('Mann-Whitney', 'RankLab', 'z', 'Z', num(mwrow[3]), G(h, 'rkZ2'), 6,
    'RankLab moves U 0.5 toward its expected value before standardizing (a continuity correction); PSPP does not (SciPy: z %.6f with, %.6f without)'
    % (-abs(stats.norm.isf(stats.mannwhitneyu(A, B, use_continuity=True, method='asymptotic').pvalue / 2)),
       -abs(stats.norm.isf(stats.mannwhitneyu(A, B, use_continuity=False, method='asymptotic').pvalue / 2))), cat='a different method')
row('Mann-Whitney', 'RankLab', 'p, two-tailed, normal (rkPn)', 'Asymp. Sig. (2-tailed)', num(mwrow[4]), G(h, 'rkPn'), 3,
    'the data have ties, so RankLab has no exact p here (rkEx = %d)' % G(h, 'rkEx'), cat='a different method')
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
row('linear regression', 'RegressLab', 'R squared', 'R Square', num(ms[1][1]), 1 - G(h, 'rgSSE') / G(h, 'rgSST'), 6,
    'worked out here as 1 - rgSSE/rgSST from the two sums of squares RegressLab keeps', kind='derived')
row('linear regression', 'RegressLab', 'SE of the constant', 'Std. Error, (Constant)', num(co[2][2]), G(h, 'rgSE')[0], 6)
row('linear regression', 'RegressLab', 'SE of the slope', 'Std. Error, h', num(co[3][2]), G(h, 'rgSE')[1], 6)
# ---------------------------------------------------------------- what PSPP prints for quartiles
pc = P1['Percentiles']
fq = [r for r in csv.reader(io.StringIO(out)) if r and r[:2] == ['', '75']]
srt = sorted(A + B + C)

# ================================================================ batch 2 (Roger, 7 Dec 2026, 07:09: "add the new comparisons for PSPP")
BATCH1 = len(ROWS)
KAP = [[20, 5, 2], [4, 15, 3], [1, 2, 10]]                       # two raters, three categories (made up)
SF = [[9, 2, 5, 8], [6, 1, 3, 2], [8, 4, 6, 8], [7, 1, 2, 6], [10, 5, 6, 9], [6, 2, 4, 7]]   # Shrout and Fleiss (1979), AgreeLab's example
syn = 'SET FORMAT=F12.6.\nDATA LIST LIST /a b y.\nBEGIN DATA\n' + ''.join('%d %d %d\n' % (x, y_, 0) for x, y_ in zip(A, B)) + 'END DATA.\n' \
      'NPAR TESTS /WILCOXON=a WITH b (PAIRED) /SIGN=a WITH b (PAIRED).\nT-TEST PAIRS=a WITH b (PAIRED).\n'
P4 = pspp('paired', syn)
syn = 'SET FORMAT=F12.6.\nDATA LIST LIST /a b c.\nBEGIN DATA\n' + ''.join('%d %d %d\n' % t for t in zip(A, B, C)) + 'END DATA.\n' \
      'NPAR TESTS /FRIEDMAN=a b c.\n'
P5 = pspp('friedman', syn)
syn = 'SET FORMAT=F12.6.\nDATA LIST LIST /g y.\nBEGIN DATA\n' + ''.join('%d %d\n' % (g + 1, v) for g, grp in enumerate((A, B, C)) for v in grp) + \
      'END DATA.\nONEWAY y BY g /POSTHOC=TUKEY BONFERRONI.\nEXAMINE y /STATISTICS=DESCRIPTIVES /PLOT=NPPLOT.\n'
P6 = pspp('posthoc', syn)
syn = 'SET FORMAT=F12.6.\nDATA LIST LIST /r1 r2 w.\nBEGIN DATA\n' + ''.join('%d %d %d\n' % (i + 1, j + 1, KAP[i][j]) for i in range(3) for j in range(3)) + \
      'END DATA.\nWEIGHT BY w.\nCROSSTABS /TABLES=r1 BY r2 /STATISTICS=KAPPA.\n'
P7 = pspp('kappa', syn)
syn = 'SET FORMAT=F12.6.\nDATA LIST LIST /j1 j2 j3 j4.\nBEGIN DATA\n' + ''.join('%d %d %d %d\n' % tuple(r) for r in SF) + 'END DATA.\n' \
      'RELIABILITY /VARIABLES=j1 j2 j3 j4 /MODEL=ALPHA.\n'
P8 = pspp('alpha', syn)

# ---------------------------------------------------------------- paired: RankLab (Wilcoxon, sign) and TTestLab (paired t)
wx = P4['Test Statistics']
dw = {r[0]: r for r in wx}
h = harness('RankLab_beta_ver01.txt'); h.execute('rk_Init()')
S(h, 'rkXA', [float(v) for v in A]); S(h, 'rkXB', [float(v) for v in B]); S(h, 'rkP1', 0.0); S(h, 'rkTest', 2.0); S(h, 'rkTail', 0.0)  # two-tailed, set here and not left to rk_Init
S(h, 'rkGNm', ['A', 'B', 'C']); h.execute('rk_Compute()')
zsr = G(h, 'rkZ2')
d = np.array(A) - np.array(B)
cc_t = stats.wilcoxon(A, B, correction=True, method='approx'); nc_t = stats.wilcoxon(A, B, correction=False, method='approx')
row('Wilcoxon signed-rank', 'RankLab', 'z', 'Z', num(dw['Z'][1]), zsr, 6,
    'RankLab moves T 0.5 toward its expected value before standardizing (SciPy: p %.6f with the correction, %.6f without)' % (cc_t.pvalue, nc_t.pvalue),
    cat='a different method')
row('Wilcoxon signed-rank', 'RankLab', 'p, two-tailed, normal (rkPn)', 'Asymp. Sig. (2-tailed)', num(dw['Asymp. Sig. (2-tailed)'][1]),
    G(h, 'rkPn'), 3, 'RankLab also has the exact p here (rkEx = %d): %.6f' % (G(h, 'rkEx'), G(h, 'rkPe')), cat='a different method')
h = harness('RankLab_beta_ver01.txt'); h.execute('rk_Init()')
S(h, 'rkXA', [float(v) for v in A]); S(h, 'rkXB', [float(v) for v in B]); S(h, 'rkP1', 0.0); S(h, 'rkTest', 1.0); S(h, 'rkTail', 0.0)  # two-tailed, set here and not left to rk_Init
S(h, 'rkGNm', ['A', 'B', 'C']); h.execute('rk_Compute()')
sg = P4['Test Statistics #2']
dsg = {r[0]: r for r in sg}
sign_exact = min(1.0, 2 * stats.binom.cdf(min((d > 0).sum(), (d < 0).sum()), int((d != 0).sum()), 0.5))
row('sign test', 'RankLab', 'p, two-sided, exact (rkPe)', 'Exact Sig. (2-tailed)', num(dsg['Exact Sig. (2-tailed)'][1]) if 'Exact Sig. (2-tailed)' in dsg else None,
    G(h, 'rkPe'), 3, 'SciPy\'s exact binomial p: %.6f' % sign_exact)
pt = P4['Paired Samples Test']
h = harness('TTestLab_beta_ver01.txt'); h.execute('tt_Init()')
S(h, 'ttTY', 3.0); S(h, 'ttSRC', 1.0); S(h, 'ttTL', 0.0); S(h, 'ttMD', float(d.mean())); S(h, 'ttSDv', float(d.std(ddof=1))); S(h, 'ttNP', 6.0)
h.execute('tt_Calc()')
prow = [r for r in pt if len(r) > 8 and r[0].startswith('Pair')][0]
row('paired t', 'TTestLab', 't', 't', num(prow[-3]), G(h, 'ttT'), 6)
row('paired t', 'TTestLab', 'p, two-tailed', 'Sig. (2-tailed)', num(prow[-1]), G(h, 'ttP'), 3)
# ---------------------------------------------------------------- Friedman: RankLab
fr = P5['Test Statistics']
dfr = {r[0]: r for r in fr}
h = harness('RankLab_beta_ver01.txt'); h.execute('rk_Init()')
S(h, 'rkFM', [float(v) for t in zip(A, B, C) for v in t]); S(h, 'rkFB', 6.0); S(h, 'rkFK', 3.0); S(h, 'rkFNoP', 0.0)
S(h, 'rkFTn', ['A', 'B', 'C']); S(h, 'rkFBn', ['B%d' % (i + 1) for i in range(6)]); S(h, 'rkTest', 5.0); S(h, 'rkGNm', ['A', 'B', 'C'])
h.execute('rk_Compute()')
row('Friedman', 'RankLab', 'chi-square, corrected for ties', 'Chi-Square', num(dfr['Chi-Square'][1]), G(h, 'rkSt'), 6)
# ---------------------------------------------------------------- post hoc: AnovaLab (Tukey, Bonferroni)
mc = P6['Multiple Comparisons (y)']
h = harness('AnovaLab_beta_ver01.txt'); h.execute('av_Init()')
S(h, 'avOY', [float(v) for v in A + B + C]); S(h, 'avOG', [1.0] * 6 + [2.0] * 6 + [3.0] * 6); S(h, 'avOK', 3.0); S(h, 'avOSh', ['A', 'B', 'C'])
h.execute('av_OCompute()'); h.execute('av_PostHoc()')
# av_TukeyP() asks first how long to wait; here each pair's p is worked out as it then does: 1 - the studentized range's CDF at q
h.execute('av_BuildT(3)')
S(h, 'avPTk', [max(0.0, 1 - h.execute('av_SRCDF(%r, %r, 64)' % (q, G(h, 'avDf2')))) for q in G(h, 'avPQ')])
pairs = list(zip(G(h, 'avPI'), G(h, 'avPJ')))
for meth, col in (('Tukey HSD', 'avPTk'), ('Bonferroni', 'avPBon')):
    blk = [r for r in mc]
    start = [i for i, r in enumerate(blk) if r and r[0] == meth][0]
    for (i, j), pv in zip(pairs, G(h, col)):
        # PSPP lists each group (I) against every other (J); find the row I = i, J = j
        lab_i, lab_j = '%.6f' % i, '%.6f' % j
        cur_i, found = None, None
        for r in blk[start:start + 7]:
            if r[1].strip(): cur_i = r[1].strip()
            if cur_i and float(cur_i) == i and r[2].strip() and float(r[2]) == j: found = r; break
        row('one-way ANOVA, post hoc', 'AnovaLab', '%s, groups %d and %d' % (meth, i, j), 'Sig.', num(found[5]) if found else None, pv, 3,
            "AnovaLab's own av_SRCDF, called for each pair as av_TukeyP calls it (av_TukeyP first asks how long to wait)" if meth == 'Tukey HSD' else '',
            kind='derived' if meth == 'Tukey HSD' else 'read')
# ---------------------------------------------------------------- normality and shape: FitCheck
ex = P6['Descriptives']; tn = P6['Tests of Normality']
dex = {r[1]: r for r in ex if len(r) > 3}
h = harness('FitCheck_beta_ver03.txt'); h.execute('fc_Init()')
h.execute('fc_NormSet({%s}, "T-003", "T-003")' % ', '.join(str(v) for v in A + B + C))
h.execute('fc_SWcalc()')
fc = {k: G(h, k) for k in ('fcSW', 'fcSWP', 'fcW', 'fcWP', 'fcSkw', 'fcKur', 'fcSkSE', 'fcKuSE')}
w_key = [k for k in h.globals_ if k.lower() in ('fcsww', 'fcw', 'fcsw')]
wk = [k for k in h.globals_ if k.lower() in ('fcsw', 'fcw', 'fcsww') and isinstance(h.globals_[k], float)]
wv = [h.globals_[k] for k in wk]
row('normality', 'FitCheck', 'Shapiro-Wilk W', 'Shapiro-Wilk, Statistic', num(tn[2][1]), wv[0] if wv else None, 6, 'read from FitCheck\'s variable %s' % (wk[0] if wk else '?'))
n_ = 18.0
g1, g2 = G(h, 'fcSkw'), G(h, 'fcKur')
G1 = g1 * (n_ * (n_ - 1)) ** 0.5 / (n_ - 2); G2 = ((n_ + 1) * g2 + 6) * (n_ - 1) / ((n_ - 2) * (n_ - 3))
row('descriptives', 'FitCheck', 'skewness', 'Skewness', num(dex['Skewness'][3]), g1, 6,
    "FitCheck's g1 is the moment form; PSPP's G1 = g1 sqrt(n(n - 1))/(n - 2) = %.6f" % G1, cat='a different method')
row('descriptives', 'FitCheck', 'kurtosis', 'Kurtosis', num(dex['Kurtosis'][3]), g2, 6,
    "FitCheck's g2 is the moment form; PSPP's G2 = ((n + 1) g2 + 6)(n - 1)/((n - 2)(n - 3)) = %.6f" % G2, cat='a different method')
se_sk = (6 * n_ * (n_ - 1) / ((n_ - 2) * (n_ + 1) * (n_ + 3))) ** 0.5
row('descriptives', 'FitCheck', 'SE of skewness', 'Skewness, Std. Error', num(dex['Skewness'][4]), G(h, 'fcSeS'), 6,
    "FitCheck: sqrt(6(n - 2)/((n + 1)(n + 3))), D'Agostino's; PSPP's: sqrt(6n(n - 1)/((n - 2)(n + 1)(n + 3))) = %.6f" % se_sk, cat='a different method')
# ---------------------------------------------------------------- kappa: AgreeLab
kp = P7['Symmetric Measures']
dk = [r for r in kp if len(r) > 3 and 'Kappa' in r[1]][0]
h = harness('AgreeLab_beta_ver02.txt'); h.execute('ag_Init()')
S(h, 'agK', 3.0); S(h, 'agT', [float(v) for r in KAP for v in r]); h.execute('ag_TCompute()')
row("Cohen's kappa", 'AgreeLab', 'kappa', 'Kappa, Value', num(dk[2]), G(h, 'agKa'), 6)
_pk = np.array(KAP, float) / np.sum(KAP); _r, _c = _pk.sum(1), _pk.sum(0); _pe = (_r * _c).sum(); _k = G(h, 'agKa')
_A = sum(_pk[i, i] * (1 - (_r[i] + _c[i]) * (1 - _k)) ** 2 for i in range(3)); _C = (_k - _pe * (1 - _k)) ** 2
_se = lambda B: ((_A + (1 - _k) ** 2 * B - _C) / (np.sum(KAP) * (1 - _pe) ** 2)) ** 0.5
_pub = _se(sum(_pk[i, j] * (_c[i] + _r[j]) ** 2 for i in range(3) for j in range(3) if i != j))
_swp = _se(sum(_pk[i, j] * (_r[i] + _c[j]) ** 2 for i in range(3) for j in range(3) if i != j))


def _k2(Q):
    rr, cc, ss = Q.sum(1), Q.sum(0), Q.sum()
    po, pe = np.trace(Q) / ss, (rr * cc).sum() / ss ** 2
    return (po - pe) / (1 - pe)


_g = np.zeros_like(_pk)
for i in range(3):
    for j in range(3):
        Qp, Qm = _pk.copy(), _pk.copy(); Qp[i, j] += 1e-7; Qm[i, j] -= 1e-7
        _g[i, j] = (_k2(Qp) - _k2(Qm)) / 2e-7
_delta = (((_pk * _g ** 2).sum() - (_pk * _g).sum() ** 2) / np.sum(KAP)) ** 0.5
row("Cohen's kappa", 'AgreeLab', 'its asymptotic SE', 'Asymp. Std. Error', num(dk[3]), G(h, 'agSE'), 6,
    "AgreeLab: p_ij (p.i + pj.)^2 off the diagonal, as Fleiss, Cohen and Everitt (1969) are cited, %.6f, which the delta method, worked "
    "numerically here, also gives (%.6f); PSPP 2.0's source (crosstabs.c) adds the row total of i to the column total of j, p_ij (pi. + p.j)^2, %.6f"
    % (_pub, _delta, _swp), cat='a formula that differs')
row("Cohen's kappa", 'AgreeLab', 'z under H0', 'Approx. T', num(dk[4]), G(h, 'agZ'), 6)
# ---------------------------------------------------------------- Cronbach's alpha: AgreeLab's ICC(3,k)
al = P8['Reliability Statistics']
h = harness('AgreeLab_beta_ver02.txt'); h.execute('ag_Init()')
S(h, 'agYN', 6.0); S(h, 'agYK', 4.0); S(h, 'agY', [float(v) for r in SF for v in r]); h.execute('ag_ICompute()')
iccs = G(h, 'agIC')
alpha = num(al[1][0])
best = min(iccs, key=lambda v: abs(v - alpha)) if iccs else None
row("Cronbach's alpha", 'AgreeLab', "alpha, as ICC(3,k), agIC(6)", "Cronbach's Alpha", alpha, iccs[5], 6,
    "AgreeLab's six ICCs in its declared order ICC(1,1), ICC(2,1), ICC(3,1), ICC(1,k), ICC(2,k), ICC(3,k): %s" % [round(v, 6) for v in iccs])
# ---------------------------------------------------------------- odds ratio and relative risk: ChiTable
rk = P2['Risk Estimate']
h = harness('ChiTable_beta_ver01.txt'); h.execute('csInit()')
h.globals_.update({'csNR': 2.0, 'csNC': 2.0, 'csO': [float(v) for r in T22 for v in r], 'csHas': 1.0}); h.execute('csCompute()')
orow = [r for r in rk if r[0].startswith('Odds Ratio')][0]; rrow = [r for r in rk if r[0].startswith('For cohort')][0]
row('2 x 2 risks', 'ChiTable', 'odds ratio', 'Odds Ratio, Value', num(orow[1]), G(h, 'csOdds'), 6)
_zse = (sum(1.0 / v for r_ in T22 for v in r_)) ** 0.5
row('2 x 2 risks', 'ChiTable', 'its 95% CI, lower', 'Lower', num(orow[2]), G(h, 'csORL'), 6,
    "both the log (Woolf) interval: ChiTable takes z = 1.959964 (%.6f); PSPP's value is z = 1.96 exactly (%.6f)"
    % (np.exp(np.log(G(h, 'csOdds')) - 1.959964 * _zse), np.exp(np.log(G(h, 'csOdds')) - 1.96 * _zse)), cat='a rounded constant')
row('2 x 2 risks', 'ChiTable', 'its 95% CI, upper', 'Upper', num(orow[3]), G(h, 'csORH'), 6, cat='a rounded constant')
row('2 x 2 risks', 'ChiTable', 'relative risk (row 1 over row 2)', 'For cohort c = 1, Value', num(rrow[1]), G(h, 'csRR'), 6)
row('2 x 2 risks', 'ChiTable', 'its 95% CI, lower', 'Lower', num(rrow[2]), G(h, 'csRRL'), 6,
    "both the log interval with Katz's SE: ChiTable takes z = 1.959964, PSPP 1.96", cat='a rounded constant')
row('2 x 2 risks', 'ChiTable', 'its 95% CI, upper', 'Upper', num(rrow[3]), G(h, 'csRRH'), 6, cat='a rounded constant')

print('| Procedure | Program | Statistic | PSPP calls it | PSPP | The program | Decimals | Same | Kind of value | Note |')
print('| --- | --- | --- | --- | --- | --- | ---: | --- | --- | --- |')
for proc, prog, what, label, pv, our, dec, ok, note, kind, cat in ROWS:
    print('| %s | %s | %s | %s | %s | %s | %d | %s | %s | %s |' % (proc, prog, what, label, ('%.*f' % (dec, pv)) if pv is not None else '-',
                                                             ('%.*f' % (dec, our)) if our is not None else '-', dec, ok if ok == 'yes' else 'NO: ' + (cat or '?'), kind, note))
prog_rows = [r for r in ROWS if r[9] != 'reference']
cats = {}
for r in prog_rows:
    if r[7] != 'yes': cats[r[10] or '?'] = cats.get(r[10] or '?', 0) + 1
print('\n%d comparisons with a program (%d read from the program, %d derived from it), %d printing alike at the stated decimals; %d different: %s; '
      'and %d reference row%s with no program'
      % (len(prog_rows), sum(1 for r in prog_rows if r[9] == 'read'), sum(1 for r in prog_rows if r[9] == 'derived'),
         sum(1 for r in prog_rows if r[7] == 'yes'), len(prog_rows) - sum(1 for r in prog_rows if r[7] == 'yes'),
         ', '.join('%d %s' % (v, k) for k, v in sorted(cats.items())), len(ROWS) - len(prog_rows), '' if len(ROWS) - len(prog_rows) == 1 else 's'))
print("PSPP's 75th percentile of the 18 scores: EXAMINE (Weighted Average) %s, EXAMINE (Tukey's Hinges) %s, FREQUENCIES %s"
      % (pc[2][4], pc[3][4], fq[0][2] if fq else '?'))
print('PSPP 2.0 and NONPAR CORR (Spearman, Kendall):', 'not implemented' if 'not yet implemented' in (nonpar_corr.stdout + nonpar_corr.stderr) else 'ran')
print('PSPP 2.0 EXAMINE /PLOT=NPPLOT gives:', ', '.join(r for r in P1['Tests of Normality'][0] if r))
