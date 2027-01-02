#!/usr/bin/env python3
"""verify_LaunchLab_beta_ver02.py -- LaunchLab beta ver02, a candidate (round 155, 2 January 2027): S static, A the arithmetic beside Python's own, B behavior, D the screens, E what the Virtual Calculator asked for, Z the checked file, M random keys"""
import itertools, math, os, random, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, 'round155'), os.path.join(HERE, 'round154')]
from labkit import CANCEL, KEYS as K, Prog, REPO, Report, checked, layout, monkey, static
import make_launchlab as MK
R = Report(); P = Prog(os.path.join(REPO, 'candidates', 'LaunchLab_beta_ver02.txt'), 'LaunchLab')
has = lambda h, t: any(t in ' | '.join(P.words(s)) for s in h.screens); last = lambda h: P.words(h.screens[-1]); fl = lambda v: [float(x) for x in v]
box = lambda h: [str(e[1][0]) if isinstance(e[1], (list, tuple)) else str(e[1]) for e in h.log if e[0] == 'MSGBOX']
X = lambda t: round(28 + 5.1 * (t - 30)); TE, DA = MK.TE, MK.DA
print('S  STATIC'); static(R, P, 'lh', ['LH_VALS', 'LaunchLab'], MK.build)
print('\nA  THE ARITHMETIC')
h = P.new(); h.execute('lhInit()'); G = h.globals_
R.check('A1 the lists hold the 23 flights: temperatures and damaged rings of Table 1 of Dalal and others (1989), names, and dates', fl(G['lhT']) == TE and fl(G['lhD']) == DA and list(G['lhFl']) == MK.FL and list(G['lhDt']) == [MK.DT[f] for f in MK.FL])
ok = True
for a in (0, 1):
    h.execute('lhPut(%d)' % a); who = [i for i in range(23) if a or DA[i]]
    for c in range(32, 85):
        G['lhCut'] = float(c); w = [int(x) for x in h.execute('lhCnt()')]; ok &= w == [sum(DA[i] > 0 for i in who if TE[i] < c), sum(TE[i] < c for i in who), sum(DA[i] > 0 for i in who if TE[i] >= c), sum(TE[i] >= c for i in who)]
R.check('A2 the four counts of the two bars at all 53 places of the red line, with 7 and with 23 flights', ok)
def ml(inn):
    t = (np.array([TE[i] for i in inn], float) - 70) / 10; y = np.array([DA[i] > 0 for i in inn], float); b = np.zeros(2); M = np.c_[np.ones(len(t)), t]
    def ll(b): e = M @ b; return (y * e - np.logaddexp(0, e)).sum()
    for _ in range(200):
        p = 1 / (1 + np.exp(-M @ b)); H = M.T @ (M * (p * (1 - p))[:, None]); d = np.linalg.solve(H, M.T @ (y - p)); s = 1
        while ll(b + s * d) < ll(b) and s > 1e-6: s /= 2
        b = b + s * d
        if abs(d).max() < 1e-11: break
    return b, np.linalg.inv(H)
rn = random.Random(5); wb = wp = 0; kinds = {}; it = 0
for n in range(1500):
    if n == 0: inn = list(range(23))
    else: inn = sorted(rn.sample(range(23), rn.randrange(3, 24)))
    G['lhIn'] = [1.0 if i in inn else 0.0 for i in range(23)]; G['lhNin'] = float(len(inn)); h.execute('lhFit()'); kd = int(G['lhKd']); kinds[kd] = kinds.get(kd, 0) + 1
    d = [TE[i] for i in inn if DA[i]]; o = [TE[i] for i in inn if not DA[i]]
    want = 2 if not o else 3 if not d else 6 if len(set(d + o)) == 1 else 4 if max(d) <= min(o) else 5 if min(d) >= max(o) else 1
    if kd != want: wb = 9
    if kd == 1:
        b, V = ml(inn); q = max(1, abs(b).max()); wb = max(wb, abs(float(G['lhB0']) - b[0]) / q, abs(float(G['lhB1']) - b[1]) / q)
        for T in (30, 53, 70, 85):
            u = (T - 70) / 10; e = b[0] + b[1] * u; s = 1.959964 * math.sqrt(V[0, 0] + 2 * u * V[0, 1] + u * u * V[1, 1]); f = lambda z: 1 / (1 + math.exp(-z)) if z > -700 else 0
            wp = max(wp, max(abs(x - y) for x, y in zip(fl(h.execute('lhAt3(%d)' % T)), (f(e), f(e - s), f(e + s)))))
R.check('A3 the curve of 1,500 sets of flights, by the kind it must have %s: constant and slope (%.0e), probability and 95%% limits at four temperatures (%.0e), beside Newton\'s method in numpy' % (kinds, wb, wp), wb < 1e-6 and wp < 1e-6 and len(kinds) >= 5)
# the kinds with no best slope, from the definition: fit the curve with a slope of 40 and of 80 a degree, down and up, and see whether the steeper one is as good or better
ex = lambda z: 1 / (1 + np.exp(-np.clip(z, -700, 700)))
def limit(inn):
    t = np.array([TE[i] for i in inn], float); y = np.array([DA[i] > 0 for i in inn], float); T = np.arange(30, 86)
    if y.min() == y.max(): return 2 if y[0] else 3, np.full(56, y[0])
    if t.min() == t.max(): return 6, np.full(56, y.mean())
    def prof(b):
        lo, hi = -6000., 6000.
        for _ in range(120): a = (lo + hi) / 2; lo, hi = (a, hi) if (y - ex(a + b * (t - 70))).sum() > 0 else (lo, a)
        e = a + b * (t - 70); return a, (y * e - np.logaddexp(0, e)).sum()
    for b, k in ((-80, 4), (80, 5)):
        a, l2 = prof(b)
        if l2 >= prof(b / 2)[1] - 1e-6: return k, ex(a + b * (T - 70))
    return 1, None
S = [list(x) for n in (3, 4) for x in itertools.combinations([i for i in range(23) if TE[i] == 70], n)]
for B in (70, 75):
    for up in (0, 1):
        D_ = [i for i in range(23) if DA[i] and (TE[i] >= B if up else TE[i] <= B)]; O_ = [i for i in range(23) if not DA[i] and (TE[i] <= B if up else TE[i] >= B)]; at = lambda L: [i for i in L if TE[i] == B]
        for _ in range(100): x = set(rn.sample(D_, rn.randint(1, len(D_)))) | set(rn.sample(O_, rn.randint(1, len(O_)))) | {rn.choice(at(D_)), rn.choice(at(O_))}; S.append(sorted(x)) if len(x) >= 3 else None
S += [sorted(rn.sample(range(23), rn.randrange(3, 7))) for _ in range(600)]
bad = []; kn = {}; mixed = 0
for inn in S:
    G['lhIn'] = [1.0 if i in inn else 0.0 for i in range(23)]; G['lhNin'] = float(len(inn)); h.execute('lhFit()'); kd = int(G['lhKd']); k, p = limit(inn); kn[k] = kn.get(k, 0) + 1
    if k != kd: bad.append((inn, k, kd)); continue
    if k == 1: continue
    q = np.array([fl(h.execute('lhAt3(%d)' % t))[0] for t in range(30, 86)]); m = float(G['lhStp']) if k in (4, 5) else None; clean = m is not None and not any(TE[i] == m for i in inn); mixed += m is not None and not clean
    near = [abs(TE[i] - m) for i in inn] if clean else []
    for t in range(30, 86):
        # between the two flights that are nearest to a clean step no fit says where it is, and the program puts it in the middle
        want = p[t - 30] if not clean or abs(t - m) >= min(near) else .5 if t == m else float((t < m) == (k == 4))
        if abs(q[t - 30] - want) > 1e-6: bad.append((inn, k, t, q[t - 30], want))
R.check('A3b the kinds with no best slope, beside fits with a slope of 40 and of 80 a degree, in %s sets of flights %s: the kind, and the curve at all 56 temperatures; in %d of them flights of both kinds were at the temperature of the step, and the curve there is the proportion with damage' % (format(len(S), ','), kn, mixed), not bad and mixed > 200 and len(kn) == 6, bad[:4])
h.execute('lhPut(1)'); b = float(G['lhB0']) - 7 * float(G['lhB1']), float(G['lhB1']) / 10; p = [fl(h.execute('lhAt3(%d)' % t)) for t in (31, 65, 75)]
R.check('A4 with all 23 flights the constant is 15.0429 and the slope -0.23216, the published fit; 31 degrees gives 99.96% (48.2% to over 99.9%)', abs(b[0] - 15.0429) < 1e-4 and abs(b[1] + .23216) < 1e-5 and abs(p[0][0] - .99961) < 1e-4 and abs(p[0][1] - .4816) < 1e-3, (b, p))
tot = 0; lo = 0; W = [[0] * 700 for _ in range(8)]; W[0][0] = 1
for v in TE:
    for k in range(6, -1, -1):
        for s in range(700 - v): W[k + 1][s + v] += W[k][s]
tot = sum(W[7]); lo = sum(W[7][:447])
R.check('A5 of %s ways to draw 7 flights, %s have a sum of 446 or less: 1 in %.0f' % (format(tot, ','), format(lo, ','), tot / lo), (tot, lo) == (245157, 1101) and '245,157' in P.src and '1 in 223' in P.src)
G['lhSn'] = 0.0
for _ in range(100): h.execute('lhMore()')
H = np.array(fl(G['lhH'])); N = H.sum(); E = np.array([sum(W[7][427 + 5 * b:432 + 5 * b]) for b in range(23)]) / tot; pr = lo / tot; z = (float(G['lhSx']) / N - pr) / math.sqrt(pr * (1 - pr) / N); m = E * N > 5; chi = ((H[m] - E[m] * N) ** 2 / (E[m] * N)).sum()
R.check('A6 20,000 shuffles: the red bars are the ones with a difference of 8.4 or more (%d of them; the exact proportion is %.1f standard errors away), and the 23 bars follow the exact distribution (chi-square %.1f for %d bars)' % (float(G['lhSx']), z, chi, m.sum()), sum(H[:4]) == float(G['lhSx']) and abs(z) < 3.5 and chi < 2.5 * m.sum() and N == 20000 and sum(fl(G['lhSl'])) == 7)
d = np.mean([t for t, x in zip(TE, DA) if not x]) - np.mean([t for t, x in zip(TE, DA) if x]); R.check('A7 the real difference is 8.4 degrees, and the edge of the red bars is at its place on the scale', abs(d - 8.4107) < 1e-3 and abs(152.9 + 11.687 * (100 - 446.5 * 23 / 112) - 250) < .5, d)
print('\nB  BEHAVIOR')
h = P.run(lambda h: (h.press('Enter'), h.drag([(X(65), 60), (X(60), 60), (X(50), 60), (0, 60), (319, 60), (X(58), 60)]), h.press('Left'), h.press('Right'), h.press('Right'), h.press('Esc')))
R.check('B1 the opening page; a finger takes the red line along, and it stops at 32 and 84 degrees; the arrow keys move it by one degree', 'LaunchLab' in P.words(h.screens[0]) and has(h, 'Colder than 32 degrees: 0 of 0') and has(h, 'Colder than 84 degrees: 7 of 7') and float(h.globals_['LH_VALS'][0]) == 59 and h.ret == 'LaunchLab: colder than 59: 3 of 3 had damage; warmer: 4 of 4; see LH_VALS', h.ret)
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[1]), h.tap(*K[1]), h.tap(*K[1]), h.press('Esc')))
R.check('B2 Add puts in the 16 flights, Hide takes them out, and the bars read 4 of 4 and 3 of 19', has(h, '65 degrees or warmer: 3 of 19 had damage') and has(h, '65 degrees or warmer: 3 of 3 had damage') and [int(x) for x in h.globals_['LH_VALS'][:6]] == [65, 4, 4, 3, 19, 23])
ok = True
for i in range(23):
    def s(h):
        h.press('Enter'); h.tap(*K[1]); q = P.new(); q.execute('lhInit()'); g = q.globals_; h.tap(int(g['lhX'][i]), int(g['lhY1'][i])); h.tap(*K[2]); h.tap(int(g['lhX'][i]), int(g['lhY2'][i])); h.tap(int(g['lhX'][i]), int(g['lhY2'][i])); h.press('Esc'); h.press('Esc')
    h = P.run(s); n = MK.FL[i]; ok &= has(h, 'Flight %s, %s: %d degrees, %s damaged.' % (n, MK.DT[n], TE[i], ('no ring', '1 ring', '2 rings', '3 rings')[DA[i]])) and has(h, '22 of the 23 flights are in.') and int(h.globals_['LH_VALS'][5]) == 23
R.check('B3 a tap on each of the 23 dots names that flight on page 1, and leaves it out and brings it back on page 2', ok)
def s(h):
    h.press('Enter'); h.tap(*K[2]); h.tap(*K[1]); h.press('Down'); h.tap(*K[1]); h.tap(*K[1]); h.press('Up'); h.tap(*K[1]); h.press('Up'); h.tap(*K[1]); h.tap(*K[2]); h.tap(*K[2]); [(h.press('Down'), h.tap(*K[1])) for _ in range(0)]; h.tap(*K[4]); h.press('Left'); h.press('Left'); h.press('Right'); h.drag([(X(40), 100), (X(60), 100), (319, 100), (0, 100), (X(53), 100)]); h.tap(*K[3]); h.press('Esc')
h = P.run(s)
R.check('B4 the curve: Out with no flight picked says what to do; the arrow keys pick flights; In and Out; Add and Hide; 31 degrees; the red line stops at 30 and 85; Back', len(box(h)) == 1 and box(h)[0].startswith('No flight is picked') and has(h, 'At 31 degrees, the curve says ') and has(h, 'At 85 degrees, the curve says ') and has(h, 'At 30 degrees, the curve says ') and 'does cold weather matter' in last(h)[0], box(h))
def s(h):
    h.press('Enter'); h.tap(*K[2])
    for i in range(4): h.press('Down'); h.tap(*K[1])
    [h.press('Down') for _ in range(7)]; h.tap(*K[1])
    h.press('Esc'); h.press('Esc')
h = P.run(s)
R.check('B5 at least 3 flights must stay in: the message, and nothing is changed', any(b.startswith('At least 3 flights') for b in box(h)) and int(h.globals_['LH_VALS'][5]) == 3, box(h))
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[3]), h.tap(*K[1]), h.tap(*K[1]), h.tap(*K[2]), h.tap(100, 100), h.tap(*K[3]), h.tap(*K[3]), h.press('Esc'), h.press('Esc')))
R.check('B6 Shuffle: 200 shuffles, then 400 and 600; the empty button and a tap on the plot do nothing; Back; the shuffles are kept', has(h, ' of 200 shuffles') and has(h, ' of 600 shuffles') and not has(h, ' of 800 shuffles') and int(h.globals_['LH_VALS'][9]) == 600)
def s(h): h.press('Enter'); h.tap(*K[6]); h.choose(5); [h.answer({'seS': v}) for v in (-1, 10000, 2.5)]; h.answer(CANCEL); h.tap(*K[6]); h.choose(5); h.answer({'seS': 77}); h.tap(*K[3]); h.tap(*K[6]); h.choose(5); h.answer({'seS': 77}); h.press('Esc'); h.press('Esc')
h = P.run(s, 3); h2 = P.run(s, 9)
R.check('B7 Settings: a seed below 0, above 9,999, or with decimals is refused, Cancel changes nothing, and seed 77 gives the same shuffles on two calculators', len(box(h)) == 3 and all('whole number from 0 to 9,999' in b for b in box(h)) and fl(h.globals_['lhH']) == fl(h2.globals_['lhH']) and sum(fl(h.globals_['lhH'])) == 200, box(h))
def s(h):
    h.press('Enter')
    for m in (2, 3, 1, 0): h.tap(*K[6]); h.choose(m)
    h.press('Enter'); h.choose(4); h.press('Esc'); h.press('Enter'); h.choose(6); h.press('Esc'); h.tap(*K[6]); h.choose(7)
h = P.run(s); R.check('B8 every item of the menu, its Cancel, and Enter as its key; Quit ends the program', h.ret.startswith('LaunchLab: ') and has(h, 'LaunchLab help 5/6: What happened'), h.ret)
def s(h):
    h.press('Enter'); h.tap(*K[5]); h.press('Enter'); [h.press('Right') for _ in range(3)]; [h.press('Left') for _ in range(5)]; [h.press('Right') for _ in range(6)]
    for p in range(1, 7): h.tap(*K[5]); h.tap(100, 100); [h.press('Right') for _ in range(p - 1)]; h.press('Esc')
    h.tap(*K[5]); h.press('Esc'); h.tap(*K[4]); h.press('Right'); h.press('Esc'); h.tap(*K[2]); h.tap(*K[5]); h.press('Esc'); h.press('Esc'); h.tap(*K[3]); h.tap(*K[5]); h.press('Esc'); h.tap(*K[4]); h.press('Esc'); h.press('Esc'); h.press('Esc')
h = P.run(s); tops = [P.words(x)[0] for x in h.screens]; fol = lambda a, b: any(t.startswith(b) and tops[i - 1].startswith(a) for i, t in enumerate(tops))
R.check('B9 Help: the page on the result, then pages 1 to 6, forward and back, Esc on each; Story opens page 5, the curve page 3, and the shuffles page 4', all(any(t.startswith('LaunchLab help %d/6' % i) for t in tops) for i in range(1, 7)) and fol('LaunchLab: how probable', 'LaunchLab help 3/6') and fol('LaunchLab: could', 'LaunchLab help 4/6') and fol('LaunchLab: does', 'LaunchLab help 5/6'))
for sd in range(1, 31):
    def s(h):
        q = random.Random(sd); h.press('Enter'); h.tap(*K[1]) if sd % 2 else None; h.tap(*K[2])
        for i in range(14):
            h.press('Down' if q.random() < .7 else 'Up'); h.tap(*K[1]); h.drag([(X(q.randrange(31, 84)), 100), (q.randrange(20, 319), 100)])
            if i % 5 == 4: h.press('Esc'); h.drag([(X(q.randrange(31, 84)), 70), (q.randrange(20, 319), 60)]); h.tap(*K[2])
    P.run(s, sd, leftover_ok=True)
def s(h): h.press('Enter'); h.tap(*K[1]); h.tap(*K[2]); h.press('Down'); h.tap(*K[1]); h.press('Esc'); h.tap(*K[2]); h.press('Down'); h.tap(*K[1]); h.press('Esc'); h.press('Esc')
h = P.run(s); R.check('B10 back on the first page, one flight that is left out is called one, and two are called two', has(h, '1 of the 23 flights is left out.  Tap Add to put it in.') and has(h, '2 of the 23 flights are left out.  Tap Add to put them in.'))
def s(h):
    q = P.new(); q.execute('lhInit()'); g = q.globals_; at = lambda i: h.tap(int(g['lhX'][i]), int(g['lhY2'][i])); D70 = [i for i in range(23) if TE[i] == 70 and DA[i]]; h.press('Enter'); h.tap(*K[1]); h.tap(*K[2])
    for i in range(23):
        if (not DA[i] and TE[i] < 70) or (DA[i] and TE[i] > 70) or i == D70[0]: at(i)
    [h.press('Right') for _ in range(5)]; h.press('Left'); h.press('Right'); h.press('Right')
    for i in range(23):
        if (DA[i] and TE[i] < 70) or (not DA[i] and TE[i] > 70): at(i)
    h.tap(*K[4]); h.press('Esc'); h.press('Esc')
h = P.run(s); W = [P.words(x) for x in h.screens]; see = lambda *t: any(all(any(w.startswith(a) for w in x) for a in t) for x in W)
R.check('B11 flights of both kinds only at 70 degrees, 1 of 3 with damage there: the curve says 100% at 69 degrees, 33% at 70, and 0% at 71, and the sentence names 70; with the flights at 70 degrees alone the curve is flat at 33%; and the first page does not speak of a picked flight that is not on it',
        see('At 69 degrees, the curve says 100%.', 'Now a step fits best: the two kinds overlap only at 70 degrees.') and see('At 70 degrees, the curve says 33%.', 'Now a step fits best: the two kinds overlap only at 70 degrees.', 'There is no best curve') and see('At 71 degrees, the curve says 0%.', 'Now a step fits best: the two kinds overlap only at 70')
        and see('At 31 degrees, the curve says 33%.', 'The curve is flat, because every flight that is in was at 70 degrees.', 'Tap a hollow dot to bring in a flight at another temperature.', '3 of the 23 flights are in.') and 'Tap a dot to read about that flight.' in last(h) and not any(w.startswith('Flight ') for w in last(h)), last(h))
print('\nE  WHAT THE VIRTUAL CALCULATOR ASKED FOR'); from more_checks import big, more
more(R, P)
w = big(R, P, ['lhInit()', 'lhShuf()'], {'lhSn': 99800.0, 'lhSx': 445.0, 'lhH': [4339.0] * 23, 'lhPg': 3.0}, ['lhDraw3()'], 'the page of shuffles after 99,800 of them'); R.check('E4 its sentence is whole', 'In 445 of 99,800 shuffles, the difference was 8.4 degrees or more.' in w, w)
print('\nD  THE SCREENS'); layout(R, P)
print('\nZ  THE CHECKED FILE'); checked(R, P)
print('\nM  RANDOM KEYS'); monkey(R, P)
R.end()
