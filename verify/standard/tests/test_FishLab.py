"""test_FishLab.py -- the four-point standard (verify/standard/README.md) for FishLab. References: the exact probabilities of the tagged fish with whole numbers (fractions), the rule and every average worked out apart from the program."""
from fractions import Fraction as Q
from math import comb
from kit_number import *
L = Lab('programs/FishLab_beta_ver10.txt', 'FISHLAB'); D = S; E_ = K(4); DR = {}
for k in ('fjDraw', 'fjManyDraw', 'fjManyRun', 'fjNew'): L.wrap(k, lambda f, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a))
RUN = []; real = L.p.ns['f_FJCATCH']
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
SET = lambda i=2, m=40, c=40, s=0: [D(6), P(4), P(i), F(m, c, s)]
W8 = [K(33)] * 14       # looks that a long job may swallow
def hyp(N, M, C_): return {r: Q(comb(M, r) * comb(N - M, C_ - r), comb(N, C_)) for r in range(max(0, C_ - (N - M)), min(M, C_) + 1)}
rule = lambda M, C_, R: Q((M + 1) * (C_ + 1), R + 1) - 1
def pts(g, N): return max(0, 100 - int(100 * Q(abs(g - N), N) + Q(1, 2)))
rnd = lambda q: int(q + Q(1, 2))
def pg(r, w): return next((txt(r, i) for i in reversed(pages(r)) if any(w in t for t in txt(r, i)[:2])), [])
print('1. The rule and the exact probabilities')
q = []
for N, M, C_ in ((100, 40, 40), (500, 40, 40), (100, 50, 50), (2000, 10, 10), (2000, 50, 50), (120, 10, 50), (777, 33, 21)):
    L.fresh(init='fjInit'); L.p.G['FJM'] = M; L.p.G['FJC'] = C_; p = L.f('fjHyper', N); h = hyp(N, M, C_)
    if any(abs(float(p[r]) - float(h.get(r, 0))) > 1e-9 for r in range(min(M, C_) + 1)): q.append((N, M, C_))
    if any(abs(float(L.f('fjRule', M, C_, r)) - float(rule(M, C_, r))) > 1e-9 for r in range(min(M, C_) + 1)): q.append('rule')
C.ok('the probability of 0 to all tags in the second net, and the rule, against fractions, for 7 ponds', not q, q)
L.fresh(seed=9); n = [0] * 41
for _ in range(4000): v = [int(x) for x in real(200, 40, 40)]; n[sum(v)] += 1
h = hyp(200, 40, 40); m = sum(i * c for i, c in enumerate(n)) / 4000; C.ok('4,000 nets drawn from 200 fish: the average of 8 tags and its spread', abs(m - 8) < .15 and abs(sum((i - m) ** 2 * c for i, c in enumerate(n)) / 4000 - float(sum((r - 8) ** 2 * p for r, p in h.items()))) < .5, m)
ex = lambda N, M, C_: float(sum(p * rule(M, C_, r) for r, p in hyp(N, M, C_).items()))
C.ok('help 3 and 4: with nets of 40 and 40 the average is within 3% of the truth up to 500 fish, and far below it at 2,000', all(abs(ex(N, 40, 40) / N - 1) < .03 for N in range(100, 501, 25)) and ex(2000, 40, 40) < 1200, [round(ex(N, 40, 40), 1) for N in (100, 500, 2000)])
C.ok('help 4: nets of 10 and 10 never give a guess above 120', max(rule(10, 10, r) for r in range(11)) == 120)
h3 = lambda N: sum(p * Q(1600, r) for r, p in hyp(N, 40, 40).items() if r) / (1 - hyp(N, 40, 40).get(0, 0)); C.ok('help 3: in such ponds the rule lands closer on average than M x C / R, which runs high', all(h3(N) > N and abs(float(h3(N)) - N) > abs(ex(N, 40, 40) - N) for N in range(110, 501, 30)), [float(h3(N)) for N in (110, 500)])
print('2. A pond, from the first net to the guess')
q = []
for sd in range(1, 13):
    r = run(SET(2, 40, 40, sd) + [D(1), D(1), D(1), F(250)]); N, R = int(r.G['FJN']), sum(int(x) for x in r.G['FJNET']); e = rnd(rule(40, 40, R)); T = last(r)
    if bad(r): q.append(bad(r)); continue
    if (250 >= 80 - R) and ('The pond had %d fish.' % N not in T or 'You guessed 250: %d points.' % pts(250, N) not in T or 'The rule guessed %s: %d points.' % ('{:,}'.format(e), pts(e, N)) not in T or 'The rule: (40 + 1) \u00d7 (40 + 1) / (%d + 1), less 1.' % R not in T): q.append((sd, N, R, T))
    if 'Points after 1 pond: you %d, the rule %d.' % (pts(250, N), pts(e, N)) not in T or [float(x) for x in r.H.get('FL_VALS', r.G.get('FL_VALS'))] != [1, pts(250, N), pts(e, N), int(abs(250 - N) < abs(e - N)), int(R == 0)]: q.append((sd, 'record', T[-2:]))
    if not 100 <= N <= 500: q.append(N)
C.ok('12 ponds: the fish, the points of the guess and of the rule, the record and FL_VALS', not q, q)
r = run(SET(3, 10, 10, 4) + [D(1), D(1)]); R = int(r.G['FJR']); T = ' '.join(last(r)); C.ok('nets of 10 and 10: the tags are counted in words', ('None of the 10 fish in the second net has a tag.' in T) == (R == 0) and not bad(r), T[:200])
z = next(s for s in range(1, 60) if int(run(SET(3, 10, 10, s) + [D(1), D(1)]).G['FJR']) == 0); r = run(SET(3, 10, 10, z) + [D(1), D(1)]); C.ok('no tag at all: small nets can miss them, and nothing says that the pond is big (beta ver06; found by ChatGPT)', has(r, 'None of the 10 fish in the second net has a tag.', 'Small nets can miss the tagged fish, even in a small pond.') and not has(r, 'must be big') and not bad(r))
r = run(SET(2, 40, 40, 3) + [D(1), D(1), D(1), CANCEL]); C.ok('the guess, left with Esc: nothing is scored', not bad(r) and r.G['FJRD'] == 0 and r.G['FJST'] == 3)
def refuse(v, w):
    r = run(SET(2, 40, 40, 3) + [D(1), D(1), D(1), F(v), F(400)]); C.ok('a guess of %s is refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and r.G['FJG'] == 400, r.msgs)
for v in (0, -5, 250.5, 1e5, 1E99): refuse(v, 'whole number of fish, up to 99,999')
refuse(12, 'You have seen'); r = run(SET(2, 40, 40, 3) + [D(1), D(1), D(1), F(99999)]); C.ok('a guess of 99,999 is taken and earns 0', not bad(r) and has(r, 'You guessed 99,999: 0 points.'))
r = run([D(3)]); C.ok('Record before the first pond: a sentence', r.err is None and 'No pond has been finished yet' in r.msgs[0])
r = run(SET(2, 40, 40, 3) + [D(1), D(1), D(1), F(300), D(1), D(1), D(1), D(1), F(200), D(3), K(1)]); T = pg(r, 'your record'); v = [float(x) for x in r.G['FL_VALS']]; C.ok('the record of 2 ponds', not bad(r) and 'Ponds played: 2' in T and '%d, %s a pond' % (v[1], fx(v[1] / 2, 1)) in T and '%d, %s a pond' % (v[2], fx(v[2] / 2, 1)) in T and '%d of 2 (%s%%)' % (v[3], fx(50 * v[3], 1)) in T, T)
print('3. The seed')
def ponds(ev, s=5): r = run(SET(2, 40, 40, s) + ev); return None if bad(r) else (int(r.G['FJN']), [int(x) for x in r.G['FJNET']])
play = [D(1), D(1), D(1), F(300), D(1)]
a, b = ponds(play), ponds([D(4)] + W8 + [E_] + play); C.ok('the second pond of seed 5 is the same with and without a look at Many', a == b and a is not None, (a and a[0], b and b[0]))
C.ok('and with Again on Many', ponds([D(4)] + W8 + [D(1)] + W8 + [E_] + play) == a); C.ok('and when Next is chosen in the menu at once', ponds([D(6), P(1)]) == a); C.ok('the ponds of one seed differ', ponds([]) != a); C.ok('two seeds differ', ponds([], 6) != ponds([], 5))
r = run(SET(2, 40, 40, 5) + [D(4)] + W8); x = list(map(int, r.G['FJKH'])); r = run(SET(2, 40, 40, 5) + [D(4)] + W8 + [D(1)] + W8); y = list(map(int, r.G['FJKH'])); C.ok('Again on Many with a seed fills new ponds', x != y and sum(x) == sum(y) == 200, (x, y))
r1 = run(SET(2, 40, 40, 5) + SET(2, 40, 40, 0), seed=1); C.ok('seed 0 after a seed: the ponds are not those of the seed', (int(r1.G['FJN']), [int(x) for x in r1.G['FJNET']]) not in (ponds([]), a))
print('4. Many ponds')
q = []
for N, M, C_, k in ((200, 40, 40, 200), (2000, 40, 40, 60), (100, 50, 50, 60), (1000, 10, 10, 60), (500, 40, 40, 100)):
    r = run(SET(2, M, C_, 7) + [D(4)] + W8 + [D(2), F(N, k)] + W8); T = pg(r, 'Many ponds of'); h = hyp(N, M, C_); mean = ex(N, M, C_); w = float(sum(p for x, p in h.items() if abs(rule(M, C_, x) - N) <= Q(N, 5)))
    if bad(r): q.append(bad(r)); continue
    m = float(r.G['FJKS']) / k; W = int(r.G['FJKW'])
    if "The rule's average guess: %s; the exact average: %s." % (fx(m, 1), fx(mean, 1)) not in T: q.append((N, 'average', T))
    if 'The exact probability of a guess within 20%%: %s%%.' % fx(100 * w, 1) not in T or 'Within 20%% of %s: %d of %d (%s%%).' % ('{:,}'.format(N), W, k, fx(100 * W / k, 1)) not in T: q.append((N, '20%', w, T))
    small = 'These nets are small, so the average (magenta) is below red.' in T
    if small != (mean < .95 * N) or (not small) != ('Red: the true number.  Magenta: the average guess.' in T): q.append((N, 'line', mean))
    if sum(map(int, r.G['FJKH'])) != k: q.append('bars')
C.ok('five kinds of ponds: both averages, both proportions, the bars, and the last line', not q, q)
r = L.run([K(1), D(4), E_], esc=2, tmax=30); n = int(r.G['FJKD']); C.ok('Esc during Many', not r.err, (r.err, n))
for v, w in (((99, 200), 'from 100 to 2,000'), ((2001, 200), 'from 100 to 2,000'), ((150.5, 200), 'from 100 to 2,000'), ((200, 19), 'from 20 to 1,000'), ((200, 1001), 'from 20 to 1,000'), ((200, 1E99), 'from 20 to 1,000')):
    r = run([D(4)] + W8 + [D(2), F(*v), CANCEL]); C.ok('Many, %s and %s: refused in words, the form comes back, nothing changed' % v, r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and (r.G['FJKN'], r.G['FJKP']) == (300, 200), r.msgs or r.err)
print('5. The settings, the keys, help and the words')
for v, w in (((9, 40, 0), 'Net 1'), ((51, 40, 0), 'Net 1'), ((20.5, 40, 0), 'Net 1'), ((40, 9, 0), 'Net 2'), ((40, 1E99, 0), 'Net 2'), ((40, 40, -1), 'seed'), ((40, 40, 10000), 'seed'), ((40, 40, .5), 'seed')):
    r = run([D(6), P(4), P(2), F(*v), F(30, 20, 9)]); C.ok('Settings %s, %s, %s: refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and (r.G['FJM'], r.G['FJC'], r.G['FJSEED']) == (30, 20, 9), r.msgs or r.err)
r = run([D(6), P(4), P(1), F([1, 2], 40, 0)]); C.ok('a list is not taken by a number field', r.msgs[:1] == ['(field refused a list)'])
q = [m for i, m in ((1, 250), (2, 500), (3, 1000)) for s in (1, 2, 3, 4, 5, 6) if not 100 <= int(run(SET(i, 10, 10, s)).G['FJN']) <= m]; C.ok('the largest pond is kept: 250, 500, 1,000', not q, q)
r = run([K(33), K(47), D(2)]); C.ok('keys and a soft key without a job draw nothing', not bad(r) and DR['fjDraw'] == 1, DR)
for ev, p in (([], 1), ([D(1), D(1)], 2)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/6' % p))
r = run([D(4)] + W8 + [D(5), E_]); C.ok('Help on Many opens at page 4', not bad(r) and has(r, 'help 4/6') and DR['fjManyRun'] == 1)
r = run([D(5), K(8), K(8), K(8), K(8), K(8), K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/6', ' '.join(txt(r, i)[0] for i in pages(r))) == list('1234565'))
r = run(SET(3, 25, 35, 1) + [D(5), E_]); C.ok('help page 1 gives the nets and the pond that are set', has(r, 'from 100 to 1,000 of them', 'Net 1 catches 25 fish.  Each one gets a tag, and all 25', 'Net 2 catches 35 fish again.'), pg(r, 'help 1/6'))
r = run([D(5), K(8), K(8), K(8), K(8), K(8), E_]); C.ok('the words of the limits are on the screen', has(r, 'in ponds of up to 500 fish', 'Not validated for research or legal', 'nets of 10 and 10 never give a guess above 120.') and has(run([]), 'Teaching aid only. Not validated for clinical, forensic, or legal use.'))
r = run([D(6), P(7)], end=()); C.ok('Quit gives the words of the end', r.ended and r.ret == 'FishLab: 0 ponds; points: you 0, the rule 0; see FL_VALS', r.ret); C.ok('no word "chance" on the screen', not re.search(r'"[^"\n]*\bchances?\b', re.sub(r'(?m)//.*$', '', open(REPO + 'programs/FishLab_beta_ver10.txt', encoding='utf-8').read())))
layout(L); C.end()
