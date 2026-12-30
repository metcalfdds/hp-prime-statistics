"""test_RegressLab.py -- round 105: RegressLab beta ver03 against beta ver02, one check for each fault that was fixed.  (Since round 107 the new file was beta ver04, and since round 129 it is beta ver05.)"""
from sess5 import *
V = old('programs/RegressLab_beta_ver02.txt'); N = new('programs/RegressLab_beta_ver08.txt')
class S(S):
    "MOUSE says that the finger is up after a tap; the words put straight on the screen are kept"
    def __init__(s, *a, **k): super().__init__(*a, **k); s.w_ = []; s.up = False
    def b_TEXTOUT_P(s, t, *a):
        if str(t).startswith('Working'): s.w_.append((t, s.nst))
        return super().b_TEXTOUT_P(t, *a)
def go(f, ev, **k): return S(f, ev, **k).go()
W = [K(20)]; PLUS, MINUS, E, X = K(50), K(45), K(30), K(4)
def secs(p): return [round(z[2] * G1, 2) for z in p.pages]
print('1. the advice of help page 3')
ev = W + [E, P('Help'), K(20), K(20), K(20), K(20), K(20), K(20), X]; o, n = go(V, ev), go(N, ev)
hp = lambda p, k: [q for _, q, _ in p.pages if q and 'help %d/' % k in q[0]][0]
O('help 3', [t for t in hp(o, 3) if 'earned nothing' in t or 'is enough' in t]); T('it says to look at the next degree too', any('Look at the next' in t for t in hp(n, 3)) and not any('is enough' in t for t in hp(n, 3)) and not widths(n), hp(n, 3)[4:9])
r = random.Random(1); xs = list(range(-6, 7)); ys = [round(x ** 3 / 20 - x / 2 + r.gauss(0, .1), 3) for x in xs]; pre = lambda s: s.H.update({'C1': [float(x) for x in xs], 'C2': ys})
n = go(N, W + [SK(1), P(1), P('C2'), P('C1'), SK(2), K(20), X], pre=pre); md = [q for _, q, _ in n.pages if q and q[0].startswith('Which degree')][0]; ab = [t for t in md if t.startswith('above')]
a = rr('{x=c(%s);y=c(%s);p=function(k)tail(summary(lm(y~poly(x,k,raw=TRUE)))$coefficients[,4],1);c(p(2),p(3))}' % (','.join(map(str, xs)), ','.join(map(str, ys))))
T('an S-shaped curve: the page has x^2 above %.4f and x^3 far below, as R' % a[0], ab[1] == 'above %.4f' % a[0] and ab[2] == 'above < 0.0001' and a[0] > .05 and a[1] < 1e-4, '%s | R %.4g, %.3g' % (ab[1:3], a[0], a[1]))
print('2. several predictors from the student\'s own lists')
D = {'C0': [1., 2, 3, 4, 5, 6, 7, 8], 'C1': [2., 1, 4, 3, 7, 5, 8, 6], 'C2': [5., 3, 8, 1, 9, 2, 7, 4], 'C3': [3.1, 4.2, 6.9, 7.1, 12.3, 10.8, 15.2, 13.9]}; pre = lambda s: s.H.update(D)
o = go(V, W + [SK(1), P(1), P('C3'), P('C0'), X], pre=pre); O('Data', [z for z in o.menus2[0][1]]); O('questions asked', [t for t, _ in o.menus2[1:]])
n = go(N, W + [SK(1), P(2), P('C3'), P('C0'), P('C1'), P('C2'), X], pre=pre); a = rr('coef(lm(c(%s)~c(%s)+c(%s)+c(%s)))' % tuple(','.join(map(str, D[k])) for k in ('C3', 'C0', 'C1', 'C2')))
T('Data offers both kinds', n.menus2[0][1] == ['My lists: a curve, one x', 'My lists: several predictors', 'An example'], n.menus2[0][1]); T('three predictors go in at once, with R\'s coefficients', n.G['RGMODE'] == 2 and max(abs(p - q) for p, q in zip(n.H.get('RG_B', n.G.get('RG_B')), a)) < 1e-8, ['%.5f' % z for z in a])
for ev, w in (([SK(1), P(2), P(0)], 'Cancel at y'), ([SK(1), P(2), P('C3'), P(0)], 'Cancel at the first predictor'), ([SK(1), P(0)], 'Cancel at Data')):
    n = go(N, W + ev + [X], pre=pre); T(w + ' leaves the curve as it was', n.G['RGMODE'] == 1 and n.G['RGN'] == 7 and pg(n)[0].startswith('A curve') and abs(n.G['RGR2'] - .9264) < 1e-4)
C = {'C0': [1., 1, 1, 1, 1], 'C1': [1., 2, 3, 4, 5]}; n = go(N, W + [SK(1), P(2), P('C1'), P('C0'), X], pre=lambda s: s.H.update(C)); T('a fit that cannot be made leaves the curve as it was', len(n.said) == 1 and 'Nothing was changed' in n.said[0] and n.G['RGMODE'] == 1 and abs(n.G['RGR2'] - .9264) < 1e-4, n.said)
n = go(N, W + [SK(1), P(3), P(2), X]); T('An example still loads one', 'stack' in n.G['RGYN'])
print('3. the ends of the marker\'s range')
r = random.Random(9); x = [8.3, 22.0] + [round(r.uniform(8.4, 21.9), 1) for _ in range(98)]; y = [round(3 + 2 * z + r.gauss(0, 2), 1) for z in x]; pre = lambda s: s.H.update({'C1': x, 'C2': y})
L = [SK(1), P(1), P('C2'), P('C1')]
o = go(V, W + L + [XY(250, 100), F(6.9), X], pre=pre); O('6.9 typed', o.said); n = go(N, W + L + [XY(250, 100), F(6.9), XY(250, 100), F(23.4), X], pre=pre); T('6.9 and 23.4 are taken', n.said == [] and abs(n.G['RGMK'] - n.G['RGX1']) < .05 and pg(n, -2)[-1] is not None, (n.G['RGX0'], n.G['RGX1'], n.G['RGMK']))
T('the form names the ends', n.forms2[0][1][1] == ['A value of x from 6.9 to 23.4'], n.forms2[0][1][1]); n = go(N, W + L + [XY(250, 100), F(6.8), X], pre=pre); T('6.8 is refused', n.said == ['The chart runs from 6.9 to 23.4, so the marker was not moved.'])
print('4. a word while a fit is made')
ev = W + [PLUS, PLUS, MINUS, X]; o, n = go(V, ev), go(N, ev); O('+, +, - on seven points (s, no word)', secs(o)[2:5]); T('"Working ..." comes up at each', len(n.w_) == 3 and not o.w_)
n = go(N, W + [E, P('Load an example'), P(3), E, P('Level'), P(3), E, P('A curve'), SK(2), XY(100, 100), X]); T('also for an example, a level, a change of kind, and a degree tapped on the Model page', len([t for t, _ in n.w_]) >= 4 and n.err is None, [t for t, _ in n.w_])
n = go(N, W + L + [X], pre=pre); T('and for the student\'s lists', [t for t, _ in n.w_] == ['Working: reading the lists', 'Working ...'])
print('5. View')
ev = W + [PLUS] * 4 + [SK(5), SK(5), SK(5), SK(5), X]; o, n = go(V, ev), go(N, ev); O('degree 5: residuals, fit, residuals, fit (s)', secs(o)[-4:]); T('under half the time once the bands are known', all(a < .5 * b for a, b in zip(secs(n)[-4:], secs(o)[-4:])), secs(n)[-4:])
# the words that the four-point standard changed, and y and the fit with a decimal more where the residual is small, are left out here;
# verify/standard/tests/test_RegressLab.py compares those with the right answers
# and so are the opening page's two lines about the examples and the help, which round 129 (HP's published examples) changed
NEWW = lambda t: re.match(r'(y|ŷ) -?[\d,.]+$|Each coefficient|Home keeps RG_B|Work with RG_B|equation shows four|Data takes your own lists|and six pages of help|of them from HP', str(t))
# round 133: the opening page has ChatGPT's first activity where its explanation stood, so that page is left out
sc = lambda p: [[i[:-1] if i[0] == 'T' else i for i in s if not (i[0] == 'T' and (NEWW(i[1]) or 'R²' in str(i[1]) or 'beta ver' in str(i[1])))] for s in p.scr if not any(i[0] == 'T' and i[1] == 'Press any key or tap the screen to begin.' for i in s)]
T('every picture is the old one', sc(o) == sc(n))
bad = []
for sd in range(1, 9):
    q = random.Random(sd); ev = W + [q.choice([PLUS, MINUS, SK(5), SK(5), K(7), K(8), [E, P('Level'), P(q.randint(1, 3))], [E, P('Load an example'), P(q.randint(1, 3))], [E, P('A curve')], [E, P('Several')], [SK(2), XY(100, 60 + 32 * q.randint(0, 2)), K(20)]]) for _ in range(12)] + [X]
    ev = [z for w in ev for z in (w if isinstance(w, list) else [w])]; o, n = go(V, ev), go(N, ev); assert o.err is None and n.err is None, (o.err, n.err)
    st = lambda p: [[i for i in s if 'Working' not in str(i[1]) and i[-1] != 'x'] for s in sc(p)]
    rm = lambda s: [i for i in s if not (i[0] == 'R' and i[1:5] == (46, 92, 196, 114))]
    if [rm(s) for s in st(o)] != [rm(s) for s in st(n)]: bad.append(sd)
T('8 random sessions of 12 actions: the same pictures, frame for frame', not bad, bad or '')
print('6. help pages 5 and 6'); ev = W + [E, P('Help'), K(20), K(20), K(20), K(20), K(20), K(20), X]; o, n = go(V, ev), go(N, ev); O('help 6', [t for t in hp(o, 6) if 'keeps its digits' in t]); T('no promise of digits', not any('keeps its digits' in t for t in hp(n, 6)), [t for t in hp(n, 6) if 'loses' in t]); O('help 5', hp(o, 5)[1]); T('"plausibly"', 'plausibly' in hp(n, 5)[1], hp(n, 5)[1])
print('7. R squared of the quintic')
ev = W + [PLUS] * 4 + [SK(2), K(20), E, P('Show'), K(20), X]; o, n = go(V, ev), go(N, ev); g = lambda p: sorted({t for _, q, _ in p.pages for t in q if 'R² ' in t and ('1.0000' in t or '> 0.9999' in t)}); a = rr('summary(lm(y~poly(x,5),data.frame(x=c(1000,800,600,450,300,200,100),y=c(573,534,495,451,395,337,253))))$r.squared')[0]
O('Galileo, degree 5', g(o)[:2] + [o.ret]); T('"> 0.9999" everywhere, as R has %.7f' % a, not any('1.0000' in t for t in g(n)) and 'R² > 0.9999' in g(n) and 'R² > 0.9999' in n.ret and a < 1, g(n) + [n.ret]); T('it fits', not widths(n), widths(n) or '')
n = go(N, W + [SK(1), P(1), P('C2'), P('C1'), PLUS, X], pre=lambda s: s.H.update({'C1': [1., 2, 3, 4, 5], 'C2': [1., 4, 9, 16, 25]})); T('a fit through every point keeps 1.0000', 'R² 1.0000' in n.ret and n.G['RGPERF'] == 1, n.ret)
print('8. the numbers are the old ones')
bad = []
for ev in ([PLUS, PLUS, SK(3), K(20), SK(4), K(20), SK(2), K(20)], [E, P('Load'), P(2), SK(3), K(20), SK(4), K(20), SK(2), K(20), E, P('Show'), K(20)], [E, P('Load'), P(3), SK(2), XY(100, 85), K(20), SK(3), K(20), SK(4), K(20)]):
    o, n = go(V, W + ev + [X]), go(N, W + ev + [X]); bad += [] if [[t for t in q if not NEWW(t)] for _, q, _ in o.pages[1:]] == [[t.replace('R² > 0.9999', 'R² 1.0000') for t in q if not NEWW(t)] for _, q, _ in n.pages[1:]] and o.ret == n.ret else [ev]
T('three examples: chart, coefficients, tails, model page, every number, returned text', not bad, bad or n.ret)
end()
