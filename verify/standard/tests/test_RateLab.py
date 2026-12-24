"""test_RateLab.py -- the four-point standard (verify/standard/README.md) for RateLab. References: the slider's numbers from a table worked out here with decimals; the 40 towns counted again; what help says of small towns by a simulation in NumPy."""
import numpy as np
from decimal import Decimal, ROUND_HALF_UP
from kit_number import *
L = Lab('programs/RateLab_beta_ver05.txt', 'RATELAB'); D = S; PICK = P; E_ = K(4); DR = [0]
for k in ('qjDraw', 'qjChDraw'): L.wrap(k, lambda f, *a: DR.__setitem__(0, DR[0] + 1) or f(*a))
def run(ev, end=(E_, E_), **k): DR[0] = 0; return L.run([K(1)] + ev + list(end), tmax=40, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or [e for e in r.left if e != E_] or r.msgs else None     # one of the two last Esc is for the towns
RND = lambda x, n=0: float(Decimal(repr(x)).quantize(Decimal(1).scaleb(-n), ROUND_HALF_UP)); cm = lambda v, n=0: '{:,.{}f}'.format(RND(v, n), n)
def nice(x): e = math.floor(math.log10(x)) - 1; return RND(x / 10 ** e) * 10 ** e
POP = [round(nice(10 ** ((60 + k) / 20))) for k in range(61)]; CNT = [int(RND(nice(10 ** ((14 + k) / 20)))) for k in range(61)]; NM = ('Alder', 'Birch', 'Cedar', 'Elm', 'Maple')
print('1. The five cities')
q = [k for k in range(61) if int(L.f('qjPop', k)) != POP[k] or int(L.f('qjCnt', k)) != CNT[k]]; C.ok('the 61 places of both sliders: people from 1,000 to 1,000,000, burglaries from 5 to 5,000', not q and POP[0] == 1000 and POP[60] == 1000000 and CNT[0] == 5 and CNT[60] == 5000, q)
def page(P, Q, sel): L.p.G.update(QJK=list(P), QJC=list(Q), QJSEL=sel, QJNOTE=''); return [mi(x) for x in L.draw('qjDraw')]
def want(P, Q, sel):
    c = [CNT[k] for k in Q]; p = [POP[k] for k in P]; rt = [int(RND(a / b * 100000)) for a, b in zip(c, p)]; b, h = c.index(max(c)), rt.index(max(rt)); tie = lambda v: ' (a tie)' if v.count(max(v)) > 1 else ''; w = p[sel - 1] / c[sel - 1]
    return ['Most burglaries: %s, %s%s.' % (NM[b], cm(c[b]), tie(c)), 'Highest rate: %s, %s for each 100,000 people%s.' % (NM[h], cm(rt[h]), tie(rt)), '%s: 1 burglary for every %s people in a year.' % (NM[sel - 1], cm(w, 1 if w < 9.95 else 0)) if w >= 1.05 else NM[sel - 1] + ': about as many burglaries as people, or more.', 'People: ' + cm(p[sel - 1]), 'Burglaries: ' + cm(c[sel - 1])] + [cm(x) for x in c + rt]
L.fresh(init='qjInit'); g = random.Random(4); q = []; n = 0; ties = 0
for i in range(300):
    P, Q = ([g.randrange(61) for _ in range(5)] for _ in 'ab'); s = g.randrange(1, 6)
    if i % 3 == 0: a, b = g.sample(range(5), 2); Q[a] = Q[b] = max(Q); P[a] = P[b]
    T = page(P, Q, s); w = want(P, Q, s); n += 1; ties += any('tie' in x for x in w); q += [(P, Q, s, x, T) for x in w if x not in T]
C.ok('%d pages at random, %d with a tie: every count, rate and sentence' % (n, ties), not q and ties > 80, q[:1])
T = page((58, 48, 40, 30, 18), (58, 50, 44, 36, 28), 2); C.ok('the start: 506, 640, 790, 1,000 and 1,646', all(x in T for x in ('506', '640', '790', '1,000', '1,646', 'Birch: 1 burglary for every 156 people in a year.')), T); T = page((58, 48, 40, 30, 0), (58, 50, 44, 36, 43), 5); C.ok('1,000 people and 710 burglaries: 1 for every 1.4', 'Maple: 1 burglary for every 1.4 people in a year.' in T, T)
C.ok('help 1: 1 burglary for every 198 people; Maple about three times Alder', round(100000 / 506) == 198 and 2.9 < 1646 / 506 < 3.4)
r = run([TAP(100, 70), TAP(297, 151)]); C.ok('Birch at 4,000 burglaries: a tie, on the page and in the words of the end', not bad(r) and has(r, 'Most burglaries: Alder, 4,000 (a tie).') and 'Alder (a tie), highest rate in Maple' in r.ret, r.ret)
print('2. The 40 towns')
q = []
for s in range(1, 41):
    p = L.fresh(seed=s, init='qjInit'); G = p.G; P, Q, R = ([int(x) for x in G[k]] for k in ('QJTP', 'QJTC', 'QJTR')); rt = [int(RND(a / b * 100000)) for a, b in zip(Q, P)]; sm = [i for i in range(40) if P[i] < 30000]; out = lambda I: sum(not 400 <= rt[i] <= 600 for i in I); lg = [i for i in range(40) if i not in sm]
    T = L.draw('qjChDraw'); h, l = rt.index(max(rt)), rt.index(min(rt)); w = ['Highest rate: %s, in a town of %s people.' % (cm(rt[h]), cm(P[h])), 'Lowest rate: %s, in a town of %s people.' % (cm(rt[l]), cm(P[l])), 'Outside 400 to 600: %d of %d small towns, %d of %d large towns.' % (out(sm), len(sm), out(lg), len(lg))]
    if R != rt or not all(1000 <= x <= 1000000 and nice(x) == x for x in P): q.append((s, 'towns'))
    q += [(s, x, T) for x in w if x not in T]
C.ok('40 sets of 40 towns: the rates, the highest, the lowest, the small and the large ones', not q, q[:2])
L.fresh(seed=9, init='qjInit'); q = []
for m in (5, 30, 60, 2500): x = [float(L.f('qjPois', m)) for _ in range(4000)]; q.append((m, abs(np.mean(x) - m) < 4 * (m / 4000) ** .5 and abs(np.var(x) / m - 1) < .12))
C.ok('the counts of a town: mean and variance both people / 200', all(b for _, b in q), q)
g = np.random.default_rng(1); P = 10 ** (3 + 3 * g.random((20000, 40))); X = g.poisson(P / 200) / P * 1e5; sm = P < 30000; hi = np.take_along_axis(sm, X.argmax(1)[:, None], 1).mean(); lo = np.take_along_axis(sm, X.argmin(1)[:, None], 1).mean(); inn = (abs(X - 500) < 2 * (5e7 / P) ** .5).mean(); C.ok('help 3: the highest and the lowest are nearly always small towns, and the curves hold most towns', hi > .98 and lo > .98 and .93 < inn < .97, (hi, lo, inn))
print('3. The seed, the keys and the finger')
SD = lambda s: [D(6), PICK(4), F(s)]
tw = lambda ev: [int(x) for x in run(ev).G['QJTC']]; C.ok('a seed gives the same towns, and the same next ones', tw(SD(7)) == tw(SD(7)) and tw(SD(7) + [D(1)]) == tw(SD(7) + [D(5), E_, D(1)]) and tw(SD(7)) != tw(SD(8))); C.ok('seed 0 after a seed: other towns', tw(SD(7) + SD(0)) != tw(SD(7) + [D(1)]))
for v in (-1, 10000, 2.5, 1E99): r = run(SD(v) + [F(9)]); C.ok('a seed of %s is refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and 'from 0 to 9,999' in r.msgs[0] and r.G['QJSEED'] == 9, r.msgs or r.err)
r = run([D(6), PICK(4), CANCEL]); C.ok('the form, left with Esc: nothing changed', not bad(r) and r.G['QJPG'] == 1); C.ok('a list is not taken by the number field', run(SD([1])).msgs[:1] == ['(field refused a list)'])
q = [i for i in range(1, 6) if run([TAP(100, 46 + 16 * (i - 1) + 5)]).G['QJSEL'] != i]; C.ok('a tap on a row picks its city', not q, q); r = run([TAP(152, 134), TAP(152, 152)]); C.ok('the left ends of the sliders', r.G['QJK'][1] == 0 and r.G['QJC'][1] == 0); r = run([TAP(318, 134), TAP(318, 152)]); C.ok('and past the right ends', r.G['QJK'][1] == 60 and r.G['QJC'][1] == 60)
r = run([K(33), K(47), D(2), D(4), TAP(60, 134), TAP(200, 25)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR[0] == 1, DR); r = run([TAP(302, 134), D(1)]); C.ok('Reset puts the cities back', r.G['QJK'] == [58, 48, 40, 30, 18] and has(r, 'The five cities are as at the start.')); r = run([D(3), E_, E_], end=()); C.ok('Esc on the towns goes back to the cities, and Esc there ends', not bad(r) and r.ended)
print('4. Help, the end and the words')
for ev, p in (([], 1), ([D(3)], 3)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/4' % p))
r = run([D(5), K(8), K(8), K(8), K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/4', ' '.join(txt(r, i)[0] for i in pages(r))) == list('12343')); C.ok('help 3 and 4: the scale, a small town, the edge', has(r, 'Each step to the right is ten times as many people.', 'town with fewer than 30,000 people is called small.', 'A rate above 1,200 is drawn at the top edge.'))
C.ok('the opening page: what to do, and not validated', has(r, 'Which city had more burglaries per resident?', 'not validated for forensic or legal use')); r = run([TAP(100, 126 - 10)], end=(E_,)); C.ok('Quit gives the words of the end, and RT_VALS', r.ended and r.ret == 'RateLab: most burglaries in Alder, highest rate in Maple; see RT_VALS' and [int(x) for x in r.G['RT_VALS'][:6]] == [5, 7900, 130, 1646, 1, 5], (r.ret, r.G['RT_VALS']))
print('Round 127: the small faults of the Virtual Calculator check')
N0 = 'New towns, without a seed.'; N1 = 'New towns with the new seed.'; a, b = (run(SD(s)) for s in (0, 5)); C.ok('seed 0 and seed 5: the note says which', has(a, N0) and not has(a, N1) and has(b, N1) and not has(b, N0), (last(a)[-3:], last(b)[-3:]))
layout(L); C.end()
