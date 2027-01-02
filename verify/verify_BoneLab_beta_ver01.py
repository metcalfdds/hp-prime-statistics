#!/usr/bin/env python3
"""verify_BoneLab_beta_ver01.py -- BoneLab beta ver01, a candidate (round 155, 2 January 2027): S static, A the arithmetic beside numpy and SciPy, B behavior, D the screens, E what the Virtual Calculator asked for, Z the checked file, M random keys"""
import math, os, random, sys
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, 'round155'), os.path.join(HERE, 'round154')]
from labkit import CANCEL, KEYS as K, Prog, REPO, Report, checked, layout, monkey, static
import make_bonelab as MK
R = Report(); P = Prog(os.path.join(REPO, 'candidates', 'BoneLab_beta_ver01.txt'), 'BoneLab')
has = lambda h, t: any(t in ' | '.join(P.words(s)) for s in h.screens); last = lambda h: P.words(h.screens[-1]); fl = lambda v: [float(x) for x in v]
box = lambda h: [str(e[1][0]) if isinstance(e[1], (list, tuple)) else str(e[1]) for e in h.log if e[0] == 'MSGBOX']; X = lambda v: 16 + 12 * (v - 34); PX = lambda v: 24 + 8 * (v - 34); PY = lambda v: 188 - 6.46 * (v - 34)
print('S  STATIC'); static(R, P, 'bx', ['BX_VALS', 'BoneLab'], MK.build)
print('\nA  THE ARITHMETIC')
h = P.new(); h.execute('bxInit()'); G = h.globals_; XX = []; YY = []; ok = True; okb = True; okf = True; okc = True; rn = random.Random(3); res = []
def wrong(x, c, z=0): return int((x[:50] > c + z / 2).sum()), int((x[50:] < c - z / 2).sum()), int(((x >= c - z / 2) & (x <= c + z / 2)).sum())
for t in range(150):
    h.execute('bxPeople()'); x, y = np.array(fl(G['bxX'])), np.array(fl(G['bxY'])); XX.append(x); YY.append(y)
    for _ in range(4): G['bxCu'] = 34.25 + rn.randrange(48) / 2; G['bxZo'] = float(rn.randrange(9)); h.execute('bxCount()'); ok &= tuple(int(G[k]) for k in ('bxWm', 'bxMw', 'bxUn')) == wrong(x, float(G['bxCu']), float(G['bxZo'])) and int(G['bxW1']) == sum(wrong(x, float(G['bxCu']))[:2])
    h.execute('bxBest()'); z = float(G['bxZo']); m = min(sum(wrong(x, 34.25 + i / 2, z)[:2]) for i in range(48)); okb &= int(G['bxWm']) + int(G['bxMw']) == m
    F, M = np.c_[x[:50], y[:50]], np.c_[x[50:], y[50:]]; W = np.cov(F.T) + np.cov(M.T); w = np.linalg.solve(W, M.mean(0) - F.mean(0)); c = w @ (F.mean(0) + M.mean(0)) / 2; h.execute('bxFish()'); s = np.c_[x, y] @ w - c; e = int((s[:50] > 0).sum() + (s[50:] <= 0).sum()); okf &= int(G['bxW2']) == e
    k = np.array([fl(G['bxKx']), fl(G['bxKy'])]); okf &= abs(w @ k - c).max() < 1e-7 and 34 <= k.min() and k.max() <= 58; res.append((e, w, c))
    ok &= int(max(fl(G['bxHw']))) <= 50 and sum(fl(G['bxHw'])) == 50 and sum(fl(G['bxHm'])) == 50
XX, YY = np.array(XX), np.array(YY); f = [XX[:, :50].ravel(), YY[:, :50].ravel(), XX[:, 50:].ravel(), YY[:, 50:].ravel()]; n = len(f[0])
R.check('A1 15,000 people have the averages 42.2, 42.1, 48.4, and 49.0 mm, the SDs 2.3, 2.4, 2.7, and 2.9 mm, and a correlation of 0.7', all(abs(a.mean() - m) < 4 * s / math.sqrt(n) and abs(a.std() / s - 1) < .035 for a, m, s in zip(f, (42.2, 42.1, 48.4, 49), (2.3, 2.4, 2.7, 2.9))) and abs(np.corrcoef(f[0], f[1])[0, 1] - .7) < .03 and abs(np.corrcoef(f[2], f[3])[0, 1] - .7) < .03, [(round(a.mean(), 2), round(a.std(), 2)) for a in f])
R.check('A2 the three counts of page 1 at 600 lines and zones are Python\'s', ok)
R.check('A3 Best finds a line with the fewest wrong ones of all 48 places, for 150 groups', okb)
R.check('A4 Fisher\'s line of 150 groups: the two knobs lie on the line that numpy finds, and the wrong ones are the same', okf)
rng = np.random.default_rng(5); ow, nw = [], []
for e, w, c in res:
    z = rng.standard_normal((2, 4000, 2)); z[..., 1] = .7 * z[..., 0] + math.sqrt(.51) * z[..., 1]; a = np.array([42.2, 42.1]) + z[0] * [2.3, 2.4]; b = np.array([48.4, 49.0]) + z[1] * [2.7, 2.9]; ow.append(e); nw.append(100 * ((a @ w > c).mean() + (b @ w <= c).mean()) / 2)
R.check('A5 what the help says: a rule makes more mistakes with new people (%.1f%% wrong) than with its own (%.1f%%)' % (np.mean(nw), np.mean(ow)), np.mean(nw) > np.mean(ow) + .1, (np.mean(nw), np.mean(ow)))
w = 0
for v in np.arange(34, 58.5, .5):
    for m in range(5, 100, 5): G['bxCa'] = float(v); G['bxPm'] = float(m); h.execute('bxCase()'); a, b = stats.norm.pdf(v, 42.2, 2.3), stats.norm.pdf(v, 48.4, 2.7); e = m * b / (m * b + (100 - m) * a); w = max(w, abs(float(G['bxPr']) - e))
R.check('A6 the probability of a man for 49 sizes and 19 percents is Bayes\' rule with SciPy\'s curves (%.0e)' % w, w < 1e-9)
print('\nB  BEHAVIOR')
h = P.run(lambda h: (h.press('Enter'), h.drag([(175, 80), (165, 80), (0, 80)]), h.drag([(19, 80), (319, 80)]), h.drag([(300, 80), (151, 80)]), h.press('Left'), h.press('Right'), h.press('Right'), h.press('Esc')))
R.check('B1 the opening page; a finger drags the line from 34.25 to 57.75 mm; the left and right arrow keys move it by half a millimeter', 'BoneLab' in P.words(h.screens[0]) and has(h, 'Line at 34.25 mm.  Women called men: 50.  Men called women: 0.') and has(h, 'Line at 57.75 mm.  Women called men: 0.  Men called women: 50.') and float(h.globals_['BX_VALS'][0]) == 45.75 and h.ret.startswith('BoneLab: the line at 45.75 mm has ') and h.ret.endswith(' undecided; see BX_VALS'), h.ret)
h = P.run(lambda h: (h.press('Enter'), h.drag([(150, 204), (319, 204), (200, 204)]), h.press('Plus'), h.press('Minus'), h.press('Minus'), h.press('Esc'))); R.check('B2 the zone goes from 0 to 8 mm with a finger and with the + and - keys', has(h, 'Undecided zone: 8 mm') and float(h.globals_['BX_VALS'][1]) == 2)
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[2]), h.tap(*K[1]), h.tap(*K[1]), h.tap(*K[1]), h.press('Left'), h.press('Esc'))); R.check('B3 Best, and New three times: the new people are counted, and a moved line starts the count again', has(h, ' of 300).') and has(h, 'These are new people.  Your line was not drawn for them.') and 'Tap New to test this line on 100 other people.' in last(h))
ok = True
for sd in range(1, 31):
    def s(h):
        q = random.Random(sd); h.press('Enter'); h.tap(*K[6]); h.choose(6); h.answer({'seS': sd}); h.drag([(175, 80), (X(36 + q.random() * 20), 80)]); h.drag([(150, 204), (150 + q.randrange(150), 204)]); [h.tap(*K[1]) for _ in range(q.randrange(1, 4))]; h.tap(*K[3])
        for i in range(5): h.drag([(PX(45) if i == 0 else q.randrange(24, 216), PY(55) if i == 0 else q.randrange(33, 188)), (q.randrange(20, 222), q.randrange(30, 196)), (q.randrange(20, 222), q.randrange(30, 196))])
        h.press('Esc'); h.press('Esc')
    h = P.run(s, sd); g = h.globals_; x, y = np.array(fl(g['bxX'])), np.array(fl(g['bxY'])); v = fl(g['BX_VALS']); a, b = fl(g['bxKx']), fl(g['bxKy']); nx, ny = b[0] - b[1], a[1] - a[0]
    if nx + ny < 0: nx, ny = -nx, -ny
    q = nx * x + ny * y - (nx * a[0] + ny * b[0]); e = int((q[:50] > 1e-9).sum() + (q[50:] <= 1e-9).sum()); ok &= tuple(map(int, v[2:5])) == wrong(x, v[0], v[1]) and v[5] == e and (a[0] - a[1]) ** 2 + (b[0] - b[1]) ** 2 >= 16
R.check('B4 the counts on both pages are right after random drags of the line, the zone, and the two knobs in 30 sessions; the knobs stay at least 4 mm apart', ok)
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[3]), h.press('Up'), h.press('Left'), h.press('Plus'), h.press('Down'), h.press('Right'), h.press('Minus'), h.tap(*K[2]), h.tap(*K[1]), h.tap(260, 100), h.tap(*K[3]), h.press('Esc')))
R.check('B5 the page of two bones: the arrow keys move the picked knob, + and - change the knob, Best, New, a tap beside the plot, and Back', has(h, 'BoneLab: two bones') and has(h, 'Its own people: ') and 'BoneLab: male or female?' in last(h))
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[4]), h.drag([(X(45), 80), (X(50), 80), (319, 80), (0, 80), (X(45), 80)]), h.drag([(234, 204), (319, 204), (160, 204), (272, 204)]), h.press('Right'), h.press('Left'), h.press('Plus'), h.press('Minus'), h.tap(*K[1]), h.tap(*K[2]), h.tap(*K[4]), h.tap(*K[3]), h.tap(*K[3]), h.tap(*K[4]), h.press('Esc'), h.press('Esc')))
e = lambda v, m: m * stats.norm.pdf(v, 48.4, 2.7) / (m * stats.norm.pdf(v, 48.4, 2.7) + (100 - m) * stats.norm.pdf(v, 42.2, 2.3)); v = fl(h.globals_['BX_VALS'])
R.check('B6 the page Case: a finger drags the bone from 34 to 58 mm and the percent of men from 5 to 95; the keys do the same; the empty buttons do nothing', has(h, 'At 58.0 mm: men have this size over 999 times as often as women.') and has(h, 'At 34.0 mm: women have this size ') and has(h, 'Of each 100 cases, 95 are men and 5 are women.') and has(h, 'Of each 100 cases, 5 are men') and v[6:8] == [45, 75] and abs(v[8] - e(45, 75)) < 1e-9 and has(h, 'The probability of a man is %.1f%%.' % (100 * e(45, 75))), v)
def s(h): h.press('Enter'); h.tap(*K[6]); h.choose(6); [h.answer({'seS': v}) for v in (-1, 10000, 2.5)]; h.answer(CANCEL); h.tap(*K[6]); h.choose(6); h.answer({'seS': 77}); h.tap(*K[1]); h.press('Esc')
h = P.run(s, 3); h2 = P.run(s, 9); R.check('B7 Settings: a seed below 0, above 9,999, or with decimals is refused, Cancel changes nothing, and seed 77 gives the same people on two calculators', len(box(h)) == 3 and all('whole number from 0 to 9,999' in b for b in box(h)) and fl(h.globals_['bxX']) == fl(h2.globals_['bxX']), box(h))
def s(h):
    h.press('Enter')
    for m in (2, 4, 3, 4, 1, 5, 0): h.tap(*K[6]); h.choose(m)
    h.press('Enter'); h.choose(7); h.press('Esc'); h.tap(*K[6]); h.choose(8)
h = P.run(s); R.check('B8 every item of the menu, its Cancel, and Enter as its key; Start again brings the line back to 47.25 mm; Quit ends the program', h.ret.startswith('BoneLab: the line at 47.25 mm'), h.ret)
def s(h):
    h.press('Enter'); h.tap(*K[5]); h.press('Enter'); [h.press('Right') for _ in range(3)]; [h.press('Left') for _ in range(5)]; [h.press('Right') for _ in range(6)]
    for p in range(1, 7): h.tap(*K[5]); h.tap(100, 100); [h.press('Right') for _ in range(p - 1)]; h.press('Esc')
    h.tap(*K[5]); h.press('Esc'); h.tap(*K[3]); h.tap(*K[5]); h.press('Esc'); h.tap(*K[4]); h.tap(*K[5]); h.press('Esc'); h.press('Esc'); h.press('Esc')
h = P.run(s); tops = [next((t for t in P.words(x) if t.startswith('BoneLab')), '') for x in h.screens]; fol = lambda a, b: any(t.startswith(b) and tops[i - 1].startswith(a) for i, t in enumerate(tops))
R.check('B9 Help: the page on the result, then pages 1 to 6, forward and back, Esc on each; the page of two bones opens page 4, and Case page 5', all(any(t.startswith('BoneLab help %d/6' % i) for t in tops) for i in range(1, 7)) and fol('BoneLab: two', 'BoneLab help 4/6') and fol('BoneLab: one', 'BoneLab help 5/6'))
P.run(lambda h: (h.press('Enter'), [h.press('Left') for _ in range(50)], h.tap(*K[1]), [h.press('Right') for _ in range(50)], [h.press('Plus') for _ in range(9)], [h.tap(*K[1]) for _ in range(12)], h.tap(*K[4]), [h.press('Left') for _ in range(25)], [h.press('Plus') for _ in range(12)], [h.press('Right') for _ in range(50)], [h.press('Minus') for _ in range(20)], [h.press('Left') for _ in range(50)], h.press('Esc'), h.press('Esc')))
print('\nE  WHAT THE VIRTUAL CALCULATOR ASKED FOR'); from more_checks import big, more
more(R, P)
w = big(R, P, 'bxInit()', {'bxNn': [9900.0, 9900.0], 'bxNw': [4991.0, 4991.0], 'bxUw': [50.0, 50.0]}, ['bxDraw()', 'bxDraw2()'], 'both pages after 9,900 new people'); R.check('E4 the sentence is whole', w.count('Its own people: 50% wrong.  New people: 50.4% (4,991 of 9,900).') >= 2, w)
print('\nD  THE SCREENS'); layout(R, P)
print('\nZ  THE CHECKED FILE'); checked(R, P)
print('\nM  RANDOM KEYS'); monkey(R, P)
R.end()
