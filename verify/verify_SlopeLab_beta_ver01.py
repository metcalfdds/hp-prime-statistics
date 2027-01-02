#!/usr/bin/env python3
"""verify_SlopeLab_beta_ver01.py -- SlopeLab beta ver01, a candidate (round 155, 2 January 2027): S static, A the arithmetic beside numpy and SciPy, B behavior, D the screens, E what the Virtual Calculator asked for, Z the checked file, M random keys"""
import math, os, random, re, sys
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, 'round155'), os.path.join(HERE, 'round154')]
from labkit import CANCEL, KEYS as K, Prog, REPO, Report, checked, layout, monkey, static
import make_slopelab as MK
R = Report(); P = Prog(os.path.join(REPO, 'candidates', 'SlopeLab_beta_ver01.txt'), 'SlopeLab')
has = lambda h, t: any(t in ' | '.join(P.words(s)) for s in h.screens); last = lambda h: P.words(h.screens[-1]); fl = lambda v: [float(x) for x in v]
box = lambda h: [str(e[1][0]) if isinstance(e[1], (list, tuple)) else str(e[1]) for e in h.log if e[0] == 'MSGBOX']
NS = [5, 10, 20, 40]
print('S  STATIC'); static(R, P, 'sp', ['SP_VALS', 'SlopeLab'], MK.build)
print('\nA  THE ARITHMETIC')
h = P.new(); h.execute('spInit()'); G = h.globals_; w = 0; Zs = []; Xs = []
for t in range(300):
    h.execute('spSamp()'); x, z = np.array(fl(G['spXx'])), np.array(fl(G['spZz'])); k = int(G['spK']); Zs.append(z); Xs.append(x)
    for s, n in enumerate(NS):
        b, a = np.polyfit(x[:n] - 10, z[:n], 1); i = 4 * (k - 1) + s; w = max(w, abs(float(G['spU'][i]) - b), abs(float(G['spV'][i]) - a))
R.check('A1 the line of least squares of 300 samples at the four sizes is numpy\'s (%.0e)' % w, w < 1e-9)
R.check('A2 the 12,000 normal numbers and the 12,000 places x are what they should be (Kolmogorov-Smirnov p = %.2f and %.2f)' % (stats.kstest(np.concatenate(Zs), 'norm').pvalue, stats.kstest(np.concatenate(Xs) / 20, 'uniform').pvalue), stats.kstest(np.concatenate(Zs), 'norm').pvalue > .001 and stats.kstest(np.concatenate(Xs) / 20, 'uniform').pvalue > .001)
rng = np.random.default_rng(7); w = []
for s, n in enumerate(NS):
    x = rng.random((400000, n)) * 20; z = rng.standard_normal((400000, n)); xb, zb = x.mean(1), z.mean(1); S = ((x - xb[:, None]) ** 2).sum(1); u = ((x - xb[:, None]) * z).sum(1) / S
    w += [(abs(zb + u * (10 + 2 * d - xb)) <= MK.W[s][d]).mean() for d in range(6)]
R.check('A3 the pale band holds 95%% of the lines: between %.2f%% and %.2f%% of 400,000 samples at six places and four sizes' % (100 * min(w), 100 * max(w)), .9485 < min(w) and max(w) < .9515)
R.check('A4 the t values for 3, 8, 18, and 38 degrees of freedom are SciPy\'s', all(abs(a - stats.t.ppf(.975, n - 2)) < 1e-6 for a, n in zip(fl(G['spTc']), NS)))
def sim(b, sd, s, times=20):
    G['spSl'] = float(b); G['spSd'] = float(sd); G['spNi'] = float(s + 1); G['spHn'] = 0.0
    for _ in range(times): h.execute('spMore()')
    return float(G['spHn']), float(G['spHs']) / float(G['spHn']), float(h.execute('spSe()')), float(G['spHw']) / float(G['spHn']), float(G['spHp']) / float(G['spHn'])
w = []
for b, sd, s in ((0, 8, 0), (0, 8, 1), (0, 5, 3), (.8, 8, 1), (-1.1, 12, 2), (.3, 2, 0), (1.5, 12, 1), (-.4, 9, 3)):
    N, m, se, wr, pw = sim(b, sd, s); n = NS[s]; x = rng.random((300000, n)) * 20; S = np.sqrt(((x - x.mean(1)[:, None]) ** 2).sum(1)); t = stats.t.ppf(.975, n - 2); nc = b * S / sd
    ew = stats.norm.cdf(-abs(b) * S / sd).mean() if b else 0; ep = (stats.nct.sf(t, n - 2, nc) + stats.nct.cdf(-t, n - 2, nc)).mean() if b else .05; es = sd * math.sqrt((1 / S ** 2).mean())
    w += [abs(m - b) / (es / math.sqrt(N)), (abs(wr - ew) / math.sqrt(ew * (1 - ew) / N + 1e-12)) if b else (9 if wr else 0), abs(pw - ep) / math.sqrt(ep * (1 - ep) / N + 1e-9), abs(se / es - 1) / (.05 if n == 5 else .035)]
R.check('A5 4,000 samples in each of eight designs: the mean of the slopes, the wrong signs, and the power agree with exact numbers (at most %.1f standard errors apart)' % max(w), max(w) < 3.7, [round(v, 1) for v in w])
ok = True
for b in range(-15, 16):
    for sd in range(2, 13):
        for s in range(4):
            G['spSl'] = b / 10; G['spSd'] = float(sd); G['spNi'] = float(s + 1); h.execute('spBars()'); lo, bw = float(G['spLo']), float(G['spBw']); ok &= lo == int(lo) and bw * lo < b / 10 - 3.4 * sd * (.1105, .0616, .0407, .028)[s] and bw * (lo + 24) > b / 10 + 3.4 * sd * (.1105, .0616, .0407, .028)[s]
R.check('A6 in all 1,364 designs the 24 bars reach at least 3.4 standard errors to both sides of the true slope, and 0 is an edge of a bar', ok)
print('\nB  BEHAVIOR')
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[1]), h.tap(*K[1]), h.tap(*K[2]), h.tap(*K[3]), h.tap(*K[1]), h.press('Esc')))
R.check('B1 the opening page; Draw adds a sample, +30 makes 30, Clear goes back to one', 'SlopeLab' in P.words(h.screens[0]) and has(h, '3 samples:') and has(h, '30 samples:') and has(h, '2 samples:') and int(h.globals_['SP_VALS'][3]) == 2 and h.ret.startswith('SlopeLab: the true slope is 0.8, and the last sample\'s slope is ') and h.ret.endswith('; see SP_VALS'), h.ret)
h = P.run(lambda h: (h.press('Enter'), h.drag([(222, 75), (222, 60), (222, 0)]), h.drag([(222, 61), (222, 170), (222, 210)]), h.drag([(222, 118), (222, 90)]), h.press('Up'), h.press('Up'), h.press('Down'), h.press('Esc')))
R.check('B2 a finger on the red arrows changes the true slope between -1.5 and 1.5; the up and down arrow keys change it by 0.1', has(h, '1.5') and has(h, '−1.5') and abs(float(h.globals_['spSl']) - .1) < 1e-12, h.globals_['spSl'])
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[1]), h.drag([(100, 80), (20, 80), (0, 80)]), h.drag([(30, 90), (200, 90), (206, 90), (260, 90)]), h.drag([(60, 90), (35, 90)]), h.press('Left'), h.press('Left'), h.press('Right'), h.press('Esc')))
R.check('B3 a finger on the plot moves the red line between 0 and 20; the left and right arrow keys move it by 1; "1 vacant house" has no s', has(h, 'At 0 vacant houses, the lines go from ') and has(h, 'At 20 vacant houses') and has(h, 'At 1 vacant house,') and float(h.globals_['spAt']) == 1, h.globals_['spAt'])
h = P.run(lambda h: (h.press('Enter'), h.drag([(89, 204), (0, 204), (150, 204), (100, 204)]), h.drag([(217, 204), (160, 204), (319, 204), (250, 204)]), h.press('Plus'), h.press('Minus'), h.press('Minus'), h.press('Esc')))
R.check('B4 the sliders: the scatter from 2 to 12, and 5, 10, 20, or 40 neighborhoods; the + and - keys change the scatter by 1', has(h, 'Scatter (SD): 2') and has(h, 'Scatter (SD): 12') and has(h, 'Neighborhoods: 5') and has(h, 'Neighborhoods: 40') and [float(x) for x in h.globals_['SP_VALS'][1:3]] == [8, 20], h.globals_['SP_VALS'])
h = P.run(lambda h: (h.press('Enter'), [h.press('Minus') for _ in range(14)], h.press('Plus'), [h.press('Plus') for _ in range(14)], [h.press('Up') for _ in range(30)], [h.press('Left') for _ in range(20)], h.press('Esc')))
R.check('B5 the keys stop at the ends of the ranges', fl(h.globals_['SP_VALS'])[:2] == [1.5, 12] and float(h.globals_['spAt']) == 0)
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[4]), h.tap(*K[1]), h.tap(*K[2]), h.tap(*K[4]), h.tap(100, 100), h.tap(*K[3]), h.tap(*K[4]), h.press('Esc'), h.press('Up'), h.tap(*K[4]), h.tap(*K[6]), h.choose(3), h.choose(4), h.press('Esc'), h.press('Esc')))
R.check('B6 Slopes: 200 samples, then 400; the empty buttons and a tap on the plot do nothing; Back; the samples are kept until the truth or the size changes', has(h, ' of 400 samples') and not has(h, ' of 600 samples') and has(h, 'Each sample of 40 neighborhoods') and float(h.globals_['spHn']) == 200)
def zero(h): h.press('Enter'); [h.press('Down') for _ in range(8)]; h.tap(*K[4]); h.press('Esc'); h.press('Esc')
h = P.run(zero); R.check('B7 a true slope of 0: no red bars and no wrong way, and each p below 0.05 is called a false alarm', has(h, 'The true slope is 0, so every slope here is random variation.') and has(h, 'Each p below 0.05 is a false alarm here.') and not has(h, 'goes the wrong way'))
def s(h): h.press('Enter'); h.tap(*K[6]); h.choose(5); [h.answer({'seS': v}) for v in (-1, 10000, 2.5)]; h.answer(CANCEL); h.tap(*K[6]); h.choose(5); h.answer({'seS': 77}); h.tap(*K[1]); h.tap(*K[4]); h.tap(*K[6]); h.choose(5); h.answer({'seS': 78}); h.press('Esc'); h.press('Esc')
h = P.run(s, 3); h2 = P.run(s, 9)
R.check('B8 Settings: a seed below 0, above 9,999, or with decimals is refused, Cancel changes nothing, and the same seed gives the same samples on two calculators', len(box(h)) == 3 and all('whole number from 0 to 9,999' in b for b in box(h)) and fl(h.globals_['spZz']) == fl(h2.globals_['spZz']) and fl(h.globals_['spH']) == fl(h2.globals_['spH']), box(h))
def s(h):
    h.press('Enter')
    for m in (2, 1, 0): h.tap(*K[6]); h.choose(m)
    for c in (1, 0, 3): h.press('Enter'); h.choose(3); h.choose(c)
    h.press('Enter'); h.choose(4); h.press('Enter'); h.choose(6); h.press('Esc'); h.tap(*K[6]); h.choose(7)
h = P.run(s); R.check('B9 every item of the menu with its Cancel, the list of sizes with its Cancel, and Enter as the key of the menu; Start again brings the first numbers back; Quit ends the program', fl(h.globals_['SP_VALS'])[:4] == [.8, 8, 10, 1], h.globals_['SP_VALS'])
def s(h):
    h.press('Enter'); h.tap(*K[5]); h.press('Enter'); [h.press('Right') for _ in range(3)]; [h.press('Left') for _ in range(5)]; [h.press('Right') for _ in range(5)]
    for p in range(1, 6): h.tap(*K[5]); h.tap(100, 100); [h.press('Right') for _ in range(p - 1)]; h.press('Esc')
    h.tap(*K[5]); h.press('Esc'); h.tap(*K[4]); h.tap(*K[5]); h.press('Esc'); h.press('Esc'); h.press('Esc')
h = P.run(s); tops = [P.words(x)[0] for x in h.screens]; fol = lambda a, b: any(t.startswith(b) and tops[i - 1].startswith(a) for i, t in enumerate(tops))
R.check('B10 Help: the page on the result, then pages 1 to 5, forward and back, Esc on each; the page of slopes opens page 4', all(any(t.startswith('SlopeLab help %d/5' % i) for t in tops) for i in range(1, 6)) and fol('SlopeLab: the slopes', 'SlopeLab help 4/5'))
# ---- the numbers on the screen of page 1 beside numpy, and random drags for the layout
ok = True; num = lambda s: float(s.replace('−', '-').replace(',', ''))
for sd in range(1, 41):
    def s(h):
        q = random.Random(sd); h.press('Enter'); h.tap(*K[2]) if sd % 3 else None
        for i in range(8): h.drag([(222, q.randrange(40, 150)), (222, q.randrange(30, 170))]); h.drag([(q.randrange(10, 150), 204), (q.randrange(5, 155), 204)]); h.drag([(q.randrange(170, 310), 204), (q.randrange(160, 319), 204)]); h.drag([(q.randrange(30, 200), 90), (q.randrange(10, 205), 90)]); h.tap(*K[1])
        h.tap(*K[4]); h.press('Esc'); h.press('Esc')
    h = P.run(s, sd); g = h.globals_; t = last(h); b, sg, n, at = float(g['spSl']), float(g['spSd']), NS[int(g['spNi']) - 1], float(g['spAt']); x, z = np.array(fl(g['spXx'])[:n]), np.array(fl(g['spZz'])[:n]); y = 30 + b * (x - 10) + sg * z
    i = t.index('last sample:'); ok &= abs(num(t[i + 1]) - np.polyfit(x, y, 1)[0]) < .00501
    M = int(g['spM']); k = [4 * j + int(g['spNi']) - 1 for j in range(M)]; U = [b + sg * float(g['spU'][j]) for j in k]; Y = [30 + sg * float(g['spV'][j]) + u * (at - 10) for j, u in zip(k, U)]
    m = re.search(r'the lines go from (below 0|[−\d.]+) to ([−\d.]+) burglaries', ' '.join(t)); ok &= (m.group(1) == 'below 0' and min(Y) < 0 or abs(num(m.group(1)) - min(Y)) < .0501) and abs(num(m.group(2)) - max(Y)) < .0501
    i = t.index('slopes from'); ok &= abs(num(t[i + 1]) - min(U)) < .00501 and abs(num(t[i + 2][3:]) - max(U)) < .00501
R.check('B11 the numbers on the first page, after random drags in 40 sessions, are numpy\'s', ok)
print('\nE  WHAT THE VIRTUAL CALCULATOR ASKED FOR'); from more_checks import big, more
more(R, P)
w = big(R, P, ['spInit()', 'spMore()'], {'spHn': 99800.0, 'spHw': 8912.0, 'spHp': 89912.0, 'spHs': 80000.0, 'spHq': 30000.0, 'spH': [4158.0] * 24, 'spPg': 2.0}, ['spDraw2()'], 'the page of slopes after 99,800 samples'); R.check('E4 its sentences are whole', 'In 89,912 of 99,800 samples (90.1%), the test has a p below 0.05.' in w, w)
print('\nD  THE SCREENS'); layout(R, P)
print('\nZ  THE CHECKED FILE'); checked(R, P)
print('\nM  RANDOM KEYS'); monkey(R, P)
R.end()
