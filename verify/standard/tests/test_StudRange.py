"""test_StudRange.py: StudRange beta ver07 against points 1 to 3 of verify/standard/README.md.
Independent numbers: the studentized range by Gauss-Legendre integration (160 x 240 nodes), written for this test and checked below with R:
ptukey(3.5, 3, 12) = 0.9300045, qtukey(.995, 2, 100) = 4.059714, qtukey(.95, 20, 60) = 5.241200, qtukey(.99, 40, 30) = 7.022766.
The runner has no MicroPython, so every number on the pages here is the PPL engine's; round 126 added a section that runs the program's
MicroPython part by itself with the PC's Python."""
from kit_lab import *
import numpy as np, random
L = Lab('programs/StudRange_beta_ver11.txt', 'STUDRANGE', quiet=('sr_Cache', 'sr_Drain', 'sr_DrainT'))
_e = np.frompyfunc(lambda v: .5 * math.erfc(-v / 2 ** .5), 1, 1); Ph = lambda x: _e(x).astype(float)
z, w = np.polynomial.legendre.leggauss(160); z = z * 9; w = w * 9 * np.exp(-z * z / 2) / (2 * math.pi) ** .5; P0 = Ph(z); lg, lw = np.polynomial.legendre.leggauss(240)
def rngk(x, k): return k * ((Ph(z + np.asarray(x, float)[:, None]) - P0).clip(0, 1) ** (k - 1) * w).sum(1)
def cdf(q, k, v):
    if q <= 0: return 0.0
    if v == 0: return float(rngk([q], k)[0])
    a = -min(12, 13 / (2 * v) ** .5 + 36 / v); b = min(3, 13 / (2 * v) ** .5 + 1 / v); t = (lg + 1) / 2 * (b - a) + a; s = np.exp(t)
    return float((np.exp(math.log(2) + v / 2 * math.log(v / 2) - math.lgamma(v / 2) + v * t - v * s * s / 2) * lw * (b - a) / 2 * rngk(q * s, k)).sum())
def qc(al, k, v):
    a, b = 1e-4, 400.0
    for _ in range(45):
        c = (a * b) ** .5
        if cdf(c, k, v) < 1 - al: a = c
        else: b = c
    return (a * b) ** .5
C.ok('the reference itself, as in R', abs(cdf(3.5, 3, 12) - .9300045) < 1e-7 and all(abs(qc(*a) - r) < 1e-6 for a, r in (((.005, 2, 100), 4.059714), ((.05, 20, 60), 5.2412), ((.01, 40, 30), 7.022766))))
Q_ = [K(4), P(8)]; sg = lambda t, h: next((y[len(h):] for y in t if y.startswith(h)), None); num = lambda s: float(s.replace(',', '').replace('\u2212', '-'))
nu = lambda v: '\u221e' if v == 0 else fx(v, 0)
def dig(x): return fx(x, max(4, min(10, 3 - math.floor(math.log10(x)))))
def typed(x, d, m=6):
    while d < m and round(x, d) != x: d += 1
    return fx(x, d)
# ---- p-value from q ----
W = ('whole number from 1 to 1,000, or 0 for \u221e',); KB = ([1, 0, -3, 101, 2.5, 1000000, .0001], ('whole number from 2 to 100',)); VB = ([-1, .5, 2.5, 12.9, 1001, 1000000, .0001], W); st = lambda r: (r.G['EP_QPVAL'], r.G['EP_QCRIT'], r.G['EP_HSD'], r.G['SR_ENGINE'])
refusals(L, 'p-value', [P(1)], [3.5, 3, 12], {0: ([-1, -.0001, 100.1, 1000000], ('q must be from 0 to 100',)), 1: KB, 2: VB}, '', st, [K(4), P(8)], [P(8)])
worst = 0
for q, k, v in ((0, 2, 1000), (0, 3, 12), (.0001, 3, 12), (3.5, 3, 12), (3.123456, 4, 28), (100, 2, 3), (100, 100, 1000), (100, 3, 0), (40, 3, 12), (60, 20, 3), (100, 20, 3), (10, 87, 60), (60, 87, 3), (4, 100, 0), (4, 87, 0), (5.5, 100, 0), (3, 11, 80), (4.5, 20, 60), (3, 70, 60), (6, 40, 40), (5, 100, 101), (2.7718, 2, 0), (3.3145, 3, 0), (4, 10, 100), (4, 10, 101)):
    r = L.run([P(1), F(q, k, v)] + Q_); t = last(r); p = 1 - cdf(q, k, v); a = sg(t, 'P(Q \u2265 q) '); f = sg(t, 'F(q) '); ps = (lambda s, x: (x < 1.5e-5 and x < 1.000001 if s.startswith('<') else abs(num(s[2:]) - x) < 1.1e-5))
    worst = max(worst, abs(r.G['EP_QPVAL'] - p)); C.ok('p for q = %s, k = %d, df = %s: %s (reference %.7f)' % (q, k, nu(v), a, p), not r.err and not r.msgs and ps(a, p) and ps(f, 1 - p) and 'q = %s   k = %d   \u03bd = %s' % (typed(q, 4), k, nu(v)) in t and r.ret.split(', ')[3 if 'crit (' in r.ret else 1].startswith('p ') and a != '= 0.00000', '' if not r.err else r.err)
C.ok('  the largest error of these p-values', worst < 1e-5, worst)
for v in (1, 2): r = L.run([P(1), F(3.5, 3, v)] + Q_); t = last(r); C.ok('df = %d without Python: a sentence says that df = 3 is used, and the page shows df = 3 with its p' % v, 'This answer is for df = 3' in r.msgs[0] and '\u03bd = 3' in t[2] and abs(num(sg(t, 'P(Q \u2265 q) = ')) - (1 - cdf(3.5, 3, 3))) < 1.1e-5)
C.ok('Duncan\'s rule uses the k of the page', 'Duncan: compare p to 1-(1-\u03b1)^(k-1)' in t)
# ---- the critical value ----
AB = ([0, .0009, .2001, -.05, 1, 5], ('from 0.001 to 0.2',))
refusals(L, 'Critical value', [P(2)], [.05, 3, 12], {0: AB, 1: KB, 2: VB}, '', st, [K(4), P(8)], [P(8)])
def warn(al, k):
    if al < .005: return ('\u03b1 < 0.005', 8 if k > 10 else .1)
    if k > 40 and al < .05: return ('k > 40', 1)
    return ('k > 10', .2) if k > 10 else None
for al, k, v in ((.05, 3, 12), (.05, 2, 1000), (.05, 2, 0), (.2, 2, 3), (.001, 2, 3), (.001, 10, 3), (.001, 100, 3), (.001, 87, 3), (.2, 100, 0), (.05, 10, 100), (.05, 10, 101), (.05, 11, 60), (.01, 40, 3), (.01, 41, 3), (.01, 87, 3), (.049, 87, 4), (.05, 87, 4), (.005, 40, 3), (.00125, 3, 20), (.0125, 5, 1000), (.033333, 6, 7)):
    r = L.run([P(2), F(al, k, v)] + Q_); t = last(r); x = qc(al, k, v); a = num(sg(t, 'q crit = ')); wn = warn(al, k); b = wn[1] / 100 * x if wn else 3e-4
    C.ok('q crit for \u03b1 = %s, k = %d, df = %s: %s (reference %.4f)%s' % (al, k, nu(v), a, x, ', warned: up to %s %%' % wn[1] if wn else ''), not r.err and abs(a - x) <= b + 5.1e-5 and '\u03b1 = %s   k = %d   \u03bd = %s' % (typed(al, 4), k, nu(v)) in t and (any(wn[0] + ':' in y for y in t) and any('off by up to %s %%' % wn[1] in y for y in t) if wn else not any('PPL fallback' in y for y in t)) and '(k = %d, \u03bd = %s, \u03b1 = %s) = %s' % (k, nu(v), typed(al, 4), sg(t, 'q crit = ')) in r.ret, (round(a - x, 5), r.ret if r.err else ''))
f = lambda q: rngk([q], 2)[0]; C.ok('the critical values of known tables: 3.773 (3, 12), 3.314 (3, \u221e), 2.772 (2, \u221e)', all(abs(qc(.05, k, v) - x) < .0006 for k, v, x in ((3, 12, 3.773), (3, 0, 3.314), (2, 0, 2.772))))
# ---- Tukey HSD ----
refusals(L, 'Tukey HSD', [P(3)], [.05, 4, 8, 1, 0], {0: AB, 1: KB, 2: ([1, 0, -8, 1001, 8.5, 1000000], ('whole number from 2 to 1,000',)), 3: ([0, -1, 1e-13, 9e-7, 1000001], ('from 0.000001 to 1,000,000',)), 4: ([-1, .5, 12.9, 1001, 1000000], ('whole number from 1 to 1,000, or 0 to use k(m-1)',))}, '', st, [K(4), P(8)], [P(8)])
for al, k, m, ms, v in ((.05, 4, 8, 1, 0), (.05, 4, 8, .000001, 0), (.05, 4, 8, .00005, 28), (.05, 4, 8, 1000000, 28), (.05, 3, 5, 2.34567, 12), (.001, 2, 2, 1, 3), (.2, 100, 1000, .5, 0), (.05, 2, 1000, 1000000, 1000), (.05, 12, 10, .0123, 0), (.00125, 5, 10, 3, 45)):
    r = L.run([P(3), F(al, k, m, ms, v)] + Q_); t = last(r); vv = v or k * (m - 1); x = qc(al, k, vv); h = x * (ms / m) ** .5; wn = warn(al, k); q1 = num(sg(t, 'q crit = ')); hs = sg(t, 'HSD = q\u00b7\u221a(MSE/m) = '); H = num(hs); un = 10.0 ** -len(hs.split('.')[1]); tol = (wn[1] / 100 if wn else 3e-5) + 1e-4
    C.ok('HSD, \u03b1 %s, k %d, m %d, MSE %s, df %s: %s (reference %.7g)' % (al, k, m, ms, v or 'auto', hs, h), not r.err and abs(H - h) <= tol * h + un and '\u03b1 = %s  k = %d  m = %s  \u03bd = %s' % (typed(al, 4), k, fx(m, 0), fx(vv, 0)) in t and 'MSE = ' + dig(ms) in t and abs(q1 * (ms / m) ** .5 - H) <= 6e-5 * (ms / m) ** .5 + un and H > 0 and r.ret.count('HSD = ' + hs) == 1 and any('PPL fallback' in y for y in t) == bool(wn), r.err or '')
# ---- the yardstick ----
def yard(ms, m, means, picks, v=0, k=None):
    k = k or len(means); r = L.run([P(3), F(.05, k, m, ms, v), K(30), F(*means[:6])] + [q for p in picks for q in [K(7)] * 6 + [K(8)] * (p - 1) + [K(30)]] + [K(4), P(8)]); return r
H48 = qc(.05, 4, 28) / 8 ** .5
for nm, ms, m, me, pk in (('example', 1, 8, [10, 14, 12, 13.774], (1, 2)), ('equal means', 1, 8, [5, 5, 5, 5], (1, 3)), ('a difference 0.00004 above HSD', 1, 8, [0, round(H48 + 4e-5, 6), 1, 2], (1, 2)), ('a difference 0.000001 below HSD', 1, 8, [0, round(H48 - 2e-6, 6), 1, 2], (1, 2)), ('means at both ends', 1000000, 2, [-10000, 10000, 0, 1], (1, 2)), ('tiny', .000001, 8, [.0001, .0002, .0015, 0], (3, 4)), ('decimals', .01, 8, [10.1234, 10.123456, 99.99999, 100.12345], (1, 2)), ('two groups', 1, 8, [1, 9], (2, 1))):
    r = yard(ms, m, me, pk); t = last(r); h = num(sg(t, 'HSD = ').split(' (')[0]); s = next(y for y in t if y.startswith('|')); d = num(s.split('= ')[1].split(' ')[0]); T = r.G['EP_HSD']; true = abs(me[pk[0] - 1] - me[pk[1] - 1]); sig = true > T
    C.ok('yardstick, %s: "%s" beside HSD = %s: true, and true with the numbers shown' % (nm, s.replace(chr(57344), 'x'), h), not r.err and ('> HSD: significant' in s) == sig and (d > h) == sig and abs(d - true) < 1e-4 and all(any(y == '%s%d = %s' % (chr(57344), i + 1, typed(x, 3, 6 if abs(x) < 100 else 4)) for y in map(mi, t)) for i, x in enumerate(me)), [y for y in t if ' = ' in y][:3])
r = yard(1, 8, [10, 14, 12, 13.774], (2, 4)); C.ok('  the bar from the upper pair does not fit: the page says that it is cut off', 'HSD (cut off at the edge)' in last(r) and 'HSD' in txt(r, pages(r)[1]))
r = yard(1, 8, [1, 2, 3, 4, 5, 6], (1, 6), k=8); C.ok('  8 groups: the form says "First 6 of 8 group means"', any('First 6 of 8' in str(y) for y in r.forms) and not r.err)
Y = [P(3), F(.05, 4, 8, 1, 0), K(30)]
for i in range(4):
    for v in (10000.01, -10000.01, 1000000): q = [1, 2, 3, 4]; q[i] = v; r = L.run(Y + [F(*q), P(8)]); C.ok('yardstick, mean %d = %s: refused with the range' % (i + 1, v), 'from -10,000 to 10,000' in r.msgs[0] and not r.err)
r = L.run(Y + [CANCEL, P(8)]); C.ok('  Cancel at the means: back to the menu', not r.err and not r.msgs)
r = L.run(Y + [F(10, 14, 12, 13.774), TAP(500, 10), TAP(20 + int((14 - 9.68) / 4.64 * 280 * 1.0), 150), K(4), P(8)]); C.ok('  a tap beside the line picks nothing', not r.err)
# ---- the plot ----
def grid(q, k, v, ns):
    "sr_SRCDF once more with whole arrays, only to save time: the plots below need 65 values each"
    G = L.p.G; zn, zw, zc = (np.array(G[n], float) for n in ('GZN', 'GZW', 'GZC')); nr = lambda x: np.where(x > 0, k * ((Ph(zn + np.asarray(x, float)[:, None]) - zc).clip(0, None) ** (k - 1) * zw).sum(1), 0)
    if q <= 0: return 0
    if v == 0: return float(nr(np.array([q]))[0])
    j = np.arange(ns + 1); c = np.where(j % 2 == 1, 4.0, 2.0); c[0] = c[-1] = 1; lc = (1 - v / 2) * math.log(2) + v / 2 * math.log(v) - math.lgamma(v / 2)
    if v > 100: lo = max(1e-9, 1 - 12 / (2 * v) ** .5); h = (1 + 12 / (2 * v) ** .5 - lo) / ns; s = lo + j * h; d = 1
    else: lo = 1e-3; h = ((1 + 9 / v ** .5) ** .5 - lo) / ns; u = lo + j * h; s = u * u; d = 2 * u
    return min(1, float((c * np.exp(lc + (v - 1) * np.log(s) - v * s * s / 2) * d * nr(q * s)).sum() * h / 3))
slow = L.p.ns['f_SR_SRCDF']; L.fresh(); L.f('sr_BuildZ', 32); w0 = max(abs(slow(q, k, v, 64) - grid(q, k, v, 64)) for q in (.3, 3.5, 9) for k in (2, 3, 10, 20) for v in (3, 12, 100, 101, 1000, 0))
C.ok('72 values of the program\'s own F(q) against the quick copy that the plots below use: largest difference', w0 < 1e-11, w0); L.p.ns['f_SR_SRCDF'] = grid
PL = lambda *a: [P(4), F(*a)]; LV = [K(4), P(8)]
refusals(L, 'Plot', [P(4)], [3, 12, 3.5], {0: ([1, 21, 0, -3, 2.5, 1000000], ('whole number from 2 to 20',)), 1: VB, 2: ([-1, 60.1, 1000000], ('from 0 to 60',))}, '', st, [K(4), P(8)], [P(8)])
def head(t): b = next(y for y in t if y.startswith('\u03b1 = ')); a = next((y for y in t if y.startswith('q obs = ')), ''); return b, a
def plotok(r, al, k, v, q):
    b, a = head(last(r)); x = qc(al, k, v); p = 1 - cdf(q, k, v); m = b.split('crit ')[1]; g = 'k = %d   \u03bd = %s' % (k, nu(v)) in last(r) and b.startswith('\u03b1 = %s   ' % typed(al, 3))
    g = g and (abs(num(m[2:]) - x) < .012 * x if m[0] == '=' else x > num(m[2:]) * .98)
    if q > 0: s = a.split('   p ')[1]; g = g and 'q obs = %s' % fx(q, 3) in a and (p < 1.2e-4 if s[0] == '<' else abs(num(s[2:]) - p) < .0008)
    return g and (q > 0 or a == '') and not r.err, (b, a, round(x, 3), round(p, 5))
for k, v, q in ((3, 12, 3.5), (2, 1000, 0), (20, 3, 60), (20, 1000, 5), (2, 3, 0), (3, 0, 3.3145), (10, 60, 4.6), (20, 60, 5.2412), (2, 0, 60)): g, d = plotok(L.run(PL(k, v, q) + LV), .05, k, v, q); C.ok('plot, k = %d, df = %s, q obs = %s: q crit within 1.2 %%, p within 0.0008 (help 5/5: "close but not exact")' % (k, nu(v), q), g, d)
for al in (.001, .2, .0125, .00125, .033333): g, d = plotok(L.run(PL(3, 12, 3.5) + [K(30), P(1), F(al)] + LV), al, 3, 12, 3.5); C.ok('  \u03b1 typed %s on the plot: shown and used as typed' % al, g, d)
for al in (0, .0009, .2001, -1, 5): r = L.run(PL(3, 12, 3.5) + [K(30), P(1), F(al)] + LV); C.ok('  \u03b1 = %s on the plot: refused with the range, the plot as before' % al, 'from 0.001 to 0.2' in r.msgs[0] and plotok(r, .05, 3, 12, 3.5)[0])
for v in (-1, .5, 12.9, 1001): r = L.run(PL(3, 12, 3.5) + [K(30), P(4), F(v)] + LV); C.ok('  df = %s on the plot: refused, the plot as before' % v, 'whole number from 1 to 1,000' in r.msgs[0] and plotok(r, .05, 3, 12, 3.5)[0])
for k in (1, 21, 2.5, 0): r = L.run(PL(3, 12, 3.5) + [K(30), P(3), F(k)] + LV); C.ok('  k = %s on the plot: refused, the plot as before' % k, 'whole number from 2 to 20' in r.msgs[0] and plotok(r, .05, 3, 12, 3.5)[0])
for nm, ev, a in (('+ twice', [K(50), K(50)], (.05, 5, 12, 3.5)), ('\u2212 three times (stops at 2)', [K(45)] * 3, (.05, 2, 12, 3.5)), ('+ at k = 20', None, (.05, 20, 12, 3.5)), ('a new df', [S(5), F(60)], (.05, 3, 60, 3.5)), ('Up twice', [K(2), K(2)], (.01, 3, 12, 3.5)), ('Up six times (stops at .005)', [K(2)] * 6, (.005, 3, 12, 3.5)), ('Down three times (stops at .10)', [K(12)] * 3, (.1, 3, 12, 3.5)), ('Right (a step)', [K(8)], (.05, 3, 12, 3.6)), ('a typed \u03b1, then Up', [K(30), P(1), F(.03), K(2)], (.025, 3, 12, 3.5)), ('Cancel at the menu, \u03b1, k and df', [K(30), NOPICK, K(30), P(1), CANCEL, K(30), P(3), CANCEL, S(5), CANCEL], (.05, 3, 12, 3.5))):
    r = L.run(PL(3 if ev else 20, 12, 3.5) + (ev or [K(50)]) + LV); g, d = plotok(r, *a); C.ok('  %s: the plot is all new, no old number' % nm, g, d)
r = L.run(PL(3, 12, 3.5) + [K(47)] + LV); b, a = head(last(r)); C.ok('  0: q obs = q crit, and then p = \u03b1', a.split('   ')[0].split('= ')[1] == b.split('crit = ')[1] and 'p = 0.0500' in a, (a, b))
D_ = lambda k, x, y: ('key', [k, x, y])
for y, al in ((58, .001), (60, .014), (72, .099), (100, .2), (200, .2)): r = L.run(PL(3, 12, 3.5) + [D_(0, 288, y)] + LV); b, a = head(last(r)); C.ok('  the right edge dragged to y = %d: \u03b1 = %s, inside 0.001 to 0.2' % (y, al), b.startswith('\u03b1 = %.3f ' % al) and not r.err, b)
for x, y in ((34, 100), (280, 100), (150, 100), (150, 40), (10, 100)): r = L.run(PL(3, 12, 3.5) + [D_(0, x, y), ('key', [2])] + LV); b, a = head(last(r)); C.ok('  a press at (%d, %d): q obs %s' % (x, y, 'moves there' if 34 <= x <= 290 and 58 <= y <= 200 else 'stays'), not r.err and (('q obs = 3.500' in a) != (34 <= x <= 290 and 58 <= y <= 200)), a)
r = L.run(PL(3, 12, 3.5) + [P(8)], esc=3); C.ok('Esc while the plot is worked out: back to the menu, nothing computed', not r.err and 'not computed, p not computed' in r.ret, r.ret)
r = L.run(PL(3, 12, 3.5) + [K(30), P(5), K(30), K(30), P(6), P(8)]); C.ok('without Python the plot\'s menu holds only what works; Help and Leave', not r.err and r.ended)
# ---- the other pages ----
h = L.run([P(7)] + [K(30)] * 6 + [P(8)]); C.ok('help: the ranges and the accuracy are named', find(h, '0.001 to 0.2 (as') != [] and find(h, 'decimal shown may be off by 1') != [] and find(h, 'df \u2265 3, about a minute; the last') != [])
C.ok('  help 3/5: q = t \u221a2 for two means (df 28): \u221a2 x 2.048407 = 2.8969', abs(qc(.05, 2, 28) - 2 ** .5 * 2.0484071) < 2e-5)
r = L.run([P(6), K(4), P(1), CANCEL, P(2), CANCEL, P(3), CANCEL, P(4), CANCEL, NOPICK]); C.ok('Diagnostics without Python says so; Cancel at every form and at the menu', not r.err and find(r, 'Python bridge NOT answering') != [] and r.ret == 'StudRange: q crit not computed, p not computed, HSD not computed', r.ret)
# ---- HP's published examples (beta ver07, round 129) ----
A15 = np.array([172, 185, 165, 194, 212, 203, 172, 187, 183, 179, 161, 149, 183, 156, 144.]).reshape(3, 5); B12 = np.array([7, 6, 8, 7, 2, 4, 4, 4, 4, 6, 5, 3.]).reshape(3, 4)
S25 = np.array([8, 2, 4, 3, 9, 10, 6, 10, 5, 7, 12, 7, 9, 9, 5, 13, 11, 8, 10, 5, 11, 5, 10, 6, 3.]).reshape(5, 5)     # HP-41C Applied Statistics I, page 40, a block a row, the two errors corrected
def two(a): e = a - a.mean(1, keepdims=True) - a.mean(0) + a.mean(); return (e ** 2).sum()
m1 = (two(S25) / 16, S25.mean(0)); m2 = (((A15 - A15.mean(1, keepdims=True)) ** 2).sum() / 12, A15.mean(1)); m3 = (two(B12) / 6, B12.mean(1))
C.ok("HP's numbers from HP's data: means 10.80, 6.20, 8.20, 6.60, 5.80, mean square 5.41, L.S.D. 3.12; F = 5.01; F = 11.70 and 6.67", [round(x, 2) for x in m1[1]] == [10.8, 6.2, 8.2, 6.6, 5.8] and abs(m1[0] - 5.41) < 1e-9 and round(2.1199053 * (2 * m1[0] / 5) ** .5, 2) == 3.12 and abs(m2[0] - 235.6) < 1e-9 and round(5 * m2[1].var(ddof=1) / m2[0], 2) == 5.01 and round(4 * m3[1].var(ddof=1) / m3[0], 2) == 11.70 and round(6 * m3[0], 2) == 6.67, (m1, m2, m3))
for i, (k, m, v, (ms, me), hp, bk, pr) in enumerate(((5, 5, 16, m1, 'means 10.80, 6.20, 8.20, 6.60, 5.80; L.S.D. = 3.12', 'no. 00041-90246, pages 40 and 53: five treatments in five', ((1, 2), (1, 4), (1, 5))), (3, 5, 12, m2, 'F = 5.01 with 2 and 12 degrees of freedom', 'program VII-1, page 2: three columns of five values, with', ((1, 2), (1, 3), (2, 3))), (3, 4, 6, m3, 'F = 11.70 for rows; error sum of squares 6.67, 6 df', "and 25; also in HP's books for the HP-65 and HP-67/HP-97:", ((1, 2), (1, 3), (2, 3)))), 1):
    x = qc(.05, k, v); h = x * (ms / m) ** .5; r = L.run([P(5), P(i), K(4), K(4), P(8)]); T_ = [txt(r, j) for j in pages(r)]; c = next((t for t in T_ if any(y.startswith("HP's example: ") for y in t)), []); t = last(r)
    q1 = next((y for y in c if y.startswith('q crit = ')), 'q crit = 0 '); h1 = next((y for y in c if y.startswith('HSD = ')), 'HSD = 0')
    C.ok("HP's example %d: its book, HP's numbers, and q crit and HSD beside the reference" % i, not r.err and not r.msgs and hp in c and bk in c and abs(num(q1.split(' ')[3]) - x) < 3.5e-4 and abs(num(h1.split('= ')[-1]) - h) < 1e-4 * h + 5.1e-5 and 'for k = %d, %d error df and \u03b1 = 0.05' % (k, v) in q1, (r.err, q1, h1, x, h, c))
    C.ok('  the page of Tukey HSD after it has the same numbers', '\u03b1 = 0.0500  k = %d  m = %d  \u03bd = %d' % (k, m, v) in t and 'MSE = ' + dig(ms) in t and abs(r.G['EP_HSD'] - h) < 1e-4 * h, t)
    for a, b in pr:
        r = L.run([P(5), P(i), K(4), K(30)] + [q for z_ in (a, b) for q in [K(7)] * 6 + [K(8)] * (z_ - 1) + [K(30)]] + [K(4), P(8)]); y = next((y for y in last(r) if y.startswith('|')), ''); d = abs(me[a - 1] - me[b - 1])
        C.ok('  the yardstick without a form, means %d and %d: %s' % (a, b, y.replace(chr(57344), 'x')), not r.err and not r.forms and ('> HSD: significant' in y) == (d > h) and abs(num(y.split('= ')[1].split(' ')[0]) - d) < 1e-4, (r.err, y, d, h))
r = L.run([P(3), F(.05, 4, 8, 1, 0), K(30), F(1, 2, 3, 4), K(4), P(5), P(2), K(4), K(30), K(4), P(3), F(.05, 4, 8, 1, 0), K(30), CANCEL, P(8)]); C.ok("  after an example the yardstick's form has the student's own means again", not r.err and list(r.G['SRYM'])[:4] == [1, 2, 3, 4] and r.G['SRHX'] == 0, (r.err, r.G['SRYM']))
r = L.run([P(5), P(0), P(8)]); C.ok('  Cancel in the list of examples: back to the menu', not r.err and 'HSD not computed' in r.ret, r.err)
# ---- the MicroPython part, run by the PC's Python (round 126: q crit was wrong with many means) ----
import types
src = open(REPO + 'programs/StudRange_beta_ver11.txt', encoding='utf-8').read(); py = src.split('\n#PYTHON srq\n')[1].split('\n#END')[0]; body, tail = py.rsplit('\nmain()', 1)
hp = types.ModuleType('hpprime'); hp.eval = lambda s: .6180339887 if s == 'RANDOM' else 0.0; sys.modules['hpprime'] = hp
class UR(types.ModuleType):
    g = random.Random(0); seeds = []
    def seed(s, n): s.seeds.append(n); s.g.seed(n)
    def random(s): return s.g.random()
ur = UR('urandom'); sys.modules['urandom'] = ur; M = {'__name__': 'srq'}; exec(compile(body, 'srq', 'exec'), M)
runs = [0]; sc = M['scdf']
def counted(*a): runs[0] += 1; return sc(*a)
M['scdf'] = counted; most = 0; miss = []; many = 0
for al in (.001, .002, .005, .01, .02, .05, .1, .2):
    for k in (2, 3, 5, 10, 20, 21, 30, 34, 36, 40, 60, 81, 87, 100):
        for v in (1, 2, 3, 4, 5, 8, 12, 19, 20, 40, 120, 500, 1000):
            if v < 3 and al < .01: continue                  # q crit in the hundreds: beyond the nodes of the reference
            runs[0] = 0; a = M['qcrit'](k, float(v), al); most = max(most, runs[0]); many += 1
            if not cdf(a * .9999, k, v) < 1 - al < cdf(a * 1.0001, k, v): miss.append((al, k, v, round(a, 5), round(qc(al, k, v), 5)))
C.ok('MicroPython: q crit at 8 alphas, 14 numbers of means and 13 df, %d cases, within 0.01 %% of the reference' % many, not miss, (len(miss), miss[:6]) if miss else '')
C.ok('  the case seen on the Virtual Calculator, k 40, df 120, alpha 0.01: 6.3156, not 7.0748', abs(M['qcrit'](40, 120.0, .01) - 6.3156) < 6e-5, M['qcrit'](40, 120.0, .01))
C.ok('  the search ends by itself: 14 runs of the integral at most', most <= 14, most)
# beta ver06: the p-value page itself, SciPy's studentized_range.sf to 1E-6 (more than 10 means use twice the intervals)
q_ = []
for q, k, v, w in ((7, 100, 3, .3289564), (4.5, 100, 3, .6965763), (5.5, 100, 3, .5202170), (9, 100, 5, .0994530), (3.5, 50, 12, .8686155), (3.5, 10, 12, .3645749)):
    out = {}; M['num'] = lambda n: {'SR_MODE': 1, 'SR_Q': q, 'SR_K': k, 'SR_DF': v}.get(n, 0.0); M['put'] = lambda n, x: out.__setitem__(n, x); M['main']()
    if abs(out['SR_OUT'] - w) > 1.5e-6 or round(out['SR_OUT'], 5) != round(w, 5): q_.append((q, k, v, out['SR_OUT'], w))
C.ok('  the p-value: the fifth decimal is right with 100 means too', not q_, q_)
M['num'] = lambda n: .6180339887 if n == 'RANDOM' else 0.0
try: M['simulate'](3, 5, 3, .05, 2.179, 8.0)
except Exception as e: print('   (the simulation after its start: %s)' % type(e).__name__)
M['num'] = lambda n: {'RANDOM': .6180339887, 'TICKS': 1001.0}.get(n, 0.0)
try: M['simulate'](3, 5, 3, .05, 2.179, 8.0)
except Exception: pass
C.ok('  the simulation starts its random numbers from RANDOM and the clock', ur.seeds == [618033988, 618034989], ur.seeds)
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
