"""test_CoinLab.py -- the four-point standard (verify/standard/README.md) for CoinLab. References: runs and switches counted again from the lists; the probability of a run of 6 or more with exact fractions; the two clues of help page 3 from the joint distribution of the longest run and the switches; the rest counted again pair by pair."""
from fractions import Fraction as Q
from kit_number import *
L = Lab('programs/CoinLab_beta_ver08.txt', 'COINLAB'); D = S; E_ = K(4); DR = {}; ST = []
def tick(k): return lambda f, *a: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a)
for k in ('xqDraw', 'xqManyDraw', 'xqExact', 'xqNew'): L.wrap(k, tick(k))
def st_(f, *a): v = f(*a); ST.append((a, list(v))); return v
L.wrap('xqStat', st_)
def run(ev, end=(E_,), **k): DR.clear(); ST.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def I(r, *k): return [int(r.G[x]) for x in k]
def SET(i, seed): return [D(6), P(4), P(i), F(seed)]
def sw(v): return sum(a != b for a, b in zip(v, v[1:]))
def longest(v):
    b, p, i = 0, 0, 0
    while i < len(v):
        j = i
        while j < len(v) and v[j] == v[i]: j += 1
        if j - i > b: b, p = j - i, i + 1
        i = j
    return b, p
def rule(a, b): return 1 if a[0] > b[0] else 2 if b[0] > a[0] else 2 if b[1] < a[1] else 1
def P6(n, m=5):
    "probability of a run longer than m, by whole-number counting of the lists without one"
    c = [2] + [0] * (m - 1)
    for _ in range(n - 1): c = [sum(c)] + c[:-1]
    return 1 - Q(sum(c), 2 ** n)
def shr(k, n): return '%d of %d (%s%%)' % (k, n, fx(100 * k / n, 1))
def pct(p): return 'over 99.9%' if .999 < p < 1 else 'under 0.1%' if 0 < p < .001 else fx(100 * p, 1) + '%'
def pg(r, w): return next((txt(r, i) for i in reversed(pages(r)) if any(w in t for t in txt(r, i)[:2])), [])
print('1. A round: the lists, their runs, the pick and the rule')
def rnd(name, r, you, nr=1):
    if bad(r): return C.ok(name, False, bad(r))
    A, B = ([int(v) for v in r.G[k]] for k in ('XQA', 'XQB')); a, b = (longest(v) + (sw(v),) for v in (A, B)); q = []; T = last(r)
    if I(r, 'XQLA', 'XQPA', 'XQSA', 'XQLB', 'XQPB', 'XQSB') != list(a + b): q.append('runs')
    ru = rule((a[0], a[2]), (b[0], b[2])); real = int(r.G['XQREAL']); w = lambda k: 'right' if k == real else 'wrong'
    for t in ('%s was the real coin, and %s was made up.' % (('A', 'B') if real == 1 else ('B', 'A')), 'A: longest run %d (in red), %d switches.' % (a[0], a[2]), 'B: longest run %d (in red), %d switches.' % (b[0], b[2]),
              'You said %s: %s.  The rule said %s: %s.' % ('AB'[you - 1], w(you), 'AB'[ru - 1], w(ru)), 'In 200 flips a real coin switches sides about 100 times.', 'CoinLab: round %d' % nr): t in T or q.append(t)
    return C.ok(name, len(A) == len(B) == 200 and not q, (q, T) if q else '')
for s in range(1, 9): rnd('seed %d, %s real' % (s, 'AB'[s % 2]), run([D(1 + s % 2)], seed=s), 1 + s % 2)
rnd('a tap on list A picks it', run([TAP(100, 60)]), 1); rnd('a tap on list B picks it', run([TAP(100, 120)]), 2); rnd('an easy fake', run(SET(1, 3) + [D(2)]), 2); rnd('a perfect fake', run(SET(3, 4) + [D(1)]), 1)
ev = [x for i in range(12) for x in (D(1 + i % 2), D(1))]; r = run(ev[:-1], seed=11); rnd('twelve rounds in a row', r, 2, 12)
G = r.G; C.ok('  the record adds up', I(r, 'XQRD') == [12] and 0 <= G['XQYOU'] <= 12 and list(map(int, G['CN_VALS'])) == I(r, 'XQRD', 'XQYOU', 'XQRUL', 'XQR6', 'XQF6') and r.ret == 'CoinLab: 12 rounds; right: you %d, the rule %d; see CN_VALS' % tuple(I(r, 'XQYOU', 'XQRUL')), r.ret)
R = []; you = rul = r6 = f6 = rs = fs = 0
for i in range(6):
    r = run(ev[:2 * i + 1], seed=11); A, B = ([int(v) for v in r.G[k]] for k in ('XQA', 'XQB')); re_ = int(r.G['XQREAL']); a, b = ((longest(v)[0], sw(v)) for v in (A, B)); x, y = (a, b) if re_ == 1 else (b, a)
    you += 1 + i % 2 == re_; rul += rule(a, b) == re_; r6 += x[0] >= 6; f6 += y[0] >= 6; rs += x[1]; fs += y[1]
r = run(ev[:11] + [D(3), K(1)], seed=11); T = pg(r, 'your record'); C.ok('the record page after six rounds, counted again', not bad(r) and all(t in T for t in ['Rounds played: 6', shr(you, 6), shr(rul, 6), shr(r6, 6), shr(f6, 6), 'Switches, on average: real %s, made up %s.' % (fx(rs / 6, 1), fx(fs / 6, 1))]), T)
r = run([D(3)]); C.ok('no round decided yet: said in words', not bad(r) and 'No round has been decided yet' in r.msgs[0], r.msgs)
r = run([D(1), TAP(100, 60), D(2)]); C.ok('a decided round is not scored twice', I(r, 'XQRD') == [1], bad(r))
r = run([D(6), P(1)]); C.ok('Next before a pick: the lists are put away, not scored', I(r, 'XQRD') == [0] and 'Those lists were put away, not decided and not scored.' in last(r) and DR['xqNew'] == 2, last(r)[-2:])
print('2. Many lists')
def many(name, r, n, m, s, sd=.5):
    if bad(r): return C.ok(name, False, bad(r))
    T = pg(r, 'Many lists of'); v = ST[-2 * m:]; a = [x[1] for x in v[::2]]; b = [x[1] for x in v[1::2]]; q = []
    if [x[0][0] for x in v] != [n] * (2 * m) or {round(float(x[0][1]), 3) for x in v[1::2]} != {s}: q.append('setting')
    H = lambda u: [sum(min(14, x[0]) == k for x in u) for k in range(1, 15)]
    if [int(x) for x in r.G['XQMHR']] != H(a) or [int(x) for x in r.G['XQMHF']] != H(b): q.append('bars')
    for t in ('Many lists of %d flips' % n, 'Real lists, a run of 6 or more: %s; exact %s' % (shr(sum(x[0] >= 6 for x in a), m), pct(float(P6(n)))), 'Made-up lists, a run of 6 or more: ' + shr(sum(x[0] >= 6 for x in b), m), 'The real list had fewer switches: ' + shr(sum(x[1] < y[1] for x, y in zip(a, b)), m),
              'Switches, on average: real %s, made up %s.' % (fx(sum(x[1] for x in a) / m, 1), fx(sum(x[1] for x in b) / m, 1))): t in T or q.append(t)
    u = sum(rule(x, y) == 1 for x, y in zip(a, b) if x != y); e = sum(x == y for x, y in zip(a, b)); g = int(r.G['XQMRU'])
    if not u <= g <= u + e or 'The rule picked the real list: ' + shr(g, m) not in T: q.append(('rule', u, e, g))
    return C.ok(name, not q, (q, T) if q else '')
MN = [D(4), K(33)]; many('30 pairs of 200 at the start', run(MN + [E_]), 200, 30, .6)
for n, m, s in ((20, 20, 1), (20, 100, 2), (50, 40, 3), (400, 20, 2)): many('%d pairs of %d, setting %d' % (m, n, s), run(SET(s, 0) + MN + [D(2), F(n, m)] + [K(33)] * ((m + 9) // 10 // 3 + 1) + [E_], seed=n + m), n, m, round(.8 - s / 10, 1))
for n in (20, 50, 199, 200, 400): L.p.G = dict(L.p.G); C.ok('the exact probability for %d flips' % n, abs(1 - float(L.f('xqExact', n, 5)) - float(P6(n))) < 1e-10)
r = run(MN + [K(33), K(42), TAP(100, 100), D(3), D(4), E_, K(33), D(1), D(2)]); C.ok('on Many keys and taps without a job draw nothing, and the exact probability is worked out once', not bad(r) and DR['xqManyDraw'] == 1 and DR['xqExact'] == 1 and DR['xqDraw'] == 3, (bad(r), DR))
r = run([D(4), K(33), E_, E_], end=(E_,)); C.ok('Esc while the pairs are made: at least 20 are kept', I(r, 'XQMP')[0] >= 20, (bad(r), I(r, 'XQMP')))
print('3. A seed gives every student the same rounds')
AB = lambda r: (list(r.G['XQA']), list(r.G['XQB']), r.G['XQREAL'])
a = run(SET(2, 5) + [D(1), D(1)]); b = run(SET(2, 5) + [D(1)] + MN + [E_, K(33), D(1)], seed=77); c = run(SET(2, 5) + [D(1)] + MN + [D(1), K(33), E_, K(33), D(3), K(1), D(1)], seed=78)
C.ok('round 2 is the same with Many, twice Many or neither before it', not bad(a) and not bad(b) and not bad(c) and I(a, 'XQNO') == [2] and AB(a) == AB(b) == AB(c), (bad(a), bad(b), bad(c)))
C.ok('round 1 and round 2 are different lists', AB(run(SET(2, 5))) != AB(a)); C.ok('seed 5 again starts the same round 1', AB(run(SET(2, 5), seed=3)) == AB(run(SET(2, 5) + [D(1), D(1)] + SET(2, 5), seed=9)))
r = run(SET(2, 5) + MN + [E_]); x = list(r.G['XQMHR']); r = run(SET(2, 5) + MN + [D(1), K(33), E_]); C.ok('Again on Many makes other lists', x != list(r.G['XQMHR']), bad(r))
q = {str(AB(run(SET(2, s)))) for s in (1, 2, 9998, 9999)}; C.ok('seeds 1, 2, 9,998 and 9,999 are four different games', len(q) == 4)
r = run(SET(2, 5) + SET(2, 0), seed=1); L.p.H; z = run(SET(2, 7) + SET(2, 0), seed=1); C.ok('seed 0 after a seed is no longer seeded', r.G['XQSEED'] == 0 and AB(r) != AB(run(SET(2, 5))), bad(r))
s = open(REPO + 'programs/CoinLab_beta_ver08.txt', encoding='utf-8').read(); C.ok('  the clock starts the numbers', 'RANDSEED(1 + TICKS MOD 1000000)' in s)
print('4. Unusual entries')
def refuse(name, op, base, i, v, want, state):
    q = list(base); q[i] = v; r = run(op + [F(*q), ('form', [None] * len(q)), CANCEL]); C.ok('%s typed %s: refused, and the form comes back with it' % (name, v), not bad(r) and len(r.msgs) == 2 and all(want in m for m in r.msgs) and state(r), (bad(r), r.msgs))
for v in (-1, 10000, 2.5, 1e12): refuse('the seed', [D(6), P(4), P(1)], (0,), 0, v, 'The seed must be a whole number from 0 to 9,999', lambda r: r.G['XQS'] == .6 and r.G['XQSEED'] == 0)
MS = [D(4), K(33), D(2)]
def refm(name, i, v, want):
    q = [200, 30]; q[i] = v; r = run(MS + [F(*q), ('form', [None, None]), CANCEL, E_]); C.ok('%s typed %s: refused, and the form comes back with it' % (name, v), not bad(r) and len(r.msgs) == 2 and all(want in m for m in r.msgs) and I(r, 'XQMK', 'XQMR') == [200, 30] and DR['xqExact'] == 1, (bad(r), r.msgs))
for v in (19, 401, 0, -20, 50.5): refm('flips', 0, v, 'The flips in each list must be a whole number from 20 to 400')
for v in (19, 101, 0, 30.5): refm('pairs', 1, v, 'The pairs must be a whole number from 20 to 100')
r = run([D(6), P(4), P(0)]); C.ok('Esc in the menu of the fakes changes nothing', not bad(r) and r.G['XQS'] == .6); r = run([D(6), P(4), P(1), ('form', [[1, 2]])]); C.ok('a list is not taken by the number field', not r.err, r.err)
L.p.withstale = True; r = run(SET(1, 5)); C.ok('a key still down after the form does nothing', not bad(r) and I(r, 'XQRD') == [0], bad(r)); L.p.withstale = False
r = run([K(33), K(42), TAP(5, 25), K(33)]); C.ok('keys and taps without a job draw nothing', not bad(r) and DR['xqDraw'] == 1, DR); r = run([D(1), D(2), TAP(100, 60)]); C.ok('after the pick the key without a name draws nothing', DR['xqDraw'] == 2, DR)
print('5. What help says')
import numpy as np
def joint(n, s, M=60):
    A = np.zeros((M + 1, M + 1, n)); A[1, 1, 0] = 1
    for _ in range(n - 1):
        B = np.zeros_like(A); B[1, :, 1:] = s * A.sum(0)[:, :-1]
        for c in range(1, M): t = A[c] * (1 - s); B[c + 1, c + 1:] += t[c + 1:]; B[c + 1, c + 1] += t[1:c + 1].sum(0)
        A = B
    return A.sum(0)
R, X = joint(200, .5), joint(200, .6); C.ok('the joint distribution loses nothing', abs(R.sum() - 1) < 1e-9 and abs(X.sum() - 1) < 1e-9 and abs(R[6:].sum() - float(P6(200))) < 1e-9)
up = lambda v: v[::-1].cumsum()[::-1]; ru = sum(R[l].sum() * X[:l].sum() + (R[l][:-1] * up(X[l])[1:]).sum() + .5 * (R[l] * X[l]).sum() for l in range(1, 61)); fs = (R.sum(0)[:-1] * up(X.sum(0))[1:]).sum()
r = run([D(6), P(6)] + [K(8)] * 7); H = [txt(r, i) for i in pages(r) if any('CoinLab help' in t for t in txt(r, i))]; A = ' '.join(t for h in H for t in h)
C.ok('seven help pages, in order', not bad(r) and [h[0].split(':')[0] for h in H] == ['CoinLab help %d/7' % i for i in range(1, 8)], (bad(r), [h[0] for h in H]))
C.ok('help 3: 71 in 100 careful fakes have a run of 6 (%.4f)' % X[6:].sum(), round(100 * X[6:].sum()) == 71 and '71 in 100 such lists still have a run of 6' in A); C.ok('help 3: the rule is right in about 84 of 100 (%.4f)' % ru, round(100 * ru) == 84 and 'right in about 84 of 100 pairs' in A); C.ok('help 3: fewer switches in about 98 of 100 (%.4f)' % fs, round(100 * fs) == 98 and 'fewer switches in about 98 of 100' in A)
C.ok('help 2: 96.5%', fx(100 * float(P6(200)), 1) == '96.5' and 'more is 96.5%' in A); C.ok('help 4: 54.4% for 50 flips', fx(100 * float(P6(50)), 1) == '54.4' and 'more is only 54.4%' in A)
b = sum(Q(math.comb(199, k), 2 ** 199) for k in range(86, 114)); C.ok('help 2: 19 times in 20 from 86 to 113 switches (%.4f)' % float(b), .95 <= b < .96); C.ok('help 7: 3 or 4 in 100 real lists have no run of 6 (%.4f)' % float(1 - P6(200)), .03 < 1 - P6(200) < .04 and '3 or 4 in 100 real lists' in A)
for w in ('switches sides too often', 'not proof that a person made', 'only switches too often', 'not validated for forensic', 'beta ver08', 'Hill, T. P. (1999)'): C.ok('help says: ' + w, w in A)
r = run([D(5)]); C.ok('Help before a pick opens page 1', 'help 1/7' in ' '.join(txt(r, pages(r)[-2])), bad(r)); r = run([D(1), D(5)] + [K(7)] + [E_]); t = [txt(r, i)[0] for i in pages(r)]; C.ok('Help after a pick opens page 2, and left goes back to 1', [x[:16] for x in t if 'help' in x] == ['CoinLab help 2/7', 'CoinLab help 1/7'], t)
r = run(MN + [D(5), E_, E_]); t = [txt(r, i)[0] for i in pages(r)]; C.ok('Help on Many opens page 4', any('help 4/7' in x for x in t), t)
T = txt(L.run([K(1), E_]), 0); C.ok('the opening page: the version and the warning', 'beta ver08' in T and 'Teaching aid only. Not validated for clinical, forensic, or legal use.' in T, T)
layout(L); C.end()
