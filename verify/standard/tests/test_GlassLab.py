"""test_GlassLab.py -- the four-point standard (verify/standard/README.md) for GlassLab. References: Aitken and Taroni's equation (10.13) and Evett's coincidence probability written out again from the definitions, with sums of logarithms; the page of errors by Simpson's rule over the SD (the program uses 32 Gauss-Legendre nodes); the match interval from the definition; and the numbers printed in the books."""
from kit_number import *
L = Lab('programs/GlassLab_beta_ver10.txt', 'GLASSLAB'); D = S; E_ = K(4); DR = {}
def count(n):
    def g(f, *a): DR[n] = DR.get(n, 0) + 1; return f(*a)
    L.wrap(n, g)
for n in ('glDrawE', 'glDrawR', 'glDrawO', 'glBuildR', 'glBuildO', 'glOCurve', 'glBusy'): count(n)
def run(ev, **k): DR.clear(); return L.run([K(1)] + ev + k.pop('end', [E_]), tmax=k.pop('tmax', 50), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
Phi = lambda z: .5 * math.erfc(-z / 2 ** .5); HP2 = math.log(2 * math.pi)
def betw(a, b): return Phi(-a) - Phi(-b) if a >= 0 else Phi(b) - Phi(a)
def num(s): return float(s.replace(',', '').replace('\u2212', '-').replace('E- ', 'E-'))
def value(T, lab):
    "the number behind a label, and whether it stands behind < or >"
    for t in T:
        if t.startswith(lab):
            m = re.match(r'([<>]?) ?(\u2212?[\d.,]+(?:E[\u2212-]?\d+)?)', t[len(lab):].strip(' ='))
            if m: return m[1], num(m[2].rstrip('.,'))
    return None, None
def lg(T, lab):
    "log10 of the number behind a label (it may be too large for a float)"
    for t in T:
        m = re.match(r' ?(over|[<>])? ?([\d.,]+)(?:E ?([\u2212-]?) ?(\d+))?', t[len(lab):].strip(' =')) if t.startswith(lab) else None
        if m: return m[1], math.log10(float(m[2].rstrip('.,').replace(',', ''))) + (int(m[4]) * (-1 if m[3] else 1) if m[4] else 0)
    return None, None
def close(shown, want, digits): return shown is not None and abs(shown - want) <= abs(want) * .5000001 * 10 ** (1 - digits) + 1e-300
# ---- the match interval -----------------------------------------------------------------------------------------------
NM = 'Mg Al Fe Ti Mn La Ce Nd Sm Pb'.split()
KM = [[30500, 2217, 4169, 206, 112, 2.994, 5.728, 2.54, .542, 1.086], [30110, 2150, 4213, 194, 111, 3.034, 5.648, 2.81, .68, 1.056], [30580, 2226, 4155, 208, 115, 2.954, 5.69, 2.58, .89, 1.13]]
RM = [30400, 2321, 4590, 240, 112, 2.4, 5.8, 3, .7, 1.3]
def interval(km, rm, k, mn):
    out = []; kmin = 0; rows = []
    for j, y in enumerate(rm):
        v = [r[j] for r in km]; m = math.fsum(v) / len(v); s = (math.fsum((x - m) ** 2 for x in v) / (len(v) - 1)) ** .5; u = max(s, .03 * m) if mn else s
        out.append(not m - k * u <= y <= m + k * u); kmin = max(kmin, abs(y - m) / u if u else (1e99 if y != m else 0)); rows.append((m, s, u, m - k * u, m + k * u, y))
    return out, kmin, rows
def judgeE(name, r, km, rm, nm, k, mn):
    if bad(r): return C.ok(name, False, bad(r))
    o, km_, rows = interval(km, rm, k, mn); T = last(r); n = sum(o)
    w = ['k = ' + ('%g' % k)] + (['%d element%s outside:' % (n, '' if n == 1 else 's'), 'distinguishable', 'One element outside is enough for the rule to tell them apart.'] if n else ['Every element is', 'not distinguishable', 'Not distinguishable does not mean that it is the same window.'])
    w += ['when k is ' + fx(math.ceil(round(km_ * 100, 6)) / 100, 2)] if km_ < 1e98 else ['No k puts every']
    g = r.G['GL_VALS']; C.ok(name, all(x in T for x in w) and g[3] == n and (n == 0 or n > 4 or ', '.join(a for a, b in zip(nm, o) if b) in T), ([x for x in w if x not in T], g))
judgeE("Table 18.1, E2330's rule: Ti, La and Pb outside", run([]), KM, RM, NM, 4, 1)
judgeE('E2926: 3 SD, no minimum', run([D(2), P(2)]), KM, RM, NM, 3, 0); judgeE('own k = 4, the SD as measured', run([D(2), P(4)]), KM, RM, NM, 4, 0)
for k in (.5, 1, 2.75, 6.61, 6.62, 10): judgeE('k = %g typed' % k, run([D(1), F(k)]), KM, RM, NM, k, 1)
judgeE('Right four times, Up, Down twice: k = 3.4', run([K(8)] * 4 + [K(2), K(12), K(12)]), KM, RM, NM, 3.4, 1)
r = run([K(2)] * 7); C.ok('k stops at 10, and the page says so', 'k stops at 10 here.' in last(r) and 'k = 10' in last(r)); r = run([K(12)] * 5); C.ok('k stops at 0.5, and the page says so', 'k stops at 0.5 here.' in last(r) and 'k = 0.5' in last(r))
judgeE('a tap 40 pixels from the middle: k = 5', run([TAP(156, 80)]), KM, RM, NM, 5, 1)
def nums(r, word):
    "the rows of a page of every number: {element: numbers}, by the place of the words"
    for i, s in enumerate(r.screens):
        t = [(q[3], q[2], q[1]) for q in visible(s[1])] if not s[0].startswith(('CHOOSE', 'INPUT', 'MSGBOX')) else []
        if any(word in q[2] for q in t):
            o = {}
            for y, x, w in sorted(t): o.setdefault(y, []).append(w)
            return o
    return {}
def dg(c): return min(5, max(2, len(re.sub(r'^0+', '', c.split('E')[0].replace(',', '').replace('.', '').strip('\u2212')))))      # the digits that a column shows; beta ver06: fewer than five only to stay within 8 characters
def room(c, d=None): return len(c) <= 8 and (dg(c) == 5 or 'E' in c and len(c) >= 7 or float(num(c)) == 0 or len(c) == 8 or 'E' not in c)
def every(name, r, km, rm, nm, k, mn):
    o, _, rows = interval(km, rm, k, mn); a = {v[0]: v[1:] for v in nums(r, 'Every number 1/2').values()}; b = {v[0]: v[1:] for v in nums(r, 'Every number 2/2').values()}; ok = not bad(r); d = []
    for n, x, (m, s, u, lo, hi, y) in zip(nm, o, rows):
        q = a.get(n, []); p = b.get(n, [])
        good = len(q) == 4 and len(p) == 5 and all(room(c) and (close(num(c), v, dg(c) if 'E' in c else 5) or v == 0 and c == '0') for c, v in zip(q, (m, s, .03 * m, u))) and all(room(c) and close(num(c), v, dg(c) if 'E' in c else 5) for c, v in zip(p[:3], (lo, hi, y))) and p[4] == ('out' if x else 'in')
        if not good: ok = False; d.append((n, q, p, m, s, u, lo, hi, y))
    C.ok(name, ok, d[:2])
every('every number, Table 18.1', run([D(5), K(1), K(1)]), KM, RM, NM, 4, 1); every('every number, 3 SD', run([D(2), P(2), D(5), K(1), K(1)]), KM, RM, NM, 3, 0)
M6 = [[2000.5 + 31 * i + 7.25 * (i * j % 3) for j in range(4)] for i in range(3)] + [[2365.25 + j, 2524.5 + j, 2205.5 + j, 2400.25 + 9 * j] for j in range(3)]
rm = [sum(M6[i][j] for i in (3, 4, 5)) / 3 for j in range(4)]
MAT = L.p.b_SIZE.__globals__['Mat'] if hasattr(L.p.b_SIZE, '__globals__') else __import__('ppl2').Mat
def mat(ev, m, k='M2'): DR.clear(); return L.run([K(1), D(3), P(2)] + ev, H={k: MAT(m)}, tmax=50)
E4 = ['E1', 'E2', 'E3', 'E4']
r = mat([F(2, 3), E_], M6); judgeE('a matrix, 3 rows of the window and 3 found', r, M6[:3], rm, E4, 4, 1); C.ok('  and it says where the numbers come from', 'Window: M2, 3 measurements; found: mean of 3 rows' in last(r))
every('  every number, with a found mean of many digits', mat([F(2, 3), D(5), K(1), K(1), E_], M6), M6[:3], rm, E4, 4, 1)
judgeE('the same, window rows 0 = all but the last', mat([F(2, 0), E_], M6), M6[:5], M6[5], E4, 4, 1)
M12 = [[100. * (j + 1) + (i * 7 + j) % 5 for j in range(12)] for i in range(4)]; E12 = ['E%d' % (j + 1) for j in range(12)]
r = mat([F(2, 0), D(5), K(1), K(1), E_], M12); every('twelve elements: every number', r, M12[:3], M12[3], E12, 4, 1); judgeE('  and the chart', r, M12[:3], M12[3], E12, 4, 1)
r = mat([D(2), P(4), E_] if 0 else [F(2, 0), D(2), P(4), E_], [[5., 7.], [5., 7.1], [5., 7.05], [6., 7.2]]); judgeE('an element whose measurements are all 5, no minimum: no k takes 6 in', r, [[5., 7.], [5., 7.1], [5., 7.05]], [6., 7.2], ['E1', 'E2'], 4, 0)
one = [[1., 2.], [1.1, 2.1], [1.2, 2.2]]
for nm, m, f, w in (('no such matrix', None, (3, 0), 'not a matrix yet'), ('M10', one, (10, 0), 'whole number from 0 to 9'), ('M1.5', one, (1.5, 0), 'whole number from 0 to 9'), ('13 columns', [[1.] * 13] * 4, (2, 0), 'at most 12 elements'), ('2 rows', one[:2], (2, 0), 'from 3 to 50 rows'), ('51 rows', one * 17, (2, 0), 'from 3 to 50 rows'),
                    ('window rows 1', one, (2, 1), 'from 2 to 2'), ('window rows 3 of 3', one, (2, 3), 'from 2 to 2'), ('a 0', [[1., 0.]] + one, (2, 0), 'above 0'), ('a negative number', [[-1., 1.]] + one, (2, 0), 'above 0'), ('a huge number', [[1e12, 1.]] + one, (2, 0), 'below 1E12')):
    r = mat([F(*f), E_], m) if m else L.run([K(1), D(3), P(2), F(*f), E_]); C.ok('matrix, %s: refused in words, nothing changed' % nm, not r.err and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and 'othing was changed' in r.msgs[0] and "Window: the Handbook's Table 18.1, 3 measurements" in last(r), (r.err, r.msgs))
# ---- the refractive index ---------------------------------------------------------------------------------------------
src = open(L.path if hasattr(L, 'path') else 'programs/GlassLab_beta_ver10.txt', encoding='utf-8').read() if os.path.exists('programs/GlassLab_beta_ver10.txt') else open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../programs/GlassLab_beta_ver10.txt'), encoding='utf-8').read()
q = src[src.index('glLE()\nBEGIN'):]; LZ = [float(x) for x in re.findall(r'[\d.]+', q[q.index('{'):q.index('}')])]; q = q[q.index('glZc := '):]; LC = [int(x) for x in re.findall(r'\d+', q[q.index('{'):q.index('}')])]
C.ok("Lambert and Evett: 108 values, 2,269 fragments, mean 1.51821, SD 0.001770", len(LZ) == len(LC) == 108 and sum(LC) == 2269 and LZ == sorted(LZ))
LE = list(zip(LZ, LC))
def ln(x, m, v): return -(x - m) ** 2 / (2 * v) - .5 * (HP2 + math.log(v))
def lse(a): m = max(a); return m + math.log(math.fsum(math.exp(x - m) for x in a))
def ri(bg, x, m, y, n, sg, la):
    N = sum(c for _, c in bg); mu = math.fsum(z * c for z, c in bg) / N; s = (math.fsum(c * (z - mu) ** 2 for z, c in bg) / (N - 1)) ** .5; h = (la * s) ** 2; v = sg * sg; w = (m * x + n * y) / (m + n)
    b = lambda t, V: lse([math.log(c / N) + ln(t, z, V) for z, c in bg])
    f = ln(x - y, 0, v * (1 / m + 1 / n)); L1 = (f + b(w, v / (m + n) + h) - b(x, v / m + h) - b(y, v / n + h)) / math.log(10)
    L2 = (f + ln(w, mu, v / (m + n) + s * s) - ln(x, mu, v / m + s * s) - ln(y, mu, v / n + s * s)) / math.log(10); Z = (x - y) / (sg * (1 / m + 1 / n) ** .5); k = 1.96 * (1 / m + 1 / n) ** .5 * sg / (sg / n ** .5)
    co = math.fsum(c * betw((x - z) * n ** .5 / sg - k, (x - z) * n ** .5 / sg + k) for z, c in bg) / N
    far = min(abs(x - z) for z, _ in bg) > 4 * (h + v / m) ** .5 or min(abs(y - z) for z, _ in bg) > 4 * (h + v / n) ** .5
    global fx_, fy_; fx_, fy_ = [min(abs(q - z) for z, _ in bg) > 4 * (h + v / c) ** .5 for q, c in ((x, m), (y, n))]
    return L1, L2, Z, co, far, s
WORD = [(1, 'weak support'), (2, 'moderate support'), (3, 'moderately strong'), (4, 'strong support'), (6, 'very strong'), (1e9, 'extremely strong')]
def lrok(T, lab, l10, sgn=1):
    a, v = lg(T, lab)
    if l10 >= 1000 or l10 < -999: return a in (('>', 'over') if l10 > 0 else ('<',))
    return v is not None and not a and abs(v - l10) < 2.5e-4      # half a unit of the fourth digit
def judgeR(name, r, bg, x, m, y, n, sg, la, extra=()):
    if bad(r): return C.ok(name, False, bad(r))
    l1, l2, z, co, far, s = ri(bg, x, m, y, n, sg, la); T = last(r); g = r.G['GL_VALS']; q = []
    if not lrok(T, 'LR ', l1): q.append(('LR', l1))
    if not lrok(T, 'instead:', l2): q.append(('one curve', l2))
    if ('Z ' if 1 else '') and not any(t.startswith('Z ') and t.endswith(': similar' if abs(z) < 1.96 else ': not similar') for t in T): q.append(('Z', z))
    if abs(g[1] - z) > 1e-6 * max(1, abs(z)): q.append(('Z', z, g[1]))
    i = T.index('coincidence prob.:'); c = T[i + 1]
    if co < 1e-99: ok = c.startswith('< 1E')
    elif co >= .9995: ok = c == '> 0.999'
    else: ok = close(num(c), co, 3) or abs(num(c) - co) < 1e-11 * 1
    if not ok: q.append(('coincidence', co, c))
    if far: w = ['not reliable: no', 'window is near', 'No window lies within 4 bump widths of %s: do not use this LR.' % ('them' if fx_ and fy_ else '\ue000' if fx_ else '\u0233')]
    else:
        w = [next(b for a, b in WORD if abs(l1) <= a)]; hp, hd = ('Hp', 'Hd') if l1 > 0 else ('Hd', 'Hp'); se = [t for t in T if t.startswith('The data are')]
        if not (se and se[0].endswith('times as likely if %s is true as if %s is.' % (hp, hd)) and lrok(se, 'The data are', abs(l1))): q.append(('sentence', se))
        if any('do not use' in t for t in T): q.append('far')
    q += [t for t in list(w) + list(extra) if t not in T]; C.ok('%s: LR %s, Z %.3g, coincidence %.3g%s' % (name, '%.4g' % 10 ** l1 if abs(l1) < 300 else '1E%d' % l1, z, co, ', no window near' if far else ''), not q, (q, T[-20:]))
RI = [K(30), P(2)]; EX = lambda k: [K(30), P(5), P(k)]
judgeR('Common glass', run(EX(2)), LE, 1.518, 10, 1.51801, 5, .00004, .05); judgeR('Rare glass', run(EX(3)), LE, 1.52, 10, 1.52001, 5, .00004, .05); judgeR('Further apart', run(EX(4)), LE, 1.516, 10, 1.5161, 5, .00004, .05)
JX = [1.5195, 1.51952, 1.51953, 1.51956, 1.51957, 1.51959, 1.5196, 1.5196, 1.51962, 1.51964]; JY = [1.5194, 1.51946, 1.51947, 1.51948, 1.5195, 1.51952, 1.51952, 1.51953, 1.51956, 1.51957, 1.51957]
def pool(a, b): ma, mb = math.fsum(a) / len(a), math.fsum(b) / len(b); return ma, len(a), mb, len(b), ((math.fsum((t - ma) ** 2 for t in a) + math.fsum((t - mb) ** 2 for t in b)) / (len(a) + len(b) - 2)) ** .5
judgeR('Johnston', run(EX(5)), LE, *pool(JX, JY), .05); LU = [(2, 1), (4, 1), (5, 1)]; ls = (sum((z - 11 / 3) ** 2 for z in (2, 4, 5)) / 2) ** .5; judgeR("Lucy's three values", run(EX(6)), LU, 3, 3, 3.1, 3, .1, round(.5 / ls, 4))
C.ok('the books: 54.35 at 1.518 (Table 10.6), 2,297 at 1.520, 6.28E−7 at 1.515', abs(10 ** ri(LE, 1.518, 10, 1.51801, 5, .00004, .05)[0] - 54.35) < .005 and abs(10 ** ri(LE, 1.52, 10, 1.52001, 5, .00004, .05)[0] - 2297) < .5 and abs(ri(LE, 1.515, 10, 1.515, 5, .00004, .05)[3] - 6.28e-7) < 1e-9)
def typed(x, m, y, n, sg, la=None): return RI + [D(1), F(x, m, sg), D(2), F(y, n)] + ([D(3), F(la)] if la else [])
for x, m, y, n, sg, la in ((1.54, 10, 1.5401, 5, .00004, .05), (1000, 10, 1000.1, 5, .00004, .05), (1.5175, 1, 1.5175, 1, .00004, .05), (1.5343, 3, 1.5343, 3, .0001, .05), (1.5317, 10, 1.5317, 5, .00004, .05), (1.5181, 10, 1.5185, 5, .0001, .3), (1.5181, 4, 1.52, 9, .001, 1), (1.518, 10000, 1.518, 10000, 1e-7, .001),
                           (1.518, 10, 1.51801, 5, .00004, 10), (1.51, 2, 1.512, 2, .0005, 2), (1.5181, 10, 1.6, 5, .00004, .05), (-10000, 5, 10000, 5, 1000, .05), (0, 5, 0, 5, 1, .05), (1.5203, 10, 1.52031, 5, .00004, .05)): judgeR('typed %s, %d; %s, %d; σ %s, λ %s' % (x, m, y, n, sg, la), run(typed(x, m, y, n, sg, la)), LE, x, m, y, n, sg, la)
r = run(typed(1.54, 10, 1.5401, 5, .00004) + [D(5), K(1)]); C.ok('no window near: every number says it too, and Home', has(r, 'not reliable, no window is near') and '(not reliable)' in r.ret and not has(r, 'extremely strong'), r.ret)
lam = [.01, .015, .02, .025, .03, .04, .05, .06, .08, .1, .12, .15, .2, .25, .3, .4, .5, .6, .8, 1, 1.2, 1.5, 2]
for k in (1, 5, 16): judgeR('Up %d times: λ = %s' % (k, lam[6 + k]), run(EX(3) + [K(2)] * k, tmax=90), LE, 1.52, 10, 1.52001, 5, .00004, lam[6 + k])
judgeR('Down six times: λ = 0.01', run(EX(2) + [K(12)] * 6, tmax=90), LE, 1.518, 10, 1.51801, 5, .00004, .01); r = run(EX(2) + [K(12)] * 7, tmax=90); C.ok('the end of the slider, said', any('That is the end of the slider.' in t for t in last(r)))
r = run(RI + [K(8), K(8), K(7)]); y = r.G['GLYB']; judgeR('Right, Right, Left', r, LE, 1.518, 10, y, 5, .00004, .05); r = run(RI + [TAP(60, 80)]); judgeR('a tap on the chart', r, LE, 1.518, 10, r.G['GLYB'], 5, .00004, .05); C.ok('  the red line went there', r.G['GLYB'] != 1.51801)
r = run(RI + [D(5), K(1)]); T = [t for i in pages(r) for t in txt(r, i)]; l1, l2, z, co, far, s = ri(LE, 1.518, 10, 1.51801, 5, .00004, .05); C.ok('every number of the LR', any(t.startswith('LR = f ×') and t.endswith('= 54.35') for t in T) and any('LR = 1.735: moderate support for Hp' in t for t in T) and abs(l1 - 1.735) < .0005 and any('With one normal curve for the windows: LR = 73.31' in t for t in T) and any('Lambert and Evett (1984), 2,269 fragments,' in t for t in T), T[-16:])
# the lists
MYB = [10.1, 10.4, 10.4, 11.2, 12.0, 12.0, 12.0, 13.7]; import collections; MB = sorted(collections.Counter(MYB).items())
def lists(ev, H, **k): DR.clear(); return L.run([K(1)] + RI + ev, H=H, tmax=60)
r = lists([D(4), P(2), F(1), D(1), F(12, 3, .2), D(2), F(12.1, 3), D(3), F(.2), E_], {'D1': MYB}); judgeR('my own windows in D1', r, MB, 12, 3, 12.1, 3, .2, .2); C.ok('  called windows, not fragments', 'windows (bars) and the sum of bumps' in last(r))
r = lists([D(4), P(4), F(1, 2), E_], {'D1': JX, 'D2': JY}); judgeR('the measurements in D1 and D2', r, LE, *pool(JX, JY), .05)
for nm, pick, f, H, w in (('no list', 2, (3,), {}, 'at least 2 values'), ('D10', 2, (10,), {'D1': MYB}, 'from 0 to 9'), ('all the same', 2, (1,), {'D1': [5.] * 4}, 'all the same'), ('301 values', 2, (1,), {'D1': [i / 10 for i in range(301)]}, 'at most 300'), ('a value of 10,001', 2, (1,), {'D1': [1, 10001]}, '−10,000 to 10,000'),
                          ('values too close', 2, (1,), {'D1': [9999.99999, 9999.99999, 9999.99999001, 9999.99999]}, 'or more'), ('two lists, one empty', 4, (1, 2), {'D1': JX}, 'at least 1 measurement'), ('two lists that never vary', 4, (1, 2), {'D1': [1.5, 1.5], 'D2': [1.5, 1.5]}, 'must be 1.00E'), ('D1.5', 4, (1.5, 2), {'D1': JX}, 'from 0 to 9')):
    r = lists([D(4), P(pick), F(*f), E_], H); C.ok('%s: refused in words, nothing changed' % nm, not r.err and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and 'othing was changed' in r.msgs[0] and 'LR = 54.35' in last(r), (r.err, r.msgs))
st = lambda r: tuple(r.G[k] for k in ('GLXB', 'GLM', 'GLYB', 'GLN', 'GLSG', 'GLLAM', 'GLKK', 'GLOR', 'GLOS', 'GLOP')); G1 = [K(1)] + RI
refusals(L, 'the window', G1 + [D(1)], [1.518, 10, .00004], {0: ((-10001, 10001, 1e99), ('−10,000 to 10,000',)), 1: ((0, 10001, 2.5, -1), ('1 to 10,000',)), 2: ((0, 1e-8, 1001, -1), ('1E−7',))}, None, st, [E_]); refusals(L, 'the glass found', G1 + [D(2)], [1.518, 5], {0: ((-10001, 1e9), ('−10,000 to 10,000',)), 1: ((0, 1.5, 10001), ('1 to 10,000',))}, None, st, [E_])
refusals(L, 'the width', G1 + [D(3)], [.05], {0: ((0, .0009, 10.1, -1), ('0.001 to 10',))}, None, st, [E_]); refusals(L, 'k', [K(1), D(1)], [4], {0: ((0, .49, 10.1, -4), ('0.5 to 10',))}, None, st, [E_])
r = run(RI + [D(2), F(10000, 5)]); C.ok('found 10,000 with an SD of 0.00004: the refusal says that 4,000 is the most', len(r.msgs) == 1 and 'a mean of at most 4,000.' in r.msgs[0] and r.G['GLYB'] == 1.51801, r.msgs); r = run(RI + [D(2), F(4000, 5)]); C.ok('  and 4,000 is taken', not r.msgs and r.G['GLYB'] == 4000, r.msgs)
r = run(RI + [D(1), F(10000, 10, .00004)]); C.ok('window 10,000 with that SD: the refusal says that it needs 0.0001', len(r.msgs) == 1 and 'an SD of 0.0001 or more.' in r.msgs[0], r.msgs); r = run(RI + [D(1), F(10000, 10, .0001)]); C.ok('  and 0.0001 is taken', not r.msgs and r.G['GLXB'] == 10000, r.msgs)
# ---- how often the rule errs ------------------------------------------------------------------------------------------
def errs(dp, r, sg, k, mn):
    "Simpson over u = s / sg, the SD of r measurements in units of the true one; u = t^2 smooths the start"
    n = 3000; nu = r - 1; T = sg * (2 / r) ** .5; dl = math.log1p(dp / 100); top = (9 if nu < 3 else 5) ** .5; h = top / n; lc = math.log(2) + nu / 2 * math.log(nu / 2) - math.lgamma(nu / 2); a = 0
    kn = [0, (.03 / sg) ** .5, top] if mn and .03 / sg < 81 and (.03 / sg) ** .5 < top else [0, top]
    for lo, hi in zip(kn, kn[1:]):
        h = (hi - lo) / n
        for i in range(n + 1):
            t = lo + i * h; u = t * t
            if u <= 0: continue
            m = max(sg * u, .03) if mn else sg * u; f = math.exp(lc + (nu - 1) * math.log(u) - nu * u * u / 2) * 2 * t * betw((-k * m - dl) / T, (k * m - dl) / T); a += f * h / 3 * (1 if i in (0, n) else 4 if i % 2 else 2)
    return a
def pc(v): return '> 99.9%' if v >= .9995 else '< 0.1%' if v < .0005 else fx(100 * v, 1) + '%'
def near(t, v): return t == pc(v) or t in (pc(v - 6e-6), pc(v + 6e-6))
def lastO(r): return next(T for T in (txt(r, i) for i in reversed(pages(r))) if 'How often does the rule call two windows the same?' in T)
def judgeO(name, r, d, m, sg, p, k, mn):
    if bad(r): return C.ok(name, False, bad(r))
    v = errs(d, m, sg, k, mn); T = lastO(r); a = [t.split(': ')[1] for t in T if t.startswith('1 element: ')]; b = [t.split(': ')[1] for t in T if t.startswith('%d elements: ' % p)]; s = [t for t in T if t.startswith('Of pairs')]
    C.ok('%s: %s for one, %s for %d' % (name, pc(v), pc(v ** p), p), a and near(a[0], v) and (p == 1 or b and any(b[0] == pc((v + e) ** p) for e in (-6e-6, 0, 6e-6))) and s and s[0].endswith(' calls %s the same.' % (b or a)[0]) and (d == 0 or 'differ by %s%%' % ('%g' % d) in s[0]), (a, b, s, pc(v), pc(v ** p)))
judgeO('Errors', run([D(4)]), 10, 3, .04, 10, 4, 1)
for m, sp, p in ((2, 4, 10), (30, 4, 10), (3, .5, 1), (3, 30, 20), (5, 3, 3), (2, .5, 20), (30, 30, 1)):
    r = run([D(4), D(1), F(m, sp, p)]); judgeO('%d measurements, spread %s%%, %d elements' % (m, sp, p), r, r.G['GLOD'], m, sp / 100, p, 4, 1)
for w, ev, k, mn in (('E2926', [D(2), P(2)], 3, 0), ('own k = 2', [D(1), F(2), D(4)], 2, 1)): r = run((ev if w != 'E2926' else [D(4)] + ev) if w == 'E2926' else ev); judgeO(w, r, 10, 3, .04, 10, k, mn)
judgeO('Right ten times', run([D(4)] + [K(8)] * 10), 15, 3, .04, 10, 4, 1); r = run([D(4), K(12), K(12), K(7)]); judgeO('down to 0%', r, 0, 3, .04, 10, 4, 1); C.ok('  the end of the chart, said', any('0% is no difference' in t for t in lastO(r))); r = run([D(4)] + [K(2)] * 9); C.ok('  and the other end', 'The chart ends here.' in lastO(r))
o = nums(run([D(4), D(5), K(1)]), 'Every number: how often it errs'); rows = {v[0]: v[1:] for v in o.values() if v[0].endswith('%')}; C.ok('every number: six differences', len(rows) == 6 and all(near(rows['%d%%' % d][0], errs(d, 3, .04, 4, 1)) and rows['%d%%' % d][1] in [pc((errs(d, 3, .04, 4, 1) + e) ** 10) for e in (-6e-6, 0, 6e-6)] for d in (0, 5, 10, 15, 20, 30)), rows)
refusals(L, 'errors', [K(1), D(4), D(1)], [3, 4, 10], {0: ((1, 31, 2.5), ('2 to 30',)), 1: ((.4, 31, -4, 0), ('0.5% to 30%',)), 2: ((0, 21, 1.5), ('1 to 20',))}, None, st, [E_, E_])
# ---- pages, keys, kept pictures, help ---------------------------------------------------------------------------------
r = run(RI + [K(30), P(3), K(30), P(2), K(30), P(3), E_]); C.ok('each chart is worked out once while nothing changes', not bad(r) and DR['glBuildR'] == 1 and DR['glBuildO'] == 1 and DR['glOCurve'] == 1 and DR['glBusy'] == 2, (bad(r), DR)); C.ok('  and comes back whole', [t for t in txt(r, pages(r)[-2])] and has(r, 'LR = 54.35'))
r = run([D(4), D(5), K(1), D(3), K(8), D(4)]); judgeO('a new k while the page of errors was kept', r, 10, 3, .04, 10, 4.1, 1)
for nm, ev, d, n in (('match interval', [K(33), K(1), TAP(230, 100), TAP(5, 205)], 'glDrawE', 1), ('refractive index', RI + [K(33), K(50), TAP(250, 160)], 'glDrawR', 1), ('errors', [D(4), K(33), TAP(250, 170)], 'glDrawO', 1)): r = run(ev + ([E_] if nm == 'errors' else [])); C.ok('%s: keys and taps without a job draw nothing' % nm, not bad(r) and DR[d] == n, (bad(r), DR))
for nm, ev, pg, end in (('match interval', [K(30), P(6)], 1, [E_]), ('refractive index', RI + [K(30), P(6)], 6, [E_]), ('errors, the Help key', [D(4), D(4)], 5, [E_, E_])):
    r = run(ev + [K(1)] * (11 - pg), end=end); q = [m[1] for i in pages(r) for t in txt(r, i) for m in [re.match(r'GlassLab help (\d+)/10', t)] if m]; q = [x for i, x in enumerate(q) if i == 0 or q[i - 1] != x]; C.ok('help from the %s opens at page %d and runs to 10' % (nm, pg), not bad(r) and q == [str(i) for i in range(pg, 11)], (bad(r), q))
r = run([K(30), P(6), K(1), K(4), K(30), P(4), K(1), K(1), TAP(230, 34), F(5), K(30), P(7)], end=[]); C.ok('Esc leaves the help; Show every number; a tap on k = opens its form; Quit', not bad(r) and r.ended and r.G['GLKK'] == 5, bad(r))
r = run(RI + [TAP(230, 30), F(1.519, 10, .00004), TAP(230, 42), F(1.519, 5), TAP(230, 66), F(1.519, 9, .00004)]); C.ok('taps on the panel open the forms', not bad(r) and st(r)[:5] == (1.519, 9, 1.519, 5, .00004), (bad(r), st(r)))
r = L.run([K(1), E_]); C.ok('the opening page: what to do, the limit, the version', has(r, 'How closely do measurements of two glass samples', 'Teaching aid only. Not validated for clinical, forensic, or legal use.', 'beta ver10')); C.ok('Home gets the summary', r.ret == 'GlassLab: 3 of 10 elements outside at k = 4; LR = 54.35; see GL_VALS' and abs(r.H.get('GL_VALS', r.G['GL_VALS'])[5] - errs(10, 3, .04, 4, 1) ** 10) < 6e-5, (r.ret, r.G['GL_VALS']))
# ---- what the Virtual Calculator showed (22 Dec 2026; beta ver05) --------------------------------------------------------
def heights(r, la):
    g = r.G; N = g['GLCY']; h = la * g['GLZS']; q = g['GLBW'] / (h * (2 * math.pi) ** .5); x0, x1 = g['GLX0'], g['GLX1']; f = lambda x: q * math.fsum(c * math.exp(-((x - z) / h) ** 2 / 2) for z, c in LE)
    top = max((f(z + j * h / 4), z + j * h / 4) for z, _ in LE for j in range(-12, 13) if x0 <= z + j * h / 4 <= x1); k = max(range(len(N)), key=lambda i: N[i]); return N[k], x0 + k * (x1 - x0) / (len(N) - 1), top, (x1 - x0) / (len(N) - 1)
for la in (.001, .005, .01, .02, .03, .05, .2, 1):
    r = run(RI + [D(3), F(la)]); a, x, (b, z), d = heights(r, la); C.ok('bumps %s wide: the highest spike drawn is the true one, %.4g at %.5f' % (la, b, z), not bad(r) and abs(a / b - 1) < .03 and abs(x - z) <= 1.01 * d if la < .2 else not bad(r) and abs(a / b - 1) < .03, (a, x, b, z, d))
def columns(r, la, K_=40):
    "how far the low and the high end of each pixel column are from the curve itself, worked out at 41 or 401 points of every column, in pixels"
    g = r.G; hi, lo = g['GLCY'], g['GLCL']; h = la * g['GLZS']; q = g['GLBW'] / (h * (2 * math.pi) ** .5); x0, x1 = g['GLX0'], g['GLX1']; W = len(hi) - 1; px = 106 / g['GLYM']; worst = 0; deep = 0
    for i in range(W + 1):
        v = [q * math.fsum(c * math.exp(-((x - z) / h) ** 2 / 2) for z, c in LE if abs(x - z) < 8 * h) for x in (x0 + max(0, min(W, i - .5 + k / K_)) / W * (x1 - x0) for k in range(K_ + 1))]; worst = max(worst, abs(max(v) - hi[i]) * px, abs(min(v) - lo[i]) * px); deep += (max(v) - min(v)) * px > 10
    return worst, deep, W
for la in (.001, .01, .015, .02, .025, .03, .05, .1):
    r = run(RI + [D(3), F(la)]); w, deep, W = columns(r, la, 400 if la == .001 else 40); C.ok('bumps %s wide: each of the %d pixel columns goes from the lowest to the highest point of the curve in it, within %.2f pixels; %d columns hold a deep valley (beta ver06)' % (la, W + 1, w, deep), not bad(r) and W == 188 and w < 1 and (deep > 30 if la == .01 else 1), (w, deep, W, bad(r)))
r = run(RI + [D(2), F(1.53, 5), D(3), F(None)]); T0 = DR.get('glBuildR'); C.ok('Width and OK without a change: the chart is drawn again with its axis', not bad(r) and T0 == 3, (bad(r), DR))
for nm, ev, w in (('x-bar', [D(1), F(1.6, 10, .00004), D(2), F(1.518, 5)], '\ue000'), ('y-bar', [D(2), F(1.6, 5)], '\u0233'), ('both', [D(1), F(1.6, 10, .00004), D(2), F(1.6, 5)], 'them')): r = run(RI + ev); C.ok('far from every window: the page names ' + nm, 'No window lies within 4 bump widths of %s: do not use this LR.' % w in last(r), [t for t in last(r) if 'bump widths' in t])
r = run(RI + [D(2), F(1.6, 5), D(5), K(1), K(1)]); C.ok('"< 1E-999" has one sign: %s' % r.ret, not bad(r) and '; LR < 1E\u2212999 (not reliable)' in r.ret and not has(r, 'LR = <') and not any('= <' in t for i in pages(r) for t in txt(r, i)), (bad(r), r.ret))
MB = [[2.34567e7 * (j + 1) + 1.2e5 * i + 3e3 * j for j in range(4)] for i in range(4)]; r = mat([F(2, 0), D(5), K(1), K(1), E_], MB); every('concentrations of 20 to 90 million: every number, with a power of ten', r, MB[:3], MB[3], E4, 4, 1)
for nm, f in (('0.0005 to 0.009', 1e-4), ('1E10 to 9E10', 2e9), ('1E-9', 1e-10)): MS = [[f * (5.2347 * (j * 5 + 1) + .11 * i + .0123 * i * j) for j in range(4)] for i in range(4)]; r = mat([F(2, 0), D(5), K(1), K(1), E_], MS); every('concentrations of %s: every number, 8 characters at most (beta ver06)' % nm, r, MS[:3], MS[3], E4, 4, 1)
layout(L); C.end()
