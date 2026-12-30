"""test_TrendTest.py -- the four-point standard (verify/standard/README.md) for TrendTest. References: S and V with exact fractions; the tail of chi-square from the incomplete gamma series; Wilson and Woolf limits written out; R's prop.trend.test for the snoring data (72.65882 after the factor (N-1)/N)."""
from fractions import Fraction as Q
from kit_number import *
L = Lab('programs/TrendTest_beta_ver10.txt', 'TRENDTEST'); D = S; E_ = K(4); DR = {}
def counted(f, *a): DR['n'] = DR.get('n', 0) + 1; return f(*a)
L.wrap('trDrawView', counted)
END = [E_, P(7)]
def run(ev, end=None, **k): DR.clear(); return L.run([K(1)] + ev + (END if end is None else end), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def upper(df, x):
    "P(chi-square > x): 1 minus the series of the lower incomplete gamma, or its continued fraction in the tail"
    a = df / 2; z = x / 2
    if z <= 0: return 1.
    if z < a + 1:
        t = s = 1 / a; n = a
        for _ in range(2000): n += 1; t *= z / n; s += t
        return 1 - s * math.exp(-z + a * math.log(z) - math.lgamma(a))
    b = z + 1 - a; c = 1e300; d = 1 / b; h = d
    for i in range(1, 2000): an = -i * (i - a); b += 2; d = 1 / (an * d + b); c = b + an / c; h *= d * c
    return h * math.exp(-z + a * math.log(z) - math.lgamma(a))
class T3:
    def __init__(s, x, a, n):
        x = [Q(str(v)) for v in x]; s.x, s.a, s.n, s.k = x, a, n, len(x); N, A = sum(n), sum(a); m = Q(sum(i * j for i, j in zip(x, n))) / N; sx = sum(j * (i - m) ** 2 for i, j in zip(x, n))
        S_ = sum(i * j for i, j in zip(x, a)) - A * m; V = Q(A * (N - A), N * (N - 1)) * sx; s.t = float(S_ ** 2 / V); s.b = float(S_ / sx); s.a0 = float(Q(A, N) - S_ / sx * m)
        s.p2 = float(sum((Q(c) - Q(j * A, N)) ** 2 / Q(j * A, N) + (Q(c) - Q(j * A, N)) ** 2 / (j - Q(j * A, N)) for c, j in zip(a, n))); s.d = max(0, s.p2 - s.t); s.pt = math.erfc((s.t / 2) ** .5); s.pp = upper(s.k - 1, s.p2); s.pd = upper(s.k - 2, s.d) if s.k > 2 else None
        s.sm = sum((Q(j * A, N) < 5) + (j - Q(j * A, N) < 5) for j in n); s.ci = []; z = 1.959964
        for c, j in zip(a, n): p = c / j; q = 1 + z * z / j; m_ = (p + z * z / 2 / j) / q; h = z * (p * (1 - p) / j + z * z / 4 / j / j) ** .5 / q; s.ci.append((p, max(0, m_ - h), min(1, m_ + h)))
        s.h = any(c == 0 or c == j for c, j in zip(a, n)); e = .5 * s.h; a1, b1 = a[0] + e, n[0] - a[0] + e; s.o = []
        for c, j in zip(a, n): u, v = c + e, j - c + e; o = u * b1 / v / a1; se = (1 / u + 1 / v + 1 / a1 + 1 / b1) ** .5; s.o.append((o, o * math.exp(-z * se), o * math.exp(z * se)))
def ps(p): return 'p < 0.0001' if p < .0001 else 'p = ' + fx(p, 4)
def os_(o): return fx(o, 1) if o >= 100 else fx(o, 2) if o >= 10 else '< 0.001' if o < .001 else fx(o, 3)
def say(t):
    w = 'falls' if t.b < 0 else 'rises'
    if t.pt < .05: return 'The proportion ' + w + (' with the score, but not along a straight line.' if t.k > 2 and t.pd < .05 else ' steadily with the score.' if t.k > 2 else ' from level 1 to level 2.')
    return 'The levels differ, but there is no clear steady rise or fall.' if t.k > 2 and t.pd < .05 else 'No clear rise or fall with the score (p is 0.05 or more).' if t.k > 2 else 'No clear difference between the levels (p is 0.05 or more).'
def near(s, v, d): return s in (fx(v, d), fx(v + 6e-10, d), fx(v - 6e-10, d), fx(v * (1 + 1e-9), d), fx(v * (1 - 1e-9), d))
def judge(name, r, t, i=-1):
    if bad(r): return C.ok(name, False, bad(r))
    T = [mi(z) for z in txt(r, pages(r)[i])]; q = []; f = lambda s: next((z for z in T if z.startswith(s)), '')
    for lab, v, p in (('Trend (1 df):  χ² = ', t.t, t.pt), ('Pearson (%d df):  χ² = ' % (t.k - 1), t.p2, t.pp)) + ((('Departure (%d df):  χ² = ' % (t.k - 2), t.d, t.pd),) if t.k > 2 else ()):
        z = f(lab)[len(lab):].split('   ')
        if len(z) != 2 or not near(z[0], v, 3) or z[1] not in (mi(ps(p)), mi(ps(p + 1e-9)), mi(ps(p - 1e-9))): q.append((lab, z, v, p))
    if say(t) not in T: q.append((say(t),))
    w = '%s below 5, so the p-values are rough.' % ('1 expected count is' if t.sm == 1 else '%d expected counts are' % t.sm)
    if (mi(w) in T) != (t.sm > 0): q.append((w,))
    for c, j, (p, lo, hi) in zip(t.a, t.n, t.ci):
        if '%s/%s' % (fx(c, 0), fx(j, 0)) not in T or fx(p, 4) not in T or mi('(%s-%s)' % (fx(lo, 3), fx(hi, 3))) not in T: q.append((c, j, p, lo, hi))
    m = re.match(r'WLS line:  proportion = ([\u2212\d.,]+) ([+\u2212]) ([\d.,]+) \* score(/1,000)?$', f('WLS line')); nm = lambda s: float(s.replace(',', '').replace('\u2212', '-'))
    if not m or abs(nm(m[3]) * (1 if m[2] == '+' else -1) / (1000 if m[4] else 1) - t.b) > .006 * abs(t.b) + 1e-12 or abs(nm(m[1]) - t.a0) > 6e-5: q.append((f('WLS line'), t.a0, t.b))
    g = r.G; q += [(k, g[k], v) for k, v in (('TR_X2T', t.t), ('TR_P', t.pt), ('TR_X2', t.p2), ('TR_B', t.b)) if abs(g[k] - v) > 1e-8 * max(abs(v), 1e-30) + 1e-13]
    C.ok('%s: trend %s, %s' % (name, fx(t.t, 3), ps(t.pt)), not q, (q, T))
def enter(x, a, n): return [P(1), P(len(x) - 1), F(*x), F(*a), F(*n)]
SN = ([0, 2, 4, 5], [24, 35, 21, 30], [1379, 638, 213, 254]); SL = ([5, 6, 7, 8, 9], [38, 40, 36, 44, 44], [160, 320, 480, 320, 160]); PC = ([0, 1, 2, 3], [72, 66, 51, 88], [400, 240, 150, 200])
C.ok("R's prop.trend.test for snoring", abs(T3(*SN).t - 72.65882) < 5e-6)
for k, e in ((1, SN), (2, SL), (3, PC)): judge('example %d' % k, run([P(5), P(k)]), T3(*e))
for x, a, n in (([0, 1], [3, 9], [20, 20]), ([999.999, 1000], [3, 0], [10, 10]), ([-1000, 1000], [1, 1], [2, 1]), ([1, 2, 3], [10, 10, 10], [50, 50, 50]), ([1, 2, 3, 4, 5, 6], [60, 50, 40, 30, 20, 10], [99999] * 6), ([0, .001, .002], [30, 45, 61], [100, 100, 100]), ([.125, .25, .5], [5, 9, 20], [40, 40, 40]),
                ([1, 2, 3], [0, 5, 10], [10, 10, 10]), ([0, 100, 1000], [5, 6, 30], [100, 100, 100]), ([1, 2, 3], [40, 10, 12], [50, 50, 50]), ([1, 2], [1, 0], [1, 1]), ([10, 20, 30, 40], [2, 4, 4, 9], [40, 40, 40, 40]), ([1, 2, 3], [99998, 1, 1], [99999, 99999, 99999]), ([1, 2, 3], [50, 20, 45], [100, 100, 100])):
    judge('typed: %s, %s of %s' % (x, a, n), run(enter(x, a, n)), T3(x, a, n))
mid = lambda n: [sum(n[:i]) + (n[i] + 1) / 2 for i in range(len(n))]
judge('Scores: 1, 2, 3', run([P(5), P(1), D(3)]), T3([1, 2, 3, 4], *SN[1:])); judge('Scores: midranks, the slope for 1,000 units of score', run([P(5), P(1), D(3), K(50)]), T3(mid(SN[2]), *SN[1:])); judge('  and round again', run([P(5), P(1), D(3), D(3), D(3)]), T3(*SN))
b = mid([99999] * 6); judge('midranks of 600,000 people', run(enter([1, 2, 3, 4, 5, 6], [60, 50, 40, 30, 20, 10], [99999] * 6) + [D(3), D(3)]), T3(b, [60, 50, 40, 30, 20, 10], [99999] * 6))
# ---- pages 2, 3 and 4
r = run([P(5), P(2), K(8)]); C.ok('page 2: the sum adds up in its three decimals', 'Pearson χ² 54.220 = trend 1.105 + departure 53.115' in txt(r, pages(r)[-1]), txt(r, pages(r)[-1]))
def page3(name, ev, e):
    r = run(ev + [K(8), K(8)]); t = T3(*e); T = [mi(z) for z in txt(r, pages(r)[-1])]; q = [w for o, lo, hi in t.o[1:] for w in (os_(o), mi('(%s - %s)' % (os_(lo), os_(hi)))) if mi(w) not in T]
    C.ok('page 3, %s: the odds ratios, the sentence, the letters explained' % name, not bad(r) and not q and 'At level %d the odds are %s times those at level 1.' % (t.k, os_(t.o[-1][0])) in T and 'x = score, a = cases, and n = people at a level;' in T and any('0.5 is added to every cell' in z for z in T) == t.h, (q, T))
page3('snoring', [P(5), P(1)], SN); page3('a zero cell', enter([1, 2, 3], [0, 5, 10], [10, 10, 10]), ([1, 2, 3], [0, 5, 10], [10, 10, 10]))
r = run([P(5), P(1), K(8), K(8), K(8)]); t = T3(*SN); C.ok('page 4: slope and intercept', has(r, 'Least squares as calculus') and any('b = %s' % fx(t.b, 5)[:6] in z for z in txt(r, pages(r)[-1])), txt(r, pages(r)[-1]))
r = run([P(5), P(1), K(8), K(8), K(8), K(8), K(7)]); C.ok('Right stops at page 4, Left goes back', any(z.startswith('Page 3 of 4.') for z in txt(r, pages(r)[-1])))
# ---- the plots
r = run([P(5), P(1), D(1), K(1)]); T = [mi(z) for z in txt(r, pages(r)[-1])]; C.ok('the plot says the same sentence as the results', say(T3(*SN)) in T and 'χ²trend = 72.66, p < 0.0001, scores as entered' in T, T)
r = run([P(5), P(1), D(1), K(1), K(8), K(2), D(4), P(3), F(*SN[0]), CANCEL, K(33)]); a = r.G['TRA']; C.ok('Up changes the cases of the chosen level', not bad(r) and a[1] > 35 and a[0] == 24, (bad(r), a)); e = (SN[0], [int(v) for v in a], SN[2])
r = run([P(5), P(1), D(1), K(1), K(8), K(2), E_, P(2)]); judge('  and the results follow, with a note', r, T3(*e)); C.ok('  "Counts changed by dragging"', any('Counts changed by dragging' in z for z in last(r)))
r = run([P(5), P(1), D(1), K(1), K(8), K(2), D(3), K(47), E_, P(2)]); judge('the 0 key restores counts and scores', r, T3(*SN)); r = run([P(5), P(1), D(3), K(42)]); C.ok('  the 1 key does not', 'scores: 1,2,3...' in last(r), last(r)[:4]); r = run([P(5), P(1), D(3), D(5)]); judge('Restore on the screen', r, T3(*SN))
r = run([P(5), P(1), D(2), K(8)]); y = {z[1]: (z[2], z[3]) for z in visible(r.screens[pages(r)[-1]][1])}; C.ok('the odds ratio plot: "ref" stands above its circle, inside the chart', not bad(r) and 'ref' in y and y['ref'][1] < 140 and has(r, 'L2 vs L1:  OR 3.277  (1.932 - 5.558)', 'The odds of the outcome here, divided by those at level 1.'), y.get('ref'))
r = run([P(5), P(1), D(2), K(7), K(7), K(8), K(8), K(8), K(8)]); C.ok('levels stop at 1 and 4', has(r, 'L1: the reference level, OR = 1') and any(z.startswith('L4 vs L1') for z in last(r)))
path = [(144, y) for y in range(110, 60, -8)]; on = [0]; m0 = L.p.mouse; g0 = L.p.getkey
def mouse():
    if on[0] and path: x, y = path.pop(0); return [[x, y, x, y, 0], []]
    m = m0(); on[0] = 1 if m[0] and m[0][1] < 218 else 0; return m
r = run([P(5), P(1), D(1), K(1)]); X, Y = L.p.G['TRDX'][1], L.p.G['TRDY'][1]; path[:] = [(X, Y - 8 * i) for i in range(1, 6)]; L.p.mouse = mouse; L.p.getkey = lambda: -1 if on[0] and path else g0()
r = run([P(5), P(1), D(1), K(1), TAP(X, Y), E_, P(2)]); L.p.mouse = m0; L.p.getkey = g0; a = [int(v) for v in r.G['TRA']]; judge('a dot dragged up 40 pixels: %d cases' % a[1], r, T3(SN[0], a, SN[2])); C.ok('  only that level changed', a[1] > 35 and a[0] == 24 and a[2:] == [21, 30], a)
# ---- the forms: a wrong number brings its own form back with what was typed
def again(name, ev, w, n=1):
    r = run(ev); C.ok('%s: said, and the form comes back' % name, not bad(('' and r) or L_(r)) and len(r.msgs) == n and all(x in r.msgs[0] for x in w), (r.err, r.left, r.msgs)); return r
class L_:
    def __init__(s, r): s.err, s.left, s.msgs = r.err, r.left, []
G2 = [F(1, 2, 4), F(1, 2, 3), F(10, 10, 10)]; ok = T3([1, 2, 4], [1, 2, 3], [10, 10, 10]); r3 = lambda r: judge('  and then the table is right', NS(**{**vars(r), 'left': []}), ok)
for nm, x, w in (('scores that fall', (1, 3, 2), 'must increase'), ('two equal scores', (1, 1, 2), 'must increase'), ('a score of 1,001', (1, 2, 1001), '-1,000 to 1,000'), ('a huge score', (1, 2, 1e99), '-1,000 to 1,000')): r = again(nm, [P(1), P(2), F(*x)] + G2, (w,)); r3(r)
for nm, a, n, w in (('more cases than people', (1, 20, 3), (10, 10, 10), 'Level 2 has 20 cases and a total of 10'), ('minus 1 case', (-1, 2, 3), (10, 10, 10), 'Level 1 has'), ('a total of 0', (0, 2, 3), (0, 10, 10), 'Level 1 has 0'), ('half a case', (1, 2.5, 3), (10, 10, 10), 'Look at level 2'), ('half a person', (1, 2, 3), (10, 10, 10.5), 'Look at level 3'), ('100,000 people', (1, 2, 3), (10, 10, 100000), 'at most 99,999'), ('no cases at all', (0, 0, 0), (10, 10, 10), 'no trend to test'), ('all of them cases', (10, 10, 10), (10, 10, 10), 'no trend to test')):
    r = again(nm, [P(1), P(2), F(1, 2, 4), F(*a), F(*n)] + G2[1:], (w,)); r3(r)
    f = [x for x in r.forms]; C.ok('  the forms showed what was typed', len(f) == 5, len(f))
r = run([P(5), P(1), D(4), P(3), F(0, 2, 4, 6), CANCEL]); judge('a form left with Esc: the old table stays', r, T3(*SN)); r = run([P(1), P(0), P(2), P(3), P(4), P(7)], end=[]); C.ok('no data yet: said each time', not r.err and not r.left and len(r.msgs) == 3 and r.ret == 'TrendTest: no table', (r.msgs, r.ret)); r = run([P(5), P(0), P(7)], end=[]); C.ok('no example chosen', not bad(r) and r.ended)
L.p.withstale = True; r = run(enter(*SN)); judge('a key still down after the forms', r, T3(*SN)); L.p.withstale = False
# ---- keys, help, opening, end
for nm, ev in (('results', [P(5), P(1)]), ('odds ratio plot', [P(5), P(1), D(2)])): n0 = run(ev) and DR['n']; r = run(ev + [K(33), K(1), K(42)]); C.ok('%s: keys without a job draw nothing' % nm, not bad(r) and DR['n'] == n0, (bad(r), DR['n'], n0))
r = run([P(5), P(1), D(1), K(1)]); n0 = DR['n']; r = run([P(5), P(1), D(1), K(1), K(33), K(42)]); C.ok('proportions plot: the same', not bad(r) and DR['n'] == n0, DR)
for nm, ev, pg in (('the menu at the start', [], 1), ('the results', [P(5), P(1), E_], 1), ('the odds ratios', [P(5), P(1), K(8), K(8), E_], 4), ('a plot', [P(5), P(1), D(2), E_], 2)):
    r = run(ev + [P(6)] + [K(1)] * (7 - pg), end=[P(7)]); q = [m[1] for i in pages(r) for z in txt(r, i) for m in [re.match(r'TrendTest help (\d)/6', z)] if m]; q = [x for i, x in enumerate(q) if i == 0 or q[i - 1] != x]; C.ok('help from %s opens at page %d and runs to 6' % (nm, pg), not bad(r) and q == [str(i) for i in range(pg, 7)], (bad(r), q))
r = run([P(6), K(1), E_, P(5), P(1), K(8), K(8), E_, P(2)]); C.ok('Esc leaves the help; Results comes back to the page last seen', not bad(r) and any(z.startswith('Page 3 of 4.') for z in last(r)))
r = L.run([K(1), P(7)]); C.ok('the opening page: what it is for, what to do first, the version', has(r, 'Does the proportion with an outcome change across', 'TrendTest beta ver10')); r = run([P(5), P(1)]); C.ok('Home gets the summary', r.ret == 'TrendTest: χ² trend = 72.6588 (1 df), p < 0.0001; Pearson χ² = 72.7821 (3 df)', r.ret)
print('Round 127: the small faults of the Virtual Calculator check')
r = run(enter([1, 2, 3], [0, 300, 500], [1000] * 3) + [K(8)] * 5); q = []
for x, a, n in (([1, 2, 3], [0, 300, 500], [1000] * 3), ([-1000, -500.125, -.001, .125, 500.5, 1000], [1, 50000, 99998, 0, 12345, 99999], [99999] * 6), ([1, 2, 3], [99999, 1, 99999], [99999] * 3), ([1, 2, 99999], [10, 20, 30], [100] * 3)):
    r = run(enter(x, a, n) + [S(k) for k in (1, 2, 3, 4)] + [K(8)] * 4)
    for i in pages(r):
        V = [z for z in visible(r.screens[i][1])]; ax = sorted(z[3] for z in V if z[1][:1].isdigit() and z[2] == 6)
        if any('log' in z[1] and 'level 1' in z[1] for z in V) and any(b - a_ < 11 for a_, b in zip(ax, ax[1:])): q.append(('axis', x, ax))
        q += [('edge', z[1], z[2]) for z in V if z[2] + tw(z[1], z[4]) > 320.5 or z[7] and tw(z[1], z[4]) > z[7] + .5]
C.ok('very large tables: the numbers of the OR axis keep 11 pixels, and every line is whole', not q, q[:4]); C.ok('odds ratios of a million and more, as text', [L.f('trOrStr', v) for v in (99999.94, 123456.7, 9999999, 12345678, 9.96e9)] == ['99999.9', '123457', '9999999', '1.2E7', '1.0E10'], [L.f('trOrStr', v) for v in (99999.94, 123456.7, 9999999, 12345678, 9.96e9)])
q = []
for x in ([1, 2, 1000], [0, 1, 2, 3, 4, 1000], [1, 998, 999, 1000], [-1000, -999.125, 0, .125, 999, 1000], [0, 1, 2, 3]):
    r = run(enter(x, [10 + 5 * i for i in range(len(x))], [100] * len(x)) + [S(1), S(2)]); seen = 0
    for i in pages(r):
        V = visible(r.screens[i][1]); lab = [z for z in V if z[1] == 'score:']
        if not lab: continue
        seen += 1; row = sorted((z[2], z[2] + tw(z[1], z[4]), z[1]) for z in V if z[3] == lab[0][3])
        q += [('over', x, a, b) for a, b in zip(row, row[1:]) if b[0] < a[1] - .5]
        if row[-1][1] > 320.5 or float(row[-1][2].replace(',', '').replace('\u2212', '-').replace('\u207b', '-')) != x[-1]: q.append(('last', x, row[-1]))
        if x == [0, 1, 2, 3] and len(row) != 5: q.append(('all four', row))
    if bad(r) or seen < 2: q.append(('plots', x, seen, bad(r)))
C.ok('scores close together: none is written on another, and the last one is always there', not q, q[:4])
print("Round 129: HP's published examples")
HPT = (([1, 2, 3], [232, 260, 197], [400, 500, 400], ('HP-55 Statistics Programs (1974), part no. 00055-90004,', 'χ² = 6.47, θ = .53', 'Pearson, 2 df: χ² = 6.473, p = 0.0393; θ = 0.5300', 'trend, 1 df: χ² = 6.142, p = 0.0132'), ("HP's three samples: HP-55 Statistics Programs (1974)", 'samples 1, 2, 3')),
       ([1, 2, 3, 4], [42, 18, 170, 90], [50, 30, 220, 99], ('part no. 00075-90076, page 73 (George and Richard Rankin).', 'chi-square = 16.50082, df = 3, theta = .19799', 'Pearson, 3 df: χ² = 16.50082, p = 0.0009', 'trend, 1 df: χ² = 3.182, p = 0.0745; failed: 0.19799'), ('HP-75 Test Statistics, page 73: children who passed',)),
       ([1, 2, 3], [2, 5, 4], [5, 13, 11], ('χ² = .02, C = .03', 'Pearson, 2 df: χ² = 0.0221, p = 0.9890; C = 0.0276'), ("HP's 2 by 3 table: HP-55 Statistics Programs (1974)", 'columns 1, 2, 3; cases = row A')))
own = "The data and the printed answer are Hewlett-Packard's."
for i, (x, a, n, says, lab) in enumerate(HPT, 1):
    r = run([P(5), P(4), P(i), K(1)]); q = [txt(r, j) for j in pages(r)]; c = [z for z in q if any(t.startswith("HP's example: ") for t in z)]
    C.ok("HP's example %d: the book, HP's answer and TrendTest's stand on its page" % i, not bad(r) and len(c) == 1 and all(w in c[0] for w in says + (own,)), (bad(r), c)); judge('  and its table, worked out again with exact fractions', r, T3(x, a, n)); C.ok('  the book stands on the page of results', all(w in q[-1] for w in lab), q[-1][:4])
    r = run([P(5), P(4), P(i), ('tap', 100, 100), D(1), K(8), K(2), D(3), D(5), K(8), K(8), K(8), K(8)]); C.ok('  every page, the plots and the keys', not bad(r), bad(r))
OV = []                                                                 # where the word "overall" stands: its dotted line, and the trend line under it
for ev in ([P(5), P(1)], [P(5), P(2)], [P(5), P(3)]) + tuple([P(5), P(4), P(i), K(1)] for i in (1, 2, 3)):
    r = run(ev + [S(1), K(8)]); G = r.G; o = next(z for z in visible(r.screens[pages(r)[-1]][1]) if z[1] == 'overall'); N_ = G['TRTOT']; X = G['TRX']; Y = [u / v for u, v in zip(G['TRA'], N_)]
    mx = sum(n * v for n, v in zip(N_, X)) / sum(N_); my = sum(G['TRA']) / sum(N_); sl = sum(n * (v - mx) * (y - my) for n, v, y in zip(N_, X, Y)) / sum(n * (v - mx) ** 2 for n, v in zip(N_, X))
    py = lambda v: 152 - v / G['TRYHI'] * 124; at = G['TRXHI'] - 26 / 260 * (G['TRXHI'] - G['TRXLO']); OV.append((round(py(my)) - o[3], round(py(my + sl * (at - mx))) - o[3]))
C.ok('the word "overall" is not crossed by the trend line in any example', all(not bad(r) and d in (11, -1) and not 1 < l < 11 for d, l in OV), OV)
a = T3(*HPT[0][:3]); b = T3(*HPT[1][:3]); c = T3(*HPT[2][:3]); C.ok("HP's own numbers: 6.47 and .53, 16.50082 and .19799, .02 and .03", (fx(a.p2, 2), fx(689 / 1300, 2), fx(b.p2, 5), fx(79 / 399, 5), fx(c.p2, 2), fx((c.p2 / (c.p2 + 29)) ** .5, 2)) == ('6.47', '0.53', '16.50082', '0.19799', '0.02', '0.03'), (a.p2, b.p2, c.p2))
r = run([P(5), P(1), E_, P(5), P(4), P(0), P(2)]); judge("Cancel in the menu of HP's examples: the data stay", r, T3(*SN)); r = run([P(5), P(4), P(1), K(1), E_, P(5), P(1)]); q = sum(any(t.startswith("HP's example: ") for t in txt(r, j)) for j in pages(r)); C.ok("HP's page stands in front of HP's examples only", not bad(r) and q == 1, (bad(r), q))
r = run([P(6)] + [K(1)] * 5); C.ok("help page 6 names HP's books", has(r, "TrendTest help 6/6: HP's examples", 'HP-55 Statistics Programs (1974), pages 103 and 117.', 'a program by George and Richard Rankin.'))
layout(L); C.end()
