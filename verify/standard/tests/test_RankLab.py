#!/usr/bin/env python3
"""test_RankLab.py -- the four-point standard for RankLab.  Every statistic is worked out here again: midranks by counting, exact null
distributions by adding up every sign, split or order (dictionaries, itertools), the normal curve by math.erfc, t and chi-square by
numerical integration (kit_sess).  Values from R are marked."""
from kit_sess import *
import kit_sess, random
from itertools import permutations, combinations
from collections import Counter
class RK(kit_sess._T):
    "the keys that a ranking reads for Esc do not take the events of the session"
    hold = False; escat = 0; looks = 0
    def enter(s, n):
        if n == 'rk_Compute': s.hold = True; s.looks = 0
        if n in ('rk_Draw', 'rk_Open', 'rk_WaitAny', 'rk_Welcome'): s.hold = False
        super().enter(n)
    def getkey(s):
        if s.hold:
            s.looks += 1
            if s.looks == s.escat: s.escat = 0; return 4
            return -1
        return super().getkey()
    def mouse(s): return [[], []] if s.hold else super().mouse()
    def b_MSGBOX(s, *a): s.hold = False; return super().b_MSGBOX(*a)
kit_sess._T = RK
L = Lab('RankLab'); T = Tally(); A = T.ok; W = [K(20)]; Q = [ESC, P(0)]
from kit_box import keep, too_long, box; RETS = keep(L)
MY = lambda t, *f: W + [P('Use my data'), P(t)] + list(f)
UPK, DNK, TAIL, PLK = K(2), K(12), K(45), K(50)
# ---- references
def mid(l): return [sum(z < v for z in l) + (sum(z == v for z in l) + 1) / 2 for v in l] if len(l) < 400 else mid2(l)
def mid2(l):
    c = Counter(l); r = {}; n = 0
    for v in sorted(c): r[v] = n + (c[v] + 1) / 2; n += c[v]
    return [r[v] for v in l]
def ties(l): return sum(t ** 3 - t for t in Counter(l).values())
def med(l): l = sorted(l); n = len(l); return l[n // 2] if n % 2 else (l[n // 2 - 1] + l[n // 2]) / 2
def chiup(df, x):
    if x <= 0: return 1.0
    a = math.sqrt(x); return integ(lambda u: np.exp((df - 1) * np.log(np.maximum(u, 1e-300)) - u * u / 2), a, max(a, math.sqrt(df)) + 14, 80) * 2 / (2 ** (df / 2) * math.gamma(df / 2))
assert abs(chiup(3, 7.814728) - .05) < 1e-7 and abs(chiup(11, 24.72497) - .01) < 1e-7 and abs(chiup(1, 3.841459) - .05) < 1e-7      # from R: qchisq
def zp(z, tl): return min(1, 2 * ztail(abs(z))) if tl == 0 else ztail(-z) if tl == 1 else ztail(z)
def cc(s, m, sd, tl):
    if sd <= 0: return 0
    if tl: return (s - m + (.5 if tl == 1 else -.5)) / sd
    d = max(0, abs(s - m) - .5); return math.copysign(d, s - m) / sd
def tails(c, o, tl):
    "exact p of the counts c = {value: count}"
    n = sum(c.values()); lo = sum(k for v, k in c.items() if v <= o + 1e-9) / n; up = sum(k for v, k in c.items() if v >= o - 1e-9) / n
    return min(1, 2 * min(lo, up)) if tl == 0 else lo if tl == 1 else up
def add(c, steps):
    q = Counter()
    for v, k in c.items():
        for s, m in steps: q[v + s] += k * m
    return q
def d10(x, y): return round(x - y, 10)
def close(s, v, r=1e-9): return abs(num(s) - v) <= .5000001 * unit(s.lstrip('+')) + r * abs(v)
def pis(t, p):
    "the words 'p = 0.0123' or 'p < 0.0001' for the probability p"
    m = re.search(r'p (=|<) (0\.\d+|1\.0000)', t)
    if not m: return False
    return p < 1.0000001e-4 if m.group(1) == '<' else p >= .99999e-4 and abs(float(m.group(2)) - p) <= .5000001 * unit(m.group(2)) + 1e-9
def want(e, j, rx, v, name, r=1e-9):
    m = re.search(rx, j)
    if not m: e.append((name, 'not found')); return
    if not close(m.group(1), v, r): e.append((name, m.group(1), v))
def verdict(e, j, p):
    if ('evidence against H₀ (at' in j) != (p < .05 - 1e-9): e.append(('verdict', p))
    if ('no evidence against' in j) == ('evidence against H₀ (at' in j): e.append('two verdicts')
    if round(p, 4) == .05 and abs(p - .05) > 1e-9 and re.search(r'p = 0\.0500(?!\d)', j): e.append(('p shown as 0.0500 beside the verdict', p))
def one(e, j, tl, stat, exact, z, why=None):
    "the exact and the normal line of a page"
    m = re.search(r'Exact (p [=<] [\d.]+)  \((.*?)\)', j); word = {0: 'two-sided', 1: 'lower tail', 2: 'upper tail'}[tl]
    if exact is None:
        if m or not re.search('Exact p: (none|stopped)', j): e.append(('exact line', m and m.group(0)))
    elif not m or not pis(m.group(1), exact): e.append(('exact', m and m.group(1), exact))
    elif m.group(2) != word and not (tl == 2 and m.group(2) == 'rising' or tl == 1 and m.group(2) == 'falling'): e.append(('tail', m.group(2)))
    m = re.search(r'Normal: z = (\S+), (p [=<] [\d.]+)', j)
    if not close(m.group(1), z, 1e-9) or not pis(m.group(2), zp(z, tl)): e.append(('normal', m.group(0), z, zp(z, tl)))
    verdict(e, j, exact if exact is not None else zp(z, tl))
def sign(j, d, tl):
    e = []; p, m_, z0 = sum(x > 0 for x in d), sum(x < 0 for x in d), sum(x == 0 for x in d); n = p + m_; c = {k: math.comb(n, k) for k in range(n + 1)} if n < 1500 else None
    if 'n = %s nonzero d (zeros dropped = %s)' % (format(n, ','), format(z0, ',')) not in j or 'S+ = %s positive, %s negative' % (format(p, ','), format(m_, ',')) not in j: e.append('counts')
    one(e, j, tl, p, tails(c, p, tl) if c else None, cc(p, n / 2, math.sqrt(n) / 2, tl)) if c else 0
    want(e, j, r'Proportion of d > 0 = (\S+)', p / n, 'proportion'); want(e, j, r'Median of d = (\S+)', med(d), 'median'); return e
def srank(j, d, tl):
    e = []; q = [x for x in d if x]; n = len(q); r = mid([abs(x) for x in q]); t = sum(b for a, b in zip(q, r) if a > 0); ts = ties([abs(x) for x in q]); sd = math.sqrt(n * (n + 1) * (2 * n + 1) / 24 - ts / 48); ex = None
    if n <= 50:
        c = Counter({0: 1})
        for b in r: c = add(c, ((0, 1), (b, 1)))
        ex = tails(c, t, tl)
    if 'n = %s nonzero d (zeros dropped = %s)' % (format(n, ','), format(len(d) - n, ',')) not in j: e.append('counts')
    want(e, j, r'T\+ = ([\d.,]+?),? T-', t, 'T+'); want(e, j, r'SD ([\d.,]+)\)', sd, 'SD'); one(e, j, tl, t, ex, cc(t, n * (n + 1) / 4, sd, tl)); want(e, j, r'Rank-biserial r = (\S+)', (2 * t - n * (n + 1) / 2) / (n * (n + 1) / 2), 'r')
    if n <= 100: want(e, j, r'HL estimate of the median d = (\S+)', med([(q[a] + q[b]) / 2 for a in range(n) for b in range(a, n)]), 'HL')
    elif 'not for n > 100' not in j: e.append('HL line')
    return e
def mwht(j, x, y, tl):
    e = []; r = mid(x + y); a, b = len(x), len(y); n = a + b; r1 = sum(r[:a]); u = r1 - a * (a + 1) / 2; ts = ties(x + y); sd = math.sqrt(a * b / 12 * (n + 1 - ts / (n * (n - 1)))); ex = None
    if not ts and a * b <= 400:
        w = [Counter() for _ in range(min(a, b) + 1)]; w[0][0] = 1; s = min(a, b)
        for k in range(1, n + 1):
            for i in range(s, 0, -1):
                for v, m in list(w[i - 1].items()): w[i][v + k] += m
        c = {v - s * (s + 1) / 2: m for v, m in w[s].items()}; ex = tails(c, u, tl)
    want(e, j, r'U₁ = ([\d.,]+?), U₂', u, 'U1'); want(e, j, r'U₂ = ([\d.,]+)', a * b - u, 'U2'); want(e, j, r'SD = ([\d.,]+)', sd, 'SD'); one(e, j, tl, u, ex, cc(u, a * b / 2, sd, tl))
    want(e, j, r'Rank-biserial r = (\S+)', (2 * u - a * b) / (a * b), 'r'); want(e, j, r'half the ties = (\S+)', u / (a * b), 'P(X>Y)')
    if a * b <= 5000: want(e, j, r'shift X - Y = (\S+)', med([p - q for p in x for q in y]), 'HL', 1e-9)
    return e
def kw(gr):
    v = [x for g in gr for x in g]; r = mid(v); n = len(v); i = 0; R = []
    for g in gr: R.append(sum(r[i:i + len(g)])); i += len(g)
    c = 1 - ties(v) / (n ** 3 - n); h = (12 / (n * (n + 1)) * sum(a * a / len(g) for a, g in zip(R, gr)) - 3 * (n + 1)) / c; m = [a / len(g) for a, g in zip(R, gr)]; s2 = n * (n + 1) / 12 - ties(v) / (12 * (n - 1)); pr = []
    for a in range(len(gr)):
        for b in range(a + 1, len(gr)): z = (m[a] - m[b]) / math.sqrt(s2 * (1 / len(gr[a]) + 1 / len(gr[b]))); pr.append((a, b, z, min(1, 2 * ztail(abs(z)))))
    o = sorted(range(len(pr)), key=lambda k: pr[k][3]); run = 0; ho = [0] * len(pr)
    for k, i in enumerate(o): run = max(run, min(1, (len(pr) - k) * pr[i][3])); ho[i] = run
    return h, chiup(len(gr) - 1, h), c, m, pr, ho, n
def kwht(j, gr):
    e = []; h, p, c, m, pr, ho, n = kw(gr); want(e, j, r' H = (\S+)', h, 'H', 1e-8)
    if not pis(re.search(r'χ² approximation: (p [=<] [\d.]+)', j).group(1), p): e.append(('p', p))
    want(e, j, r'H/\(N - 1\) = (\S+)', h / (n - 1), 'eps'); verdict(e, j, p)
    q = re.search(r'Dunn \(Holm\): (\d+) of (\d+) pairs', j)
    if (int(q.group(1)), int(q.group(2))) != (sum(x < .05 for x in ho), len(ho)): e.append(('Dunn', q.group(0), ho))
    ms = re.findall(r'D\d (\d[\d.,]*\d)', j[j.index('Mean ranks'):j.index('Dunn')])
    if len(ms) != len(gr) or not all(close(a.rstrip(','), b) for a, b in zip(ms, m)): e.append(('mean ranks', ms, m))
    if ('Caution' in j) != (min(map(len, gr)) < 5): e.append('caution')
    return e
def frm(tab):
    b, k = len(tab), len(tab[0]); r = [mid(x) for x in tab]; R = [sum(x[i] for x in r) for i in range(k)]; ts = sum(ties(x) for x in tab); c = 1 - ts / (b * k * (k * k - 1)); q = (12 / (b * k * (k + 1)) * sum(x * x for x in R) - 3 * b * (k + 1)) / c; return b, k, r, R, c, q
def rs(a, b_): ma, mb = mean(a), mean(b_); return sum((x - ma) * (y - mb) for x, y in zip(a, b_)) / math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b_))
def mean(l): return math.fsum(l) / len(l)
def frht(j, tab):
    b, k, r, R, c, q = frm(tab); e = []; want(e, j, r'Friedman Q = (\S+)', q, 'Q', 1e-8); p = chiup(k - 1, q)
    if not pis(re.search(r'χ² approximation: (p [=<] [\d.]+)', j).group(1), p): e.append(('p', p))
    want(e, j, r"Kendall's W = (\S+)", q / (b * (k - 1)), 'W'); verdict(e, j, p)
    if all(ties(x) < k ** 3 - k for x in tab): want(e, j, r'between blocks = (\S+)', mean([rs(x, y) for x, y in combinations(r, 2)]), 'mean rs')
    elif 'Mean Spearman: none' not in j: e.append('mean rs line')
    ms = re.findall(r'D\d (\d[\d.,]*\d)', j[j.index('Mean ranks'):j.index('H₀: in each')])
    if len(ms) != k or not all(close(a.rstrip(','), x / b) for a, x in zip(ms, R)): e.append(('mean ranks', ms))
    if ('Caution' in j) != (b < 10): e.append('caution')
    return e
def pght(j, tab, tl, exact=True):
    b, k, r, R, c, q = frm(tab); e = []; l = sum((i + 1) * x for i, x in enumerate(R)); mu = b * k * (k + 1) ** 2 / 4; sd = math.sqrt(sum(k * (k + 1) * (k * (k * k - 1) - ties(x)) / 144 for x in tab)); want(e, j, r' L = ([\d.,]+)', l, 'L'); ex = None
    if exact:
        ex = Counter({0: 1})
        for x in r: ex = add(ex, Counter(sum((i + 1) * v for i, v in enumerate(o)) for o in permutations(x)).items())
        ex = tails(ex, l, tl)
    one(e, j, tl, l, ex, (l - mu) / sd); g = [rs(x, list(range(k))) for x in r if len(set(x)) > 1]; want(e, j, r'with the order = (\S+)', mean(g), 'mean rs')
    ms = re.findall(r'(\d[\d,]*\.\d)', j[j.index('Mean ranks, in order'):j.index('H₀: no trend')])
    if len(ms) != k or not all(close(a, x / b) for a, x in zip(ms, R)): e.append(('mean ranks', ms))
    return e
def kend(x, y):
    n = len(x); s = sum(((x[i] > x[k]) - (x[i] < x[k])) * ((y[i] > y[k]) - (y[i] < y[k])) for i in range(n) for k in range(i)); f = lambda l, g: sum(g(t) for t in Counter(l).values()); n0 = n * (n - 1) / 2; t1 = lambda l: f(l, lambda t: t * (t - 1) / 2)
    tb = s / math.sqrt((n0 - t1(x)) * (n0 - t1(y))); v = (n * (n - 1) * (2 * n + 5) - f(x, lambda t: t * (t - 1) * (2 * t + 5)) - f(y, lambda t: t * (t - 1) * (2 * t + 5))) / 18 + 2 * t1(x) * t1(y) / (n * (n - 1)) + (f(x, lambda t: t * (t - 1) * (t - 2)) * f(y, lambda t: t * (t - 1) * (t - 2)) / (9 * n * (n - 1) * (n - 2)) if n > 2 else 0)
    return tb, s, s / math.sqrt(v)
def coht(j, x, y, tl):
    e = []; n = len(x); a, b = mid(x), mid(y); o = rs(a, b); tb, s, z = kend(x, y); tie = len(set(x)) < n or len(set(y)) < n
    want(e, j, r'Spearman rs = (\S+)', o, 'rs'); want(e, j, r'tau-b = (\S+)', tb, 'tau'); j1, j2 = j[j.index('Spearman rs'):j.index('Kendall tau-b =')], j[j.index('Kendall tau-b ='):j.index('H₀: no mono')]; psp = None
    if n <= 7: psp = tails(Counter(round(rs(a, q), 9) for q in permutations(b)), round(o, 9), tl)
    elif abs(o) > 1 - 1e-12:
        if not tie: f = 1 / math.factorial(n); psp = (min(1, 2 * f) if tl == 0 else f if (tl == 2) == (o > 0) else 1)
    else: t = o * math.sqrt((n - 2) / (1 - o * o)); want(e, j1, r'   t = (\S+)', t, 't', 1e-6); psp = min(1, 2 * ttail(n - 2, abs(t))) if tl == 0 else ttail(n - 2, -t) if tl == 1 else ttail(n - 2, t)
    if psp is None:
        if 'p: none' not in j1: e.append(('Spearman p', j1))
    elif not pis(j1, psp): e.append(('Spearman p', j1, psp))
    if not tie and n <= 30:
        c = Counter({0: 1})
        for i in range(2, n + 1): c = add(c, [(q, 1) for q in range(i)])
        m = n * (n - 1) / 2; pk = tails({m - 2 * v: w for v, w in c.items()}, s, tl)
    else: want(e, j2, r'   z = (\S+?),', z, 'z', 1e-8); pk = zp(z, tl)
    if not pis(j2, pk): e.append(('Kendall p', j2, pk))
    verdict(e, j, psp if psp is not None else pk); return e
def ruht(j, v, tl):
    e = []; u = sorted(set(v)); m = med(v); k = [x == u[1] for x in v] if len(u) == 2 else [x > m for x in v if x != m]; n = len(k); a = sum(k); b = n - a; r = 1 + sum(p != q for p, q in zip(k, k[1:])); mu = 2 * a * b / n + 1; sd = math.sqrt(2 * a * b * (2 * a * b - n) / (n * n * (n - 1))); c = {}
    if n <= 2000:
        C = math.comb
        for i in range(1, min(a, b) + 1):
            c[2 * i] = 2 * C(a - 1, i - 1) * C(b - 1, i - 1); c[2 * i + 1] = C(a - 1, i) * C(b - 1, i - 1) + C(a - 1, i - 1) * C(b - 1, i)
    want(e, j, r'runs = ([\d,]+) ', r, 'runs'); want(e, j, r'\(mean ([\d.,]+)', mu, 'mean'); want(e, j, r'SD ([\d.,]+) under', sd, 'SD'); one(e, j, tl, r, tails(c, r, tl) if c else None, (r - mu) / sd if sd else 0)
    lo, i = 0, 0
    for g in range(n): i = i + 1 if g and k[g] == k[g - 1] else 1; lo = max(lo, i)
    want(e, j, r'Longest run: ([\d,]+)', lo, 'longest'); return e
J = lambda p, i: ' ' + ' '.join(p.pages[i][1])
TL = (0, 1, 2)
def three(ev, H, f, first=0):
    "the result page for two-sided, lower and upper; f(text, tail) gives what is wrong"
    p = L.run(ev + [TAIL, TAIL, SK(2), RT, LF, SK(3), LF, RT, XY(150, 90)] + Q, H); e = []; k0 = next((i for i, z in enumerate(p.pages) if z[1] and z[1][0].endswith(': results')), None)
    if k0 is None: return [('no result page', p.said, p.err)]
    for i, tl in enumerate(TL): e += [(tl, z) for z in f(J(p, k0 + i), tl)]
    if p.err: e.append(p.err)
    return e
# ---- point 1: lists of every kind
r = random.Random(6)
PAIR = {'1 pair': ([5], [2]), '2 pairs': ([3, 5], [4, 1]), '3 pairs': ([1.5, 2, 4], [1, 2.25, 9]), 'ties and zeros': ([2, 2, 3, 3, 3, 9, 4], [2, 1, 3, 4, 2, 8, 1]), 'a far-out value': ([1, 2, 3, 2, 1, 4], [1, 3, 2, 1000000, 5, 0]), 'near 1,000,000': ([1000000, 1000003, 999998, 1000001], [1000002, 1000000.5, 1000001, 999997]),
        'near 0.0001': ([.0001, .0003, .0002, .0004, .0002], [.0002, .0001, .0003, .0001, .0005]), 'near 0.00001': ([.00001, .00003, .00002, .00007], [.00002, .00001, .00005, .00001]), 'negative values': ([-3, -1.5, -2, 0, 2], [-4, 1.5, -2, -1, 0]), 'one side only': ([5, 6, 7, 8, 9, 10], [1, 1, 1, 1, 1, 1]), 'values of 100,000,000': ([1e8, -1e8, 5e7, 99999999], [-1e8, 1e8, 1, 2]),
        '50 pairs': ([round(r.gauss(50, 9), 1) for _ in range(50)], [round(r.gauss(53, 9), 1) for _ in range(50)]), '51 pairs': ([round(r.gauss(50, 9), 1) for _ in range(51)], [round(r.gauss(51, 9), 1) for _ in range(51)]), '100 pairs': ([round(r.gauss(50, 9), 2) for _ in range(100)], [round(r.gauss(51, 9), 2) for _ in range(100)]), '101 pairs': ([round(r.gauss(50, 9), 2) for _ in range(101)], [round(r.gauss(51, 9), 2) for _ in range(101)])}
bs, bw = [], []
for nm, (a, b) in PAIR.items():
    d = [d10(x, y) for x, y in zip(a, b)]; H = {'D1': a, 'D2': b}
    e = three(MY('Paired') + [ESC, P('Sign test')], H, lambda j, t: sign(j, d, t) if 'S+' in j else []); e2 = three(MY('Paired'), H, lambda j, t: srank(j, d, t))
    p = L.run(MY('Paired') + [ESC, P('Sign test'), TAIL, TAIL] + Q, H); e = [(t, z) for t in TL for z in sign(J(p, -4 + t), d, t)]
    if e: bs.append((nm, e[:3]))
    if e2: bw.append((nm, e2[:3]))
A('1 sign test, %d lists of pairs of every kind, three tails: counts, exact and normal p, proportion, median, verdict' % len(PAIR), not bs, bs[:4] or '', 3 * len(PAIR))
A('1 signed-rank, the same: T+, SD, exact p (all signs), z, p, r, Hodges-Lehmann', not bw, bw[:4] or '', 3 * len(PAIR))
bad = []
for m0 in (0, 2, -2.5, 10000, -10000, 2.25, .123456, .00001):
    x = [1, 2, 3, 2.5, 7, 9.25, -4]; d = [d10(v, m0) for v in x]; e = three(MY('One sample', F(m0)), {'D1': x}, lambda j, t: srank(j, d, t)); p = L.run(MY('One sample', F(m0)) + Q, {'D1': x}); t = re.search(r'against m₀ = (\S+)', J(p, 3 if len(p.pages) > 3 else -2)); t = t or re.search(r'against m₀ = (\S+)', ' '.join(z for _, q, _ in p.pages for z in q))
    if e or not t or abs(num(t.group(1)) - m0) > 1e-12: bad.append((m0, t and t.group(1), e[:2]))
A('1 one sample against a typed median: 0, negative, the ends, decimals; the number shown is the one typed', not bad, bad[:3] or '', 8)
bad = []
for v in (10000.01, -10001, 1e60):
    p = L.run(MY('One sample', F(v)) + [P(0)], {'D1': [1, 2, 3]})
    if len(p.said) != 1 or '-10,000 to 10,000' not in p.said[0]: bad.append((v, p.said))
A('1 a median past its ends is refused with the limits', not bad, bad or '', 3)
GRP = {'1 and 1': ([3], [5]), '2 and 3': ([3, 5], [4, 1, 9]), 'ties': ([2, 2, 3, 3, 9], [2, 1, 3]), 'a far-out value': ([1, 2, 3.5, 2.5], [4, 7, 1000000]), 'near 1,000,000': ([1000000, 1000003], [1000002, 1000004, 999999]), 'near 0.0001': ([.0001, .0003, .0005], [.0002, .0004]), 'negative': ([-3, -1.5, 0], [-4, 1.5, -2]), 'one list all equal': ([5, 5, 5], [1, 2, 3, 9]),
       'no overlap': (list(range(10)), list(range(20, 30))), 'values of 100,000,000': ([1e8, -1e8, 99999999], [5, -99999999.5]), '20 and 20, no ties': (r.sample(range(1000), 20), None), '20 and 21': (r.sample(range(1000), 20), None), '1 and 400': ([57.5], list(range(400))), '60 and 90': ([round(r.gauss(50, 9)) for _ in range(60)], [round(r.gauss(54, 9)) for _ in range(90)])}
GRP['20 and 20, no ties'] = (GRP['20 and 20, no ties'][0], [x + .5 for x in r.sample(range(1000), 20)]); GRP['20 and 21'] = (GRP['20 and 21'][0], [x + .5 for x in r.sample(range(1000), 21)])
bad = []
for nm, (a, b) in GRP.items():
    e = three(MY('Groups'), {'D1': a, 'D2': b}, lambda j, t: mwht(j, a, b, t)); bad += [(nm, e[:3])] if e else []
A('1 Mann-Whitney, %d pairs of lists: U, SD, exact p (all splits), z, p, r, P(X > Y), shift' % len(GRP), not bad, bad[:4] or '', 3 * len(GRP))
KWS = {'3 groups of 1': [[1], [2], [3]], '3 of 2': [[1, 2], [3, 4], [5, 6]], 'ties': [[1, 1, 2], [2, 2, 3], [3, 3, 9, 9]], 'far out': [[1, 2, 3], [4, 5, 1e6], [7, 8, 9, 10]], 'near 1,000,000': [[1000000, 1000003], [1000002, 1000004], [999999]], 'near 0.0001': [[.0001, .0003], [.0002, .0004], [.0009]], 'negative': [[-3, -2, -9], [-1, 0], [4, 5, 6]],
       'equal in each': [[1, 1], [2, 2], [3, 3]], 'H = 0': [[1, 6], [2, 5], [3, 4]], '9 groups': [[round(r.gauss(5 + g / 4, 2), 1) for _ in range(6 + g)] for g in range(9)], '9 of 1': [[g] for g in (5, 3, 8, 1, 9, 2, 7, 4, 6)], '10,000-size values': [[12000, 13000], [11000, 45000], [9000, 10500, 88000]], '100,000,000': [[1e8, 5e7], [-1e8, 3], [2, 7e7]]}
bad = []; bd = []
for nm, g in KWS.items():
    H = {'D%d' % (i + 1): x for i, x in enumerate(g)}; p = L.run(MY('Groups') + [SK(2), RT, RT, PLK, SK(6), SK(2)] + [LF] * 40 + [RT] * 40 + Q, H); e = kwht(J(p, 3), g) if not p.said and not p.err else [(p.said, p.err)]
    if e: bad.append((nm, e[:3])); continue
    h, pv, c, m, pr, ho, n = kw(g); seen = {}
    for _, q, _ in p.pages:
        if q and q[0].startswith('Dunn pairs'):
            for i, z in enumerate(q):
                k = re.fullmatch(r'D(\d) v D(\d)', z)
                if k: seen[(int(k.group(1)) - 1, int(k.group(2)) - 1)] = q[i + 1:i + 4]
    for (a, b, z, pz), ph in zip(pr, ho):
        s_ = seen.get((a, b)); ok = lambda t, x: x < 1.0000001e-4 if t == '<0.0001' else abs(float(t) - x) < .51e-4
        if not s_ or abs(num(s_[0].lstrip('+')) - z) > .00501 or not ok(s_[1], pz) or not ok(s_[2], ph): bd.append((nm, a, b, s_, z, pz, ph))
A('1 Kruskal-Wallis, %d sets of groups: H, chi-square p, epsilon squared, mean ranks, count of Dunn pairs, caution' % len(KWS), not bad, bad[:4] or '', len(KWS)); A('1 every Dunn pair of these sets: z, p and Holm p', not bd, bd[:3] or '', 100)
TAB = {'2 x 2': [[1, 2], [3, 4]], '2 x 3': [[1, 2, 3], [1, 3, 2]], 'ties': [[1, 1, 2], [2, 2, 1], [3, 3, 3], [1, 2, 3]], 'Q = 0': [[1, 2, 3], [3, 2, 1]], 'far out': [[1, 2, 1e6], [2, 1, 3], [1, 3, 9]], 'near 0.0001': [[.0001, .0002, .0003], [.0002, .0001, .0004]], 'negative': [[-1, -2, -3], [-5, 0, 5], [2, 1, 0]], '12 x 9': [[r.randint(1, 60) for _ in range(9)] for _ in range(12)], '30 x 4': [[r.randint(1, 9) for _ in range(4)] for _ in range(30)], '100,000,000': [[1e8, -1e8, 5], [7e7, 8e7, 9e7], [1, 2, 3]]}
bf, bp = [], []
for nm, t in TAB.items():
    H = {'D%d' % (i + 1): list(c) for i, c in enumerate(zip(*t))}; p = L.run(MY('Friedman') + [SK(2)] + [RT] * 5 + [PLK, SK(3), SK(5), RT] + Q, H); e = frht(J(p, 3), t) if not p.err else [p.err]
    if e: bf.append((nm, e[:3]))
    if len(t[0]) < 3: continue
    w = {1: 1, 2: 2}; ex = len(t[0]) <= 4
    if nm in ('12 x 9', '30 x 4'): ex = False         # too large to count, and the page says so (help 6)
    p = L.run(MY('Page') + [TAIL, SK(2), RT, SK(3), RT] + Q, H); e = [(tl, z) for i, tl in ((3, 2), (4, 1)) for z in pght(J(p, i), t, tl, ex)]
    if e or p.err: bp.append((nm, p.err, e[:3]))
A("1 Friedman, %d tables: Q, p, W, mean Spearman, mean ranks, caution" % len(TAB), not bf, bf[:4] or '', len(TAB)); A("1 Page's L, 9 tables, rising and falling: L, exact p (all orders), z, p, mean ranks", not bp, bp[:4] or '', 18)
COR = {'3 pairs': ([1, 2, 3], [2, 1, 3]), 'perfect 3': ([1, 2, 3], [1, 2, 3]), 'perfect 7 down': (list(range(7)), list(range(7, 0, -1))), 'perfect 8': (list(range(8)), list(range(8))), 'perfect 30 down': (list(range(30)), [-x for x in range(30)]), 'perfect 31': (list(range(31)), list(range(31))), 'perfect 366': (list(range(366)), [x * x for x in range(366)]), 'perfect 1,000 down': (list(range(1000)), [-x for x in range(1000)]), 'perfect with ties, 9': ([1, 1, 2, 3, 4, 5, 6, 7, 8], [1, 1, 2, 3, 4, 5, 6, 7, 8]),
       'ties 7': ([1, 1, 2, 2, 3, 4, 5], [2, 1, 1, 3, 5, 5, 4]), 'ties 12': ([1, 1, 2, 2, 3, 4, 5, 5, 6, 7, 7, 7], [2, 1, 1, 3, 5, 5, 4, 8, 9, 1, 2, 2]), 'rs = 0': ([1, 2, 3, 4, 5, 6, 7, 8], [4, 5, 7, 2, 1, 8, 3, 6]), 'far out': ([1, 2, 3, 4, 1e6], [5, 1, 2, 9, 3]), 'near 1,000,000': ([1000000, 1000001, 1000003, 1000002], [999999, 1000005, 1000001, 1000000]), 'near 0.0001': ([.0001, .0002, .0003, .0004], [.0004, .0001, .0002, .0003]), '100,000,000': ([1e8, -1e8, 5, 6], [7, 1e8, -1e8, 0]),
       '30, no ties': (r.sample(range(99), 30), r.sample(range(99), 30)), '31, no ties': (r.sample(range(99), 31), r.sample(range(99), 31)), '200': ([r.randint(1, 40) for _ in range(200)], [r.randint(1, 40) for _ in range(200)]), 'two kinds of x': ([0, 1, 0, 1, 1, 0, 0, 1, 1, 1], [3, 5, 2, 4, 8, 1, 9, 7, 6, 10])}
bad = []
for nm, (x, y) in COR.items():
    p = L.run(MY('Correlation') + [TAIL, TAIL, SK(4), SK(2), RT, SK(6), SK(2), SK(3), RT, SK(6), SK(4), LF] + Q, {'D1': x, 'D2': y}); e = [(t, z) for t in TL for z in coht(J(p, 3 + t), x, y, t)] if not p.err and not p.said else [(p.said, p.err)]
    if e: bad.append((nm, e[:3]))
A('1 rank correlation, %d data sets, three tails: rs, t, tau-b, z and both p-values (exact: all orders)' % len(COR), not bad, bad[:4] or '', 3 * len(COR))
RUN = {'3 values': [1, 2, 1], 'two kinds': [0, 0, 1, 1, 0, 1, 1, 1, 0], '3 of numbers': [1, 5, 2, 9, 3], 'ties at the median': [3, 3, 1, 5, 3, 2, 6, 3, 7], 'all alternate': [1, 2] * 10, 'two blocks': [1] * 8 + [2] * 8, 'one of a kind': [1, 1, 1, 1, 7], 'far out': [1, 2, 3, 1e6, 4, 2.5], 'near 1,000,000': [1000000, 1000001] * 3 + [1000001], 'near 0.0001': [.0001, .0002, .0003, .0004, .0001], 'close decimals': [.12345, .12346, .12345, .12346, .12346], '100,000,000': [1e8, -1e8, 1e8, 1e8], 'negative': [-5, -4, -9, -1, 0, 2], '30': [r.random() for _ in range(30)], '401': [round(r.gauss(0, 1), 3) for _ in range(401)], '2,000': [r.randint(0, 1) for _ in range(2000)], '2,001': [r.randint(0, 1) for _ in range(2001)]}
bad = []
for nm, v in RUN.items():
    e = three(MY('Runs'), {'D1': v}, lambda j, t: ruht(j, v, t)); bad += [(nm, e[:3])] if e else []
    p = L.run(MY('Runs') + [SK(2)] + Q, {'D1': v}); q = p.pages[-2][1]; nm2 = [re.sub(r' \([\d,]+\)$', '', z) for z in q[1:3]]
    if nm2[0] == nm2[1]: bad.append((nm, 'both kinds have the name ' + nm2[0]))
    u = sorted(set(v))
    if len(u) == 2 and nm2[0] not in ('larger', 'above') and (abs(num(nm2[0]) - u[1]) > 1e-12 or abs(num(nm2[1]) - u[0]) > 1e-12): bad.append((nm, nm2, u))
A('1 runs test, %d sequences, three tails: runs, mean, SD, exact p (all orders), z, p, longest run, the names of the kinds' % len(RUN), not bad, bad[:4] or '', 3 * len(RUN))
# ---- refused data
bad = []; z60 = [1, 1e60, 3]; eq = [4.4] * 5
for t, H, w in (('Paired', {}, 'same number'), ('Paired', {'D1': [1, 2], 'D2': [1]}, 'same number'), ('Paired', {'D1': [1, 2], 'D2': [1, 2]}, 'Every difference is 0'), ('Paired', {'D1': z60, 'D2': [1, 2, 3]}, '100,000,000'), ('One sample', {}, 'D1'), ('Groups', {}, 'at least two'), ('Groups', {'D1': [1, 2]}, 'at least two'), ('Groups', {'D1': eq, 'D2': eq}, 'same'), ('Groups', {'D1': eq, 'D2': eq, 'D3': eq}, 'same'),
                 ('Correlation', {'D1': [1, 2], 'D2': [3, 4]}, 'at least 3'), ('Correlation', {'D1': [1, 2, 3], 'D2': [3, 4]}, 'same number'), ('Correlation', {'D1': eq, 'D2': [1, 2, 3, 4, 5]}, 'Every x'), ('Correlation', {'D2': eq, 'D1': [1, 2, 3, 4, 5]}, 'Every y'), ('Friedman', {}, 'same length'), ('Friedman', {'D1': [1, 2], 'D2': [1]}, 'same length'), ('Friedman', {'D1': [1], 'D2': [2]}, 'at least 2'), ('Friedman', {'D1': eq, 'D2': eq}, 'ties all'), ('Page', {'D1': [1, 2], 'D2': [2, 3]}, 'at least 3'), ('Page', {'D1': eq, 'D2': eq, 'D3': eq}, 'ties all'),
                 ('Runs', {}, 'D1'), ('Runs', {'D1': [1, 2]}, 'at least 3'), ('Runs', {'D1': eq}, 'same'), ('Runs', {'D1': [1, 2, 2, 2, 3]}, 'too few'), ('Runs', {'D1': [1, -100000001, 3]}, '100,000,000'), ('Runs', {'D1': [1, 1e-9, 3]}, '0.000001'), ('Groups', {'D1': list(range(6000)), 'D2': list(range(6000))}, '10,000')):
    p = L.run(MY(t, *([F(0)] if t == 'One sample' and H else [])) + [P(0)], H)
    if not p.said or w not in ' '.join(p.said) or p.err or p.ret is None: bad.append((t, str(H)[:60], p.said, p.err))
A('1 lists that are empty, too short, of two lengths, all equal, too large or too small: a sentence that says what is needed', not bad, bad[:5] or '', 26)
p = L.run(MY('Groups') + Q, {'D1': [1, 2, 3], 'D2': z60, 'D3': [2, 5, 9]}); j = J(p, 3); A('1 a group with a number too large is left out with a sentence, and the page names the two groups that are used', len(p.said) == 1 and 'left out' in p.said[0] and 'X = D1' in j and 'Y = D3' in j and not mwht(j, [1, 2, 3], [2, 5, 9], 0), p.said, 1)
# values too close together for the axis: these made it go on without end
bad = []
for x in ([99999999.9999, 99999999.9998, 99999999.9995, 99999999.9996], [1, 1.00000000001, 1.00000000003, 1.00000000002], [1e8, 1e8 - .0001, 1e8 - .0003, 1e8 - .0002]):
    for ev, H in ((MY('Groups') + [SK(2)], {'D1': x[:2], 'D2': x[2:]}), (MY('Groups') + [SK(2), PLK], {'D1': x[:2], 'D2': x[2:3], 'D3': x[3:]}), (MY('Correlation') + [SK(6), SK(2), SK(2)], {'D1': x, 'D2': [3, 1, 2, 4]}), (MY('Runs') + ([SK(2)] if x[0] == 99999999.9999 else []), {'D1': x})):
        if ev[2] == P('Runs') and x[0] != 99999999.9999: p = L.run(ev + [P(0)], H); bad += [] if len(p.said) == 1 and '12 digits' in p.said[0] and not p.err else [(x[0], p.said, p.err)]; continue      # refused: the median needs a 13th digit
        p = L.run(ev + Q, H, tmax=6); bad += [(x[0], ev[2], p.err)] if p.err else []
A('1 values that differ in the 9th digit or later: every picture ends', not bad, bad[:4] or '', 12)
# the largest lists
r = random.Random(3); B1, B2 = [round(r.gauss(50, 9), 1) for _ in range(10000)], [round(r.gauss(50.4, 9), 1) for _ in range(10000)]; bad = []
p = L.run(MY('Correlation') + Q, {'D1': B1, 'D2': B2}, tmax=50); a, b = mid(B1), mid(B2); o = rs(a, b); t = o * math.sqrt(9998 / (1 - o * o)); e = []; j = J(p, 3); want(e, j, r'rs = (\S+)', o, 'rs'); want(e, j, r'   t = (\S+)', t, 't', 1e-6); e += [] if pis(j[j.index('   t ='):], 2 * ttail(9998, abs(t))) and 'not computed' in j else ['p']; bad += [('correlation', p.err, e)] if e or p.err else []
x, y = B1[:1500], B2[:1500]; e = three(MY('Groups'), {'D1': x, 'D2': y}, lambda j, t: mwht(j, x, y, t)); bad += [('Mann-Whitney', e[:3])] if e else []
A('1 the largest lists: 10,000 pairs for the correlation, 3,000 values for Mann-Whitney', not bad, bad or '', 4)
# ---- Cancel, and Esc in a count
bad = []; base = {}; K_ = {'Darwin': 2, 'US judges: 3': 5, 'Mock jury': 4, 'Rossi': 3, 'Roulette': 8, 'Ozone': 7, 'Draft 1970: day': 6}
for nm in K_:
    f = lambda ev: L.run(W + [P('Load a preset'), P(nm)] + ev + Q, {'D1': [1, 2, 3], 'D2': [3, 1, 2]}); b0 = [z for _, z, _ in f([]).pages][3]
    for ev in ([ENT, P(0)], [K(47), ESC], [K(20)], [ENT, P('Help')] + W * 11, [SK(6), SK(6)]):
        p = f(ev); bad += [(nm, ev, p.err)] if p.err or p.pages[-2][1] != b0 else []
for ev in ([P('Load a preset'), P(0)], [P('Use my data'), P(0)], [P('Use my data'), P('One sample'), NO], [P('Help')] + W * 11, [P('Help'), ESC]):
    p = L.run(W + [P('Load a preset'), P('Darwin'), ESC] + ev + [P('Wilcoxon')] + Q, {'D1': [1, 2, 3], 'D2': [3, 1, 2]}); q = L.run(W + [P('Load a preset'), P('Darwin')] + Q); bad += [(ev, p.err)] if p.err or p.pages[-2][1] != q.pages[-2][1] or p.ret != q.ret else []
for ev in ([P('Mann-Whitney'), P(0)], [P('Mann-Whitney'), P(1), P(0)], [P('Mann-Whitney'), P(1), P(1)]):
    p = L.run(W + [P('Load a preset'), P('Mock jury'), ESC] + ev + [P('Kruskal')] + Q); q = L.run(W + [P('Load a preset'), P('Mock jury')] + Q); bad += [(ev, p.err)] if p.err or p.pages[-2][1] != q.pages[-2][1] or p.ret != q.ret else []
A('1 Cancel in every menu and form, help, dead keys: the page and the data stay as they were', not bad, bad[:4] or '', 43); p = L.run(W + [P(0)]); A('1 Cancel at the main menu ends', p.ret == 'RankLab: no test run')
bad = []
x = r.sample(range(1000), 20); y = [v + .5 for v in r.sample(range(1000), 20)]
for ev, H, w in ((MY('Groups'), {'D1': x, 'D2': y}, 'stopped by Esc'), (MY('Paired'), {'D1': x[:12] * 2, 'D2': y[:12] + y[8:20]}, 'stopped by Esc')):
    def pre(p): p.escat = 2
    p = L.run(ev + Q, H, pre=pre); L.p.escat = 0; j = J(p, 3)
    if w not in j or not re.search('Normal: z', j) or p.err: bad.append((ev[1:], p.err, j[-300:]))
def pre(p): p.escat = 1
p = L.run(MY('Correlation') + [P(0)], {'D1': list(range(200)), 'D2': list(range(200))}, pre=pre); L.p.escat = 0; bad += [] if p.said == ['Stopped by Esc: nothing was computed.'] and p.ret == 'RankLab: no test run' else [(p.said, p.err)]
A('1 Esc in a count: the normal approximation stays and says so; Esc in the ranking: nothing is computed', not bad, bad or '', 3)
# ---- point 2: the null page, bars and curve: read-outs, magenta, tapped values
bad = []; n_ = 0
def nul(p): return [q for e, q, _ in p.pages if q and 'null distribution' in q[0]]
X1, X2 = [1, 4, 6, 9, 12], [2, 3, 5, 7, 8, 10]; c = Counter(sum(v > w for v in s_ for w in set(range(11)) - set(s_)) for s_ in combinations(range(11), 5)); tot = sum(c.values())
p = L.run(MY('Groups') + [SK(3)] + [XY(x, 90) for x in range(32, 308, 11)] + Q, {'D1': X1, 'D2': X2})
for q in nul(p)[1:]:
    m = re.search(r'U₁ = (\d+): P\(=\) ([\d.]+), P\(≤\) ([\d.]+)', ' '.join(q)); v = int(m.group(1)); n_ += 1
    if abs(float(m.group(2)) - c[v] / tot) > .51e-4 or abs(float(m.group(3)) - sum(k for u, k in c.items() if u <= v) / tot) > .51e-4: bad.append(m.group(0))
p = L.run(MY('Groups') + [PLK, SK(3)] + [XY(x, 90) for x in range(32, 308, 11)] + Q, {'D1': X1, 'D2': X2}); sd = math.sqrt(30 * 12 / 12)
for q in nul(p)[1:]:
    m = re.search(r'at (\S+): P\(U₁ ≥ (\S+)\) = ([\d.]+)', ' '.join(q)); n_ += 1
    if not m or m.group(1) != m.group(2) or abs(float(m.group(3)) - ztail((num(m.group(1)) - 15) / sd)) > 1.2e-4: bad.append(m and m.group(0))
p = L.run(MY('Correlation') + [SK(3)] + [XY(x, 90) for x in range(32, 308, 11)] + Q, {'D1': list(range(9)), 'D2': [3, 1, 4, 2, 9, 7, 8, 5, 6]})
for q in nul(p)[1:]:
    m = re.search(r'at (\S+): P\(t ≥ (\S+)\) = ([\d.]+)', ' '.join(q)); n_ += 1
    if not m or abs(float(m.group(3)) - ttail(7, num(m.group(1)))) > 3e-4: bad.append(m and m.group(0))
A('2 the Null page: tapped values and their probabilities, bars and curves', not bad and n_ > 60, bad[:3] or '', n_)
bad = []
for nm, ev, f in (('box', [SK(2)], None),):
    p = L.run(MY('Groups') + [SK(2), RT] + Q, {'D1': [-5, -3, -1, 0], 'D2': [-9, -7, 2], 'D3': [1, 2, 3, 4]}); q = [z for _, y, _ in p.pages for z in y if z.startswith('median ')][0]
    if not re.search(r'range -5 to 0', q) or 'median -2, Q1 -3.5, Q3 -0.75' not in q.replace('−', '-'): bad.append(q)
A('2 the box page: median, quartiles (R: type 7) and range of a group with negative values can be read', not bad, bad or '')
# labels on the axes are the numbers of the ticks, not cut and not two alike
bad = []
for x in ([12000, 13000, 45000, 88000, 21000, 60000], [1000000, 1000003, 1000001, 1000006, 1000002, 1000005], [.0001, .0003, .0002, .0009, .0005, .0004], [1e8, -1e8, 5e7, 3e7, -2e7, 0], [1234567, 2345678, 9876543, 5555555, 1e6, 7e6]):
    for ev, H in ((MY('Groups') + [SK(2)], {'D1': x[:3], 'D2': x[3:]}), (MY('Groups') + [SK(2)], {'D1': x[:2], 'D2': x[2:4], 'D3': x[4:]}), (MY('Correlation') + [SK(6), SK(2)], {'D1': x, 'D2': x[::-1]}), (MY('Runs') + [SK(2)], {'D1': x})):
        p = L.run(ev + Q, H); sc = [z for z in visible(p.scr[-2]) if z[5] == 0x5A5A5A and re.fullmatch(r'-?[\d.,]+(ᴇ-?\d+|E-?\d+)?', z[1].replace('−', '-'))]; bot = [z[1] for z in sc if z[3] > 145 and z[3] < 156]; left = [z[1] for z in sc if z[2] <= 3]
        for l in (bot, left):
            if len(l) != len(set(l)): bad.append((x[0], ev[2], l))
        for z in visible(p.scr[-2]):
            if z[6] and tw(z[1], z[4]) > z[6] + 2: bad.append(('cut', z[1]))
        t = sorted((z[2], z[2] + tw(z[1], 1), z[1]) for z in sc if 145 < z[3] < 156)
        bad += [('touch', a[2], b[2]) for a, b in zip(t, t[1:]) if b[0] < a[1] - 1]
A('2 axis labels of large, small and close values: none cut, none twice, none on another', not bad, '%d: %s' % (len(bad), bad[:5]) if bad else '', 20)
# a p that rounds to 0.05.  R: 2*pnorm(-1.96) = 0.04999579
q = [L.p.ns['f_RK_PT'](v) for v in (.04999579, .0500021, .05, .0499, .00009, 1)]; A('2 a p that rounds to 0.0500 but is not 0.05 has more digits', '0.0500' not in (q[0][4:], q[1][4:]) and q[2:] == ['p = 0.0500', 'p = 0.0499', 'p < 0.0001', 'p = 1.0000'], q, 6)
# ---- presets.  Run in R on 22 Dec 2026, on the program's own list of draft numbers: kruskal.test by month H = 25.9532, p = 0.006594779;
# cor(day, number, method = "spearman") = -0.2256861; Darwin's differences: V = 96, and all 2^15 signs of the midranks give p = 0.04125977
pr = lambda n, ev=[]: J(L.run(W + [P('Load a preset'), P(n)] + ev + Q), 3); j = pr('Draft 1970: number'); A('2 the draft by month: H = 25.953, p = 0.0066 (R: kruskal.test)', 'H = 25.953' in j and 'p = 0.0066' in j, j[60:200])
j = pr('Draft 1970: day'); A('2 the draft by day: rs = -0.2257 (R: cor)', 'rs = -0.2257' in j.replace('−', '-'), j[60:200])
D_ = [6.125, -8.375, 1, 2, .75, 2.875, 3.5, 5.125, 1.75, 3.625, 7, 3, 9.375, 7.5, -6]; e = srank(pr('Darwin'), D_, 0); A('2 Darwin: the signed-rank test', not e and 'T+ = 96' in pr('Darwin') and 'p = 0.0413' in pr('Darwin'), e or '')
bad = []
for i in range(1, 12):
    p = L.run(W + [P('Load a preset'), P(i), SK(2), RT, SK(3), RT, SK(6), SK(2), SK(6), SK(1), DNK, DNK, UPK, TAIL, PLK] + Q); bad += [(i, p.err)] if p.err else []
A('1 each preset, all of its pages and keys', not bad, bad or '', 11)
# ---- beta ver08: HP's published examples (round 129).  R 4.6.1 gives the numbers beside each
HPX = lambda i, ev=[]: L.run(W + [P('Load a preset'), P("HP's published examples"), P(i)] + W + ev + Q); SI = "HP took the data from S. Siegel's book, page %s."; OWN = "The data and the printed answer are Hewlett-Packard's."
from sess5 import rr
R_ = rr('''{a=c(14.9,11.3,13.2,16.6,17,14.1,15.4,13,16.9);b=c(15.2,19.8,14.7,18.3,16.2,21.2,18.9,12.2,15.3,19.4);k=list(c(2.73,.45,2.52,1.19,3.51,2.75),c(1.79,1.83,1,.87,1.9,1.62,1.74,1.92),c(1.24,2.68,.88,2.5,1.61,1.55,3.03,.38,.22),c(.57,2.54,.36,1.56,2.39,1.23,-.1,2.98,2.15,2.25));
f=matrix(c(1,2,1,1,3,2,3,1,3,3,2,2,3,2,2.5,3,3,2,3,3,3,2,1,3,2,3,1,1,3,3,2,3,2.5,2,2,3,2,1,2,3,2,1,1,2,2,2,1,1,1,1,1,1,1,1),18);w=matrix(c(6,1,9,2,10,3,5,4,8,7,7,4,3,6,8,2,9,1,10,5,3,2,5,1,9,6,8,4,10,7),3,byrow=TRUE);
x=c(82,67,91,98,74,52,86,95,79,78,84,80,69,81,73);y=c(81,75,85,90,80,60,94,78,83,76,84,69,72,88,61);u=c(82,67,91,98,74,52,86,81,75,83,89,92,95,79,73,78,65,84,69,80);v=c(18,11,25,17,10,9,13,14,15,23,21,8,20,2,6,5,0,12,7,4);
s=c(4.5,20,20,4.5,4.5,23,16.5,23,16.5,4.5,23,25.5,11.5,11.5,11.5,4.5,20,25.5,11.5,16.5,-11.5,-4.5,-4.5,-16.5,-11.5,-4.5);
suppressWarnings(c(wilcox.test(b,a)$statistic,wilcox.test(a,b)$p.value,kruskal.test(k)$statistic,kruskal.test(k)$p.value,wilcox.test(-s,exact=FALSE)$statistic,wilcox.test(s,exact=FALSE)$p.value,friedman.test(f)$statistic,friedman.test(f)$p.value,friedman.test(w)$statistic,friedman.test(w)$p.value,cor(x,y,method="spearman"),cor.test(rank(x),rank(y))$p.value,cor(u,v,method="spearman"),cor.test(rank(u),rank(v))$p.value))}''')
g4 = lambda v: '%.4f' % v
for i, says, own, res in ((1, ('part no. 00055-90004,', 'page 125;', 'U = 66.00, z = 1.71', 'U₂ = %d, z = -1.674, exact p = %s' % (R_[0], g4(R_[1]))), OWN, 'HP-55 Statistics Programs (1974), page 125'),
                          (2, ('page 123;', 'H = 2.29', 'H = %.3f, χ² with 3 df: p = %s' % (R_[2], g4(R_[3])), '18th and 19th in size'), OWN, 'HP-55 Statistics Programs (1974), page 123'),
                          (3, ('part no. 00041-90292, page 57.', 'T = -53.00, z = 3.11, two-tailed p = 0.0023', 'T- = %d, z = +3.116, normal p = %s,' % (R_[4], g4(R_[5])), 'exact p = 0.0011'), SI % 82, 'HP-41C Applied Statistics II, page 57 (S. Siegel)'),
                          (4, ('part no. 00041-90292, page 59.', 'χ² = 8.58, p = 0.014', 'Q = %.3f, χ² with 2 df: p = %s' % (R_[6], g4(R_[7])), '8.583 by C = 0.9861.'), SI % 171, 'HP-41C Applied Statistics II, page 59 (S. Siegel)'),
                          (5, ('page 120:', 'W = .69, χ² = 18.64', 'W = 0.690, Q = %.3f, χ² with 9 df: p = %s' % (R_[8], g4(R_[9]))), OWN, 'HP-55 Statistics Programs (1974), page 120'),
                          (6, ('page 115;', 'rs = .76, z = 2.85', 'rs = %s, t(13) = 4.226, p = %s' % (g4(R_[10]), g4(R_[11])), 'here 2.85:'), OWN, 'HP-55 Statistics Programs (1974), page 115'),
                          (7, ('part no. 09100-70800,', 'program III-14, page 43:', 'rs = .6150, Z = 2.6809; H₀ rejected', 'rs = %s, t(18) = 3.309, p = %s' % (g4(R_[12]), g4(R_[13]))), OWN, 'HP 9100A/B Stat-Pac, Vol. I, III-14, page 43'),
                          (8, ('page 86;', 'mean 13.32, SD 2.41, z = -1.79', '9 runs, mean 13.32, SD 2.41, z = -1.79, exact p = 0.1101'), OWN, "HP-65 Stat Pac 2 (1975), the run test's example")):
    p = HPX(i); pg_ = [q for _, q, _ in p.pages if q and q[0].startswith("HP's example: ")]; s = ' | '.join(pg_[0]) if pg_ else ''; j = [q for _, q, _ in p.pages if q and ': results' in q[0]]
    A("3 HP's example %d: the book, HP's answer and RankLab's on its page, and the book on the result page" % i, p.err is None and len(pg_) == 1 and all(w in s for w in says) and own in s and j and res in j[0], (p.err, s))
bad = []
for i in range(1, 9):
    p = HPX(i, [SK(2), RT, SK(3), RT, SK(6), SK(2), SK(6), SK(1), DNK, DNK, UPK, TAIL, PLK]); bad += [(i, p.err)] if p.err else []
A("1 each of HP's examples, all of its pages and keys", not bad, bad or '', 8)
p = L.run(W + [P('Load a preset'), P("HP's published examples"), P(1)] + W + [ESC, P('Load a preset'), P('Darwin')] + Q); A("3 HP's page stands in front of HP's example only", sum(1 for _, q, _ in p.pages if q and q[0].startswith("HP's example: ")) == 1, p.err or '')
p = L.run(W + [P('Load a preset'), P('Darwin'), ESC, P('Load a preset'), P("HP's published examples"), P(0), P('Wilcoxon')] + Q); q = L.run(W + [P('Load a preset'), P('Darwin')] + Q); A('1 Cancel in the menu of HP\'s examples: the data stay as they were', p.err is None and p.pages[-2][1] == q.pages[-2][1] and p.ret == q.ret, p.err or '')
# ---- beta ver05: the judges' p is called rough, and only theirs
JU = 'One lawyer may have rated several judges: p is rough.'; AS = 'Assumes independent blocks (ranks within each).'
for nm, w, no in (('US judges: 3', JU, AS), ('Draft 1970: months', AS, JU)):
    p = L.run(W + [P('Load a preset'), P(nm), ESC, P('Friedman')] + Q); s = [t for _, q, _ in p.pages for t in q]; A('3 %s: the result page says "%s"' % (nm, w), p.err is None and w in s and no not in s, p.err or '')
# ---- beta ver06: what the Virtual Calculator showed (22 Dec 2026)
from ppl2 import tw
p = L.run(W + [P('Load a preset'), P('Draft 1970: months'), ESC, P('Friedman'), SK(2)] + Q); g = next(z for z in p.scr if any(i[0] == 'T' and str(i[1]).startswith('Friedman: ranks within') for i in z)); w = [(i[3], i[2], tw(str(i[1]), 1), str(i[1])) for i in g if i[0] == 'T' and i[3] >= 118 and i[3] < 170 and i[2] >= 40]
A('2 twelve treatments: rank sums and mean ranks stand clear of each other: %d numbers' % len(w), len(w) == 24 and all(a[0] != b[0] or a is b or a[1] + a[2] + 1 <= b[1] or b[1] + b[2] + 1 <= a[1] for a in w for b in w), w[:6]); tb = [[float(v[3].replace(',', '')) for v in sorted(w, key=lambda v: v[1]) if v[0] in y] for y in ((min(v[0] for v in w), min(v[0] for v in w) + 12), (max(v[0] for v in w), max(v[0] for v in w) - 12))]
A('2   and each mean is its sum over the blocks', len(tb[0]) == len(tb[1]) == 12 and all(abs(a / p.G['RKFB'] - b) <= .00500001 for a, b in zip(*tb)), tb)
p = L.run(W + [P('Load a preset'), P('Draft 1970: months'), ESC, P('Friedman'), SK(2), XY(60, 40 + 12 * 6), XY(60, 130)] + Q); A('2   a tap picks a block of the seven, and a tap on the sums picks none', p.err is None and p.G['RKFSEL'] == (p.G['RKFTOP'] + 5) * 12 + 1 or p.G['RKFSEL'] == (p.G['RKFTOP'] + 6) * 12 + 1, (p.err, p.G['RKFSEL']))
p = L.run(W + [P('Load a preset'), P('US judges: 3'), ESC, P('Friedman'), SK(2)] + Q); s = [t for _, q, _ in p.pages for t in q]; A('2 "Written rulings" and "Oral rulings" are whole, over the grid and in the mean ranks', s.count('Written rulings') >= 1 and s.count('Oral rulings') >= 1 and any('Oral rulings 1.2' in t for t in s) and not any(re.search(r'rulin( |$)|ruli( |$)', t) for t in s), [t for t in s if 'rul' in t][:6])
p = L.run(W + [P('Load a preset'), P('US judges: 3'), ESC, P('Friedman'), SK(3)] + Q); y = list(p.G['RKCVY']); A('2 the chi-square curve with 2 df starts at its true height and falls from there', y and max(y) == y[0] == p.G['RKCVM'] and all(a >= b for a, b in zip(y, y[1:])), y[:3])
for nm in ('US judges: 3', 'Darwin', 'Mock jury'):
    p = L.run(W + [P('Load a preset'), P(nm), SK(3)] + Q); z = [q for q in p.scr if any(i[0] == 'T' and 'null distribution' in str(i[1]) for i in q)][-1]; k = [i for i, v in enumerate(z) if v[0] == 'T' and v[3] == 38 and v[5] == 0xFF0000]; r = z[k[0] - 2]; A('2 %s: the red label "%s" has a white ground of its width' % (nm, z[k[0]][1]), len(k) == 1 and r[0] == 'R' and r[-1] == 0xFFFFFF and r[1] < z[k[0]][2] and r[3] >= z[k[0]][2] + tw(str(z[k[0]][1]), 1) - 1, r)
bad = []; n_ = 0      # beta ver07: the red line of the statistic never runs through its own label
for ev in [[P('Load a preset'), P(i), SK(3)] for i in range(1, 12)] + [[P('Load a preset'), P('Darwin'), ESC, P(t), SK(3)] for t in ('Sign', 'Wilcoxon')]:
    p = L.run(W + ev + Q)
    for z in (q for q in p.scr if any(i[0] == 'T' and 'null distribution' in str(i[1]) for i in q)):
        for i, v in enumerate(z):
            if v[0] == 'T' and v[3] == 38 and v[5] == 0xFF0000:
                n_ += 1; ln = [q for q in z if q[0] == 'L' and q[1] == q[3] and 0xFF0000 in q[5:]]; bad += [(ev[1], str(v[1]), v[2], ln[:1])] if not ln or any(v[2] - 1 < q[1] < v[2] + tw(str(v[1]), 1) for q in ln) else []
A('2 the red line stands clear of its label on %d null pages (beta ver07)' % n_, n_ > 8 and not bad, bad[:3])
p = L.run(W + [P('Load a preset'), P('US judges: 3'), ESC, P('Friedman'), SK(2), PL if 'PL' in globals() else K(50)] + Q); s_ = [q[0] for _, q, _ in p.pages if q and q[0].startswith('Friedman: ') and 'blocks' in q[0]]; A('2 the title over the grid says what the grid shows: %s' % s_[-2:], any(t.startswith('Friedman: ranks within') for t in s_) and any(t.startswith('Friedman: the values') for t in s_), s_)
# ---- point 3
h = ' '.join(t for _, q, _ in L.run(W + [P('Help')] + W * 11 + [P(0)]).pages for t in q)
for t, w in (('exact p of the signed-rank test for n up to 50', 'n ≤ 50'), ('of U for n1 n2 up to 400', '≤ 400'), ('of Spearman for n up to 7, of Kendall for n up to 30', r'n ≤ 7.*n ≤ 30'), ('of the runs for n up to 2,000', 'n ≤ 2,000'), ('why these limits', 'The limits on n .* minutes'), ('two-sided = twice the smaller tail', 'twice the smaller tail'), ('zeros are dropped', 'dropped'), ('0.5 toward the mean', '0.5 toward the mean'), ('ties: midranks', 'MIDRANK'), ('quartiles as in R', r'Quartiles: as in R'), ('differences are rounded to 10 decimals', '10 decimals'), ('Hodges-Lehmann up to n = 100', '≤ 100'), ('the smallest and largest value', '100,000,000')):
    A('3 in help: ' + t, re.search(w, h) is not None)
A('1 every number field takes numbers only (the calculator refuses a list there)', not L.loose, L.loose or '')
A('1 2 no stop and no text cut or past an edge in %d sessions' % L.n, not L.bad, '%d: %s' % (len(L.bad), [(b[0], b[1], str(b[2])[:260]) for b in L.bad[:4]]) if L.bad else '')
long_ = too_long('RankLab_beta_ver10', RETS); A('2 what Quit gives fits the five lines of the calculator\'s box, in all %d texts of these sessions (beta ver07)' % len(RETS), len(RETS) > 40 and not long_ and len(box('RankLab_beta_ver10', 'RankLab: n = 1,000, rs = -0.2257, tau-b = -0.1489, Kendall normal p < 0.0001 (two-sided)')) == 5, long_[:3] or '')
T.end()
