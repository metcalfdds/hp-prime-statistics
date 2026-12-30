"""test_NetLab.py -- the four-point standard (verify/standard/README.md) for NetLab. Reference: every probability, LR and odds worked out again with exact fractions from the tables, as a sum over all rows written here."""
from fractions import Fraction as Q
from itertools import product
from kit_number import *
L = Lab('programs/NetLab_beta_ver09.txt', 'NETLAB'); D = S; E_ = K(4); DR = [0]
L.wrap('nwDraw', lambda f: DR.__setitem__(0, DR[0] + 1) or f())
def run(ev, end=(E_,), **k): DR[0] = 0; return L.run([K(1)] + ev + list(end), tmax=40, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
CAB = dict(ta=['.8', '.7', '.8', '.9'], tb=['0', '.3', '.3', '.1'], up=[0, 1, 2, 2], qb=2, qs=2, nm=['Fleet', 'Cab color', 'Eye witness says', 'Paint flake'], a=['WHITE', 'white', 'white', 'white'], b=['BLUE', 'blue', 'blue', 'blue'])
def DNA(a, b, rmp, fpp): return dict(ta=[Q(a, a + b), 1, 1], tb=[0, Q(rmp), Q(fpp)], up=[0, 1, 2], qb=1, qs=1, nm=["Stain's source", 'Profiles match', 'Match reported'], a=['suspect', 'yes', 'yes'], b=['other', 'no', 'no'])
def net(n, kn):
    "kn = {box: 1 or 2}; returns P(known), the upper states' probabilities, the two sums of the question, and the two before"
    k = len(n['ta']); ta, tb = [Q(x) for x in n['ta']], [Q(x) for x in n['tb']]; pe = Q(0); up = [Q(0)] * k; f = [Q(0)] * 2; f0 = [Q(0)] * 2
    for s in product((1, 2), repeat=k):
        p = Q(1)
        for i in range(k): c = tb[i] if n['up'][i] and s[n['up'][i] - 1] == 2 else ta[i]; p *= c if s[i] == 1 else 1 - c
        w = 0 if s[n['qb'] - 1] == n['qs'] else 1; f0[w] += p
        if all(s[b - 1] == v for b, v in kn.items()):
            pe += p; f[w] += p
            for i in range(k): up[i] += p * (s[i] == 1)
    return pe, [u / pe for u in up] if pe else None, f, f0
def six(v, d=5):
    "d significant digits, zeros at the end taken off, commas; a power of ten from 1E10 on"
    v = Q(v); k = 0
    if v == 0: return '0'
    while Q(10) ** (k + 1) <= v: k += 1
    while Q(10) ** k > v: k -= 1
    m = int(v / Q(10) ** (k - d + 1) + Q(1, 2))
    if m >= 10 ** d: m //= 10; k += 1
    if k >= 10 or k < -4: s = str(m); return (s[0] + ('.' + s[1:]).rstrip('0').rstrip('.')) + 'E' + mi(' %d' % k).strip()
    if k >= d - 1: return '{:,}'.format(m * 10 ** (k - d + 1))
    s = '{:,.{}f}'.format(m / 10 ** (d - 1 - k), d - 1 - k); return s.rstrip('0').rstrip('.')
odds = lambda o: six(o) + ' to 1' if o >= 1 else '1 to ' + six(1 / o)
def pct(p): return '100%' if p >= 1 else '> 99.9%' if p >= Q('.9995') else '0%' if p <= 0 else '< 0.1%' if p < Q('.0005') else fx(float(100 * p) + 1e-12, 1) + '%'
near = lambda a, b: abs(float(a) - float(b)) <= 2e-10 * max(1e-12, abs(float(b)))
BX, BY = (4, 117, 230, 230), (72, 72, 30, 110)
def tap(n, b, s): x, y = (BX[b - 1], BY[b - 1]) if len(n['ta']) == 4 else (BX[b - 1], 72); return TAP(x + 40, y + (22 if s == 1 else 43))
def pg(r, w): return next(([mi(t) for t in txt(r, i)] for i in reversed(pages(r)) if any(w in t for t in txt(r, i)[:3])), [])
def check(name, n, kn, start=()):
    order = list(kn); r = run(list(start) + [tap(n, b, kn[b]) for b in order] + [D(2), K(1), D(4), K(8), K(8), K(8), K(1)]); q = []; pe, up, f, f0 = net(n, kn); G = r.G; V = [float(x) for x in G['NW_VALS']]
    if bad(r): return C.ok(name, False, bad(r))
    k = len(n['ta']); qb, qs = n['qb'], n['qs']; now = up[qb - 1] if qs == 1 else 1 - up[qb - 1]; bef = f0[0] / sum(f0)
    want = [1 if k == 4 else 2, bef, now, (f[0] / f0[0]) / (f[1] / f0[1]) if qb not in kn and kn and all(f + f0) else -1, f[0] / f[1] if qb not in kn and all(f) else -1, pe] + up
    if len(V) != len(want) or not all(near(a, b) for a, b in zip(V, want)): q.append(('NW_VALS', V, [float(x) for x in want]))
    T = [mi(t) for i in pages(r) if txt(r, i)[0].endswith('Tap what is known.') for t in txt(r, i)]
    for b in range(k):
        for v in (up[b], 1 - up[b]):
            if pct(v) not in T: q.append((b + 1, pct(v)))
    if qb not in kn:
        T = pg(r, 'Step by step'); done = {}; last_ = None
        for i in range(len(order) + 1):
            if i: b = order[i - 1]; done[b] = kn[b]
            a, u, g, _ = net(n, done); p = g[0] / a; o = g[0] / g[1] if all(g) else None; w = pct(p) + (', odds ' + odds(o) if o else '')
            if w not in T: q.append(('Steps', i, w, T))
            if i:
                if '+ %s: %s' % (n['nm'][b - 1], n['a' if kn[b] == 1 else 'b'][b - 1]) not in T: q.append(('Steps', 'name', b))
                if o and last_ and 'LR ' + six(o / last_) not in T: q.append(('Steps', 'LR', six(o / last_), T))
            last_ = o
        if kn and not any(t == 'Each step multiplies the odds by its LR.' for t in T): q.append('sentence')
    T = pg(r, 'adding up'); rows = [mi(t) for i in pages(r) if ': the rows' in txt(r, i)[0] for t in txt(r, i)]
    if ' '.join(T).find('add up to ' + six(pe) + ',') < 0 or sum(t == 'in' for t in rows) != sum(all(s[b - 1] == v for b, v in kn.items()) for s in product((1, 2), repeat=k)): q.append(('sums', six(pe), T[:3]))
    return C.ok(name, not q, q[:3] if q else '')
print('1. The hit-and-run cab: every box, the steps, the LR and the odds against exact fractions')
r = run([tap(CAB, 3, 2), tap(CAB, 4, 2), D(2), K(1)]); C.ok('the worked example: 0.38 is 1 to 1.6316, times 3.5 is 2.1452 to 1, 68.2%, and with the flake 19.306 to 1, 95.1%', not bad(r) and has(r, '38.0%, odds 1 to 1.6316', '68.2%, odds 2.1452 to 1', '95.1%, odds 19.306 to 1', 'LR 3.5', 'LR 9'), pg(r, 'Step by step'))
check('nothing known', CAB, {})
for kn in ({3: 2}, {4: 2}, {3: 2, 4: 2}, {4: 2, 3: 2}, {1: 1}, {1: 1, 3: 2, 4: 2}, {4: 1, 1: 2, 3: 1}, {2: 2}, {2: 1, 3: 1}, {3: 1, 4: 2}, {1: 2, 3: 2}): check('known: ' + ', '.join('%s %s' % (CAB['nm'][b - 1], CAB['a' if s == 1 else 'b'][b - 1]) for b, s in kn.items()), CAB, kn)
print('2. The eight rows of Table 13.8')
ROWS = ((2, 1, '1e-9', '0', '2,000,000,000'), (2, 1, '1e-9', '1e-4', '20,000'), (2, 1, '1e-6', '0', '2,000,000'), (2, 1, '1e-6', '1e-4', '19,802'), (1, 1000, '1e-9', '0', '1,000,000'), (1, 1000, '1e-9', '1e-4', '10'), (1, 1000, '1e-6', '0', '1,000'), (1, 1000, '1e-6', '1e-4', '9.9'))
for i, (a, b, rmp, fpp, book) in enumerate(ROWS):
    n = DNA(a, b, rmp, fpp); o = net(n, {3: 1}); o = o[2][0] / o[2][1]; direct = Q(a, b) / (Q(rmp) + Q(fpp) * (1 - Q(rmp))); r = run([D(6), P(2), P(i + 1), D(2), K(1)]); b_ = Q(book.replace(',', ''))
    C.ok('row %d: odds %s to 1 (the book prints %s)' % (i + 1, six(o), book), not bad(r) and o == direct and abs(o / b_ - 1) < Q('.0002') and near(r.G['NW_VALS'][4], o) and any('odds ' + odds(o) in t for t in pg(r, 'Step by step')) and has(r, 'prints odds of %s to 1' % book), pg(r, 'Step by step'))
n = DNA(2, 1, '1e-9', '1e-4')
for kn in ({}, {2: 1}, {2: 1, 3: 1}, {3: 1, 2: 1}, {3: 2}): check('the DNA network, known: %s' % kn, n, kn, [D(6), P(1), P(2)])
r = run([D(6), P(1), P(2), tap(n, 2, 1), tap(n, 3, 1), D(2), K(1)]); C.ok("once the profiles are known, the report's LR is 1", 'LR 1' in pg(r, 'Step by step'))
print('3. Own tables')
def table(b, y): return [TAP(100, y), b]
Y = {1: 33, 2: 60, 3: 100, 4: 140}
random.seed(8); q = []
for t in range(12):
    v = [[round(random.random(), random.choice((1, 2, 3))) for _ in range(2)] for _ in range(4)]; n = dict(CAB, ta=[str(a) for a, b in v], tb=['0'] + [str(b) for a, b in v[1:]]); kn = random.choice(({3: 2}, {3: 1, 4: 2}, {1: 2, 4: 1}))
    ev = [D(3)] + sum(([TAP(100, Y[b]), F(*(v[b - 1][:1] if b == 1 else v[b - 1]))] for b in (1, 2, 3, 4)), []) + [K(1)] + [tap(n, b, s) for b, s in kn.items()]; r = run(ev); pe, up, f, f0 = net(n, kn)
    if pe == 0: continue
    if bad(r) or not all(near(a, b) for a, b in zip([float(x) for x in r.G['NW_VALS']][5:], [pe] + up)): q.append((v, kn, bad(r), r.G['NW_VALS']))
C.ok('12 sets of random tables', not q, q[:2])
for v, w in (((-.1,), 'from 0 to 1'), ((1.01,), 'from 0 to 1'), ((80,), 'from 0 to 1'), ((1E99,), 'from 0 to 1'), ((1e-41,), 'at least 1E')):
    r = run([D(3), TAP(100, 33), F(*v), F(.5), K(1)]); C.ok('the fleet %s: refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and float(r.G['NWTA'][0]) == .5, r.msgs or r.err)
r = run([D(3), TAP(100, 33), F([1, 2]), K(1)]); C.ok('a list is not taken by a number field', r.msgs[:1] == ['(field refused a list)'])
r = run([tap(CAB, 3, 2), D(3), TAP(100, 100), F(1, 1), CANCEL, K(1)]); C.ok('a table with which what is known could not happen: refused, with the word Forget, and the form comes back; nothing changed', r.err is None and not r.left and len(r.msgs) == 1 and 'Use Forget' in r.msgs[0] and [float(x) for x in r.G['NWTA']] == [.8, .7, .8, .9], r.msgs or r.err)
C.ok('the form comes back with the numbers that were typed', [str(x) for x in r.forms[-1]] and '1' in str(r.forms[-1]), r.forms[-1:])
r = run([D(3), TAP(100, 100), F(1, 1), K(1), tap(CAB, 3, 2)]); C.ok('a state that cannot happen: refused, with the word Forget', len(r.msgs) == 1 and 'Tap Forget first' in r.msgs[0] and r.G['NWORD'] == [], r.msgs)
r = run([D(3), TAP(100, 33), F(1), K(1), tap(CAB, 3, 2)]); C.ok('a probability of 1 is taken', not bad(r) and pct(1) in ' '.join(last(r)))
r = run([D(3), TAP(100, 60), F(1, 1), K(1), D(2), K(1), D(4), K(8), K(8), K(1)]); C.ok('tables that settle the question: said so, and no LR', not bad(r) and has(r, 'The tables settle it before anything is known.', 'There is no LR now'), last(r))
r = run([D(3), TAP(100, 204), TAP(100, 190), TAP(100, 33), F(.6), K(1)]); C.ok('a tap beside a table keeps the page', not bad(r) and float(r.G['NWTA'][0]) == .6)
print('4. Taps, keys, help and the words')
r = run([tap(CAB, 3, 2), tap(CAB, 3, 2)]); C.ok('a second tap forgets', not bad(r) and r.G['NWORD'] == []); r = run([tap(CAB, 3, 2), D(1)]); C.ok('Forget', r.G['NWORD'] == [] and has(r, 'Nothing is known now'))
r = run([K(8), K(8), K(12)]); C.ok('two times Right and Down: the witness says blue', not bad(r) and r.G['NWKN'] == [0, 0, 2, 0] and has(r, '68.2%')); r = run([K(7), K(2)]); C.ok('Left and Up: the flake is white', r.G['NWKN'] == [0, 0, 0, 1])
r = run([TAP(60, 160)]); C.ok('a tap beside the boxes: what to do', has(r, 'Tap a state inside a box, such as blue')); r = run([K(33), K(47)]); C.ok('a key without a job draws nothing', not bad(r) and DR[0] == 1, DR)
r = run([tap(CAB, 2, 2), D(2), K(1)]); C.ok("Steps with the question's own box known: said so", has(r, "The question's own box is known", 'It is known: blue.'))
for ev, p in (([], 1), ([tap(CAB, 3, 2)], 4), ([D(6), P(1), P(2)], 7)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/10' % p))
r = run([D(5)] + [K(8)] * 9 + [K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d+)/10', ' '.join(txt(r, i)[0] for i in pages(r))) == '1 2 3 4 5 6 7 8 9 10 9'.split()); C.ok('the limits are on the screen', has(r, 'Each box has two states', 'validated for forensic, clinical, or legal use.'))
r = run([]); C.ok('the opening page says what to do', 'What happens to the estimated cab color after a' in txt(r, 0)); C.ok('the words of the end, nothing known', r.ret == 'NetLab: nothing is known, blue 38.0%; see NW_VALS', r.ret)
r = run([tap(CAB, 3, 2), D(6), P(8)], end=()); C.ok('the words of the end, with the LR', r.ended and r.ret == 'NetLab: blue 68.2% now, 38.0% before, LR 3.5; see NW_VALS', r.ret)
print('Round 127: the small faults of the Virtual Calculator check')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools')); from msgbox_fit_v1 import box_lines
r = run([tap(CAB, 3, 2), D(3), TAP(100, 100), F(1, 1), CANCEL, K(1)]); C.ok('the box of a refused table holds five lines, with what to do', len(r.msgs) == 1 and len(box_lines(r.msgs[0])) <= 5 and r.msgs[0].endswith('then type them again.'), r.msgs)
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'programs', 'NetLab_beta_ver09.txt'), encoding='utf-8').read(); B = [b for b in re.findall(r'"([^"\n]*nothing was changed[^"\n]*)"', src)]; C.ok('%d boxes that say that nothing was changed: five lines at most' % len(B), len(B) > 1 and all(len(box_lines(b)) <= 5 for b in B), [b for b in B if len(box_lines(b)) > 5])
q = []
for ev in ([], [tap(CAB, 3, 2)], [D(5), K(4)]):
    a, b = run(ev + [D(5), K(4)]), run(ev + [D(6), P(7), K(4)]); g = [[t for i in pages(r) for t in txt(r, i)[:1] if 'help' in t] for r in (a, b)]; q += [] if g[0] and g[0] == g[1] else [(ev, g, a.err, b.err)]
C.ok('Help in the menu opens at the page that the touch key opens', not q, q[:2])
layout(L); C.end()
