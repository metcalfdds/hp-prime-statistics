"""test_NetworkLab.py -- the four-point standard (verify/standard/README.md) for NetworkLab. References: every shortest path of every pair written out (not the program's method of Brandes), with exact fractions; the pieces by joining sets."""
from fractions import Fraction as Q
from itertools import combinations
import random
from kit_number import *
L = Lab('programs/NetworkLab_beta_ver06.txt', 'NETWORKLAB'); D = S; E_ = K(4); DR = {}; ORD = []
def tick(k): return lambda f, *a: (DR.__setitem__(k, DR.get(k, 0) + 1), ORD.append(k), f(*a))[2]
for k in ('zjDraw', 'zjStats', 'zjBusy', 'zjWelcome'): L.wrap(k, tick(k))
def run(ev, end=(E_,), **k): DR.clear(); ORD.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
PX = [70, 34, 86, 124, 124, 26, 168, 212, 212, 268, 274]; PY = [98, 62, 50, 76, 122, 126, 98, 70, 126, 58, 118]
START = [(int(e[0], 16), int(e[1], 16)) for e in '12 13 14 15 16 23 26 34 45 56 74 75 78 79 89 8a 9a 9b ab'.split()]
def p(*w): return [TAP(PX['ABCDEFGHIJK'.index(c)], PY['ABCDEFGHIJK'.index(c)]) for c in ''.join(w)]
def pieces(V, E, out=None):
    V = [v for v in V if v != out]; g = {v: {v} for v in V}
    for a, b in E:
        if a in g and b in g and g[a] is not g[b]:
            u = g[a] | g[b]
            for v in u: g[v] = u
    return len({frozenset(x) for x in g.values()})
def between(V, E):
    N = {v: set() for v in V}; b = {v: Q(0) for v in V}
    for x, y in E: N[x].add(y); N[y].add(x)
    for s, t in combinations(V, 2):
        W = [[s]]; seen = {s}
        while W and not any(w[-1] == t for w in W): W = [w + [v] for w in W for v in N[w[-1]] if v not in seen]; seen |= {w[-1] for w in W}
        W = [w for w in W if w[-1] == t]
        for w in W:
            for v in w[1:-1]: b[v] += Q(1, len(W))
    return b
nm = lambda v: chr(64 + v)
def names(v): return ', '.join(map(nm, v[:3])) + (' and others' if len(v) > 3 else '')
def pcs(x):
    h = int(x + Q(1, 2)); return '%d%%' % h if x == h else 'less than 1%' if h == 0 else 'over 99%' if h == 100 else 'about %d%%' % h
def T_(n): return '1 tie' if n == 1 else '%d ties' % n
def words(V, E):
    n = len(V); d = {v: sum(v in e for e in E) for v in V}; b = between(V, E); m = max(d.values()); mb = max(b.values()); td = [v for v in V if d[v] == m]; tb = [v for v in V if b[v] == mb] if mb else []; pc = lambda v: 200 * b[v] / ((n - 1) * (n - 2)); P0 = pieces(V, E); o = ['NetworkLab: %d people, %s' % (n, T_(len(E)))]
    o.append('Most ties: nobody has a tie yet.' if not E else 'Most ties: %s, with %s%s.' % (names(td), T_(m), ' each' if len(td) > 1 else ''))
    o.append('Go-between: nobody stands between two other people.' if not tb else 'Go-between: %s, between %s of the pairs of others.' % (nm(tb[0]), pcs(pc(tb[0]))) if len(tb) == 1 else 'Go-betweens: %s, each for %s of pairs.' % (names(tb), pcs(pc(tb[0]))))
    if P0 > 1: o.append('The network is in %d separate pieces.' % P0)
    elif not tb: o.append('Everyone is tied to everyone else.')
    else: w = pieces(V, E, tb[0]); o.append('Without %s the others %s' % (nm(tb[0]), 'fall into %d separate pieces.' % w if w > 1 else 'are still in one piece.'))
    ret = o[0] + ('; nobody has a tie' if not E else '; most ties %s, %s' % (names(td), 'go-between ' + names(tb) if tb else 'no go-between')) + '; see NK_VALS'
    return o, ret, [n, len(E), td[0], m, tb[0] if tb else 0, int(pc(tb[0]) + Q(1, 2)) if tb else 0, P0], b, pc
def net(name, r, V, E, i=-1):
    if bad(r): return C.ok(name, False, bad(r))
    T = txt(r, pages(r)[i]); o, ret, v, b, pc = words(V, E); q = [t for t in o if t not in T]
    if r.ret != ret: q.append((r.ret, ret))
    if [int(x) for x in r.G['NK_VALS']] != v: q.append((list(r.G['NK_VALS']), v))
    if any(abs(float(r.G['ZJBT'][k - 1]) - float(b[k])) > 1e-9 for k in V): q.append('betweenness')
    return C.ok(name, not q, (q, T) if q else '')
V0 = list(range(1, 12)); r = run([])
print('1. The page and the line for Home'); net('the start: A 5 ties, G about 53%, 2 pieces', r, V0, START)
net('E and I tied: E is the go-between, about 38%', run(p('EI')), V0, START + [(5, 9)]); _, _, _, b, pc = words(V0, START + [(5, 9)]); C.ok("  G falls, as help 3 says (%s)" % pcs(pc(7)), pc(7) < 17)
net('the tie A-B removed', run(p('AB')), V0, START[1:]); net('  and added again', run(p('ABBA')), V0, START); net('G deleted: two pieces', run(p('G') + [D(2)]), [v for v in V0 if v != 7], [e for e in START if 7 not in e])
CL = [D(6), P(3)]; net('no tie at all: nobody has a tie', run(CL), V0, []); net('one tie', run(CL + p('AB')), V0, [(1, 2)])
ring = 'ABCDEFGHIJK'; net('a ring: everyone is level, on the page and in Home', run(CL + [t for a, b in zip(ring, ring[1:] + 'A') for t in p(a + b)], tmax=60), V0, [(i, i % 11 + 1) for i in range(1, 12)]); net('a star: 100%', run(CL + [t for c in ring[1:] for t in p('A' + c)], tmax=60), V0, [(1, i) for i in range(2, 12)])
def put(V, E):
    "sets the network inside the program and lets it work out and draw the page"
    f = L.p.ns['f_ZJRESET']
    def g(*a): v = f(*a); L.p.G['ZJT'] = [0] * 144; L.p.G['ZJAC'] = [int(k + 1 in V) for k in range(12)]; [L.f('zjSetTie', a, b, 1) for a, b in E]; return v
    L.p.ns['f_ZJRESET'] = g
    try: return run([])
    finally: L.p.ns['f_ZJRESET'] = f
ALL = list(combinations(V0, 2)); net('every tie but one: less than 1%, not 0%', put(V0, ALL[1:]), V0, ALL[1:]); C.ok('  the page says "less than 1%"', any('each for less than 1% of pairs.' in t for t in last(put(V0, ALL[1:])))); net('every tie: nobody is a go-between', put(V0, ALL), V0, ALL)
net('3 people in a chain: 100%', put([1, 2, 3], [(1, 2), (2, 3)]), [1, 2, 3], [(1, 2), (2, 3)]); net('3 people, no tie', put([1, 2, 3], []), [1, 2, 3], [])
R = random.Random(116)
for k in range(40): n = R.randint(3, 12); V = sorted(R.sample(range(1, 13), n)); E = [e for e in combinations(V, 2) if R.random() < R.choice((.12, .25, .5, .85))]; net('random network %d: %d people, %d ties' % (k + 1, n, len(E)), put(V, E), V, E)
print('2. People, picks and notes')
r = run(p('E')); C.ok('a picked person: ties and percent, without working the network out again', 'E: 4 ties, go-between for about 23%.  Tap a second person.' in last(r) and DR['zjStats'] == 1, (bad(r), DR)); r = run(p('EE')); C.ok('a second tap lets go', int(r.G['ZJSEL']) == 0 and len(START) == r.G['ZJNT'] and DR['zjStats'] == 1, DR)
r = run([TAP(160, 46)]); net('a new person L', r, V0 + [12], START); C.ok('  the note', 'A new person, L.  Tap L and a second person to tie them.' in last(r)); r = run([TAP(160, 46), TAP(310, 150)]); C.ok('a thirteenth person is refused in words', 'Twelve people are the most, so nobody was added.' in last(r) and r.G['ZJN'] == 12, last(r)); r = run([TAP(85, 98)]); C.ok('a person too close to another is refused in words', 'Too close to A: tap where there is more room.' in last(r) and r.G['ZJN'] == 11, last(r))
r = run([D(2)]); C.ok('Delete without a pick: said in words', 'Tap a person first, then Delete.' in last(r)); r = run([t for c in 'ABCDEFGH' for t in p(c) + [D(2)]] + p('I') + [D(2)], tmax=60); C.ok('the last three people stay', r.G['ZJN'] == 3 and 'Three people are the fewest, so nobody was removed.' in last(r), bad(r) or last(r)[-2:])
net('Start brings the first network back', run(p('AB') + p('G') + [D(2), D(1)]), V0, START)
print('3. Keys and waiting')
run([]); C.ok('the opening page stands before the numbers are worked out, and a line says so', ORD[:3] == ['zjWelcome', 'zjBusy', 'zjStats'], ORD)
r = run([K(33), K(42), TAP(100, 190), D(3), D(4), K(33)]); C.ok('keys and taps without a job draw nothing and work nothing out', not bad(r) and DR == {'zjWelcome': 1, 'zjBusy': 1, 'zjStats': 1, 'zjDraw': 1}, (bad(r), DR)); r = run([D(5), E_, D(6), P(5)], end=()); C.ok('Help and Quit work nothing out again', not bad(r) and DR['zjStats'] == 1, (bad(r), DR))
L.p.withstale = True; r = run(CL); C.ok('a key still down after the menu does nothing', not bad(r) and r.G['ZJNT'] == 0, bad(r)); L.p.withstale = False
print('4. Help and the layout')
r = run([D(6), P(4)] + [K(8)] * 4); H = [txt(r, i) for i in pages(r) if any('NetworkLab help' in t for t in txt(r, i))]; A = ' '.join(t for h in H for t in h)
C.ok('four help pages, in order', not bad(r) and [h[0].split(':')[0] for h in H] == ['NetworkLab help %d/4' % i for i in range(1, 5)], (bad(r), [h[0] for h in H]))
for w in ('G stands between about 53% of the pairs of others, and A, with the most ties, between about 11%', 'no path between the two counts 0', 'Brandes, U. (2001)', 'not who leads or who did anything', 'Not validated for forensic', 'nobody is more of a go-between than anybody else'): C.ok('help says: ' + w, w in A)
r = run(p('E') + [D(5), K(7), E_]); t = [txt(r, j)[0] for j in pages(r)]; C.ok('Help with a person picked opens page 3, left goes back to 2', [x.split(':')[0][11:] for x in t if 'help' in x] == ['help 3/4', 'help 2/4'], t); r = run([D(5), E_]); C.ok('Help otherwise opens page 1', any('help 1/4' in txt(r, j)[0] for j in pages(r)), bad(r))
T = txt(L.run([K(1), E_]), 0); C.ok('the opening page: what to do first, and the version', 'Who connects otherwise separate groups?' in T and 'beta ver06' in T, T)
layout(L); C.end()
