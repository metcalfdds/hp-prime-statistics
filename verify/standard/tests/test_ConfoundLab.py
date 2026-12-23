"""test_ConfoundLab.py -- the four-point standard (verify/standard/README.md) for ConfoundLab. References: every r and every line worked out again with NumPy from the points in the lists; the exact r's with fractions."""
from fractions import Fraction as Q
import numpy as np
from kit_number import *
L = Lab('programs/ConfoundLab_beta_ver04.txt', 'CONFOUNDLAB'); D = S; E_ = K(4); DR = {}
for k in ('zfDraw', 'zfEcoDraw', 'zfMake', 'zfDrawUV'): L.wrap(k, lambda f, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a))
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=40, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
A_ = lambda a: TAP(152 + round(50 * a), 51); B_ = lambda b: TAP(round(227 + b * 100 / 1.2), 78)
cor = lambda x, y: float(np.corrcoef(x, y)[0, 1])
def pool(x, y, k):
    x, y = (np.array(v).reshape(k, -1) for v in (x, y)); x, y = (v - v.mean(axis=1, keepdims=True) for v in (x, y)); return float((x * y).sum() / ((x * x).sum() * (y * y).sum()) ** .5)
def arr(r, *k): return [np.array([float(v) for v in r.G[x]]) for x in k]
near = lambda s, v: any(s == t for t in (fx(v, 2), fx(v + 1e-9, 2), fx(v - 1e-9, 2)))
def shown(T, w): return next((t[len(w):] for t in T if t.startswith(w)), None)
print('1. The towns: each r against NumPy and against the exact fraction')
def towns(name, r, a, b):
    if bad(r): return C.ok(name, False, bad(r))
    x, y = arr(r, 'ZFPX', 'ZFPY'); T = [mi(t) for t in last(r)]; q = []; a, b = Q(str(a)), Q(str(b)); al = (40 * a * a + 57 * b) / (40 * a * a + 57); g = [cor(x[i:i + 20], y[i:i + 20]) for i in (0, 20, 40)]
    if abs(cor(x, y) - float(al)) > 1e-9 or abs(pool(x, y, 3) - float(b)) > 1e-9 or max(abs(v - float(b)) for v in g) > 1e-9: q.append(('exact', cor(x, y), float(al), g))
    if 'Pull of town size: ' + fx(float(a), 1) not in T or 'Real tie inside a size: ' + fx(float(b), 2) not in T: q.append('sliders')
    if not near(shown(T, 'All 60 towns: r = '), cor(x, y)): q.append('all')
    m = [float(v) for v in r.G['ZFG1']]; c = [float(v) for v in r.G['ZFG0']]
    for i in range(3):
        s, t = np.polyfit(x[20 * i:20 * i + 20], y[20 * i:20 * i + 20], 1)
        if abs(s - m[i]) + abs(t - c[i]) > 1e-8: q.append(('line', i))
    s, t = np.polyfit(x, y, 1)
    if abs(s - float(r.G['ZFB1'])) + abs(t - float(r.G['ZFB0'])) > 1e-8: q.append('line of all')
    if r.G['ZFHOLD']:
        if not all(near(shown(T, w), v) for w, v in zip(('Small towns: r = ', 'Medium towns: r = ', 'Large towns: r = ', 'Inside one size: r = '), g + [pool(x, y, 3)])): q.append('groups')
        d = round(100 * float(al)) - round(100 * float(b)); W = shown(T, 'show r = %s' % shown(T, 'All 60 towns: r = ')); want = ', because town size moves both numbers.' if d >= 10 else ', nearly the same: town size explains little.' if a > 0 else ': with no pull, town size changes nothing.'
        if W != want: q.append((W, want))
    return C.ok(name, not q, (q, T) if q else '')
towns('at the start', run([]), 2, 0)
for a, b in ((2, 0), (0, 0), (3, .9), (3, -.9), (.1, .9), (0, -.9), (.6, .9), (3, -.48), (.5, .12), (1.2, .3), (0, .9), (.1, -.9)): towns('Hold, pull %s, tie %s' % (a, b), run([D(1), A_(a), B_(b)], seed=int(10 * a + 100)), a, b)
r = run([D(1), A_(.1), B_(.9)]); C.ok('a pull of 0.1 is not named as the cause of an r that is there inside one size too', not has(r, 'because town size moves both numbers.') or 'nearly the same: town size explains little.' in ' '.join(last(r)), last(r))
r = run([D(1), D(1)]); C.ok('Free lets the size go again', not bad(r) and r.G['ZFHOLD'] == 0 and 'Tap Hold to look inside' in last(r))
f = L.p
for a, b in ((20, 0), (30, -90), (1, 90), (0, 0), (13, 42), (0, -90)):
    run([]); f.G.update(ZFA=a, ZFB=b); keys = ('ZFRALL', 'ZFRIN', 'ZFRG', 'ZFB1', 'ZFB0', 'ZFG1', 'ZFG0', 'ZFSC'); got = []
    for m in (0, 1): L.f('zfMake', m); got.append([float(x) for k in keys for x in (f.G[k] if isinstance(f.G[k], list) else [f.G[k]])])
    C.ok('while a finger drags (pull %s, tie %s) the numbers are those of the lifted finger' % (a / 10, b / 100), max(abs(p - q) for p, q in zip(*got)) < 1e-8, max(abs(p - q) for p, q in zip(*got)))
r = run([A_(-.3), B_(-1), A_(3.4), B_(1)]); C.ok('taps past the ends of a slider stop at its ends', not bad(r) and (int(r.G['ZFA']), int(r.G['ZFB'])) == (30, 90), (r.G['ZFA'], r.G['ZFB']))
print('2. The districts')
def dist(name, r, view):
    if bad(r): return C.ok(name, False, bad(r))
    x, y = arr(r, 'ZFEX', 'ZFEY'); T = next([mi(t) for t in txt(r, i)] for i in reversed(pages(r)) if any('districts and people' in t for t in txt(r, i)[:1])); mx, my = (v.reshape(5, 12).mean(axis=1) for v in (x, y)); q = []
    if abs(cor(mx, my) - 1) > 1e-9 or abs(pool(x, y, 5) + .8) > 1e-9 or abs(cor(x, y) - float(Q(30 - 44, 30 + 55))) > 1e-9 or max(abs(mx - np.arange(-1, 1.5, .5))) > 1e-9: q.append((cor(mx, my), pool(x, y, 5), cor(x, y)))
    if not any('r = 1.00' in t for t in T): q.append('districts')
    if view and not ('Inside a district: r = \u22120.80' in T and 'All 60 people: r = \u22120.16' in T): q.append('people')
    if view != ('Tap People, and look at the people inside each district.' not in T): q.append('view')
    return C.ok(name, not q, (q, T) if q else '')
for s in range(1, 7): dist('Groups, seed %d' % s, run([D(3), E_], seed=s), 0); dist('People, seed %d: against the districts, and inside each of them' % s, run([D(3), D(1), D(2), E_], seed=s), 1)
r = run([D(3), D(1), E_]); C.ok('the sentence on the page is true of the numbers on it: districts up, all the people down', r.G['ZFRD'] > 0 > r.G['ZFRE'], (r.G['ZFRD'], r.G['ZFRE']))
r = run([D(3), D(1), D(1), E_]); dist('Groups after People', r, 0); r = run([D(3), K(30), E_]); dist('Enter turns the view too', r, 1)
r = run([A_(1), B_(.3)]); V = [float(v) for v in r.H.get('CF_VALS', r.G.get('CF_VALS'))]; C.ok('CF_VALS and the line for Home', V == [1.0, .3, float(half(float(Q(40 * 100 + 57 * 30, 97 * 100)), 2)), .3, 1.0, -.8] and r.ret == 'ConfoundLab: r of all towns 0.59; r inside one size 0.30; see CF_VALS', (V, r.ret))
print('3. Unusual entries')
SET = lambda s: [D(6), P(4), F(s)]; U = lambda r: [list(r.G[k]) for k in ('ZFU', 'ZFV', 'ZFTU')]
for v in (-1, 10000, 2.5, 1e12, 1E99):
    r = run(SET(v) + [('form', [None]), CANCEL]); C.ok('seed %s: refused in words, the form comes back with it, and Cancel changes nothing' % v, not bad(r) and len(r.msgs) == 2 and all('whole number from 0 to 9,999' in m for m in r.msgs) and r.G['ZFSEED'] == 0 and DR['zfDrawUV'] == 2, (bad(r), r.msgs))
r = run([D(6), P(4), ('form', [[1, 2]])]); C.ok('a list is not taken by the number field', not r.err, r.err)
C.ok('one seed, the same towns and people', U(run(SET(5), seed=3)) == U(run(SET(5), seed=8))); C.ok('two seeds, other towns', U(run(SET(5))) != U(run(SET(6)))); C.ok('seeds 1 and 9,999 are taken', all(run(SET(s)).G['ZFSEED'] == s for s in (1, 9999)))
r = run(SET(7)); C.ok('the note names the seed', 'New towns and new people with the seed 7.' in last(r), last(r)); r = run(SET(7) + SET(0)); C.ok('seed 0: the note says so, and the towns are others', 'New towns and new people, without a seed.' in last(r) and U(r) != U(run(SET(7))), last(r))
s = open(REPO + 'programs/ConfoundLab_beta_ver04.txt', encoding='utf-8').read(); C.ok('  seed 0 starts from the clock', 'RANDSEED(1 + TICKS MOD 1000000)' in s)
L.p.withstale = True; r = run(SET(5)); C.ok('a key still down after the form does nothing', not bad(r) and r.G['ZFHOLD'] == 0 and r.G['ZFSEED'] == 5, bad(r)); L.p.withstale = False
r = run([K(33), K(42), TAP(60, 100), D(4), TAP(200, 150)]); C.ok('keys and taps without a job draw nothing', not bad(r) and DR['zfDraw'] == 1, DR)
r = run([D(3), K(33), TAP(60, 100), D(3), D(4), E_]); C.ok('  on the page of the districts too', not bad(r) and DR['zfEcoDraw'] == 1, DR)
r = run([D(6), P(0)]); C.ok('Esc in the menu changes nothing', not bad(r) and DR['zfDrawUV'] == 2)
r = run([D(6), P(2)]); C.ok('Menu, Hold', r.G['ZFHOLD'] == 1); r = run([D(6), P(1)]); C.ok('Menu, New towns', 'Sixty new towns.' in last(r)); r = run([D(6), P(3), E_]); C.ok('Menu, Districts', DR.get('zfEcoDraw') == 1); r = run([D(6), P(6)], end=()); C.ok('Menu, Quit', not bad(r) and r.ret, bad(r))
r = run([D(2), D(1), D(2)]); towns('New keeps the sliders and Hold', r, 2, 0)
r = run([D(3), D(6), D(1)]); C.ok('Back leaves the page of the districts', not bad(r) and r.G['ZFHOLD'] == 1)
r = L.run([K(1), E_]); T = [txt(r, i) for i in pages(r)]; C.ok('the opening page comes first, then a box that says the towns are made', 'What to do: tap Hold to look inside towns of one size, and' in T[0] and s.index('  zfWelcome();\n  zfBusy(') < s.index('  mnGo := 1; mnNew := 1;'), T[0][:3]); C.ok('  the version is on it', 'beta ver04' in T[0])
print('4. Help')
def hp(ev, back=(E_,)): r = run(ev + [D(5), E_] + list(back)); return next((t for i in pages(r) for t in txt(r, i)[:1] if ' help ' in t), '')
C.ok('help opens at the page about the screen in sight', 'help 1/5' in hp([]) and 'help 2/5' in hp([D(1)]) and 'help 4/5' in hp([D(3)], (E_, E_)), (hp([]), hp([D(1)]), hp([D(3)], (E_, E_))))
r = run([D(5), K(8), TAP(5, 5), K(7), K(7), K(7), K(8), K(8), K(8), K(8), K(8)]); t = [x for i in pages(r) for x in txt(r, i)[:1] if ' help ' in x]; C.ok('right, a tap and left turn the pages; the last one ends', not bad(r) and [int(x.split('help ')[1][0]) for x in t] == [1, 2, 3, 2, 1, 1, 2, 3, 4, 5], (bad(r), t))
H = ' '.join(x for i in pages(r) for x in txt(r, i))
for w in ('A minus sign means that the line goes downhill.', 'towns together then show r = 0.74', '\u22120.53, as he reported it', 'The people are made so that the averages of the districts lie exactly on a line.', 'Every town and every person here is made up.', 'Not validated for forensic, clinical or legal use.'): C.ok('help says: ' + w[:60], w in H)
C.ok('help 3: pull 3.0 and tie \u22120.50 go uphill together, downhill inside', (40 * 9 - 28.5) / (40 * 9 + 57) > 0)
W = [w for w in ('chance', 'share') if re.search(r'\b%s' % w, H)]; C.ok('"probability" and "proportion", never "chance" or "share"', not W, W)
print('Round 127: the small faults of the Virtual Calculator check')
q = []
for a, b in ((3, 90), (30, 90), (0, 0), (15, -50)):
    run([]); G = L.p.G; L.f('zfMake', 1); G['ZFA'] = a; G['ZFB'] = b; e = []
    for m in (0, 1): L.f('zfMake', m); e.append([float(x) for k in ('ZFGLO', 'ZFGHI') for x in G[k]])
    q += [] if max(abs(x - y) for x, y in zip(*e)) < 1e-9 else [(a, b, e)]
C.ok('the ends of the three lines are the same while a finger drags and after it', not q, q[:1])
layout(L); C.end()
