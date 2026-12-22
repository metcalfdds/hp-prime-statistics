"""test_EuclidLab.py -- the four-point standard (verify/standard/README.md) for EuclidLab_Claude. Reference: whole-number and exact arithmetic in Python."""
from kit_number import *
from statistics import NormalDist, mean, stdev
L = Lab('math-theory-claude/EuclidLab_Claude.txt', 'EUCLIDLAB_CLAUDE', quiet=('ELDraw', 'ELCount')); GO = [K(30)]; END = [K(4), P(6)]; Q0 = 6 / math.pi ** 2
def euc(a, b):
    r = []
    while b: r.append((a, a // b, b, a % b)); a, b = b, a % b
    return r
FIB = [1, 1]
while FIB[-1] + FIB[-2] < 10 ** 12: FIB.append(FIB[-1] + FIB[-2])
num = lambda t: int(t.replace(',', '').replace('\u2212', '-'))
rng = random.Random(7); PAIRS = [(1071, 462), (462, 1071), (89, 55), (1000000, 1), (1, 1), (1, 7), (7, 7), (12, 18), (999999999999, 999999999999), (999999999999, 1), (999999999999, 999999999998), (999999999989, 2), (FIB[58], FIB[57]), (FIB[56], FIB[55]), (999999999999, 370370370370), (10 ** 11, 3), (2, 1), (999999999999, 142857142857)] + [(rng.randint(1, 10 ** rng.randint(1, 12) - 1), rng.randint(1, 10 ** rng.randint(1, 12) - 1)) for _ in range(60)]
bad = []
for a, b in PAIRS:
    A, B = max(a, b), min(a, b); st = euc(A, B); n = len(st); g = math.gcd(a, b); pg = (n - 1) // 11 + 1
    r = L.run(GO + [P(1), F(a, b)] + [S(1)] * (pg - 1) + [S(2), S(3)] + END); T = [' | '.join(txt(r, i)) for i in pages(r)][1:]; e = []
    got = [tuple(num(x) for x in m) for t in T[:pg] for m in re.findall(r'\d+\. ([\d,]+) = ([\d,]+) x ([\d,]+) \+ ([\d,]+)', t)]
    if r.err or got != st: e.append(('steps', r.err, got[:3]))
    if not any('gcd(%s) = %s in %d step%s' % (w, fx(g, 0), n, '' if n == 1 else 's') in T[0] for w in (fx(A, 0) + ', ' + fx(B, 0), 'a, b')): e.append('head')
    if ('(Swapped' in T[0]) != (a < b): e.append('swap')
    f = T[-1]; l = A * B // g; x, y = [num(v) for v in re.search(r'x = (\S+), y = (\S+), so', f).groups()]
    if 'Least common multiple: ' + (fx(l, 0) if l < 10 ** 12 else 'more than 12 digits') not in f or 'a/b = %s/%s' % (fx(A // g, 0), fx(B // g, 0)) not in f or A * x + B * y != g: e.append(('facts', x, y))
    if '5 x (digits of b) = 5 x %d = %d steps' % (len(str(B)), 5 * len(str(B))) not in f: e.append('Lame')
    if n == 1 and 'needing 1 step: 1 and 1' not in f or n > 1 and 'needing %d steps (Fibonacci numbers): | %s and %s' % (n, fx(FIB[n + 1], 0), fx(FIB[n], 0)) not in f: e.append('smallest')
    if ('Coprime: yes' in f) != (g == 1) or r.G['EL_GCD'] != g or r.G['EL_STEPS'] != n: e.append('coprime')
    if e: bad.append((a, b, e))
C.ok('Step Through Euclid, %d pairs of 1 to 12 digits: every step, gcd, lcm, a/b, Bezout, Lame\'s bound, the smallest pair' % len(PAIRS), not bad, bad[:3])
r = L.run(GO + [P(1), F(10 ** 12 - 1, 370370370370), S(3), S(5), K(4)] + END); C.ok('Help and back keep the Facts page', not r.err and any('Greatest common' in z for z in last(r)))
r = L.run(GO + [P(1), F(FIB[58], FIB[57]), K(7), K(8), K(8), K(8), K(8), K(8), K(8), K(7)] + END); C.ok('57 steps: Right goes round the 6 pages, Left stops at page 1', not r.err and any('Page 1 of 6' in z for z in last(r)))
r = L.run(GO + [P(1), F(100, 8), S(4), CANCEL] + END); C.ok('New and Cancel: the old pair is still there', not r.err and not r.left and 'gcd(100, 8) = 4 in 2 steps' in last(r))
for fld in (0, 1):
    for v in (0, -5, .5, 12.5, 1e12, 1E99):
        q = [20, 8]; q[fld] = v; r = L.run(GO + [P(1), F(20, 8), S(4), F(*q), CANCEL] + END); C.ok('number %d typed %s: refused in words, asked again, the old pair stays' % (fld + 1, v), not r.err and not r.left and len(r.msgs) == 1 and '1 to 999,999,999,999' in r.msgs[0] and 'gcd(20, 8) = 4 in 2 steps' in last(r), r.err or '')
    q = [20, 8]; q[fld] = [1, 2]; r = L.run(GO + [P(1), F(*q)] + END); C.ok('number %d: a list is not taken' % (fld + 1), not r.err and r.msgs == ['(field refused a list)'], r.msgs)
# the smallest pair that needs k steps, by trying every pair up to 400
first = {}
for a in range(1, 400):
    for b in range(1, a + 1): first.setdefault(len(euc(a, b)), (a, b))
r = L.run(GO + [P(2)] + [S(4)] * 6 + [S(3), K(7), S(2), S(1)] + END); rows = {}
for i in pages(r)[1:7]:
    t = txt(r, i); w = t[t.index('5 x d') + 1:-1]
    for j in range(0, len(w), 5): rows[num(w[j])] = [num(x) for x in w[j + 1:j + 5]]
C.ok('Worst Case: 57 rows; the first %d are the smallest pairs by trying them all; all need k steps, and no two Fibonacci numbers of 12 digits are left out' % (len(first) - 1), not r.err and len(rows) == 57 and all(tuple(rows[k][:2]) == first[k] for k in range(1, len(first))) and all(len(euc(*v[:2])) == k and v[2] == len(str(v[1])) and v[3] == 5 * v[2] and k <= v[3] for k, v in rows.items()) and rows[57][0] == FIB[-1], (r.err, len(rows)))
C.ok('  and Back stops at page 1, Next at page 6', any('Page 4 of 6' in z for z in last(r)))
# random pairs: the same numbers again from the runner's own generator are not known, so the page is checked against itself and the lists it leaves
for n, M, seed in ((30, 10, 1), (30, 1000000, 2), (200, 999, 3), (1000, 1000000, 4), (5000, 1000000000, 5), (500, 1000, 6)):
    r = L.run(GO + [P(3), F(n, M), S(2), S(3), S(4), S(2), S(3)] + END, seed=seed, tmax=60); A = [' | '.join(txt(r, i)) for i in pages(r)]; bad = []
    for k in (n, 2 * n):
        t = [x for x in A if x.count('%s pairs, each number from 1 to %s' % (fx(k, 0), fx(M, 0)))]; te = next(x for x in t if 'p-hat' in x); h = next(x for x in t if 'Mean' in x)
        c = num(re.search(r'p-hat = ([\d,]+) /', te)[1]); p = c / k; se = math.sqrt(p * (1 - p) / k); z = (p - Q0) / math.sqrt(Q0 * (1 - Q0) / k); pv = 2 * NormalDist().cdf(-abs(z)); ps = 'p-value < 0.0001' if pv < 1e-4 else 'p-value > 0.9999' if pv > .9999 else 'p-value = ' + fx(pv, 6 if round(pv, 4) == .05 else 4)
        w = ['p-hat = %s / %s = %s' % (fx(c, 0), fx(k, 0), fx(p, 5)), '95%% interval for p: %s to %s' % (fx(p - 1.96 * se, 5), fx(min(1, p + 1.96 * se), 5)), 'p-hat) = ' + fx(math.sqrt(6 / p), 3), 'interval for pi: %s to %s ' % (fx(math.sqrt(6 / min(1, p + 1.96 * se)), 3), fx(math.sqrt(6 / (p - 1.96 * se)), 3)), 'z = %s   %s' % (fx(z, 2), ps), 'reject H0.' if pv < .05 else 'do not reject H0.', 'With numbers this small' if M < 1000 else '1/SQRT(n)']
        bad += [x for x in w if x not in mi(te)]
        if abs(math.sqrt(6 / float(fx(p, 5))) - math.sqrt(6 / p)) > .0005: bad.append('pi from the shown p-hat')
    sc = r.G['EL_STEPCOUNTS']; v = [i + 1 for i, x in enumerate(sc) for _ in range(int(x))]
    if len(v) != 2 * n or 'Mean %s steps, SD %s, longest %d' % (fx(mean(v), 2), fx(stdev(v), 2), max(v)) not in h or max(v) > 5 * len(str(M)): bad.append('steps')
    C.ok('Random Pairs, %s and then %s of 1 to %s: p-hat, both intervals, z, p-value, verdict, mean and SD of the steps' % (fx(n, 0), fx(2 * n, 0), fx(M, 0)), not r.err and not bad, bad[:3] or r.err or '')
r = L.run(GO + [P(3), F(5000, 1000), S(4), S(4), S(1), S(2)] + END, tmax=60); C.ok('10,000 pairs is the most: a third 5,000 is refused, and the page stays', not r.err and len(r.msgs) == 1 and '10,000 pairs is the most' in r.msgs[0] and any(z.startswith('10,000 pairs') for z in last(r)))
r = L.run(GO + [P(3), F(5000, 1000)] + END, esc=3, tmax=60); C.ok('Esc stops the drawing after 150 pairs, and the page counts those', not r.err and any(z.startswith('150 pairs') for z in last(r)), [z for z in last(r) if 'pairs,' in z])
for v, f in ((29, 0), (5001, 0), (0, 0), (-5, 0), (100.5, 0), (9, 1), (1e9 + 1, 1), (10.5, 1), (-3, 1)):
    q = [100, 100]; q[f] = v; r = L.run(GO + [P(3), F(*q), CANCEL, P(6)]); C.ok('Random Pairs, field %d typed %s: refused in words and asked again' % (f + 1, fx(v, 1)), not r.err and not r.left and len(r.msgs) == 1 and '30 to 5,000' in r.msgs[0] and '10 to 1,000,000,000' in r.msgs[0], r.err or '')
C.ok('30 pairs is enough: at least 10 of each kind are expected', 30 * (1 - Q0) >= 10)
C.ok('about 1.94 steps for each extra digit (12 ln 2 / pi^2 x ln 10)', abs(12 * math.log(2) / math.pi ** 2 * math.log(10) - 1.94) < .005)
for N in (2, 3, 10, 30, 59, 60, 61, 89, 90, 91, 100, 179, 180):
    n = sum(math.gcd(i, j) == 1 for i in range(1, N + 1) for j in range(1, N + 1)); r = L.run(GO + [P(4), F(N), S(5), K(4)] + END, tmax=60); t = last(r); p = n / N / N
    C.ok('Every Pair up to %d: %s of %s coprime, proportion %s, pi %s; still there after Help' % (N, fx(n, 0), fx(N * N, 0), fx(p, 4), fx(math.sqrt(6 / p), 4)), not r.err and 'Coprime: ' + fx(n, 0) in t and 'Pairs: ' + fx(N * N, 0) in t and 'Proportion: ' + fx(p, 4) in t and 'Coprime) = ' + fx(math.sqrt(6 / p), 4) in t, r.err or '')
r = L.run(GO + [P(4), F(100), S(1), CANCEL] + END); C.ok('New and Cancel keep the grid', not r.err and 'N = 100' in last(r))
r = L.run(GO + [P(4), F(100), P(6)], esc=5); C.ok('Esc stops the grid and goes back to the menu', not r.err and not r.left, r.err or '')
asks(L, 'Every Pair', GO + [P(4)], 2, 180, ['whole number N from 2 to 180'], [P(6)], taken=END)
H = lambda i, *f: L.run(GO + [P(i)] + list(f) + [S(5), K(4)] + END)
C.ok('the reasons are in the help: 12 digits, 57 steps, 10,000 and 30 pairs, N up to 180', has(H(1, F(12, 8)), 'most that the calculator holds exactly.') and has(H(2), '57 steps is the most') and has(H(3, F(30, 10)), 'At least 30 pairs, or the test and the interval would be') and has(H(4, F(5)), 'up to 180, the most dots that fit.'))
r = L.run(GO + [P(5)] + [S(2)] * 6 + [S(1)] + [S(6), P(6)]); A = ' '.join(' '.join(txt(r, i)) for i in pages(r)); C.ok('About: the last quotient of a Fibonacci pair, a million squares, and 6,087 of 10,000', not r.err and '9 steps, and 8 quotients of 1.' in A and 'a million squares' in A and '6,087 of 10,000' in A and 'every quotient' not in A and [q for _, q, _, _ in euc(89, 55)] == [1] * 8 + [2])
layout(L); C.end()
