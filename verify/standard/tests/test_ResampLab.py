#!/usr/bin/env python3
"""test_ResampLab.py -- the four-point standard for ResampLab.  Exact p-values are counted here over every split (itertools) or every
sum of signs (a dictionary); the intervals are worked out here from the values that the program drew (numpy's quantile, the BCa formula of
Efron 1987 written out below); t and the normal curve by numerical integration (kit_sess).  Values from R are marked."""
from kit_sess import *
from itertools import combinations
from collections import Counter
import kit_sess, random
class RS(kit_sess._T):
    "a long count reads GETKEY for Esc: it gets none of the session's keys, or Esc at the look number p.escat; what rs_Add gets is kept"
    hold = False; escat = 0; looks = 0
    def enter(s, n):
        if n in ('rs_PmExact', 'rs_PdExact', 'rs_Run', 'rs_Jack'): s.hold = True; s.looks = 0
        if n in ('rs_Export', 'rs_Reset', 'rs_DrawLab', 'rs_Splash'): s.hold = False
        if n == 'rs_Reset': s.vals = []
        super().enter(n)
    def getkey(s):
        if s.hold:
            s.looks += 1
            if s.looks == s.escat: s.escat = 0; return 4        # one press
            return -1
        return super().getkey()
    def mouse(s): return [[], []] if s.hold else super().mouse()
kit_sess._T = RS
L = Lab('ResampLab'); T = Tally(); A = T.ok
from kit_box import keep, too_long, box; RETS = keep(L)
g_ = L.p.ns['f_RS_ADD']
def add(v): L.p.vals.append(v); return g_(v)
L.p.ns['f_RS_ADD'] = add
gp_ = L.p.ns['f_RS_PARA']; LOST = set()
def para(s_, y, c):
    k0 = len(L.p.cur['G1']); z = gp_(s_, y, c); w = ' '.join(i[1] for i in L.p.cur['G1'][k0:] if i[0] == 'T')
    if ''.join(w.split()) != ''.join(s_.split()): LOST.add(s_[-60:])
    return z
L.p.ns['f_RS_PARA'] = para
W = [K(20)]; ONCE, X10, X100, X1000, RES, MORE = [SK(i) for i in range(1, 7)]
ACT = lambda n: [ENT, P(n)]
mean = lambda l: math.fsum(l) / len(l)
def sd(l): m = mean(l); return math.sqrt(math.fsum((x - m) ** 2 for x in l) / (len(l) - 1))
def med(l): l = sorted(l); n = len(l); return l[n // 2] if n % 2 else (l[n // 2 - 1] + l[n // 2]) / 2
def trim(l): l = sorted(l); g = len(l) // 10; return mean(l[g:len(l) - g])
ST = {1: mean, 2: med, 3: sd, 4: trim}
def mine(a, b, ev, seed=11, lev=.95, H=None, **k): return L.run(W + [P(7), F(seed, lev), P(6)] + W + ev + [ESC, P(9)], {'D1': list(a), 'D2': list(b)}, **k)
def tail(vals, ob, ha, eps): return sum((v >= ob - eps) if ha == 1 else (v <= ob + eps) if ha == 2 else abs(v) >= abs(ob) - eps for v in vals)
def every(a, b, st):
    "the difference of every split"
    v = a + b; n = len(a); i = range(len(v)); return [ST[st]([v[j] for j in c]) - ST[st]([v[j] for j in i if j not in set(c)]) for c in combinations(i, n)]
def signs(d):
    c = Counter({0.0: 1})
    for x in d:
        q = Counter()
        for s, k in c.items(): q[round(s + x, 9)] += k; q[round(s - x, 9)] += k
        c = q
    return c
def n4(s): return s.replace(',', '')
def frac(t, c, n, e, where):
    "the text 'p = c/n = 0.1234' against the count and its quotient"
    m = re.search(r'p = ([\d,]+)/([\d,]+)(?: = ([\d.]+)| \(p < 0\.0001\))?', t)
    if not m or int(n4(m.group(1))) != c or int(n4(m.group(2))) != n: e.append('%s: %s, not %d/%d' % (where, t, c, n)); return
    if m.group(3) and abs(float(m.group(3)) - c / n) > .5000001e-4: e.append('%s: %s' % (where, t))
    if ('< 0.0001' in t.split('plus-one')[0]) != (0 < c / n < .0001): e.append('%s: %s' % (where, t))
def perm(p, q, a, b, st, ha, e, d=None):
    "the lab page q of a permutation test against the values that were drawn"
    ob = mean(d) if d else ST[st](a) - ST[st](b); eps = 1e-9 * max(abs(x) for x in (d or a + b)); j = ' '.join(q); B = len(p.vals)
    m = re.search(r'= ([+-]?[\d.,]+),  Ha: ', j)
    if not m or abs(num(m.group(1)) - ob) > .5000001 * unit(m.group(1).lstrip('+-')) + 1e-9 * abs(ob): e.append('observed %s, not %.8g' % (m and m.group(1), ob))
    if B:
        c = tail(p.vals, ob, ha, eps); l = [x for x in q if x.startswith('random ')][0]
        if not re.match(r'random %s shuffles?: %s with ' % (format(B, ','), format(c, ',')), l) or (B == 1) != ('1 shuffle:' in l): e.append((l, B, c))
        l = [x for x in q if 'plus-one' in x][0]; frac(l, c, B, e, 'random'); r = l.split('plus-one ')[1]; pl = (c + 1) / (B + 1)
        if not (r == 'p < 0.0001' if pl < .0001 else abs(float(r[4:]) - pl) < .5000001e-4): e.append((r, pl))
        if abs(p.G['RS_P'] - pl) > 1e-9: e.append('RS_P')
def ci(p, q, x, st, lev, e, y=None):
    "the lab page q of a bootstrap against the values that were drawn"
    ob = ST[st](x) - (ST[st](y) if y else 0); v = np.array(p.vals, float); B = len(v); j = ' | '.join(q); D_ = lambda s, w: abs(num(s) - w) <= .5000001 * unit(s.lstrip('+-')) + 1e-9 * max(abs(w), max(map(abs, x)))
    m = re.search(r'= ([+-]?[\d.,]+?)(, n = \d|$)', q[[i for i, z in enumerate(q) if ' of ' in z and '=' in z or z.startswith(('\ue000A', 'medA'))][0]])
    if not D_(m.group(1).lstrip('+'), ob): e.append('estimate %s, not %.8g' % (m.group(1), ob))
    if B < 100:
        if 'The intervals appear at' not in j: e.append('no word on B < 100')
        return
    m = re.search(r'SE\* = ([\d.,]+?)(?:\.  Too| \()', j)
    if not D_(m.group(1), v.std(ddof=1)): e.append(('SE*', m.group(1), v.std(ddof=1)))
    al = 1 - lev; lo, hi = np.quantile(v, [al / 2, 1 - al / 2]); m = re.search(r'percentile \((-?[\d.,]+), (-?[\d.,]+)\)', j)          # numpy's quantile is R's type 7
    if not D_(m.group(1), lo) or not D_(m.group(2), hi): e.append((m.group(0), lo, hi))
    if (B < 2 / al - 1e-9) != ('Too few for' in j): e.append('too few')
    n = len(x)
    if y is None:
        eps = 1e-12 * max(map(abs, x)); p0 = ((v < ob - eps).sum() + (v <= ob + eps).sum()) / (2 * B); jk = [ST[st](x[:i] + x[i + 1:]) for i in range(n)]; mj = mean(jk); s2 = math.fsum((mj - z) ** 2 for z in jk)
        m = re.search(r'BCa \((-?[\d.,]+), (-?[\d.,]+)\)', j)
        if max(jk) - min(jk) <= 1e-11 * max(map(abs, jk)):
            if 'jackknife all equal' not in j: e.append('a = 0/0, but %s' % (m and m.group(0)))
        elif 0 < p0 < 1:
            a = math.fsum((mj - z) ** 3 for z in jk) / (6 * s2 ** 1.5); N_ = lambda z: 1 - ztail(z); iz = lambda u: -inv(ztail, u) if u < .5 else (inv(ztail, 1 - u) if u > .5 else 0.0)
            z0 = iz(p0); za = iz(al / 2); f = lambda z: N_(z0 + (z0 + z) / (1 - a * (z0 + z))); w = np.quantile(v, [f(za), f(-za)])
            if not m: e.append('no BCa: ' + j[-90:])
            elif abs(num(m.group(1)) - w[0]) > .51 * unit(m.group(1).lstrip('-')) + 1e-6 * (hi - lo) or abs(num(m.group(2)) - w[1]) > .51 * unit(m.group(2).lstrip('-')) + 1e-6 * (hi - lo): e.append((m.group(0), list(w)))
    elif st == 1:
        u, w = sd(x) ** 2 / n, sd(y) ** 2 / len(y); df = (u + w) ** 2 / ((u * u / (n - 1) if u else 0) + (w * w / (len(y) - 1) if w else 0)); h = inv(lambda t: ttail(df, t), al / 2) * math.sqrt(u + w)
        m = re.search(r'Welch t \((-?[\d.,]+), (-?[\d.,]+)\)', j)
        if not D_(m.group(1), ob - h) or not D_(m.group(2), ob + h): e.append((m.group(0), ob - h, ob + h))
def lab(p, i=-2): return [t for t in p.pages[i][1]]
def two(scr):
    "texts of one screen that stand on each other"
    t = [z for z in visible(scr) if z[1].strip()]; out = []
    for i, a in enumerate(t):
        for b in t[i + 1:]:
            if a[4] == b[4] == 1 and abs(a[3] - b[3]) < 8 and a[2] < b[2] + tw(b[1], 1) - 2 and b[2] < a[2] + tw(a[1], 1) - 2 and a[1] != b[1]: out.append((a[1], b[1]))
    return out
A5, B5 = [14, 18, 12, 16, 15], [10, 13, 9, 14, 11]
# ---- point 1: lists of every kind on the four pages
r = random.Random(9); LISTS = {
    '2 values each': ([3, 5], [4, 1]), '3 values each': ([1.5, 2, 4], [1, 2.25, 9]), 'ties': ([2, 2, 3, 3, 3], [2, 1, 3, 3, 2]), 'one far-out value': ([1, 2, 3, 2, 1, 4], [1, 3, 2, 1000000]), 'two lengths, 2 and 9': ([5, 7], [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    'near 1,000,000': ([1000000, 1000003, 999998, 1000001], [1000002, 1000004, 1000001, 999997]), 'near 0.0001': ([.0001, .0003, .0002, .0004, .0002], [.0002, .0001, .0003, .0001, .0005]), 'negative values and 0': ([-3, -1.5, -2, 0, 2], [-4, 1.5, -2, -1, 0]),
    'one list all equal': ([5, 5, 5, 5], [1, 2, 3, 9]), 'two equal means': ([1, 2, 3], [1, 2, 3])}
bad = []; k = 0; nE = 0; laps = []
for nm, (a, b) in LISTS.items():
    for st in (1, 2):
        for ha in (0, 1, 2):
            p = mine(a, b, [P(1)] + ([MORE, SK(2), MORE] if st == 2 else []) + [MORE] + [SK(1)] * ha + [MORE, ONCE, X10, X100, MORE, SK(3), ESC, P(0)][:-2], seed=100 + k); k += 1; e = []
            q = lab(p); al = every(a, b, st); ob = ST[st](a) - ST[st](b); c = tail(al, ob, ha, 1e-9 * max(map(abs, a + b)))
            l = [x for x in q if x.startswith('exact: ')]
            if not l or not l[0].startswith('exact: %s of all %s with' % (format(c, ','), format(len(al), ','))): e.append((l, c, len(al)))
            else: frac([x for x in q if x.startswith('exact p')][0], c, len(al), e, 'exact')
            perm(p, lab(p, -3), a, b, st, ha, e); nE += 1
            for s_ in p.scr: laps += [(nm, z) for z in two(s_)]
            if p.G['RS_PX'] != c / len(al) and abs(p.G['RS_PX'] - c / len(al)) > 1e-9: e.append('RS_PX')
            if e: bad.append((nm, st, ha, e[:3]))
A('1 permutation test, %d data sets of every kind, mean and median, three Ha: the exact count is that of all splits, and count, p and plus-one p fit the 111 shuffles drawn' % len(LISTS), not bad, bad[:4] or '', nE)
bad = []
for nm, (a, b) in LISTS.items():
    if len(a) != len(b): continue
    d = [float('%.11g' % (x - y)) for x, y in zip(a, b)]
    if not any(d):
        p = mine(a, b, [P(2), P(9)]); bad += [] if len(p.said) == 1 and 'Every difference is 0' in p.said[0] else [(nm, p.said)]; continue
    for ha in (0, 1, 2):
        p = mine(a, b, [P(2), ONCE, X100, MORE] + [SK(1)] * ha + [SK(3)], seed=7 + ha); e = []; q = lab(p); s = signs(d); n = 2 ** len(d); t0 = sum(d); eps = 1e-8 * max(map(abs, d)); c = sum(k_ for v, k_ in s.items() if (v >= t0 - eps if ha == 1 else v <= t0 + eps if ha == 2 else abs(v) >= abs(t0) - eps)); l = [x for x in q if x.startswith('exact: ')]
        if not l or not l[0].startswith('exact: %s of all %s with' % (format(c, ','), format(n, ','))): e.append((l, c, n))
        perm(p, lab(p, -3), a, b, 1, ha, e, d)
        if e: bad.append((nm, ha, e[:3]))
A('1 paired test, the same data sets with equal lengths, three Ha: exact counts and shuffles', not bad, bad[:4] or '', 27)
bad = []
for nm, (a, b) in LISTS.items():
    for st in (1, 2, 3, 4):
        for m_ in (3, 4):
            x = a + b if m_ == 3 else a; y = None if m_ == 3 else b
            if m_ == 4 and st > 2: continue
            lev = (.95, .9, .99, .5)[k % 4]; k += 1; p = mine(x, y or [], [P(m_), ONCE, X10] + [MORE] + [SK(1)] * (st - 1) + [MORE, X100, X100], seed=k, lev=lev); e = []
            ci(p, lab(p), x, st, lev, e, y)
            for s_ in p.scr: laps += [(nm, z) for z in two(s_)]
            if e: bad.append((nm, m_, st, lev, e[:2]))
A('1 bootstrap of one sample (4 statistics) and of two groups (2): estimate, SE*, percentile, BCa and Welch t fit the 200 resamples drawn', not bad, bad[:4] or '', 66)
# refused data
bad = []
for nm, a, b, ev, w in (('empty', [], [], [P(9)], 'at least 2'), ('one value', [4], [], [P(9)], 'at least 2'), ('1,001 values', [1, 2] * 501, [], [P(9)], '1,000'), ('1,001 in D2', [1, 2], [1, 2] * 501, [P(9)], '1,000'), ('1E60', [1, 1e60], [], [P(9)], '100,000,000'), ('100,000,001', [1, -100000001], [], [P(9)], '100,000,000'), ('1E60 in D2', [1, 2], [1, -1e60], [P(9)], '100,000,000')):
    p = L.run(W + [P(6)] + ev, {'D1': a, 'D2': b})
    if len(p.said) != 1 or w not in p.said[0] or p.G['RSKIND'] != 0: bad.append((nm, p.said))
A('1 empty, one value, 1,001 values, a number beyond 100,000,000: refused with a sentence that says what is allowed', not bad, bad or '', 7)
bad = []
for nm, a, b, m_, w in (('one value in D2', [1, 2, 3], [4], 1, 'at least 2'), ('one value in D2', [1, 2, 3], [4], 4, '2 or more'), ('two values', [1, 2], [], 3, 'at least 3'), ('no D2', [1, 2, 3], [], 1, 'two groups'), ('no D2', [1, 2, 3], [], 4, 'two groups'), ('two lengths, paired', [1, 2, 3], [1, 2], 2, 'equal-length')):
    p = L.run(W + [P(6)] + W + [P(m_), P(9)], {'D1': a, 'D2': b})
    if len(p.said) != 1 or w not in p.said[0]: bad.append((nm, m_, p.said))
A('1 data that a page cannot use: one sentence with what it needs', not bad, bad or '', 6)
p = L.run(W + [P(6)] + W + [P(9)], {'D1': [1, 2, 3], 'D2': [4]}); A('1 the data page gives no SD for one value', not any('s = 0' in t for t in p.pages[2][1]), [t for t in p.pages[2][1] if 'n = 1' in t])
bad = []
for v in (7, .1, 1 / 3, 2 ** .5, 1.23456789012, .0001, 9.99999999999):
    v = float('%.11e' % v)
    for n in (3, 7, 8, 11, 40):
        for m_ in (1, 3, 4) + ((2,) if n < 12 else ()):
            b = [v] * n if m_ != 3 else []
            p = L.run(W + [P(6)] + W + [P(m_), P(9)], {'D1': [v] * n, 'D2': b})
            if len(p.said) != 1 or not re.search('same|difference is 0', p.said[0]): bad.append((v, n, m_, p.said))
A('1 all values equal: each of the four pages says that there is nothing to test', not bad, '%d wrong: %s' % (len(bad), bad[:3]) if bad else '', 133)
# medians whose jackknife values are all equal
bad = []
for v in (2 ** .5, 1 / 3, .7):
    v = float('%.11e' % v); x = [v - 2, v - 1] + [v] * 9 + [v + 1, v + 3]; p = mine(x, [], [P(3), MORE, SK(1), MORE, X100, MORE, SK(3)] + W); e = []; ci(p, lab(p), x, 2, .95, e)
    if e or not any('0/0' in t for t in lab(p, -3)): bad.append((v, e))
A('1 a median with every jackknife value equal: a = 0/0 is said, no BCa is made up', not bad, bad or '', 3)
# round 126: z0 on that page, with no a (the data of the Virtual Calculator); it was 0, or the z0 of the run before
bad = []; seen = 0
for x in ([1, 2, 2, 2, 3], [1, 1, 5, 5, 5, 6], [2, 4, 4, 4, 4, 9, 9]):
    p = mine(x, [], [P(3), MORE, SK(1), MORE, X1000, MORE, SK(3)] + W); q = ' '.join(lab(p, -3)); P0_ = float(re.search(r'\)/B = ([\d.]+)', q).group(1)); z0 = -inv(ztail, P0_) if P0_ < .5 else inv(ztail, 1 - P0_); z = re.search(r'proportion = ([+-]?[\d.]+)', q); seen += abs(z0) > .001 and '0/0' in q
    if not z or abs(float(z.group(1)) - z0) > .51e-4: bad.append((x, P0_, z and z.group(1), round(z0, 4)))
A('1 no a: z0 on the BCa page still fits the proportion beside it', not bad and seen, bad or '%d of 3 with a z0 other than 0' % seen, 3)
# the largest values, and values too close together for 12 digits (these made the program run on without end)
bad = []; hi_ = [-98765432.5, 100000000, 45678912.25, -100000000, 77777777]; lo_ = [-55555555.5, 99999999, -100000000, 12345678.25, 1]
for m_ in (1, 2, 3, 4):
    p = mine(hi_, lo_ if m_ != 3 else [], [P(m_), ONCE, X100, X100, XY(200, 130), XY(60, 40)]); e = []; q = lab(p); m0 = L.p.vals
    if m_ == 1: perm(p, q, hi_, lo_, 1, 0, e)
    if m_ == 2: perm(p, q, hi_, lo_, 1, 0, e, [x - y for x, y in zip(hi_, lo_)])
    if m_ >= 3: ci(p, q, hi_, 1, .95, e, lo_ if m_ == 4 else None)
    if e or p.err: bad.append((m_, p.err, e))
    p = mine(hi_, lo_ if m_ != 3 else [], [P(m_), ONCE, X100] + ([MORE, SK(3), XY(100, 180)] + W * 2 if m_ < 3 else [MORE, SK(2)] + W)); bad += [(m_, p.err)] if p.err else []
A('1 values of 100,000,000: right, and no number is cut', not bad, bad or '', 8)
bad = []
for x in ([99999999, 99999999.5, 99999999.3, 99999999.1], [1000000, 1000000.00001, 1000000.00003], [1, 1.0000001, 1.00000003], [1e-20, 3e-20, 2e-20], [.00001, .00002, .00003]):
    for m_ in (1, 2, 3, 4):
        if m_ == 2 and x[0] == 99999999: continue        # the differences, 0.1 to 0.5, are far enough apart
        y = [] if m_ == 3 else [z * (1 + 1e-11) for z in x[::-1]]; p = L.run(W + [P(6)] + W + [P(m_), P(9)], {'D1': x, 'D2': y})
        if len(p.said) != 1 or not re.search('0.0001', p.said[0]) or p.err: bad.append((x, m_, p.err, p.said))
A('1 values that differ by less than 0.0001 or a ten-millionth of their size: refused with that sentence', not bad, bad[:4] or '', 20)
p = mine([99999999, 99999990, 99999970, 99999950], [], [P(3), X100, X100]); e = []; ci(p, lab(p), [99999999, 99999990, 99999970, 99999950], 1, .95, e); A('1 values just far enough apart are taken', not e and not p.err, e or '')
# the largest lists
r = random.Random(2); big, big2 = [round(r.gauss(50, 9), 1) for _ in range(1000)], [round(r.gauss(51, 9), 1) for _ in range(1000)]; bad = []
for m_, y in ((1, big2), (2, big2), (3, []), (4, big2)):
    p = mine(big, y, [P(m_)] + ([ONCE, X10] if m_ < 3 else [X100])); e = []
    if m_ == 1: perm(p, lab(p), big, big2, 1, 0, e); e += [] if 'too many' in p.G['RSXWHY'] else ['exact?']
    if m_ == 2: perm(p, lab(p), big, big2, 1, 0, e, [round(x - z, 1) for x, z in zip(big, big2)])
    if m_ >= 3: ci(p, lab(p), big, 1, .95, e, big2 if m_ == 4 else None)
    if p.err or e: bad.append((m_, p.err, e))
A('1 1,000 values in each list, the most that is taken: four pages', not bad, bad[:3] or '', 4)
# ---- runs: smallest, largest, stopped, the same seed twice
f = lambda s: mine(A5, B5, [P(1), ONCE, X10, X100], seed=s); a_, b_, c_ = f(77), f(77), f(78); v = a_.vals; A('1 the same seed twice gives the same 111 shuffles, another seed others; seed 0 is shown nowhere', v == b_.vals and v != c_.vals and any('seed 77' in t for t in lab(a_)), v[:4], 3)
p = mine(A5, B5, [P(1), X100, RES, X100], seed=5); A('1 Reset starts the seed again: the same 100 shuffles', len(p.vals) == 100 and p.vals == mine(A5, B5, [P(1), X100], seed=5).vals)
p = mine(A5, [], [P(3), X1000], seed=5); m_ = len(p.vals); e = []; ci(p, lab(p), A5, 1, .95, e); A('1 x1000', m_ == 1000 and not e, e or m_)
p = mine([1, 2, 4, 7], [], [P(3)] + [X1000] * 8 + [X100] * 9 + [X10] * 9 + [X100, X10, ONCE], seed=5); e = []; ci(p, lab(p), [1, 2, 4, 7], 1, .95, e)
A('1 the largest run, 9,000 resamples: x100 at 8,990 does 10 and says so, then x10 and Once are refused with the limit', len(p.vals) == 9000 and len(p.said) == 2 and all('9,000' in x for x in p.said) and not e and any('9,000' in t and 'most' in t for t in lab(p, -4)), (len(p.vals), p.said[:1], e, lab(p, -4)[-9:]), 3)
def esc(ev, at, **k):
    def pre(p): p.escat = at
    try: return mine(*ev, pre=pre, **k)
    finally: L.p.escat = 0
p = esc((A5, B5, [P(1), X1000]), 4); q = lab(p); e = []; perm(p, q, A5, B5, 1, 0, e); A('1 a run stopped by Esc keeps its 40 shuffles and says so', len(p.vals) == 40 and any('stopped by Esc after 40' in t for t in q) and not e, e or '')
p = esc((A5, [], [P(3), X1000]), 20); q = lab(p); laps += [('stopped', z) for z in two(p.scr[-2])]; e = []; ci(p, q, A5, 1, .95, e) if len(p.vals) >= 100 and any('BCa (' in t for t in q) else 0; A('1 a bootstrap stopped by Esc after 200: the intervals are those of the 200', len(p.vals) == 200 and not e and any('stopped by Esc after 200' in t for t in q), e or q[-4:])
p = esc((A5, B5, [P(1), MORE, SK(3), MORE]), 3); q = lab(p); A('1 an exact count stopped by Esc is not used, and says so', any('not used' in t for t in q) and p.G['RS_PX'] == -1 and not any(t.startswith('exact:') for t in q), q[-3:])
p = esc((big, [], [P(3), X100, MORE, SK(3)] + W), 2); q = lab(p, -3); j = ' '.join(q); A('1 a jackknife stopped by Esc: the BCa page says that, not "every Ji is equal"', 'stopped' in j and '0/0' not in j and 'from 0.00 to 0.00' not in j, j[-160:])
# ---- the settings form
bad = []
for s_, l_, w in ((-1, .95, 'seed'), (10000, .95, 'seed'), (2.5, .95, 'seed'), (1e60, .95, 'seed'), (5, .4999, 'level'), (5, .9991, 'level'), (5, 0, 'level'), (5, 1, 'level'), (5, 95, 'level'), (5, -1, 'level')):
    p = L.run(W + [P(7), F(s_, l_), P(9)])
    if len(p.said) != 1 or ('9,999' if w == 'seed' else '0.5 and 0.999') not in p.said[0] or p.G['RSSEED'] != 0 or p.G['RSLEV'] != .95: bad.append((s_, l_, p.said))
A('1 seed and level past their ends, negative, decimal: refused with the limits, and the old ones stay', not bad, bad or '', 10)
bad = []
for s_, l_ in ((0, .5), (1, .999), (9999, .955), (3, .9), (4, .501)):
    p = mine(A5 + B5, [], [P(3), X1000], seed=s_, lev=l_); e = []; ci(p, lab(p), A5 + B5, 1, l_, e); t = [x for x in lab(p) if 'percentile' in x][0]
    if e or p.said or not t.startswith('%g%% ' % round(100 * l_, 1)) or (s_ > 0) != any('seed' in x for x in lab(p)): bad.append((s_, l_, e, t))
A('1 seed and level at their ends: the intervals are for the level typed', not bad, bad or '', 5)
p = mine(A5 + B5, [], [P(3), X100, MORE, SK(4), SK(4), SK(4)], lev=.955); q = [[t for t in lab(p, i) if 'percentile' in t][0][:5] for i in (-4, -3, -2)]; A('2 Level goes round 90, 95, 99% and the page follows', [x.split('%')[0] for x in q] == ['99', '90', '95'], q)
# ---- Cancel
bad = []; same = lambda p: [t for t in lab(p)]; base = mine(A5, B5, [P(1), X100]); n = 0
for ev in ([ENT, P(0)], [K(20)], [XY(5, 5)], [ENT, P(9), W[0], W[0]], [ENT, P(10)] + W * 6, [MORE, SK(5)] + W * 6 + [MORE], [MORE, MORE]):
    p = mine(A5, B5, [P(1), X100] + ev); n += 1
    if same(p) != same(base) or p.err: bad.append((ev, p.err, [x for x in same(p) if x not in same(base)][:3]))
A('1 Cancel in the menu of actions, dead keys, Details and Help: the page is as it was', not bad, bad[:3] or '', n)
bad = []
for ev in ([P(5), P(0)], [P(7), NO], [P(8)] + W * 6, [P(6)]):
    p = L.run(W + [P(7), F(3, .95), P(6)] + W + ev[:1] + ev[1:] + ([W[0]] if ev == [P(6)] else []) + [P(1), X100, ESC, P(9)], {'D1': A5, 'D2': B5}); q = mine(A5, B5, [P(1), X100], seed=3)
    if same(p) != same(q): bad.append((ev, p.err))
p = L.run(W + [P(0)]); A('1 Cancel at the presets, the settings and the help: the data and settings stay; Cancel at the main menu ends', not bad and p.ret == 'ResampLab: no test run', bad or '', 5)
# ---- taps
p = mine([2, 2, 2, 5, 7], [2, 2, 9, 9, 1], [P(1)] + [XY(x, y) for x in range(44, 315, 9) for y in (35, 60, 120, 88)], seed=4); A2, B2 = sorted([2, 2, 2, 5, 7]), sorted([2, 2, 9, 9, 1]); bad = []
for (ev, q, _), (_, q2, _) in zip(p.pages[7:], p.pages[8:]):
    if ev and ev[0] == 'tap' and ev[2] < 85:
        t = [x for x in q2 if ' in A' in x or ' in B' in x]; g = A2 if ev[2] < 47 else B2; o = 'D1' if ev[2] < 47 else 'D2'; m = re.match(r'(\d+)', t[0].strip()) if t else None
        if not t or int(m.group(1)) not in g or o not in t[0]: bad.append((ev, t))
A('2 a tap on a value before any shuffle: it is in its own group', not bad, bad[:3] or '', 60)
p = mine([2, 2, 2, 5, 7], [2, 2, 9, 9, 1], [P(1), ONCE] + [XY(x, y) for x in range(44, 315, 9) for y in (35, 60)], seed=4); mem = p.G['RSMEM']; val_ = p.G['RSV']; org = p.G['RSORIG']; bad = []
for (ev, q, _), (_, q2, _) in zip(p.pages[7:], p.pages[8:]):
    if ev and ev[0] == 'tap' and ev[2] < 85:
        t = [x for x in q2 if ' in A' in x or ' in B' in x]; grp = 1 if ev[2] < 47 else 2
        if not t: bad.append((ev, t)); continue
        v = float(t[0].split()[0]); cA = sum(1 for x, m, o in zip(val_, mem, org) if m == grp and abs(x - v) < 1e-9 and o == 1); cB = sum(1 for x, m, o in zip(val_, mem, org) if m == grp and abs(x - v) < 1e-9 and o == 2)
        w = ('came from D1' if cA else 'came from D2') if cA + cB == 1 else '%d from D1, %d from D2' % (cA, cB)
        if w not in t[0]: bad.append((t[0], cA, cB))
A('2 a tap on tied values after a shuffle says how many came from each group', not bad, bad[:3] or '', 60)
p = mine([2, 2, 2, 5, 7, 7], [], [P(3), ONCE] + [XY(x, 60) for x in range(44, 315, 9)], seed=4); c = {v: sum(m for m, x in zip(p.G['RSMLA'], p.G['RSX']) if x == v) for v in (2, 5, 7)}; bad = []
for _, q, _ in p.pages[8:]:
    for t in q:
        m = re.match(r'(\d+)\s+: picked (\d+) time', t)
        if m and int(m.group(2)) != c[int(m.group(1))]: bad.append((t, c))
A('2 a tap on a stack of a resample gives the dots of the whole stack', not bad and any('picked' in t for _, q, _ in p.pages for t in q), bad[:2] or c, 31)
hx = LISTS['one far-out value']; hx = ([round(random.Random(1).gauss(0, 1), 1) for _ in range(30)] , [round(random.Random(2).gauss(0, 1), 1) for _ in range(29)] + [60]); p = mine(*hx, [P(1), X1000] + [XY(x, 130) for x in range(43, 316, 4)], seed=4); bad = []; m0 = p.vals; ends = ' '.join(t for _, q, _ in p.pages for t in q)
for _, q, _ in p.pages[8:]:
    for t in q:
        m = re.match(r'(.*): ([\d,]+) \(([\d,]+) in tail\)', t)
        if not m: continue
        c = int(n4(m.group(2))); w = m.group(1); z = [num(x) for x in re.findall(r'-?\d[\d.,]*\d|-?\d', w.replace('..', ' '))]; ep = .06
        lo_, hi_ = (z[0], z[1]) if len(z) == 2 else (-1e99, z[0]) if 'below' in w else (z[0], 1e99); n1 = sum(lo_ + ep < x < hi_ - ep for x in m0); n2 = sum(lo_ - ep <= x <= hi_ + ep for x in m0)
        if not n1 <= c <= n2: bad.append((t, n1, n2))
A('2 a tap on a bar gives the count between its two ends, also for the end bars, which hold what lies further out', not bad and ' and more: ' in ends, bad[:3] or '', 69)
far = [0.0, 1.0]; few = [float(i % 7) for i in range(49)] + [900.0]; p = mine(far, few, [P(1), MORE, SK(3)] + [XY(x, 130) for x in (313, 43)], seed=4); al = every(far, few, 1); q = [t for _, q, _ in p.pages for t in q if 'in tail' in t]
m = re.match(r'(-?[\d.,]+) and more: (\d+) of 1,326', q[0]) if q else None; m2 = re.match(r'below (-?[\d.,]+): ([\d,]+) of 1,326', q[-1]) if q else None
A('2 the first and last bar of the exact picture, with values past the picture: their counts are right', bool(m) and bool(m2) and int(m.group(2)) == sum(x > num(m.group(1)) - .06 for x in al) and int(n4(m2.group(2))) == sum(x < num(m2.group(1)) + .06 for x in al), q)
# ---- point 2: words on each other, menus, the BCa entry
bad = []
for ev in ([P(3), X100, X1000], [P(4), X100], [P(3), X10, X100, X1000]):
    p = mine(big[:300], big2[:280] if ev[0][1] == 4 else [], ev, tmax=50); laps += [(str(ev), z) for s_ in p.scr for z in two(s_)]; bad += [t for t in lab(p) if 'capped at' in t]
A('2 no two texts of a page stand on each other, a capped or stopped run too', not laps, '%d: %s' % (len(laps), laps[:2]) if laps else bad[:1])
p = mine(A5, B5, [P(4), X100, ENT, P(8)]); A('2 "BCa details" in the menu of actions for two groups says why there is none', len(p.said) == 1 and 'one' in p.said[0], p.said)
p = mine([3, 5, 9, 2, 8], [], [P(3), MORE, SK(1), SK(1), SK(1)]); A('3 the 10% trimmed mean of 5 values: the page says that none is left out', any('none' in t for t in lab(p)), [t for t in lab(p) if 'trim' in t])
# details: the arithmetic of its sentences, for counts 0, some and all
bad = []
for a, b, ha in ((A5, B5, 0), (A5, B5, 1), (A5, B5, 2), ([100, 101, 102, 103, 104, 105], [1, 2, 3, 4, 5, 6], 0), ([1, 2, 3], [1, 2, 3], 0)):
    for run in ([], [ONCE], [X10], [X100, X10]):
        for ex in ([], [MORE, SK(3), SK(3), MORE]):
            p = mine(a, b, [P(1), MORE] + [SK(1)] * ha + [MORE] + run + ex + [XY(100, 180)] + W * 2); j = ' '.join([q for _, q, _ in p.pages if q and q[0] == 'What the shuffles show'][0]); B = len(p.vals); ob = mean(a) - mean(b); c = tail(p.vals, ob, ha, 1e-9); al = every(a, b, 1); x = tail(al, ob, ha, 1e-9); e = []
            m = re.search(r'Random: ([\d,]+) of ([\d,]+) shuffles? as extreme, p = ([\d,]+)/([\d,]+)', j)
            if (B > 0) != bool(m) or m and (int(n4(m.group(1))), int(n4(m.group(2)))) != (c, B): e.append((c, B))
            m = re.search(r'= (0\.\d+)\. Plus-one|= (0\.\d+)\.  Plus-one', j)
            if 'give or take' in j and abs(float(m.group(1) or m.group(2)) - math.sqrt(c / B * (1 - c / B) / B)) > .51e-4: e.append('margin')
            if ('give or take' in j) != (0 < c < B): e.append('margin shown?')
            if ex and not re.search(r'Exact: all %s splits listed; %s as extreme' % (format(len(al), ','), format(x, ',')), j): e.append(('exact', x))
            pp = x / len(al) if ex else c / B if B else None; m = re.search(r'turn up about ([\d.]+) of the time', j)
            if pp is not None and pp >= 1e-4 and (not m or abs(float(m.group(1)) - pp) > .51e-4): e.append(('sentence', pp))
            if e: bad.append((a, ha, len(run), bool(ex), e, j[-300:]))
A('2 the Details page for counts of 0, some and all, with and without the exact count: 40 pages', not bad, bad[:2] or '', 40)
# interval page and BCa page
p = mine(big[:25], [], [P(3), X1000, MORE, SK(2)] + W + [SK(3)] + W); q = [z for _, z, _ in p.pages if z and 'intervals, B' in z[0]][0]; v = np.array(p.vals); x = big[:25]; lo, hi = np.quantile(v, [.025, .975]); ob = mean(x); h = inv(lambda t: ttail(24, t), .025) * sd(x) / 5; e = []
for lab_, (u, w) in {'percentile': (lo, hi), 'basic': (2 * ob - hi, 2 * ob - lo), 't': (ob - h, ob + h)}.items():
    m = re.search(r'%s: \((-?[\d.,]+), (-?[\d.,]+)\), width ([\d.,]+)' % lab_, [t for t in q if t.startswith(lab_ + ':') and '(' in t][0])
    if abs(num(m.group(1)) - u) > .5001 * unit(m.group(1)) or abs(num(m.group(2)) - w) > .5001 * unit(m.group(2)) or abs(num(m.group(3)) - (w - u)) > .5001 * unit(m.group(3)): e.append((lab_, m.group(0), u, w))
q = ' '.join([z for _, z, _ in p.pages if z and z[0].startswith('BCa: bias')][0]); nb, eq = (v < ob - 1e-9).sum(), (abs(v - ob) <= 1e-9).sum(); P0_ = (nb + eq / 2) / 1000
if '%d below it, %d equal' % (nb, eq) not in q or abs(float(re.search(r'\)/B = ([\d.]+)', q).group(1)) - P0_) > .51e-4: e.append((nb, eq))
z0 = -inv(ztail, P0_) if P0_ < .5 else inv(ztail, 1 - P0_)
if abs(float(re.search(r'proportion = ([+-][\d.]+)', q).group(1)) - z0) > .51e-4: e.append(('z0', z0))
jk_ = [mean(x[:i] + x[i + 1:]) for i in range(25)]; mj = mean(jk_); a_ = sum((mj - z) ** 3 for z in jk_) / 6 / sum((mj - z) ** 2 for z in jk_) ** 1.5
if abs(float(re.search(r'\^1\.5\) = ([+-][\d.]+)', q).group(1)) - a_) > .51e-4: e.append(('a', a_))
A('2 the interval page and the BCa page: every number from the 1,000 values drawn', not e, e or '', 2)
# ---- presets.  R: sum over combn for 5 v 5 = 12 of 252; Darwin 1,726 (two-sided) and 863 of 32,768 (R: expand.grid over all 2^15 signs; and signs() here)
p = L.run(W + [P(5), P(4)] + W + [MORE, SK(3), SK(1), ESC, P(9)]); q = [' '.join(lab(p, i)) for i in (-3, -2)]; dd = [6.125, -8.375, 1, 2, .75, 2.875, 3.5, 5.125, 1.75, 3.625, 7, 3, 9.375, 7.5, -6]; s = signs(dd); c2 = sum(k_ for v, k_ in s.items() if abs(v) >= sum(dd) - 1e-9)
A('2 Darwin: 1,726 of 32,768 two-sided and 863 one-sided', c2 == 1726 and 'exact: 1,726 of all 32,768' in q[0] and 'exact: 863 of all 32,768' in q[1], q[0][-120:])
p = L.run(W + [P(5), P(6)] + W + [MORE, SK(3), ESC, P(9)]); A('2 5 v 5: 12 of 252 (R: combn)', any('exact: 12 of all 252' in t for t in lab(p)))
bad = [i for i, n in ((1, 'mock'), (2, 'Average'), (3, 'Rossi'), (4, 'maize'), (5, 'BJS'), (6, 'ILLUSTRATIVE')) for p in [L.run(W + [P(5), P(i)] + W + [X10, ESC, P(9)])] if p.err or n not in ' '.join(t for _, q, _ in p.pages for t in q)]; A('1 each preset loads and runs', not bad, bad or '', 6)
# ---- point 3
h = ' '.join(t for _, q, _ in L.run(W + [P(8)] + W * 6 + [P(9)]).pages for t in q)
for t, w in (('exact: at most 2,000 splits, and why', '2,000 splits, to keep the time short'), ('at most 9,000 resamples, and why', '9,000 resamples, since a list on the Prime holds 10,000'), ('intervals only from B = 100, and why', 'from B = 100, too few before'), ('B = 2/(1 - level), and why', r'2/\(1 - level\) or more'), ('the ends lie between two values as in R', 'quantile'), ('the 10% trimmed mean leaves out n/10 at each end', r'trimmed.*n/10'), ('the plus-one rule', r'\(count \+ 1\)/\(B \+ 1\)'), ('the cut to about 60 s', '60 s'), ('results that differ by rounding only count as equal', 'Equal to about 9 digits counts as equal: rounding'), ('use B of 1,000 or more for BCa', '1,000')):
    A('3 in help: ' + t, re.search(w, h) is not None)
A('2 no paragraph of a page or of help loses its last words', not LOST, LOST or '')
A('1 every number field takes numbers only (the calculator refuses a list there)', not L.loose, L.loose or '')
A('1 2 no stop and no text past an edge in %d sessions' % L.n, not L.bad, L.bad[:4] or '')
long_ = too_long('ResampLab_beta_ver06', RETS); A('2 what Quit gives fits the five lines of the calculator\'s box, in all %d texts of these sessions (beta ver05)' % len(RETS), len(RETS) > 40 and not long_, long_[:3] or '')
T.end()
