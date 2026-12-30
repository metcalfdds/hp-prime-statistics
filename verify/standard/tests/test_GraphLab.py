"""test_GraphLab.py -- the four-point standard (verify/standard/README.md) for GraphLab. References: every percent and both lie factors worked out again with exact fractions; the heights of the bars read from the drawing."""
from fractions import Fraction as Q
from kit_number import *
L = Lab('programs/GraphLab_beta_ver07.txt', 'GRAPHLAB'); D = S; E_ = K(4); DR = [0]
for k in ('vzDraw', 'vzPicDraw'): L.wrap(k, lambda f: DR.__setitem__(0, DR[0] + 1) or f())
def run(ev, end=(E_,), **k): DR[0] = 0; return L.run([K(1)] + ev + list(end), tmax=30, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
def fr(q, d): q = Q(q); s = int(abs(q) * 10 ** d + Q(1, 2)); return ('\u2212' if q < 0 else '') + '{:,.{}f}'.format(s / 10 ** d, d)
chg = lambda q, a, b: '%s%% %s' % (fr(q, 1), a) if q > 0 else '%s%% %s' % (fr(-q, 1), b) if q < 0 else 'the same'
def bars(v, ax): L.fresh(init='vzInit'); L.p.G.update(VZV2=v, VZAX=ax, VZPG=1); return [mi(t) for t in L.draw('vzDraw')]
def wantb(v, ax):
    w = ['The numbers: this year is %s.' % chg(Q(v - 1000, 10), 'more', 'less'), "The bars: this year's bar is %s." % chg(100 * Q(v - 1000, 1000 - ax), 'taller', 'shorter')]
    if v == 1000: w += ['The two numbers are equal, and so are the two bars.', 'The axis starts at 0, so the bars tell the truth.' if ax == 0 else 'With no change between the numbers, no bar can exaggerate.']
    else: w += ["Lie factor: %s (the bars' change / the numbers' change)." % fr(Q(1000, 1000 - ax), 2), 'The axis starts at 0, so the bars tell the truth.' if ax == 0 else 'The axis does not start at 0, so the bars exaggerate.']
    return w
print('1. The bars')
q = []; n = 0
for v in range(800, 1401, 10):
    for ax in range(0, min(1000, v) - 19, 20):
        T = bars(v, ax); n += 1; m = [w for w in wantb(v, ax) if w not in T]
        if m: q.append((v, ax, m, T))
C.ok('both percents, the lie factor and the last line for all %s places of the two sliders' % '{:,}'.format(n), not q, q[:2])
C.ok('the worst graph of 1,050: 5.0% more looks 250.0% taller, lie factor 50.00', "The bars: this year's bar is 250.0% taller." in bars(1050, 980) and "Lie factor: 50.00 (the bars' change / the numbers' change)." in bars(1050, 980))
C.ok('an axis from 20 is no honest graph: 1.02, not 1.0', "Lie factor: 1.02 (the bars' change / the numbers' change)." in bars(1050, 20))
print('2. The pictures')
q = []
for m in range(10, 31):
    for mode in (1, 2):
        L.fresh(init='vzInit'); L.p.G.update(VZR=m, VZMODE=mode, VZPG=2); T = [mi(t) for t in L.draw('vzPicDraw')]; x = Q(m, 10); side = float(x) if mode == 1 else float(x) ** .5; area = x * x if mode == 1 else x
        w = ['Its picture is %s times' % fx(side, 2), '%s times the area.' % fr(area, 2), 'The number: this year is %s.' % chg(100 * (x - 1), 'more', 'less'), 'The picture: its area is %s.' % chg(100 * (area - 1), 'more', 'less'), 'The two numbers are equal, and so are the two pictures.' if m == 10 else "Lie factor: %s (the area's change / the number's change)." % fr((area - 1) / (x - 1), 2)]
        s = float(L.f('vzSide')); q += [(m, mode, z, T) for z in w if z not in T] + ([(m, mode, 'side', s)] if abs(s - 24 * side) > .5 + 1e-9 else [])
C.ok('size, area, percents and lie factor for 21 numbers, by height and by area', not q, q[:2])
print('3. The sliders and the keys')
q = []
for y, key, lo, st, px in ((132, 'VZV2', 800, 10, 2.5), (150, 'VZAX', 0, 20, 150 / 49)):
    for i in (0, 1, 7, 30, 46):
        r = run([TAP(round(152 + px * i), y)]); g = float(r.G[key])
        if bad(r) or g != lo + st * i: q.append((key, i, g))
C.ok('a tap on each slider of the bars sets its number', not q, q)
r = run([TAP(302, 150), TAP(152, 132)]); C.ok('the axis is pulled down with this year: at most 20 below the smaller number', (r.G['VZV2'], r.G['VZAX']) == (800, 780) and not bad(r)); r = run([TAP(302, 150)]); C.ok('the axis stops at 980', r.G['VZAX'] == 980)
r = run([D(3), TAP(302, 150)], end=(E_, E_)); C.ok('3.0 times on the page of pictures; Esc goes to the bars, then ends', not bad(r) and r.G['VZR'] == 30 and r.ended); r = run([D(3), TAP(148, 150)], end=(E_, E_)); C.ok('1.0 times at the left end', r.G['VZR'] == 10 and has(r, 'The two numbers are equal, and so are the two pictures.'))
r = run([D(2), D(1)]); C.ok('Worst, then Honest', not bad(r) and has(r, 'The axis starts as high as this page allows: the bars exaggerate.', 'The axis starts at 0 again, so the bars tell the truth.') and r.G['VZAX'] == 0)
r = run([D(3), D(2), D(1), D(3)]); C.ok('Area, Height, Bars', not bad(r) and has(r, 'The pictures are scaled by their area.  Drag the green slider.', 'The pictures are scaled by their height.  Drag the green slider.') and r.G['VZPG'] == 1)
r = run([K(33), K(47), D(4), TAP(100, 80)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR[0] == 1, DR)
r = run([D(2), D(6), P(3)]); C.ok('Back to the start', not bad(r) and (r.G['VZV2'], r.G['VZAX'], r.G['VZR'], r.G['VZMODE']) == (1050, 0, 20, 1)); r = run([D(6), NOPICK, D(6), P(2), D(6), P(1)]); C.ok('the menu, left with Esc, and its two pages', not bad(r) and r.G['VZPG'] == 1)
print('4. Help, the end and the words')
for ev, p, e in (([], 1, 1), ([D(3)], 2, 2)): r = run(ev + [D(5), E_], end=(E_,) * e); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/3' % p))
r = run([D(5), K(8), K(8), K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/3', ' '.join(txt(r, i)[0] for i in pages(r))) == list('1232'))
C.ok('help 1: from 900 the bars are 100 and 150 units, 50% taller; help 2: 1.41', "The bars: this year's bar is 50.0% taller." in bars(1050, 900) and has(r, 'bars are 100 and 150 units tall', '1.41 times as tall'))
r = run([D(2)]); C.ok('the words of the end and GR_VALS', r.ret == 'GraphLab: axis from 980, lie factor 50.00; pictures, lie factor 3.00; see GR_VALS' and [float(x) for x in r.G['GR_VALS']] == [1050, 980, 50, 2, 1, 3], (r.ret, r.G['GR_VALS']))
r = run([TAP(202, 132)]); C.ok('with equal numbers there is no lie factor', r.ret == 'GraphLab: axis from 0, lie factor none; pictures, lie factor 3.00; see GR_VALS', r.ret); C.ok('the opening page: what to do, and not validated', has(r, 'Can the same burglary counts look like different', 'Teaching aid only. Not validated for clinical, forensic, or legal use.', 'Made-up numbers.'))
r = run([D(6), P(5)], end=()); C.ok('Quit in the menu', r.ended and not bad(r))
print('Round 127: the small faults of the Virtual Calculator check')
r = run([TAP(202, 132), D(2)]); C.ok('Worst with equal numbers: no bar exaggerates, and the page says so at once', has(r, 'The axis starts high, but equal numbers give equal bars.') and not has(r, 'the bars exaggerate'), last(r))
layout(L); C.end()
