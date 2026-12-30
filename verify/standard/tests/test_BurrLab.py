#!/usr/bin/env python3
"""test_BurrLab.py -- the four-point standard, BurrLab: the unusual entries of every form, menu, key and list, against R and closed forms.
The runner works with 12 digits here (prec), as the calculator's Home arithmetic does.  The program's own MicroPython text is run by this Python
through a small stand-in for hpprime, so both fit engines are tried; the CAS and MicroPython itself are not here."""
from kit_play import *
import math, random, re, types
import numpy as np
from math import log, exp, log1p, expm1, lgamma
M = Many('BurrLab', mute=('bu_Fit',)); M.p.prec = True; t = Tally(); f = lambda n, *a: M.p.ns['f_' + n.upper()](*a)
OPEN = [K(30)]; MINE = OPEN + [P(3), P(5)]; E_ = K(4); LT, RT, UP, DN, PLUS, MINUS, ZERO = K(7), K(8), K(2), K(12), K(50), K(45), K(47)
cut = {}
def shot(s, o=Play.shot):
    "beside the overlaps that the runner notes: a text cut by its own width, past the right edge, or running into the last line"
    for _, x, X, y, fo, c, wd, ln in visible(s.cur.get('G0', [])):
        w = tw(x, fo)
        if wd and w > wd + 2 or X + w > 321 or 206 < y < 214: cut[(ln, str(x)[:30])] = (round(w), wd, X, y)
    return o(s)
type(M.p).shot = shot
words = lambda r, k=-1: ' '.join(str(x) for x in r.shots[k])
clean = lambda r: r.err is None and not r.overs and not cut
# ---- the data sets, each with R's answers: optim from 180 starts (reltol 1e-15) over ln C in [-4, 7] and ln S within 6 of the data; 'inner' is the best
# maximum inside that range; rivals: dexp, dlnorm, dweibull, dgamma, Lomax by optimize; ln L of Exponential, Lognormal, Weibull, Gamma, Lomax
D = {
 'five values, 1 to 5': ([1, 2, 3, 4, 5], 1, (-8.67109379928, 2.29380667071, None, None), (-10.4930614433, -9.05768385057, -8.67109379928, -8.83430383617, -10.4930614433)),
 'five values, four of them equal': ([2, 2, 2, 2, 3], 2, (3.39900374264, 1096.633, .0107239264538, 1.99215600345), (-8.94228680182, -1.87083773897, -2.9938797534, -2.07731674524, -8.94228680182)),
 'a floor with ties and a long tail': ([1, 1, 1, 2, 3, 10, 50, 400], 2, (-26.5050690771, 1096.633, .000519374608, .994016719), (-40.5522140339, -31.1013825928, -32.5093733838, -33.6198732702, -30.7080248764)),
 'one far-out value': ([3.1, 4.5, 2.2, 5.9, 3.7, 4.1, 6.6, 2.9, 5.2, 4.8, 3.3, 900], 0, (-35.2729299389, 10.0077685116, .106082699913, 2.49490544889), (-64.4118359247, -44.183472576, -48.7879627118, -52.2327175605, -42.9322987993)),
 'values near 1,000,000': ([1181303, 221833, 901200, 2541000, 3100500, 640210, 1504400, 795900, 10903808, 1320000, 455000, 1980000], 0, (-185.064493969, 2.18897985009, .693123110868, 942227.019923), (-186.852618474, -185.228535767, -186.843411023, -186.810453069, -186.464214259)),
 'values near 0.0001': ([.00012, .00009, .00031, .00018, .00007, .00015, .00011, .00045, .00013, .00021, .0009, .00016], 0, (92.084934314, 5.89581238258, .254578260946, 9.86152062835e-05), (88.0184596155, 90.8673831016, 88.6549571991, 89.2701290934, 88.0184596155)),
 'values within 1 percent of one another': ([100.31, 100.52, 100.44, 100.97, 100.61, 100.58, 100.49, 100.73, 100.55, 100.66, 100.38, 100.57], 3, (4.96165042063, 1096.633, .849994, 100.534053986), (-67.3299497261, 4.62965741544, None, 4.62697896455, -67.3299497261)),
 'values within 2 percent of one another, a best fit inside': ([50.213, 50.258, 50.773, 50.329, 50.296, 50.073], 0, (1.7404982, 950.9606, .28356835, 50.1574244), (None, None, -.5624689, None, None)),
 'a tail heavier than any mean': ([.4, 95, 1.2, .8, 2.5, 1700, 7.1, .9, 3.3, 24, 1.6, 410, .5, 5.8, 13, 60000], 2, (-74.7734164175, 1096.633, .000270006733853, .398020495), (-148.265339091, -80.6322948634, -84.2961873882, -89.350386606, -77.9745717755)),
 'the smallest and the largest value allowed': ([.000001, .5, 3, 200, 7, 40, 1e9], 0, (-43.6332298579, .232067854514, .72560407862, 1.36362098953), (-138.441491569, -43.8717489482, -44.6843399048, -46.0696676161, -45.5483917309)),
 'eight values from 1,000,000 to 1,000,007': ([1000000 + i for i in range(8)], 3, None, (-118.524084, -17.9845, None, None, None))}
def lnL(d, C, k, S):
    z = C * (np.log(d) - log(S)); return float((log(C) + log(k) - np.log(d) + z - (k + 1) * np.logaddexp(0, z)).sum())
def ses(d, C, k, S):
    "standard errors from the observed information, by central differences of 0.05 percent"
    p = [C, k, S]; h = [5e-4 * x for x in p]; F = lambda i, a, j, b: lnL(d, *[p[m] + (a * h[m] if m == i else 0) + (b * h[m] if m == j else 0) for m in range(3)])
    H = [[-(F(i, 1, j, 1) - F(i, 1, j, -1) - F(i, -1, j, 1) + F(i, -1, j, -1)) / (4 * h[i] * h[j]) for j in range(3)] for i in range(3)]; return np.sqrt(np.diag(np.linalg.inv(np.array(H))))
def ad(d, C, k, S):
    d = sorted(d); n = len(d); sf = [-k * float(np.logaddexp(0, C * (log(x) - log(S)))) for x in d]; return -n - sum((2 * i + 1) * (log(-expm1(sf[i])) + sf[n - 1 - i]) for i in range(n)) / n
def num(s): return float(s.replace(',', '').rstrip('.;'))
def shows(v, w, tol=None):
    "is a printed number the rounding of v, to the digits printed?"
    s = w.replace(',', '').rstrip('.;'); m = re.match(r'^(-?\d+)(?:\.(\d+))?(?:E([+-]?\d+))?$', s)
    if not m: return False
    u = 10.0 ** (int(m[3] or 0) - len(m[2] or '')); return abs(float(s) - v) <= .501 * u + 1e-9 * abs(v) + (tol or 0)
PAGES = [SOFT(1), E_, SOFT(2), PLUS, E_, SOFT(3), LT, LT, TAP(200, 90), E_, SOFT(4), E_, SOFT(5), E_, SOFT(6), SOFT(1), E_, SOFT(2), E_, SOFT(3), LT, RT, E_, SOFT(4), UP, PLUS, E_, E_]
for nm, (d, flag, want, riv) in D.items():
    cut.clear(); M.p.H.clear(); r = M.run(MINE + [K(30)] + PAGES + [P(4)] + [E_] + [P(6), E_, P(2), SOFT(5)] + [K(99)] * 9 + [E_, P(0)], home={'D1': list(d)}); G = r.G; bad = []; n = len(d)
    if G['BUFLAG'] != flag: bad.append(('kind of fit', G['BUFLAG']))
    if want:
        L, C, k, S = want
        if abs(G['BUFLL'] - L) > 1e-5 * (1 + abs(L)) or not near(G['BUFC'], C, 1e-4) or k and not (near(G['BUFK'], k, 1e-3) and near(G['BUFS'], S, 1e-3)): bad.append(('C, K, S, ln L', G['BUFC'], G['BUFK'], G['BUFS'], G['BUFLL']))
    for i, v in enumerate(riv):
        if v is not None and not (G['BURVOK'][i] and abs(G['BURVL'][i] - v) <= (2e-4 if i == 3 else 2e-5) * (1 + abs(v))): bad.append(('rival', i, G['BURVL'][i], v))
    if riv[2] is None and G['BURVOK'][2]: bad.append('a Weibull fit outside its range')
    p1 = next(x for x in map(' '.join, ([str(y) for y in s] for s in r.shots)) if x.startswith('Burr XII fit')); tb = next(x for x in map(' '.join, ([str(y) for y in s] for s in r.shots)) if x.startswith('AIC table'))
    c = [G['BUFC'], G['BUFK'], G['BUFS']]; A = {'Burr XII': 6 - 2 * G['BUFLL']}
    for i, m in enumerate(('Exponential', 'Lognormal', 'Weibull', 'Gamma', 'Lomax')):
        if G['BURVOK'][i]: A[m] = 2 * (1 if i == 0 else 2) - 2 * G['BURVL'][i]
    if not shows(A['Burr XII'], re.search(r'AIC = (\S+)', p1)[1]) or not shows(3 * log(n) - 2 * G['BUFLL'], re.search(r'BIC = (\S+)', p1)[1]) or not shows(ad(d, *c), re.search(r'A² = (\S+)', p1)[1], 2e-3 if flag else 0): bad.append(('AIC, BIC, A2', p1, ad(d, *c)))
    lo = min(A.values())
    for m, a in A.items():
        x = re.search(re.escape(m) + r' \d (\S+) (\S+) (best|\+\S+)', tb)
        if not x or not shows(a, x[2]) or (x[3] == 'best') != (a - lo < 1e-4) or x[3] != 'best' and not shows(a - lo, x[3][1:]) or abs(num(x[2]) - ((3 if m[0] == 'B' else 1 if m[0] == 'E' else 2) * 2 - 2 * num(x[1]))) > .0151: bad.append(('table', m, x and x[0]))
    if flag == 0:
        se = ses(d, *c); q = [float(np.quantile(d, 0))]; me = f('bu_Median', *c)
        if not G['BUSEOK'] or not all(near(a, b, .03) for a, b in zip((G['BUSE1'], G['BUSE2'], G['BUSE3']), se)): bad.append(('SE', G['BUSE1'], G['BUSE2'], G['BUSE3'], list(se)))
        if not near(me, c[2] * (2 ** (1 / c[1]) - 1) ** (1 / c[0]), 1e-7): bad.append(('median', me))
        if (c[0] * c[1] > 1) == ('mean: none' in p1) or (c[0] * c[1] > 2) == ('SD: none' in p1): bad.append(('mean and SD', p1))
    if flag == 1 and not ('WEIBULL LIMIT' in p1 and 'beats it by exactly 2' in tb and abs(A['Burr XII'] - A['Weibull'] - 2) < 1e-9 and near(c[2] * c[1] ** (-1 / c[0]), G['BURV2'][2], 1e-8)): bad.append('the limit is not the Weibull of the table')
    if flag == 2 and not ('PARETO limit' in p1 and c[2] <= min(d)): bad.append('Pareto words')
    if flag == 3 and not ('do not use these numbers' in p1 and 'do not compare its row' in tb and any('no best fit: no Pareto line' in str(x) for s in r.shots for x in s)): bad.append('no warning')
    if not clean(r): bad.append((r.err, r.overs, dict(cut)))
    t.ok('1 own data, %s: C, K, S, ln L, five rivals, A2, AIC as in R; every page and picture' % nm, not bad, bad[:3], n=len(PAGES) + 8)
# ---- the four presets, with each engine; R (optim): BJS C 10.8403, K 0.898092, S 150.138; Rossi the Weibull 2.04668, 32.2441; Danish 300 C 1.18294, K 1.07898, S 0.825444 (fit 1.183, 1.079, 0.825)
def bridge(p):
    "the program's own MicroPython text, run here; the stand-in for hpprime.eval sees only the exported BU_ names, as the Prime's does"
    src = re.search(r'(?ms)^#PYTHON bul\n(.*?)^#END', open(latest('BurrLab'), encoding='utf-8').read()).group(1); hp = types.ModuleType('hpprime'); G = p.G
    def ev(s):
        m = re.match(r'^(BU_\w+)\((\d+)\):=(.*)$', s)
        if m: G[m[1]][int(m[2]) - 1] = float(m[3]); return 0
        m = re.match(r'^(BU_\w+):="(.*)"$', s)
        if m: G[m[1]] = m[2]; return 0
        m = re.match(r'^SIZE\((BU_\w+)\)$', s)
        if m: return len(G[m[1]])
        m = re.match(r'^(BU_\w+)\((\d+)\)$', s)
        if m: return G[m[1]][int(m[2]) - 1]
        if re.match(r'^BU_\w+$', s): return G[s]
        raise ValueError(s)
    hp.eval = ev; hp.fillrect = lambda *a: 0; code = compile(src, 'bul', 'exec')
    def run(md):
        G['BU_JOB'] = md; G['BU_OUT'] = [-1] * 12
        if G['BUPYBAD'] == 1: return 0
        G['BU_PZ'] = ''; sys.modules['hpprime'] = hp
        try: exec(code, {'__name__': 'bul'})
        finally: sys.modules.pop('hpprime')
        return 0
    return run
own = M.p.ns['f_BU_PYRUN']; py = bridge(M.p)
def engine(e, pick, d=None, ev=()):
    M.p.ns['f_BU_PYRUN'] = py if e != 2 else own
    try: return M.run(OPEN + [P(3), P(8), P(e), P(3), P(pick), K(30)] + list(ev), home={'D1': d or []})
    finally: M.p.ns['f_BU_PYRUN'] = own
PRE = {1: ('BJS', 0, (10.8403, .898092, 150.138), -191.13745), 2: ('Rossi', 1, (2.04667526, None, None), -465.385191), 3: ('Danish 300', 0, (1.18294, 1.07898, .825444), -453.280901), 4: ('Danish 2,156 in bins', 0, (1.13755, 1.22762, 1.022565), -7060.897072)}
for i, (nm, flag, w, L) in PRE.items():
    cut.clear(); a, b, c = engine(2, i), engine(1, i), engine(4, i, ev=[SOFT(1), E_]); q = lambda r: (r.G['BUFC'], r.G['BUFK'], r.G['BUFS'])
    ok = all(r.G['BUFLAG'] == flag and abs(r.G['BUFLL'] - L) < 1e-5 * abs(L) and all(v is None or near(x, v, 2e-4) for x, v in zip(q(r), w)) and r.err is None for r in (a, b, c))
    t.ok('1 preset %s: C, K, S, ln L as in R by the PPL engine, the Python engine and both' % nm, ok and a.has('PPL (chosen)', -1) and b.has('MicroPython') and any('Py ' in str(x) for x in c.shots[-1]) and not cut, [q(a), q(b), a.G['BUFLAG'], b.G['BUFLAG'], cut], n=3)
bad = []
for nm, (d, flag, want, riv) in D.items():
    a, b = engine(2, 5, list(d)), engine(4, 5, list(d)); same = ' '.join(map(str, b.shots[-1]))
    if (a.G['BUFLAG'], b.G['BUFLAG']) != (flag, flag) or not near(a.G['BUFC'], b.G['BUFC'], 1e-4) or abs(a.G['BUFLL'] - b.G['BUFLL']) > 1e-5 * (1 + abs(b.G['BUFLL'])) or 'Python failed' in same: bad.append((nm, a.G['BUFLAG'], b.G['BUFLAG'], a.G['BUFC'], b.G['BUFC'], b.G['BUCMP']))
t.ok('1 the eleven own data sets give the same fit by the two engines', not bad, bad, n=22)
# ---- a sweep of random lists against a search of the whole range written here: never above the true maximum, and never below the Weibull's or the lognormal-free limit
random.seed(11); bad = []; low = 0
def prof(lx, a, b):
    z = exp(a) * (lx - b); T = float(np.logaddexp(0, z).sum()); n = len(lx)
    return -1e300 if T <= n * 1e-10 else n * a + n * log(n / T) - float(lx.sum()) + float(z.sum()) - (n / T + 1) * T
for q in range(36):
    n = random.choice((5, 6, 9, 15, 30)); kind = q % 6; u = [random.random() for _ in range(n)]
    d = [[round(-log(x) * 10, 2) + .01 for x in u], [round(((1 - x) ** -2 - 1) * 10, 3) + .001 for x in u], [round(50 + x, 3) for x in u], [random.choice((1, 2, 3, 4)) for x in u], [round(.0001 * (1 + x), 7) for x in u], [round(exp(random.gauss(3, 1)), 3) for x in u]][kind]
    if max(d) <= min(d): continue
    G = M.run(MINE + [K(30)], home={'D1': d}).G; lx = np.log(np.array(d, float)); lo, hi = lx.min() - 6, lx.max() + 6; b = (-1e300, 0, 0)
    for a in np.linspace(-3.9, 7, 34):
        for s in np.linspace(lo, hi, 49): b = max(b, (prof(lx, a, s), a, s))
    da, ds = .3, (hi - lo) / 48
    while max(da, ds) > 1e-7:
        c = max([b] + [(prof(lx, a, s), a, s) for a, s in ((min(7, b[1] + da), b[2]), (b[1] - da, b[2]), (b[1], min(hi, b[2] + ds)), (b[1], max(lo, b[2] - ds)))]); da, ds = (da, ds) if c > b else (da / 2, ds / 2); b = c
    top = max(b[0], G['BURVL'][2] if G['BURVOK'][2] else -1e300); e = G['BUFLL'] - top
    if e > 1e-3 or G['BURVOK'][2] and G['BUFLL'] < G['BURVL'][2] - 1e-6: bad.append((q, d, e))
    if e < -1e-3 and G['BUFLAG'] < 3: low += 1; bad += [(q, d, e, 'a missed best fit inside the range')] if b[1] < 6.99 else []
t.ok('1 36 random lists of 5 to 30 values: ln L is never above the true maximum nor below the Weibull limit; in at most 3 a higher ln L was missed, each at a curve cut off at the smallest value (help 4 says so)', not bad and low <= 3, [low, bad[:2]], n=36)
# ---- lists refused in words
for nm, d, w in (('no list', None, 'at least 5'), ('empty', [], 'at least 5'), ('1 value', [3], 'at least 5'), ('3 values', [1, 2, 3], 'at least 5'), ('4 values', [1, 2, 3, 4], 'at least 5'), ('all equal', [7] * 6, 'the same'), ('a zero', [0, 1, 2, 3, 4], 'must be positive'),
                 ('a negative value', [1, 2, -3, 4, 5], 'must be positive'), ('1,001 values', list(range(1, 1002)), 'At most 1,000'), ('a value of 1,000,000,001', [1, 2, 3, 4, 1000000001], '0.000001 to 1,000,000,000'), ('a value of 0.0000009', [1, 2, 3, 4, 9e-7], '0.000001 to 1,000,000,000')):
    r = M.run(MINE + [P(5), E_, P(0)], home={} if d is None else {'D1': d}); t.ok('1 own data, %s: refused in words, nothing is loaded' % nm, r.err is None and len(r.boxes) == 1 and w in r.boxes[0] and r.G['BUHAVE'] == 0, [r.err, r.boxes])
random.seed(4); big = [round(exp(random.gauss(2, 1)), 3) for _ in range(1000)]; cut.clear(); r = M.run(MINE + [K(30)] + [SOFT(3), E_, SOFT(4), E_, SOFT(2), E_], home={'D1': big}); G = r.G; lx = np.log(big); h = 1e-4
gr = [abs(prof(lx, log(G['BUFC']) + a, log(G['BUFS']) + b) - G['BUFLL']) for a, b in ((h, 0), (-h, 0), (0, h), (0, -h))]
t.ok('1 own data, 1,000 values, the largest size: a maximum (ln L of the lognormal and the gradient checked here), pages clean', clean(r) and G['BUN'] == 1000 and max(gr) < 1e-3 and abs(G['BURVL'][1] - (-lx.sum() - 1000 * log(lx.std()) - 500 * log(2 * math.pi) - 500)) < 1e-4, [r.err, gr, r.overs, cut])
# ---- the functions of a shape against closed forms (math.lgamma and exact powers), over the whole range of C, K and S
bad = []; k = 0
for C in (.2, .7, 1, 1.05, 2, 3.7, 12, 50):
    for Kk in (.2, .5, 1, 1.5, 4, 50, 128):
        for S in (.0001, .01, 1, 10, 1000, 1e6):
            for p in (1e-9, .001, .3, .5, .9, .995, .999999):
                x = S * expm1(-log1p(-p) / Kk) ** (1 / C)
                if not 1e-300 < x < 1e300: continue
                k += 1; z = C * log(x / S); sf = exp(-Kk * float(np.logaddexp(0, z))); pd = C * Kk / x * exp(z - (Kk + 1) * float(np.logaddexp(0, z)))
                if not (near(f('bu_Quant', p, C, Kk, S), x, 1e-7) and abs(f('bu_SF', x, C, Kk, S) - sf) < 1e-9 and near(f('bu_Pdf', x, C, Kk, S), pd, 1e-7) and near(f('bu_CDF', x, C, Kk, S), p, 1e-7) and near(f('bu_Haz', x, C, Kk, S), pd / sf, 1e-7)): bad.append((C, Kk, S, p, f('bu_Quant', p, C, Kk, S), x))
            for m in (1, 2, 3):
                w = 0 if Kk * C <= m * (1 + 1e-12) else S ** m * exp(log(Kk) + lgamma(Kk - m / C) + lgamma(1 + m / C) - lgamma(Kk + 1))
                if not near(f('bu_Mom', m, C, Kk, S), w, 1e-8) and w: bad.append(('moment', m, C, Kk, S, f('bu_Mom', m, C, Kk, S), w))
t.ok('1 %d values of x over 336 shapes, tails to 1 - 1E-6: quantile, P(X > x), P(X <= x), pdf, hazard; and three moments' % k, not bad, bad[:3], n=k)
# ---- How rare is this?: the form's ends, the steps, a tap, in words and numbers
G0 = lambda v: (1 + (v / 10) ** 2) ** -1.5                                  # the starting shape C 2, K 1.5, S 10
for v, ok in ((0, 0), (-3, 0), (10000, 1), (10001, 0), (.0001, 1), (25, 1), (7.664, 1), (3.5, 1), (300, 1), (None, None)):
    cut.clear(); r = M.run(OPEN + [P(5), SOFT(3), F(v)]); w = words(r); x = G0(v) if ok else .05; bad = []
    n1 = re.search(r'how unusual: (.*?) No data', w)[1]; pc = re.search(r'pctile (.*?);', w)[1]; sv = re.search(r'P\(X > x\) (.) (\S+)', w)
    if ok == 0 and not (r.boxes and 'above 0 and at most 10,000' in r.boxes[0]) or ok != 0 and r.boxes: bad.append(r.boxes)
    if not (sv[1] == '=' and shows(x, sv[2]) or sv[1] == '<' and x < 1e-4 or sv[1] == '>' and x > .9999): bad.append(sv[0])
    if not (shows(100 - 100 * x, pc) if pc[0] not in '<>' else (100 - 100 * x > 99.9 if pc[0] == '>' else 100 - 100 * x < .1)): bad.append(pc)
    N = 1 / x
    if n1 == 'more likely than not': bad += [n1] if x <= .5 else []
    else: bad += [n1] if abs(num(n1.split('in ')[1]) / N - 1) > .0501 else []
    t.ok('1 How rare is this?, x = %s: %s' % (v, 'the old value stays' if not ok else 'percentile and 1 in N'), not bad and clean(r) and r.formsq[-1][2] == ['Above 0, at most 10,000'], [bad, r.err, w[-160:]])
d = D['values near 1,000,000'][0]; r = M.run(MINE + [K(30), SOFT(6), SOFT(3), SOFT(3), F(10903808), SOFT(3), F(5e7), SOFT(3), F(2e9)], home={'D1': d})
t.ok('1 How rare is this? with values in the millions: the form takes the value it opens with, and names its higher end', r.err is None and len(r.boxes) == 1 and re.search('at most 1,000,000,000', r.boxes[0]) and r.has('x = 50,000,000'), [r.err, r.boxes, words(r)[-200:]], n=3)
bad = []; M.p.ns['f_BU_INIT'], ini = (lambda: (ini(), M.p.G.update(BUC=C, BUK=Kk, BUS=S))[0]), M.p.ns['f_BU_INIT']; SH = [(C, Kk, S) for C in (.2, 1, 1.05, 2, 50) for Kk in (.2, 1, 1.002, 1.9, 50) for S in (.01, 10, 1000)] + [(1.68, 1.7, .000169), (1.974, 1.0622, 1183921), (3, 1.0001, 1e9), (1.6, .62, 10), (.23, .73, 1.36), (12, .0226, 1.05)]
n = 0
for C, Kk, S in SH:
    KC = C * Kk; cut.clear()
    a, b, c, e = (M.run(OPEN + ev) for ev in ([P(1), SOFT(5)], [P(2), SOFT(5)], [P(5)] + [RT] * 3, [P(6)])); n += 4
    w = [words(a, -2), words(b, -2), words(c), words(e)]; g = 'and variance exist' if KC > 2 + 1e-9 else 'variance infinite' if KC > 1 + 1e-9 else 'NO mean'
    for r in (a, b, c, e):
        if r.err or r.overs or cut: bad.append((C, Kk, S, r.err, r.overs, dict(cut)))
    m = re.search(r'K×C = (\S+): (.*?)(?= [CBKL])', w[0]); v = num(m[1])
    if g not in w[0] or v != round(KC, 12) and (v > 2) != (KC > 2 + 1e-9) or not shows(KC, m[1]): bad.append((C, Kk, S, m[0]))
    if '= >' in w[0] or '= <' in w[0] or 'beyond range' in w[2]: bad.append((C, Kk, S, 'odd text', w[0][-120:]))
    for i in (1, 2, 3):                                                      # the moments page: C, K, S rounded as the page says
        rd = lambda q: round(q, 3 if q >= .09995 else 2 - math.floor(math.log10(q) + 1e-12)); c1, k1, s1 = rd(C), rd(Kk), rd(S); l = re.search(r'E\[X\^%d\](: does not exist| = S.*?\) = (\S+))' % i, w[3])
        if not l: bad.append((C, Kk, S, i, 'no line for this moment')); continue
        if (c1 * k1 <= i + 1e-9) != ('not exist' in l[1]): bad.append((C, Kk, S, i, l[0]))
        elif l[2] and not shows(s1 ** i * exp(log(k1) + lgamma(k1 - i / c1) + lgamma(1 + i / c1) - lgamma(k1 + 1)), l[2]): bad.append((C, Kk, S, i, l[0]))
t.ok('2 %d shapes, corners and K x C beside 1, 2 and 3: Explore, the Weibull steps, How rare and the moments page: words, numbers and layout' % len(SH), not bad, bad[:3], n=n)
# ---- the steps at the ends of C, K and S, and from a fitted value beyond them
bad = []
for nm, st, up, dn, top, bot, key in (('C', 1, .1, .1, 50, .2, 'BUC'), ('K', 2, .1, .1, 50, .2, 'BUK'), ('S', 3, None, None, 1000, .01, 'BUS')):
    for v in (bot, top, bot * 1.02, top * .9999, bot / 7, top * 7):
        C, Kk, S = [v if i == st else z for i, z in ((1, 2), (2, 1.5), (3, 10))]
        for page in (1, 2):
            for q in (1, -1):
                ev = [P(1), SOFT(st), UP if q > 0 else DN] if page == 1 else [P(2), [RT, UP, PLUS][st - 1] if q > 0 else [LT, DN, MINUS][st - 1]]; r = M.run(OPEN + ev); x = r.G[key]
                if r.err or (x - v) * q < -.0051 or q > 0 and x > max(top, v) + 1e-9 or q < 0 and x < min(bot, v) - 1e-9: bad.append((nm, v, page, q, x, r.err))
        for dx in (60, -60):                                                 # a drag of 60 pixels, and the finger lifted
            r = M.run(OPEN + [P(1), SOFT(st), TAP(150, 90), TAP(150 + dx, 90)]); x = r.G[key]
            if r.err or x > max(top, v) + 1e-9 or x < min(bot, v) - 1e-9: bad.append((nm, v, 'drag', dx, x, r.err))
t.ok('1 C, K and S stepped and dragged at and beyond their ends on both pages: they stop there, and never move the wrong way', not bad, bad[:4], n=108)
M.p.ns['f_BU_INIT'] = ini
# ---- the Weibull steps: "near" is true from K = 64 (largest gap between the two curves of P(X > x) under 0.005), "moving toward" before
gap = lambda k_: max(abs((1 + z / k_) ** -k_ - exp(-z)) for z in np.linspace(.01, 20, 4000)); t.ok('2 "near" and "moving toward": the largest gap to the Weibull is 0.21 at K = 1 and under 0.005 at K = 64', gap(1) > .2 and gap(32) > .005 and gap(64) < .005, [gap(1), gap(32), gap(64)], n=8)
# ---- the simulation
def sim(ev): return M.run(OPEN + [P(4)] + ev)
r = sim([SOFT(4), F(7)] + [K(99)] * 3); a = sim([SOFT(4), F(7), SOFT(5)] + [K(99)] * 3); b = sim([SOFT(4), F(8)] + [K(99)] * 3)
t.ok('1 the same seed twice gives the same run, another seed another', r.err is None and min(len(x.G['BUSIML']) for x in (r, a, b)) >= 100 and r.G['BUSIML'][:100] == a.G['BUSIML'][:100] != b.G['BUSIML'][:100], [len(r.G['BUSIML'])], n=3)
for v, ok in ((0, 1), (1, 1), (9999, 1), (10000, 0), (-1, 0), (2.5, 0), (None, None)):
    r = sim([SOFT(4), F(5), SOFT(4), F(v)]); w = 5 if ok != 1 else v; t.ok('1 the seed %s: %s' % (v, 'taken' if ok else 'refused in words, the old seed stays'), r.err is None and r.G['BUSEED'] == w and (len(r.boxes) == 1 and 'whole number up to 9,999' in r.boxes[0] if ok == 0 else not r.boxes), [r.G['BUSEED'], r.boxes])
bad = []
for nm, ev, n in (('1 value', [SOFT(1), E_], None), ('stopped early', [K(99)] * 5 + [E_], None), ('all 2,000', [PLUS] + [K(99)] * 30, 2000)):
    cut.clear(); r = sim(ev); G = r.G; L = G['BUSIML']; s = sorted(L); m = len(L); w = ' '.join(str(x) for q in r.shots for x in q); l = re.findall(r'n = (\S+) \(x\d+\): mean (\S+), median (\S+)', w)[-1]
    if r.err or cut or n and m != n or not near(G['BURUNM'][-1], sum(L) / m, 1e-9) or not near(G['BURUNMD'][-1], (s[(m - 1) // 2] + s[m // 2]) / 2, 1e-9) or n and not (shows(sum(L) / m, l[1]) and shows((s[999] + s[1000]) / 2, l[2])): bad.append((nm, r.err, m, l, cut))
t.ok('1 the simulation with one draw, stopped early and at its largest size: mean and median of the draws', not bad, bad, n=3)
L = sim([PLUS] + [K(99)] * 30).G['BUSIML']; e = max(abs((i + .5) / 2000 - (1 - G0(x))) for i, x in enumerate(sorted(L))); t.ok('1 2,000 draws follow the shape (largest gap of the two P(X <= x) under 0.036, the 1 percent point)', e < 1.63 / 2000 ** .5, e)
# ---- leaving menus and forms, old numbers, the line at Quit
r = M.run(OPEN + [P(0)]); t.ok('1 Esc at the first menu ends the program: no fit, and no ln L or AIC', r.err is None and 'no fit' in str(r.ret) and r.G['BU_LL'] == r.G['BU_AIC'] == 0, [r.ret])
r = M.run(OPEN + [P(3), P(0), P(3), P(7), P(3), P(8), P(0), P(5), K(30), P(0), E_, P(1), K(30), P(0), E_, P(2), K(30), P(0), E_, P(4), K(30), P(0), E_, P(0)])
t.ok('1 Esc at every other menu: back where the student was, and "No fit yet" in words', r.err is None and r.boxes == ['No fit yet: choose a data set first.'] and (r.G['BUC'], r.G['BUK'], r.G['BUS']) == (2, 1.5, 10), [r.err, r.boxes], n=8)
r = M.run(OPEN + [P(3), P(1), K(30), E_, P(3), P(2), E_, P(5), E_, P(0)]); t.ok('2 a second data set without a fit: no name, number or ln L of the first fit is left', r.err is None and 'no fit' in str(r.ret) and r.G['BU_LL'] == 0 and [w for w in map(lambda s: ' '.join(map(str, s)), r.shots) if 'How rare' in w and "no fit yet: the explorer's shape" in w and 'Rossi weeks' in w and 'BJS' not in w and 'of 114 above' in w] and r.G['BUFITOK'] == 0, [r.ret], n=3)
q = lambda i, d=None: str(M.run(OPEN + [P(3), P(i), K(30), E_, P(0)], home={'D1': d or []}).ret); a, b, c = q(1), q(2), q(5, D['a floor with ties and a long tail'][0])
t.ok('2 the line at Quit: the fit, or the limit in words', 'C = 10.84, K = 0.8981, S = 150.1' in a and 'Weibull limit of the Burr XII, k = 2.047, scale 32.24' in b and 'Pareto limit' in c, [a, b, c], n=3)
r = M.run(OPEN + [P(3), P(1), K(30), SOFT(6), SOFT(2)]); a = M.run(OPEN + [P(3), P(1)]); t.ok('2 the data page says that Enter fits only where Enter fits', r.has('Press any key or tap the screen to go back.') and not r.has('Press Enter to fit') and a.has('Press Enter to fit'), [words(r)[-60:]], n=2)
# ---- a fit stopped by Esc keeps nothing
N = Many('BurrLab'); N.p.prec = True; g = N.p.ns['f_BU_PROG']; N.p.ns['f_BU_PROG'] = lambda *a: (N.p.ev and N.p.ev[0] == E_ and setattr(N.p, 'pol', 40), g(*a))[1]; r = N.run(OPEN + [P(3), P(3), K(30), K(4), P(3), P(7), P(0)]); t.ok('1 Esc during a fit: nothing half-done is kept, in words', r.err is None and any('Fit stopped (Esc)' in x for x in r.boxes) and any('No fit yet' in x for x in r.boxes) and r.G['BUFITOK'] == 0, [r.err, r.boxes])
# ---- HP's published example (beta ver09, round 129): six failure times, a Weibull
HP = [34, 60, 75, 95, 119, 158]; lx = np.log(HP); ym = np.log(-np.log(1 - (np.arange(1, 7) - .3) / 6.4)); b_, a_ = np.polyfit(lx, ym, 1); th = exp(-a_ / b_)
g_ = lambda k: (np.power(HP, k) * lx).sum() / np.power(HP, k).sum() - 1 / k - lx.mean(); lo, hi = .5, 20.
for _ in range(80): lo, hi = ((lo + hi) / 2, hi) if g_((lo + hi) / 2) < 0 else (lo, (lo + hi) / 2)
lm = np.power(HP, lo).mean() ** (1 / lo); b1, b9 = (th * (-log(1 - q)) ** (1 / b_) for q in (.1, .9))
t.ok("1 HP's own numbers once more, a line through the median ranks: shape 1.953, scale 104.091, 10 and 90 percent points 32.887 and 159.539", (round(b_, 3), round(th, 3), round(b1, 3), round(b9, 3)) == (1.953, 104.091, 32.887, 159.539), [b_, th, b1, b9])
for e in (2, 1, 4):
    cut.clear(); r = engine(e, 6, ev=[K(30)]); w = next((' '.join(map(str, z)) for z in r.shots if any("HP's example: " in str(x) for x in z)), ''); fine = clean(r); z = engine(e, 6, ev=[K(30), E_, P(0)]); G = r.G
    t.ok("1 HP's example, engine %d: HP's answer, the same worked out here, and the maximum likelihood fit" % e, fine and all(x in w for x in ('Weibull with shape 1.953 and scale 104.091 hours', "in HP's way: shape 1.953, scale 104.091", 'by maximum likelihood: shape %.3f, scale %.2f' % (lo, lm), 'program IX-1, page 2: 34, 60, 75, 95, 119, and 158 hours')) and near(G['BUHPW'][0], b_, 1e-8) and near(G['BURV1'][2], lo, 1e-6) and G['BUFLAG'] == 1 and r.has("Burr XII fit: HP's 6 failure times", -1) and 'Weibull limit' in str(z.ret), [r.err, r.overs, cut, w, z.ret], n=2)
cut.clear(); r = M.run(OPEN + [P(3), P(6), E_, P(0)]); t.ok("1 HP's example left at its data page: nothing is fitted; the page names HP's three books", clean(r) and 'no fit' in str(r.ret) and all(x in ' '.join(words(r, k) for k in range(len(r.shots))) for x in ('HP 9100A/B Stat-Pac, Vol. I', 'HP-55 Statistics Programs (1974), page', 'HP-65 Stat Pac 2 (1975), page 31.')), [r.err, r.overs, cut, [words(r, k) for k in range(len(r.shots))][-2:]], n=2)
# ---- numbers in words
bad = [p for p in (.5, .4999, .4, .35, .2, .101, .0999, .05, .0285, 1e-3, 1e-7) if abs(num(f('bu_OneIn', p)[5:]) * p - 1) > .0501] + [p for p in (.501, .62, .99, 1) if f('bu_OneIn', p) != 'more likely than not'] + [p for p in (0, 1e-13) if 'beyond' not in f('bu_OneIn', p)]
t.ok('2 "1 in N" is within 5 percent of 1/p from 0.5 to 1E-7 (0.4 is 1 in 2.5), and "more likely than not" only above 0.5', not bad and f('bu_OneIn', .4) == '1 in 2.5', bad, n=17)
bad = [v for v in (1e-9, 1.5e-4, 9.4e-4, .00095, .00099951, .5, .99996, 9.9996, 99.996, 999.96, 1000, 123456.7, 1e12, 3.5e84) if not shows(v, f('bu_Num', v)) or abs(num(f('bu_Num', v)) / v - 1) > .053]; t.ok('2 every size of number is shown to two figures at least, never as 0', not bad, [(v, f('bu_Num', v)) for v in bad], n=14)
# ---- point 3: the choices are said on the help pages or where they act
cut.clear(); r = M.run(OPEN + [P(7)] + [RT] * 6); H = [' '.join(map(str, s)) for s in r.shots]; h = ' '.join(H)
for w in ('up to 2,000 values', 'seed of 1 to 9,999', 'C and K run from 0.2 to 50 and S from 0.01 to 1,000', '99.5 % of the distribution', '50 S', '1 part in 10,000', 'about 12 bins', '30 times the median', 'p = (i - 0.5)/n', '5 to 1,000 values', 'best of 18 starts', 'rounded to two figures'):
    t.ok('3 on a help page: "%s"' % w, w in h and not r.err)
bad = []
for q in range(6):
    p = M.run(OPEN + [P(7)] + [RT] * q); y = sorted({x[3] for x in p.cur['G0'] if x[0] == 'T'}); bad += [] if y[-1] - y[-2] >= 14 else [(q + 1, y[-3:])]
t.ok('3 on every help page the text ends at least 14 pixels above the line at the bottom (since beta ver07; found on the Virtual Calculator)', not bad, bad, n=6)
t.ok('3 the six help pages fit the screen', clean(r) and len({x[:20] for x in H if 'help' in x}) == 6, [r.overs, cut], n=6)
t.end()
