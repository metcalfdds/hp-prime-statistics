"""test_BenfordLab.py: beta ver02 (from git) beside beta ver03, one check for each fault mended in round 105.  (Since round 107 the new file is beta ver04.)"""
from kit_games import *
import random
NEW = ROOT + 'programs/BenfordLab_beta_ver04.txt'; OLD = old('programs/BenfordLab_beta_ver02.txt')
# 1. Nigrini's words for sets that follow the law exactly
def rate(path, n, kind, reps=2000):
    p = fresh(path); p.ns['f_BJINIT'](); r = random.Random(5); lo, m = (1, 9) if kind == 1 else (10, 90); bad = 0
    pr = [math.log10(1 + 1 / (lo + i)) for i in range(m)]
    for _ in range(reps):
        c = [0] * m
        for q in r.choices(range(m), pr, k=n): c[q] += 1
        p.G['BJN'] = n; p.G['BJKIND'] = kind; p.G['BJMAD'] = sum(abs(a / n - b) for a, b in zip(c, pr)) / m
        bad += p.ns['f_BJWORDS']() == 'nonconformity'
    return bad / reps
for n, k, reps in ((23, 1, 2000), (201, 1, 2000), (1000, 1, 1000), (201, 3, 1000), (1000, 3, 500), (3000, 3, 200)):
    a, b = rate(OLD, n, k, reps), rate(NEW, n, k, reps)
    T.ok('sets of %d that follow the law (%s): how often the word is "nonconformity"' % (n, 'first digit' if k == 1 else 'first two digits'), '%.1f%%' % (100 * a), '%.1f%%' % (100 * b), b < 0.01)
ev = [K(30), S(6), P(2), S(3), K(4)]
a, b = run(OLD, ev), run(NEW, ev)
T.ok('$100 at 7%, 1st 2: the MAD line', has(a, 'MAD'), has(b, 'MAD'), 'too few values' in has(b, 'MAD')[0])
T.ok('the line returned', a.ret, b.ret, 'nonconformity' not in b.ret)
# the numbers are the same in both
def nums(path, k, setter, *arg):
    p = fresh(path); p.ns['f_BJINIT'](); p.ns['f_' + setter](*arg); p.G['BJKIND'] = k; p.ns['f_BJCOUNT'](); p.ns['f_BJVALS'](); return p.G['BJ_VALS']
same = all(nums(OLD, k, s) == nums(NEW, k, s) for k in (1, 2, 3) for s in ('BJNELSON', 'BJGROW'))
v = nums(NEW, 1, 'BJNELSON')
T.ok('N, chi-square, df, p and MAD of both sets and all three tests', 'as in R: 129.952, 0.16848 (Nelson, first digit)', '%.3f, %.5f; the same as before: %s' % (v[2], v[5], same), same and abs(v[2] - 129.952) < .001 and abs(v[5] - .16848) < 1e-5)
b = run(NEW, [K(30), S(6), P(3), F(2000, 1), K(4)])
T.ok('2,000 made-up amounts, first digit: the words are there', '', has(b, 'MAD'), 'nonconformity (Nigrini)' in has(b, 'MAD')[0])
# 2, 3. a message before the long work
def busy(path, ev):
    p = fresh(path); out = []; f = p.ns['f_BJBUSY']; p.ns['f_BJBUSY'] = lambda s: (out.append(s), f(s))[1]; p.run(ev, 'BENFORDLAB'); return out, p
ev = [K(30), S(6), P(2), S(6), P(3), F(200, 1), S(6), P(3), F(2000, 1), S(2), S(3), S(1), K(4)]
a, b = busy(OLD, ev)[0], busy(NEW, ev)[0]
T.ok('the boxes shown: 201 values, 200 and 2,000 made-up amounts, then 2nd, 1st 2, 1st with 2,000', a, b, len(b) == 6)
# 4. how often z passes 1.96 for one digit, worked out exactly
def zrate(n, q):
    s = 0
    for k in range(n + 1):
        d = abs(k / n - q); c = 1 / (2 * n); d = d - c if c < d else d
        if d / math.sqrt(q * (1 - q) / n) > 1.96: s += math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(q) + (n - k) * math.log1p(-q))
    return s
pr = [math.log10(1 + 1 / d) for d in range(1, 10)]; z23 = [zrate(23, q) for q in pr]; top = max(zrate(n, q) for n in range(10, 700, 3) for q in pr)
a, b = run(OLD, [K(30), S(5), K(4), K(4)]), run(NEW, [K(30), S(5), K(4), K(4)]); i = frames(b)[2]
T.ok('z above 1.96: exact rates for 23 values %.1f%% to %.1f%%; the largest for 10 to 700 values %.2f%%' % (100 * min(z23), 100 * max(z23), 100 * top), has(a, 'Orange', i), has(b, 'Orange', i), 'or less' in has(b, 'Orange', i)[0] and top <= .05)
# 5. the caution when a set is chosen
ev = [K(30), S(3), S(6), P(2), K(4)]
a, b = run(OLD, ev), run(NEW, ev)
T.ok('$100 at 7% chosen under 1st 2: the last line', shown(a)[-1], shown(b)[-1], 'below 5' in shown(b)[-1])
d = [-1, 0] + [1.5, 23, 31, 45, 120, 18, 1900, 77, 250, 36, 11]
a, b = run(OLD, [K(30), S(6), P(4), K(4)], H={'D1': d}), run(NEW, [K(30), S(6), P(4), K(4)], H={'D1': d})
T.ok('D1 with two values of 0 or below: the last line', shown(a)[-1], shown(b)[-1], 'left out' in shown(b)[-1] and 'rough guide' in shown(b)[-1])
# 6. the factor 10
ev = [K(30), S(4), TAP(311, 180), K(4), K(4)]
a, b = run(OLD, ev), run(NEW, ev); i = frames(b)[3]
T.ok('a tap on the 10 of the track', shown(a, i)[0], shown(b, i)[0], '10.00' in shown(b, i)[0])
x, y = [[t for t in shown(b, j) if 'with 8 df' in t] for j in frames(b)[2:4]]
T.ok('  chi-square at the factor 10 is the one at 1', '', '%s | %s' % (x, y), x == y)
T.ok('help 4/8', '"... the auditor Mark Nigrini ..."', 'a small set has a large MAD', any('small set has a large MAD' in t for t in shown(run(NEW, [K(30), S(6), P(7), K(30), K(30), K(30), K(4), K(4)]), 6)))
T.end()
