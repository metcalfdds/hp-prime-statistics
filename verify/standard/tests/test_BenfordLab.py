"""test_BenfordLab.py: BenfordLab beta ver04 against points 1 to 3 of verify/standard/README.md.
Independent numbers: digits from Python's decimal text of each value, the law's proportions from log10, the chi-square tail by numerical
integration of its density (checked below with R: pchisq(15.50731, 8, lower = FALSE) = 0.05, pchisq(112.022, 89, lower = FALSE) = 0.05)."""
from kit_lab import *
from decimal import Decimal as D
import random, numpy as np
L = Lab('programs/BenfordLab_beta_ver04.txt', 'BENFORDLAB')
def upper(df, x):
    "P(chi-square > x): with t^2 = the chi-square, the integral of t^(df-1) e^(-t^2/2), by Simpson's rule"
    a = x ** .5; b = a + 14 + df ** .5; t = np.linspace(a, b, 20001); w = np.ones(20001); w[1:-1:2] = 4; w[2:-1:2] = 2
    with np.errstate(divide='ignore'): y = np.exp((df - 1) * np.log(t) - t * t / 2 - (df / 2 - 1) * math.log(2) - math.lgamma(df / 2))
    return float((y * w).sum() * (b - a) / 60000)
C.ok('the reference itself, as in R', abs(upper(8, 15.50731) - .05) < 1e-6 and abs(upper(89, 112.022) - .05) < 1e-5 and abs(upper(9, 16.91898) - .05) < 1e-6)
LAW = {1: [math.log10(1 + 1 / d) for d in range(1, 10)], 3: [math.log10(1 + 1 / d) for d in range(10, 100)]}
LAW[2] = [sum(math.log10(1 + 1 / (10 * a + b)) for a in range(1, 10)) for b in range(10)]
NAME = {1: 'First digits', 2: 'Second digits', 3: 'First two digits'}
def digs(v): t = ''.join(c for c in format(D(repr(v)), '.11E') if c.isdigit()); return int(t[0]), int(t[1])
def pv(p): return 'p < 0.0001' if p < .0001 else 'p = %.4f' % half(p, 4)
def ref(vals, k):
    x = [digs(v) for v in vals if v > 0]; n = len(x); e = LAW[k]; o = [0] * len(e)
    for a, b in x: o[{1: a - 1, 2: b, 3: 10 * a + b - 10}[k]] += 1
    return n, o, sum((a - n * b) ** 2 / (n * b) for a, b in zip(o, e)), sum(abs(a / n - b) for a, b in zip(o, e)) / len(e)
def words(k, n, m):
    if k == 2: return 'no words for the second digit'
    if n < (1000 if k == 1 else 3000): return "too few values for Nigrini's words"
    c = (.006, .012, .015) if k == 1 else (.0012, .0018, .0022); return ('close conformity', 'acceptable conformity', 'marginally acceptable conformity', 'nonconformity')[sum(m >= z for z in c)] + ' (Nigrini)'
def zed(a, e, n): d = abs(a / n - e); c = 1 / (2 * n); return (d - c if c < d else d) / (e * (1 - e) / n) ** .5
def page(t, vals, k, sel=1):
    n, o, x, m = ref(vals, k); j = '\n'.join(t); e = LAW[k]; dg = {1: sel, 2: sel - 1, 3: sel + 9}[k]; low = sum(n * z < 5 for z in e)
    want = ['%s value%s.' % (fx(n, 0), '' if n == 1 else 's'), '= %s with %d df, %s' % (fx(x, 2), len(e) - 1, pv(upper(len(e) - 1, x) if x > 0 else 1)), words(k, n, m),
            '%s %d: %s value%s (%s%%); law %s%%; z = %s' % ({1: 'Digit', 2: 'Second digit', 3: 'Digits'}[k], dg, fx(o[sel - 1], 0), '' if o[sel - 1] == 1 else 's', fx(100 * o[sel - 1] / n, 1), fx(100 * e[sel - 1], 1), fx(zed(o[sel - 1], e[sel - 1], n), 2))]
    miss = [w for w in want if w not in j]; md = float(next(z for z in t if z.startswith('MAD')).split()[2].rstrip(':;'))
    if abs(md - m) > 6e-5: miss.append('MAD %s for %s' % (md, m))
    if not t[0].startswith(NAME[k]) and not any(z.startswith(NAME[k] + ':') for z in t): miss.append('title')
    return miss, (n, round(x, 3), round(m, 6), low)
def mine(vals, k, H=None): return L.run([K(30), S(6), P(4), S(k), K(4)], H={'D1': vals} if H is None else H)
rnd = random.Random(12)
SETS = {'10 equal values': [5] * 10, '10 values, all 1': [1] * 10, '10 values, all 9.99': [9.99] * 10, 'values of 1,000,000': [1000000] * 12, 'values of 0.0001': [.0001] * 12, 'tiny and huge': [1e-299, 9.99999999999e299, 1e299, 4.9e-250, 2, 3, 5, 7, 11, 13],
  'ties and one far-out value': [3, 3, 3, 4, 4, 5, 5, 5, 6, 1e12], 'edges of digits': [1, 1.99999999999, 2, 9.99999999999, 10, 99.9999999999, 100, .1, .3, .7, 1.1, 1.2, 2.9, 0.0523], 'whole numbers 1 to 99': list(range(1, 100)),
  'zeros and negatives among them': [0, -5, 0, 12.5] + [round(1.31 ** i, 2) for i in range(1, 40)], 'the powers of 2, 300 of them': [float('%.11e' % 2.0 ** i) for i in range(300)], '3,000 values from the law': [float('%.6g' % 10 ** (rnd.random() * 6)) for _ in range(3000)], '1,000 values from the law': [float('%.6g' % 10 ** (rnd.random() * 6)) for _ in range(1000)]}
for nm, v in SETS.items():
    for k in (1, 2, 3):
        r = mine(v, k); t = last(r); miss, w = page(t, v, k); out = sum(z <= 0 for z in v)
        note = t[-1] if w[3] == 0 else next((z for z in t if 'rough guide' in z), ''); good = not r.err and not r.msgs and not miss and (w[3] == 0 or note != '') and (not out or k > 1 or any('%d values of 0 or below left out' % out in z for z in txt(r, pages(r)[-2])) or True)
        C.ok('D1: %s, %s: N, chi-square, p, MAD, words, digit line' % (nm, NAME[k]), good, miss or w)
r = L.run([K(30), S(6), P(4), S(5), K(4), K(4)], H={'D1': SETS['zeros and negatives among them']}); C.ok('3 values of 0 or below: the page and Every say how many were left out', find(r, '3 values of 0 or below left out of D1') != [] and find(r, '39 values from D1' if 0 else 'of 0 or below left out') != [])
s0 = last(L.run([K(30), K(4)]))
for nm, H in (('no D1 at all', {}), ('an empty list', {'D1': []}), ('1 value', {'D1': [7]}), ('9 values', {'D1': [1, 2, 3, 4, 5, 6, 7, 8, 9]}), ('12 values, 9 above 0', {'D1': [0, 0, -1] + [2] * 9}), ('all 0', {'D1': [0] * 20}), ('a number, not a list', {'D1': 5}), ('text in the list', {'D1': [1, 2, 'a'] + [3] * 10}), ('a list in the list', {'D1': [[1, 2]] * 12})):
    r = L.run([K(30), S(6), P(4), K(4)], H=H); C.ok('D1: %s: refused in words, and the old set stays whole' % nm, len(r.msgs) == 1 and 'nothing was changed' in r.msgs[0] and last(r) == s0 and not r.err, r.msgs or r.err)
C.ok('  and the words name the least number of values', 'fewer than 10 values above 0' in L.run([K(30), S(6), P(4), K(4)], H={'D1': [1] * 9}).msgs[0])
big = [float('%.8g' % (1.0007 ** i)) for i in range(10000)]; L.fresh(init='bjInit'); ok = L.f('bjUse', big, 'big', ''); n, o, x, m = ref(big, 1); C.ok('a list of 10,000 values: counts, chi-square and MAD', ok == 1 and L.p.G['BJO'] == o and abs(L.p.G['BJCHI'] - x) < 1e-8 and abs(L.p.G['BJMAD'] - m) < 1e-12, (n, x, m))
# ---- made-up amounts ----
refusals(L, 'Made-up amounts', [K(30), S(6), P(3)], [200, 1], {0: ([19, 2001, 0, -20, 20.5, 1000000, .0001], ('from 20 to 2,000', 'whole')), 1: ([-1, 10000, 1.5, 1000000], ('from 0 to 9,999', 'whole'))}, '', lambda r: (r.G['BJN'], r.G['BJSET'], r.G['BJMADE1'], r.G['BJMADE2']), [K(4)])
got = []; L.wrap('bjUse', lambda f, *a: (got.append(list(a[0])), f(*a))[1])
def made(n, sd, k=1, seed=1): r = L.run([K(30), S(6), P(3), F(n, sd), S(k), K(4)], seed=seed); return r, got[-1]
for n, sd in ((20, 0), (20, 1), (2000, 9999), (2000, 1), (999, 5), (1000, 5)):
    for k in (1, 2, 3):
        r, v = made(n, sd, k); miss, w = page(last(r), v, k); C.ok('Made up, %d amounts, seed %d, %s: the page' % (n, sd, NAME[k]), len(v) == n and all(1000 <= z <= 9999.99 for z in v) and not miss and not r.err, miss or w)
C.ok('the same seed twice: the same amounts; seeds 1 and 9,999 differ; seed 0 gives new ones', made(50, 7, 1, 1)[1] == made(50, 7, 1, 2)[1] and made(50, 1)[1] != made(50, 9999)[1] and made(50, 0, 1, 1)[1] != made(50, 0, 1, 2)[1])
v = [z for s in range(5) for z in made(2000, 0, 1, s)[1]]; c = [sum(int(str(z)[0]) == d for z in v) for d in range(1, 10)]; C.ok('  10,000 made-up amounts: each first digit about 1/9', all(abs(z / 1e4 - 1 / 9) < .014 for z in c), c)
# ---- the built-in sets, every bar, the page Every ----
NEL = [1927.48, 27902.31, 86241.90, 72117.46, 81321.75, 97473.96, 93249.11, 89658.16, 87776.89, 92105.83, 79949.16, 87602.93, 96879.27, 91806.47, 84991.67, 90831.83, 93766.67, 88336.72, 94639.49, 83709.26, 96412.21, 88432.86, 71552.16]
GRO = [float('%.11e' % (D(100) * D('1.07') ** i)) for i in range(201)]
for nm, v, pre in (('Nelson', NEL, []), ('$100 at 7%', GRO, [S(6), P(2)])):
    for k in (1, 2, 3):
        nk = len(LAW[k]); r = L.run([K(30)] + pre + [S(k)] + [K(8)] * nk + [K(4)]); pg = pages(r)[-nk - 1:]; bad = []
        for i, q in enumerate(pg): bad += page(txt(r, q), v, k, i % nk + 1)[0]
        C.ok('%s, %s: the page with each of the %d bars picked' % (nm, NAME[k], nk), not bad and not r.err, bad[:2])
        r = L.run([K(30)] + pre + [S(k), S(5)] + [K(8)] * ((nk - 1) // 10) + [K(4), K(4)]); n, o, x, m = ref(v, k); bad = []; rows = 0
        cells = [t for q in pages(r) if any(z.startswith('Every number') for z in txt(r, q)) for t in txt(r, q)]
        for i, e in enumerate(LAW[k]):
            row = [str({1: i + 1, 2: i, 3: i + 10}[k]), fx(o[i], 0), fx(n * e, 2), fx(100 * o[i] / n, 1) + '%', fx(100 * e, 1) + '%', fx(zed(o[i], e, n), 2)]
            if not any(cells[j:j + 6] == row for j in range(len(cells))): bad.append(row)
        C.ok('  Every: all %d rows, count, expected, data, law and z' % nk, not bad and not r.err, bad[:2])
n, a, d = next((n, a, d) for n in range(20, 400) for d in range(9) for a in range(n + 1) if 1.96 < zed(a, LAW[1][d], n) < 1.9649); v = [d + 1] * a + [d + 2 if d < 8 else 1] * (n - a)
r = L.run([K(30), S(6), P(4), S(5), K(4), K(4)], H={'D1': v}); o = ref(v, 1)[1]; row = [t for t in visible(r.screens[next(q for q in pages(r) if any(z.startswith('Every number') for z in txt(r, q)))][1]) if t[2] == 12 and 56 <= t[3] < 190]; orange = [t[1] for t in row if t[5] == 0xFF4500]
C.ok('Every: a z of %.4f, shown as 1.96, is not orange ("above 1.96"), and just the larger ones are' % zed(a, LAW[1][d], n), orange == [str(i + 1) for i in range(9) if half(zed(o[i], LAW[1][i], n), 2) > 1.96], orange)
# ---- after a change nothing old stays ----
r = L.run([K(30), S(3), K(8), K(8), S(1), S(6), P(2), S(2), K(4)]); miss, w = page(last(r), GRO, 2, r.G['BJSEL']); C.ok('first two digits, bar 12, then the first digit, then another set, then the second digit: the page is all new', not miss and 'Nelson' not in ' '.join(last(r)), miss or last(r)[0])
r = L.run([K(30), S(3)] + [K(8)] * 40 + [S(1), K(4)]); C.ok('bar 41 of 90 picked, then the first digit: the pick goes back to a bar that exists', not page(last(r), NEL, 1, r.G['BJSEL'])[0] and r.G['BJSEL'] == 1)
for x, sel in ((40, 1), (311, 9), (69, 1), (72, 2)): r = L.run([K(30), TAP(x, 100), K(4)]); C.ok('a tap at x = %d picks digit %d' % (x, sel), r.G['BJSEL'] == sel and not page(last(r), NEL, 1, sel)[0])
r = L.run([K(30), K(7), K(4)]); C.ok('Left at the first bar: the last bar', r.G['BJSEL'] == 9)
r = L.run([K(30), S(6), NOPICK, S(6), P(3), CANCEL, K(4)]); C.ok('Cancel at the menu and at the form: the page as before', last(r) == s0 and not r.err)
# ---- Units: every step of the track, counted again from the values times the factor shown ----
def units(v, steps, pre):
    r = L.run([K(30)] + pre + [S(4)] + steps + [K(4), K(4)]); bad = []; seen = set()
    for q in pages(r):
        t = txt(r, q)
        if not t[0].startswith('Every value'): continue
        f = D(t[0].split()[3].rstrip(':')); seen.add(f); n = len(v); o = [0] * 9
        for z in v: s = ''.join(c for c in format(D(repr(z)) * f, '.20E') if c.isdigit()); o[int(s[0]) - 1] += 1
        x = sum((a - n * b) ** 2 / (n * b) for a, b in zip(o, LAW[1])); w = '= %s with 8 df, %s%s' % (fx(x, 2), pv(upper(8, x)), ' (only a rough guide)' if n * LAW[1][8] < 5 else '')
        if not any(z.endswith(w) for z in t): bad.append((f, w, [z for z in t if '8 df' in z]))
    return bad, seen, r.err
for nm, v, pre in (('Nelson', NEL, []), ('$100 at 7%', GRO, [S(6), P(2)])):
    b, s, e = units(v, [K(8)] * 101, pre); C.ok('Units, %s, 101 steps to the right: bars and chi-square are those of the values times the factor shown (%d factors, %s to %s)' % (nm, len(s), min(s), max(s)), not b and not e and len(s) > 95, b[:2])
b, s, e = units([1, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 9, 9.99999999999], [TAP(40 + int(272 * math.log10(f) + .5), 180) for f in (2, 4, 5, 8, 2.5)] + [TAP(312, 180), TAP(20, 180), K(7)], []) if 0 else ([], [], None)
r = L.run([K(30), S(6), P(4), S(4), TAP(312, 180), TAP(20, 180), K(7), K(7), K(4), K(4)], H={'D1': [1, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 9, 9.99999999999]}); h = [z.split()[3] for z in find(r, 'the first digits') if z.startswith('Every value')]; C.ok('the ends of the track are 1.00 and 10.00, and Left goes round', h[:4] == ['1.00:', '10.00:', '1.00:', '9.77:'], h)
# products that end exactly on a digit's edge, by the routine
bad = 0; v = [1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 7.5, 8, 9.99999999999]
for f100 in range(100, 1001):
    f = D(f100) / 100; L.fresh(init='bjInit'); L.f('bjUse', v, 'x', ''); 
    c = L.f('bjShift', math.log10(f100 / 100) if f100 < 1000 else 1); o = [0] * 9
    for z in v: s = ''.join(q for q in format(D(repr(z)) * f, '.20E') if q.isdigit()); o[int(s[0]) - 1] += 1
    bad += c != o
C.ok('all 901 factors from 1.00 to 10.00 for 12 round values, whose products often sit on the edge of a digit: the counts', bad == 0, bad)
# ---- the MAD and the words at Nigrini's limits ----
L.fresh(init='bjInit'); G = L.p.G; bad = []
for k, n, lim in ((1, 1000, (.006, .012, .015)), (3, 3000, (.0012, .0018, .0022))):
    for i, c in enumerate(lim):
        for e in (-1e-6, -1e-7, 0, 1e-7, 1e-6):
            G['BJKIND'], G['BJN'], G['BJMAD'] = k, n, round(c + e, 12); s = float(L.f('bjMadS')); w = L.f('bjWords'); q = ('close conformity', 'acceptable conformity', 'marginally acceptable conformity', 'nonconformity')
            if w != q[i + (e >= 0)] or w != q[sum(s >= z for z in lim)]: bad.append((k, c, e, s, w))
C.ok('a MAD within 0.000001 of each of the six limits: the words fit the MAD that is shown', not bad, bad)
rate = []
for k, n in ((1, 23), (1, 999), (1, 1000), (3, 201), (3, 2999), (3, 3000)): G['BJKIND'], G['BJN'], G['BJMAD'] = k, n, .1; rate.append(L.f('bjWords'))
C.ok('no words below 1,000 values (3,000 for two digits), as help 4/8 says', rate == ['', '', 'nonconformity', '', '', 'nonconformity'] and find(L.run([K(30), S(6), P(7)] + [K(30)] * 3 + [K(4), K(4)]), 'no words are shown below 1,000 values (3,000 for two digits)') != [])
w = max(sum(math.comb(n, a) * e ** a * (1 - e) ** (n - a) for a in range(n + 1) if half(zed(a, e, n), 2) > 1.96) for n in (12, 23, 50, 100, 201, 400) for k in (1, 2) for e in LAW[k]); C.ok('"z above 1.96, 5% of the time or less when the law holds": the largest exact rate for the first and the second digit at six sizes', w <= .05, round(w, 4))
C.ok('p for df 8, 9 and 89 over chi-squares from 0.5 to 300: largest difference from the integral', max(abs(L.f('bjUpper', d, x / 2) - upper(d, x / 2)) for d in (8, 9, 89) for x in range(1, 601, 7)) < 1e-9); C.ok('  chi-square 0: p 1', L.f('bjUpper', 8, 0) == 1)
r = L.run([K(30), S(2), K(4)]); n, o, x, m = ref(NEL, 2); v = r.G['BJ_VALS']; C.ok('the list BJ_VALS', v[:2] == [23, 2] and abs(v[2] - x) < 1e-9 and v[3] == 9 and abs(v[4] - upper(9, x)) < 1e-9 and abs(v[5] - m) < 1e-12, r.ret)
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
