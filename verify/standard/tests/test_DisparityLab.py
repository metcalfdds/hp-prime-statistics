"""test_DisparityLab.py: DisparityLab beta ver05 against points 1 to 3 of verify/standard/README.md, in the second runner.
Independent numbers: exact fractions and whole-number binomial coefficients, worked out here from the four counts; for groups of
thousands, sums of logarithms.  Nothing is taken from the program but its screens."""
from fractions import Fraction as Fr
from decimal import Decimal
import random
from kit_lab import *
FILE = next(p for p in ('candidates/DisparityLab_beta_ver05.txt', 'programs/DisparityLab_beta_ver05.txt') if os.path.exists(REPO + p))
L = Lab(FILE, 'DISPARITYLAB')
E1 = [K(30)]; END = [K(4)]; OUT = [K(4), K(4)]; TI, DV, Q = '\u00d7', '\u00f7', '"'
CT = lambda *t: [S(2), F(*t)]; M = lambda n: [S(6), P(n)]; CASE = lambda i: [S(3), P(i), K(4)]
sys.path.insert(0, REPO + 'verify/disparitylab_ver03'); from words import QUIZ, HELP, CASES; sys.path.insert(0, REPO + 'verify/round105/test'); import new_words; HELP = new_words.today('DisparityLab', HELP); CASES = new_words.today('DisparityLab', CASES)
one = lambda t: re.sub(' +', ' ', ' '.join(t)); norm = lambda s: re.sub(' +', ' ', s.replace('\u201c', Q).replace('\u201d', Q))
def rd(v, d): q = 10 ** d; return Fr(math.floor(v * q + Fr(1, 2)), q)
def tx(v):
    s = '{:,.9f}'.format(Decimal(v.numerator) / Decimal(v.denominator)); return s.rstrip('0').rstrip('.')
def sig(v, n):
    e = 0
    while v >= Fr(10) ** (e + 1): e += 1
    while v < Fr(10) ** e: e -= 1
    q = Fr(10) ** (n - 1 - e); return Fr(math.floor(v * q + Fr(1, 2))) / q
def near(v, d, line):
    "rounded to d decimals, or to more where that would stand on the line"
    while d < 9 and rd(v, d) == line and v != line: d += 1
    return rd(v, d), d
def pct(x, n):
    v = Fr(100 * x, n)
    if v > Fr(999, 10) and x < n: return 'over 99.9%'
    if 0 < v < Fr(1, 100): return 'under 0.01%'
    return tx(rd(v, 2 if v < 10 else 1)) + '%'
def fisher(a, n, c, m):
    "-> p in both directions, p in the direction of the gap in group 2 (c of m)"
    N, k = n + m, a + c; lo, hi = max(0, k - n), min(k, m); up = c * N >= m * k
    if N <= 3000:
        w = {x: math.comb(m, x) * math.comb(n, k - x) for x in range(lo, hi + 1)}; t = sum(w.values())
        return Fr(sum(v for v in w.values() if v <= w[c]), t), Fr(sum(v for x, v in w.items() if (x >= c if up else x <= c)), t)
    lf = lambda z: math.lgamma(z + 1); lw = lambda x: lf(m) - lf(x) - lf(m - x) + lf(n) - lf(k - x) - lf(n - k + x); top = max(lw(x) for x in range(lo, hi + 1))
    w = {x: math.exp(lw(x) - top) for x in range(lo, hi + 1)}; t = math.fsum(w.values()); z = w[c] * (1 + 1e-6)
    return Fr(math.fsum(v for v in w.values() if v <= z) / t), Fr(math.fsum(v for x, v in w.items() if (x >= c if up else x <= c)) / t)
def truth(a, n, c, m):
    N, k = n + m, a + c; r = Fr(100) * min(Fr(a, n), Fr(c, m)) / max(Fr(a, n), Fr(c, m)); ex = Fr(m * k, N); var = Fr(n * m * k * (N - k), N ** 3); z2 = (c - ex) ** 2 / var; z = Fr(math.sqrt(z2)); p, p1 = fisher(a, n, c, m)
    return NS(r=r, ex=ex, sd=Fr(math.sqrt(var)), z=z, p=p, p1=p1, fl=[int(r < 80), int(z2 > 4), int(p < Fr(1, 20))], small=Fr(min(n, m) * min(k, N - k), N) < 5, same=a * m == c * n)
def ptx(p):
    if p < Fr(1, 10 ** 4): return 'p is under 0.0001'
    if p < 1 and rd(p, 4) == 1: return 'p is over 0.9999'
    v, d = near(p, 4, Fr(1, 20)); return 'p = {:.{}f}'.format(float(v), d)
def ztx(z): v, d = near(z, 2, 2); return '{:,.{}f}'.format(float(v), d)
def summ(t):
    n = sum(t.fl); return 'The two rates are the same. No flags.' if t.same else ('No check flags this gap.', 'Only one check flags this gap.', 'Two of the three checks flag this gap.', 'All three checks flag this gap.')[n]
STEPS = [q * 10 ** k for k in range(5) for q in (1, 2, 5)]

# ---- point 2: every page for four counts ----
def pages_of(a, n, c, m, prec=False, names=('Group 1', 'Group 2', 'picked')):
    same0 = (a, n, c, m) == (10, 20, 7, 20)
    r = L.run(E1 + ([] if same0 else CT(a, n, c, m)) + [K(42), K(4), K(43), K(4), K(44), K(4), S(1), K(4)] + END, prec=prec); bad = []
    if r.err or r.left or r.msgs: return [(r.err, r.left, r.msgs)]
    if same0: names = ('Group 1', 'Group 2', 'hired')
    t = truth(a, n, c, m); g1, g2, vb = names; pg = [txt(r, i) for i in pages(r)]; al = [one(z) for z in pg]; i0 = 1 if same0 else 2
    def want(s, *z): bad.extend([(w, s[:900]) for w in z if w not in s])
    mn, wa, wb, wc, sz = al[i0], al[i0 + 1], al[i0 + 3], al[i0 + 5], pg[i0 + 7]; rt = tx(near(t.r, 1, 80)[0])
    want(mn, '{}: {:,} of {:,} {} {}'.format(g1, a, n, vb, pct(a, n)), '{}: {:,} of {:,} {} {}'.format(g2, c, m, vb, pct(c, m)), summ(t), 'A flag does not prove discrimination.', 'A process can be unfair even without a flag.')
    fl = ['Flag' if f else 'No flag' for f in t.fl]; sm = ' Small sample.' if t.small else ''
    want(mn, 'Lower / higher = {}%. Flag below 80%. {} How many SDs'.format(rt, fl[0]), 'Gap = {} SDs. Flag above 2.{} {} Fish'.format(ztx(t.z), sm, fl[1]), '{}. Flag below 0.05. {} {}'.format(ptx(t.p), fl[2], summ(t)))
    bars = [q for q in r.screens[pages(r)[i0]][1] if q[0] == 'R' and q[1] == 7]; wd = [math.floor(Fr(239 * x, y) + Fr(1, 2)) for x, y in ((a, n), (c, m))]; bad += [] if [q[3] - q[1] + 1 for q in bars] == [w for w in wd if w > 0] else [('bars', bars, wd)]
    lowr, high = ((g2, c, m), (g1, a, n)) if c * n < a * m else ((g1, a, n), (g2, c, m))
    want(wa, *['{}: {:,} {} {:,} = {}'.format(z[0], z[1], DV, z[2], pct(z[1], z[2])) for z in (lowr, high)]); want(wa, 'The lower rate is {}% of the higher one.'.format(rt), 'Now look at those not {}: {} against {}.'.format(vb, pct(lowr[2] - lowr[1], lowr[2]), pct(high[2] - high[1], high[2])))
    want(wa, 'These rates also match.' if t.same else 'Everyone in {} was selected.'.format(high[0]) if high[1] == high[2] else 'The first percentage is {} times the second.'.format(tx(sig(Fr(lowr[2] - lowr[1], lowr[2]) / Fr(high[2] - high[1], high[2]), 3))))
    d = abs(c - t.ex); want(wb, 'In all: {:,} of {:,} {}.'.format(a + c, n + m, vb), 'expect {:,} {} {:,} {} {:,} = {}.'.format(m, TI, a + c, DV, n + m, tx(sig(t.ex, 4))), 'The SD for this count is {} people.'.format(tx(sig(t.sd, 4))), '= {} SDs.'.format(ztx(t.z)))
    want(wb, 'The observed count is {:,}, just as expected.'.format(c) if t.same else 'The observed count is {:,}. That is {} {}.'.format(c, tx(sig(d, 4)), 'fewer' if c < t.ex else 'more')); bad += [('small', t.small, wb)] if ('An expected count is below 5.' in wb) != t.small else []
    pw = 'For both directions, ' + ptx(t.p) + '. Include'
    want(wc, 'Put all {:,} names in a hat. Draw {:,} without replacement.'.format(n + m, a + c), pw, 'In one direction, count {:,} or {} in {}. Then {}.'.format(c, 'fewer' if c < t.ex else 'more', g2, ptx(t.p1)))
    for i, (s, l) in enumerate(zip((wa, wb, wc), ('under 80%', 'more than 2 SDs', 'under 0.05'))): want(s, 'Flag: {}. That does not prove discrimination.'.format(l) if t.fl[i] else 'No flag: not {}. That does not prove fairness.'.format(l))
    # the table of sizes
    k = math.gcd(math.gcd(a, n), math.gcd(c, m)); base = [v // k for v in (a, n, c, m)]; ml = sorted({q for q in STEPS if max(n, m) // k * q <= 50000} | {k}); i = max(0, min(ml.index(k) - 3, len(ml) - 7)); ml = ml[i:i + 7]
    cells = sz[sz.index('Fisher p') + 1:sz.index('Orange marks a flag. Blue marks the current group sizes.')]; exp = []; box = 0
    for q in ml:
        A = [v * q for v in base]; u = truth(*A); pv, pd = near(u.p, 4, Fr(1, 20)); exp += ['{:,} and {:,}'.format(A[1], A[3]), tx(near(u.r, 1, 80)[0]) + '%', ztx(u.z), '< 0.0001' if u.p < Fr(1, 10 ** 4) else '{:.{}f}'.format(float(pv), pd)]; box += sum(u.fl)
    tint = [q for q in r.screens[pages(r)[i0 + 7]][1] if q[0] == 'R' and q[3] - q[1] == 60 and q[4] - q[2] == 14]
    if cells != exp or len(tint) != box: bad.append(('table', cells, exp, len(tint), box))
    V = r.G['DY_VALS']; T = [float(z) for z in (a, n, c, m, t.r, t.z, t.p, t.p1, sum(t.fl))]
    if any(abs(x - y) > 1e-6 * max(1, abs(y)) for x, y in zip(V, T)) or V[9:] != [0, 0] or r.ret != 'DisparityLab. {} of 3 checks flag{} the gap. See DY_VALS'.format(sum(t.fl), 's' if sum(t.fl) == 1 else ''): bad.append(('kept', V, T, r.ret))
    return bad
grid = [(a, n, c, m) for n in (1, 2, 3, 7, 20) for m in (1, 4, 13, 20) for a in sorted({0, 1, n // 2, n - 1, n}) for c in sorted({0, 1, m // 2, m - 1, m}) if a <= n and c <= m and 0 < a + c < n + m]
b = [(q, z) for q in grid for z in [pages_of(*q)] if z]; C.ok('all %d small tables of a grid, with nobody and everybody picked: the first page, the three pages of reasons, the table of sizes, DY_VALS and the returned line, against exact whole-number counts' % len(grid), not b, b[:1] or '')
rng = random.Random(11); rnd = []
while len(rnd) < 260:
    n, m = (int(10 ** rng.uniform(0.3, 3.1)) for _ in range(2)); p0 = rng.choice((.02, .1, .35, .5, .8, .97)); a = sum(rng.random() < p0 for _ in range(n)); c = sum(rng.random() < min(1, p0 * rng.choice((.7, .8, .9, 1, 1.02))) for _ in range(m))
    if 0 < a + c < n + m: rnd.append((a, n, c, m))
b = [(q, z) for q in rnd for z in [pages_of(*q)] if z]; C.ok('%d random tables of up to 1,250 people in a group: the same' % len(rnd), not b, b[:1] or '')
odd = [(10805, 10835, 4167, 4222), (25000, 50000, 24500, 50000), (25000, 50000, 25000, 50000), (1, 50000, 0, 50000), (50000, 50000, 49999, 50000), (0, 50000, 50000, 50000), (1, 1, 0, 50000), (50000, 50000, 0, 1), (49999, 50000, 1, 1), (12345, 43210, 9876, 34567), (40000, 50000, 32000, 50000), (5, 10, 4, 10), (50, 100, 40, 100), (5000, 10000, 3999, 10000), (5000, 10000, 4001, 10000), (12499, 50000, 9999, 50000), (6, 49999, 0, 7), (30, 49999, 3, 41)]
b = [(q, z) for q in odd for z in [pages_of(*q)] if z]; C.ok('%d tables at the edges: 50,000 people, 1 person, exactly 80%%, one count beside it: the same' % len(odd), not b, b[:1] or '')
b = [(q, z) for q in odd + rnd[:60] + grid[::9] for z in [pages_of(*q, prec=True)] if z]; C.ok('  and with every result rounded to the 12 digits that the calculator keeps', not b, b[:1] or '')
# the line at 2 SDs and 0.05: tables that come near it
b = []; cnt = 0
for n in (8, 16, 18, 25, 32, 50, 72, 98, 100):
    for a in range(1, n):
        for c in range(0, a):
            t = truth(a, n, c, n)
            if abs(t.z - 2) < Fr(1, 100) or abs(t.p - Fr(1, 20)) < Fr(1, 2000):
                cnt += 1; L.fresh(1, 'dyInit'); g = L.p.G; g['DYXA'], g['DYNA'], g['DYXB'], g['DYNB'] = a, n, c, n; L.f('dyCalc')
                if [int(v) for v in g['DYFL']] != t.fl: b.append((a, n, c, n, float(t.z), float(t.p), g['DYFL'], t.fl))
C.ok('%d tables whose gap is within 0.01 of 2 SDs or whose p is within 0.0005 of 0.05: every flag is right' % cnt, not b and cnt > 40, b[:2] or cnt)
t = truth(9, 16, 4, 18); r = [q for n in (8, 18, 32, 50, 72) for a in range(1, n) for q in [(a, n, a - 1, n)]]
ex2 = [(a, n, c, m) for n in range(2, 60) for m in (n,) for a in range(1, n) for c in range(0, a) if (Fr(c) - Fr(a + c, 2)) ** 2 * (2 * n) ** 3 == 4 * n * n * (a + c) * (2 * n - a - c)]
b = [q for q in ex2 for z in [pages_of(*q)] if z or truth(*q).fl[1]]; C.ok('%d tables whose gap is exactly 2 SDs get no flag from Castaneda\'s SDs' % len(ex2), not b and ex2 != [], b[:1] or ex2[:3])

# the numbers of the courts
every_src = open(REPO + FILE, encoding='utf-8').read()
CS = {c[1]: c[5:9] for c in CASES}; t = truth(*CS['Waisome, 1991']); C.ok('Waisome: 87.23% and 2.68 SDs, as the court wrote', '%.2f' % float(t.r) == '87.23' and '%.2f' % float(t.z) == '2.68', (float(t.r), float(t.z)))
u = truth(455, 508, 52, 64); C.ok('  with two more Black candidates passing, the gap is under 2 SDs and p is over 0.05, as the court wrote', u.fl == [0, 0, 0], (float(u.z), float(u.p)))
r = L.run(E1 + CASE(4) + [K(2), K(2)] + END); s = one(txt(r, pages(r)[-1])); C.ok('  and Up twice shows that, with "Your numbers" where the case\'s name stood', 'No check flags this gap.' in s and 'Your numbers' in s and 'Group 2: 52 of 64 picked' in s and 'Black' not in s, s[:300])
t = truth(*CS['Connecticut v. Teal']); C.ok('Teal: 79.54%, 54.17% and about 68 percent, as the Court wrote', (round(100 * 206 / 259, 2), round(100 * 26 / 48, 2), round(float(t.r))) == (79.54, 54.17, 68) and t.fl == [1, 1, 1])
t = truth(*CS['Jones v. Boston, 2014']); C.ok('Jones: more than 7 SDs, 99%, and those who did not pass 4.7 times as large a part', t.z > 7 and round(float(t.r)) == 99 and '%.1f' % (55 / 4222 / (30 / 10835)) == '4.7', float(t.z))
JY = [(521, 15, 1491, 10), (537, 4, 1467, 3), (530, 3, 1404, 3), (532, 15, 1375, 4), (529, 6, 1260, 3), (522, 4, 1260, 4), (529, 3, 1289, 1), (522, 5, 1289, 2)]      # the court's table, 1999 to 2006: tested and positive
C.ok("Jones: the eight years of the court's table add up to the example, and the lab's gap is 7.55 SDs, which is not the court's 7.14", [sum(z) for z in zip(*JY)] == [4222, 55, 10835, 30] and CS['Jones v. Boston, 2014'] == (10835 - 30, 10835, 4222 - 55, 4222) and '%.2f' % float(t.z) == '7.55', float(t.z))
r = L.run(E1 + [S(3), P(5)] + [K(4)] * 2 + END); s = ' '.join(one(txt(r, i)) for i in pages(r)); C.ok("  its page gives both numbers, each with its owner, and says officers and cadets; the first page says 7.55", all(z in s for z in ('The court reported 7.14 SDs. Our two-group calculation gives 7.55.', "Boston police tested officers' and cadets' hair for drugs.", 'White group: 10,805 of 10,835 passed', 'Black group: 4,167 of 4,222 passed', 'Gap = 7.55 SDs.')) and '7.148' not in every_src and 'White officers' not in every_src, s[:900])
t = truth(*CS['Four people hired']); C.ok("the agencies' example: 66.7%, and one more woman gives the women the higher rate", '%.1f' % float(t.r) == '66.7' and t.fl == [1, 0, 0] and Fr(2, 10) > Fr(3, 20))
b = []
for i, c in enumerate(CASES, 1):
    r = L.run(E1 + CASE(i) + END); pg = pages(r); al = [one(txt(r, j)) for j in pg]; t = truth(*c[5:9]); vb = c[4]
    if not all(norm(q) in al[2] for _, q in c[9]) or not all(z in al[3] for z in (c[1], '{}: {:,} of {:,} {}'.format(c[2], c[5], c[6], vb), '{}: {:,} of {:,} {}'.format(c[3], c[7], c[8], vb), summ(t))) or r.err: b.append((i, al[2:4]))
C.ok('each of the %d examples shows its page of words, then its counts and the right flags' % len(CASES), not b, b[:1] or '')
r = L.run(E1 + CASE(5) + [K(42), K(4)] + END); s = one(txt(r, pages(r)[4])); C.ok('a test that people pass is worded so: "those who did not pass", "those who passed"', 'Now look at those who did not pass: 1.3% against 0.28%. The first percentage is 4.7 times the second. The rule looks only at those who passed.' in s, s[:500])
H_ = one([p for _, ps in HELP for _, p in ps]); C.ok('the numbers in Help and in the quiz are right: 70%, 0.96 and 3.03 SDs, 0.5231, 0.003 and 0.04', (ztx(truth(10, 20, 7, 20).z), ztx(truth(100, 200, 70, 200).z), ptx(truth(10, 20, 7, 20).p), '%.3f' % float(truth(100, 200, 70, 200).p), '%.2f' % float(truth(50, 100, 35, 100).p)) == ('0.96', '3.03', 'p = 0.5231', '0.003', '0.04') and '0.96 SDs' in H_ and '3.03 SDs' in H_)
E = 870 * .791; z = (339 - E) / math.sqrt(870 * .791 * .209); C.ok("Castaneda's numbers in Help: about 688 expected, 339 called, about 29 SDs", round(E) == 688 and round(-z) == 29, (E, z))

# ---- the arrow keys and the boxes ----
w = lambda r: tuple(int(r.G[z]) for z in ('DYXA', 'DYNA', 'DYXB', 'DYNB'))
def walk(k, n, s=()): return [w(L.run(E1 + list(s) + [K(k)] * j + END)) for j in range(n)]
C.ok('Up and Down pick one more or one fewer in group 2, and stop at everybody and at nobody', [q[2] for q in walk(2, 16)] == [min(20, 7 + j) for j in range(16)] and [q[2] for q in walk(12, 10)] == [max(0, 7 - j) for j in range(10)])
C.ok('Right and Left keep the rates and step the sizes 1, 2, 5, 10, ..., up to 50,000 people and down to the smallest', [q[1] for q in walk(8, 14)] == [20, 40, 100, 200, 400, 1000, 2000, 4000, 10000, 20000, 40000, 40000, 40000, 40000] and [q[1] for q in walk(7, 4, CT(50, 100, 35, 100))] == [100, 40, 20, 20] and all(2 * q[0] == q[1] and 20 * q[2] == 7 * q[3] for q in walk(8, 12)))
r = [L.run(E1 + e + END) for e in ([K(2)] * 14, [K(12)] * 8, CT(0, 20, 1, 20) + [K(12)], CT(20, 20, 19, 20) + [K(2)], [K(7)], [K(8)] * 12, CASE(3) + [K(8)])]
C.ok('  with a note at each end, and one when a real case is changed', all(find(q, z) != [] for q, z in zip(r, ('Everybody in group 2 is picked.', 'Nobody in group 2 is picked.', 'Choose at least one person and leave at least one out.', 'Choose at least one person and leave at least one out.', 'Smaller groups cannot keep both rates exactly.', 'Use at most 50,000 people per group.', 'The counts now differ from the example.'))))
C.ok('  the boxes with a minus and a plus do the same', [w(L.run(E1 + CT(50, 100, 35, 100) + [TAP(x, y)] + END)) for x, y in ((266, 51), (300, 51), (266, 71), (300, 71))] == [(50, 100, 34, 100), (50, 100, 36, 100), (20, 40, 14, 40), (100, 200, 70, 200)])
C.ok('  a tap anywhere else changes no number', all(w(L.run(E1 + [TAP(x, y)] + END)) == (10, 20, 7, 20) for x, y in ((10, 30), (200, 51), (300, 30), (100, 71), (160, 175), (160, 205))))
r = L.run(E1 + [TAP(160, 95), K(4), TAP(300, 122), K(4), TAP(20, 149), K(4), K(42), K(4), K(43), K(4), K(44), K(4)] + END); C.ok('a tap on a check, or the keys 1 to 3, opens the page that explains it', [txt(r, i)[0] for i in pages(r)[2::2]] == ['The Four-Fifths Rule', "Measuring the Gap in Standard Deviations", "Fisher's Exact Test"] * 2 and w(r) == (10, 20, 7, 20), [txt(r, i)[0] for i in pages(r)])
C.ok('on the page of sizes a tap on a row takes its size, and one under the rows takes none', [w(L.run(E1 + [S(1), TAP(160, 55 + 17 * j)] + OUT))[1] for j in range(7)] == [20, 40, 100, 200, 400, 1000, 2000] and w(L.run(E1 + [S(1), TAP(160, 180)] + OUT))[1] == 20)
r = L.run(E1 + CASE(4) + [S(1), TAP(160, 55)] + OUT); C.ok("  a tap on the present row of a case keeps the case's names", one(txt(r, pages(r)[-1])).count('Black candidates') == 1)
C.ok('  the arrow keys step the size there, too', [w(L.run(E1 + [S(1)] + [K(k)] * 2 + OUT))[1] for k in (8, 12, 7, 2)] == [100, 100, 20, 20])

# ---- point 1: the form ----
people, picked, both = ('1 to 50,000', 'whole number', 'Counts unchanged'), ('from 0 to the group total', 'whole number', 'Counts unchanged'), ('Select at least one person and leave at least one out', 'Counts unchanged')
refusals(L, 'Your counts', E1 + [S(2)], [10, 20, 7, 20], {0: ([-1, 21, 1e300, 2.5, .00001], picked), 1: ([0, -20, 50001, 1e300, 20.5, .5], people), 2: ([-1, 21, 1e300, 7.5], picked), 3: ([0, -1, 50001, 1e300, 19.5], people)}, '', w, END)
b = [q for q in ((0, 20, 0, 20), (20, 20, 20, 20), (0, 1, 0, 1), (50000, 50000, 1, 1)) for r in [L.run(E1 + CT(*q) + END)] if w(r) != (10, 20, 7, 20) or len(r.msgs) != 1 or not all(z in r.msgs[0] for z in both)]; C.ok('nobody picked at all, and everybody picked, are refused with a sentence', not b, b)
r = L.run(E1 + CASE(3) + [S(2), CANCEL] + END); q = L.run(E1 + CASE(3) + [S(2), F(206, 259, 26, 48)] + END); C.ok("Cancel in the form, or OK with nothing changed, keeps the case and its names", all(w(z) == (206, 259, 26, 48) and z.G['DYCS'] == 3 and not z.msgs for z in (r, q)))
r = L.run(E1 + CASE(3) + [S(2), F(206, 259, 27, 48)] + END); C.ok('  a changed count drops them', r.G['DYCS'] == 0 and r.G['DYTB'] == 'Group 2' and r.G['DYVB'] == 'picked')
r = L.run(E1 + [S(3), NOPICK] + END); C.ok('Cancel in the list of examples changes nothing', w(r) == (10, 20, 7, 20) and r.G['DYCS'] == 1 and not r.err)

# ---- the quiz ----
C.ok('the quiz has six quotes, two of each kind', sorted(g for g, _, _ in QUIZ) == [1, 1, 2, 2, 3, 3])
orders = set(); b = []
for sd in range(1, 25):
    right = sd % 7; L.p.ticks = sd; r0 = L.run(E1 + [S(4)] + OUT, seed=sd); od_ = [int(z) for z in r0.G['DYQO']]; orders.add(tuple(od_)); ev = []
    for i, n in enumerate(od_): g = QUIZ[n - 1][0]; ev += [S(g if i < right else g % 3 + 1)] + ([S(4)] if i < 5 else [])
    L.p.ticks = sd; r = L.run(E1 + [S(4)] + ev + OUT, seed=sd); t = [one(txt(r, i)) for i in pages(r)]; qs = [z for z in t if z.startswith('What Do the Numbers Show?')]
    if sorted(od_) != list(range(1, 7)) or r.err or r.left or 'quiz %d of 6 right' % min(right, 6) not in r.ret or r.G['DY_VALS'][9:] != [min(right, 6), 6] or 'You got %d of 6 right.' % min(right, 6) not in qs[-1]: b.append((sd, od_, r.err, r.ret, qs[-1][-200:]))
    for i, n in enumerate(od_):
        g, q, why = QUIZ[n - 1]; a = qs[2 * i + 1]; name = ('It is valid.', 'It goes too far.', 'It is a mix-up.')[g - 1]
        if norm(q) not in a or norm(why) not in a or ('Right. ' if i < right else 'Not quite. ') + name not in a: b.append((sd, n, a))
C.ok('24 quizzes in %d different orders, with 0 to 6 right answers: each quote, its answer, its reason, the count, DY_VALS and the returned line' % len(orders), not b and len(orders) > 15, b[:1] or '')
r = L.run(E1 + [S(4), S(1), S(1), S(2), K(50)] + OUT); C.ok('a quote takes one answer, and an empty key does nothing', r.G['DYQN'] == 1 and r.G['DYQI'] == 1)
r = L.run(E1 + [S(4), K(42), K(30), K(43), K(8), K(44), S(4)] + OUT); C.ok('the keys 1, 2 and 3 answer, and Enter and Right go on', r.G['DYQN'] == 3 and r.G['DYQI'] == 4 and not r.err)
r = L.run(E1 + [S(4), S(1), S(4), S(1), K(4), S(4)] + OUT); C.ok('leaving the quiz and coming back goes on where it was', r.G['DYQN'] == 2 and r.G['DYQI'] == 2)
o = set()
for tk in (1000, 1001, 5317, 98765): L.p.ticks = tk; o.add(tuple(L.run(E1 + END).G['DYQO']))
L.p.ticks = 0; C.ok('calculators whose RANDOM starts at the same place show the quotes in different orders, because the clock is mixed in', len(o) > 1, o)

# ---- the ways through ----
r = L.run(E1 + CASE(5) + [S(4), S(1), K(4)] + M(5) + END); C.ok('Start over brings back the first example and a new quiz, and says so', w(r) == (10, 20, 7, 20) and r.G['DYQN'] == 0 and r.G['DYCS'] == 1 and find(r, 'First example restored.') != [])
r = L.run(E1 + M(7)); C.ok('Quit ends the program', r.ended and not r.left and r.ret == 'DisparityLab. 1 of 3 checks flags the gap. See DY_VALS', r.ret)
seen = [ti in txt(r, pages(r)[2]) for i, ti in ((1, 'Same Rates, Different Sizes'), (4, 'What Do the Numbers Show?'), (6, 'DisparityLab help 1/%d: Start Here' % len(HELP))) for r in [L.run(E1 + M(i) + OUT)]]
C.ok('each line of the menu opens its page, form or list', all(seen) and w(L.run(E1 + M(2) + [F(3, 9, 4, 8)] + END)) == (3, 9, 4, 8) and w(L.run(E1 + M(3) + [P(3), K(4)] + END)) == (206, 259, 26, 48), seen)
C.ok('Help opens at the page that belongs to the screen', [txt(r_, pages(r_)[3])[0][:20] for r_ in (L.run(E1 + [S(n), S(5), K(4)] + OUT) for n in (1, 4))] == ['DisparityLab help 3/', 'DisparityLab help 4/'])

# ---- point 3: what is chosen and not measured is said ----
r = L.run(E1 + [S(5)] + [K(8)] * len(HELP) + END); H_ = [one(txt(r, i)) for i in pages(r)[2:-1]]; every = ' '.join(H_); print('      the help has %d pages, %d words' % (len(H_), len(every.split())))
C.ok('the help has %d pages, each with its words' % len(HELP), len(H_) == len(HELP) and all('help %d/%d: ' % (i + 1, len(HELP)) + ti in h and all(norm(p) in h for _, p in ps) for i, (h, (ti, ps)) in enumerate(zip(H_, HELP))), len(H_))
for z in ('We chose 2 as the cutoff for this lab. The Court did not set a single cutoff for every case.', 'We use 0.05 by convention.', 'On Dec. 8, 2026, the Equal Employment Opportunity Commission (EEOC) voted to rescind its selection standards, effective 30 days after publication in the Federal Register. Check the current status.', 'A flag does not prove discrimination.', 'A process can be unfair even if no check flags it.', 'It treats each entry as a different person.', 'The 1978 federal hiring guidelines included this rule of thumb', 'It cannot tell you the probability that the process was fair.', 'Smaller gaps could matter if statistically and practically significant.', "EpiStats graphs Fisher's test for totals up to 2,000."): C.ok('  Help says: ' + z, z in every)
r = L.run(E1 + END); t = one(txt(r, 0)); C.ok('the opening page asks the question, gives the first step, says what a flag is not, and carries the approved warning', all(z in t for z in ('Two hiring rates. What does the gap tell us?', 'Press the right arrow key to try larger groups at the same rates.', 'A flag does not prove discrimination.', 'A process can be unfair even without a flag.', 'Teaching aid only. Not validated for clinical, forensic, or legal use.')))
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
