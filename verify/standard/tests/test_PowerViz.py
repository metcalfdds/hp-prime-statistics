"""test_PowerViz.py -- the four-point standard (verify/standard/README.md) for PowerViz. Reference: power from the normal curve by erfc, n80 by trying n = 2, 3, ..., the t-tests and Levene's F worked out apart from the program."""
from kit_number import *
P = lambda n: ('pick', n); L = Lab('programs/PowerViz_beta_ver06.txt', 'POWERVIZ', quiet=('pv_LvSim',)); GO = [K(1)]; END = [K(4)]; W1 = K(1)
run = lambda ev, **k: L.run(GO + ev, tmax=k.pop('tmax', 40), **k)
num = lambda s: float(s.replace(',', '').replace('\u2212', '-'))
Phi = lambda z: math.erfc(-z / 2 ** .5) / 2
def inv(p):
    a, b = -40., 40.
    for _ in range(200): m = (a + b) / 2; a, b = (m, b) if Phi(m) < p else (a, m)
    return a
def ses(t, n, q):
    if t in (1, 2, 5):
        s, s2, k = q[2], q[3], q[4]; v = s * s / n if t == 1 else 2 * s * s / n if t == 2 else s * s / n + s2 * s2 / max(2, math.floor(n * k + .5)); return q[1] - q[0], v ** .5, v ** .5
    p, r = q[:2]; b = (p + r) / 2
    return (r - p, (p * (1 - p) / n) ** .5, (r * (1 - r) / n) ** .5) if t == 3 else (r - p, (2 * b * (1 - b) / n) ** .5, ((p * (1 - p) + r * (1 - r)) / n) ** .5)
def power(t, n, q, al, tl):
    d, s0, s1 = ses(t, n, q); z = -inv(al / tl); up = Phi((d - z * s0) / s1); lo = Phi((-d - z * s0) / s1); return up + lo if tl == 2 else up if d >= 0 else lo
def n80(t, q, al, tl): return next((n for n in range(2, 5001) if power(t, n, q, al, tl) >= .8), None) if ses(t, 9, q)[0] else 0
PICK = {1: 1, 2: 2, 5: 3, 3: 4, 4: 5}
def form(t, q, n, al): return F(q[0], q[1], q[2], n, al) if t in (1, 2) else F(q[0], q[1], n, al) if t in (3, 4) else F(q[0], q[1], q[2], q[3], n, q[5], al)
def judge(name, r, t, q, n, al, tl):
    if r.err or r.left: return C.ok(name, False, (r.err, r.left, r.msgs))
    T = last(r); p = power(t, n, q, al, tl); e = []; k = n80(t, q, al, tl); d, s0, s1 = ses(t, n, q)
    if abs(r.G['EP_PWR'] - p) > 1e-9 or r.G['EP_NPG'] != n or abs(r.G['EP_DELTA'] - d) > 1e-9 * max(1, abs(q[0])): e.append(('Home', r.G['EP_PWR'], p))
    i = T.index('POWER'); s = T[i + 1]
    if not (s == '< 0.001' if p < .001 else s == '> 0.999' if p > .999 else abs(num(s) - p) < .000501): e.append(('power', s, p))
    s = next((x for x in T if x.startswith('n₈₀')), ''); small = t in (3, 4) and k and min(k * x for x in (q[0], 1 - q[0], q[1], 1 - q[1])) < 5 - 1e-6
    want = 'no effect' if k == 0 else '> 5,000' if k is None else '= {:,}'.format(k)
    if want not in s or ('rough' in s) != bool(small): e.append(('n80', s, k, small))
    s = next((x for x in T if ' of 100 ' in x), ''); m = re.search(r'about ([\d.]+) of 100', s); rough = t in (3, 4) and min(n * x for x in (q[0], 1 - q[0], q[1], 1 - q[1])) < 5 - 1e-6
    if d == 0: good = s.startswith('No effect: about ') and abs(float(m[1]) - 100 * al) < .051
    else: good = s.startswith('If H₁ is true, ') and ('fewer than 1' in s if p < .005 else 'more than 99' in s if p >= .995 else m and abs(float(m[1]) - 100 * p) <= .5001)
    if not good or ('rough' in s) != rough: e.append(('sentence', s, p, rough))
    s = next((x for x in T if x.startswith('SE₀')), ''); v = num(s.split('= ')[-1])
    if abs(v - s0) > .006 * s0 + 1e-9: e.append(('SE', s, s0))
    s = next((x for x in T if re.match(r'(t\([\d.,]+\)|z) = ', x)), '')
    if abs(num(s.split('= ')[1]) - d / s0) > .00501 + 1e-6 * abs(d / s0): e.append(('t', s, d / s0))
    if t in (3, 4) and not all(('%.*f' % (max(2, len(('%.4f' % x).rstrip('0').split('.')[1])), x)) in T for x in q[:2]): e.append(('p as typed', T))
    return C.ok(name, not e, e[:3])
rng = random.Random(4)
def session(t, q, n, al, tl=1, extra=()): return run([P(PICK[t]), form(t, q, n, al)] + ([S(2)] if tl == 2 else []) + list(extra) + END)
CASES = [(1, (100, 105, 15, 0, 1), 30, .05), (2, (100, 105, 15, 0, 1), 30, .05), (3, (.5, .6), 100, .05), (4, (.5, .6), 100, .05), (5, (100, 105, 10, 20, .5, 20), 40, .05), (3, (.125, .13), 30, .05), (3, (.5, .98), 4, .05), (3, (.1, .4), 10, .05), (4, (.02, .98), 2, .001), (3, (.505, .5), 5000, .2), (1, (0, 0, 1, 0, 1), 2, .01), (4, (.3, .3), 50, .125), (1, (-10000, 10000, 1000, 0, 1), 2, .001), (1, (5, 4.99, 1000, 0, 1), 5000, .001), (2, (.001, .002, .001, 0, 1), 9, .2), (5, (0, 1, .5, 50, 10, 500), 50, .05), (5, (0, 3, 1, 1, .1, 20), 200, .02)]
for i in range(12):
    t = rng.choice((1, 2, 3, 4)); m = round(rng.uniform(-50, 50), 1); CASES.append((t, (m, round(m + rng.uniform(-8, 8), 1), round(rng.uniform(1, 20), 1), 0, 1) if t < 3 else (round(rng.uniform(.02, .98), rng.choice((2, 3))), round(rng.uniform(.02, .98), 2)), rng.choice((2, 7, 33, 100, 480)), rng.choice((.001, .01, .05, .1, .2))))
for t, q, n, al in CASES:
    for tl in (1, 2): judge('test %d, %s, n %d, α %s, %d-sided' % (t, q, n, al, tl), session(t, q, n, al, tl), t, q, n, al, tl)
# unusual numbers: refused or set, always with words
for t, f, v, w in ((1, 0, 10001, 'A mean must be from'), (1, 1, -1e99, 'A mean must be from'), (1, 2, 1001, 'σ can be at most 1,000'), (1, 2, 0, 'σ must be positive'), (1, 2, -2, 'σ must be positive'), (1, 2, 1e-9, 'σ is too small'), (1, 3, 1, 'n must be a whole number'), (1, 3, 2.5, 'n must be a whole number'), (1, 3, 1e12, 'n must be a whole number'), (1, 4, 0, 'α must be from 0.001 to 0.2'), (1, 4, .5, 'α must be'), (3, 0, 0, 'A proportion must be 0.02 to 0.98'), (3, 1, 1, 'A proportion must be'), (4, 1, .99, 'A proportion must be'), (4, 0, -3, 'A proportion must be'), (5, 3, 5000, 'σ can be at most'), (5, 3, .01, 'σ₂ must be from 0.01 to 100 times'), (5, 5, 1e6, '')):
    b = {1: [100, 105, 15, 30, .05], 3: [.5, .6, 100, .05], 4: [.5, .6, 100, .05], 5: [100, 105, 10, 20, 40, 20, .05]}[t]; b[f] = v; r = run([P(PICK[t]), F(*b)] + END); C.ok('test %d, field %d = %s: words say why' % (t, f + 1, v), not r.err and not r.left and len(r.msgs) >= 3 and w in r.msgs[0], (r.err, r.msgs))
r = run([P(1), F([1, 2])] + END); C.ok('a list is not taken', not r.err and r.msgs[:1] == ['(field refused a list)'], r.msgs)
# keys, taps and drags on the plot
q = (100, 105, 15, 0, 1); STEP = lambda n, u: n
r = session(1, q, 30, .05, 1, [K(2)] * 5); judge('up five times: n 55', r, 1, q, 55, .05, 1)
r = session(1, q, 30, .05, 1, [K(12)] * 5); judge('down five times: n 17', r, 1, q, 17, .05, 1)
r = session(1, q, 30, .05, 1, [K(8), K(8), K(7)]); judge('the effect one step up', r, 1, (100, 106, 15, 0, 1), 30, .05, 1)
r = session(1, q, 30, .05, 1, [K(50), K(50), K(45), S(3)]); judge('α by +, + and -, then the soft key', r, 1, q, 30, .05, 1)
r = session(1, q, 30, .05, 1, [K(50)] * 5); judge('α stops at 0.2', r, 1, q, 30, .2, 1)
r = session(4, (.5, .6), 100, .05, 1, [S(5), K(1), K(30), P(5), K(1)]); C.ok('effect page of two proportions says p₁, not p₀', not r.err and not r.left and any(', p₁ = 0.50' in x for x in page(r, 'Power vs effect size')), page(r, 'Power vs effect size'))
r = session(3, (.125, .5), 100, .05, 1, [K(30), P(5), K(1)]); C.ok('effect page of one proportion: p₀ as typed', any(', p₀ = 0.125' in x for x in page(r, 'Power vs effect size')))
# a finger: H1, the critical line, n; the picture after the lift is the whole one
path = []; on = [0]; m0 = L.p.mouse
def mouse():
    if on[0] and path: x, y = path.pop(0); return [[x, y, x, y, 0], []]
    m = m0(); on[0] = 1 if m[0] else 0; return m
g0 = L.p.getkey; L.p.mouse = mouse; L.p.getkey = lambda: -1 if on[0] else g0()
def drag(t, q, n, al, x, y, to, name, **want):
    path[:] = [(x + (to[0] - x) * i / 6, y + (to[1] - y) * i / 6) for i in range(1, 7)]; r = session(t, q, n, al, 1, [('tap', x, y), K(1)]); on[0] = 0; G = r.G
    q2 = (q[0], q[0] + G['EP_DELTA']) + tuple(q[2:]); C.ok(name + ': the drag did what it should', not r.err and not path and all(abs(G[k] - v) < 1e-6 if not callable(v) else v(G[k]) for k, v in want.items()) and L.p.G['DK0'] == L.p.G['DK1'] == 1, (r.err, G['EP_DELTA'], G['EP_ALPHA'], G['EP_NPG'])); judge(name, r, t, q2, G['EP_NPG'], G['EP_ALPHA'], 1)
q = (100, 105, 15, 0, 1)
drag(1, q, 30, .05, 181, 110, (215, 112), 'H₁ to the right', EP_DELTA=lambda d: d > 7 and d == round(d), EP_ALPHA=.05, EP_NPG=30)
drag(1, q, 30, .05, 171, 110, (100, 112), 'the critical line far to the left: α stops at 0.2', EP_ALPHA=.2, EP_DELTA=5)
drag(1, q, 30, .05, 171, 110, (260, 112), 'the critical line far to the right: α stops at 0.001', EP_ALPHA=.001)
drag(1, q, 30, .05, 181, 120, (181, 58), 'up: a larger n', EP_NPG=55, EP_DELTA=5)
drag(3, (.5, .6), 100, .05, 200, 60, (200, 130), 'one proportion, down: a smaller n', EP_NPG=lambda n: n < 100)
C.ok('one group: the hint does not say "per group"', not any('per group' in x for i in pages(r) for x in txt(r, i)))
drag(5, (100, 105, 10, 20, .5, 20), 40, .05, 60, 110, (100, 111), 'nearer H₀: nothing moves', EP_DELTA=5, EP_NPG=40, EP_ALPHA=.05)
# Levene and data pages against numbers worked out here
def welch(x, y):
    v = lambda z: ST_var(z) / len(z); m = lambda z: sum(z) / len(z); s = v(x) + v(y); return (m(y) - m(x)) / s ** .5, s * s / (v(x) ** 2 / (len(x) - 1) + v(y) ** 2 / (len(y) - 1))
def ST_var(z): m = sum(z) / len(z); return sum((a - m) ** 2 for a in z) / (len(z) - 1)
def lev(x, y):
    dx = [abs(a - sum(x) / len(x)) for a in x]; dy = [abs(a - sum(y) / len(y)) for a in y]; al = dx + dy; g = sum(al) / len(al); b = sum(len(d) * (sum(d) / len(d) - g) ** 2 for d in (dx, dy)); w = sum((a - sum(d) / len(d)) ** 2 for d in (dx, dy) for a in d); return b / (w / (len(al) - 2))
X = [0, 1, 7, 2, 3, 1, 2, 1, 3, 0, 1, 4]; Y = [11, 9, 15, 22, 15, 16, 13, 10, 26, 26, 24, 13]
r = run([P(1), F(), K(30), P(8), P(2), K(1), K(1)] + END); t = page(r, 'Two samples: Spray'); w = welch(X, Y); s = ' | '.join(t).replace('\u2212', '-'); C.ok('insect sprays: Levene F, Welch t and df', not r.err and not r.left and 'F = %.2f' % lev(X, Y) in s and 't(%.1f) = %.2f' % (w[1], w[0]) in s, (s, lev(X, Y), w))
C.ok('the p-value is explained as what it is', has(r, 'p says how rarely a gap this big would turn up if the', 'population means were equal; d says how big the gap is.') and not has(r, 'likely to be real'))
r = run([P(3), F(), K(30), P(7), K(1), K(1), K(1)] + END, tmax=60); t = page(r, 'larger σ / smaller σ'); C.ok('Levene page: 100 pairs, with its margin', not r.err and not r.left and any(re.fullmatch(r'Levene \(simulated, 100 pairs\): 0\.\d\d ± 0\.\d\d', x) for x in t), t)
r = run([P(3), F(100, 105, 1, 60, 40, 40, .05), K(30), P(7), K(1), K(1), K(1)] + END, tmax=60); t = page(r, 'larger σ / smaller σ'); C.ok('all pairs reject: "above 0.97", never 1.00 ± 0.00', not r.err and any('all 100 simulated pairs): above 0.97' in x for x in t) and has(r, 'test flags it in nearly every such study') and not has(r, 'In the other 0'), t)
r = run([P(3), F(100, 105, 10, 20, 200, 200, .05), K(30), P(7), K(1), K(1), K(1)] + END, tmax=60); C.ok('large samples: the formula, no simulation', not r.err and not r.left and has(r, 'Levene (large-sample formula)'))
# the opening page, help, Quit
# round 126: the formula page, with the text that the calculator's CAS gave on the Virtual Calculator (the runner has no CAS)
sv = {n: L.p.ns[n] for n in ('f_PV_DISP', 'f_PV_CAS', 'f_PV_CASUSE')}; wide = '37×(7×√1334479/1739×zα+7×√1334479/1739×zβ)^2/22'
L.p.ns.update(f_PV_CAS=lambda *a: 'x', f_PV_CASUSE=lambda *a: 1, f_PV_DISP=lambda *a: wide)
for tl in (1, 2):
    r = run([P(3), F(100.5, 105.2, 10.5, 20.3, 37, 22, .05), K(30)] + [P(2), K(30)] * (tl - 1) + [P(6), W1] + END); S_ = next([z for z in visible(r.screens[i][1])] for i in pages(r) if 'Where n comes from' in txt(r, i)); T = [z[1] for z in S_]
    one = re.sub(r'\s+', '', ''.join(T)); C.ok('"Where n comes from", %d-sided: the line of the CAS is whole, "^2/22" and not "^2/2", the last lines are there and nothing passes the edge' % tl, not r.err and not r.left and one.count('1,739×zβ)^2/22') == 2 and any(('changes nothing' if tl == 2 else 'the two agree') in x for x in T) and all(z[2] + tw(z[1], z[4]) <= 319 for z in S_) and max(z[3] for z in S_ if 'any key' not in z[1]) <= 213, (r.err, r.left, T[8:]))
# the same page with twelve texts of long random numbers, measured with the widths that TEXTOUT_P gives back on the Virtual Calculator (font 1)
real = lambda s: sum(3 if c in " ,.():;₀₁₂²'til" else 4 if c in '/zr' else 5 if c in '^kyg' else 10 if c in '√→mwMW' else 6 for c in s)
C.ok('the widths of the calculator: a line that ended at 319 there', real('  n₁ = 499×(1,111×√53,376,034/24,950×zα+1,111×√53,376,034/') + 8 == 319, real('  n₁ = 499×(1,111×√53,376,034/24,950×zα+1,111×√53,376,034/') + 8)
# the formula as the CAS gives it (the same root twice), wrapped at 54 and given its commas as the page does; the first two lost their last sign on the Virtual Calculator
import random; rn = random.Random(126); bad = []; ns = L.p.ns; g_ = lambda lo, hi: (lambda d: rn.randrange(10 ** (d - 1), 10 ** d))(rn.randint(lo, hi))
for a_, N, D_, c_ in [(418, 4862349399358, 42636, 279), (115, 1468799205, 16790, 107)] + [(g_(1, 4), g_(7, 14), g_(2, 6), g_(1, 4)) for i_ in range(1500)]:
    wide = '  n₁ = %d×(√%d/%d×zα+√%d/%d×zβ)^2/%d' % (a_, N, D_, N, D_, c_); z = [str(x) for y in ns['f_PV_WRAP'](wide, 54) for x in ns['f_PV_WRAPW'](ns['f_PV_CM'](y))]
    if re.sub(r'[\s,]', '', ''.join(z)) != re.sub(r'\s', '', wide) or max(8 + real(x) for x in z) > 319: bad.append((max(8 + real(x) for x in z), z))
C.ok('"Where n comes from", 1,502 formulas of long numbers: every one is whole, no line passes the edge', not bad, (len(bad), bad[:2]))
L.p.ns.update(sv)
r = run([P(1), F(), K(30), P(4), W1] + END); S_ = next(visible(r.screens[i][1]) for i in pages(r) if 'Power vs sample size' in txt(r, i)); y = {z[1][:7]: z[3] for z in S_}; C.ok('Power vs sample size: the label of the formula stands under the 0.80 line', y['formula'] > y['0.80'] + 12, y)
r = run([P(1), F(), K(30), P(10)] + [K(1)] * 9 + [K(30), P(10), K(1), K(4), K(30), P(12)]); C.ok('help: nine pages, Esc leaves, Quit ends', not r.err and not r.left and r.ended and has(r, 'help 9/9', 'PowerViz beta ver06', 'Power = 1 − β', 'β: how often a study misses', '0.555 and not 0.572', 'Brown and Forsythe 1974'), (r.err, r.left))
r = run([P(1), F(), S(6), P(12)]); C.ok('Quit from the soft key', not r.err and not r.left and r.ended)
r = run([P(0)]); C.ok('no test picked: the program ends', not r.err and r.ended)
layout(L); C.end()
