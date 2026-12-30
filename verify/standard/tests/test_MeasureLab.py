"""test_MeasureLab.py -- the four-point standard (verify/standard/README.md) for MeasureLab. References: the middle, the spread and every r worked out again from the points that the program keeps; reliability as a proportion of the variance from the two lists; the rule r = true r x reliability."""
import statistics as st
from kit_number import *
L = Lab('programs/MeasureLab_beta_ver06.txt', 'MEASURELAB'); D = S; E_ = K(4); DR = {}; ORD = []
def tick(k): return lambda f, *a: (DR.__setitem__(k, DR.get(k, 0) + 1), ORD.append((k,) + a), f(*a))[2]
for k in ('zqDraw', 'zqNoiseDraw', 'zqStart', 'zqBusy', 'zqWelcome'): L.wrap(k, tick(k))
def run(ev, end=(E_,), **k): DR.clear(); ORD.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def A(v): return TAP(152 + 6 * v, 50)                       # the aim, in tenths of a ring
def SP(v): return TAP(round(152 + (v - 1) * 150 / 14), 77)  # the spread, in tenths
def TR(v): return TAP(round(152 + v / .6), 50)              # the true r, in hundredths
def RE(v): return TAP(round(152 + (v - 10) / .6), 77)       # the reliability, in hundredths
def fl(v): return [float(x) for x in v]
def corr(a, b): m, n = st.mean(a), st.mean(b); return sum((x - m) * (y - n) for x, y in zip(a, b)) / math.sqrt(sum((x - m) ** 2 for x in a) * sum((y - n) ** 2 for y in b))
yn = lambda v: 'yes' if v else 'no'
print('1. The target: the verdicts and the numbers from the shots')
def target(name, r, d, s, note='Drag the two sliders.  Tap Noise to see what a poor measure costs.', i=-1):
    if bad(r): return C.ok(name, False, bad(r))
    T = txt(r, pages(r)[i]); x, y = fl(r.G['ZQSX']), fl(r.G['ZQSY']); q = []; rel, val = s <= 5, d <= 3; va = 'only on average' if val and not rel else yn(val)
    if len(x) != 20 or abs(math.hypot(st.mean(x), st.mean(y)) - d / 10) > 1e-9 or abs(st.stdev(x) - s / 10) > 1e-9 or abs(st.stdev(y) - s / 10) > 1e-9 or abs(corr(x, y)) > 1e-9: q.append('shots')
    for t in ('Aim off the bullseye: %s rings' % fx(d / 10, 1), 'Spread of the shots: %s rings' % fx(s / 10, 1), 'Reliable: ' + yn(rel), 'Valid: ' + va, note): t in T or q.append(t)
    w = ' '.join(T); a = {(1, 1): 'The measure is reliable and valid', (1, 0): 'The measure is reliable and not valid', (0, 1): 'The measure is right only on average', (0, 0): 'The measure is neither reliable nor valid'}[(rel, val)]
    if a not in w: q.append(a)
    v = fl(r.G['MS_VALS'])
    if v[:4] != [d / 10, s / 10, rel, val] or len(v) != 7: q.append(v)
    if not r.ret.startswith('MeasureLab: reliable %s, valid %s; true r ' % (yn(rel), va)): q.append(r.ret)
    return C.ok(name, not q, (q, T) if q else '')
target('the start: reliable, not valid', run([]), 15, 5)
for d, s in ((0, 1), (0, 5), (3, 5), (3, 6), (4, 5), (4, 6), (0, 15), (25, 15), (25, 1), (12, 9)): target('aim %.1f, spread %.1f' % (d / 10, s / 10), run([A(d), SP(s)]), d, s)
target('a finger past the left ends', run([TAP(143, 50), TAP(143, 77)]), 0, 1); target('a finger past the right ends', run([TAP(318, 50), TAP(318, 77)]), 25, 15)
r = run([D(1)]); target('New: twenty other shots, the sliders stay', r, 15, 5, 'Twenty new shots.'); C.ok('  they are others', fl(r.G['ZQSX']) != fl(run([]).G['ZQSX']))
print('2. Noise: the r of the true scores and the r as measured')
def noise(name, ev, p, R, view=0, note='Tap Seen and True to compare the two pictures.', **k):
    r = run([D(2)] + ev + [D(6)], **k)
    if bad(r): return C.ok(name, False, bad(r))
    T = txt(r, pages(r)[-2]); ax, ay, bx, by = (fl(r.G[g]) for g in ('ZQAX', 'ZQAY', 'ZQBX', 'ZQBY')); q = []; ro = p * R / 10000
    if len(ax) != 60 or abs(corr(ax, ay) - p / 100) > 1e-9 or abs(corr(bx, by) - ro) > 1e-9: q.append(('r', corr(ax, ay), corr(bx, by)))
    if abs(st.variance(ax) / st.variance(bx) - R / 100) > 1e-9: q.append(('variance', st.variance(ax) / st.variance(bx)))
    for t in ('True r: ' + fx(p / 100, 2), 'Reliability: ' + fx(R / 100, 2), 'r of the true scores: ' + fx(p / 100, 2), 'r as measured: ' + fx(ro, 2), ['Blue: the true scores.', 'Magenta: as measured.'][view], 'r is a correlation: 0 is no tie,', 'and 1 is a perfect tie.', note): t in T or q.append(t)
    w = ' '.join(T); X = {'eq': 'the true r times the reliability', 'one': 'A reliability of 1.00 means no noise at all', 'nil': 'is no tie to hide.'}; k = 'nil' if p == 0 else 'one' if R == 100 else 'eq'
    if [n for n, t in X.items() if t in w] != [k]: q.append((k, w))
    if k == 'eq' and not any(t.endswith('%s × %s%s%s.' % (fx(p / 100, 2), fx(R / 100, 2), ' = ' if p * R % 100 == 0 else ', about ', fx(ro, 2))) for t in T): q.append('product')
    return C.ok(name, not q, (q, T) if q else '')
noise('the start: 0.60 × 0.60 = 0.36', [], 60, 60); noise('Seen', [D(1)], 60, 60, 1); noise('Seen and True', [D(1), D(1)], 60, 60); noise('New people', [D(2)], 60, 60, note='Sixty new people.')
for p, R in ((55, 55), (90, 10), (90, 100), (0, 60), (0, 100), (50, 50), (1, 10), (37, 83), (90, 99)): noise('true r %.2f, reliability %.2f' % (p / 100, R / 100), [TR(p), RE(R)], p, R)
C.ok('at 0.60 the true part of the standard deviation is 0.77, not 0.60', fx(math.sqrt(.6), 2) == '0.77')
print('3. The order at the start, the seed, and unusual entries')
r = run([]); C.ok('the opening page stands before the numbers are made, and a box says so', [o[0] for o in ORD][:3] == ['zqWelcome', 'zqBusy', 'zqStart'], ORD[:4]); r = run([D(2), D(2), D(6)]); C.ok('New on the page of noise shows a box', DR['zqBusy'] == 2, DR)
SE = lambda v: [D(6), P(3), F(v)]; key = lambda r: (fl(r.G['ZQSX']), fl(r.G['ZQBX']))
a, b, c = run(SE(5)), run(SE(5), seed=9), run(SE(6)); target('seed 5', a, 15, 5, 'New shots and new people with the seed 5.'); C.ok('the same seed: the same shots and people; seed 6: others', key(a) == key(b) != key(c)); r = run(SE(5) + SE(0)); target('seed 0', r, 15, 5, 'New shots and new people, without a seed.'); C.ok('  seed 0 after a seed: other shots, not those that follow the seed', key(r) != key(a) and key(r) != key(run(SE(5) + SE(5))) and 'RANDSEED(1 + TICKS MOD 1000000)' in open(REPO + 'programs/MeasureLab_beta_ver06.txt', encoding='utf-8').read())
for v in (-1, 10000, 2.5, 1e12): r = run(SE(v) + [('form', [None]), CANCEL]); C.ok('the seed typed %s: refused, and the form comes back with it' % v, not bad(r) and len(r.msgs) == 2 and all('whole number from 0 to 9,999' in m for m in r.msgs) and r.G['ZQSEED'] == 0, (bad(r), r.msgs))
for v in (1, 9999): r = run(SE(v)); C.ok('the seed %d is taken' % v, not bad(r) and not r.msgs and r.G['ZQSEED'] == v)
r = run([D(6), P(3), ('form', [[1, 2]])]); C.ok('a list is not taken by the number field', not r.err, r.err); r = run([D(6), P(3), CANCEL]); C.ok('Cancel changes nothing', DR['zqStart'] == 1, bad(r))
r = run([K(33), K(42), TAP(60, 100), D(3), D(4), TAP(200, 180), K(33)]); C.ok('keys and taps without a job draw nothing on the target', not bad(r) and DR['zqDraw'] == 1, (bad(r), DR)); r = run([D(2), K(33), K(42), TAP(60, 100), D(3), D(4), K(33), D(6)]); C.ok('  nor on the page of noise', not bad(r) and DR['zqNoiseDraw'] == 1, (bad(r), DR))
L.p.withstale = True; r = run(SE(5)); C.ok('a key still down after the form does nothing', not bad(r) and DR['zqDraw'] == 2, (bad(r), DR)); L.p.withstale = False
print('4. Help and the layout')
r = run([D(6), P(4)] + [K(8)] * 4); H = [txt(r, i) for i in pages(r) if any('MeasureLab help' in t for t in txt(r, i))]; A_ = ' '.join(t for h in H for t in h)
C.ok('four help pages, in order', not bad(r) and [h[0].split(':')[0] for h in H] == ['MeasureLab help %d/4' % i for i in range(1, 5)], (bad(r), [h[0] for h in H]))
for w in ('the proportion of the variance of the measured scores that comes from the true scores', 'standard deviation squared', 'Valid: only on average', "only this program's choice", 'for both measures, the r as measured is 0.36', 'does not test a real measure', 'Not validated for forensic', 'The circles are 1, 2, and 3 rings'): C.ok('help says: ' + w, w in A_)
C.ok('help no longer calls reliability a proportion of the spread', 'proportion of the spread' not in A_)
r = run([D(2), D(5), K(7), E_, D(6)]); t = [txt(r, j)[0] for j in pages(r)]; C.ok('Help on the page of noise opens page 3, left goes back to 2', [x.split(':')[0] for x in t if 'help' in x] == ['MeasureLab help 3/4', 'MeasureLab help 2/4'], (bad(r), t)); r = run([D(5), E_]); C.ok('Help on the target opens page 1', any('help 1/4' in txt(r, j)[0] for j in pages(r)), bad(r))
T = txt(L.run([K(1), E_]), 0); C.ok('the opening page: what to do first, and the version', 'Can measurements agree closely and still miss the' in T and 'beta ver06' in T, T)
layout(L); C.end()
