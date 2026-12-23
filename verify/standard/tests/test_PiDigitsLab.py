"""test_PiDigitsLab.py -- the four-point standard (verify/standard/README.md) for PiDigitsLab_Claude. Reference: pi by Machin's formula, e by its series and sqrt(2) by a whole-number root, all in long integers; the chi-square tail by its own series and fraction."""
from kit_number import *
from collections import Counter
L = Lab('math-theory-claude/PiDigitsLab_Claude.txt', 'PIDIGITSLAB_CLAUDE', quiet=('PDTable',)); GO = [K(30)]; END = [K(4), P(11)]; T = 10 ** 10050
def atinv(n):
    t = T // n; s = 0; k = 1; g = 1
    while t: s += g * (t // k); t //= n * n; k += 2; g = -g
    return s
def dig(v, n): return [int(c) for c in str(v % T).zfill(10050)[:n]]
def eul():
    s = t = T; k = 1
    while t: t //= k; s += t; k += 1
    return s
sys.set_int_max_str_digits(0); PI = dig(4 * (4 * atinv(5) - atinv(239)), 10000); E = dig(eul(), 5000); R2 = dig(math.isqrt(2 * T * T), 5000)
def poor(n):
    x = 1; o = []
    for _ in range(n): x = (21 * x + 1) % 100; o.append(x // 10)
    return o
SRC = {1: ('pi', PI), 2: ('e', E), 3: ('sqrt(2)', R2), 4: ('22/7', [1, 4, 2, 8, 5, 7] * 1667), 6: ('Poor generator', poor(10000))}
def Q(df, x):        # upper tail of chi-square: series below, continued fraction above
    a, h = df / 2, x / 2
    if h == 0: return 1.
    c = math.exp(a * math.log(h) - h - math.lgamma(a))
    if h < a + 1:
        s = t = 1 / a; k = a
        while t > 1e-17 * s: k += 1; t *= h / k; s += t
        return 1 - c * s
    b = h + 1 - a; cc = 1e300; d = 1 / b; f = d
    for i in range(1, 900):
        an = -i * (i - a); b += 2; d = 1 / (an * d + b); cc = b + an / cc; f *= d * cc
    return c * f
PKR = [.3024, .504, .18, .0136]; GPR = [1 - .9 ** 2, .9 ** 2 - .9 ** 5, .9 ** 5 - .9 ** 10, .9 ** 10 - .9 ** 20, .9 ** 20]
C.ok('the poker probabilities by counting all 100,000 hands', [sum(1 for i in range(100000) if min(6 - len(set('%05d' % i)), 4) == g) / 1e5 for g in (1, 2, 3, 4)] == PKR)
def freq(d): return [d.count(k) for k in range(10)]
def pairs(d): c = Counter(zip(d[::2], d[1::2])); return [c[(a, b)] for a in range(10) for b in range(10)]
def poker(d): c = Counter(min(6 - len(set(d[i:i + 5])), 4) for i in range(0, len(d) // 5 * 5, 5)); return [c[k] for k in (1, 2, 3, 4)]
def gaps(d, q): w = [i for i, v in enumerate(d) if v == q]; g = [b - a - 1 for a, b in zip(w, w[1:])]; return [sum(1 for x in g if lo <= x <= hi) for lo, hi in ((0, 1), (2, 4), (5, 9), (10, 19), (20, 1e9))]
def runs(d):
    h = [v > 4 for v in d]; n = len(d); a = sum(h); b = n - a; r = 1 + sum(x != y for x, y in zip(h, h[1:]))
    if not a or not b: return a, b, r, 1, 0, 0, -1
    m = 2 * a * b / n + 1; s = math.sqrt(2 * a * b * (2 * a * b - n) / (n * n * (n - 1))); z = (r - m) / s; return a, b, r, m, s, z, math.erfc(abs(z) / 2 ** .5)
def chi(o, pr): n = sum(o); return sum((x - n * p) ** 2 / (n * p) for x, p in zip(o, pr)) if n else None
ptx = lambda p: 'p < 0.0001' if p < 1e-4 else 'p > 0.9999' if p > .9999 else 'p = ' + fx(p, 6 if round(p, 4) == .05 else 4)
dc = lambda v: 4 if v < 1 else 3 if v < 10 else 2
LAB = {10: [str(i) for i in range(10)], 4: ['No pair', 'One pair', '2pr, 3 same', 'Full+'], 5: ['0-1', '2-4', '5-9', '10-19', '20+'], 100: ['%02d' % i for i in range(100)]}
CR = {9: 16.918978, 99: 123.225221, 3: 7.814728, 4: 9.487729}; C.ok('critical values: each leaves 5% above it', all(abs(Q(k, v) - .05) < 1e-7 for k, v in CR.items()))
load = lambda s, n: [P(1), P(s), F(n)]
fx0 = fx
def fx(x, d): return fx0(x, d).replace('\u2212', '-')        # this Lab writes a plain hyphen for minus
def chiview(name, r, o, pr, nm, n):
    "Chart, Table and Test against the counts o"
    if r.err or r.left: return C.ok(name, False, (r.err, r.left, r.msgs))
    t = [' | '.join(txt(r, i)) for i in pages(r)][-3:]; m = sum(o); x = chi(o, pr); df = len(o) - 1; p = Q(df, x); lo = m * min(pr); few = lo < 5 - 1e-9; e = []
    if [int(v) for v in r.G['PD_COUNTS']] != o or abs(r.G['PD_P'] - p) > 1e-6: e.append(('counts, p', r.G['PD_P'], p))
    if any('n = %s  Chi-square %s  df %d  %s' % (fx(m, 0), fx(x, 2), df, ptx(p)) not in u or '%s digits of %s' % (fx(n, 0), nm) not in u or ('Too few digits for this test' in u) != few for u in t): e.append(('top line', x, ptx(p), t[0][:90]))
    if df < 99:
        say = 'Too few digits to judge.' if few else 'Closer to the red marks than random digits usually get.' if p > .999 else 'Farther from the red marks' if p < .05 else 'No farther from the red marks'
        if say not in t[0]: e.append(('say', t[0][-90:]))
    elif ('Use 1,000 digits' in t[0]) != few or (not few and ('This does not look' in t[0]) != (p < .05)): e.append(('say', t[0][-90:]))
    k = [(a - m * b) ** 2 / (m * b) for a, b in zip(o, pr)]; idx = range(len(o)) if df < 99 else sorted(range(100), key=lambda i: (-round(k[i], 9), i))[:10]
    for i in idx:
        ex = m * pr[i]
        tie = abs(k[i] * 100 % 1 - .5) < 1e-9        # exactly half way: the runner's binary numbers may fall on either side
        if not any(' | '.join([LAB[len(o)][i], fx(o[i], 0), fx(100 * o[i] / m, 1), fx(100 * pr[i], 2), fx(ex, dc(ex)), v]) in t[1].replace('\u2212', '-') + ' | ' for v in {fx(k[i], 2), fx(k[i] - .005 * tie, 2)}): e.append(('row', LAB[len(o)][i], o[i], fx(ex, dc(ex)), fx(k[i], 2)))
    if 'Chi-square = %s   df = %d' % (fx(x, 3), df) not in t[2] or 'critical value for 0.05 = ' + fx(CR[df], 2) not in t[2] or ('p < 0.05: reject H0' in t[2]) != (p < .05): e.append(('test', t[2][:200]))
    if ('Caution: the smallest expected count is ' + fx(lo, 2) in t[2]) != few or ('is 5 or more (the smallest is ' + fx(lo, 1) in t[2]) == few or ('p is near 1' in t[2]) != (p > .999 and not few): e.append(('caution', lo, t[2][200:]))
    return C.ok(name, not e, e[:3])
V = [S(2), S(3)]
for s, ns in ((1, (100, 101, 999, 1000, 1839, 1840, 5000, 10000)), (2, (100, 1000, 5000)), (3, (1000, 4999)), (4, (100, 1000)), (6, (100, 150, 1000, 2000))):
    nm, D = SRC[s]
    for n in ns:
        d = D[:n]; r = L.run(GO + load(s, n) + [P(2)] + V + END); C.ok('%s, %s digits: every stored digit is right' % (nm, fx(n, 0)), [int(v) for v in r.G['PD_DIGITS']] == d and ''.join(map(str, d[:10])) in r.msgs[0], r.msgs)
        chiview('%s, %s digits: frequency' % (nm, fx(n, 0)), r, freq(d), [.1] * 10, nm, n)
        chiview('%s, %s digits: pairs' % (nm, fx(n, 0)), L.run(GO + load(s, n) + [P(3)] + V + END), pairs(d), [.01] * 100, nm, n)
        chiview('%s, %s digits: poker' % (nm, fx(n, 0)), L.run(GO + load(s, n) + [P(4)] + V + END), poker(d), PKR, nm, n)
        for q in {7, n % 10} if s < 4 else {7, 0}:
            o = gaps(d, q); r = L.run(GO + load(s, n) + [P(6), F(q)] + (V + END if sum(o) else [P(11)]))
            if sum(o): chiview('%s, %s digits: gaps for %d' % (nm, fx(n, 0), q), r, o, GPR, nm, n)
            else: C.ok('%s, %s digits: no gaps for %d, said in words' % (nm, fx(n, 0), q), not r.err and not r.left and 'fewer than 2 times' in r.msgs[-1], r.msgs or r.err)
        # runs, and its walk
        a, b, R, m, sd, z, p = runs(d); r = L.run(GO + load(s, n) + [P(5), S(2)] + END); w = sum(1 if v > 4 else -1 for v in d)
        C.ok('%s, %s digits: runs test' % (nm, fx(n, 0)), not r.err and has(r, 'Runs %s  expected %s  z %s  %s' % (fx(R, 0), fx(m, 1), fx(z, 3), ptx(p)), 'High digits %s   low digits %s' % (fx(a, 0), fx(b, 0)), 'SD = ' + fx(sd, 3), 'Two-sided ' + ptx(p), 'It ends at %s.' % fx(w, 0), 'p < 0.05: reject H0. Too ' + ('few' if z < 0 else 'many') + ' runs.' if p < .05 else 'do not reject H0'), (r.err, R, m, z, p, last(r) if r.screens else ''))
        # random walk
        q = sum(complex(math.cos(v * math.pi / 5), math.sin(v * math.pi / 5)) for v in d); D0 = abs(q); lo, hi = math.sqrt(-n * math.log(.975)), math.sqrt(-n * math.log(.025)); r = L.run(GO + load(s, n) + [P(7), S(5), K(4)] + END, tmax=60)
        say = 'Here: oddly close.' if D0 < lo else 'Here: oddly far.' if D0 > hi else 'Here: typical.'
        C.ok('%s, %s digits: the walk ends %.1f away (%s)' % (nm, fx(n, 0), D0, say[6:-1]), not r.err and not r.left and has(r, 'It ends %s steps' % fx(D0, 1), 'end %s to %s away.  %s' % (fx(lo, 1), fx(hi, 1), say)), r.err or page(r, 'It ends'))
rng = __import__('numpy').random.default_rng(3); q = [abs(__import__('numpy').exp(2j * math.pi / 10 * rng.integers(0, 10, (4000, n))).sum(1)) / n ** .5 for n in (100, 1000)]
C.ok('4,000 random walks of 100 and 1,000 steps: 93.5% to 96.5% end between the two limits', all(.935 < ((x > .0253178 ** .5) & (x < 3.688879 ** .5)).mean() < .965 for x in q), [((x > .159) & (x < 1.9206)).mean() for x in q])
# Compare All Six
def cell(p, few): t = '<.001' if p < .001 else '>.999' if p > .999 else fx(p, 5 if round(p, 3) == .05 else 3); return t + ('*' if few else '')
for n in (100, 101, 430, 1000, 5000):
    r = L.run(GO + load(1, n) + [P(8), S(5), K(4), S(1)] + END, tmax=120); t = txt(r, pages(r)[-2]); u = last(r); e = []; J = ' | '.join(t)
    for s in (1, 2, 3, 4, 6):
        d = SRC[s][1][:n]; row = []
        for o, pr in ((freq(d), [.1] * 10), (pairs(d), [.01] * 100), (poker(d), PKR), (None, None), (gaps(d, 7), GPR)):
            if o is None: row.append(cell(runs(d)[6], False))
            elif not sum(o): row.append('none')
            else: row.append(cell(Q(len(o) - 1, chi(o, pr)), sum(o) * min(pr) < 5 - 1e-9))
        w = ' | '.join([SRC[s][0]] + row)
        if w not in J or w not in ' | '.join(u): e.append((w, J[80:400]))
    pf = pairs(SRC[6][1][:n]); says = any('Pairs finds the pattern' in x for x in t)
    if says != (n >= 1000 and Q(99, chi(pf, [.01] * 100)) < .05): e.append('poor generator sentence')
    if ('* too few' in J) != ('*' in J.replace('* too few', '')) or any(runs(SRC[4][1][:n])[6] > .05 for _ in (0,)): e.append('note')
    i = t.index('RANDINT'); j = u.index('RANDINT')
    C.ok('Compare All Six with %s digits: 25 p-values, the marks, the sentences; New changes the RANDINT row alone' % fx(n, 0), not r.err and not r.left and not e and t[i:i + 6] != u[j:j + 6] and t[:i] == u[:j] and t[i + 6:] == u[j + 6:], (r.err, r.left, e[:2]))
r = L.run(GO + [P(8), K(4), P(8), K(4), P(2), K(4), P(8)] + END); a = L.p.nst; r2 = L.run(GO + [P(8)] + END); C.ok('the table is kept when the screen is opened again', not r.err and not r2.err and a < 1.2 * L.p.nst, (a, L.p.nst))
r = L.run(GO + [P(8), P(11)], esc=3); C.ok('Esc stops Compare All Six between two sources', not r.err and not r.left and not any('Freq.' in x for x in txt(r)), r.err or r.left)
rej = 0
for i in range(40):
    r = L.run(GO + load(5, 500) + [P(2)] + END, seed=i); d = [int(v) for v in r.G['PD_DIGITS']]; rej += Q(9, chi(freq(d), [.1] * 10)) < .05; assert set(d) <= set(range(10)) and len(d) == 500
    if i < 2: chiview('RANDINT, run %d' % (i + 1), L.run(GO + load(5, 500) + [P(2)] + V + END, seed=i), freq(d), [.1] * 10, 'RANDINT', 500)
C.ok('40 sets of 500 RANDINT digits: H0 is rejected in 0 to 6', rej <= 6, rej)
# search
S4 = ''.join(map(str, PI))
def find_(w): p = S4.find(w); return p + 1, sum(1 for i in range(len(S4)) if S4.startswith(w, i))
for ev, w in [([P(1), F(7, 4)], '0704'), ([P(1), F(2, 29)], '0229'), ([P(1), F(12, 31)], '1231'), ([P(2), F(1, 1, 0)], '010100'), ([P(2), F(7, 4, 76)], '070476'), ([P(3), F(12, 25)], '2512'), ([P(3), F(1, 1)], '0101')] + [([P(4), F(v)], str(v)) for v in (0, 7, 14, 999999, 1729, 99999999, 5678, 75678, 14159265)]:
    a, c = find_(w); r = L.run(GO + [P(9)] + ev + END); C.ok('search for %s: %s' % (w, 'place %s, %d times' % (fx(a, 0), c) if a else 'not in the first 10,000'), not r.err and not r.left and has(r, 'Looking for %s in' % w) and (has(r, 'Found at decimal place ' + fx(a, 0), 'It appears %s time%s in' % (fx(c, 0), '' if c == 1 else 's')) if a else has(r, 'Not in the first 10,000 decimals.')) and has(r, 'Expected copies in 10,000 decimals: ' + fx((10001 - len(w)) / 10 ** len(w), min(4, max(1, len(w) - 2)))) and r.G['PD_POS'] == a, (r.err, last(r)))
for pk, q, w in ((1, (0, 4), 'month from 1 to 12'), (1, (13, 4), 'month from 1 to 12'), (1, (2, 30), 'at most 29 days'), (1, (4, 31), 'at most 30 days'), (1, (1, 32), 'day from 1 to 31'), (1, (1.5, 4), 'month from'), (2, (1, 1, 100), '0 to 99'), (2, (1, 1, -1), '0 to 99'), (2, (1, 1, .5), '0 to 99'), (2, (13, 40, 1999), 'month from'), (3, (2, 1e9), 'day from')):
    r = L.run(GO + [P(9), P(pk), F(*q), CANCEL, P(11)]); C.ok('date %s: refused in words, asked again' % (q,), not r.err and not r.left and len(r.msgs) == 1 and w in r.msgs[0], r.msgs or r.err)
asks(L, 'any number', GO + [P(9), P(4)], 0, 99999999, ['0 to 99,999,999'], [P(11)], taken=END)
asks(L, 'gap digit', GO + [P(6)], 0, 9, ['0 to 9'], [P(11)], taken=END)
for s, m in ((1, 10000), (2, 5000), (3, 5000), (4, 10000), (5, 10000), (6, 10000)): asks(L, 'digits of source %d' % s, GO + [P(1), P(s)], 100, m, ['100 to ' + fx(m, 0)], [P(11)])
for ev in ([P(1), NOPICK], [P(9), NOPICK], [P(9), P(1), CANCEL], [P(6), CANCEL]): r = L.run(GO + ev + [P(11)]); C.ok('Esc in a question goes to the menu: %s' % ev, not r.err and not r.left, r.err or r.left)
L.fresh(); C.ok('a p that rounds to 0.0500 gets six decimals', L.f('PDPTxt', .04996) == 'p = 0.049960' and L.f('PDPTxt', .0512) == 'p = 0.0512')
r = L.run(GO + load(1, 500) + [P(5), S(2)] + END); C.ok('About: runs test of the first 500 digits of pi, p = 0.018', '%.3f' % runs(PI[:500])[6] == '0.018' and has(r, ptx(runs(PI[:500])[6])))
r = L.run(GO + [P(10)] + [S(2)] * 7 + [S(1), K(4), P(11)]); C.ok('About: six pages; 4.74, 0.86, 116, place 762', not r.err and has(r, '4.74, p = 0.86. Count of 1s: 116.', 'at decimal place 762.') and S4.find('999999') == 761 and PI[:1000].count(1) == 116)
r = L.run(GO + sum([[P(k)] + ([F(7)] if k == 6 else []) + ([S(3), S(4), K(4)] if k in (2, 3, 4, 6) else []) + [S(5), K(4), K(4)] for k in (2, 3, 4, 5, 6, 7, 8)], []) + [P(9), P(1), F(7, 4), S(5), K(4), K(4), P(11)]); C.ok('Help on every screen; the reasons for 1,840, 450 and 5,000 digits', not r.err and not r.left and has(r, 'Use at least 1,840 digits', 'Use about 450 digits or more', 'At most 5,000 digits: no more are stored', 'Not rejecting H0 does not prove'), r.err or r.left)
print('Round 127: the small faults of the Virtual Calculator check')
r = L.run(GO + load(6, 100) + [P(7), S(5), K(4)] + END, tmax=60); R = [z for i in pages(r) for z in r.screens[i][1] if z[0] == 'R']; g, e = ([z for z in R if z[-1] == c] for c in (0x00AA00, 0xDC0000)); C.ok('a walk that ends where it began: the green square is seen round the red one', g and e and g[-1][1] < e[-1][1] and g[-1][3] > e[-1][3], (r.err, [z for z in R if abs(z[1] - z[3]) < 15][:4]))
layout(L); C.end()
