"""test_TDist3D.py -- the four-point standard (verify/standard/README.md) for TDist3D. Reference: the t density from lgamma, its area by Simpson's rule after t = tan(u) * sqrt(nu), the critical value by halving."""
from kit_number import *
L = Lab('programs/TDist3D_beta_ver10.txt', 'TDIST3D'); GO = [K(1)]; END = [K(4)]; SH = [0]
def counted(f, *a): SH[0] += 1; return f(*a)
L.wrap('tdShow', counted)
def run(ev, **k): SH[0] = 0; return L.run(GO + ev + k.pop('end', END), tmax=k.pop('tmax', 40), **k)
def dens(t, v): return math.exp(math.lgamma((v + 1) / 2) - math.lgamma(v / 2) - (v + 1) / 2 * math.log1p(t * t / v)) / (v * math.pi) ** .5
def tails(t, v):
    "P(|T| > t): with T = sqrt(v) tan(u) the density in u is proportional to cos(u) ** (v - 1); near the end w = (pi/2 - u) ** v takes the spike out for v < 1; from v = 3 on, one minus the area between -t and t"
    if v >= 3: n = 2000; h = t / n; return 1 - 2 * h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * dens(i * h, v) for i in range(n + 1))
    a = math.atan(v ** .5 / t); c = math.exp(math.lgamma((v + 1) / 2) - math.lgamma(v / 2)) / math.pi ** .5; n = 4000; h = a ** v / n
    g = lambda w: (math.sin(w ** (1 / v)) / w ** (1 / v)) ** (v - 1) / v if w > 0 else 1 / v
    return 2 * c * h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * g(i * h) for i in range(n + 1))
def crit(v):
    a, b = 1.9, (400. if v < 3 else 4.)
    for _ in range(60): m = (a * b) ** .5; a, b = (m, b) if tails(m, v) > .05 else (a, m)
    return m
for v, w in ((.5, 164.558), (1, 12.706), (3, 3.182), (30, 2.042)): C.ok('the reference itself: t crit at ν = %s is the %s of the tables' % (v, w), abs(crit(v) - w) < .0006, crit(v))
def judge(name, r, v, slice_=True):
    if r.err or r.left: return C.ok(name, False, (r.err, r.left, r.msgs))
    T = last(r); p = tails(2, v); s = ('%.2f' % v).rstrip('0').rstrip('.') if v < 1000 else '1,000'
    want = ['ν = ' + s, 'peak ' + fx(dens(0, v), 3), 't crit ' + fx(crit(v), 3) + ' (z 1.960)', 'beyond ±2: ' + fx(p, 3) + ' (z 0.046)', 'ν = %s: %s%% of t-values fall beyond ±2 (normal curve: 4.6%%).' % (s, fx(100 * p, 1))]
    C.ok(name, all(w in T for w in want) and abs(r.G['TD_NU'] - v) < 1e-9, [w for w in want if w not in T] or '')
SETN = lambda v: [K(30), P(1), F(v)]
LAD = [.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50, 100, 1000]
for v in LAD + [.51, .99, 7.13, 9.99, 10.01, 23.47, 187, 999.99]: judge('ν = %s typed' % v, run(SETN(v)), v)
for v, tc, p2 in ((.5, 164.5576735, .445514890), (.51, 148.1045420, None), (.75, 28.7463855, None), (.99, 13.0135480, .297117934), (1, 12.7062047, .295167235)):
    r = run(SETN(v)); C.ok('ν = %s, where the calculator\'s STUDENT_CDF and STUDENT_ICDF give an error below 1: t crit as R\'s qt(.975, ν)' % v, not r.err and abs(r.G['TDSCR'] / tc - 1) < 1e-7 and (p2 is None or abs(r.G['TDSP2'] - p2) < 1e-8), (r.err, r.G['TDSCR'], r.G['TDSP2']))
r = run(SETN(7.126)); judge('7.126 typed is kept as 7.13', r, 7.13)
r = run([S(2)] * 11); judge('ν+ eleven times from 3: 1,000', r, 1000); r = run([S(2)] * 12); C.ok('and it says that it stops there', 'ν stops at 1,000 here' in last(r))
r = run([K(45)] * 5); judge('the minus key five times: 0.5', r, .5); r = run([K(45)] * 6); C.ok('and it says that it stops there', 'ν stops at 0.5 here' in last(r))
for v in (.4, .499, 0, -3, 1000.01, 1e99, -1e99):
    r = run(SETN(v)); C.ok('ν = %s: refused in words, ν stays 3' % v, not r.err and not r.left and len(r.msgs) == 1 and r.msgs[0].startswith('Enter \u03bd from 0.5 to 1,000.') and 'decimals' not in r.msgs[0] and r.G['TD_NU'] == 3, (r.err, r.msgs))
r = run(SETN([4, 6])); C.ok('a list is not taken', not r.err and r.msgs[:1] == ['(field refused a list)'] and r.G['TD_NU'] == 3, r.msgs)
r = run([K(30), P(1), CANCEL]); judge('the form left with Esc: nothing changed', r, 3)
# the heights that the pictures are drawn from
r = run([S(3)]); G = L.p.G; nv = [.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]
C.ok('275 heights of the surface', all(abs(G['TDZ'][25 * j + i] - dens(-6 + i / 2, v)) < 1e-9 for j, v in enumerate(nv) for i in range(25)))
C.ok('1,496 heights of the Curves view, and the normal curve', all(abs(G['TDCV'][136 * j + i] - dens((30 + 2 * i - 165) / 27, v)) < 1e-9 for j, v in enumerate(nv) for i in range(136)) and all(abs(G['TDCN'][i] - math.exp(-((30 + 2 * i - 165) / 27) ** 2 / 2) / (2 * math.pi) ** .5) < 1e-9 for i in range(136)))
# drawing only after a change; the Curves view kept in G2 is the same picture
for w, ev, n in (('surface', [K(33)] * 4 + [TAP(100, 100)], 1), ('curves', [S(3)] + [K(33), K(7), K(8), TAP(5, 5)], 2)):
    r = run(ev); C.ok('%s: keys and taps without a job draw nothing' % w, not r.err and not r.left and SH[0] == n, SH[0])
r = run([S(3), S(2), S(1)]); p = pages(r); a, b = (sorted(txt(r, p[i])) for i in (-3, -1)); C.ok('Curves: the first picture and a later one carry the same words', a == b, (a, b))
r = run([S(3), S(3), S(3), S(4)]); C.ok('Curves with the slice off: its own two lines', not r.err and 'Small ν: low peak, heavy tails. By ν = 30, close to normal.' in last(r))
r = run([S(4)]); C.ok('surface with the slice off', 'Each line across is one t-curve; ν is its degrees of freedom.' in last(r) and not any('peak' in x and 'low' not in x for x in last(r)))
r = run([S(4), S(2)]); judge('ν+ brings the slice back', r, 4)
r = run(SETN(15)); C.ok('ν past 10: the page says where the curve is', 'It lies beyond ν = 10, off the surface. Curves shows it.' in last(r))
for i, v in enumerate(nv[:8]):
    y = 182 - dens(0, v) * 305; r = run([S(3), TAP(165, y)]); judge('Curves: a tap on the top of ν = %s' % v, r, v)
# every angle: the words stay whole and apart from each other
bad = []; deg = set()
for t in range(8):
    r = run([K(12)] * 2 + [K(2)] * t + [K(8)] * 36, tmax=60)
    if r.err or r.left: bad.append(r.err)
    for i in pages(r)[t + 3:]:
        T = txt(r, i); m = [re.fullmatch(r'Turned (\d+)°, seen from (\d+)° up', x) for x in T]; deg |= {x.groups() for x in m if x}
        if not {'ν = 3', 'peak 0.368', 't crit 3.182 (z 1.960)', 'N(0,1), ν = ∞'} <= set(T): bad.append(T)
C.ok('36 turns at 8 heights of the eye: all words there every time', not bad and len(deg) == 288, (len(deg), bad[:1]))
r = run([K(7)] * 5 + [K(2)] * 9); C.ok('Left five times, Up nine times: 345° and 80°, the end', 'Turned 345°, seen from 80° up' in last(r)); r = run([K(7), K(2), S(5)]); C.ok('Reset', 'Turned 35°, seen from 30° up' in last(r))
# a finger turns it; the grid is coarse meanwhile and fine after the lift
path = []; on = [0]; m0 = L.p.mouse; g0 = L.p.getkey; seen = []
def mouse():
    if on[0] and path: x, y = path.pop(0); return [[x, y, x, y, 0], []]
    m = m0(); on[0] = 1 if m[0] else 0; return m
L.p.mouse = mouse; L.p.getkey = lambda: -1 if on[0] else g0()
def d3(f, *a): x = f(*a); seen.append((L.p.G['TDDRAG'], [t[1] for t in visible(L.p.cur['G1'])])); return x
L.wrap('tdDraw3D', d3)
path[:] = [(150 + 10 * i, 100 + 5 * i) for i in range(1, 6)]; r = run([TAP(150, 100)]); on[0] = 0
C.ok('a drag of 50 right and 25 down: 30° round, 15° up, then the full picture', not r.err and not path and 'Turned 65°, seen from 45° up' in last(r) and seen[-1][0] == 0 and any(d and '13×6 while dragging' in t for d, t in seen), (r.err, last(r)[-6:]))
path[:] = [(152, 101), (154, 103)]; n = len(seen); r = run([TAP(150, 100)]); on[0] = 0; C.ok('a small movement is a tap: nothing turns, nothing is drawn', len(seen) == n + 1 and 'Turned 35°, seen from 30° up' in last(r), len(seen) - n)
L.p.mouse = m0; L.p.getkey = g0
# menu, timing, help, opening, end
r = run([K(8), K(30), P(6)]); C.ok('Frame timing: three times, and the surface as it was', not r.err and not r.left and '3-D frame:' in r.msgs[0] and 'Turned 45°, seen from 30° up' in last(r), r.msgs)
r = run([S(3), K(30), P(6)]); C.ok('Frame timing from Curves comes back to Curves', not r.err and '±1.96' in last(r))
r = run([K(30), P(7)] + [K(1)] * 6 + [K(30), P(7), K(4), K(30), P(8)], end=[]); C.ok('help: six pages, Esc leaves, Quit ends', not r.err and not r.left and r.ended and has(r, 'help 6/6', 'Density: the height of a curve', 'Biometrika 6 (1908)', 'TDist3D beta ver10'), (r.err, r.left))
for i, v in enumerate((1, 2, 5, 10, 30)):
    row = '%s|%s|%s|%s' % (v, fx(dens(0, v), 3), fx(crit(v), 3), fx(tails(2, v), 3)); C.ok('help 2, row ν = %d' % v, any('|'.join(x.split()) == row for j in pages(r) for x in txt(r, j)), row)
r = L.run([K(1), K(4)]); C.ok('the opening page: what it is for, what to do first, the version', has(r, 'Tap the ν− or the ν+ button to move the red slice.', 'How does the cutoff for a t-test change with degrees of', 'Press any key or tap the screen to start.', 'TDist3D beta ver10'))
C.ok('Home gets the summary', r.ret == 'TDist3D: ν = 3, t crit 3.182, P(|t| > 2) = 0.139; ν in TD_NU', r.ret)
layout(L); C.end()
