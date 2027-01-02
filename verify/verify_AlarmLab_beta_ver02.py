#!/usr/bin/env python3
"""verify_AlarmLab_beta_ver02.py -- AlarmLab beta ver02, a candidate (round 155, 2 January 2027): S static, A the arithmetic beside SciPy, B behavior, D the screens, E what the Virtual Calculator asked for, Z the checked file, M random keys"""
import math, os, random, sys
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, 'round155'), os.path.join(HERE, 'round154')]
from labkit import CANCEL, KEYS as K, Prog, REPO, Report, checked, layout, monkey, static
import make_alarmlab as MK
R = Report(); P = Prog(os.path.join(REPO, 'candidates', 'AlarmLab_beta_ver02.txt'), 'AlarmLab')
has = lambda h, t: any(t in ' | '.join(P.words(s)) for s in h.screens); last = lambda h: P.words(h.screens[-1]); fl = lambda v: [float(x) for x in v]
box = lambda h: [str(e[1][0]) if isinstance(e[1], (list, tuple)) else str(e[1]) for e in h.log if e[0] == 'MSGBOX']; po = stats.poisson
print('S  STATIC'); static(R, P, 'aw', ['AW_VALS', 'AlarmLab'], MK.build)
print('\nA  THE ARITHMETIC')
h = P.new(); h.execute('awInit()'); G = h.globals_; w = 0
for m in [.5, 1, 2, 3.7, 8, 12, 20, 40, 60, 80]:
    for k in range(0, int(m + 9 * math.sqrt(m) + 8)):
        v, e = float(h.execute('awUp(%r, %d)' % (float(m), k))), po.sf(k - 1, m); w = max(w, abs(v / e - 1))
R.check('A1 P(X >= k) for ten averages from 0.5 to 80 is SciPy\'s, also far out in the tail (largest relative difference %.0e)' % w, w < 1e-9)
ok = True; U = []; w = 0
for t in range(200):
    G['awAv'] = float(2 + t % 39); G['awRi'] = float(10 * (t % 11)); G['awSg3'] = (t % 50) / 10; h.execute('awNew()'); u = np.array(fl(G['awR'])); U += list(u); y = np.array(fl(G['awY'])); a, b = float(G['awAv']), float(G['awAv']) * (1 + float(G['awRi']) / 100)
    ok &= list(y) == list(np.r_[po.ppf(u[:24], a), po.ppf(u[24:], b)]); L = float(G['awL']); want = math.ceil(a + float(G['awSg3']) * math.sqrt(a) - 1e-9); ok &= L == max(a + 1, min(int(float(G['awTop'])), want)); w = max(w, abs(float(G['awP0']) / po.sf(L - 1, a) - 1), abs(float(G['awP1']) / po.sf(L - 1, b) - 1))
R.check('A2 the counts of 200 charts are SciPy\'s Poisson quantiles of their random numbers, and the alarm line and its two probabilities are right (%.0e)' % w, ok and w < 1e-9)
R.check('A3 the 7,200 random numbers are uniform (Kolmogorov-Smirnov p = %.2f)' % stats.kstest(U, 'uniform').pvalue, stats.kstest(U, 'uniform').pvalue > .001)
w = 0; ok = True
for m in [.5, .9, 2, 7.3, 12, 33.3, 60]:
    G['awMa'] = float(m); h.execute('awBars()'); n = int(G['awMx']); w = max(w, max(abs(float(a) - po.pmf(i, m)) for i, a in enumerate(G['awMb'])))
    for k in range(n + 1): G['awMk'] = float(k); up = int(h.execute('awProb()')); e = po.sf(k - 1, m) if k >= m else po.cdf(k, m); ok &= up == int(k >= m); w = max(w, abs(float(G['awMp']) - e))
R.check('A4 the bars and the probability of the page Month for seven averages and every count are SciPy\'s (%.0e)' % w, w < 1e-11 and ok)
f = lambda a, r, k=3: 1 / po.sf(math.ceil(a + k * math.sqrt(a) - 1e-9) - 1, a * r); R.check('A5 what the help says: with a line at 3 SDs a rise of 50%% takes %.1f months to find at 40 a month and %.0f months at 2; an average of 16 has an SD of 4; 19 or more at an average of 12 comes in %.1f%% of months' % (f(40, 1.5), f(2, 1.5), 100 * po.sf(18, 12)), round(f(40, 1.5)) == 2 and round(f(2, 1.5)) == 30)
print('\nB  BEHAVIOR')
h = P.run(lambda h: (h.press('Enter'), h.drag([(200, 90), (200, 40), (200, 30)]), h.drag([(200, 50), (200, 135)]), h.press('Up'), h.press('Up'), h.press('Down'), h.press('Esc')), 2)
R.check('B1 the opening page; a finger drags the alarm line up to the top of the chart and down to one above the average; the up and down arrow keys move it by one', 'AlarmLab' in P.words(h.screens[0]) and has(h, 'Drag the red line.  When should') and has(h, 'The alarm comes at 13 or more, 0.3 SDs above the average of 12.') and has(h, 'The alarm comes at %d or more' % int(float(h.globals_['awTop']))) and float(h.globals_['AW_VALS'][2]) == 14 and h.ret == 'AlarmLab: average 12, alarm at 14: a false alarm every 3.1 months; see AW_VALS', h.ret)
h = P.run(lambda h: (h.press('Enter'), h.drag([(46, 204), (0, 204), (150, 204), (80, 204)]), h.drag([(239, 204), (160, 204), (319, 204), (213, 204)]), h.press('Left'), h.press('Right'), h.press('Right'), h.press('Plus'), h.press('Minus'), h.press('Minus'), h.press('Esc')))
R.check('B2 the sliders: an average from 2 to 40 and a rise from 0% to 100%; the left and right arrow keys and the + and - keys do the same', has(h, 'Average month: 2') and has(h, 'Average month: 40') and has(h, 'Real rise from month 25: 0%') and has(h, 'Real rise from month 25: 100%') and has(h, 'There is no real rise now.') and fl(h.globals_['AW_VALS'])[:2] == [23, 20], h.globals_['AW_VALS'])
h = P.run(lambda h: (h.press('Enter'), [h.press('Left') for _ in range(14)], [h.press('Minus') for _ in range(8)], [h.press('Down') for _ in range(40)], [h.press('Right') for _ in range(45)], [h.press('Plus') for _ in range(12)], [h.press('Up') for _ in range(90)], h.press('Esc')))
R.check('B3 the keys stop at the ends of the ranges', fl(h.globals_['AW_VALS'])[:3] == [40, 100, int(80 + 4.6 * math.sqrt(80) + 1)], h.globals_['AW_VALS'])
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[2]), h.tap(*K[1]), h.tap(*K[1]), h.press('Esc'))); R.check('B4 the button 3 SDs puts the line at 23 for an average of 12; New draws other months', float(h.globals_['AW_VALS'][2]) == 23 and has(h, 'a false alarm every 328 months (27.3 years)'), h.ret)
ok = True; up = lambda y, i: 100 * (y[i] - y[i - 1]) / y[i - 1] if y[i - 1] else None
for sd in range(1, 41):
    av = (2, 5, 12, 30)[sd % 4]
    def s(h): h.press('Enter'); h.tap(*K[6]); h.choose(6); h.answer({'seS': sd}); h.drag([(46, 204), (12 + round(128 * (av - 2) / 38), 204)]); h.tap(*K[3]); [h.press('Left') for _ in range(36)]; [h.press('Right') for _ in range(36)]; h.tap(*K[2]); h.drag([(100, 80), (200, 80), (319, 80), (0, 80)]); h.press('Esc'); h.press('Esc')
    h = P.run(s, sd); y = [int(v) for v in h.globals_['awY']]; big = max((up(y, i), -i) for i in range(1, 36) if y[i - 1]); i = -big[1]; t = next(P.words(q) for q in h.screens if 'AlarmLab: the news' in P.words(q)); c = round(big[0] + 1e-9)
    ok &= ('BURGLARIES UP %s%%!' % format(c, ',')) in t and ('Month %d had %d, and month %d had %d.  The average is %s' % (i + 1, y[i], i, y[i - 1], '%g now.' % (1.5 * av) if i + 1 >= 25 else '%d.' % av)) in t and any(x == 'In %d of these %d months, the count went up by 25%% or more.' % (sum(up(y, j) is not None and up(y, j) >= 25 for j in range(1, 36)), sum(y[j - 1] > 0 for j in range(1, 36))) for x in t)
R.check('B5 the page News opens with the largest rise, and its numbers are right in 40 towns; every month can be picked with a key and with a finger', ok)
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[3]), h.tap(*K[1]), h.tap(*K[4]), h.tap(100, 180), h.tap(*K[3]), h.tap(*K[4]), h.tap(*K[2]), h.tap(*K[4]), h.drag([(200, 80), (319, 80), (0, 80), (150, 80)]), h.press('Left'), h.press('Right'), h.press('Right'), h.tap(*K[3]), h.press('Esc')))
R.check('B6 New and the empty buttons on the other pages; Month opens with 19 for an average of 12; a finger drags the count from 0 to the end; the left and right arrow keys; Back', has(h, 'Average (green): 12.  This month (red): 19.') and has(h, 'A count of 19 or more comes in 3.7% of all months.') and has(h, 'That is about one month in 27.') and has(h, 'This month (red): 0.') and has(h, 'This month (red): %d.' % int(h.globals_['awMx'])) and 'AlarmLab: is this month unusual?' in last(h))
def s(h):
    h.press('Enter'); h.tap(*K[4]); h.tap(*K[1])
    for a in ({'tyA': .4, 'tyK': 3}, {'tyA': 60.5}, {'tyA': 8.5, 'tyK': -1}, {'tyK': 2.5}, {'tyK': 27}): h.answer(a)
    h.answer({'tyK': 15}); h.tap(*K[1]); h.answer(CANCEL); h.press('Esc'); h.press('Esc')
h = P.run(s); R.check('B7 Type: an average outside 0.5 to 60 and a count that is not a whole number in its range are refused, Cancel changes nothing, and 15 at an average of 8.5 comes in 2.7% of months', len(box(h)) == 5 and [b[:11] for b in box(h)] == ['The average'] * 2 + ['The count o'] * 3 and has(h, 'Average (green): 8.5.  This month (red): 15.') and has(h, 'A count of 15 or more comes in %.1f%% of all months.' % (100 * po.sf(14, 8.5))) and fl(h.globals_['AW_VALS'])[5:7] == [8.5, 15], box(h))
def s(h): h.press('Enter'); h.tap(*K[6]); h.choose(6); [h.answer({'seS': v}) for v in (-1, 10000, 2.5)]; h.answer(CANCEL); h.tap(*K[6]); h.choose(6); h.answer({'seS': 77}); h.tap(*K[1]); h.press('Esc')
h = P.run(s, 3); h2 = P.run(s, 9); R.check('B8 Settings: a seed below 0, above 9,999, or with decimals is refused, Cancel changes nothing, and seed 77 gives the same months on two calculators', len(box(h)) == 3 and all('whole number from 0 to 9,999' in b for b in box(h)) and fl(h.globals_['awY']) == fl(h2.globals_['awY']), box(h))
def s(h):
    h.press('Enter')
    for m in (2, 3, 4, 1, 5, 0): h.tap(*K[6]); h.choose(m)
    h.press('Enter'); h.choose(7); h.press('Esc'); h.tap(*K[6]); h.choose(8)
h = P.run(s); R.check('B9 every item of the menu, its Cancel, and Enter as its key; Quit ends the program', h.ret.startswith('AlarmLab: average 12, alarm at 23'), h.ret)
def s(h):
    h.press('Enter'); h.tap(*K[5]); h.press('Enter'); [h.press('Right') for _ in range(3)]; [h.press('Left') for _ in range(5)]; [h.press('Right') for _ in range(6)]
    for p in range(1, 7): h.tap(*K[5]); h.tap(100, 100); [h.press('Right') for _ in range(p - 1)]; h.press('Esc')
    h.tap(*K[5]); h.press('Esc'); h.tap(*K[3]); h.tap(*K[5]); h.press('Esc'); h.tap(*K[3]); h.tap(*K[4]); h.tap(*K[5]); h.press('Esc'); h.press('Esc'); h.press('Esc')
h = P.run(s); tops = [next((t for t in P.words(x) if t.startswith('AlarmLab')), '') for x in h.screens]; fol = lambda a, b: any(t.startswith(b) and tops[i - 1].startswith(a) for i, t in enumerate(tops))
R.check('B10 Help: the page on the result, then pages 1 to 6, forward and back, Esc on each; News opens page 4, and Month page 6', all(any(t.startswith('AlarmLab help %d/6' % i) for t in tops) for i in range(1, 7)) and fol('AlarmLab: the news', 'AlarmLab help 4/6') and fol('AlarmLab: one', 'AlarmLab help 6/6'))
ok = True
for sd in range(1, 41):
    def s(h):
        q = random.Random(sd); h.press('Enter')
        for i in range(8): h.drag([(200, 90), (200, q.randrange(28, 138)), (200, q.randrange(28, 138))]); h.drag([(q.randrange(5, 150), 204), (q.randrange(5, 155), 204)]); h.drag([(q.randrange(168, 310), 204), (q.randrange(160, 319), 204)]); h.tap(*K[1]) if i % 3 == 0 else None
        h.press('Esc')
    h = P.run(s, sd); g = h.globals_; y = fl(g['awY']); L = float(g['awL']); r = float(g['awRi']); t = last(h); f = sum(v >= L for v in (y if r == 0 else y[:24])); e = next((i for i in range(24, 36) if y[i] >= L), None); a = float(g['awAv'])
    ok &= any(x.startswith('In this chart: %d false alarm%s, and ' % (f, '' if f == 1 else 's')) and (x.endswith('no real rise.') if r == 0 else x.endswith('the rise is not found.') if e is None else x.endswith('found in month %d.' % (e + 1))) for x in t) and ('The alarm comes at %d or more, %.1f SDs above the average of %d.' % (L, (L - a) / math.sqrt(a), a)) in t
R.check('B11 the sentence on the false alarms of the chart and the one on the line are right after random drags in 40 sessions', ok)
import re
ok = True; seen = {}; pk = []
for sd in range(1, 61):
    def s(h): h.press('Enter'); h.tap(*K[6]); h.choose(6); h.answer({'seS': sd}); h.drag([(46, 204), (12 + (sd % 2) * 3, 204)]); h.tap(*K[3]); [h.press('Left') for _ in range(36)]; [h.press('Right') for _ in range(36)]; h.press('Esc'); h.press('Esc')
    h = P.run(s, sd); y = [int(v) for v in h.globals_['awY']]; pink = float(h.globals_['awPINK'])
    for sc in h.screens:
        W = P.words(sc)
        if 'AlarmLab: the news' not in W: continue
        m, a, m0, b = map(int, next(re.match(r'Month (\d+) had (\d+), and month (\d+) had (\d+)\.', w) for w in W if w.startswith('Month ')).groups()); ok &= m0 == m - 1 and y[m - 1] == a and y[m - 2] == b
        want = ('STILL NO BURGLARIES!' if a == 0 else 'BURGLARS ARE BACK!') if b == 0 else 'NO NEWS TODAY' if a == b else 'BURGLARIES %s %s%%!' % ('UP' if a > b else 'DOWN', format(int(100 * abs(a - b) / b + .5), ','))
        H = [w for w in W if w.startswith(('BURGL', 'STILL', 'NO NEWS'))]; ok &= H == [want]; seen[want.split(' %')[0][:14]] = seen.get(want.split(' %')[0][:14], 0) + 1
        pk = [i.args for i in sc.items if getattr(i, 'cmd', '') == 'RECT_P' and float(i.args[-1]) == pink]; ok &= len(pk) == 1 and [float(v) for v in pk[0][:4]] == [20 + 8 * m - 4, 35, 20 + 8 * m + 4, 129]
        if not ok: break
    if not ok: break
R.check('B12 the headline of every month of 60 small towns says what its two counts say, also when one of them or both are 0, and the pink stripe is at the picked month on every page: %s' % {k: v for k, v in seen.items() if not k.startswith(('BURGLARIES UP', 'BURGLARIES DO'))}, ok and seen.get('STILL NO BURGL', 0) > 10 and seen.get('BURGLARS ARE B', 0) > 20 and seen.get('NO NEWS TODAY', 0) > 20, (W, pk))
h = P.run(lambda h: (h.press('Enter'), h.press('Left'), h.press('Esc'))); h2 = P.run(lambda h: (h.press('Enter'), h.press('Minus'), h.press('Esc'))); R.check('B13 the count of false alarms comes after the left and right arrow keys and the + and - keys, too', all(any(w.startswith('In this chart: ') for w in last(x)) and not any(w.startswith('In this chart: ') for w in P.words(x.screens[1])) for x in (h, h2)))
for a, k in ((.5, 0), (60, 101), (.5, 7), (59.9, 20), (7.3, 7)): P.run(lambda h: (h.press('Enter'), h.tap(*K[4]), h.tap(*K[1]), h.answer({'tyA': a, 'tyK': k}), h.press('Esc'), h.press('Esc')))
print('\nE  WHAT THE VIRTUAL CALCULATOR ASKED FOR'); from more_checks import big, more
more(R, P)
print('\nD  THE SCREENS'); layout(R, P)
print('\nZ  THE CHECKED FILE'); checked(R, P)
print('\nM  RANDOM KEYS'); monkey(R, P)
R.end()
