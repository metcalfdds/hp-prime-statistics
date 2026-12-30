"""test_EyewitnessLab.py: EyewitnessLab beta ver05 against points 1 to 3 of verify/standard/README.md, in the second runner.
Independent numbers: exact fractions worked out here from the articles' own tables (typed here again, or read from round 37's
records of the 2016 and 2012 articles), LineupLab's own arithmetic, and a simulation of the lineups themselves."""
from fractions import Fraction as Fr
from decimal import Decimal
import json, random
from kit_lab import *
FILE = next(p for p in ('candidates/EyewitnessLab_beta_ver05.txt', 'programs/EyewitnessLab_beta_ver05.txt') if os.path.exists(REPO + p))
L = Lab(FILE, 'EYEWITNESSLAB')
E1 = [K(30)]; END = [K(4)]; OUT = [K(4), K(4)]; TI, DV, Q = '\u00d7', '\u00f7', '"'
M = lambda n: [S(6), P(n)]; PCT = lambda p: M(5) + [F(p)]
STEPS = [1] + list(range(5, 100, 5)) + [99]; WS = [0, 25, 50, 75, 100]
SURE = ('Sure', 'Fairly sure', 'Not sure'); LEV = lambda s, k: ('90 to 100', '70 to 80', '10 to 60' if s == 2 else '0 to 60')[k]; NAME = ('Fair lineup, 2025', 'Fair lineup, 2016', 'Look-alike suspect, 2012')
def sig(v, n):
    "an exact fraction kept to n significant digits, halves up"
    e = 0
    while v >= Fr(10) ** (e + 1): e += 1
    while v < Fr(10) ** e: e -= 1
    q = Fr(10) ** (n - 1 - e); return Fr(math.floor(v * q + Fr(1, 2))) / q
def tx(v): s = '{:,.9f}'.format(Decimal(v.numerator) / Decimal(v.denominator)); return s.rstrip('0').rstrip('.')
def rd(v, d): q = 10 ** d; return Fr(math.floor(v * q + Fr(1, 2)), q)
one = lambda t: re.sub(' +', ' ', ' '.join(t)); norm = lambda s: re.sub(' +', ' ', s.replace('\u201c', Q).replace('\u201d', Q))

# ---- point 2: the counts, from the articles and not from the program ----
# Wixted and Mickes (2025), Table 3, simultaneous lineups, low, medium, high: suspect, filler, then nobody
TP, TPF, TP0 = (262, 219, 414), (151, 43, 17), 284; TA, TAF, TA0 = (65, 20, 9), (323, 100, 43), 823
C.ok('the 2025 table adds up to the 1,390 lineups with the person and the 1,383 without that the article gives', sum(TP) + sum(TPF) + TP0 == 1390 and sum(TA) + sum(TAF) + TA0 == 1383)
C.ok('  and its 1/6 of the choices in lineups without the person is what the program divides by 6', all(rd(Fr(a + b, 6), 0) == a for a, b in zip(TA, TAF)))
r37 = REPO + 'verify/round37/'; a16 = json.load(open(r37 + 'scm2016_table1.json')); a12 = json.load(open(r37 + 'mfw2012_exp2.json'))
grp = lambda lv, c: [sum(x for l, x in zip(lv, c) if lo <= l <= hi) for lo, hi in ((90, 100), (70, 80), (0, 60))]
S16 = a16['pooled']['US']; S12 = a12['counts']['Simultaneous']
# Seale-Carlisle and Mickes (2016), Table 1, US lineups, typed again from the article on 25 December 2026
T16 = ([[0, 1, 2, 7, 10, 15, 10, 17, 17, 12, 6], [1, 1, 5, 5, 13, 12, 21, 28, 16, 13, 8]], [[5, 4, 4, 12, 14, 25, 28, 27, 12, 5, 2], [6, 4, 4, 13, 27, 26, 22, 38, 19, 12, 6]])
C.ok("the 2016 article's Table 1, typed again, gives round 37's counts", [sum(z) for z in zip(*T16[0])] == S16['TP']['SID'] and [sum(z) for z in zip(*T16[1])] == S16['TA']['FID'])
DATA = [(list(TP[::-1]), [a + b for a, b in zip(TA, TAF)][::-1], 1390, 1383, 6), (grp(a16['levels'], S16['TP']['SID']), grp(a16['levels'], S16['TA']['FID']), 571, 577, 6), (grp(a12['levels'], S12['TP_suspect']), grp(a12['levels'], S12['TA_suspect']), 135, 141, 1)]
C.ok('  and the numbers of lineups of 2016 and 2012 are those of round 37', (a16['n_lineups']['US'], a12['n_lineups']['Simultaneous']) == ({'TP': 571, 'TA': 577}, {'TP': 135, 'TA': 141}), (a16['n_lineups']['US'], a12['n_lineups']['Simultaneous']))
b = []
for i, d in enumerate(DATA):
    r = L.run(E1 + [S(3), S(i + 1), K(4)] + END); g = r.G
    if (g['EYR'], g['EYX'], g['EYN'], g['EYO'], g['EYM'], g['EYS']) != (d[0], d[1], d[2], d[3], d[4], i + 1): b.append((i, g['EYR'], g['EYX'], g['EYN'], g['EYO'], g['EYM']))
C.ok('the program holds the same counts for all three studies', not b, b)
def rate(s, k, w):
    c, f, n, o, m = DATA[s]; return (sig(Fr(100) * sum(Fr(a) * b for a, b in zip(w, c)) / n, 4), sig(Fr(100) * sum(Fr(a) * b for a, b in zip(w, f)) / (m * o), 4)) if k is None else rate(s, None, [int(j == k) for j in range(3)])
def LR(s, k): h, f = rate(s, k, None); return sig(h / f, 3)
def LC(s, w): h, f = rate(s, None, [Fr(1), Fr(w, 100), Fr(w, 100)]); return sig(h / f, 3)
def odds(p, lr):
    o = Fr(p, 100 - p) * lr; return (1, sig(o, 4)) if o >= 1 else (0, sig(1 / o, 4))
def ot(x): return ('1 to ' + tx(x[1])) if x[0] == 0 else (tx(x[1]) + ' to 1')
def pct(x):
    sd, k = x; small = 100 / (1 + k); small = rd(small, 1) if small >= 10 else sig(small, 2); return tx(100 - small if sd == 1 and k != 1 else small) + '%'
def prob(x): return x[1] / (1 + x[1]) if x[0] else 1 / (1 + x[1])
print('      LR, sure / fairly sure / not sure, and "I am sure" in court at 100%: ' + '; '.join('%s %s' % (NAME[s], ' / '.join(tx(LR(s, k)) for k in range(3)) + ', ' + tx(LC(s, 100))) for s in range(3)))
b = [(s, k) for s in range(3) for k in range(3) if LR(s, k) != sig(Fr(DATA[s][0][k] * DATA[s][4] * DATA[s][3], DATA[s][1][k] * DATA[s][2]), 3)]
C.ok('each likelihood ratio, worked out from the rounded percents on the page, is also the exact one to three digits', not b, b)
b = [(s, w, float(LC(s, w))) for s in range(3) for w in WS if LC(s, w) != sig(Fr(sum(Fr(a) * c for a, c in zip((1, Fr(w, 100), Fr(w, 100)), DATA[s][0])), DATA[s][2]) / (Fr(sum(Fr(a) * c for a, c in zip((1, Fr(w, 100), Fr(w, 100)), DATA[s][1])), DATA[s][4] * DATA[s][3])), 3)]
C.ok('  and so is each likelihood ratio in court', not b, b)
C.ok('in each study the surer witnesses count more, and "I am sure" in court counts less with every step of the witnesses who get surer', all(LR(s, 0) > LR(s, 1) > LR(s, 2) > 1 and all(LC(s, a) > LC(s, z) for a, z in zip(WS, WS[1:])) and LC(s, 0) == LR(s, 0) for s in range(3)))
sys.path.insert(0, r37); import lineup_ref as LF
b = []
for s, (st, pr) in enumerate(((1, 0), (2, 0)), 1):
    X = LF.studies()[st]; G = LF.groups(X['levels'], False)[::-1]
    for k, g in enumerate(G):
        for p in STEPS:
            e = LF.share_right(X['procs'][pr], g, Fr(p, 100)); m = prob(odds(p, LR(s, k)))
            if abs(e - m) > Fr(2, 1000): b.append((s, k, p, float(e), float(m)))
C.ok("the percents after agree with LineupLab's arithmetic for its two studies within 0.2 points (this program keeps three digits of the LR)", not b, b[:2])
# the model played out: lineups, witnesses, and the ones who chose the suspect and were sure
rng = random.Random(11); b = []
for s, k, p in ((0, 0, 35), (0, 2, 50), (1, 1, 20), (2, 0, 50)):
    c, f, n, o, m = DATA[s]; right = al = 0
    for _ in range(1500000):
        if rng.random() < p / 100:
            if rng.random() < c[k] / n: right += 1; al += 1
        elif rng.random() < f[k] / (m * o): al += 1
    q = float(prob(odds(p, LR(s, k))))
    if abs(right / al - q) > 4.5 * math.sqrt(q * (1 - q) / al) + .001: b.append((s, k, p, right / al, q))
C.ok("1,500,000 lineups played out for each of 4 cases: of the witnesses who chose the suspect and were this sure, the program's percent is right", not b, b)

# ---- point 2: every page for a study, a group and a percent ----
def state(s, k, p, typed=False):
    ev = list(E1)
    if s: ev += [S(3), S(s + 1), K(4)]
    ev += [K(7)] * k
    if p != 50: ev += PCT(p)
    return ev
def case(s, k, p, w=100, prec=False):
    sk = state(s, k, p); ev = sk + M(4) + [K(30), S(1), K(4), S(2)] + [K(7)] * WS[::-1].index(w) + OUT
    r = L.run(ev, prec=prec); bad = []
    if r.err or r.left or r.msgs: return [(r.err, r.left, r.msgs)]
    pg = [one(txt(r, i)) for i in pages(r)]; raw = [r.screens[i][1] for i in pages(r)]
    lr = LR(s, k); x = odds(p, lr); d = DATA[s]; h, f = rate(s, k, None)
    i0 = next(i for i, t in enumerate(pg) if t.startswith('Where ')); mn, wh, ch, co = pg[i0 - 1], pg[i0], pg[i0 + 2], pg[-2]
    def want(t, *z): bad.extend([(w_, t[:700]) for w_ in z if w_ not in t])
    pr = prob(x); n = int(rd(100 * pr, 0))
    want(mn, '%d%%' % p, '%s (%s)' % (SURE[k], LEV(s, k)), '%s. Multiply the odds by %s.' % (NAME[s], tx(lr)), 'Probability the witness picked correctly = ' + pct(x))
    want(mn, *(['In nearly all 100, the suspect is the person seen.'] if n == 100 else ['In %d, the witness was right.' % n, 'In %d, the witness was wrong.' % (100 - n)]))
    man = [z for z in raw[i0 - 1] if z[0] == 'R' and z[3] - z[1] == 8 and z[4] - z[2] == 5 and z[2] >= 100]; cols = [z[-1] for z in man]; bad += [] if len(man) == 100 and len(set(cols[:n])) <= 1 and len(set(cols[n:])) <= 1 and (n in (0, 100) or cols[n - 1] != cols[n]) else [('figures', len(man), n)]
    want(wh, 'Where %s Comes From' % tx(lr), 'rated their confidence at %s out of 100.' % LEV(s, k), 'Right person present. %d of %s chose that person at this confidence level, or %s%%.' % (d[0][k], '{:,}'.format(d[2]), tx(h)), 'Right person absent. %d of %s picked %s at this level' % (d[1][k], '{:,}'.format(d[3]), 'someone' if d[4] > 1 else 'the innocent suspect'), ('That gives' if d[4] > 1 else 'at this level, or') + ' %s%%. %s %s %s = %s.' % (tx(f), tx(h), DV, tx(f), tx(lr)), 'moderate support' if lr > 10 else 'weak support')
    want(wh, 'Odds before: %s. Multiply by %s. Odds after: %s. That is %s.' % (ot(odds(p, Fr(1))), tx(lr), ot(x), pct(x)))
    g = math.exp(1.959963984540054 * math.sqrt(1 / d[0][k] - 1 / d[2] + 1 / d[1][k] - 1 / d[3])); v = float(h / f); lo, hi = sig(Fr(v / g), 3), sig(Fr(v * g), 3)
    want(wh, 'Approx. 95%% confidence interval for the LR = %s to %s. A hit covers the true LR. Target batting average = 95%%.' % (tx(lo), tx(hi))); bad += [] if ('An LR of 1 (no change) also fits.' in wh) == (v / g < 1) else [('includes 1', wh)]
    want(ch, 'Before: %d%%' % p, *['%s %s' % (SURE[j], pct(odds(p, LR(s, j)))) for j in range(3)])
    X = 40 + int(rd(Fr(3 * p, 2), 0))
    for j in range(3):
        y = 182 - int(rd(150 * prob(odds(p, LR(s, j))), 0))
        if not any(z[0] == 'R' and tuple(z[1:5]) == (X - 2, y - 2, X + 2, y + 2) for z in raw[i0 + 2]): bad.append(('ring', j, X, y))
    lc = LC(s, w); y = odds(p, LR(s, 0)); z = odds(p, lc)
    want(co, 'Before the lineup: %d%%. %s' % (p, NAME[s]), 'said right after choosing %s %s %s' % (TI, tx(LR(s, 0)), pct(y)), 'said in court months later %s %s %s' % (TI, tx(lc), pct(z)), 'now say "I am sure" in court? %d%%' % w, 'No one changed their answer, so the words carry the same weight.' if w == 0 else 'The same words carry less weight here.')
    bars = sorted((q[2], q[3] - q[1] + 1) for q in raw[-2] if q[0] == 'R' and q[1] == 115); wb = [(36, math.floor(195 * float(prob(y)) + .5)), (67, math.floor(195 * float(prob(z)) + .5))]
    if [a for a, _ in bars] != [36, 67] or any(abs(a[1] - c[1]) > 1 for a, c in zip(bars, wb)): bad.append(('bars', bars, wb))
    V = r.G['EY_VALS']; e = [p, k + 1, s + 1, float(lr), 100 * float(pr), w, 100 * float(prob(z)), 0, 0]
    return bad + ([] if len(V) == 9 and all(abs(a - c) < 1e-7 * max(1, abs(c)) for a, c in zip(V, e)) and r.ret == 'EyewitnessLab. Before %d%%, after %s. See EY_VALS' % (p, pct(x)) else [('kept', V, e, r.ret)])
b = [(s, k, p, z) for s in range(3) for k in range(3) for i, p in enumerate(STEPS) for z in [case(s, k, p, WS[(i + k + s) % 5])] if z]
C.ok('all %d studies, groups and percents of the arrow keys: the first page with its 100 figures, the counts, the odds and the interval, the chart, the court page with its bars, EY_VALS and the returned line' % (9 * len(STEPS)), not b, b[:1] or '')
b = [(s, k, p, z) for s, k, p in [(p % 3, p // 3 % 3, p) for p in range(1, 100) if p not in STEPS] for z in [case(s, k, p, WS[p % 5], prec=True)] if z]; C.ok('every other whole percent from 1 to 99, typed: the same, with every result rounded to the 12 digits that the calculator keeps', not b, b[:1] or '')
# (in the PC's binary numbers 84 x 9.54 / 16 = 50.085 falls a hair below the half and rounds down; in the calculator's decimal ones it does not)
b = [(s, k, p, z) for s in range(3) for k in range(3) for p in (1, 7, 35, 50, 66, 99) for z in [case(s, k, p, 25, prec=True)] if z]; C.ok('  and so do 54 of the cases above', not b, b[:1] or '')
r = L.run(E1 + END); t = one(txt(r, pages(r)[1])); C.ok('the first page after the opening one: 50%, a sure witness, 47.5, and 97.9%', all(z in t for z in ('50%', 'Sure (90 to 100)', 'odds by 47.5.', 'correctly = 97.9%')), t[:200])

# ---- the lowest group's range belongs to the study ----
b = []
for o in ((1, 3, 2), (2, 3, 1), (3, 1, 3), (3, 2, 3), (1, 2, 1)):
    ev = E1 + [K(7), K(7)]
    for n in o: ev += [S(3), S(n), K(4)] + M(4) + [K(30)]
    r = L.run(ev + END); pg = [one(txt(r, i)) for i in pages(r)]; wh = [i for i, t in enumerate(pg) if t.startswith('Where ')]
    if len(wh) != 3 or r.err or r.left: b.append((o, len(wh), r.err, r.left)); continue
    for i, n in zip(wh, o):
        if NAME[n - 1] not in pg[i] or 'confidence at %s out of 100.' % LEV(n - 1, 2) not in pg[i] or any('Not sure (%s)' % LEV(n - 1, 2) not in pg[q] for q in (i - 1, i + 1)): b.append((o, n, pg[i][:120], pg[i - 1][:200]))
r = L.run(E1 + [K(7), K(7), S(3), S(3), K(4), K(8)] + M(4) + [K(30), K(8)] + END); t = ' '.join(one(txt(r, i)) for i in pages(r)[-4:])
C.ok('switching studies on Not sure, in five orders: 10 to 60 for 2012 and 0 to 60 for the others, on the first page and the counts page', not b, b[:1] or '')
C.ok('  and the two surer groups keep their ranges in 2012', 'Fairly sure (70 to 80)' in t and 'confidence at 70 to 80 out of 100.' in t and 'Sure (90 to 100)' in t, t[:300])
C.ok("the court page's likelihood ratios at 0, 25, 50, 75 and 100% are those of ChatGPT's audit of 26 December 2026", [[tx(LC(s, w_)) for w_ in WS] for s in range(3)] == [['47.5', '17.8', '12.8', '10.7', '9.54'], ['9.46', '5.24', '4.62', '4.37', '4.23'], ['2.87', '2.38', '2.13', '1.99', '1.89']], [[tx(LC(s, w_)) for w_ in WS] for s in range(3)])

# ---- the curves: each point of the chart ----
b = []
for s in range(3):
    r = L.run(E1 + ([S(3), S(s + 1), K(4)] if s else []) + [S(1)] + OUT); scr = r.screens[pages(r)[-2]][1]; ln = [z for z in scr if z[0] == 'L']
    for j in range(3):
        ys = [182] + [182 - int(rd(150 * Fr(2 * i, 1) * LR(s, j) / (2 * i * LR(s, j) + 100 - 2 * i), 0)) for i in range(1, 51)]
        for i in range(50):
            if not any(tuple(z[1:5]) == (40 + 3 * i, ys[i], 43 + 3 * i, ys[i + 1]) for z in ln): b.append((s, j, i, ys[i:i + 2]))
C.ok('the three curves of each study go through the exact percent after at 0, 2, 4, ... 100% before', not b, (b[:3], [z for z in scr if z[0] == 'L'][:2]) if b else '')

# ---- the arrow keys, the boxes, the finger ----
w = lambda r: (r.G['EYP'], r.G['EYC'], r.G['EYS'], r.G['EYW'])
def walk(k, n, pre=()): return [w(L.run(E1 + list(pre) + [K(k)] * j + END)) for j in range(n)]
C.ok('Up and Down step the percent and stop at 99 and 1; Left and Right step how sure and stop at both ends', [a[0] for a in walk(2, 13)] == STEPS[10:] + [99, 99] and [a[0] for a in walk(12, 13)] == STEPS[10::-1] + [1, 1] and [a[1] for a in walk(7, 5)] == [1, 2, 3, 3, 3] and [a[1] for a in walk(8, 5, [K(7), K(7)])] == [3, 2, 1, 1, 1])
r = L.run(E1 + [K(8)] + [K(7)] * 3 + [K(12)] * 11 + END); C.ok('  with a note on the page at each end', all(find(r, z) for z in ('This is the highest confidence group.', 'This is the lowest confidence group.', 'Use 1% to 99% for the probability before the lineup.')))
C.ok('  the boxes with a minus and a plus do the same', [w(L.run(E1 + [K(7), TAP(x, y)] + END))[:2] for x, y in ((266, 30), (300, 30), (266, 67), (300, 67))] == [(45, 2), (55, 2), (50, 3), (50, 1)])
C.ok('  a tap anywhere else on the page changes nothing', all(w(L.run(E1 + [TAP(x, y)] + END)) == (50, 1, 1, 100) for x, y in ((10, 30), (200, 30), (300, 49), (300, 140), (160, 200))))
C.ok('  from a typed 37% an arrow goes to the next step', [w(L.run(E1 + PCT(37) + [K(k)] + END))[0] for k in (2, 12)] == [40, 35])
b = [(x, w(L.run(E1 + [S(1), TAP(x, 100)] + OUT))[0]) for x in range(32, 199, 3)]; C.ok('on the chart a finger puts the red line where it is, from 1% to 99%', all(v == max(1, min(99, int(rd(Fr(2 * (x - 40), 3), 0) if x >= 40 else 0))) for x, v in b), b)
C.ok('  a finger outside the chart moves nothing', all(w(L.run(E1 + [S(1), TAP(x, y)] + OUT))[0] == 50 for x, y in ((10, 100), (250, 100), (100, 210), (100, 10))))
C.ok('  Left and Right move it by 1, Up and Down by a step, and they stop at 1 and 99', [w(L.run(E1 + [S(1)] + e + OUT))[0] for e in ([K(7)], [K(8)], [K(2)], [K(12)], [K(7)] * 60, [K(8)] * 60, [K(12)] * 20 + [K(7)], [K(2)] * 20 + [K(8)])] == [49, 51, 55, 45, 1, 99, 1, 99])
C.ok('on the court page Left and Right, and the two boxes, step the percent who get surer, from 0 to 100', [a[3] for a in [w(L.run(E1 + [S(2)] + e + OUT)) for e in ([K(7)], [K(7)] * 2, [K(7)] * 6, [K(7)] * 6 + [K(8)], [K(8)], [TAP(266, 92)], [TAP(266, 92), TAP(300, 92)], [TAP(200, 92)])]] == [75, 50, 0, 25, 100, 75, 100, 100])
r = L.run(E1 + [S(2), K(8)] + [K(7)] * 5 + [K(2), K(12), K(12)] + OUT); C.ok('  with a note at both ends, and Up and Down step the percent before', find(r, 'At 100%, all of them now say they are sure.') and find(r, 'At 0%, none of them change their answer.') and w(r)[0] == 45)
C.ok('on the page of studies a tap on a box, a soft key, the keys 1 to 3, and Up and Down choose one', [w(L.run(E1 + [S(3)] + e + OUT))[2] for e in ([TAP(100, 50)], [TAP(100, 110)], [TAP(100, 180)], [S(1)], [S(2)], [S(3)], [K(43)], [K(44)], [K(44), K(42)], [K(12)], [K(12)] * 4, [K(12)] * 2 + [K(2)], [K(2)], [TAP(100, 8)])] == [1, 2, 3, 1, 2, 3, 2, 3, 1, 2, 3, 2, 1, 1])
r = L.run(E1 + [S(3), S(3)] + OUT); t = one(txt(r, pages(r)[3])); C.ok('  and each box says its conditions, whether it was fair, and its three numbers', all(NAME[s] in t and '%s %s %s, fairly sure %s %s, not sure %s %s.' % ('Sure', TI, tx(LR(s, 0)), TI, tx(LR(s, 1)), TI, tx(LR(s, 2))) in t for s in range(3)) and 'Not fair, selected' in t and all(z in t for z in ('2,773 volunteers', '1,148 college students', '276 volunteers', 'An altered photo of the person in the video served as the look-alike.')), t)
C.ok('  the numbers of volunteers are the lineups of each study', [d[2] + d[3] for d in DATA] == [2773, 1148, 276])

# ---- point 1: the form ----
refusals(L, 'Percent before', E1 + M(5), [50], {0: ([0, 100, -5, 1000, 1e300, 35.5, .99, 99.01], ('whole percent from 1 to 99', 'No changes made'))}, '', w, END)
C.ok('the ends 1 and 99 are taken, from the menu and from the chart', [w(L.run(E1 + PCT(p) + END))[0] for p in (1, 99)] + [w(L.run(E1 + [S(1), S(1), F(p)] + OUT))[0] for p in (1, 99)] == [1, 99, 1, 99])

# ---- the quiz ----
sys.path.insert(0, REPO + 'verify/eyewitnesslab_ver03'); from words import QUIZ, HELP; sys.path.insert(0, REPO + 'verify/round105/test'); import new_words; HELP = new_words.today('EyewitnessLab', HELP)
W_ = {'@LR1': tx(LR(0, 0)), '@LR2': tx(LR(0, 2)), '@LR3': tx(LR(2, 0))}
def full(s):
    for k_, v_ in W_.items(): s = s.replace(k_, v_)
    return norm(s)
C.ok('the quiz has six quotes, two of each kind', sorted(g for g, _, _ in QUIZ) == [1, 1, 2, 2, 3, 3])
b = []; orders = set()
for sd in range(1, 25):
    right = sd % 7; L.p.ticks = sd; r0 = L.run(E1 + [S(4)] + OUT, seed=sd); od_ = [int(z) for z in r0.G['EYQO']]; orders.add(tuple(od_)); ev = []
    for i, n in enumerate(od_): g = QUIZ[n - 1][0]; ev += [S(g if i < right else g % 3 + 1)] + ([S(4)] if i < 5 else [])
    L.p.ticks = sd; r = L.run(E1 + [S(4)] + ev + OUT, seed=sd); t = [one(txt(r, i)) for i in pages(r)]; qs = [z for z in t if z.startswith('Too Much, Too Little, or Fair?')]
    if sorted(od_) != list(range(1, 7)) or r.err or r.left or 'quiz %d of 6 right' % min(right, 6) not in r.ret or r.G['EY_VALS'][7:] != [min(right, 6), 6] or 'You got %d of 6 right.' % min(right, 6) not in qs[-1]: b.append((sd, od_, r.err, r.ret, qs[-1][-200:]))
    for i, n in enumerate(od_):
        g, q, why = QUIZ[n - 1]; a = qs[2 * i + 1]; name = ('Fair weight.', 'Too much weight.', 'Too little weight.')[g - 1]
        if norm(q) not in a or full(why) not in a or ('Right. ' if i < right else 'Not quite. ') + name not in a: b.append((sd, n, a))
C.ok('24 quizzes in %d different orders, with 0 to 6 right answers: each quote, its answer, its reason, the count, EY_VALS and the returned line' % len(orders), not b and len(orders) > 15, b[:1] or '')
r = L.run(E1 + [S(4), S(1), S(1), S(2), K(50)] + OUT); C.ok('a quote takes one answer, and an empty key does nothing', r.G['EYQN'] == 1 and r.G['EYQI'] == 1)
r = L.run(E1 + [S(4), K(42), K(30), K(43), K(8), K(44), S(4)] + OUT); C.ok('the keys 1, 2 and 3 answer, and Enter and Right go on', r.G['EYQN'] == 3 and r.G['EYQI'] == 4 and not r.err)
r = L.run(E1 + [S(4), S(1), S(4), S(1), K(4), S(4)] + OUT); C.ok('leaving the quiz and coming back goes on where it was', r.G['EYQN'] == 2 and r.G['EYQI'] == 2)
o = set()
for tk in (1000, 1001, 5317, 98765): L.p.ticks = tk; o.add(tuple(L.run(E1 + END).G['EYQO']))
L.p.ticks = 0; C.ok('calculators whose RANDOM starts at the same place show the quotes in different orders, because the clock is mixed in', len(o) > 1, o)

# ---- the ways through ----
r = L.run(E1 + M(8)); C.ok('Quit ends the program', r.ended and not r.left and r.ret == 'EyewitnessLab. Before 50%, after 97.9%. See EY_VALS', r.ret)
seen = []
for i, ti in enumerate(('Before and After the Choice', 'Sure in Court', 'Was the Lineup Fair?', 'Where 47.5 Comes From', None, 'Too Much, Too Little, or Fair?', 'EyewitnessLab help 1/12: Start Here'), 1):
    if ti: r = L.run(E1 + M(i) + OUT); seen.append(ti in txt(r, pages(r)[2]))
C.ok('each line of the menu opens its page', all(seen), seen)
def path(ev): r = L.run(E1 + ev + [K(4)] * 5); return [txt(r, i)[0] for i in pages(r)], r.err
t, e = path([S(1), S(2), K(4), S(3), K(4), S(4), K(30), S(5), K(4), K(4), S(2), S(1), K(4), S(2), K(4), S(4), S(5), K(4), K(4), S(5), K(4), K(4), S(3), S(5), K(4)])
C.ok('the soft keys of the chart, the court page, the quiz and the studies open their pages, and Help opens at the page that belongs to the screen', e is None and [z for z in t if 'help' in z] == ['EyewitnessLab help %d/12: %s' % (n, HELP[n - 1][0]) for n in (4, 6, 3, 5, 7)] and t.count('Was the Lineup Fair?') >= 4 and 'Where 47.5 Comes From' in t, (t, e))
r = L.run(E1 + [S(1), S(3), S(3), K(4)] + OUT); C.ok('a study chosen from the chart draws the chart again', NAME[2] in one(txt(r, pages(r)[-2])) and '74.2%' in one(txt(r, pages(r)[-2])), txt(r, pages(r)[-2]))

# ---- point 3: what is chosen and not measured is said ----
r = L.run(E1 + [S(5)] + [K(8)] * len(HELP) + END); H_ = [one(txt(r, i)) for i in pages(r)[2:-1]]; every = ' '.join(H_); print('      the help has %d pages, %d words' % (len(H_), len(every.split())))
C.ok('the help has %d pages, each with its words' % len(HELP), len(H_) == len(HELP) == 12 and all('help %d/12: ' % (i + 1) + ti in h and all(full(p) in h for _, p in ps) for i, (h, (ti, ps)) in enumerate(zip(H_, HELP))), len(H_))
for z in ('This lab never calculates the probability of guilt.', 'Not sure means 0 to 60 in the 2025 and 2016 studies. In 2012 it means 10 to 60.', 'Court is a what-if based on the study counts.', 'The researchers did not follow these witnesses to trial.', 'We assume confidence rises at the same rate after a wrong choice as after a right one.', 'One model estimated that 35% included the right person. The true percentage was unknown.', 'recommend using the confidence stated at the first identification', 'These rates describe groups. They cannot tell you whether any one witness is right.', 'Choosing nobody or picking someone else in the lineup can point away from the suspect.', 'How often those few are right remains unsettled.', 'The quotes in the quiz are made up.'): C.ok('the help says "%s"' % z, z in every)
t = one(txt(L.run(E1 + [S(2)] + OUT), 2)); C.ok('the court page says who sets its percent and gives the experiment with its year and its numbers', all(z in t for z in ('You set this percentage. Tap Why for the assumptions.', 'In a 2003 experiment, all 253 witnesses picked the wrong person.', '23% recalled being at least 90% sure at the lineup.', 'Only 2% of those given no feedback said so.', 'Ask what the witness said at the lineup.')), t[-300:])
t = one(txt(L.run(E1 + END), 0)); C.ok('the opening page asks the question, gives the first steps and carries the approved warning', all(z in t for z in ('"I am sure." How much weight does that carry?', 'Tap Court.', 'This lab does not say who is guilty.', 'Teaching aid only. Not validated for clinical, forensic, or legal use.')))
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
