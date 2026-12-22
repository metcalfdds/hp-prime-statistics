"""test_NormExplorer.py -- the four-point standard (verify/standard/README.md) for NormExplorer. Reference: areas from Python's erfc, values from
an area by bisection of it, sample statistics worked out here. R gives the same: pnorm(130, 100, 15, lower = FALSE) = 0.02275013,
qnorm(.975) = 1.959964, 1 - pnorm(qnorm(.95) - 1) = 0.2595110 (the power for d = 1, one value)."""
from kit_lab import *
import random
FILE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else 'programs/NormExplorer_beta_ver03.txt'
L = Lab(FILE, 'NORMEXP', quiet=('ne_Sweep', 'ne_Rest'))
def tame(f, *a):       # the emptying of the keys before and after a page must not eat the next event of the script
    L.p.polled = -5; r = f(*a); L.p.polled = -5; return r
for q in ('ne_WaitAny', 'ne_ShowCurve', 'ne_Explorer', 'ne_ZPanel', 'ne_HelpPages', 'ne_AnimStd'): L.wrap(q, tame)
W, ESC, LT, RT, UP, DN = K(1), K(4), K(7), K(8), K(2), K(12); Q = [P(11)]; m_ = lambda s: s.replace('\u2212', '-').replace(',', '')
run = lambda ev, **k: L.run([W] + ev + Q, tmax=k.pop('tmax', 20), **k)
def dist(m, s): return [P(1), F(m, s)]
low = lambda x: math.erfc(-x / 2 ** .5) / 2
def inv(p):
    a, b = -40., 40.
    for _ in range(200): c = (a + b) / 2; a, b = (c, b) if low(c) < p else (a, c)
    return a
C.ok('the reference itself, as in R', abs(low(-2) - .02275013) < 1e-8 and abs(inv(.975) - 1.959964) < 1e-6 and abs(low(1 - inv(.95)) - .2595110) < 1e-7)
def pr(p): return '< 0.0001' if p < .00005 else '> 0.9999' if p >= .99995 else '%.4f' % p
def says(p): return 'more than 99 of 100' if p >= .995 else 'about %d of 100' % math.floor(100 * p + .5) if p >= .01 else 'about 1 in {:,}'.format(math.floor(1 / p + .5)) if p >= .0001 else 'fewer than 1 in 10,000'
def close(s, p):       # the printed area is p rounded, give or take one in the last place when p is at a rounding edge
    if s[0] in '<>': return s == pr(p) or abs(p - (.00005 if s[0] == '<' else .99995)) < 1e-9
    return abs(float(s) - p) <= .0000501
def panel(r, w): return next((txt(r, i) for i in pages(r) if any(w in t for t in txt(r, i))), [])
def good(r): return not r.err and not r.left and r.ended
# ---- areas from x ----
rng = random.Random(5); bad = []; n = 0; words = 0
D = [(0, 1), (100, 15), (2.4, .6), (-9000, 1000), (10000, .5), (.0125, .0025), (500, 100), (3, .00002), (0, 1000)]
for m, s in D:
    for t in (1, 2, 3, 4):
        for z in rng.sample([0, 1, -1.96, 3.2, 3.89, 3.9, 6, -8, 30], 3) + [round(rng.uniform(-3, 3), 3)]:
            x = round(m + z * s, 8); y = round(x + rng.choice([.3, 1, 2.5]) * s, 8)
            if max(abs(x), abs(y)) > 10000: continue
            r = run(dist(m, s) + [P(3), P(t), F(x) if t < 3 else F(*rng.sample([x, y], 2)), W, W]); n += 1
            a, b = low((x - m) / s), low(-(x - m) / s); c = low(-(y - m) / s); mid = low(-(x - m) / s) - c if x > m else low((y - m) / s) - a; p = (a, b, mid, a + c)[t - 1]
            T = panel(r, ('Left-tail', 'Right-tail', 'Probability between', 'Probability outside')[t - 1]); line = next((v for v in T if v.startswith(('P(X < x)', 'P(X > x)', 'P(a < X < b)', 'P(outside)'))), ''); q = re.sub(r'^P\(.*?\) (= )?', '', line)
            comp = next((re.sub(r'^.*?(?=[<>] 0|\d\.\d{4}$)', '', v) for v in T if v.startswith(('Complement', 'Outside', 'Between'))), ''); sn = next((v for v in T if v.startswith('That is')), '')
            if not good(r) or not close(q, p) or not close(comp, 1 - p) or abs(r.G['NE_P'] - p) > 1e-9 * max(1, 0) or not (says(p) in sn or min(abs(100 * p % 1 - .5), abs(p - .995)) < 1e-6 or p < .01): bad.append((m, s, t, x, y, q, p, comp, sn, r.err, r.left)); continue
            pic = txt(r, pages(r)[-1]); area = [v for v in pic if v.startswith(('P(X', 'P(a', 'P(out'))]; words += 1
            if len(area) != 1 or not close(re.sub(r'^P\(.*?\) (= )?', '', area[0]), p): bad.append(('picture', m, s, t, x, area, p))
C.ok('%d areas on nine curves: the number, its complement, the sentence, Home and the picture' % n, not bad, bad[:3])
C.ok('no area is printed as 0.0000 or 1.0000: 6 SDs out on both sides', all(('> 0.9999' in ' '.join(panel(run(dist(100, 15) + [P(3), P(t), F(x), W, W]), w)) and '1.0000' not in ' '.join(panel(run(dist(100, 15) + [P(3), P(t), F(x), W, W]), w)[3:])) for t, x, w in ((1, 190, 'Left-tail'), (2, 10, 'Right-tail'))))
r = run([P(3), P(3), F(2, 2)]); C.ok('two equal boundaries are asked for again in words', good(r) and 'two different boundaries' in r.msgs[0], r.msgs)
for v in (10001, -10001, 1e99):
    r = run([P(3), P(1), F(v)]); C.ok('x = %g is refused in words' % v, good(r) and 'from -10,000 to 10,000' in m_(r.msgs[0]).replace('10000', '10,000'), r.msgs)
# ---- values from an area ----
bad = []; n = 0
for m, s in ((0, 1), (100, 15), (-9000, 900)):
    for p in (.0001, .05, .5, .9, .999, .99999): 
        r = run(dist(m, s) + [P(4), P(1), F(p), W, W]); T = panel(r, 'Score at a percentile'); n += 1
        if not good(r) or 'x = ' + m_(fx(m + inv(p) * s + 1e-13, 4)) not in map(m_, T) or not any(v.startswith('%g%% of' % (100 * p)) for v in T): bad.append((m, s, p, T))
    for al in (.001, .05, .125, .2):
        for t, w, z in ((2, 'Right-tail critical', -inv(al)), (3, 'Left-tail critical', inv(al)), (4, 'Two-tailed critical', -inv(al / 2))):
            r = run(dist(m, s) + [P(4), P(t), F(al), W, W]); T = panel(r, w); n += 1; zs = m_(next((v for v in T if v.startswith('z*')), '')).replace('± ', '')
            if not good(r) or abs(float(zs[5:]) - z) > 6e-5 or not any(v.startswith('α = %g' % al) for v in T) or not any('If H₀ is true, ' + says(al) in v for v in T): bad.append((m, s, al, t, T))
C.ok('%d percentiles and critical values, each with its α or percent as typed' % n, not bad, bad[:3])
for typed, pc in ((.95, '95'), (95, '95'), (1, '1'), (.9999, '99.99'), (99.99, '99.99'), (.683, '68.3')):
    r = run([P(4), P(5), F(typed), W, W]); T = panel(r, 'interval'); z = -inv((1 - float(pc) / 100) / 2); C.ok('central interval typed %s: "Central %s%%"' % (typed, pc), good(r) and 'Central %s%% interval' % pc in T and 'z* = ± ' + fx(z, 4) in T and 'Each tail holds %g%%' % round((100 - float(pc)) / 2, 6) in T, T)
for v in (0, 100, -5, 250): r = run([P(4), P(5), F(v)]); C.ok('a central proportion of %s is refused in words' % v, good(r) and 'above 0 and below 1' in r.msgs[0])
for t in (2, 3, 4): r = [run([P(4), P(t), F(v)]) for v in (0, .0009, .2001, 1, -1)]; C.ok('α outside 0.001 to 0.2, item %d: refused in words' % t, all(good(z) and '0.001 to 0.2' in z.msgs[0] for z in r))
# ---- the z-solver: the worked line multiplies out with the numbers shown ----
bad = []
for x, m, s in ((130, 100, 15), (3.27, 2.5, .625), (-4, 7, 700), (.013, .0125, .0025), (9999, -9999, 1000), (100, 100, 15), (101, 100, 700)):
    z = (x - m) / s
    for t, ev, ans in ((1, F(x, m, s), z), (2, F(round(z, 4), m, s), m + round(z, 4) * s), (3, F(x, round(z, 4), s), x - round(z, 4) * s), (4, F(x, m, round(z, 4)), (x - m) / round(z, 4) if round(z, 4) else None)):
        if ans is None or t == 4 and not 0 < ans <= 1000: continue
        r = run([P(5), P(t), ev, W]); T = panel(r, 'Solve for'); w = m_(next((v for v in T if v.startswith(('z = (x', 'x = μ +', 'μ = x', 'σ = (x'))), ''))
        e = w.split(' = ')[-1]; e = re.sub(r'\)\(', ')*(', e); e = re.sub(r'(?<=[ \d])\((?=[-\d.]+\)\*)', '(', e)
        try: v = eval(e)
        except Exception as q: v = None
        if not good(r) or v is None or abs(v - ans) > 1e-6 * max(1, abs(ans)): bad.append((t, x, m, s, w, ans, r.err, r.msgs))
        zz = (x - m) / s if t == 1 else round(z, 4); a = low(zz); h = m_(str(r.ret))
        if not close(re.sub(r'^.* p (= )?', '', h), a) or 'z = %.4f' % half(zz, 4) not in h.replace('-0.0000', '0.0000'): bad.append(('Home', t, h, zz, a))
        if not any(v.startswith('x is ') for v in T): bad.append(('sentence', T))
C.ok('z = (x − μ)/σ solved for each of the four: the worked line gives the answer, Home gives the area left of that z', not bad, bad[:3])
r = run(dist(100, 15) + [P(5), P(1), F(7, 5, 2), W]); C.ok('a solve that changes the curve says so', 'The curve in every menu item now has this μ and σ.' in panel(r, 'Solve for z') and r.screens[-1][0].startswith('CHOOSE NormExp: N(5.00, 2.00)'), r.screens[-1][0][:60])
r = run(dist(100, 15) + [P(5), P(1), F(130, 100, 15), W]); C.ok('a solve that leaves the curve alone does not', not any('now has' in t for t in panel(r, 'Solve for z')))
for t, vs in ((1, [(20000, 0, 1), (0, 20000, 1), (0, 0, 0), (0, 0, -1), (0, 0, 1001)]), (4, [(1, 0, 0), (1, 0, -2), (10000, -10000, 1)])):
    for v in vs: r = run([P(5), P(t), F(*v)]); C.ok('solver item %d with %s: refused in words, the curve stays' % (t, v), good(r) and len(r.msgs) == 1 and r.G['NE_MU'] == 0 and r.G['NE_SG'] == 1, r.msgs)
# ---- the curve itself ----
for v in ((0, 0), (0, -1), (10001, 1), (-10001, 1), (0, 1000.5), (1e60, 1), (5, 1e-12)): r = run(dist(*v)); C.ok('μ, σ = %s: refused in words' % (v,), good(r) and len(r.msgs) == 1 and (r.G['NE_MU'], r.G['NE_SG']) == (0, 1), r.msgs)
r = run([P(1), F([1, 2], [3])]); C.ok('a list is not taken by the number fields', good(r) and r.msgs[:1] == ['(field refused a list)'])
bad = []
for m, s, a, b in ((.125, .125, '0.125', '0.125'), (100, 15, '100.00', '15.00'), (2.375, .0625, '2.375', '0.0625'), (-9999.5, 1000, '-9999.50', '1000.00'), (.001, .00025, '0.0010', '0.00025')):
    r = run(dist(m, s) + [P(9), P(1), W]); T = [m_(t) for t in panel(r, 'Normal PDF')]
    if not good(r) or 'μ = ' + a.replace('0.0010', '0.00100') not in T or 'σ = ' + b not in T: bad.append((m, s, T[:12]))
C.ok('μ and σ stand on the picture as they were typed', not bad, bad)
for m, s in ((100, 15), (7, 700), (.0125, .0025)):
    r = run(dist(m, s) + [P(9), P(1), W]); T = [m_(t) for t in panel(r, 'Normal PDF')]; v = {t[:6]: [float(q) for q in t[8:].replace('…', '..').split('..')] for t in T if '%: ' in t}
    C.ok('the three bands of N(%s, %s)' % (m, s), good(r) and all(abs(v[k][0] - (m - j * s)) < 1e-6 * s + 1e-9 and abs(v[k][1] - (m + j * s)) < 1e-6 * s + 1e-9 for k, j in (('68.27%', 1), ('95.45%', 2), ('99.73%', 3))), v)
note = lambda r: [any('does not fit' in t for t in txt(r, i)) for i in pages(r)]
r = run(dist(100, 15) + [P(9), P(1), W, P(2), S(2), S(2), S(2), S(1), ESC]); v = note(r); C.ok('"N(0,1) reference does not fit" shows once, just after Ref was switched on', good(r) and sum(v) == 1, v)
# ---- power ----
bad = []
for m, s, m2, al in ((100, 15, 115, .05), (0, 1, .2, .001), (0, 1, 3, .2), (100, 15, 200, .05), (2.4, .6, 2.45, .125)):
    r = run(dist(m, s) + [P(7), P(3), F(m2, al), W, W]); T = panel(r, 'Power picture'); d = (m2 - m) / s; pw = low(d + inv(al)); g = [t for t in T if t.startswith('power')][0]; be = [t for t in T if t.startswith('β')][0]
    if not good(r) or not close(re.sub(r'^power (= )?', '', g), pw) or not close(re.sub(r'^β (= )?([<> ]*[\d.]+).*', r'\2', be), 1 - pw) or 'd = %s' % fx(d, 3) not in T[2] + T[3] or 'μ₂ = ' + m_(fx(m2, 4)) not in m_(T[2]) or 'If H₁ is true, ' + says(pw) not in ' '.join(T): bad.append((m, m2, al, pw, T))
C.ok('the power picture with μ₂ and α from one form', not bad, bad[:2])
bad = []
for m, s, m2, al in ((100, 15, 115, .05), (0, 1, 1, .05), (0, 1, 3, .2), (100, 15, 200, .05), (2.4, .6, 2.45, .125), (9000, 300, 9900, .01), (0, 1, .2, .001)):
    r = run(dist(m, s) + [P(7), P(3), F(m2, al), W, W]); x = m - s * inv(al); p2 = low((m2 - x) / s); g = visible(L.p.cur['G0'])
    a = [i for i in g if str(i[1]).startswith(('x₀ = ', 'power'))]
    if not good(r) or len(a) != 2 or any(i[3] > 29 for i in a) or not str(a[0][1]).endswith('P(X > x₀) = ' + pr(al)) or not close(re.sub(r'^power (= )?|: the area.*', '', str(a[1][1])), p2) or any('z = ' in str(i[1]) and 40 < i[3] < 190 and str(i[1])[0] != 'z' for i in g): bad.append((m, m2, al, a, r.err))
C.ok('since beta ver03 the numbers of the power picture stand above the plot, clear of the red line and the curves', not bad, bad[:2])
r = L.run([W, P(6), P(5)], H={'D1': [1, 2, 3, 4]}); C.ok('the normal probability plot: the program says that it ends, and ends, so that the Statistics app has the keys', not r.err and not r.left and r.ended and 'NormExplorer ends now' in r.msgs[-1], (r.err, r.msgs))
import kit_python as KP
PV = {'NEPMU': 100, 'NEPSG': 15}; PV = {'NEpmu': 100, 'NEpsg': 15, 'NEpn': 1000, 'NBINS': 32, 'NEplo': 40, 'NEpw': 3.75}; O_ = [KP.run(KP.block(KP.newest('NormExplorer')), PV, t)[0]['NEpout'] for t in (70001, 70002, 950000, 70001)]; mm = [(100 + 15 * o[32] / 1000, 15 * ((o[33] - o[32] ** 2 / 1000) / 999) ** .5) for o in O_]
C.ok('the sample from the Python block starts from the clock: after switching on, another time gives another sample (found on the Virtual Calculator)', O_[0] != O_[1] != O_[2] != O_[0] and O_[0] == O_[3] and all(995 <= sum(o[:32]) <= 1000 and abs(a - 100) < 2 and abs(b - 15) < 1.5 for o, (a, b) in zip(O_, mm)), mm)
r = run([P(6), P(5)]); C.ok('  without data it says what is missing and stays', good(r) and 'list D1' in r.msgs[-1], r.msgs)
for v, w in (((90, .05), 'must be above μ = 100.00'), ((100, .05), 'must be above μ'), ((20000, .05), '10,000'), ((110, .5), '0.001 to 0.2')): r = run(dist(100, 15) + [P(7), P(3), F(*v)]); C.ok('power form %s: refused in words' % (v,), good(r) and w in r.msgs[0], r.msgs)
r = run(dist(100, 15) + [P(7), P(1), F(130), W, P(7), P(2), W]); C.ok('the second curve on, d = 2.00, and off again', good(r) and 'd = 2.00' in txt(r, pages(r)[1]) and not any(t.startswith('d = ') for t in last(r)))
# ---- the Explorer ----
r = run(dist(9990, 15) + [P(2)] + [RT] * 9 + [ESC]); C.ok('μ stops at 10,000 and says so', good(r) and r.G['NE_MU'] == 0 and any('the limit is 10,000' in t for i in pages(r) for t in txt(r, i)))
r = run(dist(0, 990) + [P(2)] + [UP] * 9 + [ESC]); C.ok('σ stops at 1,000 and says so', good(r) and any('σ stops here' in t for i in pages(r) for t in txt(r, i)) and any('σ = 1,000.00' in txt(r, i) for i in pages(r)))
r = run(dist(100, 15) + [P(3), P(1), F(115), W, W, P(2), S(6), S(1)] + [RT] * 60 + [ESC]); C.ok('a boundary stops at the edge of the window and says why', good(r) and any('Edge of the window' in t for i in pages(r) for t in txt(r, i)))
bad = []
for sd in range(8):
    g = random.Random(sd); m, s = g.choice(D); ev = [g.choice([LT, RT, UP, DN, K(50), K(45), K(47), S(1), S(2), S(3), S(4), S(6), TAP(g.randint(40, 308), g.randint(45, 185))]) for _ in range(60)]
    r = L.run([W] + dist(m, s) + [P(2)] + ev, tmax=30)
    for i in pages(r):
        T = [m_(t) for t in txt(r, i)]; mu = [t for t in T if t.startswith('μ = ')]; a = [t for t in T if t.startswith('area to the')]; x0 = [t for t in T if t.startswith('x₀ = ')]
        if a and x0:
            z = float(x0[0].split('z = ')[1]); p = low(z if 'left' in a[0] else -z); v = re.sub(r'^area to the \w+ (= )?', '', a[0])
            if v[0] not in '<>' and abs(float(v) - p) > .0022 or v[0] == '<' and p > .0002 or v[0] == '>' and p < .9998: bad.append((m, s, x0, a, p))
    if r.err: bad.append((sd, r.err))
C.ok('8 walks of 60 keys and taps: each area agrees with the z beside it', not bad, bad[:3])
r = run([P(2), S(6), S(6), S(1), W, ESC, ESC]); C.ok('Help on the third row of soft keys, Esc back to the curve', good(r) and any('Help 5/7: Explorer soft keys' in txt(r, i) for i in pages(r)))
# ---- samples and data ----
for i, n in ((1, 200), (2, 1000), (3, 5000)):
    r = run(dist(100, 15) + [P(6), P(6), P(i), W], tmax=60); T = last(r); C.ok('a sample of %d' % n, good(r) and 'sample n = {:,}'.format(n) in T and sum(r.G['NE_BINS'][:32]) <= 0 + n and any(t.startswith('s = ') and abs(float(t[4:]) - 15) < 15 * 4 / (2 * n) ** .5 for t in T), [t for t in T if ' = ' in t][:6])
X = [round(random.Random(3).gauss(70, 4) + i * .01, 2) for i in range(40)]; mean = lambda z: sum(z) / len(z); sd = lambda z: (sum((a - mean(z)) ** 2 for a in z) / (len(z) - 1)) ** .5
X = [round(v, 2) for v in (random.Random(3).gauss(70, 4) for _ in range(1))] + [round(random.Random(i).gauss(70, 4), 2) for i in range(39)]
r = run([P(6), P(1), W, P(9), P(8), W], H={'D1': X}); T = panel(r, 'your data'); C.ok('your own data: n, mean and s', good(r) and 'your data n = 40' in T and any(t.startswith('s = ') and abs(float(t[4:]) - sd(X)) < .00501 for t in T) and any(re.fullmatch(r'.? = [\d.]+', t) and abs(float(t.split('= ')[1]) - mean(X)) < .00501 for t in T), [t for t in T if ' = ' in t])
C.ok('  Diagnostics names them as your own', any('your own data, read from the lists' in t for t in last(r)))
Y = [round(v * 1.1 + 3, 2) for v in X[:25]]; r = run([P(6), P(2), W], H={'C1': X, 'C2': Y}); sp = ((39 * sd(X) ** 2 + 24 * sd(Y) ** 2) / 63) ** .5; T = last(r); C.ok('two groups: pooled SD and d', good(r) and 'σ = ' + fx(sp, 2) in T and 'd = ' + fx((mean(Y) - mean(X)) / sp, 2) in T, T[-8:])
b = sum((x - mean(X[:25])) * (y - mean(Y)) for x, y in zip(X, Y)) / sum((x - mean(X[:25])) ** 2 for x in X[:25]); Y2 = [y + (i % 5 - 2) * .7 for i, y in enumerate(Y)]; XX = X[:25]
b = sum((x - mean(XX)) * (y - mean(Y2)) for x, y in zip(XX, Y2)) / sum((x - mean(XX)) ** 2 for x in XX); e = [y - mean(Y2) - b * (x - mean(XX)) for x, y in zip(XX, Y2)]
r = run([P(6), P(3), W], H={'C1': XX, 'C2': Y2}); C.ok('residuals: their s, with n − 1', good(r) and abs(r.G['NE_HS'] - sd(e)) < 1e-9 or 's = ' + fx(sd(e), 2) in last(r), (last(r)[:8], sd(e)))
r = run([P(6), P(4)], H={'D1': X}); C.ok('z-scores of D1 into D2', good(r) and max(abs(a - (x - mean(X)) / sd(X)) for a, x in zip(r.H['D2'], X)) < 1e-9)
for ev, H in (([P(6), P(1)], {}), ([P(6), P(1)], {'D1': [5]}), ([P(6), P(1)], {'D1': [5, 5, 5]}), ([P(6), P(2)], {'C1': [1, 2]}), ([P(6), P(3)], {'C1': [1, 1, 1], 'C2': [1, 2, 3]}), ([P(6), P(3)], {'C1': [1, 2, 3], 'C2': [2, 4, 6]}), ([P(6), P(4)], {'D1': [7, 7]}), ([P(6), P(7)], {})):
    r = run(ev, H=H); C.ok('menu 6 item %d with %s: a sentence, no stop' % (ev[1][1], H or 'nothing'), good(r) and len(r.msgs) == 1, r.msgs or r.err)
r = run(dist(100, 15) + [P(6), P(6), P(1), W] + dist(50, 5)); C.ok('a new curve clears the old histogram and says so', good(r) and 'The histogram is cleared' in r.msgs[0] and r.G['NE_HN'] == 0)
# ---- the animation: the curve can be seen at every step ----
nd = L.p.ns['f_NE_NORMDRAW']; FR = []
def spy(*a): nd(*a); FR.append((a[0], a[1], L.p.G['NE_WLO'], L.p.G['NE_WHI'], L.p.G['NE_YMX']))
L.p.ns['f_NE_NORMDRAW'] = spy
for m, s in ((100, 15), (2.4, .6), (9000, 1), (-300, 20), (0, 700), (5, 1)):
    FR.clear(); r = run(dist(m, s) + [P(8), W]); q = [(1 / (b * (2 * math.pi) ** .5) / y, 270 * b / (hi - lo_)) for a, b, lo_, hi, y in FR]
    C.ok('N(%s, %s) becomes N(0,1): peak 60 to 100%% of the height, one SD at least 7 pixels, in all %d pictures' % (m, s, len(FR)), good(r) and len(FR) == 22 and all(.6 < a <= 1 and b >= 7 for a, b in q) and all(lo_ <= a <= hi for a, b, lo_, hi, y in FR) and FR[-1][:2] == (0, 1), (min(q), max(q)))
L.p.ns['f_NE_NORMDRAW'] = nd
r = run([P(8)]); C.ok('N(0,1) has nothing to standardize, and the program says so', good(r) and 'already N(0,1)' in r.msgs[0])
L2 = Lab(FILE, 'NORMEXP', quiet=('ne_Sweep',)); L.p, L2.p = L2.p, L.p
for q in ('ne_WaitAny', 'ne_ShowCurve', 'ne_ZPanel', 'ne_AnimStd'): L.wrap(q, tame)
r = run(dist(100, 15) + [P(8), W, W]); C.ok('a key ends the animation at its last picture, another goes to the menu', good(r) and any('Same shape' in t for t in last(r)) and len(pages(r)) < 6, (r.err, r.left, len(r.screens)))
L.p, L2.p = L2.p, L.p
# ---- opening page, help, Quit, Home ----
r = L.run([W, P(10)] + [W] * 7 + [P(11)]); C.ok('the opening page and seven help pages with words, limits, sources and version', good(r) and any('NormExplorer: The Normal Curve' in t for t in txt(r, pages(r)[0])) and all(any('Help %d/7' % i in t for q in pages(r) for t in txt(r, q)) for i in range(1, 8)) and all(any(w in t for q in pages(r) for t in txt(r, q)) for w in ('Cohen', 'Marsaglia', '-10,000 to 10,000', 'beta ver03', '0.001 to 0.2')))
r = L.run([W, P(10), W, ESC, P(11)]); C.ok('Esc leaves the help', good(r))
C.ok('nothing worked out: Home is told so', run([]).ret == 'NormExp: no result this time')
r = L.run([W, P(0)]); C.ok('Esc on the menu ends the program and leaves N(0,1)', r.ended and not r.err and (r.G['NE_MU'], r.G['NE_SG'], r.G['NE_HN']) == (0, 1, 0))
C.ok('no text past an edge in %d sessions' % L.n, not L.lay, dict(list(L.lay.items())[:3])); C.end()
