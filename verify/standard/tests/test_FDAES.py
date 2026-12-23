#!/usr/bin/env python3
"""test_FDAES.py -- the four-point standard, FDAES: every form, menu, key, tap and drag at its unusual entries.
The right answers are worked out here: sums and means of the tables with exact decimals, P(age >= t) from the error function (held against
R's pnorm, numbers below). The Willems and Liversidge tables are the copies typed on their own from the papers for the script
extras/fdaes/verify_FDAES_v3.9b.py. The Bang & Ramm rows are the program's own (no second copy is in the repository): there the way from the
menu to the row and the arithmetic are tested, not the typing. Run from any folder; no R and no network needed."""
import os, sys, re, math, random, itertools
from decimal import Decimal as D, ROUND_HALF_UP
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'round105', 'test'))
from oldnew import *
from kit_box import box
FILE = 'programs/FDAES_beta_ver07.txt'; E, X = K(30), K(4); tried = [0]
def ok(what, c, n=1): tried[0] += n; T.ok(what, bool(c))
class Once(S):
    "one program, loaded once, run many times: each run starts as from the Program Catalog"
    # the calculator works in decimal with 12 digits: 8.415 is 8.42 there, and 8.41 in the binary numbers of the PC runner
    def b_ROUND(s, a, n):
        v = D('%.12g' % s.num(a)).quantize(D(1).scaleb(-int(n)), ROUND_HALF_UP); return int(v) if n <= 0 else s.nrm(float(v))
    def b_STRING(s, x, *a):
        if len(a) > 1 and a[0] == 2 and isinstance(x, (int, float)): return str(D('%.12g' % x).quantize(D(1).scaleb(-int(a[1])), ROUND_HALF_UP))
        return ppl2.fmt(x, *a[:2])
    def play(s, ev):
        s.G.update({k: s.cp(v) for k, v in G0.items()}); s.H.clear(); s.H.update(H0); s.ev = [E] + list(ev); s.shots = []; s.msgs = []; s.menus_ = []; s.forms_ = []; s.t0 = []; s.ret = None; s.nst = s.ticks = s.pol = s.last = 0; s.pend = None; return s.go()
PR = Once(FILE, []); G0 = {k: PR.cp(v) for k, v in PR.G.items()}; H0 = dict(PR.H); run = PR.play
SRC = open(src(FILE), encoding='utf-8').read(); QUIT = [P('Exit'), E]; LEAVE = [P('Exit'), P('Leave'), E]
def r(v, d): return str((v if isinstance(v, D) else D('%.12g' % float(v))).quantize(D(1).scaleb(-d), ROUND_HALF_UP))
def sf(m, s, t=18): return 50 * math.erfc((t - float(m)) / float(s) / math.sqrt(2))
def pct(v): return ' < 0.1%' if v < .1 else ' > 99.9%' if v > 99.9 else ' = %s%%' % r(v, 1)
def p2(v): return pct(v).replace(' = ', '').strip()
def band(v): v = float(r(v, 1)); return 'probably ≥ 18' if v >= 95 else 'probably < 18' if v <= 5 else 'uncertain'
def ci(m, s, k, cap=True): return '[%s, %s]' % (r(max(0, float(m) - k * float(s)), 1), '> 110' if cap and float(m) + k * float(s) > 110 else r(float(m) + k * float(s), 1))
def texts(z, head=None): return [t for e, l in z.shots if e[0] in ('key', 'tap') and l and (head is None or l[0].startswith(head)) for t in l]
print('0. The references'); R_ = [(25.53, 12.5, 72.654604), (27.06, 5.16, 96.043991), (27.06, 6.45, 91.993748), (15.938074, 1.105491, 3.107898)]
ok('P(age >= 18) here = R, pnorm((m - 18)/s), at 4 settings', all(abs(sf(m, s) - v) < 2e-5 for m, s, v in R_), 4)
tx = open(os.path.join(H, '..', '..', '..', 'extras', 'fdaes', 'verify_FDAES_v3.9b.py'), encoding='utf-8').read(); ns = {}; exec(tx[tx.index('W_TEETH = ['):tx.index('# the paper\'s test of the adapted')], ns); ns2 = {}; exec(tx[tx.index('L_TEETH = ['):tx.index("STG = 'ABCDEFGH'")], ns2)
W = {1: [ns['W_BOYS'][t] for t in ns['W_TEETH']], 2: [ns['W_GIRLS'][t] for t in ns['W_TEETH']]}; LT = ns2['L_TEETH']; LX = {(LT.index(f[0]), 'ABCDEFGH'.index(f[1])): f[2:] for f in map(str.split, ns2['LX_ROWS'].strip().split('\n'))}; L9 = {LT.index(f[0]): f[2:] for f in map(str.split, ns2['L9_ROWS'].strip().split('\n')) if f[1] == 'H'}
def lx(sx, t, s): f = LX.get((t, s)); return None if f is None else tuple(map(D, {1: (f[4], f[6]), 2: (f[0], f[2]), 0: (f[8], f[10])}[sx]))
def lh(sx, t): return D(L9[t][2] if sx == 1 else L9[t][0])
z = run([]); PR.ends = 0; f = PR.ns; bad = [(sx, t, s) for sx in (1, 2) for t in range(7) for s in range(8) if (None if f['f_FDWSC'](sx, t + 1, s + 1) < -50 else D(repr(float(f['f_FDWSC'](sx, t + 1, s + 1))))) != (None if W[sx][t][s] is None else D(W[sx][t][s]))]
bad += [(sx, t, s) for sx in (0, 1, 2) for t in range(7) for s in range(7) if [f['f_FDLVMN'](sx, t + 1, s + 1), f['f_FDLVSD'](sx, t + 1, s + 1)] != [float(v) for v in (lx(sx, t, s) or (0, 0))]] + [(sx, t) for sx in (0, 1, 2) for t in range(7) if f['f_FDLVH'](sx, t + 1) != float(lh(sx, t))]
ok('every score of Willems (112) and every mean, SD and floor of Liversidge (315) = the copies typed separately from the papers %s' % bad[:3], not bad, 427)
print('\n1. Seven teeth: Willems and Liversidge')
def stage(st):
    ev = [P('Willems 2001')]
    for c in st: ev += [K(8), E, P(c + 1)]
    return ev + [K(50)]
def setup(sx, an=0): return [P('Setup'), P(sx + 1), P(an + 1), E]
def expect(st, sx):
    "what the two pages must say, and what may be pooled"
    say = []; no = []; pool = {}
    sums = {q: None if any(c == 0 or W[q][i][c - 1] is None for i, c in enumerate(st)) else sum(D(W[q][i][c - 1]) for i, c in enumerate(st)) for q in (1, 2)}; use = [sx] if sx else [1, 2]; wb = lb = None
    if all(sums[q] is not None for q in use):
        m = sum(sums[q] for q in use) / len(use); sd = {1: .9, 2: 1.3}[sx] if sx else math.sqrt((.81 + 1.69) / 2 + (float(sums[1] - sums[2]) / 2) ** 2)
        if all(c == 8 for c in st[2:]): say += ["No P(age ≥ 18), nothing to pool."]
        else:
            p = sf(sums[sx], sd) if sx else (sf(sums[1], .9) + sf(sums[2], 1.3)) / 2; wb = p; pool['Willems 2001'] = (float(m), sd); say += ['= Dental age %s yr' % r(m, 2), '68%: ' + ci(m, sd, 1, False), '95% (2 SD): ' + ci(m, sd, 2, False)]
    else: say += ['No age: Willems (2001) adds a score']
    a = [lx(sx, i, c - 1) for i, c in enumerate(st) if 0 < c < 8]; a = [v for v in a if v]; h = [lh(sx, i) for i, c in enumerate(st) if c == 8]
    if a:
        m = sum(v[0] for v in a) / len(a); si = math.sqrt(sum(float(v[1]) ** 2 for v in a)) / len(a); st_ = sum(v[1] for v in a) / len(a); say += ['= Mean of %d t' % len(a), ': %s yr' % r(m, 2), *(['SE: %s yr' % r(si, 2)] if len(a) == 1 else ['SE if independent: %s yr' % r(si, 2), 'SE if they move together: %s yr' % r(st_, 2)])]
        if h: say += ['At H: at least %s yr' % r(max(h), 2)]
        if h and max(h) > m: say += ['and the pool is not offered it.']
        else: lb = sf(m, st_); pool['Liversidge 2006'] = (float(m), float(st_))
    else: say += ['No estimate']
    return say, wb, lb, pool
rr = random.Random(4); ST = [[8] * 7, [7] * 7, [1] * 7, [8, 8, 7, 8, 8, 8, 8], [7, 8, 8, 8, 8, 8, 8], [7, 7, 8, 8, 8, 8, 8], [0, 0, 0, 0, 0, 0, 7], [0, 0, 0, 0, 0, 0, 8], [0, 0, 0, 0, 1, 0, 0], [1, 0, 0, 0, 0, 0, 0], [8, 0, 0, 0, 0, 0, 1], [4] * 7, [3, 3, 3, 1, 1, 4, 1], [8, 8, 8, 8, 8, 8, 7], [0, 7, 7, 7, 7, 7, 7], [3, 4, 4, 1, 1, 4, 1]]
ST += [[rr.choice((0, 3, 4, 5, 6, 7, 7, 8, 8)) if rr.random() < .3 else rr.randint(4, 8) for _ in range(7)] for _ in range(74)]
for sx in (0, 1, 2):
    bad = []; nb = 0
    for st in ST:
        if not any(st): continue
        z = run(setup(sx) + stage(st) + [GO, P('Two ways'), GO, P('No') if expect(st, sx)[3] else P('Go on')] + QUIT); say, wb, lb, pool = expect(st, sx); l = texts(z); wt = texts(z, 'WILLEMS'); lt = texts(z, 'LIVERSIDGE'); b = lambda t: next((q for q in t if '(FDAES' in q), None)
        items = z.menus_[-3][1] if len(z.menus_) > 2 else []
        if z.err or any(not any(q in t for t in wt + lt) for q in say) or (b(wt) is None) != (wb is None) or (b(lt) is None) != (lb is None) or (wb is not None and (pct(wb) not in b(wt) or band(wb) not in wt)) or (lb is not None and (pct(lb) not in b(lt) or band(lb) not in lt)) or sorted(i.split(' (')[0] for i in items if '200' in i) != sorted(pool): bad.append((st, z.err, items, [q for q in say if not any(q in t for t in wt + lt)]))
        nb += 1
    ok('Setup sex %s: %d stagings (all A, all H, one tooth, skipped teeth, stages with no score): sums, SEs, P, band, intervals and the offer to the pool %s' % (('unknown', 'male', 'female')[sx], nb, bad[:1]), not bad, 7 * nb)
z = run([P('Willems 2001'), K(50)] + QUIT); ok('Done with no tooth staged: ' + z.msgs[0], z.err is None and z.msgs == ['No teeth staged. Nothing stored.'] and z.ret.endswith('no estimate'))
z = run([P('Willems 2001'), K(8), E, P(9), X] + QUIT); ok('Cancel after a staging: nothing stored, no page', z.err is None and not z.msgs and z.ret.endswith('no estimate'))
z = run([P('Willems 2001')] + [K(7)] * 2 + [K(12)] * 2 + [K(2)] * 10 + [K(8)] * 9 + [K(2)] * 3 + [E, P(0), TAP(37, 60), TAP(24, 110), TAP(24, 110), TAP(160, 5), K(50), GO, P('No')] + QUIT); l = texts(z, 'LIVERSIDGE'); ok('arrows past both ends, a stage above H, Cancel in the stage menu, a stage tapped twice (cleared): %s' % [t for t in l if re.match(r'3\d ', t)], z.err is None and [t[:4] for t in l if re.match(r'3\d ', t)] == ['37 C'], 28)
print('\n2. Lamendin and Prince-Ubelaker')
PU = {(1, 1): (.15, .29, .39, 23.17, 9.576177), (2, 1): (1.10, .31, .39, 11.82, 10.41143), (1, 2): (1.04, .31, .47, 1.70, 8.115402), (2, 2): (1.63, .48, .48, -8.41, 11.89553)}
HT = [(15, 3, 6), (5, 0, 0), (35, 0, 0), (35, 35, 35), (5, 5, 5), (13, 3, 7), (12.3456, 1.1, 2.2), (15, 0, 15), (15, 15, 0), (10, .001, .001), (20, 6.5, 0), (22.5, 2, 3)]; n = 0; bad = []
for sx, an in itertools.product((0, 1, 2), (0, 1, 2, 3)):
    for rh, pe, tr in HT:
        z = run(setup(sx, an) + [P('Lamendin'), E, F(rh, pe, tr), GO, P('Neither')] + QUIT); l = texts(z, 'LAMENDIN 1992 / P-U'); a, b = pe * 100 / rh, tr * 100 / rh; la = .18 * a + .42 * b + 25.53; c = PU.get((sx, an)); pu = c and c[0] * rh + c[1] * a + c[2] * b + c[3]; inn = c and 25 <= pu <= 99; m, s = (pu, c[4]) if inn else (la, 12.5)
        say = ['= %s yr (Lamendin 1992)' % r(la, 2), '95% (2 SD): ' + ci(la, 12.5, 2), '68%: ' + ci(la, 12.5, 1)] + (['= %s yr (P-U 2002)' % ('< 0' if pu < 0 else r(pu, 2))] if c else ['P-U 2002: needs sex and white or']) + (['95% (2 SD): ' + ci(pu, c[4], 2), 'SEE ' + r(c[4], 2)] if inn else []) + (["Outside P-U's sample (25-99, p 108):"] if c and not inn else []) + (['==> Lamendin under 40: unreliable.'] if la < 40 else [])
        if z.err or any(not any(q in t for t in l) for q in say) or not any(pct(sf(m, s)) in t for t in l if '(FDAES' in t) or band(sf(m, s)) not in l or ('Prince-Ubelaker 2002' in z.menus_[-2][1]) != bool(inn) or any('(rounded)' in t for t in l) != (abs(a - round(a, 2)) + abs(b - round(b, 2)) > 1e-7): bad.append((sx, an, rh, pe, tr, z.err, [q for q in say if not any(q in t for t in l)]))
        n += 1
ok('%d pages, 12 sets of heights (0, equal to the root, 5 and 35 mm) for every sex and ancestry %s' % (n, bad[:1]), not bad, 3 * n)
for h, w in (((0, 0, 0), '5 to 35 mm'), ((-3, 0, 0), '5 to 35 mm'), ((4.999, 1, 1), 'RH = 4.999 mm'), ((35.001, 1, 1), 'RH = 35.001 mm'), ((1000000, 1, 1), 'FDAES takes 5 to 35 mm'), ((15, -.1, 1), '0 mm or more'), ((15, 1, -1), '0 mm or more'), ((15, 15.001, 1), '(15.001 mm) cannot'), ((15, 1, 16), 'exceed the root height'), (None, 'Cancelled')):
    z = run([P('Lamendin'), E, F(*h) if h else F()] + QUIT); ok('heights %s refused: %s' % (h, z.msgs[0].replace('\n', ' ')), z.err is None and w in z.msgs[0] and 'Nothing stored' in z.msgs[0] and z.ret.endswith('no estimate'))
z = run(setup(1, 1) + [P('Lamendin'), E, F(12.186667, 0, 0), GO, P('Neither')] + QUIT); l = texts(z, 'LAMENDIN 1992 / P-U'); ok("an estimate just below P-U's 25 years is not shown as 25.00: %s" % [t for t in l if '(P-U 2002)' in t], z.err is None and any('24.998' in t for t in l) and "Outside P-U's sample (25-99, p 108):" in l)
print('\n3. Johanson')
WT = (5.14, 2.30, 4.14, 3.71, 5.57, 8.98)
for sc in ((3,) * 6, (.5, 0, 0, 0, 0, 1.5), (0, 0, 0, 0, 0, 1), (1.5, 0, 0, 0, 0, 0), (0, 3, 0, 0, 0, 0), (1, 1.5, .5, .5, 0, 2.5), (.5,) * 6, (0, 0, 0, 0, 1.5, 0), (0, 0, 0, 0, 1, 0)):
    for k, s in ((1, 6.0), (2, 5.16)):
        m = 11.02 + sum(a * b for a, b in zip(sc, WT)); lo = m < 18; z = run([P('More'), P('Johanson'), E, F(*sc), P(k)] + ([] if lo else [GO, P('No')]) + QUIT); l = texts(z, 'JOHANSON (1971) result')
        ok('scores %s, %s: %s' % (sc, '1 tooth' if k == 1 else '2+ teeth', z.msgs[0][:60] if lo else 'Age = %s yr,%s' % (r(m, 3), pct(sf(m, s)))), z.err is None and (lo and 'no Johanson age below 18' in z.msgs[0] and r(m, 1) in z.msgs[0] and 'Nothing stored' in z.msgs[0] or not lo and 'Age = %s yr' % r(m, 3) in l and '68%: ' + ci(m, s, 1) in l and '95% (2 SD): ' + ci(m, s, 2) in l and any(pct(sf(m, s)) in t for t in l if '(FDAES' in t) and band(sf(m, s)) in l))
for sc in ((3.5, 0, 0, 0, 0, 0), (-.5, 0, 0, 0, 0, 3), (.25, 0, 0, 0, 0, 3), (.5004, 0, 0, 0, 0, 3), (0, 0, 0, 0, 0, 1000000), None):
    z = run([P('More'), P('Johanson'), E, F(*sc) if sc else F()] + QUIT); ok('scores %s refused: %s' % (sc, z.msgs[0].replace('\n', ' ')), z.err is None and '0, 0.5, 1, 1.5, 2, 2.5, or 3' in z.msgs[0] and z.ret.endswith('no estimate'))
z = run([P('More'), P('Johanson'), E, F(*(3,) * 6), P(0)] + QUIT); ok('Cancel at the number of teeth', z.msgs == ['Cancelled. Nothing stored.'])
print('\n4. Bang & Ramm: all 48 ways through the menus')
tab = {t: [float(v) for v in re.findall(r'-?\d+\.?\d*', re.search(r'fdBR%d := \{(.*?)\};' % t, SRC, re.S).group(1))] for t in (8, 9, 10, 11)}
TEETH = [('Upper central', ('Right', 'Left')), ('Upper lateral', ('Right', 'Left')), ('Upper canine', ('Right', 'Left')), ('Upper first', None), ('Upper second', ('Right', 'Left')), ('Lower central', ('Right', 'Left')), ('Lower lateral', ('Right', 'Left')), ('Lower canine', ('Right', 'Left')), ('Lower first', ('Right', 'Left')), ('Lower second', ('Right', 'Left')), ('Upper molar', ('Mesial', 'Distal', 'Palatal')), ('Lower molar', ('Mesial', 'Distal'))]
ROW = {}; k = 0
for nm in ('Upper central', 'Upper lateral', 'Upper canine', 'Upper first', 'Upper second', 'Lower central', 'Lower lateral', 'Lower canine', 'Lower first', 'Lower second'):          # the papers' order: rows 1 to 19
    for sd in dict(TEETH)[nm] or (None,): ROW[nm, sd] = k; k += 1
for nm, sd in (('Upper molar', 'Mesial'), ('Lower molar', 'Mesial'), ('Upper molar', 'Distal'), ('Lower molar', 'Distal'), ('Upper molar', 'Palatal')): ROW[nm, sd] = k; k += 1
def br(c, row, x):
    if x <= 9: a = tab[7 + c][row * 4:row * 4 + 4]; return a[0] + a[1] * x + a[2] * x * x, a[3]
    a = tab[9 + c][row * 3:row * 3 + 3]; return a[0] + a[1] * x, a[2]
root = lambda c, nm, sd, x: [P(c), P(nm)] + ([P(sd)] if sd else []) + [F(x) if x is not None else F()]
for x in (0, 6, 9, 9.004, 11, 25):
    bad = []
    for c, (nm, sds) in itertools.product((1, 2), TEETH):
        for sd in sds or (None,):
            m, s = br(c, ROW[nm, sd], x); hi = m > 110; z = run([P('More'), P('Bang'), E] + root(c, nm, sd, x) + ([] if hi else [GO, P('No:'), P('No')]) + QUIT); l = texts(z, 'BANG & RAMM (1970)  root 1')
            if z.err or (hi and not ('above 110' in z.msgs[0] and z.msgs[1] == 'No root measured. Nothing stored.')) or (not hi and not ('= %s yr' % r(m, 2) in l and any(t.startswith('SA = %s yr' % r(s, 2)) for t in l) and any(t.startswith('95% (2 SA): ' + ci(m, s, 2)) for t in l) and any(pct(sf(m, s)) in t for t in l if '(FDAES' in t) and band(sf(m, s)) in l and any(t.startswith('X = %s mm, %s 9.0' % (('%.2f' % x) if x != 9.004 else '9.004', '≤' if x <= 9 else '>')) for t in l) and any('X near 9.0 mm' in t for t in l) == (8 <= x <= 10) and any('X > 14 mm' in t for t in l) == (x > 14))): bad.append((c, nm, sd, x, z.err, l))
    ok('X = %s mm: age, SA, interval, P and the notes at 9.0 and 14 mm, 48 roots %s' % (x, bad[:1]), not bad, 48)
for x, w in ((-.1, '0 to 25 mm'), (25.1, '0 to 25 mm'), (1e6, '0 to 25 mm'), (None, 'Cancelled')): z = run([P('More'), P('Bang'), E] + root(1, 'Upper central', 'Right', x) + QUIT); ok('X = %s refused: %s' % (x, z.msgs[0].replace('\n', ' ')), z.err is None and w in z.msgs[0] and z.msgs[-1] == 'No root measured. Nothing stored.')
for ev in ([P(0)], [P(1), P(0)], [P(1), P('Upper canine'), P(0)], [P(1), P('Upper molar'), P(0)]): z = run([P('More'), P('Bang'), E] + ev + QUIT); ok('Cancel at menu %d: nothing stored' % len(ev), z.err is None and z.msgs == ['No root measured. Nothing stored.'])
RT = [(2, 'Upper second', 'Left', 6), (1, 'Lower lateral', 'Left', 11), (1, 'Upper molar', 'Palatal', 0), (1, 'Upper first', None, 9)]
for n in (2, 3, 4):
    a = [br(c, ROW[nm, sd], x) for c, nm, sd, x in RT[:n]]; m = sum(v[0] for v in a) / n; s = math.sqrt(sum(v[1] ** 2 for v in a) + 85 * n * (n - 1)) / n; ev = []
    for i, q in enumerate(RT[:n]): ev += root(*q) + [GO, P('Yes: add') if i < n - 1 else P('No:')]
    z = run([P('More'), P('Bang'), E] + ev + [GO, P('No')] + QUIT); l = texts(z, 'BANG & RAMM: one'); ok('%d roots of one person: %s yr, S_A %s' % (n, r(m, 2), r(s, 2)), z.err is None and '= %s yr' % r(m, 2) in l and '= %s yr' % r(s, 2) in l and any(pct(sf(m, s)) in t for t in l) and any('leaves out' in t for t in l) == (n > 2))
ok('the two-root example is R\'s: 63.106, 9.2329', abs(sum(br(c, ROW[a, b], x)[0] for c, a, b, x in RT[:2]) / 2 - 63.106) < 1e-9)
z = run([P('More'), P('Bang'), E] + root(1, 'Upper canine', 'Left', 5) + [GO, P('Yes: add'), P(2), P('Upper canine'), P('Left'), P('Finish with 1 root'), P('No')] + QUIT); ok('the same root twice, intact and in section: ' + z.msgs[0].replace('\n', ' '), 'already in this' in z.msgs[0])
z = run([P('More'), P('Bang'), E] + root(1, 'Upper canine', 'Left', 5) + [GO, P('Yes: add')] + root(1, 'Upper central', 'Right', 30) + [P('Add another root')] + root(1, 'Upper central', 'Right', 6) + [GO, P('No:'), GO, P('No')] + QUIT); ok('a wrong X at the second root: the person is not ended without a word (beta ver05): %s' % [m[0] for m in z.menus_ if 'not added' in m[0]], z.err is None and any(m[0] == 'This root was not added' and m[1][0] == 'Finish with 1 root' for m in z.menus_) and z.has('BANG & RAMM: one'))
sc = next(c for c in itertools.product([x / 2 for x in range(7)], repeat=6) if 17.955 <= 11.02 + sum(a * b for a, b in zip(c, WT)) < 17.965); z = run([P('More'), P('Johanson'), E, F(*sc), P(1)] + QUIT); ok('an age of 17.96 is not refused as "18.0 yr", below 18: ' + z.msgs[0][:60], z.err is None and z.msgs[0].startswith('These scores give 17.96 yr.'))
print('\n5. M3')
MI = {('Mandible', 1): (6.1, 29.4, 40.5, 56.0, 90.1), ('Mandible', 2): (11.3, 27.4, 43.2, 69.8, 92.2), ('Maxilla', 1): (15.9, 27.8, 44.0, 46.8, 85.3), ('Maxilla', 2): (9.7, 28.4, 50.4, 63.3, 89.6)}; ZN = ['unlikely to be 18 (grades A-D)'] + ['about a coin toss (grades E-G)'] * 3 + ['reasonably confident ≥ 18 (grade H)']
for j, sx in itertools.product(('Mandible', 'Maxilla'), (0, 1, 2)):
    bad = []
    for g in range(5):
        z = run(setup(sx) + [P('M3 Thr'), P(j), P(g + 2), E, GO] + QUIT); l = texts(z, 'M3 THRESHOLD'); v = MI.get((j, sx), (0,) * 5)[g]
        good = ('P(age ≥ 18) = %s%%' % r(v, 1) in l and 'P(age  < 18) = %s%%' % r(100 - v, 1) in l) if sx else ('P(age ≥ 18), males   = %s%%' % r(MI[j, 1][g], 1) in l and 'P(age ≥ 18), females = %s%%' % r(MI[j, 2][g], 1) in l)
        if z.err or not good or ZN[g] not in l or 'Not an age estimate; not pooled.' not in l: bad.append((g, z.err, l))
    ok('%s, sex %s: grades D to H %s' % (j, ('unknown', 'male', 'female')[sx], bad[:1]), not bad, 5)
z = run([P('M3 Thr'), P(1), P(1), P('M3 Thr'), P(0), P('M3 Thr'), P(1), P(0), P('M3 Thr'), P(3), E, E, P('M3 Thr'), P(4), GO] + QUIT); ok('absent, Cancel at both menus, the misprint, the help', z.err is None and len(z.msgs) == 1 and 'grades D to H' in z.msgs[0], 5)
for n_ in (1, 2):
    z = run(setup(1) + stage([5] * n_ + [0] * (7 - n_)) + [GO, P(0)] + QUIT); l = sorted({t for e, q in z.shots for t in q if re.match(r'Liversidge [\d.]+ yr, SE', t)}); ok('the tooth chart with %d tooth or teeth: %s' % (n_, l[-1:]), z.err is None and l and any('together' in t for t in l) == (n_ > 1) and any('together' not in t for t in l))      # beta ver06: one tooth has one SE
print('\n6. The pool')
jo = lambda m, k=2, add=(): [P('More'), P('Johanson'), E, F(*m), P(k), GO, P('Yes')] + list(add); JM = lambda m: 11.02 + sum(a * b for a, b in zip(m, WT)); other = [P('Add it')]
lam = lambda h, add=(): [P('Lamendin'), E, F(*h), GO, P('Lamendin 1992')] + list(add); LM = lambda h: .18 * h[1] * 100 / h[0] + .42 * h[2] * 100 / h[0] + 25.53
A, B, C_ = (.5, 0, 0, 0, 0, 1.5), (3,) * 6, (0, 0, 0, 0, 0, 1); W7 = [7, 7, 7, 7, 7, 7, 7]; w7 = expect(W7, 1)[3]; teeth = lambda it: setup(1) + stage(W7) + [GO, P(it)]
CASES = [('one method alone', jo(A), [(JM(A), 5.16, 'Johanson')]), ('one tooth at the upper end', jo(B, 1), [(JM(B), 6, 'Johanson')]), ('two equal estimates', jo(A) + jo(A, 2, other), [(JM(A), 5.16, 'Johanson')] * 2),
         ('8 years and 100 years', teeth('Willems') + jo(B), [(*w7['Willems 2001'], 'Willems 2001'), (JM(B), 5.16, 'Johanson')]), ('Liversidge with Lamendin at its lowest', teeth('Liversidge') + lam((15, 0, 0)), [(*w7['Liversidge 2006'], 'Liversidge 2006'), (25.53, 12.5, 'Lamendin')]),
         ('three', jo(A) + lam((15, 3, 6)) + [P('More'), P('Bang'), E] + root(1, 'Upper canine', 'Left', 5) + [GO, P('No:'), P('Yes')], [(JM(A), 5.16, 'Johanson'), (LM((15, 3, 6)), 12.5, 'Lamendin'), (*br(1, ROW['Upper canine', 'Left'], 5), 'Bang-Ramm')]),
         ('ten', jo(C_, 1) + sum([jo(A, 1 + i % 2, other) for i in range(9)], []), [(JM(C_), 6, 'Johanson')] + [(JM(A), (6, 5.16)[i % 2], 'Johanson') for i in range(9)])]
comb = [P('More'), P('Pooled est')]
for nm, ev, a in CASES:
    w = [1 / s ** 2 for m, s, _ in a]; m = sum(q[0] * v for q, v in zip(a, w)) / sum(w); s0 = 1.25 / math.sqrt(sum(w)); s = max(s0, min(q[1] for q in a)) if len(a) > 1 else s0; fl = s > s0; cl = any(abs(p_[0] - q_[0]) > 2 * (p_[1] + q_[1]) for p_ in a for q_ in a)     # two 95% intervals with no age in common
    z = run(ev + comb + [E] * (1 if len(a) <= 2 and not cl else 2) + [TAP(26, 230), E, TAP(80, 230), E, X, GO] + QUIT); l = texts(z, 'POOLED EST'); c = texts(z, 'POOLED  N('); t = texts(z, 'THRESHOLD'); fo = texts(z, 'FOREST'); rp = texts(z, 'REPORT')
    good = {'page': 'Mean:   %s yr' % r(m, 2) in l and 'SD:     %s yr' % r(s, 2) in l and '68%% interval: %s' % ci(m, s, 1) in l and '95%% interval (2 SD): %s' % ci(m, s, 2) in l and all('P(age ≥ %d): %s%%' % (q, p2(sf(m, s, q)).rstrip('%')) in l for q in (16, 18, 21)) and band(sf(m, s)) in l,
            'weights': [q for q in l if re.match(r'  \S.*: .*%$', q)] == ['  %s: %s' % (q[2], '100.0%' if len(a) == 1 else p2(v / sum(w) * 100)) for q, v in zip(a, w)], 'why': 'Weights (no prior age is used):' in l and any('1.25' in q for q in l) and any('SD raised to best single SD (floor)' == q for q in l) == fl,
            'curve': 'POOLED  N(%s, %s)  %s' % (r(m, 2), r(s, 2), 'methods disagree' if cl else 'age in yr') in c and 'P(age ≥ 18.0)%s' % pct(sf(m, s)) in c, 'table': all('%d    %s    %s' % (q, p2(sf(m, s, q)), p2(100 - sf(m, s, q))) in t for q in (10, 12, 14, 16, 18, 21, 25)) and 'μ = %s  sd = %s' % (r(m, 2), r(s, 2)) in t,
            'forest': any('Pooled %s yr, SD %s yr' % (r(m, 2), r(s, 2)) in q for q in fo) and any('(floored)' in q for q in fo) == fl and (cl or any(r(s0, 2) in q or len(a) == 1 for q in fo)) and ('The methods disagree: some 95% bars do not overlap.' in fo) == cl and any('more method(s) stored, not drawn' in q for q in fo) == (len(a) > 8), 'report': 'Age: %s yr' % r(m, 1) in rp and 'P(age ≥ 18): %s' % p2(sf(m, s)) in rp and any('floored' in q for q in rp) == fl,
            'home': str(z.ret).endswith('legal use): THE METHODS DISAGREE; age %s yr, 95%% %s' % (r(m, 1), ci(m, s, 2)) if cl else 'age %s yr, SD %s yr, 95%% %s, P(age ≥ 18)%s' % (r(m, 1), r(s, 2), ci(m, s, 2), pct(sf(m, s)))) and len(box('FDAES_beta_ver07', z.ret)) <= 5}      # the box after Exit shows five lines
    ok('%s: mean %s, SD %s%s,%s: pages, weights, table, forest plot, report, line in Home %s' % (nm, r(m, 2), r(s, 2), ' (floored)' if fl else '', pct(sf(m, s)), [q for q in good if not good[q]] or ''), z.err is None and all(good.values()), len(a) + 7)
    if z.err or not all(good.values()): print('      ', z.err, l, fo)
z = run(comb + [P('More'), P('Threshold Table')] + QUIT); ok('an empty pool: ' + z.msgs[0].split('\n')[0], z.err is None and 'No estimates stored yet' in z.msgs[0] and 'No pooled estimate yet' in z.msgs[1], 2)
z = run(jo(A) + comb + [E, X, GO] + jo(B, 2, other) + [P('More'), P('Threshold Table'), P('Exit'), P('Leave'), E]); ok('a new estimate after a combination: the old pool is not shown again; Home does not give the old age', z.err is None and 'No pooled estimate yet' in z.msgs[-1] and z.ret.endswith('2 estimate(s) stored, not combined'), 2)
z = run(jo(A) + comb + [E, X, GO, P('More'), P('Clear'), P('No'), P('More'), P('Threshold Table'), X, P('More'), P('Clear'), P(0), P('More'), P('Clear'), P('Yes')] + comb + QUIT); ok('Clear: No and Cancel keep the pool, Yes empties it', z.err is None and 'Cleared' in z.msgs[-2] and 'No estimates' in z.msgs[-1] and z.ret.endswith('no estimate'), 4)
z = run(jo(A) + setup(2, 1) + [P('Setup'), P(0), P(0), E] + LEAVE); l = texts(z, 'Setup saved'); ok('Setup after an estimate says that it keeps its sex; Cancel keeps the settings', l.count('They keep the sex they were made with.') == 2 and l.count('Sex:      Female') == 2 and l.count('Ancestry: White') == 2, 4)
bad = []; rq = random.Random(5); tch = 0; PR.play([]); PR.ends = 0
for _ in range(3000):
    n = rq.choice((1, 2, 2, 3, 5)); mm = [round(rq.uniform(5, 60), 1) for _ in range(n)]; ss = [rq.choice((.9, 1.3, 5.16, 6, 8.1, 12.5)) for _ in range(n)]
    if rq.random() < .3 and n > 1: mm[1] = round(mm[0] + 2 * (ss[0] + ss[1]), 6); tch += n == 2      # the ends touch: one age in common
    w = any(D(str(mm[i])) - D(str(mm[j])) > 2 * (D(str(ss[i])) + D(str(ss[j]))) for i in range(n) for j in range(n)); bad += [(mm, ss)] if PR.ns['f_FDCLASH'](mm, ss) != w else []
ok('two 95%% intervals with no age in common: 3,000 pools, %d of them with ends that touch %s' % (tch, bad[:1]), not bad, 3000)
print('\n7. The threshold age')
def thr(ev, a=A): z = run(jo(a) + comb + [E] + ev + [X, GO] + QUIT); return z, [float(re.match(r'P\(age ≥ ([\d.]+)\)', t).group(1)) for e, l in z.shots if l and l[0].startswith('POOLED  N(') and e[0] in ('key', 'tap') for t in l if re.match(r'P\(age ≥ [\d.]+\)', t)]
AGE = TAP(130, 230); m, s = JM(A), 6.45
for v in (0, .05, 17.9, 18, 110, 109.95):
    z, h = thr([AGE, F(v)]); q = float(r(v, 1)); ok('typed %s: P(age ≥ %s)%s%s' % (v, h[-1], pct(sf(m, s, q)), ' and a box' if q != v else ''), z.err is None and h[-1] == q and z.has('P(age ≥ %s)%s' % (r(q, 1), pct(sf(m, s, q)))) and any('kept to 0.1 year: %s.' % r(q, 1) in t for t in z.msgs) == (abs(q - v) > 1e-9))
for v in (-.1, 110.1, 500, -5): z, h = thr([AGE, F(v)]); ok('typed %s refused, 18.0 stays' % v, h[-1] == 18 and '0 to 110 years' in z.msgs[-1])
z, h = thr([AGE, F()]); ok('Cancel in the form: 18.0 stays', z.err is None and h[-1] == 18)
z, h = thr([AGE, F(109)] + [K(8)] * 6); ok('Right from 109: %s (it went past 110)' % h[-6:], max(h) == 110 and h[-4:] == [110] * 4, 6)
z, h = thr([AGE, F(1)] + [K(7)] * 5); ok('Left from 1: %s' % h[-5:], h[-1] == 0 and min(h) == 0, 5)
z, h = thr([TAP(312, 100), TAP(30, 100), TAP(171, 100)], B); ok('the line dragged to both edges for an estimate of 100.5 yr: %s, never past 110' % h, z.err is None and max(h) <= 110 and len(set(h)) > 2, 3)
z = run(jo(A) + comb + [E, E, P('Type a'), F(21), E, P(0), E, P('Forest'), E, E, P('Threshold table'), E, E, P('Done'), GO] + QUIT); ok('the same by the Enter menu; 21.0 stays through the other pages', z.err is None and texts(z, 'POOLED  N(').count('P(age ≥ 21.0)' + pct(sf(m, s, 21))) >= 4, 5)
print('\n8. The band at its cut-points; choices said on the screen')
cur = {}
def bt(v): PR.play([]); PR.ends = 0; PR.cur['G1'] = []; PR.ns['f_FDBAND'](v, 199); return [i[1] for i in PR.cur['G1'] if i[0] == 'T']
ok('95.0 and 94.95 are "probably >= 18", 94.94 "uncertain"; 5.0 and 5.04 "probably < 18", 5.05 "uncertain": the word always fits the number printed', [bt(v)[0] for v in (.95, .9495, .9494, .05, .0504, .0505, 0, 1)] == ['probably ≥ 18', 'probably ≥ 18', 'uncertain', 'probably < 18', 'probably < 18', 'uncertain', 'probably < 18', 'probably ≥ 18'] and '< 0.1%' in bt(0)[1] and '> 99.9%' in bt(1)[1] and "(FDAES's cut-points 5% and 95%)" in bt(.5)[1], 8)
z = run(sum([[P('How to use'), P(i), GO, P(0)] for i in range(1, 11)], []) + [P('More'), P('Verify'), GO, P('More'), P('About'), GO] + QUIT); a = ' '.join(t.strip() for t in texts(z)); say = ["they are FDAES's own choice, from no paper", '95% is ± 2 SD', 'No prior age is used', 'warns in red when two 95% intervals do not overlap', "FDAES's own choices, from no paper", 'they are not independent', 'Lamendin never gives below 25.53 yr', '1 tooth SD 6.0', "33-37 all at H is the tables' ceiling", 'mixes the two sexes 50:50', 'the band uses the larger', 'Above 110 yr no age is given', 'can differ by 1 in the last place']
ok('help and About: every page opens; the choices with their reasons %s' % [q for q in say if q not in a], z.err is None and all(q in a for q in say), len(say) + 12)
f_ = re.findall(r'INPUT\(\{(\{.*?\})\}\s*,', SRC, re.S); ok('a list typed into a field: every field of the %d forms takes a real number only' % len(f_), len(f_) == 4 and all(q.count('[0]') == q.count('{') for q in f_), 11)
print('entries tried: %d' % tried[0]); T.end()
