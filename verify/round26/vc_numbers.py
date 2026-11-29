#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 26: the numbers that were READ on the Virtual Calculator's screens during the tour of
RegressLab beta ver01 (verify/round26/vc/*.png), each beside the exact answer.  They were read at 00:47 from the tour of
the file Checked at 00:39 (00:40 to 00:46); the final file, Checked at 00:56, adds only the sentence that leaves a list of
1E50 out, and its tour (00:57 to 01:02) gave the same screens pixel for pixel, the clock and the catalog's column of
sizes behind a dialog apart, plus that sentence's box.  The exact
answer: the least-squares fit worked out in rational arithmetic (fractions.Fraction, the verify script's reference),
with SciPy's t and F tails at the exact t and F.  The pictures are the evidence; this script only does the arithmetic
that they are compared with.

In the PC harness the t and F commands are SciPy's own functions and the arithmetic has 16 digits, so the verify script
shows that RegressLab's formulas are right; these readings show that the calculator, with its own STUDENT_CDF,
STUDENT_ICDF and FISHER_CDF and its 12 digits, gives the same numbers on its screens.

    python3 verify/round26/vc_numbers.py
"""
import math, os, sys, warnings
from fractions import Fraction as Fr
warnings.filterwarnings('ignore')
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import statsmodels.datasets as SD  # noqa: E402
from make_rgseed import DATA  # noqa: E402   the lists that RgSeed_beta1 put into the calculator

bad, nlines = [0], [0]
GH = [1000, 800, 600, 450, 300, 200, 100.]; GD = [573, 534, 495, 451, 395, 337, 253.]
SL = SD.stackloss.load_pandas().data
SC = SD.statecrime.load_pandas().data


def exact(y, cols, deg=None):
    """least squares by the normal equations in rational arithmetic (as in the verify script)"""
    n = len(y)
    X = ([[Fr(1)] + [Fr(repr(float(c[i]))) for c in cols] for i in range(n)] if deg is None
         else [[Fr(repr(float(cols[0][i]))) ** k for k in range(deg + 1)] for i in range(n)])
    Y = [Fr(repr(float(v))) for v in y]
    p = len(X[0])
    A = [[sum(X[i][a] * X[i][b] for i in range(n)) for b in range(p)] for a in range(p)]
    M = [row[:] + [Fr(int(i == j)) for j in range(p)] for i, row in enumerate(A)]
    for k in range(p):
        piv = next(i for i in range(k, p) if M[i][k] != 0); M[k], M[piv] = M[piv], M[k]
        f = M[k][k]; M[k] = [v / f for v in M[k]]
        for i in range(p):
            if i != k and M[i][k] != 0: g = M[i][k]; M[i] = [a - g * b for a, b in zip(M[i], M[k])]
    Ai = [row[p:] for row in M]
    rhs = [sum(X[i][a] * Y[i] for i in range(n)) for a in range(p)]
    b = [sum(Ai[a][k] * rhs[k] for k in range(p)) for a in range(p)]
    fit = [sum(X[i][a] * b[a] for a in range(p)) for i in range(n)]
    res = [Y[i] - fit[i] for i in range(n)]
    SSE = sum(r * r for r in res); yb = sum(Y) / n; SST = sum((v - yb) ** 2 for v in Y)
    df = n - p; s2 = SSE / df
    lev = [sum(X[i][a] * Ai[a][c] * X[i][c] for a in range(p) for c in range(p)) for i in range(n)]
    E = dict(n=n, p=p, df=df, b=[float(v) for v in b], se=[math.sqrt(float(s2 * Ai[a][a])) for a in range(p)], SSE=float(SSE), SSR=float(SST - SSE),
             SST=float(SST), s=math.sqrt(float(s2)), R2=float(1 - SSE / SST), aR2=float(1 - (SSE / df) / (SST / (n - 1))), fit=[float(v) for v in fit],
             res=[float(v) for v in res], lev=[float(v) for v in lev], Ai=Ai, deg=deg)
    E['cook'] = [E['res'][i] ** 2 * E['lev'][i] / (p * E['s'] ** 2 * (1 - E['lev'][i]) ** 2) if E['s'] > 0 else 0 for i in range(n)]
    E['t'] = [E['b'][j] / E['se'][j] if E['se'][j] > 0 else 0 for j in range(p)]
    return E


def val(s):
    """a number as the screen shows it, and half a unit of its last digit"""
    s = s.replace('−', '-').replace(',', '')
    if 'E' in s:
        m, e = s.split('E'); d = len(m.split('.')[1]) if '.' in m else 0
        return float(m) * 10 ** int(e), 0.5 * 10 ** (int(e) - d)
    d = len(s.split('.')[1]) if '.' in s else 0
    return float(s), 0.5 * 10 ** -d


def line(what, seen, ref):
    """seen: the texts read on the screen; ref: the exact numbers they stand for.  A text agrees when it is within half
    a unit of its last digit (and a hair more for the reference's own rounding); "< 0.0001" and "> 0.9999" agree when
    the number is below 0.00005 or at least 0.99995."""
    ok = True
    for s, r in zip(seen, ref):
        if s.startswith('<'): ok &= r < 0.00005
        elif s.startswith('>'): ok &= r >= 0.99995
        else:
            v, h = val(s); ok &= abs(v - r) <= h * (1 + 1e-9) + 1e-12
    bad[0] += not ok; nlines[0] += 1
    print('%-4s %-62s seen %s | exact %s' % ('OK' if ok else 'DIFF', what, '  '.join(seen), '  '.join('%.6g' % r for r in ref)))


def at(E, x, q=0.025):
    """the fit of a curve at x and its two bands"""
    a = [Fr(repr(float(x))) ** k for k in range(E['p'])]
    h = float(sum(a[i] * E['Ai'][i][j] * a[j] for i in range(E['p']) for j in range(E['p'])))
    f = sum(float(a[k]) * E['b'][k] for k in range(E['p'])); tc = stats.t.isf(q, E['df'])
    c, w = tc * E['s'] * math.sqrt(h), tc * E['s'] * math.sqrt(1 + h)
    return [f, f - c, f + c, f - w, f + w]


def model(E): return [E['R2'], E['aR2'], E['s']]
def top(E):
    F = (E['b'][-1] / E['se'][-1]) ** 2
    return [F, stats.f.cdf(F, 1, E['df']), stats.f.sf(F, 1, E['df'])]
def ftest(E):
    F = (E['SSR'] / (E['p'] - 1)) / E['s'] ** 2
    return [F, stats.f.cdf(F, E['p'] - 1, E['df']), stats.f.sf(F, E['p'] - 1, E['df'])]
def tails(E, j): t = E['t'][j]; return [t, stats.t.cdf(t, E['df']), stats.t.sf(t, E['df']), 2 * stats.t.sf(abs(t), E['df'])]
def ci(E, j, q=0.025): tc = stats.t.isf(q, E['df']); return [E['b'][j] - tc * E['se'][j], E['b'][j] + tc * E['se'][j]]
def point(E, i): return [E['fit'][i - 1], E['res'][i - 1], E['lev'][i - 1], E['cook'][i - 1]]


G = {d: exact(GD, [GH], d) for d in (1, 2, 3, 4, 5)}
print('--- Galileo\'s ramp (verify/round26/vc/start_*, curve_*)')
line('start_chart_line: degree 1: R^2, adjusted R^2, s', ('0.9264', '0.9116', '33.68'), model(G[1]))
line('   at x = 550: fit; band for the mean; band for one y', ('453.0', '419.7', '486.3', '360.3', '545.8'), at(G[1], 550))
line('curve_degree_2: R^2, adjusted R^2, s', ('0.9903', '0.9855', '13.64'), model(G[2]))
line('   at x = 550: fit and both bands', ('485.5', '462.7', '508.3', '441.3', '529.7'), at(G[2], 550))
line('   the note: adding x^2, F(1, 4), below, above', ('26.49', '0.9932', '0.0068'), top(G[2]))
line('curve_degree_3: R^2, adjusted R^2, s', ('0.9994', '0.9987', '4.011'), model(G[3]))
line('   at x = 550: fit and both bands', ('483.7', '476.0', '491.4', '468.8', '498.6'), at(G[3], 550))
line('   the note: adding x^3, F(1, 3), below, above', ('43.26', '0.9928', '0.0072'), top(G[3]))
line('curve_degree_2_back: the note: top term x^2', ('26.49', '0.9932', '0.0068'), top(G[2]))
line('curve_degree_4_from_model: R^2, adjusted R^2, s', ('0.9998', '0.9995', '2.523'), model(G[4]))
line('   at x = 550: fit and both bands', ('480.8', '472.4', '489.3', '467.1', '494.6'), at(G[4], 550))
for d, seen in ((1, ('0.9264', '0.9116', '33.68', '62.91', '0.9995', '0.0005')), (2, ('0.9903', '0.9855', '13.64', '26.49', '0.9932', '0.0068')),
                (3, ('0.9994', '0.9987', '4.011', '43.26', '0.9928', '0.0072')), (4, ('0.9998', '0.9995', '2.523', '5.580', '0.8580', '0.1420')),
                (5, ('1.0000', '0.9998', '1.709', '3.360', '0.6821', '0.3179'))):
    line('curve_model_curve: degree %d: R^2, adj, s; F for its top term, below, above' % d, seen, model(G[d]) + top(G[d]))
E = G[3]
line('curve_coefs_cubic: b for const, x, x^2, x^3', ('155.8', '1.115', '−0.001245', '5.477E−7'), E['b'])
line('   their SEs', ('8.326', '0.06567', '1.384E−4', '8.327E−8'), E['se'])
line('   95% intervals', ('129.3', '182.3', '0.906', '1.324', '−0.001685', '−0.000804', '2.827E−7', '8.127E−7'), ci(E, 0) + ci(E, 1) + ci(E, 2) + ci(E, 3))
for j, seen in enumerate((('18.710', '0.9998', '0.0002', '0.0003'), ('16.983', '0.9998', '0.0002', '0.0004'), ('−8.994', '0.0015', '0.9985', '0.0029'), ('6.577', '0.9964', '0.0036', '0.0072'))):
    line('curve_tails_cubic: %s: t, below, above, two-sided p' % ('const', 'x', 'x^2', 'x^3')[j], seen, tails(E, j))
line('   all the terms: F(3, 3), below, above', ('1,595', '> 0.9999', '< 0.0001'), ftest(E))
line('curve_show_cubic: SS and MS of the model, of the error; total SS', ('76,974', '25,658', '48.25', '16.08', '77,022'), [E['SSR'], E['SSR'] / 3, E['SSE'], E['SSE'] / 3, E['SST']])
line('curve_point_3: point 3: fit, residual, leverage, Cook\'s D', ('495.1', '−0.08044', '0.4150', '1.220E−4'), point(E, 3))
line('curve_point_4: point 4: fit, residual, leverage, Cook\'s D', ('455.5', '−4.469', '0.3795', '0.3060'), point(E, 4))
line('curve_marker_300: at x = 300: fit and both 95% bands', ('393.1', '384.8', '401.4', '377.9', '408.3'), at(E, 300))
line('curve_level_99: at x = 300: fit and both 99% bands', ('393.1', '377.9', '408.3', '365.2', '421.1'), at(E, 300, 0.005))

print('--- Stack loss (examples_stackloss, _model_stackloss, _tails_stackloss)')
E = exact(list(SL.STACKLOSS), [list(SL.AIRFLOW), list(SL.WATERTEMP), list(SL.ACIDCONC)])
line('examples_stackloss: R^2, adjusted R^2, s', ('0.9136', '0.8983', '3.243'), model(E))
line('examples_model_stackloss: b and SE of air, water, acid', ('0.7156', '0.1349', '1.295', '0.3680', '−0.1521', '0.1563'),
     [E['b'][1], E['se'][1], E['b'][2], E['se'][2], E['b'][3], E['se'][3]])
for j, seen in enumerate((('−3.356', '0.0019', '0.9981', '0.0038'), ('5.307', '> 0.9999', '< 0.0001', '0.0001'), ('3.520', '0.9987', '0.0013', '0.0026'), ('−0.973', '0.1720', '0.8280', '0.3440'))):
    line('examples_tails_stackloss: %s: t(17), below, above, two-sided p' % ('const', 'air', 'water', 'acid')[j], seen, tails(E, j))
line('   all the terms: F(3, 17), below, above', ('59.90', '> 0.9999', '< 0.0001'), ftest(E))

print('--- State crime, 2009 (examples_statecrime, _dc_poverty, _model_single_in, _dc_single, _coefs_statecrime2, _statecrime_curve)')
E1 = exact(list(SC.violent), [list(SC.poverty)]); E2 = exact(list(SC.violent), [list(SC.poverty), list(SC.single)])
line('examples_statecrime: poverty alone: R^2, adjusted R^2, s', ('0.1315', '0.1138', '195.8'), model(E1))
line('examples_dc_poverty: the District of Columbia: fit, residual, leverage, Cook\'s D', ('521.7', '827.2', '0.0623', '0.6322'), point(E1, 9))
line('examples_model_single_in: R^2, adjusted R^2, s', ('0.6553', '0.6410', '124.6'), model(E2))
line('   poverty: b, SE, t(48), below, above', ('−3.192', '6.515', '−0.490', '0.3132', '0.6868'), E2['b'][1:2] + E2['se'][1:2] + tails(E2, 1)[:3])
line('   single: b, SE, t(48), below, above', ('36.16', '4.234', '8.541', '> 0.9999', '< 0.0001'), E2['b'][2:3] + E2['se'][2:3] + tails(E2, 2)[:3])
line('examples_dc_single: the District of Columbia: fit, residual, leverage, Cook\'s D', ('1,222', '127.0', '0.4949', '0.6715'), point(E2, 9))
line('examples_coefs_statecrime2: const b, SE; the three 95% intervals', ('−455.0', '101.6', '−659.3', '−250.7', '−16.29', '9.91', '27.65', '44.67'),
     [E2['b'][0], E2['se'][0]] + ci(E2, 0) + ci(E2, 1) + ci(E2, 2))
line('examples_statecrime_curve: a straight line on poverty at x = 15.2: fit, bands', ('444.1', '384.0', '504.2', '46.0', '842.2'), at(exact(list(SC.violent), [list(SC.poverty)], 1), 15.2))

print('--- The lists that RgSeed_beta1 put into C1-C9 (lists_*)')
C = DATA
E = exact(C['C5'], [C['C6']], 1)
line('lists_own_curve: C5 on C6, a straight line: R^2, adj, s', ('0.7266', '0.6924', '0.8734'), model(E))
line('   at x = 6.00: fit and both bands', ('7.234', '6.595', '7.873', '5.121', '9.347'), at(E, 6))
E = exact(C['C5'], [C['C6']], 2)
line('lists_own_quadratic: R^2, adj, s', ('0.9831', '0.9783', '0.2318'), model(E))
line('   at x = 6.00: fit and both bands', ('8.090', '7.828', '8.353', '7.483', '8.698'), at(E, 6))
line('   the note: adding x^2, F(1, 7), below, above', ('106.5', '> 0.9999', '< 0.0001'), top(E))
for d, seen in ((1, ('0.7266', '0.6924', '0.8734', '21.26', '0.9983', '0.0017')), (2, ('0.9831', '0.9783', '0.2318', '106.5', '> 0.9999', '< 0.0001')),
                (3, ('0.9849', '0.9773', '0.2374', '0.6782', '0.5583', '0.4417')), (4, ('0.9849', '0.9728', '0.2596', '0.01552', '0.0943', '0.9057')),
                (5, ('0.9853', '0.9668', '0.2869', '0.09517', '0.2269', '0.7731'))):
    E = exact(C['C5'], [C['C6']], d)
    line('lists_model_own: degree %d: R^2, adj, s; F for its top term, below, above' % d, seen, model(E) + top(E))
E = exact(C['C9'], [C['C6']], 1)
line('lists_perfect_line: C9 (= C6 squared) on C6, a straight line: R^2, adj, s', ('0.9555', '0.9499', '8.106'), model(E))
line('   at x = 6.00: fit and both bands', ('44.21', '38.28', '50.13', '24.59', '63.82'), at(E, 6))
line('lists_perfect: degree 2 passes through every point: R^2, adj, s; the fit at 6 and its bands', ('1.0000', '1.0000', '0', '36.00', '36.00', '36.00', '36.00', '36.00'),
     model(exact(C['C9'], [C['C6']], 2)) + at(exact(C['C9'], [C['C6']], 2), 6))
E = exact(C['C1'], [C['C2'], C['C3'], C['C4']])
line('lists_own_three: C1 on C2, C3 and C4: R^2, adj, s', ('0.9984', '0.9978', '0.4584'), model(E))
line('lists_coefs_own3: b of const, C2, C3, C4', ('1.677', '2.984', '1.818', '−0.05236'), E['b'])
line('   their SEs', ('3.384', '0.4776', '0.2040', '0.1583'), E['se'])
line('   95% intervals', ('−6.128', '9.481', '1.882', '4.085', '1.347', '2.288', '−0.4175', '0.3128'), ci(E, 0) + ci(E, 1) + ci(E, 2) + ci(E, 3))
for j, seen in enumerate((('0.495', '0.6832', '0.3168', '0.6336'), ('6.248', '0.9999', '0.0001', '0.0002'), ('8.909', '> 0.9999', '< 0.0001', '< 0.0001'), ('−0.331', '0.3747', '0.6253', '0.7494'))):
    line('lists_tails_own3: %s: t(8), below, above, two-sided p' % ('const', 'C2', 'C3', 'C4')[j], seen, tails(E, j))
line('   all the terms: F(3, 8), below, above', ('1,635', '> 0.9999', '< 0.0001'), ftest(E))
line('quit_returned_box: the line RegressLab returned: R^2', ('0.9984',), [E['R2']])
print('\n%d lines, %d differ' % (nlines[0], bad[0]))
