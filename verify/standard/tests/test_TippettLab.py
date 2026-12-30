"""test_TippettLab.py -- the four-point standard (verify/standard/README.md) for TippettLab. References: NumPy and statistics.NormalDist from the definitions (Cllr, an isotonic fit by the min-max formula, Newton's method on the weighted logistic cost), counts by hand; R in verify/round117/check.R."""
import numpy as np
from statistics import NormalDist
from kit_number import *
L = Lab('programs/TippettLab_beta_ver09.txt', 'TIPPETTLAB'); D = S; E_ = K(4); DR = {}; ND = NormalDist()
for k in ('tpDraw', 'tpFit', 'tpNew', 'tpBuild1', 'tpBuild2', 'tpBusy'): L.wrap(k, lambda f, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a))
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=55, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def qn(n): return np.array([ND.inv_cdf((i + .5) / n) for i in range(n)])
s1 = (3 / math.log(10)) ** .5; SET = {1: (1.5, -1.5, s1), 2: (2.5, -.5, s1), 3: (3, -3, 2 * s1), 4: (.75, -.75, s1 / 2), 5: (.5, -.5, (1 / math.log(10)) ** .5), 6: (0, 0, 0), 7: (-1.5, 1.5, s1)}
def lrs(i, a=0, b=1): m, d, s = SET[i]; return a + b * (m + s * qn(100)), a + b * (d + s * qn(400))
sp = lambda u: np.logaddexp(0, u)
def cl(x, y): t = math.log(10); return sp(-t * x).mean() / math.log(2), sp(t * y).mean() / math.log(2)
def cmin(x, y):
    "Cllr of the best values in the same order: the isotonic fit max over i <= k, min over j >= k of the means, tied values together"
    v = np.unique(np.concatenate([x, y])); s = np.array([(x == u).sum() for u in v]); n = s + np.array([(y == u).sum() for u in v]); S_, N_ = np.concatenate([[0], s.cumsum()]), np.concatenate([[0], n.cumsum()]); m = len(v); g = np.full(m, -1.)
    lo = np.full(m, -1.)
    for i in range(m):
        q = (S_[i + 1:] - S_[i]) / (N_[i + 1:] - N_[i]); q = np.minimum.accumulate(q[::-1])[::-1]; lo[i:] = np.maximum(lo[i:], q)
    p = lo; a, b = len(x), len(y); c = 0
    for u, w, q in zip(s, n - s, p):
        if u: c += u / a * math.log2(1 + (1 - q) / q * a / b) / 2
        if w: c += w / b * math.log2(1 + q / (1 - q) * b / a) / 2 if q < 1 else 0
    return c
def best(x, y):
    t = math.log(10); X = np.concatenate([x, y]); w = np.concatenate([np.full(len(x), .5 / len(x)), np.full(len(y), .5 / len(y))]); z = np.concatenate([np.ones(len(x)), np.zeros(len(y))]); b = np.array([0., .5]); A = np.column_stack([np.ones(len(X)), X])
    f = lambda b: (w * (sp(t * (A @ b)) - z * t * (A @ b))).sum()
    for _ in range(80):
        p = 1 / (1 + np.exp(-t * (A @ b))); g = t * A.T @ (w * (p - z)); H = t * t * (A * (w * p * (1 - p))[:, None]).T @ A; d = np.linalg.solve(H, g); h = 1.
        while f(b - h * d) > f(b) + 1e-15 and h > 1e-9: h /= 2
        b = b - h * d
    return b, f(b) / math.log(2)
c3 = lambda v: '0' if v <= 0 else '< 0.001' if v < .0005 else fx(v, 3)
def pct(p): return '100%' if p >= 1 else '> 99.9%' if p >= .9995 else '0%' if p <= 0 else '< 0.1%' if p < .0005 else fx(100 * p, 1) + '%'
MT = lambda r, i=-1: [mi(t) for t in txt(r, i)]
def pg(r, w): return next((MT(r, i) for i in reversed(pages(r)) if any(w in t for t in txt(r, i))), [])
print('1. The practice sets: Cllr, its parts, the misleading LRs, both pages')
def study(name, r, x, y, line=0):
    if bad(r): return C.ok(name, False, bad(r))
    q = []; G = lambda k: float(r.G[k]); a, b = cl(x, y); c = (a + b) / 2; m = cmin(x, y); T = pg(r, 'Misleading LRs:'); W = pg(r, 'What Cllr charges')
    for k, v in (('TPCS', a), ('TPCD', b), ('TPCL', c), ('TPCMIN', m), ('TPCCAL', c - m)):
        if abs(G(k) - v) > 2e-8 * max(1, abs(v)): q.append((k, G(k), v))
    ms, md = int((x < -1e-12).sum()), int((y > 1e-12).sum()); N, n = len(x), len(y)
    for t in ('Same source:', '%s larger' % pct((x > line + 1e-12).sum() / N), '%d of %d' % ((x > line + 1e-12).sum(), N), '%s larger' % pct((y > line + 1e-12).sum() / n), 'same source ' + pct(ms / N), 'different ' + pct(md / n), 'Cllr = ' + c3(c)): t in T or q.append(t)
    for t in ('same source ' + c3(a), 'different ' + c3(b), 'Cllr = ' + c3(c), 'from overlap ' + c3(m), 'calibration ' + c3(c - m if c - m > 1e-9 else 0)): t in W or q.append(t)
    return C.ok(name, not q, (q, T, W) if q else '')
for i in SET: study('practice set %d' % i, run([D(1), P(i), D(5), D(5)]), *lrs(i))
for a, b in ((.5, 1), (0, 2), (-1.25, .3), (5, 5), (-5, -5), (0, 0), (0, -1)): x, y = lrs(1, a, b); study('set 1, shift %s, stretch %s' % (a, b), run([D(2), P(1), F(a, b), D(5), D(5)]), x, y)
T = pg(run([D(1), P(6)]), 'Misleading LRs:'); C.ok('set 6: the two curves lie on top of each other, said in words', any('lie on top of each other' in t for t in T), T[-3:])
print('2. Calibrate')
for i, w in ((1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (7, 'point the wrong way'), (6, 'Every LR is the same')):
    r = run([D(1), P(i), D(2), P(2)]); x, y = lrs(i)
    if w == 1: b, c = best(x, y); C.ok('set %d: a = %.4f, b = %.4f, and the smallest Cllr' % (i, *b), not bad(r) and not r.msgs and abs(float(r.G['TPA']) - b[0]) < 1e-7 and abs(float(r.G['TPB']) - b[1]) < 1e-7 and abs(float(r.G['TPCL']) - c) < 1e-9, (bad(r), r.G['TPA'], r.G['TPB'], r.G['TPCL'], c))
    else: C.ok('set %d: nothing to find, said in words, nothing changed' % i, not bad(r) and w in r.msgs[0] and r.G['TPB'] == 1, r.msgs)
r = run([D(2), P(2), D(2), P(2)]); C.ok('Calibrate twice: the search runs once, and a note says that the LRs are calibrated', DR['tpFit'] == 1 and any('calibrated already' in t for t in last(r)), (DR, last(r)[-3:]))
r = run([K(30), P(3), K(1), K(1), D(2), P(2)]); C.ok('Calibrate after Show every number: the search runs once', not bad(r) and DR['tpFit'] == 1 and abs(float(r.G['TPB']) - best(*lrs(1))[0][1]) < 1e-7, DR)
r = run([D(2), P(1), F(1, 2), K(30), P(3), K(1), K(1)]); b, c = best(*lrs(1)); T = pg(r, 'The best shift and stretch'); C.ok('every number after a shift: the best a and b belong to the LRs as they were given', 'a = %s and b = %s, which make Cllr %s.' % (fx(abs(b[0]), 3), fx(b[1], 3), c3(c)) in T, T[-4:])
r = run([D(2), P(2), D(2), P(3)]); C.ok('Back to the LRs as they were', r.G['TPA'] == 0 and r.G['TPB'] == 1 and abs(float(r.G['TPCL']) - sum(cl(*lrs(1))) / 2) < 1e-9, bad(r))
print('3. Your own lists')
def own(a, b, k=1, extra=(D(5), D(5)), i=1, j=2): return run([D(1), P(8), P(k), F(i, j)] + list(extra), H={'D%d' % i: a, 'D%d' % j: b})
R = random.Random(5); A = [round(10 ** R.gauss(1, 1), 4) for _ in range(40)]; B = [round(10 ** R.gauss(-1, 1), 4) for _ in range(63)]
study('LRs, 40 and 63', own(A, B), np.sort(np.log10(A)), np.sort(np.log10(B)))
A2 = [2, 1, 1, .5, 0, 0, -1]; B2 = [1, 0, 0, -.5, -.5, -2, -2, -3]; study('log10 LRs with ties and LRs of exactly 1', own(A2, B2, 2), np.sort(np.array(A2, float)), np.sort(np.array(B2, float)))
r = own([3.], [.2]); C.ok('one LR of each kind', not bad(r) and abs(float(r.G['TPCL']) - (math.log2(1 + 1 / 3) + math.log2(1.2)) / 2) < 1e-10 and r.G['TPCMIN'] == 0, (bad(r), r.G['TPCL']))
r = own([10, 100], [.1, .01], 1, (D(2), P(2))); C.ok('two lists that do not overlap: Calibrate says why not', not r.err and 'a stretch could grow without end' in r.msgs[0], r.msgs)
r = own([99.] * 3, [-99.] * 4, 2); C.ok('log10 LRs of 99 and \u221299 (an LR of 1E99)', not bad(r) and float(r.G['TPCL']) < 1e-12, bad(r)); r = own([-99.] * 3 + [1.], [99.] * 4, 2, (D(2), P(1), F(5, 5), D(5))); C.ok('  the wrong way round, shifted and stretched by 5', not bad(r) and abs(float(r.G['TPCS']) - (3 * 490 * math.log2(10) + math.log2(1 + 1e-10)) / 4) < 1e-6, (bad(r), r.G['TPCS']))
for name, a, b, k, w in (('an LR of 0', [1, 0], [1, 2], 1, 'must be above 0, and value 2 is not'), ('a negative LR', [1, 2], [-3, 2], 1, 'of D2 must be above 0, and value 1 is not'), ('an LR of 1E200', [1e200], [1.], 1, 'from 1E\u221299 to 1E99'), ('a log of 100', [1.], [100.], 2, 'from \u221299 to 99'), ('a text', ['a', 2.], [1.], 1, 'must be a number')):
    r = own(a, b, k, ()); C.ok('%s: refused in words, nothing changed' % name, not r.err and len(r.msgs) == 1 and mi(w) in mi(r.msgs[0]) and r.G['TPEX'] == 1, (r.err, r.msgs))
def back(name, op, first, w, state, H=None): r = run(op + [F(*first), ('form', [None] * len(first)), CANCEL], H=H); C.ok('%s: refused in words, the form comes back with it, and nothing changed' % name, not bad(r) and len(r.msgs) == 2 and all(mi(w) in mi(m) for m in r.msgs) and state(r), (bad(r), r.msgs))
LST = [D(1), P(8), P(1)]; same = lambda r: r.G['TPEX'] == 1 and r.G['TPA'] == 0 and r.G['TPB'] == 1 and r.G['TPL'] == 0
back('an empty list', LST, (1, 2), 'at least 1 value, and D1 has 2 and D2 has 0', same, {'D1': [1, 2], 'D2': []}); back('501 values', LST, (1, 2), 'at most 500 values', same, {'D1': [2.] * 501, 'D2': [1.]})
for v in (-1, 10, 1.5): back('list number %s' % v, LST, (v, 2), 'one of D0 to D9', same)
r = own([2.] * 500, [.5] * 500, extra=()); C.ok('500 values are taken', not bad(r) and r.G['TPNS'] == 500, bad(r)); r = run(LST[:2] + [P(0)]); C.ok('Esc in the question about the lists', not bad(r) and same(r))
print('4. The red line')
FL = [TAP(230, 30)]; W5 = [D(1), P(5), D(2), P(1), F(0, .5)]
for v, z in ((.03162, -1.5), (31.62, 1.5)): r = run(W5 + FL + [F(v)]); C.ok('the end that the form prints, %s, is taken' % v, not bad(r) and not r.msgs and abs(float(r.G['TPL']) - z) < 1e-3, (bad(r), r.msgs, r.G['TPL']))
for v, w in ((.0314, 'The LR must be from 0.03162 to 31.62'), (31.8, 'The LR must be from 0.03162 to 31.62'), (0, 'An LR is above 0'), (-3, 'An LR is above 0'), (1E99, 'The LR must be from')): back('LR = %s' % v, W5 + FL, (v,), w, lambda r: r.G['TPL'] == 0)
for v in (.001, .5, 7, 1e4): x, y = lrs(1); study('the line at LR = %s' % v, run(FL + [F(v), D(5), D(5)]), x, y, math.log10(v))
r = run([K(8), K(8), K(8), K(2), K(7)]); C.ok('Left, Right and Up move it by 0.1 and 1', abs(float(r.G['TPL']) - 1.2) < 1e-9); r = run([K(12)] * 9); C.ok('  and it stops at the end of the chart', r.G['TPL'] == r.G['TPX0'] == -6, r.G['TPL'])
r = run([TAP(34, 60)]); C.ok('a tap on the chart brings it there', r.G['TPL'] == -6); V = [float(v) for v in run([]).H.get('TP_VALS', L.p.G.get('TP_VALS'))]; x, y = lrs(1); C.ok('TP_VALS', np.allclose(V, [sum(cl(x, y)) / 2, cmin(x, y), sum(cl(x, y)) / 2 - cmin(x, y), .09, .095, 1, .91, .095], atol=1e-8), V)
back('shift 9', [D(2), P(1)], (9, 1), 'must each be from \u22125 to 5', same); back('stretch \u22125.1', [D(2), P(1)], (0, -5.1), 'must each be from \u22125 to 5', same)
r = run([D(2), P(1), ('form', [[1, 2], None])]); C.ok('a list is not taken by a number field', not r.err, r.err)
print('5. The pages')
r = run([K(33), K(42), TAP(100, 180), TAP(5, 5)]); C.ok('keys and taps without a job draw nothing', not bad(r) and DR['tpDraw'] == 1, DR); r = run([D(5), D(3)]); C.ok('  the key without a name on the Cost page too', not bad(r) and DR['tpDraw'] == 3, DR)
r = run([D(5), D(5), D(5), D(5), D(5), E_]); C.ok('going between the two pages builds each once', not bad(r) and DR['tpBuild1'] == 1 and DR['tpBuild2'] == 1, DR); r = run([D(5), D(5), D(2), P(1), F(1, 1), D(5), D(5)]); C.ok('  and new LRs build both again', DR['tpBuild1'] == 2 and DR['tpBuild2'] == 2, DR)
r = run([D(3), D(4)]); C.ok('Style on the bars: the note names the numbers, and no curve', any('At the right now: same-source LRs at or' in t for t in last(r)) and '9 of 100' in last(r), last(r)[-9:]); r = run([D(3), D(4), D(4)]); C.ok('  and back', any('The numbers at the right now count the' in t for t in last(r)) and not any('curve' in t.lower() for t in last(r) if t != 'Curves'), last(r)[-9:])
r = run([D(4)]); C.ok('Style on the curves', any("Morrison's style: same-source" in t for t in last(r)))
def bars(r):
    x, y = lrs(1); h = float(r.G['TPHW']); lo = float(r.G['TPX0']); n = round((float(r.G['TPX1']) - lo) / h); H = [np.bincount(np.clip(np.floor((v - lo) / h + 1e-9).astype(int), 0, n - 1), minlength=n) / len(v) for v in (x, y)]; return max(H[0].max(), H[1].max())
r = run([D(3)]); C.ok('the top of the bars is the next round number above the tallest one', bars(r) <= float(r.G['TPHM']) <= 2.5 * bars(r), (bars(r), r.G['TPHM']))
s = open(REPO + 'programs/TippettLab_beta_ver09.txt', encoding='utf-8').read()
for n, ev, k in (('a practice set', [D(1), P(2)], 1), ('a shift', [D(2), P(1), F(1, 1)], 1), ('Calibrate', [D(2), P(2)], 2), ('Show every number', [K(30), P(3), E_], 1), ('Back to the LRs', [D(2), P(3)], 1)): r = run(ev); C.ok('a box says that the program is working: ' + n, not bad(r) and DR.get('tpBusy') == k, DR)
C.ok('the opening page is shown before the first set is made', s.index('Making the first practice set') < s.index('  tpQuant();\n  tpExample(1);\n  TEXTOUT_P("Press any key or tap the screen to start."'))
r = L.run([K(1), E_]); T = txt(r, pages(r)[0]); C.ok('  it says what to do first, and the version', any('Can a method separate known same-source pairs' in t for t in T) and 'beta ver09' in T, T)
def hp(ev): r = run(ev + [K(30), P(6), E_, E_]); return next((t for i in pages(r) for t in txt(r, i)[:1] if ' help ' in t), '')
C.ok('help opens at the page about the screen in sight', [hp(e).split('help ')[1][0] for e in ([], [D(5)], [D(3)], [D(4)], [D(2), P(1), F(1, 1)])] == ['1', '5', '3', '3', '7'])
r = run([K(30), P(6), K(8), TAP(5, 5), K(7), K(7), K(7)] + [K(8)] * 8); t = [int(x.split('help ')[1][0]) for i in pages(r) for x in txt(r, i)[:1] if ' help ' in x]; C.ok('right, a tap and left turn the pages; the last one ends', not bad(r) and t == [1, 2, 3, 2, 1, 1, 2, 3, 4, 5, 6, 7, 8], (bad(r), t))
H = ' '.join(x for i in pages(r) for x in txt(r, i)); mm = [cmin(*lrs(i)) for i in (1, 2, 3, 4)]; C.ok('help 7: sets 1 to 4 have the same Cllr min, and 2 to 4 a larger Cllr', 'their Cllr min is the same' in H and max(mm) - min(mm) < 1e-12 and all(sum(cl(*lrs(i))) > sum(cl(*lrs(1))) for i in (2, 3, 4)), mm)
for w in ('An LR of 1 costs 1 bit', 'Not validated for forensic, clinical, or legal use.', 'The practice sets are made up'): C.ok('help says: ' + w, w in H)
W = [w for w in ('chance', 'share') if re.search(r'\b%s' % w, H)]; C.ok('"probability" and "proportion", never "chance" or "share"', not W, W)
layout(L); C.end()
