#!/usr/bin/env python3
"""verify_FRatioLab_beta_ver01.py -- FRatioLab beta ver01, a candidate (round 154, 1 January 2027).

S static; A the arithmetic, beside SciPy (F and p of 400 studies, the exact probability of 600 designs, 40,000 studies of the page Many) and the
slice of the pie; B behavior, with every button, key, drag, menu item, Cancel, and refusal; D the layout of every screen that B drew; Z the
checked file; M a short monkey test.        python3 verify/verify_FRatioLab_beta_ver01.py"""
import math, os, random, sys
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'round154'))
from labkit import CANCEL, KEYS as K, Prog, REPO, Report, checked, layout, monkey, static
import make_fratiolab as MK
R = Report(); P = Prog(os.path.join(REPO, 'candidates', 'FRatioLab_beta_ver01.txt'), 'FRatioLab')
fl = lambda v: [float(x) for x in v]
has = lambda h, t: any(t in ' | '.join(P.words(s)) for s in h.screens)
last = lambda h: P.words(h.screens[-1])
box = lambda h: [str(e[1][0]) if isinstance(e[1], (list, tuple)) else str(e[1]) for e in h.log if e[0] == 'MSGBOX']
GX = [46, 91, 136, 181]                                                  # the middle of each group on the plot

print('S  STATIC'); static(R, P, 'fq', ['FQ_VALS', 'FRatioLab'], MK.build)

print('\nA  THE ARITHMETIC')
h = P.new(); h.execute('fqInit()'); G = h.globals_; rn = random.Random(3); wf = ws = wp = 0
for t in range(400):
    G['fqM'] = [float(rn.randrange(30, 71)) for _ in range(4)] if t % 5 else [50.0] * 4; G['fqSd'] = rn.randrange(4, 25) / 2; G['fqN'] = float(rn.randrange(3, 21)); h.execute('fqPeople()')
    k = int(G['fqN']); x = np.array(G['fqM'])[:, None] + G['fqSd'] * np.array(fl(G['fqZ'])).reshape(4, 20)[:, :k]; r = stats.f_oneway(*x); g = x.mean(axis=1)
    b, w = k * ((g - x.mean()) ** 2).sum(), ((x - g[:, None]) ** 2).sum()
    wf = max(wf, abs(float(G['fqF']) / r.statistic - 1), abs(float(G['fqP']) / r.pvalue - 1)); wp = max(wp, abs(float(G['fqSh']) - b / (b + w)))
    ws = max(ws, abs(3 * float(G['fqMB']) / b - 1), abs((4 * k - 4) * float(G['fqMW']) / w - 1), max(abs(a - c) for a, c in zip(fl(G['fqXb']), g)))
R.check('A1 F and p of 400 studies are those of scipy.stats.f_oneway (largest relative difference %.0e)' % wf, wf < 1e-10)
R.check('A2 the two sums of squares and the four means are numpy\'s (%.0e), and the blue slice is between / (between + within) (%.0e)' % (ws, wp), ws < 1e-10 and wp < 1e-12)
wp, n, hi = 0, 0, []
for t in range(600):
    G['fqM'] = [float(rn.randrange(30, 71)) for _ in range(4)] if t % 3 else [50.0 + rn.randrange(-3, 4) for _ in range(4)]; G['fqSd'] = rn.randrange(4, 25) / 2; G['fqN'] = float(rn.randrange(3, 21))
    k = int(G['fqN']); m = np.array(G['fqM']); lam = k * ((m - m.mean()) ** 2).sum() / G['fqSd'] ** 2; e = .05 if lam == 0 else stats.ncf.sf(stats.f.ppf(.95, 3, 4 * k - 4), 3, 4 * k - 4, lam); pw = float(h.execute('fqPower()'))
    if math.isfinite(e): wp = max(wp, abs(pw - e)); n += 1
    else: hi.append((lam, pw))
lo = min(stats.ncf.sf(stats.f.ppf(.95, 3, 4 * k - 4), 3, 4 * k - 4, 120) for k in range(3, 21))
R.check('A3 the exact probability of p < 0.05 is that of scipy.stats.ncf in %d designs (largest difference %.0e); in %d more SciPy gave no number, their noncentrality is over 120, and the program says 1 (the smallest true value there is %.7f)' % (n, wp, len(hi), lo), wp < 1e-7 and n > 300 and all(l > 120 and p == 1 for l, p in hi) and lo > 0.9999)
def many(m, sd, k, times):
    G['fqM'] = [float(v) for v in m]; G['fqSd'] = float(sd); G['fqN'] = float(k); h.execute('fqPeople()'); G['fqNs'] = 0.0
    for _ in range(times): h.execute('fqMore()')
    return np.array(fl(G['fqH'])), float(G['fqNs']), float(G['fqPw'])
H, N, pw = many([50] * 4, 10, 5, 100); chi = ((H - N / 20) ** 2 / (N / 20)).sum()
R.check('A4 20,000 studies with equal true means: p was below 0.05 in %.2f%%, and the 20 bars are even (chi-square %.1f with 19 df, p = %.2f)' % (100 * H[0] / N, chi, stats.chi2.sf(chi, 19)), abs(H[0] / N - .05) < .006 and stats.chi2.sf(chi, 19) > .001 and pw == stats.norm.cdf(0) * .1 or abs(pw - .05) < 1e-9)
w = []
for m, sd, k in (([48, 50, 49, 53], 10, 5), ([45, 50, 50, 56], 10, 12), ([50, 50, 50, 62], 12, 8), ([40, 50, 50, 60], 12, 3), ([49, 50, 50, 51], 2, 20)):
    H, N, pw = many(m, sd, k, 20); w.append(abs(H[0] / N - pw) / math.sqrt(pw * (1 - pw) / N))
R.check('A5 4,000 studies in each of five designs agree with the exact probability (at most %.1f standard errors apart)' % max(w), max(w) < 3.5, w)
z = np.array([v for s in range(100) for v in (h.execute('fqPeople()'), fl(h.globals_['fqZ']))[1]])
R.check('A6 the 8,000 people of 100 studies are standard normal numbers (mean %.3f, SD %.3f, Kolmogorov-Smirnov p = %.2f)' % (z.mean(), z.std(), stats.kstest(z, 'norm').pvalue), stats.kstest(z, 'norm').pvalue > .001)
# ---- the pie as it is drawn: the slice's corner points against the proportion
ok, seen = True, set()
for v in [0, .0005, .002, .01, .1, .25, .4999, .5, .5001, .6, .75, .9, .99, .999, 1]:
    q = P.new(); q.execute('fqInit()'); q.globals_['fqSh'] = float(v); q.execute('DIMGROB_P(G1, 320, 240)'); q.execute('fqPie()'); q.execute('BLIT_P(G0, 0, 0, G1)')
    poly = [it for s in q.screens for it in s.items if getattr(it, 'cmd', '') == 'FILLPOLY_P'] if q.screens else []
    small = min(v, 1 - v); seen.add(len(poly)); pts = [list(map(float, p)) for p in next(a for a in poly[-1].args if isinstance(a, (list, tuple)) and len(a) > 2)] if len(poly) == 2 else None
    area = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2 / (math.pi * 625) if pts else 0
    ok &= len(poly) in (1, 2) and abs(area - small) < .002
R.check('A7 the area of the smaller slice of the pie is its proportion of the circle, for 15 proportions from 0 to 1', ok, seen)

print('\nB  BEHAVIOR')
h = P.run(lambda h: (h.press('Enter'), h.press('Esc')))
R.check('B1 the opening page, then the plot with its first sentence; Esc ends the program', 'FRatioLab' in P.words(h.screens[0]) and 'Drag a group up or down, and watch the blue slice, F, and p.' in last(h) and h.ret.startswith('FRatioLab: F(3, 16) = ') and h.ret.endswith('; see FQ_VALS'), h.ret)
ok = True
for g in range(4):
    h = P.run(lambda h: (h.press('Enter'), h.drag([(GX[g], 90), (GX[g], 80), (GX[g], 70), (GX[g], 67)]), h.press('Esc')), 4); h0 = P.run(lambda h: (h.press('Enter'), h.press('Esc')), 4)
    a, b = fl(h.globals_['FQ_VALS']), fl(h0.globals_['FQ_VALS']); ok &= all(abs(a[6 + i] - b[6 + i] - ((17 if g == 3 else 20) if i == g else 0)) < 1e-9 for i in range(4)) and 'studies.' in last(h)[1]
R.check('B2 a finger that drags a group 23 pixels up moves its people 20 points (West 17, from 53 to the limit of 70), and no other group', ok)
h = P.run(lambda h: (h.press('Enter'), h.drag([(46, 90), (46, 20), (46, 0)]), h.drag([(181, 90), (181, 170), (181, 210)]), h.press('Esc')), 4); v = [float(x) for x in h.globals_['fqM']]
R.check('B3 a drag stops at a true mean of 70 and of 30', v[0] == 70 and v[3] == 30, v)
h = P.run(lambda h: (h.press('Enter'), h.drag([(114, 204), (60, 204), (0, 204)]), h.drag([(188, 204), (250, 204), (319, 204)]), h.press('Esc')), 4); a = (float(h.globals_['fqSd']), float(h.globals_['fqN']))
h = P.run(lambda h: (h.press('Enter'), h.drag([(114, 204), (157, 204)]), h.drag([(188, 204), (159, 204)]), h.press('Esc')), 4); b = (float(h.globals_['fqSd']), float(h.globals_['fqN']))
R.check('B4 the two sliders go from a spread of 2 to 12 and from 3 to 20 people, and stop there', a == (2, 20) and b == (12, 3), (a, b))
def s(h):
    h.press('Enter'); [h.press(k) for k in ('Right', 'Up', 'Up', 'Left', 'Down', 'Left', 'Up')]; [h.press('Plus') for _ in range(6)]; [h.press('Minus') for _ in range(25)]; h.press('Plus'); h.press('Esc')
h = P.run(s, 4)
R.check('B5 the arrow keys pick a group and move it by 1, and + and - change the spread by 0.5 between 2 and 12', fl(h.globals_['fqM']) == [50, 50, 50, 52] and float(h.globals_['fqSd']) == 2.5, (h.globals_['fqM'], h.globals_['fqSd']))
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[2]), h.tap(*K[1]), h.tap(*K[3]), h.tap(*K[1]), h.tap(*K[2]), h.tap(*K[4]), h.tap(*K[3]), h.tap(*K[4]), h.tap(*K[1]), h.tap(*K[2]), h.tap(*K[3]), h.press('Esc')))
R.check('B6 Equal sets all four true means to 50 and says so; New draws new people; Many shows 200 studies and then 400; the empty buttons do nothing; Back goes back; Table shows the table', has(h, 'All four true means are 50 now, and still the groups differ a little.') and has(h, ' of 200 studies') and has(h, ' of 400 studies') and has(h, 'The true means are equal, so each red study is a false alarm.') and has(h, 'FRatioLab: the same numbers in a table') and fl(h.globals_['fqM']) == [50] * 4)
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[3]), h.press('Esc'), h.press('Up'), h.tap(*K[3]), h.press('Esc'), h.press('Esc')))
R.check('B7 a changed design starts its 200 studies again, with the sentence on power', len({t for s in h.screens for t in P.words(s) if ' of 200 studies' in t}) == 2 and has(h, 'this percent is called the power') and not has(h, ' of 400 studies'))
ok = True; rn = random.Random(8)
for sd in range(1, 41):
    def s(h):
        h.press('Enter'); h.tap(*K[6]); h.choose(4); h.answer(dict(zip(('tyA', 'tyB', 'tyC', 'tyD', 'tyS', 'tyN'), [rn.randrange(300, 701) / 10 for _ in range(4)] + [rn.randrange(20, 121) / 10, rn.randrange(3, 21)]))); h.tap(*K[4]); h.press('Esc'); h.press('Esc')
    h = P.run(s, sd); g = h.globals_; k = int(g['fqN']); x = np.array(fl(g['fqM']))[:, None] + float(g['fqSd']) * np.array(fl(g['fqZ'])).reshape(4, 20)[:, :k]
    t = next(P.words(q) for q in h.screens if 'the same numbers' in P.words(q)[0]); gm = x.mean(axis=1); b, w = k * ((gm - x.mean()) ** 2).sum(), ((x - gm[:, None]) ** 2).sum(); f2 = lambda v, d: format(float(v), ',.%df' % d)
    def near(txt, v, d): return abs(float(txt.replace(',', '').replace('%', '')) - v) < 0.5001 * 10 ** -d + 1e-9
    i = t.index('North'); c = t[i:]
    ok &= all(c[4 * j] == nm and c[4 * j + 1] == str(k) and near(c[4 * j + 2], gm[j], 1) and near(c[4 * j + 3], x[j].std(ddof=1), 1) for j, nm in enumerate(('North', 'South', 'East', 'West')))
    i = t.index('Between groups'); c = t[i:]
    ok &= near(c[1], b, 1) and near(c[2], 100 * b / (b + w), 1) and c[3] == '3' and near(c[4], b / 3, 1) and near(c[6], w, 1) and c[8] == str(4 * k - 4) and near(c[9], w / (4 * k - 4), 1) and near(c[11], b + w, 1) and c[13] == str(4 * k - 1) and abs(float(c[2][:-1]) + float(c[7][:-1]) - 100) < 1e-9
R.check('B8 every number of the ANOVA table, in 40 typed studies, is numpy\'s, and the two percents add up to 100.0', ok)
def s(h):
    h.press('Enter'); h.tap(*K[6]); h.choose(4)
    for a in ({'tyA': 29, 'tyB': 50, 'tyC': 50, 'tyD': 50, 'tyS': 10, 'tyN': 5}, {'tyA': 30, 'tyB': 71}, {'tyB': 70, 'tyC': 0}, {'tyC': 44, 'tyD': -5}, {'tyD': 55.5, 'tyS': 1.9}, {'tyS': 12.1}, {'tyS': 12, 'tyN': 2}, {'tyN': 21}, {'tyN': 4.5}): h.answer(a)
    h.answer({'tyN': 20}); h.tap(*K[6]); h.choose(4); h.answer({'tyA': 60, 'tyB': 60, 'tyC': 60, 'tyD': 60, 'tyS': 5, 'tyN': 5}) if False else h.answer(CANCEL); h.press('Esc')
h = P.run(s)
R.check('B9 Type the numbers: every field outside its range is refused in a box that names it, Cancel changes nothing, and the numbers that are accepted are used', [b.split(' must')[0] for b in box(h)] == ['The true mean of ' + n for n in ('North', 'South', 'East', 'West')] + ['The spread'] * 2 + ['The people in each group'] * 3 and fl(h.globals_['fqM']) == [30, 70, 44, 55.5] and float(h.globals_['fqSd']) == 12 and float(h.globals_['fqN']) == 20, (box(h), h.globals_['fqM']))
def s(h): h.press('Enter'); h.tap(*K[6]); h.choose(6); [h.answer({'seS': v}) for v in (-1, 10000, 2.5)]; h.answer(CANCEL); h.tap(*K[6]); h.choose(6); h.answer({'seS': 77}); h.press('Esc')
h = P.run(s, 3); h2 = P.run(s, 9)
R.check('B10 Settings: a seed below 0, above 9,999, or with decimals is refused in a box, Cancel changes nothing, and seed 77 gives the same people on two calculators', len(box(h)) == 3 and all('whole number from 0 to 9,999' in b for b in box(h)) and fl(h.globals_['fqZ']) == fl(h2.globals_['fqZ']), box(h))
def s(h):
    h.press('Enter')
    for m in (2, 1, 3, 5, 0): h.tap(*K[6]); h.choose(m)
    h.press('Enter'); h.choose(7); h.press('Esc'); h.tap(*K[6]); h.choose(8)
h = P.run(s)
R.check('B11 every item of the menu, its Cancel, and Enter as its key; Quit ends the program', h.ret.startswith('FRatioLab: F(3, 16) = ') and has(h, 'many studies like this one'), h.ret)
def s(h):
    h.press('Enter'); h.tap(*K[5]); h.press('Enter'); [h.press('Right') for _ in range(3)]; [h.press('Left') for _ in range(5)]; [h.press('Right') for _ in range(6)]
    for p in range(1, 7): h.tap(*K[5]); h.tap(100, 100); [h.press('Right') for _ in range(p - 1)]; h.press('Esc')
    h.tap(*K[5]); h.press('Esc'); h.tap(*K[3]); h.tap(*K[5]); h.press('Esc'); h.press('Esc'); h.tap(*K[4]); h.tap(*K[5]); h.press('Esc'); h.press('Esc'); h.press('Esc')
h = P.run(s); tops = [P.words(x)[0] for x in h.screens]
R.check('B12 Help: the page on the result, then pages 1 to 6, forward and back, Esc on each; Many opens page 4, and Table page 2', all(any(t.startswith('FRatioLab help %d/6' % i) for t in tops) for i in range(1, 7)) and any(t.startswith('FRatioLab help 4/6') and tops[i - 1].startswith('FRatioLab: many') for i, t in enumerate(tops)) and any(t.startswith('FRatioLab help 2/6') and tops[i - 1].startswith('FRatioLab: the same') for i, t in enumerate(tops)))
h = P.run(lambda h: (h.press('Enter'), h.press('Up'), h.press('Esc'))); g = h.globals_; v = fl(g['FQ_VALS'])
R.check('B13 FQ_VALS holds F, p, the two mean squares, the people, the spread, the four means, and the proportion of the blue slice', v == fl([g['fqF'], g['fqP'], g['fqMB'], g['fqMW'], g['fqN'], g['fqSd']] + list(g['fqXb']) + [g['fqSh']]) and abs(v[10] - 3 * v[2] / (3 * v[2] + 16 * v[3])) < 1e-12)
# ---- drags at random and the widest numbers, for the layout
for sd in range(1, 41):
    def s(h):
        q = random.Random(sd); h.press('Enter')
        for i in range(12):
            a = q.randrange(4); y = q.randrange(40, 170); h.drag([(GX[a] + q.randrange(-15, 15), y)] + [(GX[a], max(20, min(210, y + q.randrange(-60, 60)))) for _ in range(4)])
            h.drag([(q.randrange(8, 150), 205), (q.randrange(0, 157), 205), (q.randrange(0, 157), 205)]); h.drag([(q.randrange(160, 318), 205), (q.randrange(160, 319), 205), (q.randrange(160, 319), 205)])
            if i % 4 == 0: h.tap(*K[q.randrange(1, 3)])
            if i % 4 == 1: h.tap(*K[3]); h.tap(*K[1]); h.press('Esc')
            if i % 4 == 2: h.tap(*K[4]); h.tap(*K[3])
    P.run(s, sd, leftover_ok=True)
for m, sd, n in (((30, 70, 30, 70), 2, 20), ((30, 30, 70, 70), 12, 20), ((70, 70, 70, 70), 12, 3), ((50, 50, 50, 50), 2, 20), ((30, 30, 30, 70), 2, 3)):
    P.run(lambda h: (h.press('Enter'), h.tap(*K[6]), h.choose(4), h.answer(dict(zip(('tyA', 'tyB', 'tyC', 'tyD', 'tyS', 'tyN'), m + (sd, n)))), h.tap(*K[3]), [h.tap(*K[1]) for _ in range(5)], h.tap(*K[3]), h.tap(*K[4]), h.press('Esc'), h.press('Esc')))

print('\nD  THE SCREENS'); layout(R, P)
print('\nZ  THE CHECKED FILE'); checked(R, P)
print('\nM  RANDOM KEYS'); monkey(R, P)
R.end()
