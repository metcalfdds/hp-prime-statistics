"""test_ScatterLab.py -- round 105: ScatterLab beta ver03 against beta ver02, one check for each fault that was fixed.  (Since round 107 the new file is beta ver04.)"""
from sess5 import *
from itertools import combinations
V = old('programs/ScatterLab_beta_ver02.txt'); N = new('programs/ScatterLab_beta_ver08.txt')
class S(S):
    "a tap is one MOUSE reading; the next readings say that the finger is up, or give the places in s.drag"
    def __init__(s, *a, drag=None, **k): super().__init__(*a, **k); s.dr = list(drag or []); s.inh = None
    def enter(s, n):
        if n == 'slDragPt' or n == 'slDragH': s.inh = list(s.dr.pop(0)) if s.dr else []
        if n == 'slDrain': s.inh = None
        super().enter(n)
    def poll(s, k):
        if s.inh is not None:
            if k == 'key': return None
            return ('tap',) + tuple(s.inh.pop(0)) if s.inh else None
        return super().poll(k)
def go(f, ev, **k): return S(f, ev, **k).go()
def px(p, x, y): return XY(round(30 + (x - p[0]) / (p[1] - p[0]) * 192), round(176 - (y - p[2]) / (p[3] - p[2]) * 156))
W0 = (0, 10, 0, 10); E = K(30); QU = [E, P('Quit')]
def nt(q):
    "the note on a point without its decimals: since the four-point standard it shows all of them (8.04, not 8.0) and h with three"
    return [re.sub(r'^(Pt \d+) \(.*?\)(.*), h = .*$', r'\1\2', str(t)) for t in q]
def pts(l): return [z for x, y in l for z in (E, P('Type a point'), F(x, y))]
print('1. leverage with 4 and 5 points')
for l, nm in (([(1, 1), (2, 2.1), (3, 2.9)], '3 points'), ([(1, 1), (2, 2.1), (3, 2.9), (4, 4)], '4 points')):
    ev = pts(l) + [E, P(1), K(2), K(2), K(20)] + QU; o, n = go(V, ev), go(N, ev); g = lambda p, i=-3: [t for t in pg(p, i) if 'everage' in t or 'resid' in t]
    xs = [z[0] for z in l]; h = n.ns['f_SLLEVH'](n.G['SLN']); a = rr('{x=c(%s);max(hatvalues(lm(x~x+I(x^0),data.frame(x=x)))*0+1/length(x)+(x-mean(x))^2/sum((x-mean(x))^2))}' % ','.join(str(z) for z in n.G['SLX'][:n.G['SLN']]))[0]
    O(nm + ' and the far-out one', g(o)); T('high leverage, h as R has it', any('High leverage (h ≥ 0.5): it swings the slope.' in t for t in g(n)) and abs(h - a) < 1e-9 and h <= 4 / n.G['SLN'], '%s | R %.4f, 4/n %.2f' % (g(n), a, 4 / n.G['SLN']))
ev = [SK(5), P(1), E, P(1), K(2), K(50), K(50), K(20)] + QU; o, n = go(V, ev), go(N, ev); T('with 17 points the notes are the old ones', [nt(g(o, i)) for i in (-5, -4, -3)] == [nt(g(n, i)) for i in (-5, -4, -3)], g(n, -5))
print('2. an arrow key and the other number')
ev = [SK(5), P(2), K(50), K(8), K(4)]; o, n = go(V, ev), go(N, ev); O('Anscombe set 1, point 1 (10, 8.04) after Right', (o.G['SLX'][0], o.G['SLY'][0])); T('only x moves', (n.G['SLX'][0], n.G['SLY'][0]) == (12, 8.04), (n.G['SLX'][0], n.G['SLY'][0]))
ev = pts([(1.23, 3.14), (2, 2), (5, 5)]) + [K(50), K(2), K(4)]; n = go(N, ev); o = go(V, ev); i = n.G['SLSEL'] - 1; T('Up leaves x alone', n.G['SLX'][i] == 1.23 and n.G['SLY'][i] == 4.1, (n.G['SLX'][i], n.G['SLY'][i], 'old', o.G['SLX'][i], o.G['SLY'][i]))
print('3. the inference page')
def inf(f, d): p = go(f, d + [E, P('Inference'), K(20)] + QU); return pg(p, -4) if False else [q for _, q, _ in p.pages if q and q[0] == 'Inference for the slope'][0], p
an = lambda k: [SK(5), P(k + 1)]
o, _ = inf(V, an(1)); n, p = inf(N, an(1)); T('Anscombe 1: a sentence says what the test found', 'The points show a slope: y tends to rise as x rises.' in n and [t for t in n if 'tends to' not in t] == o, [t for t in n if 'tends' in t]); T('it fits', not widths(p), widths(p) or '')
n, p = inf(N, pts([(1, 9), (2, 7.5), (3, 7), (4, 4.9), (5, 4)])); T('a falling line', 'The points show a slope: y tends to fall as x rises.' in n)
n, p = inf(N, pts([(1, 3), (2, 7.5), (3, 2), (4, 6), (5, 4)])); T('no clear line', 'The points do not show a clear straight-line relation.' in n and p.G['SLPV'] > .05, p.G['SLPV'])
r = random.Random(2)
def near():
    lo, hi = 3.0, 5.0
    q = Prog(N); q.ns['f_SLINIT']()
    for k in range(4000):
        l = [(x, round(5 + r.gauss(0, 2), 1)) for x in range(6)]
        q.G['SLX'][:6] = [z[0] for z in l]; q.G['SLY'][:6] = [z[1] for z in l]; q.G['SLN'] = 6; q.ns['f_SLFIT']()
        if .0495 <= q.G['SLPV'] < .0505: return l
l = near(); n, p = inf(N, pts(l)); T('p near 0.05: the digits of p and the sentence both show, no lines on each other', any('just' in t for t in n) and any('tends to' in t or 'clear straight' in t for t in n) and not any('typical miss' in t for t in n) and not widths(p), n[-6:-3])
a = rr('summary(lm(y~x,data.frame(x=0:5,y=c(%s))))$coefficients[2,4]' % ','.join(str(z[1]) for z in l))[0]; T('p from R', abs(a - p.G['SLPV']) < 1e-9, a)
p = go(N, [E, P('Help')] + [K(8)] * 6 + [K(20), K(4)]); h = [q for _, q, _ in p.pages if q and '7/7' in q[0]][0]; T('help 7 names SE, df and the risk', any('standard error' in t for t in h) and any('degrees of freedom' in t for t in h) and not widths(p), [t for t in h if 'SE =' in t or 'df = d' in t])
scr = [s for s in p.scr if any(i[0] == 'T' and '7/7' in str(i[1]) for i in s)][0]; ys = [i[3] for i in scr if i[0] == 'T']; T('its lines are 13 pixels apart or more', all(b - a >= 13 for a, b in zip(ys, ys[1:])), ys)
print('4. frames')
ex = [SK(5), P(1), E, P('Bands')]
ev = ex + [XY(150, 40), K(20), K(20), K(4)]; o, n = go(V, ev), go(N, ev); c = lambda p: [round(z[2] * G1, 2) for z in p.pages[-3:]]
O('bands on: a tap for a new point, a dead key, another (s)', c(o)); T('one frame with bands, none for the second dead key', c(n)[0] < .65 * c(o)[0] and c(n)[2] < .02, c(n))
bl = lambda p: sum(i[0] == 'P' for i in p.scr[-1]); T('the bands are back after the tap', bl(n) == bl(o) and bl(n) > 200, bl(n))
ev = [SK(5), P(1), XY(150, 40), K(4)]; o, n = go(V, ev), go(N, ev); c1 = lambda p: round(p.pages[-1][2] * G1, 2); O('bands off: a tap for a new point (s)', c1(o)); T('one frame', c1(n) < .65 * c1(o), c1(n))
tx = lambda i: ('T', nt([i[1]])[0]) + tuple(i[2:-1]) if i[0] == 'T' else i
eq = lambda a, b: [tx(i) for i in a if not (i[0] == 'T' and 'changed' in str(i[1]))] == [tx(i) for i in b if not (i[0] == 'T' and 'SYNTHETIC' in str(i[1]))]
T('the frame that stays is the old one, but for its label', eq(n.scr[-1], o.scr[-1]))
dr = [[(151, 60), (152, 80), (153, 100), (153, 100)]]; ev = ex + [XY(150, 40), K(20), K(4)]; o, n = go(V, ev, drag=dr), go(N, ev, drag=dr); T('a drag: the point ends where it ended, the bands are back', o.G['SLY'][:17] == n.G['SLY'][:17] and bl(n) == bl(o) and n.G['SLN'] == 17, n.G['SLY'][16]); O('and its seconds', round(o.pages[-2][2] * G1, 1)); T('take less than half', n.pages[-2][2] < .5 * o.pages[-2][2], round(n.pages[-2][2] * G1, 1))
ev = [SK(5), P(1), SK(4), XY(68, 70), K(20), K(4), K(4)]; o, n = go(V, ev), go(N, ev); LS = {'Reveal LS': 'Reveal least-sq', 'Hide LS': 'Hide least-sq'}   # round 138: the button says the words; every other text of the page is as before
T('Guess and its handles as before, but for the words on its button', n.err is None and [[LS.get(i, i) for i in q] for _, q, _ in o.pages] == [q for _, q, _ in n.pages] and any('Reveal least-sq' in q for _, q, _ in n.pages) and not any('Reveal LS' in q or 'Hide LS' in q for _, q, _ in n.pages))
print('5. the label')
lb = lambda p, i=-1: [t for t in pg(p, i) if t.startswith(('Ans', 'SYN', 'Your', 'From'))]
ev = an(2) + [XY(150, 40), K(4)]; o, n = go(V, ev), go(N, ev); O('Anscombe 2 with 12 points', lb(o)); T('added', lb(n) == ['Anscombe (1973), set 2 of 4, changed'], lb(n))
n = go(N, an(2) + [K(50), K(8), K(8), K(4)]); T('moved, said once', lb(n) == ['Anscombe (1973), set 2 of 4, changed'], lb(n)); n = go(N, an(2) + [K(50), E, P('Delete'), K(4)]); T('deleted', 'changed' in lb(n)[0]); n = go(N, an(2) + [K(50), K(50), K(4)]); T('only looked at: as before', lb(n) == ['Anscombe (1973), set 2 of 4']); n = go(N, pts([(1, 1), (2, 2)]) + [K(4)]); T('"Your points" stays', lb(n) == ['Your points'])
n = go(N, [SK(5), P(1), XY(150, 40), SK(5), P(1), K(4)]); T('loaded again: the plain label', lb(n) == ['SYNTHETIC: x poverty %, y property crime /1,000'] and tw(lb(n)[0] + ', changed', 1) <= 312)
print('6. points exactly on a line, in 12-digit arithmetic')
cnt = [0, 0]; big = 0; tot = 0
qs = [Prog(f, prec=True) for f in (V, N)]
for q in qs: q.ns['f_SLINIT']()
for a, b_ in ((1, .5), (.3, 1.7), (2, -1 / 4), (100, 3.3), (0, .1)):
    for c3 in combinations(range(0, 11), 3):
        tot += 1
        for k, q in enumerate(qs):
            q.G['SLX'][:3] = list(c3); q.G['SLY'][:3] = [float('%.11e' % (a + b_ * z)) for z in c3]; q.G['SLN'] = 3; q.ns['f_SLFIT'](); cnt[k] += q.G['SLSEB'] > 0; big = max(big, abs(q.G['SLTV'])) if k == 0 else big
O('of %d exact lines, those that get a t-test (largest t %.0E)' % (tot, big), cnt[0]); T('none', cnt[1] == 0 and cnt[0] > 0, cnt[1])
bad = 0
for k in range(400):
    m = r.randint(4, 40); s_ = 10 ** r.uniform(-4, 1); l = [(round(r.uniform(-9999, 9999), 2), 0) for _ in range(m)]; l = [(x, round(500 + .7 * x + r.gauss(0, s_), 5)) for x, _ in l]
    for q in qs: q.G['SLX'][:m] = [z[0] for z in l]; q.G['SLY'][:m] = [z[1] for z in l]; q.G['SLN'] = m; q.ns['f_SLFIT']()
    bad += any(qs[0].G[v] != qs[1].G[v] for v in ('SLSSE', 'SLB1', 'SLTV', 'SLPV', 'SLR'))
T('400 real scatters, some of them very tight, keep every number', bad == 0, bad)
print('7. the numbers are the old ones')
bad = []
for d in [an(k) for k in (1, 2, 3, 4)] + [[SK(5), P(1)]]:
    a_, _ = inf(V, d); b_, _ = inf(N, d); bad += [] if [t for t in b_ if 'tends' not in t and 'clear straight' not in t] == a_ else [d]
    o, n = go(V, d + [E, P('Residuals'), K(50), K(4)]), go(N, d + [E, P('Residuals'), K(50), K(4)]); bad += [] if [nt(q) for _, q, _ in o.pages] == [nt(q) for _, q, _ in n.pages] and o.ret == n.ret else [d, 'pages']
T('five data sets: plot, residuals, inference page and returned text', not bad, bad or n.ret)
end()
