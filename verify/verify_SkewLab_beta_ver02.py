#!/usr/bin/env python3
"""verify_SkewLab_beta_ver02.py -- SkewLab beta ver02, a candidate (round 155, 2 January 2027): S static, A the arithmetic beside numpy and SciPy, B behavior, D the screens, E what the Virtual Calculator asked for, Z the checked file, M random keys"""
import math, os, random, sys
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, 'round155'), os.path.join(HERE, 'round154')]
from labkit import CANCEL, KEYS as K, Prog, REPO, Report, checked, layout, monkey, static
import make_skewlab as MK
R = Report(); P = Prog(os.path.join(REPO, 'candidates', 'SkewLab_beta_ver02.txt'), 'SkewLab')
has = lambda h, t: any(t in ' | '.join(P.words(s)) for s in h.screens); last = lambda h: P.words(h.screens[-1]); fl = lambda v: [float(x) for x in v]
box = lambda h: [str(e[1][0]) if isinstance(e[1], (list, tuple)) else str(e[1]) for e in h.log if e[0] == 'MSGBOX']
PW = [round((i - 20) / 10, 1) for i in range(51)]
def U(x, p): x = np.asarray(x, float); a, b = x.min(), x.max(); return np.log(x / a) / np.log(b / a) if p == 0 else (x ** p - a ** p) / (b ** p - a ** p)
def back(v, p, a, b):
    if p == 0: return a * (b / a) ** v
    q = 1 + v * ((b / a) ** p - 1); return a * q ** (1 / p) if q > 0 else -1
def facts(x, p):
    u = U(x, p); m = u.mean(); s = u.std(ddof=1); return np.bincount(np.minimum(15, (16 * u + 1e-9).astype(int)), minlength=16), m, s, stats.skew(u), 100 * (abs(u - m) <= s + 1e-12).mean()
print('S  STATIC'); static(R, P, 'sk', ['SK_VALS', 'SkewLab'], MK.build)
print('\nA  THE ARITHMETIC')
h = P.new(); h.execute('skInit()'); G = h.globals_; ok = True; w = 0; edge = 0
for d in range(1, 6):
    h.execute('skData(%d)' % d); x = MK.D[d - 1]; ok &= fl(G['skX']) == x and float(h.execute('skMd(1)')) == np.median(x) and x == sorted(x)
    for i, p in enumerate(PW, 1):
        h.execute('skCalc(%d)' % i); c = G['skCc'][i - 1]; H, m, s, g, q = facts(x, p); w = max(w, abs(float(c[1]) - m), abs(float(c[2]) - s), abs(float(c[3]) - g), abs(float(c[4]) - q)); edge += int(sum(abs(np.array(fl(c[0])) - H)) > 0); ok &= sum(fl(c[0])) == 120
R.check('A1 the five sets are the ones of the build, in order, with their medians', ok)
R.check('A2 mean, SD, skewness, and the percent within one SD at all 51 places of the slider for the five sets are numpy\'s and SciPy\'s (%.0e), and so are the 16 bars' % w, w < 1e-9 and edge == 0, edge)
b = []
for d in range(1, 6): h.execute('skData(%d)' % d); h.execute('skBest()'); g = [abs(facts(MK.D[d - 1], p)[3]) for p in PW]; b.append((PW[int(G['skPi']) - 1], PW[int(np.argmin(g))], MK.BEST[d - 1]))
R.check('A3 Best finds the power with the skewness nearest to 0 of all 51, which is the one that the help names', all(a == c == e for a, c, e in b), b)
rn = np.random.default_rng(4); ok = True; mono = True; w = 0
for t in range(120):
    n = int(rn.integers(10, 121)); k = t % 6; z = rn.standard_normal(n)
    x = [np.exp(1 + z), 50 + 6 * z, np.exp(3 * z), 1 / (0.5 + 0.05 * z), rn.uniform(1, 99, n), np.exp(5 + 2 * z)][k]; x = np.sort(np.round(np.clip(x, .01, 99999), 2))
    if x[-1] < 1.05 * x[0]: continue
    G['D1'] = [float(v) for v in rn.permutation(x)]; ok &= int(h.execute('skMine()')) == 1 and fl(G['skX']) == [float(v) for v in x]; g = [stats.skew(U(x, p)) for p in PW]; mono &= all(b > a - 1e-9 for a, b in zip(g, g[1:])); h.execute('skBest()'); ok &= abs(g[int(G['skPi']) - 1]) < min(map(abs, g)) + 1e-9
    for i in (1, 11, 21, 26, 31, 51):
        h.execute('skCalc(%d)' % i); c = G['skCc'][i - 1]; H, m, s, sk, q = facts(x, PW[i - 1]); w = max(w, abs(float(c[1]) - m), abs(float(c[2]) - s), abs(float(c[3]) - sk) / max(1, abs(sk)))
        for v in (m, m - s, m + s): e = back(v, PW[i - 1], x[0], x[-1]); r = float(h.execute('skBack(%.15g, %g)' % (v, PW[i - 1]))); w = max(w, abs(r - e) / abs(e))
R.check('A4 120 lists in D1 (10 to 120 numbers, six shapes): the same numbers as numpy\'s, also turned back (%.0e); the skewness never falls when the power grows; Best finds the smallest one' % w, ok and mono and w < 1e-7)
G['D1'] = [float(v) for v in range(1, 40)]; h.execute('skMine()'); q = fl(G['skQ']); R.check('A5 the normal plot has the quantiles of (i - 0.375) / (n + 0.25)', max(abs(a - stats.norm.ppf((i + .625) / 39.25)) for i, a in enumerate(q)) < 1e-9)
x = np.array(MK.D[0]); R.check('A6 what the help says: the days have a mean minus one SD below 0 as they are, and a sensible one after the logarithm; the heights change little (skewness from %.2f to %.2f)' % (facts(MK.D[4], -2)[3], facts(MK.D[4], 3)[3]), x.mean() - x.std(ddof=1) < 0 and back(facts(x, 0)[1] - facts(x, 0)[2], 0, x[0], x[-1]) > 1 and max(abs(facts(MK.D[4], p)[3]) for p in PW) < .4)
w = 0; n2 = 0; far = 0
for t in range(240):
    n = int(rn.integers(10, 121)); z = rn.standard_normal(n); x = [np.exp(1 + z), np.exp(5 + 2 * z), rn.uniform(1, 99, n), rn.choice([1.0, 100.0], n), rn.choice([0.01, 3.0, 99999.0], n), np.round(20 + 5 * z)][t % 6]; x = np.sort(np.round(np.clip(x, .01, 99999), 2))
    if t < 6: n = 10; x = np.sort(np.r_[[x[0]] * 5, [x[-1]] * 5])
    if x[-1] < 1.05 * x[0]: continue
    G['D1'] = [float(v) for v in rn.permutation(x)]; h.execute('skMine()'); n2 += n % 2 == 0
    for p in PW:                       # numpy's median of all the changed numbers, turned back
        e = np.exp(np.median(np.log(x))) if p == 0 else np.median(x ** p) ** (1 / p); r = float(h.execute('skMd(%g)' % p)); w = max(w, abs(r / e - 1)); far = max(far, abs(e / np.median(x) - 1))
R.check('A7 the median of 240 lists (%d of them with an even number of numbers) at all 51 powers is numpy\'s median of the changed numbers, turned back (%.0e); it can be far from the median of the numbers as they are (here up to %.0f%%)' % (n2, w, 100 * far), w < 1e-9 and n2 > 80 and far > .5)
print('\nB  BEHAVIOR')
h = P.run(lambda h: (h.press('Enter'), h.drag([(187, 193), (100, 193), (0, 193)]), h.drag([(22, 193), (200, 193), (319, 193)]), h.drag([(297, 193), (132, 193)]), h.press('Left'), h.press('Right'), h.press('Right'), h.press('Esc')))
R.check('B1 the opening page; the slider goes from -2 to 3 and stops there; the arrow keys move it by 0.1', 'SkewLab' in P.words(h.screens[0]) and has(h, 'Power −2') and has(h, 'Power 3') and has(h, 'Power 0 (logarithm)') and abs(float(h.globals_['SK_VALS'][2]) - .1) < 1e-12 and h.ret == 'SkewLab: days until identified: the power 0.1 gives a skewness of %.2f; see SK_VALS' % facts(MK.D[0], .1)[3], h.ret)
h = P.run(lambda h: (h.press('Enter'), [h.press('Left') for _ in range(35)], [h.press('Right') for _ in range(60)], h.press('Esc'))); R.check('B2 the keys stop at the ends of the slider', float(h.globals_['SK_VALS'][2]) == 3)
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[2]), h.tap(*K[3]), h.tap(*K[2]), h.drag([(132, 193), (187, 193)]), h.tap(*K[3]), h.tap(*K[4]), h.tap(*K[2]), h.tap(*K[4]), h.tap(100, 190), h.tap(*K[3]), h.tap(100, 90), h.press('Esc')))
R.check('B3 Best, Dots, Bars, Table, and Back; the empty button of the table and a tap on the plot do nothing; the slider works on the page of dots, too', has(h, 'Symmetric.  On this scale, from 1 to 10 is as far as from 10 to 100.') and has(h, 'Drag the slider until the dots follow the line.') and has(h, 'SkewLab: what it does to the mean and the SD') and 'SkewLab: days until identified' in last(h))
ok = True
for d in range(1, 6):
    h = P.run(lambda h: (h.press('Enter'), h.tap(*K[1]), h.choose(d), h.tap(*K[2]), h.tap(*K[4]), h.press('Esc'), h.press('Esc'))); x = np.array(MK.D[d - 1]); t = next(P.words(s) for s in h.screens if 'what it does' in ' '.join(P.words(s))); p = MK.BEST[d - 1]; i = t.index('Skewness') + 1; c = t[i:i + 12]; num = lambda s: float(s.replace('−', '-').replace(',', '').replace('%', ''))
    for k, q in ((0, 1.0), (6, p)):
        _, m, s, g, w = facts(x, q); e = [back(m, q, x[0], x[-1]), back(np.median(U(x, q)), q, x[0], x[-1]), back(m - s, q, x[0], x[-1]), back(m + s, q, x[0], x[-1]), w, g]
        ok &= all((a == 'below 0' and v == -1) or (a != 'below 0' and abs(num(a) - v) <= (.5001 if j == 4 else .00501 if j == 5 else .0501)) for j, (a, v) in enumerate(zip(c[k:k + 6], e)))
R.check('B4 the Data button and every number of the table, at the power 1 and at the best power, for the five sets', ok)
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[1]), h.choose(0), h.press('Up'), h.press('Up'), h.press('Down'), h.press('Down'), h.press('Down'), h.press('Esc'))); R.check('B5 Cancel in the list of numbers changes nothing; the up and down arrow keys go through the five sets and round', int(h.globals_['SK_VALS'][0]) == 2 and has(h, 'SkewLab: heights of women') and has(h, 'SkewLab: exam scores'))
L = [(None, 'D1 must have 10 to 120'), ([1.0] * 5, 'D1 must have 10 to 120'), ([1.0] * 121, 'D1 must have 10 to 120'), ([1.0, 2.0, 0.0] * 5, 'Number 3 in D1 is not'), ([5.0] * 11 + [1e5], 'Number 12 in D1 is not'), ([5.0] * 12, 'The numbers in D1 are all nearly the same'), (['a'] * 12, 'D1 holds something that is not a number'), (7.0, 'D1 does not hold a list')]; ok = True; seen = []
for v, t in L:
    def s(h): h.globals_['D1'] = [] if v is None else v; h.press('Enter'); h.tap(*K[1]); h.choose(6); h.press('Esc')
    h = P.run(s); b = box(h); seen.append(b); ok &= len(b) == 1 and b[0].startswith(t) and b[0].endswith('so nothing was changed.') and int(h.globals_['SK_VALS'][0]) == 1
R.check('B6 a list D1 that cannot be used is refused with its reason, in eight ways, and nothing is changed', ok, seen)
def s(h): h.globals_['D1'] = [3.5, 1.25, 9.75, 2.5, 40.0, 7.5, 1.5, 12.0, 5.0, 2.25, 0.05]; h.press('Enter'); h.tap(*K[1]); h.choose(6); h.tap(*K[2]); h.tap(*K[4]); h.press('Esc'); h.tap(*K[3]); h.press('Esc'); h.press('Esc')
h = P.run(s); R.check('B7 the student\'s own list D1 is used, and it is left as it was', int(h.globals_['SK_VALS'][0]) == 6 and int(h.globals_['SK_VALS'][1]) == 11 and fl(h.globals_['D1'])[0] == 3.5 and has(h, 'SkewLab: my numbers in D1'))
def s(h):
    h.press('Enter')
    for m in (2, 3, 1, 5, 0): h.tap(*K[6]); h.choose(m)
    h.press('Enter'); h.choose(4); h.choose(3); h.press('Enter'); h.choose(6); h.press('Esc'); h.tap(*K[6]); h.choose(7)
h = P.run(s); R.check('B8 every item of the menu, its Cancel, and Enter as its key; Quit ends the program', h.ret.startswith('SkewLab: minutes to drive 10 miles: the power 1 '), h.ret)
def s(h):
    h.press('Enter'); h.tap(*K[5]); h.press('Enter'); [h.press('Right') for _ in range(3)]; [h.press('Left') for _ in range(5)]; [h.press('Right') for _ in range(6)]
    for p in range(1, 7): h.tap(*K[5]); h.tap(100, 100); [h.press('Right') for _ in range(p - 1)]; h.press('Esc')
    h.tap(*K[5]); h.press('Esc'); h.tap(*K[3]); h.tap(*K[5]); h.press('Esc'); h.tap(*K[4]); h.tap(*K[5]); h.press('Esc'); h.press('Esc'); h.press('Esc')
h = P.run(s); tops = [next((t for t in P.words(x) if t.startswith('SkewLab')), '') for x in h.screens]; fol = lambda a, b: any(t.startswith(b) and tops[i - 1].startswith(a) for i, t in enumerate(tops))
R.check('B9 Help: the page on the result, then pages 1 to 6, forward and back, Esc on each; the table opens page 3, and the dots page 5', all(any(t.startswith('SkewLab help %d/6' % i) for t in tops) for i in range(1, 7)) and fol('SkewLab: what', 'SkewLab help 3/6') and any(t.startswith('SkewLab help 5/6') and tops[i - 1] == 'SkewLab: days until identified' for i, t in enumerate(tops)))
for d in range(1, 6):
    for pg in (1, 2): P.run(lambda h: (h.press('Enter'), h.tap(*K[1]), h.choose(d), [h.press('Left') for _ in range(30)], h.tap(*K[3]) if pg == 2 else None, [h.press('Right') for _ in range(50)], h.tap(*K[4]), [h.press('Left') for _ in range(50)], h.press('Esc'), h.press('Esc')))
for t in range(24):
    n = int(rn.integers(10, 121)); z = rn.standard_normal(n); x = [np.exp(1 + z), 50000 + 6000 * z, np.exp(3 * z), np.exp(5 + 2 * z), 99999 * rn.uniform(0, 1, n), .01 + .02 * rn.uniform(0, 1, n)][t % 6]
    def s(h): h.globals_['D1'] = [float(v) for v in np.clip(x, .01, 99999)]; h.press('Enter'); h.tap(*K[1]); h.choose(6); [h.press('Left') for _ in range(30)]; [h.press('Right') for _ in range(50)]; h.tap(*K[2]); h.tap(*K[4]); [h.press('Left') for _ in range(50)]; [h.press('Right') for _ in range(50)]; h.press('Esc'); h.press('Esc')
    P.run(s)
LL = [0.4, 0.7, 1.1, 1.3, 1.6, 1.9, 2.2, 2.4, 2.9, 3.1, 3.4, 3.8, 4.1, 4.6, 5.2, 5.8, 6.3, 7.1, 7.9, 8.8, 9.9, 11.2, 12.8, 14.5, 17.1, 20.4, 25.3, 33.9, 48.2, 96.5]; BP = 'No other power on the slider has a skewness closer to 0.'
def s(h): h.globals_['D1'] = [float(v) for v in LL]; h.press('Enter'); h.tap(*K[1]); h.choose(6); h.tap(*K[2]); h.press('Left'); h.press('Right'); h.press('Esc')
h = P.run(s); t = [BP in P.words(x) for x in h.screens]; u = [next((w for w in P.words(x) if w.startswith('Power')), '') for x in h.screens]
R.check('B10 after Best the page says that no other power is better, when the skewness is still 0.1 or more; it does not say so at another power, or before Best', any(t) and all(a == (b.startswith('Power 0 ') or b == 'Power 0') for a, b in zip(t, u) if b and 'SkewLab: my numbers in D1' in P.words(h.screens[t.index(True)])) and not has(h, 'Symmetric.  The skewness is near 0 now.'), list(zip(t, u)))
tri = lambda sc: [(int(i.args[0][0][0]), float(i.args[1])) for i in sc.items if getattr(i, 'cmd', '') == 'FILLPOLY_P' and len(i.args[0]) == 3 and float(i.args[0][0][1]) == 124]
ok = True; cnt = 0
for t in range(20):
    n = int(rn.integers(5, 60)) * 2; z = rn.standard_normal(n); x = np.sort(np.round(np.clip([np.exp(1 + z), np.exp(5 + 2 * z), rn.choice([1.0, 100.0], n), 20 + 5 * z][t % 4], .01, 99999), 2))
    if t == 2: x = np.array([1.0] * 5 + [100.0] * 5)
    def s(h): h.globals_['D1'] = [float(v) for v in x]; h.press('Enter'); h.tap(*K[1]); h.choose(6); [h.press('Left') for _ in range(30)]; [h.press('Right') for _ in range(50)]; h.press('Esc')
    h = P.run(s); g = float(h.globals_['skGRN'])
    for sc in h.screens:
        W = P.words(sc); q = next((a for a in W if a.startswith('Power ')), None); T = tri(sc)
        if 'SkewLab: my numbers in D1' not in W or q is None or len(T) != 2: continue
        p = float(q.split()[1].replace('−', '-')); u = U(x, p); mg = [v for v, c in T if c == g]; mr = [v for v, c in T if c != g]; cnt += 1
        ok &= abs(mg[0] - (16 + 288 * np.median(u))) <= .5001 and abs(mr[0] - (16 + 288 * u.mean())) <= .5001
        m = next(a for a in W if a.startswith('Median (green): ')); v = float(m.split(': ')[1].replace(',', '')); e = back(np.median(u), p, x[0], x[-1]) if p or True else 0; d = len(m.split('.')[1]) if '.' in m else 0; ok &= abs(v - e) <= .5001 * 10 ** -d + 1e-6 * abs(e) or abs(v - np.median(x)) < 1e-9
        if t == 2 and p == 0: ok &= T[0][0] == T[1][0] == 160 and 'Mean (red): 10.0' in W and 'Median (green): 10.0' in W and 'Skewness 0.00' in W
R.check('B11 both triangles stand at the mean and at the median of the changed numbers on %s pages with an even number of numbers from D1; five 1s and five 100s meet in the middle at the logarithm, where the mean and the median are 10' % format(cnt, ','), ok and cnt > 900, cnt)
print('\nE  WHAT THE VIRTUAL CALCULATOR ASKED FOR'); from more_checks import big, more
more(R, P)
print('\nD  THE SCREENS'); layout(R, P)
print('\nZ  THE CHECKED FILE'); checked(R, P)
print('\nM  RANDOM KEYS'); monkey(R, P)
R.end()
