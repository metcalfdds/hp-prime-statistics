#!/usr/bin/env python3
"""test_EpiStats.py -- the four-point standard, EpiStats: the unusual entries of every form and grid, against R and against
formulas written here from their definitions (exact fractions where they matter). The runner keeps 12 digits (prec), as the
calculator's Home arithmetic does. BINOMIAL_CDF is the runner's own built-in; for n up to 200,000 it is taken here from the
incomplete beta function, because the runner's plain sum would take minutes."""
from kit_play import *
import math, itertools
from fractions import Fraction as Q
from statistics import NormalDist
nan, inf = float('nan'), float('inf'); ND = NormalDist()
# R 4: X = chisq.test without and with Yates' correction (statistic, p); F = fisher.test p, conditional OR, its 95% CI;
# w = prop.test(correct = FALSE) intervals (Wilson) and e = binom.test intervals (exact) of a/(a+c) and of d/(b+d)
TAB = {
  (12, 5, 8, 30): {'X':(12.4546661,0.00041694891,10.4060012,0.00125606442),'F':(0.000729007177,8.55841038,2.08751498,41.2911462),'w':(0.386581501,0.781193468,0.706244459,0.937397689),'e':(0.360542587,0.808809939,0.697428648,0.951939222)},
  (0, 10, 5, 5): {'X':(6.66666667,0.00982327451,4.26666667,0.0388671038),'F':(0.0325077399,0,0,0.836542843),'w':(0,0.434482465,0.151763244,0.582864523),'e':(0,0.52182375,0.118241103,0.616196267)},
  (5, 0, 3, 9): {'X':(7.96875,0.00475917922,5.24265046,0.0220396714),'F':(0.00904977376,inf,1.51311643,inf),'w':(0.305742395,0.863155714,0.700854952,1),'e':(0.244863216,0.914766586,0.663732883,1)},
  (10, 0, 0, 10): {'X':(20,7.74421643e-06,16.2,5.69941162e-05),'F':(1.08250882e-05,inf,11.1359131,inf),'w':(0.7224672,1,0.7224672,1),'e':(0.691502892,1,0.691502892,1)},
  (0, 10, 10, 0): {'X':(20,7.74421643e-06,16.2,5.69941162e-05),'F':(1.08250882e-05,0,0,0.089799551),'w':(0,0.2775328,0,0.2775328),'e':(0,0.308497108,0,0.308497108)},
  (7, 7, 7, 7): {'X':(0,1,0,1),'F':(1,1,0.179277441,5.57794665),'w':(0.267992025,0.732007975,0.267992025,0.732007975),'e':(0.230360541,0.769639459,0.230360541,0.769639459)},
  (1, 0, 0, 0): {'X':(nan,nan,nan,nan),'F':(1,nan,nan,nan),'w':(0.206549314,1,nan,nan),'e':(0.025,1,nan,nan)},
  (0, 0, 3, 4): {'X':(nan,nan,nan,nan),'F':(1,nan,nan,nan),'w':(0,0.561497032,0.510109164,1),'e':(0,0.707598226,0.397635364,1)},
  (10, 0, 7, 0): {'X':(nan,nan,nan,nan),'F':(1,nan,nan,nan),'w':(0.360054426,0.783889432,nan,nan),'e':(0.329247154,0.815563038,nan,nan)},
  (0, 3, 0, 9): {'X':(nan,nan,nan,nan),'F':(1,nan,nan,nan),'w':(nan,nan,0.467694665,0.911058332),'e':(nan,nan,0.428141538,0.945139355)},
  (1, 1, 1, 1): {'X':(0,1,0,1),'F':(1,1,0.0064129909,155.933482),'w':(0.0945312057,0.905468794,0.0945312057,0.905468794),'e':(0.0125791171,0.987420883,0.0125791171,0.987420883)},
  (3, 1, 1, 3): {'X':(2,0.157299207,0.5,0.479500122),'F':(0.485714286,6.40830887,0.211732915,621.933751),'w':(0.300641843,0.954412739,0.300641843,0.954412739),'e':(0.19412045,0.993690537,0.19412045,0.993690537)},
  (60000, 40000, 59000, 41000): {'X':(20.7490404,5.23578101e-06,20.707563,5.35042573e-06),'F':(nan,nan,nan,nan),'w':(0.501360865,0.507042225,0.502729585,0.509615508),'e':(0.50135668,0.507046477,0.502723454,0.509621783)},
  (100000, 100000, 100000, 100000): {'X':(0,1,0,1),'F':(nan,nan,nan,nan),'w':(0.497808715,0.502191285,0.497808715,0.502191285),'e':(0.497806207,0.502193793,0.497806207,0.502193793)},
  (1000, 1000, 1, 0): {'X':(0.9995005,0.317431403,4.2456751e-30,1),'F':(nan,nan,nan,nan),'w':(0.994363056,0.99982363,0,0.00382675849),'e':(0.994446616,0.999974708,0,0.0036820839)},
  (400, 600, 350, 650): {'X':(5.33333333,0.0209213353,5.12213333,0.0236225588),'F':(0.0235922211,1.23795476,1.02845454,1.49059584),'w':(0.49754988,0.568777064,0.492285223,0.547592227),'e':(0.496890846,0.569512748,0.491884675,0.548021055)},
  (1, 99, 900, 1000): {'X':(82.5098368,1.05145557e-19,80.6473723,2.69813084e-19),'F':(1.15234872e-25,0.0112342925,0.000286429305,0.0643550377),'w':(0.000195947579,0.006259834,0.891532973,0.925447558),'e':(2.80992811e-05,0.00616817843,0.891420002,0.92618428)},
  (100000, 1, 1, 100000): {'X':(199994,0,199990,0),'F':(nan,nan,nan,nan),'w':(0.999943353,0.999998235,0.999943353,0.999998235),'e':(0.999944285,0.999999747,0.999944285,0.999999747)},
  (4, 8, 2, 10): {'X':(0.888888889,0.345778586,0.222222222,0.637351888),'F':(0.640405361,2.4059228,0.262839019,33.1769087),'w':(0.299993315,0.903228589,0.337164156,0.754404819),'e':(0.222778096,0.956728132,0.307571659,0.784698493)},
  (20, 0, 0, 0): {'X':(nan,nan,nan,nan),'F':(1,nan,nan,nan),'w':(0.838874842,1,nan,nan),'e':(0.831566529,1,nan,nan)},
}
# R mantelhaen.test: common OR, 95% CI, chi-square and p without, then with, the continuity correction
MH = {
  ((20, 10, 10, 10), (8, 12, 10, 10)): (1.2,0.519653513,2.77107719,0.182573803,0.669170622,0.0456434508,0.830825246),
  ((0, 5, 5, 5), (3, 12, 10, 10)): (0.168224299,0.0392868213,0.720328443,6.29414789,0.0121137237,4.89661821,0.0269093432),
  ((5, 5, 0, 0), (8, 12, 10, 10)): (0.666666667,0.190538499,2.3325703,0.393939394,0.530235924,0.0984848485,0.753655507),
  ((1, 1, 1, 1), (1, 1, 1, 1)): (1,0.0625488362,15.9875077,0,1,0,1),
  ((100000, 1, 1, 100000), (1, 1, 1, 1)): (199995,28171.9945,1419778.78,199987.667,0,199983.667,0),
  ((50, 100, 20, 200), (10, 300, 5, 400)): (4.34760705,2.62464499,7.20161665,36.4063154,1.60183351e-09,34.9713371,3.34594645e-09),
  ((3, 3, 3, 3), (4, 4, 4, 4)): (1,0.227275235,4.39995146,0,1,0,1),
  ((2, 0, 0, 100), (5, 0, 0, 50)): (inf,nan,nan,100.625495,1.11128097e-23,85.7537698,2.03795366e-20),
}

t = Tally(); M = Many('EpiStats'); M.p.prec = True; UD = -1e99
BC = lambda s, n, p, *k: 0.0 if k[-1] < 0 else 1.0 if k[-1] >= n else 1 - ibeta(k[-1] + 1, n - k[-1], p)
type(M.p).b_BINOMIAL_CDF = lambda s, n, p, *k: BC(s, n, p, k[-1]) - (BC(s, n, p, k[0] - 1) if len(k) > 1 else 0)
LF, RT, UP, DN, ENT, ESC, PLUS, MINUS, NO = K(7), K(8), K(2), K(12), K(30), K(4), K(50), K(45), F(None)
tab = lambda m, *v: [P(m), PLUS, F(*v)]
fine = lambda p: not p.err and not p.overs
def L(p, *w): return [x for x in p.scr if all(q in str(x) for q in w)]
def nxt(p, s, k=1): return p.scr[p.scr.index(s) + k]
def same(a, b, r=2e-6, z=1e-11): return (a == UD and b != b) or a == b or abs(a - b) <= r * abs(b) or (abs(a) < z and abs(b) < z)
def cm(x, d): return '{:,.{}f}'.format(x, d)
def ptx(p, d): return '< %.*f' % (d, 10 ** -d) if p < 10 ** -d else '%.*f' % (d, p)
def tail(tb, w, up):        # P(a or more) or P(a or fewer) at odds ratio w, all totals fixed: exact weights
    a, b, c, d = tb; r, s, k = a + b, c + d, a + c; lo = max(0, k - s); hi = min(r, k); g = [math.lgamma(r + 1) - math.lgamma(i + 1) - math.lgamma(r - i + 1) + math.lgamma(s + 1) - math.lgamma(k - i + 1) - math.lgamma(s - k + i + 1) + i * math.log(w) for i in range(lo, hi + 1)]
    m = max(g); e = [math.exp(x - m) for x in g]; return sum(v for i, v in zip(range(lo, hi + 1), e) if (i >= a if up else i <= a)) / sum(e)
# ---- the 2x2 module: 20 tables, every page, every reading, every worked step
for tb, R in TAB.items():
    a, b, c, d = tb; N = sum(tb); bad = []
    p = M.run(tab(1, *tb) + [DN, DN, RT, RT, RT, UP, DN, RT, DN, ENT, DN, ENT, DN, ENT, RT, DN, DN, DN, DN, RT]); g = p.G
    if not fine(p) or 'EXACT ODDS' not in p.scr[0]: bad.append((p.err, p.overs, p.scr[:2]))
    for k, v in zip(('EP_CHISQ', 'EP_CHISQ_P', 'EP_CHISQ_YATES'), R['X']):
        if not same(g[k], v, 3e-5 if 'P' in k[8:] else 2e-6, 1e-9): bad.append((k, g[k], v))
    if N > 2000: bad += [('Fisher above 2,000', g['EP_FISHER_P'])] * (g['EP_FISHER_P'] != -1)
    else:
        if not same(g['EP_FISHER_P'], R['F'][0], 1e-6): bad.append(('Fisher', g['EP_FISHER_P'], R['F'][0]))
        w = R['F'][1]
        if w == w and 0 < w < inf and not same(g['EP_OR_CMLE'], w, 2e-4): bad.append(('MLE', g['EP_OR_CMLE'], w))
        if w == w:
            ci = g['EP_OR_CMLE_CI']
            if w > 0 and abs(tail(tb, ci[0], True) - .025) > 1e-6: bad.append(('lower end', ci))
            if w < inf and abs(tail(tb, ci[1], False) - .025) > 1e-6: bad.append(('upper end', ci))
    or_ = Q(a * d, b * c) if b * c else None; rr = Q(a, a + b) / Q(c, c + d) if c and a + b else None; rd = Q(a, a + b) - Q(c, c + d) if a + b and c + d else None
    for k, v in (('EP_OR', or_), ('EP_RR', rr), ('EP_RD', rd)):
        if not same(g[k], nan if v is None else float(v), 1e-10, 1e-13): bad.append((k, g[k], v))
    ok = (a + b) * (c + d) * (a + c) * (b + d) > 0
    if not same(g['EP_PHI'], (a * d - b * c) / math.sqrt((a + b) * (c + d) * (a + c) * (b + d)) if ok else nan, 1e-9): bad.append(('phi', g['EP_PHI']))
    h = 0 if a * b * c * d else .5; lo, s = math.log((a + h) * (d + h) / ((b + h) * (c + h))), math.sqrt(sum(1 / (x + h) for x in tb))
    if not all(same(x, y, 1e-8) for x, y in zip(g['EP_OR_CI'], (math.exp(lo - 1.96 * s), math.exp(lo + 1.96 * s)))): bad.append(('Woolf', g['EP_OR_CI']))
    s3 = M.run(tab(1, *tb) + [RT, RT]); pv = [R['X'][1], R['X'][3]]
    if ok:
        want = [ptx(pv[0], 5) + (' *' if pv[0] < .05 else ''), ptx(pv[1], 5) + (' *' if pv[1] < .05 else '')]
        if not all(x in s3.scr for x in want): bad.append((want, s3.scr[5:12]))
        al = pv + ([R['F'][0]] if N <= 2000 else []); v = 'in every test' if max(al) < .05 else 'disagree' if min(al) < .05 else 'No p here'
        if not L(s3, v): bad.append((v, s3.scr[-5:]))
        if N <= 2000 and bool(L(s3, "use Fisher's")) != (N < 20 or min(a + b, c + d) * min(a + c, b + d) / N < 5): bad.append('the small-table rule')
    elif s3.scr.count('undef') != 3 or not L(s3, 'nothing can be tested') or L(s3, 'No p here'): bad.append(s3.scr)
    # the diagnostic module with the same table, all six pages
    q = M.run(tab(3, *tb) + [RT, RT, PLUS, PLUS, DN, DN, DN]); g = q.G
    if not fine(q): bad.append(('module 3', q.err, q.overs))
    for k, v in (('EP_SENS', (a, a + c)), ('EP_SPEC', (d, b + d)), ('EP_PPV', (a, a + b)), ('EP_NPV', (d, c + d))):
        if not same(g[k], v[0] / v[1] if v[1] else nan, 1e-10): bad.append((k, g[k]))
    for k, v in (('EP_SENS_CI', R['w'][:2]), ('EP_SPEC_CI', R['w'][2:]), ('EP_SENS_CP', R['e'][:2]), ('EP_SPEC_CP', R['e'][2:])):
        if v[0] == v[0] and not all(same(x, y, 3e-6, 3e-6) for x, y in zip(g[k], v)): bad.append((k, g[k], v))
    if a + c and b + d:
        se, sp = Q(a, a + c), Q(d, b + d)
        for k, v in (('EP_LRPOS', se / (1 - sp) if sp < 1 else None), ('EP_LRNEG', (1 - se) / sp if sp else None), ('EP_YOUDEN', se + sp - 1)):
            if not same(g[k], nan if v is None else float(v), 1e-9): bad.append((k, g[k], v))
    pe = Q((a + b) * (a + c) + (c + d) * (b + d), N * N); ka = (Q(a + d, N) - pe) / (1 - pe) if pe < 1 else None
    if not same(g['EP_KAPPA'], nan if ka is None else float(ka), 1e-6): bad.append(('kappa', g['EP_KAPPA'], ka))
    # the risk module: refuses an empty row, else all five pages
    r = M.run(tab(2, *tb) + ([P(0)] if not (a + b and c + d) else [RT] * 4))
    if not (a + b and c + d): bad += [('risk: not refused', r.boxes)] * (not any('needs people in both rows' in x for x in r.boxes))
    else:
        r3 = M.run(tab(2, *tb) + [RT, RT]); x = a * (c + d) - c * (a + b)
        if not fine(r) or not fine(r3): bad.append(('risk', r.err, r.overs, r3.overs))
        if x and abs(rd) >= Q(1, 10 ** 6) and not L(r3, ' ' + cm(math.ceil(1 / abs(rd)), 0) + (' exposed' if x > 0 else ' to prevent')): bad.append(('NNT', float(1 / abs(rd)), r3.scr[2:8]))
        if not x and not L(r3, 'NNT: undefined'): bad.append(r3.scr[:6])
    t.ok('1 the table %s in modules 1, 2 and 3: every page, and R\'s numbers' % (tb,), not bad, bad[:3], 12)
# all whole-number NNTs of rows of 1 to 40: the rounded-up NNT is the exact one
bad = 0; k = 0; rnd = random.Random(2)
pool = [(a, n, c, m) for n in range(1, 41) for m in (n, 12, 30) for a in range(0, n + 1, 3) for c in range(0, m + 1, 4) if a * m != c * n and Q(1) / abs(Q(a, n) - Q(c, m)) == int(Q(1) / abs(Q(a, n) - Q(c, m)))]
for a, n, c, m in rnd.sample(pool, 150): r = M.run(tab(2, a, n - a, c, m - c) + [RT, RT]); w = int(Q(1) / abs(Q(a, n) - Q(c, m))); bad += not L(r, ' %d ' % w); k += 1
t.ok('2 the NNT of %d tables whose NNT is a whole number is that number (4/12 against 2/12: 6)' % k, bad == 0, bad, k)
r = M.run(tab(2, 4, 8, 2, 10) + [RT] * 4); t.ok('2 the icon page says 6 too', L(r, '= 6.00, round up: 6') and L(r, 'Expose 6 '), L(r, 'NNT = '))
# ---- grids and forms: what is refused, what is rounded, Cancel
bad = []; k = 0; old_ = (3, 4, 5, 6)
for m in (1, 2, 3):
    for i in range(4):
        for v, w in ((-1, 'from 0 to 100,000'), (100001, 'at most 100,000'), (1e12, 'at most 100,000')):
            e = list(old_); e[i] = v; p = M.run([P(m), PLUS, F(*e)]); k += 1
            if p.err or not p.boxes or w not in p.boxes[-1] or p.G['ESCEL'] != [0, 0, 0, 0]: bad.append((m, i, v, p.err, p.boxes))
        e = list(old_); e[i] = 2.5; p = M.run([P(m), PLUS, F(*e)]); k += 1
        if p.err or not any('rounded' in x for x in p.boxes) or p.G['EP_TABLE'][i] != 3: bad.append((m, i, 2.5, p.boxes))
        for v, w in ((-1, 'from 0 to 100,000'), (100001, 'at most 100,000'), (2.5, 'was rounded')):
            p = M.run([P(m)] + [RT] * (i % 2) + [DN] * (i // 2) + [ENT, F(7), ENT, F(v)]); k += 1
            if p.err or not p.boxes or w not in p.boxes[-1] or p.G['ESCEL'][i] != (3 if v == 2.5 else 7): bad.append(('cell', m, i, v, p.boxes, p.G['ESCEL']))
        p = M.run([P(m)] + [RT] * (i % 2) + [DN] * (i // 2) + [ENT, F(7), ENT, NO]); k += 1
        if p.G['ESCEL'][i] != 7: bad.append(('Cancel', m, i))
    p = M.run([P(m), SOFT(6)]); q = M.run([P(m), PLUS, F(0, 0, 0, 0)]); k += 2
    if 'The table is empty' not in p.boxes[-1] or 'The table is empty' not in q.boxes[-1]: bad.append((m, 'empty'))
    p = M.run([P(m), PLUS, NO, PLUS, F(*old_), ESC, P(m), SOFT(5), P(m), SOFT(6)]); k += 3
    if p.err or p.G['EP_TABLE'] != list(old_): bad.append((m, 'after Cancel', p.err, p.G['EP_TABLE']))
t.ok('1 grids of modules 1 to 3: past each end, a decimal, an empty table, Cancel: refused or rounded in words; the old counts stand', not bad, bad[:3] or '%d entries' % k, k)
p = M.run([P(2), TAP(5, 100), TAP(319, 200), TAP(200, 30), TAP(180, 230), SOFT(3)]); t.ok('1 taps beside the cells and on the blank key do nothing', fine(p) and not p.formsq, p.err, 5)
bad = []
for args, w in (((-1, 2, 3, 4), 'every count must be 0 or more'), ((1.5, 2, 3, 4), 'whole numbers'), ((0, 0, 0, 0), 'the table is empty'), (([1, 2], 2, 3, 4), 'four whole numbers from 0 to 100,000'), ((1, 'x', 3, 4), 'four whole numbers'), ((1, 2, 3, 100001), 'at most 100,000')):
    z = M.p; z.G.update({a: z.cp(v) for a, v in M.G0.items()}); z.setup([]); z.cur = {}
    try: r = z.ns['f_EPISTATS2X2'](*args)
    except PPLError as e: r = str(e)
    if r != -1 or not z.boxes or w not in z.boxes[-1]: bad.append((args, r, z.boxes))
t.ok('1 EpiStats2x2 from Home: a negative, a decimal, zeros, a list, a text, 100,001: refused in words', not bad, bad, 6)
# round 142: a call from Home that is accepted shows the approved line in a box, once, before any page; its value is R's
W142 = 'Teaching aid only. Not validated for clinical, forensic, or legal use.'; bad = []; at = []; keep = play_beta.Play.b_MSGBOX
play_beta.Play.b_MSGBOX = lambda s, t, *a: (at.append(len(s.shots)), keep(s, t, *a))[1]
for args, fp in [(tb, R['F'][0]) for tb, R in TAB.items() if 0 < sum(tb) <= 2000][:8] + [((20, 80, 10, 90), 0.0734275897)]:          # fisher.test(matrix(c(20, 10, 80, 90), 2))$p.value
    z = M.p; z.G.update({a: z.cp(v) for a, v in M.G0.items()}); z.H = dict(M.H0); z.nst = z.ticks = z.pol = z.last = 0; z.pend = None; z.down = False; z.overs = {}; z.hush = 0   # as Many.run starts a session
    z.setup([K(4)]); z.cur = {}; del at[:]          # Esc leaves the results
    try: r = z.ns['f_EPISTATS2X2'](*args)
    except (PPLError, Done) as e: r = type(e).__name__ + ' ' + str(e)
    if z.boxes != [W142] or at != [0] or not z.shots or isinstance(r, str) or not same(r, fp, 1e-6): bad.append((args, r, fp, z.boxes, at, len(z.shots)))
play_beta.Play.b_MSGBOX = keep
t.ok('1 EpiStats2x2 from Home, nine tables: one box with the approved line before the first page, and the value that comes back is R\'s Fisher p', not bad, bad[:3], 9)
bad = []
for args in ((-1, 2, 3, 4), (1.5, 2, 3, 4), (0, 0, 0, 0), ([1, 2], 2, 3, 4), (1, 2, 3, 100001)):
    z = M.p; z.G.update({a: z.cp(v) for a, v in M.G0.items()}); z.setup([]); z.cur = {}
    try: r = z.ns['f_EPISTATS2X2'](*args)
    except PPLError as e: r = str(e)
    if r != -1 or len(z.boxes) != 1 or W142 in z.boxes or z.shots: bad.append((args, r, z.boxes))
t.ok('1 EpiStats2x2 from Home, refused: the one box is the refusal, and no page is shown', not bad, bad, 5)
p = M.run([P(1), K(4)]); t.ok('1 EpiStats from the Program Catalog (its first page carries the line): no box comes', fine(p) and W142 not in p.boxes, p.boxes)
# ---- incidence rates
def ir(*v): return [P(4), F(*v)]
bad = []; k = 0
for v in ((3, 2, 2.5, .75), (0, 0, 10, 10), (0, 5, 100, 100), (5, 0, 100, 100), (100000, 100000, .001, 100000), (1, 1, 100000, .001), (7, 7, 50, 50), (1, 100000, 100000, .001)):
    a, u, x, y = map(lambda z: Q(str(z)), v); p1, p2, p3 = [M.run(ir(*v) + [RT] * i) for i in range(3)]; g = p1.G; k += 4
    if not all(map(fine, (p1, p2, p3))): bad.append((v, p1.err, p1.overs, p2.overs, p3.overs))
    if not same(g['EP_IR_EXP'], float(a / x), 1e-10) or not same(g['EP_IRR'], float(a / x / (u / y)) if u else nan, 1e-10) or not same(g['EP_IRD'], float(a / x - u / y), 1e-9): bad.append((v, g['EP_IRR'], g['EP_IRD']))
    if not a and nxt(p2, 'AP (exposed):') != 'undef' or a / x == u / y and not L(p3, 'NNT undefined'): bad.append((v, p2.scr[-6:], p3.scr[-5:]))
p = M.run(ir(3, 2, 2.5, .75)); bad += [p.scr] * (not (L(p, '3 cases / 2.5 person-time') and L(p, '2 cases / 0.75 person-time') and L(p, '1.20000') and L(p, '2.66667')))
for v, w in (((-1, 1, 1, 1), 'Cases must be from 0 to 100,000'), ((1, 1, 0, 1), 'person-time from 0.001 to 100,000'), ((1, 1, 1, -5), 'person-time from 0.001'), ((100001, 1, 1, 1), 'at most 100,000'), ((1, 1, .0009, 1), '0.001 to 100,000'), ((1, 1, 1, 100001), '0.001 to 100,000')):
    p = M.run(ir(*v)); k += 1
    if p.err or w not in p.boxes[-1]: bad.append((v, p.boxes))
p = M.run(ir(2.4, 3, 10, 10)); bad += [p.boxes] * (not (p.boxes and 'rounded' in p.boxes[0] and L(p, '2 cases / 10'))); p = M.run([P(4), NO, P(0)]); bad += [p.err] * bool(p.err)
t.ok('1 incidence rates: the ends, zeros, fractions of person-time, six refusals, a decimal count, Cancel', not bad, bad[:3], k + 2)
# ---- stratified: R's mantelhaen.test; the crude and stratum ratios; no 999
def st(kind, u, v, *e): return [P(5), P(kind), PLUS, F(*u), PLUS, F(*v)] + list(e)
def bd(S, psi):              # Breslow-Day without Tarone's term, from its definition; the fitted a by halving
    x = 0
    for a, b, c, d in S:
        r, k, n = a + b, a + c, a + b + c + d; lo, hi = max(0, r + k - n), min(r, k)
        for _ in range(200):
            m = (lo + hi) / 2; lo, hi = (m, hi) if m * (n - r - k + m) < psi * (r - m) * (k - m) else (lo, m)
        x += (a - lo) ** 2 * (1 / lo + 1 / (r - lo) + 1 / (k - lo) + 1 / (n - r - k + lo))
    return x, 2 * ND.cdf(-math.sqrt(x))
for (u, v), R in MH.items():
    bad = []; p = M.run(st(1, u, v, RT)); g = p.G
    for x, y in zip([g['EP_OR_MH']] + g['EP_ORMH_CI'] + [g['EP_MH_CHI'], g['EP_MH_P']], R[:5]):
        if not (y == inf and x == UD) and y == y and not same(x, y, 2e-5): bad.append((x, y))
    if R[5] != R[3] and not L(p, 'with continuity correction: ' + cm(R[5], 3)): bad.append((R[5], L(p, 'contin')))
    if R[5] == R[3] and not L(p, 'no continuity correction (as in R)'): bad.append(L(p, 'contin'))
    if all(min(x[0] + x[1], x[2] + x[3], x[0] + x[2], x[1] + x[3]) > 0 for x in (u, v)) and 0 < R[0] < inf:
        w = bd((u, v), R[0])[1]
        if not same(g['EP_BD_P'], w, 1e-4, 1e-8): bad.append(('BD', g['EP_BD_P'], w))
    f3 = M.run(st(1, u, v, RT, RT, UP, DN, UP, DN, DN, DN)); f1 = M.run(st(1, u, v))
    if not all(map(fine, (p, f3, f1))) or any('999.0' in str(x) for q in (p, f1, f3) for s in q.shots for x in s): bad.append((p.err, p.overs, f3.err, f3.overs, f1.overs))
    t.ok('1 stratified OR %s %s: R\'s mantelhaen.test, Breslow-Day by hand, no "999"' % (u, v), not bad, bad[:3], 8)
bad = []; k = 0
Z = [(0, 0, 0, 5), (0, 1, 0, 4), (5, 5, 0, 0), (3, 0, 2, 0), (1, 0, 0, 0), (4, 6, 2, 8), (100000, 100000, 1, 100000)]
for kind in (1, 2):
    for u, v in itertools.product(Z, Z):
        if kind == 2: uu, vv = [(x[0], x[2], x[0] + x[1], x[2] + x[3]) for x in (u, v)]
        else: uu, vv = u, v
        if max(uu + vv) > 100000: continue
        for n in (0, 1, 2):
            p = M.run(st(kind, uu, vv, *[RT] * n)); k += 1
            if not fine(p) or any('999.' in str(x) for x in p.scr): bad.append((kind, u, v, n, p.err, p.overs, [x for x in p.scr if '999.' in str(x)]))
            if n == 0:
                for i, (a, b, c, d) in enumerate((u, v)):
                    un = min(a + b, c + d, a + c, b + d) == 0 if kind == 1 else a + b == 0 or c + d == 0 or c == 0
                    if un != any('undef' in str(x) for x in p.scr if str(x).startswith(('OR', 'RR')[kind - 1] + '₁₂'[i])): bad.append((kind, u, v, i, p.scr))
t.ok('1 two strata with empty rows, columns and cells: every page, and "undef" exactly where a ratio is 0/0 or x/0', not bad, bad[:2] or '%d pages' % k, k)
# rates by strata: definition of the M-H rate ratio with exact fractions; its CI (Greenland-Robins)
bad = []; k = 0
for u, v in (((3, 2, 2.25, 4.125), (5, 6, 10, 20)), ((0, 2, 10, 10), (0, 1, 5, 5)), ((4, 0, 10, 10), (3, 0, 5, 5)), ((100000, 1, 1, 100000), (1, 1, 1, 1)), ((2, 3, 100, 0), (4, 4, 50, 60)), ((7, 9, 100000, 1), (3, 3, 3, 3))):
    S = [[Q(str(x)) for x in s] for s in (u, v)]; num = sum(a * y / (x + y) for a, c, x, y in S); den = sum(c * x / (x + y) for a, c, x, y in S); var = sum((a + c) * x * y / (x + y) ** 2 for a, c, x, y in S)
    for n in (0, 1, 2):
        p = M.run(st(3, u, v, *[RT] * n)); k += 1; g = p.G
        if not fine(p) or any('999.' in str(x) for x in p.scr): bad.append((u, v, n, p.err, p.overs))
    if not same(g['EP_IRR_MH'], float(num / den) if den else nan, 1e-9): bad.append((u, v, g['EP_IRR_MH']))
    if den and num and not same(g['EP_IRRMH_CI'][1], float(num / den) * math.exp(1.959964 * math.sqrt(var / num / den)), 1e-6): bad.append((u, v, g['EP_IRRMH_CI']))
p = M.run(st(3, (3, 2, 2.25, 4.125), (5, 6, 10, 20))); bad += [p.scr] * (not (L(p, '2.25') and L(p, '4.125') and L(p, 'PT = 6.375')))
for v, w in ((.5, 'from 1 to 100,000'), (100001, 'at most 100,000'), (-1, 'from 0 to 100,000')): p = M.run([P(5), P(3), PLUS, F(3, 2, v, 5)]); bad += [(v, p.boxes)] * (w not in p.boxes[-1]); k += 1
p = M.run([P(5), P(2), PLUS, F(5, 2, 4, 9)]); bad += [p.boxes] * ('smaller than its cases' not in p.boxes[-1]); p = M.run(st(3, (3, 2, 0, 0), (1, 1, 1, 1))); bad += [p.boxes] * ('person-time must be greater than 0' not in p.boxes[-1])
t.ok('1 stratified rates: person-times as typed (2.25, 4.125), zeros, the ends, five refusals', not bad, bad[:2], k + 2)
# ---- sample sizes: every form at its ends; n from the normal quantiles of Python
def ss(i, *v): return M.run([P(6), P(i), F(*v)])
z = ND.inv_cdf; bad = []; k = 0
for p1, p2, a, w in itertools.product((.0001, .3, .5, .999), (.0002, .31, .9999), (.001, .05, .2), (.5, .8, .999)):
    pb = (p1 + p2) / 2; n = math.ceil(2 * pb * (1 - pb) * (z(1 - a / 2) + z(w)) ** 2 / (p1 - p2) ** 2 - 1e-9); q = ss(1, p1, p2, a, w); k += 1
    if not fine(q) or not L(q, 'n = ' + cm(n, 0)) or not L(q, 'N = ' + cm(2 * n, 0)): bad.append((p1, p2, a, w, n, q.err, q.overs, L(q, 'n = ')))
for d_, s, a, w in itertools.product((-10000, -.5, .001, 1, 10000), (.001, 2, 1000), (.001, .0125, .2), (.5, .999)):
    n = max(1, math.ceil(2 * s * s * (z(1 - a / 2) + z(w)) ** 2 / d_ ** 2 - 1e-9)); q = ss(2, d_, s, a, w); k += 1
    if abs(d_) / s < math.sqrt(2) * (z(1 - a / 2) + z(w)) / 10000:
        if not q.boxes or 'would pass 100,000,000' not in q.boxes[-1]: bad.append((d_, s, a, w, q.boxes))
    elif not fine(q) or not L(q, 'n = ' + cm(n, 0)): bad.append((d_, s, a, w, n, q.err, q.overs, L(q, 'n = ')))
for x, e, a in itertools.product((.001, .5, .999), (.0001, .05, .999), (.001, .05, .2)):
    n = max(1, math.ceil(z(1 - a / 2) ** 2 * x * (1 - x) / e ** 2 - 1e-9)); q = ss(3, x, e, a); k += 1
    if e < z(1 - a / 2) * math.sqrt(x * (1 - x)) / 10000: bad += [(x, e, a)] * ('too small' not in q.boxes[-1])
    elif not fine(q) or not L(q, 'n = ' + cm(n, 0)): bad.append((x, e, a, n, q.err, q.overs, L(q, 'n = ')))
for s, e, a in itertools.product((.001, 10, 1000), (.001, 2, 1000), (.001, .05, .2)):
    n = max(1, math.ceil((z(1 - a / 2) * s / e) ** 2 - 1e-9)); q = ss(4, s, e, a); k += 1
    if e / s < z(1 - a / 2) / 10000: bad += [(s, e, a)] * ('too small a part' not in q.boxes[-1])
    elif not fine(q) or not L(q, 'n = ' + cm(n, 0)): bad.append((s, e, a, n, q.err, q.overs, L(q, 'n = ')))
t.ok('1 the four sample-size forms at the ends of every field: n is Python\'s', not bad, bad[:3] or '%d problems' % k, k)
bad = []; k = 0
for i, base, lim in ((1, (.5, .3, .05, .8), ((0, 1, -1, 2), (0, 1, .5), (0, 1, .0009, .2001), (0, 1, .4999, .9991))), (2, (1, 2, .05, .8), ((0, 10001, -10001), (0, -1, 1001), (0, .0009, .2001), (0, 1, .4999, .9991))), (3, (.5, .05, .05), ((0, 1, -1), (0, 1, -1), (0, .0009, .2001))), (4, (10, 2, .05), ((0, -1, 1001), (0, -1, 1001), (0, .0009, .2001)))):
    for j, vs in enumerate(lim):
        for v in vs:
            e = list(base); e[j] = v; q = ss(i, *e); k += 1
            if q.err or not q.boxes or not re.search(r'between 0 and 1|must be different|from 0\.001 to 0\.2|from 0\.5 to 0\.999|above 0 and at most 1,000|-10,000 to 10,000|must not be 0', q.boxes[-1]): bad.append((i, j, v, q.err, q.boxes))
    q = M.run([P(6), P(i), NO, P(0)]); k += 1; bad += [(i, q.err)] * bool(q.err)
t.ok('1 sample sizes: 0, 1, a negative and one step past each end are refused with the allowed numbers; Cancel', not bad, bad[:3] or '%d entries' % k, k)
t.ok('2 a confidence of 98.75% is written whole; 95.0% as before', L(ss(3, .5, .05, .0125), 'Confidence = 98.75%') and L(ss(4, 10, 2, .05), 'Confidence = 95.0%'))
t.ok('3 each sample-size page names its formula', L(ss(1, .5, .3, .05, .8), 'pooled p') and L(ss(2, 1, 2, .05, .8), 'Normal approximation') and L(ss(3, .5, .05, .05), 'p(1-p)/E²') and L(ss(4, 10, 2, .05), 'σ is taken as known'))
# ---- point 2 and 3 on the pages
M.run([P(0)]); f = lambda n, *a: M.p.ns['f_' + n.upper()](*a)
bad = [(k_, f('es_KapTxt', k_)) for k_, w in ((-.001, 'Poor'), (0, 'Slight'), (.2, 'Slight'), (.206, 'Fair'), (.4, 'Fair'), (.41, 'Moderate'), (.6, 'Moderate'), (.61, 'Substantial'), (.8, 'Substantial'), (.81, 'Almost Perfect'), (1, 'Almost Perfect')) if f('es_KapTxt', k_) != w]
t.ok('2 the words for kappa are those of help page 7 at every boundary (0.20 Slight, 0.40 Fair ...)', not bad, bad, 11)
p = M.run(tab(3, 40, 10, 20, 30) + [RT]); q = M.run(tab(1, 40, 5, 10, 45) + [DN, DN]); t.ok('3 both kappa pages name Landis & Koch', L(p, 'Landis & Koch') and L(q, 'Landis & Koch'))
p = M.run(tab(1, 0, 10, 5, 5)); q = M.run(tab(1, 0, 10, 5, 5) + [RT] * 4); r = M.run(tab(2, 0, 10, 5, 5) + [RT]); u = M.run(tab(1, 12, 5, 8, 30) + [RT] * 4)
t.ok('3 the 0.5 added for a zero cell is said beside the interval, and only then', L(p, 'OR = ad/bc', '+0.5') and L(q, '0.5 added to every cell') and L(r, '0.5 added to every cell') and not L(u, '0.5 added'), '', 4)
p = M.run(tab(1, 10, 0, 0, 10) + [RT] * 4); q = M.run(tab(1, 10, 0, 10, 0) + [RT] * 4); t.ok('2 risks of 0 or 100 % in both rows: no interval of no width', L(p, 'SE = 0') and not L(p, '100.0-100.0') and not L(q, '1.00-1.00') and len(L(q, 'SE = 0')) == 2, L(p, '95% CI') + L(q, '95% CI'))
bad = [(v, d) for v in (.0499996, .04999951, .0500004, .05) for d in (3, 4, 5) if (float(ptx(v, f('es_PD', v, d))) < .05) != (v < .05)]; t.ok('2 a p next to 0.05 is shown on its side of 0.05', not bad, bad, 12)
p = M.run(tab(2, 9, 91, 10, 90) + [RT, RT]); t.ok('2 a risk difference that may be 0 is not called protective', not L(p, 'protective') and L(p, 'the risk was lower'))
b9 = M.run(tab(2, 30, 970, 20, 980) + [RT] * 3); c9 = M.run(tab(2, 30, 70, 20, 80) + [RT] * 3); t.ok('3 "rare" and "common" say 10 %', L(b9, 'both risks are under 10 %') and L(c9, '10 % or more'))
o, r_ = Q(30 * 980, 970 * 20), Q(30, 20); t.ok('2 OR 1.52 against RR 1.50: 1 %, as the page says', L(b9, 'OR = 1.52 overstates RR = 1.50 by only %d %%' % round(100 * (o / r_ - 1))), L(b9, 'OR = '))
# the 10 % rule: crude and M-H that differ by 9.5 to 10.5 %; the shown number is on the rule's side
bad = []; k = 0; rn = random.Random(9)
while k < 60:
    u, v = [[rn.randint(1, 40) for _ in range(4)] for _ in 'ab']; m = sum(Q(a * d, a + b + c + d) for a, b, c, d in (u, v)) / sum(Q(b * c, a + b + c + d) for a, b, c, d in (u, v)); s = [x + y for x, y in zip(u, v)]; cr = Q(s[0] * s[3], s[1] * s[2]); df = abs(cr - m) / m * 100
    if 9.5 <= df < 10.5:
        k += 1; p = M.run(st(1, u, v, RT)); n = float(re.search(r'differ by ([\d.]+) %', ' '.join(p.scr)).group(1))
        if (n >= 10) != (df >= 10) or bool(L(p, 'thumb: adjust')) != (df >= 10): bad.append((u, v, float(df), n))
t.ok('2 60 pairs of strata near the 10 % rule: the percentage shown fits the advice', not bad, bad[:3], 60)
p = M.run(st(2, (10, 5, 50, 50), (20, 10, 60, 60), RT)); q = M.run(st(2, (10, 5, 50, 50), (5, 10, 60, 60), RT)); t.ok('3 the rule of thumb for RR gives its size, 1.5', L(p, 'within a factor of 1.5') and L(p, 'our rule of thumb') and L(q, 'more than a factor of 1.5'))
p = M.run(st(1, (0, 5, 5, 5), (3, 12, 10, 10), RT, RT, DN)); q = M.run(st(1, (4, 5, 5, 5), (3, 12, 10, 10), RT, RT, DN)); t.ok('2 one stratum left with a zero cell: the row and M-H are told apart', L(p, 'its row adds 0.5') and L(q, "M-H = that stratum's OR"), '', 2)
p = M.run([P(1), PLUS, F(12, 5, 8, 30), ESC, P(8)]); g = p.G; q = M.run([P(1), PLUS, F(10, 0, 7, 0), ESC, P(8)]); t.ok('2 in Home: an undefined chi-square and phi are 999, as help 8 says; a defined one is itself', abs(g['EP_CHISQ'] - 12.4546661) < 1e-6 and q.G['EP_CHISQ'] == q.G['EP_PHI'] == q.G['EP_CHISQ_P'] == 999, (q.G['EP_CHISQ'], q.G['EP_PHI']))
# the prevalence slider at its ends; help pages
p = M.run(tab(3, 90, 10, 20, 80) + [RT, RT, RT] + [K(12)] * 12); q = M.run(tab(3, 90, 10, 20, 80) + [RT, RT, RT] + [K(2)] * 12); t.ok('1 the prevalence at 0 % and 100 %: PPV 0 and NPV 1, PPV 1 and NPV 0', fine(p) and fine(q) and L(p, 'PPV = 0.0 %') and L(p, 'NPV = 100.0 %') and L(q, 'PPV = 100.0 %') and L(q, 'NPV = 0.0 %'), L(p, 'PV = ') + L(q, 'PV = '), 24)
v = .9 * .01 / (.9 * .01 + .001 * .99)
bad = [i for i in range(1, 16) if not fine(M.run([P(7), P(i), ENT, P(0)]))]; t.ok('1 the 15 help pages open and close', not bad, bad, 15)
# since beta ver07: two pictures (found on the Virtual Calculator)
bad = []; n = 0
for u, v in itertools.product(((12, 5, 8, 30), (3, 12, 10, 10), (40, 60, 30, 70)), repeat=2):
    for e in ([], [DN], [UP]):
        p = M.run(st(1, u, v, RT, RT, *e)); n += 1; y = sorted({i[3] for i in p.cur['G0'] if i[0] == 'T' and 158 <= i[3] <= 214 and i[2] < 100}); b = [i for i in p.cur['G0'] if i[0] == 'T' and 'log scale' in str(i[1])]
        if not fine(p) or not b or any(d - c < 11 for c, d in zip(y, y[1:])): bad.append((u, v, p.err, y))
t.ok('3 the forest plot: the name of the axis and the lines under it stand at least 11 pixels apart', not bad, bad[:2], n)
bad = []; n = 0
for a, b, c, d in ((12, 5, 8, 30), (3, 1, 1, 3), (7, 7, 7, 7), (20, 5, 5, 20), (5, 20, 20, 5), (1, 9, 11, 3), (30, 10, 12, 40), (2, 8, 9, 1), (15, 15, 16, 14), (60, 40, 45, 55), (0, 10, 5, 5), (9, 1, 1, 9), (25, 30, 22, 31)):
    for k in range(5):
        p = M.run(tab(1, a, b, c, d) + [RT, RT, RT] + [TAP(60 + 60 * k, 100)] * (k > 0)); n += 1; R_ = [i for i in p.cur['G0'] if i[0] == 'R']; box = [i for i in R_ if i[3] - i[1] == 108 and i[4] - i[2] == 68]; red = [i for i in R_ if i[5] == p.G['ESRED'] and i[4] == 150]
        if not fine(p) or (p.G['ESQSEL'] >= 1 and len(box) != 1) or any(x[1] <= o[3] and x[3] >= o[1] and x[2] <= o[4] for x in red for o in box): bad.append(((a, b, c, d), k, p.err, box, red))
t.ok("3 Fisher's test: the box with the picked table never covers the red bar of one's own table", not bad, bad[:2], n)
import random
from kit_lab import Lab
from kit_touch import touching
LW = Lab('programs/EpiStats_beta_ver13.txt', 'EPISTATS'); random.seed(3); bad = []; T = [tuple(random.choice((0, 1, 3, 12, 77, 345, 999, 1234, 9999, 12345, 99999, 100000)) for _ in range(4)) for _ in range(150)] + [(100000,) * 4, (0, 99999, 99999, 99999), (12345, 98765, 23456, 87654)]
for tb in T:
    for k in (1, 2, 3):
        LW.fresh(); LW.p.cur['G1'] = []; LW.f('es_Arith', k, *tb); x = touching(LW.p.cur['G1'])
        if x: bad.append((k, tb, x))
t.ok('3 the worked arithmetic of OR, RR and RD: no line touches another, also with counts in the thousands (beta ver07; found in random use)', not bad, bad[:2], 3 * len(T))
# since beta ver08 (round 129): HP's published examples, the fourth soft key of the 2x2 and the diagnostic modules
from itertools import accumulate
def chi2(a, b, c, d, y=0): n = a + b + c + d; return n * max(0, abs(a * d - b * c) - y * n / 2) ** 2 / ((a + b) * (c + d) * (a + c) * (b + d))
def pt(p): return 'p < 0.0001' if p < 1e-4 else 'p = %.4f' % p
def cp(tb, y): x = chi2(*tb, y); return '%.3f, %s' % (x, pt(2 * ND.cdf(-x ** .5)))
def hyp(tb): a, b, c, d = tb; r_, k, n = a + b, a + c, a + b + c + d; f = [Q(math.comb(r_, i) * math.comb(n - r_, k - i), math.comb(n, k)) if 0 <= k - i <= n - r_ else Q(0) for i in range(r_ + 1)]; return f, a
def two(tb): f, a = hyp(tb); return float(sum(x for x in f if x <= f[a]))
X2_ = '\u03c7\u00b2'; H = {1: (80, 170, 120, 130), 2: (9, 21, 17, 13), 3: (75, 25, 65, 35), 4: (7, 10, 8, 5)}; f, a = hyp(H[4]); S = float(sum(f[:a + 1]))
t.ok("HP's own numbers: 13.33, 3.33, 2.381; 0.16, 0.06, 0.01 and 0.23; .09", ['%.2f' % chi2(*H[1]), '%.2f' % chi2(*H[2], 1), '%.3f' % chi2(*H[3])] == ['13.33', '3.33', '2.381'] and ['%.2f' % f[a - i] for i in range(3)] + ['%.2f' % S] == ['0.16', '0.06', '0.01', '0.23'] and '%.2f' % (.95 * .005 / (.95 * .005 + .05 * .995)) == '0.09' and Q(95, 1090) == Q(95, 100) * Q(5, 1000) / (Q(95, 100) * Q(5, 1000) + Q(5, 100) * Q(995, 1000)), '', 9)
says = {1: ('pages 17-04 and 17-05: 80 of 250 men and 120 of 250', X2_ + ' = 13.33, more than 6.63 (99%, 1 df)', 'Pearson ' + X2_ + ' = ' + cp(H[1], 0), 'Yates ' + X2_ + ' = ' + cp(H[1], 1)),
        2: ('page 105, 2 \u00d7 2 Contingency Table with Yates Correction:', X2_ + ' = 3.33', 'Yates ' + X2_ + ' = ' + cp(H[2], 1), 'Pearson ' + X2_ + ' = ' + cp(H[2], 0), "Fisher's exact test: " + pt(two(H[2]))),
        3: ('program III-6, page 18: group A 75 and 25, group B', X2_ + ' = 2.381', 'Pearson ' + X2_ + ' = ' + cp(H[3], 0), 'Yates ' + X2_ + ' = ' + cp(H[3], 1)),
        4: ('HP-65 Stat Pac 2 (1975), program 24, pages 92 to 94;', 'p\u2080 = 0.16, p\u2081 = 0.06, p\u2082 = 0.01, and their sum S = 0.23', 'this table: P = %.4f; one side: S = %.4f' % (f[a], S), 'two-sided: ' + pt(two(H[4])))}
for i, tb in H.items():
    p = M.run([P(1), SOFT(4), P(i)]); w = [x for x in says[i] + ("The data and the printed answer are Hewlett-Packard's.", 'Press any key or tap the screen to see the table.') if x not in p.scr]
    t.ok("HP's example %d: its book, HP's answer and EpiStats's stand on its page" % i, fine(p) and not w and p.scr[0].startswith("HP's example: "), (p.err, w, p.scr))
    p = M.run([P(1), SOFT(4), P(i), ENT, SOFT(6), RT, RT]); t.ok('  its counts go into the grid, and Run works them out', fine(p) and tuple(p.G['EP_TABLE']) == tb and same(p.G['EP_CHISQ'], chi2(*tb)) and same(p.G['EP_CHISQ_YATES'], chi2(*tb, 1)) and same(p.G['EP_FISHER_P'], two(tb), 1e-6), (p.err, p.G['EP_TABLE'], p.G['EP_CHISQ']), 4)
p = M.run([P(3), SOFT(4), P(1)]); w = [x for x in ('page 11: P(E\u2081) = 0.95, P(A/E\u2081) = 0.005, P(E\u2082) = 0.05, and', 'P(E\u2081/A) = .09', '1 - PPV = 95/1,090 = %.4f; PPV = %.4f' % (95 / 1090, 995 / 1090), "The four probabilities are Hewlett-Packard's.") if x not in p.scr]
t.ok("HP's example of Bayes' formula: its book, HP's answer and EpiStats's", fine(p) and not w, (p.err, w, p.scr))
p = M.run([P(3), SOFT(4), P(1), ENT, SOFT(6)]); g = p.G; t.ok('  its counts: sensitivity and specificity 0.995, prevalence 0.05, PPV 995/1,090', fine(p) and same(g['EP_SENS'], .995) and same(g['EP_SPEC'], .995) and same(g['EP_PPV'], 995 / 1090) and tuple(g['EP_TABLE']) == (995, 95, 5, 18905), (p.err, g['EP_SENS'], g['EP_PPV']), 4)
p = M.run([P(1), PLUS, F(12, 5, 8, 30), ESC, P(1), SOFT(4), P(0), SOFT(6)]); t.ok('  Cancel in the list of examples keeps the counts', fine(p) and tuple(p.G['EP_TABLE']) == (12, 5, 8, 30), p.err)
bad = [m for m in (2, 5) if (lambda p: not fine(p) or 'HP ex.' in str(p.scr))(M.run([P(m)] + [P(1)] * (m == 5) + [SOFT(4)]))]; t.ok('  the other grids have no such key', not bad, bad, 2)
LW.lay.clear() if hasattr(LW, 'lay') else 0; bad = []
for m, i in ((1, 1), (1, 2), (1, 3), (1, 4), (3, 1)):
    r = LW.run([P(m), ('tap', 187, 230), P(i), K(30), K(4), P(8)]); bad += [(m, i, r.err)] if r.err or r.left else []
for i in (1, 9): r = LW.run([P(7), P(i), K(30), P(0), P(8)]); bad += [(7, i, r.err)] if r.err else []
t.ok('3 the five pages, the grids after them and help pages 1 and 9: no text past an edge or on another text', not bad and not LW.lay, (bad, dict(list(LW.lay.items())[:3])), 7)
t.end()
