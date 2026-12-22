"""test_PrimeRaceLab.py -- the four-point standard (verify/standard/README.md) for PrimeRaceLab_Claude. Reference: primes in Python; p-values from R's pchisq formula by series."""
from kit_number import *
L = Lab('math-theory-claude/PrimeRaceLab_Claude.txt', 'PRIMERACELAB_CLAUDE'); GO = [K(30)]; END = [K(4), P(6)]; PR = primes(100000)
def psf(x, k):
    "upper tail of chi-square, by the series for the lower incomplete gamma function"
    a, z = k / 2, x / 2
    if z == 0: return 1.
    t = u = 1 / a; n = a
    while t > u * 1e-17: n += 1; t *= z / n; u += t
    return max(0., 1 - u * math.exp(-z + a * math.log(z) - math.lgamma(a)))
pt = lambda p: '< 0.001' if p < .001 else '= ' + fx(p, 3)
pc = lambda v: '0' if v == 0 else fx(v, 3) if v < .1 else fx(v, 2)
def lead(N, teams):
    "percent of the x from 2 to N on which each team is alone in front, and the tied part"
    c = [0] * len(teams); own = [0] * len(teams); last = 2; Q = [p for p in PR if p <= N] + [N + 1]; tie = 0
    pos = 2
    for p in Q:
        w = min(p, N + 1) - pos
        if w > 0:
            m = max(c); f = [i for i, v in enumerate(c) if v == m]
            if len(f) == 1: own[f[0]] += w
            else: tie += w
            pos = min(p, N + 1)
        for i, g in enumerate(teams):
            if p <= N and g(p): c[i] += 1
    return c, own, tie
T4 = [lambda p: p % 4 == 1, lambda p: p % 4 == 3]; T10 = [lambda p, d=d: p % 10 == d and p > 5 or p == 3 and d == 3 for d in (1, 3, 7, 9)]
for N in (100, 101, 1000, 26860, 26861, 26863, 30000, 99999, 100000):
    r = L.run(GO + [P(1), S(1), F(N), S(2), S(2), K(4), P(2), S(2), K(4), P(3), S(1), K(4), P(4), S(1)] + END, tmax=60); A = ' | '.join(' '.join(txt(r, i)) for i in pages(r))
    c, own, tie = lead(N, T4); den = [N, N - 1]; got = re.findall(r'Up to %s: ([\d,]+) primes on team 3, ([\d,]+) on team 1\. The 3s lead ([\d.]+)%% of the way, the 1s ([\d.]+)%%\.  Tied: ([\d.]+)%%' % fx(N, 0), A)
    good = not r.err and got and got[0][0] == fx(c[1], 0) and got[0][1] == fx(c[0], 0) and abs(float(got[0][2]) - 100 * own[1] / N) < .02 + 100 * 2 / N and abs(float(got[0][3]) - 100 * own[0] / N) < .02 and abs(sum(map(float, got[0][2:])) - 100) < .02
    good = good and ('The 1s first lead at 26,861.' if N >= 26861 else 'The 1s never lead here.') in A
    C.ok('The Race Mod 4 up to %s: both counts, the parts of the way (they add up to 100%%), the first lead of the 1s' % fx(N, 0), good, got[:1])
    d, own, tie = lead(N, T10); d = [sum(p % 10 == e for p in PR if p <= N) for e in (1, 3, 7, 9)]; g = re.findall(r'Alone in front, % of the way: 1: ([\d.]+)  3: ([\d.]+)  7: ([\d.]+)  9: ([\d.]+)', A); g2 = re.findall(r'more than a quarter\.  Tied: ([\d.]+)%', A)
    C.ok('The Race Mod 10 up to %s: the four counts, and the parts add up to 100%%' % fx(N, 0), 'Primes that end in 1: %s  3: %s  7: %s  9: %s' % tuple(fx(x, 0) for x in d) in A and g and abs(sum(map(float, g[0])) + float(g2[0]) - 100) < .03 and all(abs(float(a) - 100 * b / N) < .03 + 300 / N for a, b in zip(g[0], own)), g[:1])
    for obs, w in ((d, 'ending in 1, 3, 7, 9: '), (c, 'Odd primes up to %s: ' % fx(N, 0))):
        e = sum(obs) / len(obs); x = sum((o - e) ** 2 / e for o in obs); q = psf(x, len(obs) - 1)
        C.ok('Last-Digit Test up to %s, %d teams: chi-square %s, p %s, and the verdict' % (fx(N, 0), len(obs), fx(x, 3), pt(q)), w + fx(sum(obs), 0) in A and 'Chi-square = %s, df = %d, p %s' % (fx(x, 3), len(obs) - 1, pt(q)) in A and all(fx((o - e) ** 2 / e, 3) in A for o in obs) and q >= .05 and 'p is 0.05 or more: no evidence' in A)
    Q = [p for p in PR if p <= N and p not in (2, 5)]; z = {}
    for a, b in zip(Q, Q[1:]): z[a % 10, b % 10] = z.get((a % 10, b % 10), 0) + 1
    M = [z.get((a, b), 0) for a in (1, 3, 7, 9) for b in (1, 3, 7, 9)]; e = sum(M) / 16; x = sum((o - e) ** 2 / e for o in M); q = psf(x, 15); cells = last(L.run(GO + [P(4), S(2), F(N)] + END, tmax=60))
    C.ok('Neighbor Pairs up to %s: all 16 counts, the repeats, chi-square %s, p %s%s' % (fx(N, 0), fx(x, 1), pt(q), ', called rough' if e < 5 else ''), [t for t in cells if re.fullmatch(r'[\d,]+', t) and t not in '1379'][:0] == [] and all(fx(m, 0) in cells for m in M) and [int(v) for v in r.G['PR_PAIRS']] == M and 'Repeats: %s%% of pairs' % fx(100 * sum(M[0::5]) / sum(M), 1) in A and 'Chi-square = %s, df = 15, p %s' % (fx(x, 1), pt(q)) in A and ('(rough: under 5 a cell)' in A) == (e < 5))
for i, nm, k in ((1, 'The Race Mod 4', 1), (2, 'The Race Mod 10', 1), (3, 'Last-Digit Test', 2), (4, 'Neighbor Pairs', 2)): asks(L, nm, GO + [P(i), S(k)], 100, 100000, ['whole number from 100 to 100,000'], END)
r = L.run(GO + [P(1), S(1), F(100), S(3), S(3), S(3)] + END); C.ok('Zoom with N = 100: N is raised to 27,000, as the help says', r.G['PR_N'] == 27000 and has(r, 'Across: x from 26,800 to 26,950.') and not r.err)
H = lambda i: L.run(GO + [P(i), S(5), K(4)] + END)
C.ok('the reasons are in the help: the limit of N, Zoom, 0.05, what the pairs leave out', has(H(1), 'from 100 to 100,000: a list', 'Zoom raises it to 27,000') and has(H(3), 'evidence that they are not: the usual limit.') and has(H(4), '2 and 5 are left out: no other prime ends in 2 or 5.'))
r = L.run(GO + [P(5)] + [S(2)] * 9 + END); c, own, tie = lead(100000, T4); d, o10, t10 = lead(100000, T10); C.ok('the numbers quoted in About: 4,783 and 4,808, 99.93%, 0.154 and 0.985, 13.9%, almost 93%', has(r, '4,783', '4,808', '99.93%', '0.154', '0.985', '13.9%', 'almost 93%') and c == [4783, 4808] and fx(100 * own[1] / 100000, 2) == '99.93' and 92 < 100 * (o10[1] + o10[2]) / 100000 < 93.3, (own, o10))
layout(L); C.end()
