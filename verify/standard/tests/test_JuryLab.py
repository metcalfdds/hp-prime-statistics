"""test_JuryLab.py: JuryLab beta ver06 against points 1 to 3 of verify/standard/README.md, in the second runner.
Independent numbers: the binomial and the hypergeometric worked out here with whole numbers and exact fractions, never with the program's own recursion."""
from fractions import Fraction as Fr
from decimal import Decimal
from math import comb
import itertools, random
from kit_lab import *
from ppl2 import PPLError
FILE = next(p for p in ('candidates/JuryLab_beta_ver06.txt', 'programs/JuryLab_beta_ver06.txt') if os.path.exists(REPO + p))
L = Lab(FILE, 'JURYLAB', quiet=('jbMany',))
E1 = [K(30)]; END = [K(4)]; TI, DV, MN, Q = '\u00d7', '\u00f7', '\u2212', '"'
M = lambda n: [S(6), P(n)]; CASE = lambda n: M(1) + [P(n), K(30)]; STEP = lambda s: [S(s)]; TYPE = lambda *a: M(3) + [F(*a)]
one = lambda t: re.sub(' +', ' ', ' '.join(t))
def rd(v, d): q = 10 ** d; return Fr(math.floor(abs(v) * q + Fr(1, 2)), q) * (1 if v >= 0 else -1)
def sig(v, n):
    e = 0
    while v >= Fr(10) ** (e + 1): e += 1
    while v < Fr(10) ** e: e -= 1
    q = Fr(10) ** (n - 1 - e); return Fr(math.floor(v * q + Fr(1, 2))) / q
def tx(v):
    s = '{:,.9f}'.format(Decimal(v.numerator) / Decimal(v.denominator)); return s.rstrip('0').rstrip('.')
def pc(p):
    "a probability as the pages must show it"
    v = 100 * p
    if v < Fr(1, 10 ** 8): return 'under 0.00000001%'
    if v > Fr(999, 10): return '100%' if p >= Fr(99999999999, 10 ** 11) else 'over 99.9%'
    return tx(rd(v, 1) if v >= 10 else sig(v, 2)) + '%'
def onein(p):
    if p < Fr(1, 10 ** 10): return ', under 1 in 10 billion'
    r = sig(p, 2); return '' if r >= Fr(1, 20) else ', about 1 in ' + tx(rd(sig(1 / r, 2), 0))
def exact(st, a, b, n, x):
    "-> lo, hi, the expected number, {k: probability}, one side, both sides, high"
    if st == 1:
        p = Fr(str(a)) / 100; lo, hi, e = 0, n, n * p; u, w = p.numerator, p.denominator; d = {k: Fr(comb(n, k) * u ** k * (w - u) ** (n - k), w ** n) for k in range(n + 1)}
    else:
        lo, hi, e = max(0, n - b), min(n, a), Fr(n * a, a + b); t = comb(a + b, n); d = {k: Fr(comb(a, k) * comb(b, n - k), t) for k in range(lo, hi + 1)}
    up = x >= e; return lo, hi, e, d, sum(v for k, v in d.items() if (k >= x if up else k <= x)), sum(v for v in d.values() if v <= d[x]), up
G = lambda r, n: r.G['JB' + n]
near = lambda a, b, t=2e-10: abs(float(a) - float(b)) <= t * max(float(abs(b)), 1e-300)

# ---- point 2: the numbers behind the pages, at once for many tables ----
def core(st, a, b, n, x, prec=False):
    p = L.fresh(); p.prec = prec; L.f('jbInit'); p.G['JBST'] = st; L.f('jbPut', st, a, b, n, x, 0); L.f('jbCalc'); g = p.G
    lo, hi, e, d, o, t, up = exact(st, a, b, n, x); tol = 5e-9 if prec else 2e-10
    good = g['JBLO'] == lo and len(g['JBPR']) == hi - lo + 1 and near(g['JBEX'], e) and near(g['JBP1'], o, tol) and near(g['JBP2'], t, tol) and g['JBUP'] == up and all(near(v, d[lo + i], tol) for i, v in enumerate(g['JBPR']) if d[lo + i] > Fr(1, 10 ** 300))
    return [] if good else [(st, a, b, n, x, g['JBP1'], float(o), g['JBP2'], float(t))]
rng = random.Random(11)
pool = [(1, a, 0, n, x) for a in (.1, .5, 1, 7.28, 12.5, 27, 33.33, 50, 79.1, 95, 99.9) for n in (10, 11, 60, 100, 299, 300) for x in sorted({0, 1, n // 3, n // 2, n - 1, n})]
b = sum((core(*z) for z in pool), []); C.ok('pool: %d communities, sizes and counts against exact fractions: each probability, the expected number, one side and both sides' % len(pool), not b, b[:2])
tab = []
for _ in range(700):
    a = rng.randint(1, 99); c = rng.randint(1, 100 - a); n = rng.randint(1, a + c - 1); lo, hi = max(0, n - c), min(n, a); tab.append((rng.choice((2, 3)), a, c, n, rng.randint(lo, hi)))
tab += [(2, a, c, n, x) for a, c in ((1, 1), (1, 99), (99, 1), (50, 50), (2, 34), (1, 5)) for n in {1, a + c - 1, (a + c) // 2} for x in {max(0, n - c), min(n, a)}]
b = sum((core(*z) for z in tab), []); C.ok('strikes and juries: %d tables, the same against exact whole-number counts (Fisher\'s exact test)' % len(tab), not b, b[:2])
b = sum((core(*z, prec=True) for z in pool[::3] + tab[::4]), []); C.ok('  and with every result rounded to the 12 digits that the calculator keeps', not b, b[:2])

# ---- point 2: the deals ----
def chi(st, a, c, n, m=20000, seed=3):
    p = L.fresh(seed); L.f('jbInit'); p.rng.seed(seed); p.G['JBST'] = st; L.f('jbPut', st, a, c, n, max(0, n - c) if st > 1 else 0, 0); L.f('jbCalc'); lo, hi, e, d, *_ = exact(st, a, c, n, max(0, n - c) if st > 1 else 0); t = {}
    for _ in range(m): k = L.f('jbDeal1'); t[k] = t.get(k, 0) + 1
    if not all(lo <= k <= hi for k in t): return [(st, a, c, n, 'outside', t)]
    x2 = df = 0; oo = ee = 0
    for k in range(lo, hi + 1):
        oo += t.get(k, 0); ee += m * float(d[k])
        if ee >= 10: x2 += (oo - ee) ** 2 / ee; df += 1; oo = ee = 0
    df = max(1, df - 1); z = ((x2 / df) ** (1 / 3) - (1 - 2 / (9 * df))) / math.sqrt(2 / (9 * df)); return [] if z < 3.7 else [(st, a, c, n, x2, df)]
D_ = [(1, 50, 0, 60), (1, 27, 0, 90), (1, 7.28, 0, 100), (1, 79.1, 0, 40), (1, 99.9, 0, 300), (1, .1, 0, 300), (2, 14, 22, 10), (3, 14, 22, 12), (2, 11, 31, 14), (2, 10, 23, 10), (3, 6, 20, 12), (2, 99, 1, 50), (2, 3, 4, 6)]
b = sum((chi(*z) for z in D_), []); C.ok('the deals: 20,000 for each of %d pools, strikes and juries follow the exact probabilities (chi-square)' % len(D_), not b, b)
p = L.fresh(9); L.f('jbInit'); p.rng.seed(9); p.G['JBST'] = 1; L.f('jbPut', 1, 27, 0, 90, 7, 0); L.f('jbCalc'); t = [L.f('jbDeal1') for _ in range(200000)]; d = exact(1, 27, 0, 90, 7)[3]; b = []
for lo, hi in ((0, 10), (38, 39), (40, 90)): o, e = sum(lo <= k <= hi for k in t), 200000 * float(sum(d[k] for k in range(lo, hi + 1))); b += [(lo, hi, o, e)] if abs(o - e) > 4 * math.sqrt(e) else []
C.ok('  and far out, too: 200,000 pools of 90 at 27%, with 10 or fewer, 38 or 39, and 40 or more', not b, b)
r = L.run(E1 + [S(2), S(4), S(1), S(2), S(3), K(4)] + END); g = r.G; tl = g['JB_VALS']
C.ok('1, 100 and 500 make 601 deals, and JB_VALS keeps them with those as far out as the real one', tl[5] == 601 and 0 < tl[6] < 40 and tl[:3] == [2, 7, 10], tl)
r = L.run(E1 + [S(2), S(4), S(3)] + [K(4)] + END); t = one(txt(r, pages(r)[-2])); fa = r.G['JB_VALS'][6]
C.ok('the page of deals: the count, its percent and the exact one', '7 or more: %d of 500 deals, %s' % (fa, pc(Fr(int(fa), 500))) in t and 'Exact: 2.4%.' in t and 'Each deal strikes 10 of the 36 eligible people.' in t, t)
bars = lambda r, i, c: [q for q in r.screens[i][1] if q[0] == 'R' and q[4] == 160 and q[6] == c]
i = pages(r)[-2]; C.ok('  one magenta bar for each number from 7 on that was dealt', 1 <= len(bars(r, i, 0xC800C8)) <= 4 and len(bars(r, i, 0x96A0AF)) >= 6)
r = L.run(E1 + [S(2), S(4)] + [S(3)] * 11 + [K(4)] + END); C.ok('the page stops at 5,000 deals and says so', r.G['JB_VALS'][5] == 5000 and find(r, 'Limit of 5,000 deals. Tap Clear to start over.') != [])
r = L.run(E1 + TYPE(.1, 300, 300) + [S(4), S(3), K(4)] + END); i = pages(r)[-2]; q = [z[1] for z in bars(r, i, 0x96A0AF)]; tk = [z[1] for z in r.screens[i][1] if z[0] == 'R' and z[2] == 163 and z[4] == 168]
C.ok('300 people at 0.1% with a count of 300: each bar has its own place at the left end, and the count stands at the right end', len(set(q)) == len(q) >= 2 and max(q) < 30 and tk[0] > 300, (q, tk))
r = L.run(E1 + [S(4), S(3), S(4), K(4)] + END); C.ok('Clear takes every deal away', r.G['JB_VALS'][5:7] == [0, 0])
r = L.run(E1 + [S(4), S(3), K(4)] + END, esc=2); C.ok('Esc stops a long deal, keeps what was dealt and says so', 0 < r.G['JB_VALS'][5] < 500 and find(r, 'You stopped the deals.') != [], r.G['JB_VALS'])
def tk0(ev): L.p.ticks = 0; return L.run(E1 + ev + END)
r = tk0([S(4), S(3), K(4), K(2)]); r2 = tk0([K(2), S(4), S(3), K(4)]); r3 = tk0([S(4), S(3), K(4)])
C.ok('a changed number counts the same deals anew: 500 deals and then Up give what Up and then 500 deals give', r.G['JB_VALS'] == r2.G['JB_VALS'] and r.G['JB_VALS'][5] == 500 and r.G['JB_VALS'][6] > r3.G['JB_VALS'][6], (r.G['JB_VALS'], r3.G['JB_VALS']))
r = L.run(E1 + [S(4), S(2), K(4), S(2), S(1)] + END); C.ok('another step starts with no deals', r.G['JB_VALS'][5] == 0)
o = set()
for tk in (1000, 1001, 5317, 98765): L.p.ticks = tk; q = L.run(E1 + [S(4), S(1), K(4)] + END); o.add((tuple(q.G['JBQO']), q.G['JBLS']))
L.p.ticks = 0; C.ok('calculators whose RANDOM starts at the same place deal and ask differently, because the clock is mixed in', len(o) > 1, o)

# ---- point 2: every word and number of the main page and the page of the math ----
NAMES = {1: ('women', 'men'), 2: ('Black people', 'others'), 3: ('men', 'women'), 4: ('Black people', 'others'), 5: ('Black people', 'others'), 6: ('Black people', 'white people'), 0: ('the group', 'others')}
def page(ev, st, a, c, n, x, who, prec=False):
    lo, hi, e, d, o, t, up = exact(st, a, c, n, x); r = L.run(E1 + ev + [TAP(100, 165), K(30)] + END, prec=prec); bad = []
    if r.err or r.left: return [(r.err, r.left, r.msgs)]
    pg = pages(r); m, h = one(txt(r, pg[-3])), one(txt(r, pg[-2])); gr, ot = NAMES[who]; N = a + c if st > 1 else 0; A = Fr(str(a)); gi = 'in the group' if gr == 'the group' else gr
    def want(t, *z): bad.extend([(w, t[:900]) for w in z if w not in t])
    orf = '{:,}'.format(x) + (' or more' if up and x < hi else ' or fewer' if not up and x > lo else ''); E_ = rd(e, 1); df = rd(x - E_, 1); shown = sig(o, 2)
    want(m, 'Step %d.' % st, 'Magenta: %s. Gray: %s.' % (gr, ot), '%d of %d %s: %s' % (x, n, ('in the pool', 'strikes', 'on the jury')[st - 1], gr), 'Expect %s%s (%d %s %s). ' % ('' if E_ == e else 'about ', tx(E_), n, TI, tx(A) + '%' if st == 1 else '%d %s %d' % (a, DV, N)) + ('Counts agree as shown.' if df == 0 else 'The count is %s %s.' % (tx(abs(df)), 'higher' if df > 0 else 'lower')))
    pt = lambda u, v: tx(rd(Fr(100 * u, v), 1)) + '%'
    want(m, 'The community: %s%% %s. The pool: %s.' % (tx(A), gi, pt(x, n)) if st == 1 else 'Struck: %s of %s, %s of %s.' % (pt(x, a), gr, pt(n - x, c), ot) if st == 2 else 'The %d eligible: %s %s. The jury: %s.' % (N, pt(a, N), gi, pt(x, n)))
    want(m, '%s, the probability of %s would be %s%s.' % (('If the pool were drawn at random', 'If the strikes were random', 'If the jury were chosen at random')[st - 1], orf, pc(o), onein(o)), 'Very unusual if random: below 1%' if shown < Fr(1, 100) else 'Unusual if random: below 5%' if shown < Fr(1, 20) else 'Not unusual if random: 5% or more')
    men = [q for q in r.screens[pg[-3]][1] if q[0] == 'R' and q[2] >= 33 and q[4] <= 98 and q[5] in (0xC800C8, 0x96A0AF)]; per = 1 if (N if st == 2 else n) > 100 else 3
    if len(men) != per * (N if st == 2 else n) or sum(q[5] == 0xC800C8 for q in men) != per * (a if st == 2 else x): bad.append(('people', len(men)))
    if st == 2 and sum(q[0] == 'L' for q in r.screens[pg[-3]][1]) != 4 * n: bad.append(('crosses',))
    want(h, 'Exactly %d: %s. One side, %s: %s.' % (x, pc(d[x]), orf, pc(o)), 'Both sides include every count no more likely than %d: %s.' % (x, pc(t)))
    if st == 1:
        P_ = rd(Fr(100 * x, n), 2); g = rd(A - P_, 2); want(h, 'Expected count = %d people %s %s%% = %s.' % (n, TI, tx(A), tx(e)), 'Even with the same gap, pool size can affect the probability.', 'binomial distribution'); w = tx(rd(100 * abs(g) / A, 1))
        want(h, *(['Both percentages round to %s%%. No gap shows.' % tx(A)] if g == 0 else ['%s%% %s %s%% = %s percentage points.' % ((tx(A), MN, tx(P_), tx(g)) if g > 0 else (tx(P_), MN, tx(A), tx(-g))), '%s %s %s = %s%%.' % (tx(abs(g)), DV, tx(A), w)]))
        if ('Absolute disparity = ' in h and 'Comparative disparity = ' in h) != (g > 0): bad.append(('names of the gap', h))
    else:
        R1, R2 = rd(Fr(100 * x, a), 2), rd(Fr(100 * (n - x), c), 2); want(h, 'Draw %d of %d people without replacement.' % (n, N), 'Expected count = %d %s %d %s %d = %s%s.' % (n, TI, a, DV, N, '' if rd(e, 2) == e else 'about ', tx(rd(e, 2))), '%s: %d of %d %s, or %s%%, and %d of %d %s, or %s%%.' % ('Struck' if st == 2 else 'Seated', x, a, gi, tx(R1), n - x, c, ot, tx(R2)), 'hypergeometric distribution', "Fisher's exact test")
        want(h, 'We cannot divide by a rate of zero. The ratio is undefined.' if R2 == 0 else '%s %s %s = %s.' % (tx(R1), DV, tx(R2), tx(rd(R1 / R2, 2))))
    V = r.G['JB_VALS']; good = V[:3] == [st, x, n] and near(V[3], e) and near(V[4], o, 1e-8) and V[5:] == [0, 0, 0, 0]
    return bad + ([] if good and r.ret == 'JuryLab. %d of %d %s, probability %s. See JB_VALS' % (x, n, ('in the pool', 'strikes', 'on the jury')[st - 1], pc(o)) else [('kept', V, r.ret)])
CS = [([S(1)], 1, 50, 0, 60, 21, 1), ([S(2)], 2, 14, 22, 10, 7, 1), ([S(3)], 3, 14, 22, 12, 3, 1), (CASE(2), 1, 27, 0, 90, 7, 2), (CASE(3), 2, 10, 23, 10, 9, 3), (CASE(4), 2, 11, 31, 14, 10, 4), (CASE(4) + [S(3)], 3, 11, 31, 12, 1, 4), (CASE(5), 1, 7.28, 0, 100, 3, 5), (CASE(6), 2, 6, 20, 6, 5, 6), (CASE(6) + [S(3)], 3, 6, 20, 12, 1, 6)]
b = [(z[1:], w) for z in CS for w in [page(*z)] if w]; C.ok('the made-up county and the five cases, all %d steps that have numbers: every number and sentence of the main page and of the math' % len(CS), not b, b[:1] or '')
typed = []
for a, n, xs in ((50, 10, (0, 5, 10)), (.1, 300, (0, 1, 300)), (99.9, 300, (0, 299, 300)), (33.33, 101, (20, 34, 60)), (7.28, 60, (3,)), (20, 25, (5, 1, 2)), (79.1, 220, (100,)), (50, 100, (41, 42, 58, 59)), (.55, 10, (0, 3))): typed += [(TYPE(a, n, x), 1, a, 0, n, x, 0) for x in xs]
for a, c, n, xs in ((1, 1, 1, (0, 1)), (99, 1, 50, (49, 50)), (1, 99, 50, (0, 1)), (50, 50, 99, (49, 50)), (50, 50, 50, (0, 25, 50)), (2, 34, 10, (2, 0)), (12, 8, 5, (3, 5, 0)), (30, 70, 10, (3, 0, 10))): typed += [([S(st)] + TYPE(a, c, n, x), st, a, c, n, x, 0) for st in (2, 3) for x in xs]
b = [(z[1:], w) for z in typed for w in [page(*z)] if w]; C.ok('%d sets of typed numbers, with the ends of every range: the same' % len(typed), not b, b[:1] or '')
b = [(z[1:], w) for z in CS + typed[::3] for w in [page(*z, prec=True)] if w]; C.ok('  and with every result rounded to the 12 digits that the calculator keeps', not b, b[:1] or '')
b = []
for x in range(0, 61):
    k = [K(2)] * (x - 21) if x > 21 else [K(12)] * (21 - x); w = page(k, 1, 50, 0, 60, x, 1); b += [(x, w)] if w else []
for x in range(0, 11):
    k = [K(2)] * (x - 7) if x > 7 else [K(12)] * (7 - x); w = page([S(2)] + k, 2, 14, 22, 10, x, 1); b += [(x, w)] if w else []
C.ok('Up and Down through every number of the first pool (0 to 60) and the first strikes (0 to 10): the same', not b, b[:1] or '')
def stops(d):
    try: L.p.b_ROUND(1e-30, d); return False
    except PPLError: return True
C.ok('  ROUND to more than 12 decimals stops this runner, as it stops the calculator, and very small probabilities were among those numbers (beta ver01 and ver02 stopped at 5 of 60)', stops(13) and stops(-13) and not stops(12) and exact(1, 50, 0, 60, 0)[4] < Fr(1, 10 ** 11))

# ---- point 2: the cases against the numbers of the opinions ----
FACT = {2: ({1: (27, 0, 90, 7)}, ('At least 7 of 90 people called were Black.', '27.1%', 'The Court assumed 27% of the list was Black.', 'We use 7 as an example.', '0.000006 for 7.', 'about 0.0000035 for exactly 7 and 0.0000045 for 7 or fewer.', '385 U.S. 545, footnote 2')), 3: ({2: (10, 23, 10, 9)}, ('10 men and 23 women remained eligible', '9 of 10 strikes on men', 'all but one strike on women', '511 U.S. 127', 'gives no jury size', 'neither side may strike a prospective juror solely because of gender')),
        4: ({2: (11, 31, 14, 10), 3: (11, 31, 12, 1)}, ('11 Black people and 31 others were eligible', '10 of their 14 strikes on Black people and 4 on the others', 'One Black juror served.', 'Happenstance is unlikely to produce this disparity.', '545 U.S. 231', '537 U.S. 322 (2003)', 'We assume a jury of 12.')),
        5: ({1: (7.28, 0, 100, 3)}, ('7.28%', '60 to 100 people', 'At most 3', 'We use 3 of 100 as one example.', 'In 100 random draws at 7.28%, the probability of 3 or fewer is about 6.1%.', '559 U.S. 314')), 6: ({2: (6, 20, 6, 5), 3: (6, 20, 12, 1)}, ('26 prospective jurors, 6 Black and 20 white.', '5 of its 6 strikes on Black prospective jurors', 'One Black juror and 11 white jurors', 'The majority said the State tried to strike 41 of the 42', 'lacks race data on prospective jurors in trial 5', '588 U.S. 284'))}
b = []
for n, (g, w) in FACT.items():
    r = L.run(E1 + CASE(n) + END); t = one(txt(r, pages(r)[2])); has = [s for s in (1, 2, 3) if G(r, 'HAS')[s - 1]]
    if has != sorted(g) or any([G(r, v)[s - 1] for v in ('PA', 'PB', 'PN', 'PX')] != list(g[s]) for s in g) or not all(z.replace('\u201c', Q) in t for z in w): b.append((n, has, t))
C.ok('each case holds the counts of its opinion and shows them on its page', not b, b[:1])
f = lambda st, a, c, n, x: exact(st, a, c, n, x)[4]
C.ok('the numbers that the words quote: Whitus .0000045 and .0000035, Berghuis 6.1%, Flowers 1 in 1,900 and 12%, two of 36 about 7%, the quiz 2.4% and 20%', tx(sig(f(1, 27, 0, 90, 7), 2)) == '0.0000045' and tx(sig(exact(1, 27, 0, 90, 7)[3][7], 2)) == '0.0000035' and rd(100 * f(1, 7.28, 0, 100, 3), 1) == Fr(61, 10) and rd(sig(1 / f(2, 6, 20, 6, 5), 2), 0) == 1900 and rd(100 * f(3, 6, 20, 12, 1), 0) == 12 and rd(100 * f(2, 2, 34, 10, 2), 0) == 7 and pc(f(2, 14, 22, 10, 7)) == '2.4%' and pc(f(3, 14, 22, 12, 3)) == '20%')
b = []
for n, s in ((2, 2), (2, 3), (3, 1), (3, 3), (4, 1), (5, 2), (5, 3), (6, 1)):
    r = L.run(E1 + CASE(n) + [S(s), K(2), K(12), TAP(300, 107), TAP(100, 165), S(4)] + M(4) + END); t = one(txt(r, pages(r)[-1]))
    if 'This example skips ' + ('the pool.', 'the strikes.', 'the jury.')[s - 1] not in t or r.err or r.left or r.G['JB_VALS'] != [s, 0, 0, 0, 0, 0, 0, 0, 0] or r.ret != 'JuryLab. See JB_VALS' or any('Deal at Random' in txt(r, i) for i in pages(r)): b.append((n, s, t, r.err, r.ret))
C.ok('the 8 steps that a case does not give: the page says so, and no key, tap, deal or menu line shows a number there', not b, b[:1])
r = L.run(E1 + CASE(3) + [S(3)] + TYPE(10, 23, 12, 0) + END); C.ok('  the student can type numbers for such a step', r.G['JB_VALS'][:3] == [3, 0, 12] and find(r, 'My own numbers') != [])

# ---- point 1: the forms ----
now = lambda r: tuple(tuple(G(r, v)) for v in ('PA', 'PB', 'PN', 'PX', 'HAS', 'NM'))
NC = 'No change.'
refusals(L, 'My own pool', E1 + M(3), [50, 60, 21], {0: ([0, .09, -5, 100, 99.91, 1e300, 12.345], ('0.1 to 99.9', 'up to 2 decimal places', NC)), 1: ([9, 0, -1, 301, 60.5, 1e300], ('from 10 to 300', NC)), 2: ([-1, 61, 20.5, 1e300], ('from 0 to 60', NC))}, '', now, END)
refusals(L, 'My own strikes', E1 + [S(2)] + M(3), [14, 22, 10, 7], {0: ([0, -1, 100, 1.5, 1e300], ('from 1 to 99', NC)), 1: ([0, -1, 100, 1.5, 1e300], ('from 1 to 99', NC)), 2: ([0, -1, 36, 2.5, 1e300], ('from 1 to 35', 'strikes', NC)), 3: ([-1, 11, 6.5, 1e300], ('from 0 to 10', NC))}, '', now, END)
refusals(L, 'My own jury', E1 + [S(3)] + M(3), [14, 22, 12, 3], {2: ([0, 36], ('from 1 to 35', 'seats', NC)), 3: ([-1, 13], ('from 0 to 12', NC))}, '', now, END)
r = L.run(E1 + [S(2)] + TYPE(60, 41, 10, 5) + END); C.ok('60 and 41 eligible people are refused with their sum', len(r.msgs) == 1 and 'Group and Others total 101.' in r.msgs[0] and 'The limit is 100' in r.msgs[0] and G(r, 'PA')[1] == 14)
r = L.run(E1 + [S(2)] + TYPE(20, 5, 10, 4) + END); C.ok('20 of a group, 5 others and 10 strikes: at least 5 must fall on the group, and the refusal says 5 to 10', len(r.msgs) == 1 and 'from 5 to 10' in r.msgs[0])
r = L.run(E1 + TYPE(30, 40, 9) + [S(2)] + END); C.ok('typed numbers change their own step only', G(r, 'PA') == [30, 14, 14] and G(r, 'NM') == ['My own numbers', 'Made-up county', 'Made-up county'])
r = L.run(E1 + CASE(6) + M(3) + [CANCEL] + END); C.ok('the form opens with the numbers of the page', r.forms and G(r, 'PX')[1] == 5)

# ---- the keys, the taps, the menu ----
x = lambda ev: (lambda r: (r.G['JBST'], G(r, 'PX')[int(r.G['JBST']) - 1]))(L.run(E1 + ev + END))
C.ok('Up, Down and the boxes with a plus and a minus step the number by one', [x(e) for e in ([K(2)], [K(12)], [TAP(300, 107)], [TAP(266, 107)])] == [(1, 22), (1, 20), (1, 22), (1, 20)])
C.ok('  a tap elsewhere changes nothing', all(x([TAP(*p)]) == (1, 21) for p in ((100, 107), (300, 85), (300, 125), (20, 40), (160, 200))))
C.ok('  each end has a note: 0 and 10 strikes', find(L.run(E1 + [S(2)] + [K(2)] * 4 + END), 'The count can range from 0 to 10.') != [] and x([S(2)] + [K(2)] * 9) == (2, 10) and x([S(2)] + [K(12)] * 9) == (2, 0))
C.ok('Left, Right and the soft keys go from step to step, and stop at the ends', [x(e)[0] for e in ([K(8)], [K(8)] * 5, [K(7)], [K(8), K(8), K(7)], [S(3)], [S(2)], [S(3), S(1)])] == [2, 3, 1, 2, 3, 2, 1])
r = L.run(E1 + [K(2)] + END); r2 = L.run(E1 + [K(2), K(12)] + END); C.ok('a changed number is named as changed, and named as the case again when it is back', find(r, 'Changed. Original = 21') != [] and 'Made-up county' in txt(r2, pages(r2)[-1]))
r = L.run(E1 + [S(2), K(2), S(1), S(2)] + END); C.ok('  it stays when the student looks at another step', G(r, 'PX') == [21, 8, 3])
r = L.run(E1 + CASE(6) + [K(12)] + M(6) + END); C.ok('Start over brings back the first county and a new quiz, and says so', now(r) == now(L.run(E1 + END)) and r.G['JBST'] == 1 and find(r, 'Back to the made-up county.') != [])
r = L.run(E1 + M(8)); C.ok('Quit ends the program', r.ended and not r.left and r.ret == 'JuryLab. 21 of 60 in the pool, probability 1.4%. See JB_VALS', r.ret)
r = L.run(E1 + M(1) + [NOPICK] + [S(6), NOPICK] + END); C.ok('Cancel in both menus changes nothing', now(r) == now(L.run(E1 + END)) and not r.err)
r = L.run(E1 + TYPE(30, 40, 9) + M(2) + END); r2 = L.run(E1 + CASE(6) + M(2) + [K(30)] + END); C.ok('About this case opens the page of the case, or says that the numbers were typed', len(r.msgs) == 1 and 'You entered your own numbers' in r.msgs[0] and sum(txt(r2, i)[0] == 'Flowers v. Mississippi (2019)' for i in pages(r2)) == 2)
seen = []
for i, ti in ((4, 'How It Is Calculated'), (5, 'Does It Go Too Far?'), (7, 'JuryLab help 1/10: Start Here')): r = L.run(E1 + M(i) + [K(4)] + END); seen.append(ti in txt(r, pages(r)[2]))
C.ok('each line of the menu opens its page', all(seen), seen)
C.ok('Help opens at the page that belongs to the screen', [one(txt(r_, pages(r_)[3]))[:16] for r_ in (L.run(E1 + [S(4), S(5), K(4), K(4)] + END), L.run(E1 + M(5) + [S(5), K(4), K(4)] + END))] == ['JuryLab help 6/1', 'JuryLab help 4/1'])

# ---- the quiz ----
sys.path.insert(0, REPO + 'verify/jurylab_ver04'); from words import QUIZ, HELP, CASES; sys.path.insert(0, REPO + 'verify/round105/test'); import new_words; HELP = new_words.today('JuryLab', HELP); CASES = new_words.today('JuryLab', CASES)
C.ok('the quiz has six statements, three of each kind', sorted(g for g, _, _ in QUIZ) == [1, 1, 1, 2, 2, 2])
norm = lambda s: re.sub(' +', ' ', s.replace('\u201c', Q).replace('\u201d', Q)); b = []; orders = set()
for sd in range(1, 22):
    right = sd % 7; L.p.ticks = sd; r0 = L.run(E1 + M(5) + [K(4)] + END, seed=sd); od = [int(z) for z in r0.G['JBQO']]; orders.add(tuple(od)); ev = []
    for i, n in enumerate(od): g = QUIZ[n - 1][0]; ev += [S(g if i < right else 3 - g)] + ([S(4)] if i < 5 else [])
    L.p.ticks = sd; r = L.run(E1 + M(5) + ev + [K(4)] + END, seed=sd); qs = [z for z in (one(txt(r, i)) for i in pages(r)) if z.startswith('Does It Go Too Far?')]
    if sorted(od) != list(range(1, 7)) or r.err or r.left or 'Quiz %d of 6 right.' % right not in r.ret or r.G['JB_VALS'][7:] != [right, 6] or 'You got %d of 6 right.' % right not in qs[-1]: b.append((sd, od, r.err, r.ret))
    for i, n in enumerate(od):
        g, q, why = QUIZ[n - 1]; a = qs[2 * i + 1]
        if norm(q) not in a or norm(why) not in a or ('Right. ' if i < right else 'Not quite. ') + ('It is OK.', 'It goes too far.')[g - 1] not in a: b.append((sd, n, a))
L.p.ticks = 0; C.ok('21 quizzes in %d different orders, with 0 to 6 right answers: each statement, its answer, its reason, the count, JB_VALS and the returned line' % len(orders), not b and len(orders) > 12, b[:1] or '')
r = L.run(E1 + M(5) + [K(42), K(43), K(30), K(43), K(50), K(8), S(5), K(4), K(4)] + M(5) + [K(4)] + END); C.ok('the keys 1 and 2 answer once, Enter and Right go on, and the quiz goes on where it was', r.G['JBQN'] == 2 and r.G['JBQI'] == 3 and not r.err and not r.left)

# ---- point 3: what is chosen, and what the numbers cannot show, is said ----
r = L.run(E1 + [S(5)] + [K(8)] * 10 + END); H_ = [one(txt(r, i)) for i in pages(r)[2:-1]]; every = ' '.join(H_); print('      the help has %d pages, %d words' % (len(H_), len(every.split())))
C.ok('the help has 10 pages, each with its words', len(H_) == 10 and all(norm(ti) in h and all(norm(p) in h for _, p in ps) for h, (ti, ps) in zip(H_, HELP)), len(H_))
for z in ('We flag rounded results below 5% as "unusual" and below 1% as "very unusual." These are classroom choices.', 'For a one-sided test, choose the side before seeing the count.', 'If the count is below the expected count, we add the probabilities for that count and all lower counts. At or above the expected count, we include it and all higher counts.', 'The number alone cannot explain why it happened.', 'We did not find the probability that it was random.', 'A result that looks ordinary cannot prove the process was fair.', 'We give each set of the same size an equal probability.', 'The first county is made up.', 'It is not legal advice.', 'The page keeps up to 5,000 deals.'): C.ok('the help says "%s"' % z, z in every)
b = []
for ev in ([S(1)], [S(2)], [S(3)], CASE(4), CASE(4) + [S(3)], TYPE(30, 40, 9)):
    r = L.run(E1 + ev + END); t = one(txt(r, pages(r)[-1])); s = int(r.G['JBST'])
    if ('A count cannot tell us why.', 'This cannot show why anyone was struck.', 'A jury need not mirror its community.')[s - 1] not in t: b.append(t)
C.ok('each main page says what its number cannot show', not b, b[:1])
r = L.run(E1 + END); t = one(txt(r, 0)); C.ok('the opening page asks the question, gives the first step and carries the approved warning', all(z in t for z in ('How Often Would a Random Draw Do This?', 'Start with Pool. How unusual is 21 or fewer?', 'They cannot show why it happened.', 'Teaching aid only. Not validated for clinical, forensic, or legal use.')))
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
