"""test_StatDist.py -- the four-point standard (verify/standard/README.md) for StatDist beta ver04: the unusual entries of point 1,
and of points 2 and 3 what a program can test. Run from any folder; no network, no R. One PASS or FAIL line for each check.
Expected values: ref_StatDist.txt, made with R 4 by ref_StatDist.R (dnorm, pnorm ... for the families R has; the textbook formulas,
written out there, for the Burr, Gumbel, Pareto, Triangular, Frechet, Gompertz, Maxwell and Laplace)."""
import os, sys, re, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit_once import *
O = Once(new('programs/StatDist_beta_ver12.txt')); NAN = float('nan')
NP = {3: 1, 7: 1, 8: 1, 13: 1, 16: 1, 17: 1, 22: 1, 10: 3, 18: 3, 20: 3, 27: 3}; npar = lambda d: NP.get(d, 2); DISC = (15, 16, 17, 26, 27)
NAME = ['', 'Normal', 'Uniform', 'Exponential', 'Weibull', 'LogNormal', 'Laplace', 'Student t', 'χ²', 'Fisher F', 'Burr', 'Gumbel', 'Pareto', 'Rayleigh', 'Logistic', 'Binomial', 'Poisson', 'Geometric', 'Triangular', 'Cauchy', 'Frechet', 'Gompertz', 'Maxwell', 'Erlang', 'Gamma', 'Beta', 'Negative Binomial', 'Hypergeometric']
def go(d, tail, form, ev=(), end=(ESC,), **k):
    def pre(p): p.ns['f_ST_INIT'](); p.args = (d, p.ns['f_ST_DEF'](d), 0)
    fm = [F(*form)] if tail < 3 or not isinstance(form[0], (tuple, list)) else [F(*form[0]), F(*form[1])]
    return O.run([P(tail)] + fm + list(ev) + list(end), call='st_Run', pre=pre, **k)
def main(ev, **k): return O.run(ev, **k)
def num(t):
    t = t.replace(',', '').replace('−', '-'); m = re.fullmatch(r'(-?[\d.]+)ᴇ(-?\d+)', t); return float(m[1]) * 10.0 ** int(m[2]) if m else float(t)
NUM = r'(-?[\d.,]*\d(?:ᴇ-?\d+)?)'
def nd(t): return len(t.partition('ᴇ')[0].partition('.')[2])
def fits(rel, t, v, d):
    "a number shown with d decimals: right to half a unit of the last figure"
    if v is None or v != v: return False
    if rel == '<': return 0 < v < num(t) or 0 <= v < num(t) and d > 0
    if rel == '>': return v >= num(t) and v <= 1
    if 'ᴇ' in t: return abs(num(t) - v) <= 6e-4 * abs(v) + 1e-300
    return abs(num(t) - v) <= .5001 * 10.0 ** -nd(t) + 2e-10 * abs(v)
def prob(rel, t, p, q):
    "the answer against R's p and its other side q (so that a p near 1 is judged by q)"
    if rel == '<': return t == '0.000001' and 0 <= p < 1.0001e-6
    if rel == '>': return t == '0.999999' and 0 <= q <= 5.01e-7
    v = p if p < .5 else 1 - q
    if num(t) == 0: return p == 0
    if num(t) == 1: return q == 0
    return p >= .99e-6 and abs(num(t) - v) <= 5.02e-7
def ans(t):
    m = re.search(r'\) (=|<|>) ([\d.]+)$', t); return (m[1], m[2]) if m else ('?', '')
def words(p): return [t for z in p.pages for t in z[1]]          # empty: nothing was drawn
def plot(p, i=-1):
    z = [q[1] for q in p.pages if any(t.startswith('mean') for t in q[1]) and not any('Typical use' in t for t in q[1])]; return z[i] if z else []
REF = {}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ref_StatDist.txt'), encoding='utf-8'):
    a = l.strip().split('|'); f = lambda s: [float(z.replace('Inf', 'inf')) if z != 'NA' else NAN for z in s.split(',')]
    REF.setdefault((int(a[0]), tuple(f(a[1])[:npar(int(a[0]))])), []).append((f(a[2])[0], f(a[3])))
SUP = {2: lambda p: (p[0], p[1]), 12: lambda p: (p[0], 1e300), 15: lambda p: (0, p[0]), 17: lambda p: (1, 1e300), 18: lambda p: (p[0], p[2]), 20: lambda p: (p[2], 1e300), 25: lambda p: (0, 1), 27: lambda p: (max(0, p[2] - p[0] + p[1]), min(p[1], p[2]))}
sup = lambda d, p: SUP[d](p) if d in SUP else (0, 1e300) if d not in (1, 6, 7, 11, 14, 19) else (-1e300, 1e300)
def shown(d, par, p, x, R, tail, b):
    "one plot and its Numbers page against R; b takes what is wrong"
    if not p.ok: b.append(str(p.why)); return
    if p.said: b.append('a box: %s' % p.said); return
    den, lo, hi, mu, var = R; w = plot(p); n = [q[1] for q in p.pages if any('Typical use' in t for t in q[1])]
    if not w or not n: b.append('no plot or no Numbers page'); return
    n = n[0]; v = (lo, hi) if tail == 1 else (hi, lo)
    for t in [z for z in w if re.match(r'P\(X (≤|>) ', z)][-1:] + [n[-2]]:
        r = ans(t)
        if not prob(*r, *v): b.append('%s, R gives %.9g' % (t, v[0]))
        m = re.match(r'P\(X (≤|>) ' + NUM + r'\)', t)
        if not m or m[1] != '≤>'[tail - 1] or abs(num(m[2]) - x) > 1e-11 * abs(x): b.append('x is not the x typed: %s' % t)
    if d not in DISC:
        m = [re.match(r'f\(x\) (?:(=|<) ' + NUM + '|is infinite)', t) for t in w]; m = [z for z in m if z][0]; m2 = [re.match(r'  PDF (?:(=|<) ' + NUM + '|is infinite)', t) for t in n]; m2 = [z for z in m2 if z]
        for z in [m] + m2[:1]:
            if den == math.inf: b += [] if z[1] is None else ['density %s, it is infinite' % z[0]]
            elif z[1] is None or not fits(z[1], z[2], den, 4) and not (z[1] == '=' and den == 0 == num(z[2])): b.append('density %s, R gives %.12g' % (z[0], den))
    else:
        m = [z for t in w for z in [re.match(r'P\(X = ' + NUM + r'\) (=|<|>) ' + NUM, t)] if z][0]
        if not fits(m[2], m[3], den, 6): b.append('bar %s, R gives %.7g' % (m[0], den))
    m = [z for t in n for z in [re.match(r'  CDF: (< |> |)([\d.]+)', t)] if z][0]
    if not prob(m[1].strip() or '=', m[2], lo, hi): b.append('%s, R gives %.9g' % (m[0], lo))
    for t, v, pre in [(w, mu, 'mean'), (n, mu, 'mean'), (n, var, 'variance')] + [(z, math.sqrt(var) if var == var else NAN, 'std dev') for z in (w, n)]:
        t = [z for z in t if re.match(pre, z) or pre == 'std dev' and z.startswith('mean')]; t = t[0] if t else ''
        m = re.search(pre + r' (=|<|>) (undef|' + NUM + ')', t)
        if m is None: b += [] if v != v and ('undef' in t or pre == 'std dev') else ['%s: no number (%s)' % (pre, t)]
        elif m[2] == 'undef': b += [] if v != v else ['%s undefined, R gives %g' % (pre, v)]
        elif v != v: b.append('%s = %s, it does not exist' % (pre, m[2]))
        elif not (fits(m[1], m[2], v, 4) or abs(num(m[2]) - v) <= 1e-9 * abs(v) + 1e-12): b.append('%s %s %s, R gives %.12g' % (pre, m[1], m[2], v))
NUMB = [T_(6), T_(2), ENT]
print('POINT 1. every family: ordinary, smallest and largest numbers, against R (plot and Numbers page, both tails, a to b)')
for (d, par), rows in REF.items():
    b = []; s = sup(d, par)
    for x, R in rows:
        c = []
        if d in DISC and not s[0] <= x <= s[1]:
            q = go(d, 1, par + (x,), end=()); c += [] if q.said and not words(q) and str(q.err or '') == '' else ['k = %g not refused: %s %s' % (x, q.why, q.said)]
        elif d in (3, 4, 5, 8, 9, 10, 12, 13, 21, 22, 23, 24, 25) and (x < s[0] or x > s[1] or d in (5, 10) and x <= 0): continue
        else:
            for tail in (1, 2): shown(d, par, go(d, tail, par + (x,), NUMB), x, R, tail, c)
        b += ['x = %.9g: %s' % (x, z) for z in c]
    xs = sorted(rows, key=lambda r: r[0]); xs = [r for r in xs if s[0] <= r[0] <= s[1]]
    for u, v in zip(xs, xs[1:]):
        q = go(d, 3, (par, (u[0], v[0])), NUMB)
        if d in DISC: lo = u[1][1] - u[1][0] if u[1][1] < .5 else None; p_ = v[1][1] - lo if lo is not None else (u[1][2] + u[1][0]) - v[1][2]; oth = max(0, u[1][1] - u[1][0]) + v[1][2]
        else: p_ = v[1][1] - u[1][1] if v[1][1] < .5 else u[1][2] - v[1][2]; oth = u[1][1] + v[1][2]
        if not q.ok or q.said: b.append('%g to %g: %s %s' % (u[0], v[0], q.why, q.said)); continue
        for t in [z for z in words(q) if re.match(r'P\([-\d.,ᴇ]+ [<≤] X', z)]:
            if not prob(*ans(t), abs(p_), max(0, oth)): b.append('%s, R gives %.9g' % (t, p_)); break
        g = [t for t in plot(q) if t.startswith('P(') and 'X' in t]; b += [] if g else ['no answer for a to b']
    T('%s %s: %d values of x' % (NAME[d], ', '.join('%.9g' % z for z in par), len(rows)), not b, '; '.join(map(str, b[:3])))
print('      refused in words that name the numbers allowed, one step past each end')
DEF = {1: (0, 1, 0), 2: (0, 1, .5), 3: (1, 0), 4: (2, 1, 1), 5: (0, 1, 1), 6: (0, 1, 0), 7: (10, 0), 8: (10, 5), 9: (10, 15, 1), 10: (2, 2, 1, 1), 11: (0, 1, 0), 12: (1, 3, 2), 13: (1.5, 2), 14: (0, 1, 0), 15: (20, .5, 10), 16: (5, 3), 17: (.3, 3), 18: (2, 5, 12, 5), 19: (0, 1, 1), 20: (3, 1, 0, 1), 21: (.01, .085, 50), 22: (1, 1.5), 23: (3, 1, 2), 24: (2.5, 2, 4), 25: (2, 5, .3), 26: (3, .4, 4), 27: (50, 40, 6, 5)}
L_ = [(-10001, '-10,000 to 10,000'), (10001, '-10,000 to 10,000'), (1e60, '50 digits')]; S_ = [(0, 'greater than 0'), (-1, 'greater than 0'), (1001, 'at most 1,000'), (1e55, '50 digits')]; H_ = [(0, 'greater than 0'), (-2, 'greater than 0'), (.049, '0.05 to 100'), (101, '0.05 to 100')]
P_ = [(0, 'between 0 and 1'), (1, 'between 0 and 1'), (-.1, 'between 0 and 1'), (1.5, 'between 0 and 1')]; B_ = [(0, 'greater than 0'), (.19, '0.2 to 100'), (101, '0.2 to 100')]; X_ = [(10001, '10,000'), (1e60, '50 digits')]; X0 = X_ + [(-.001, '0 or more'), (-1, '0 or more')]; XL = X_ + [(-10001, '-10,000 to 10,000')]; XP = X_ + [(0, 'greater than 0'), (-1, 'greater than 0')]
REFUSE = {1: [L_, S_, XL], 2: [L_[:1] + L_[2:] and [(-10001, '-10,000 to 10,000'), (1, 'b must be greater than a'), (2, 'b must be greater than a')], [(0, 'b must be greater than a'), (-1, 'b must be greater than a'), (10001, '-10,000 to 10,000')], XL], 3: [S_, X0], 4: [H_, S_, X0], 5: [[(-15.1, '-15 to 100'), (101, '-15 to 100')], [(0, 'greater than 0'), (-1, 'greater than 0'), (10.1, 'at most 10')], XP], 6: [L_, S_, XL], 7: [S_, XL], 8: [S_, X0], 9: [S_, S_, X0],
          10: [B_, B_, S_, XP], 11: [L_, S_, XL], 12: [[(0, 'greater than 0'), (-1, 'greater than 0'), (1001, '')], H_, [(.99, 'x_m or more'), (.5, 'x_m or more'), (10001, '10,000')]], 13: [S_, X0], 14: [L_, S_, XL], 15: [[(0, '1 or more'), (-3, '1 or more'), (1001, 'at most 1,000')], P_, [(21, 'k must be from 0 to n'), (-1, 'k must be from 0 to n')]], 16: [S_, [(-1, '0 or more'), (10001, 'at most 10,000')]], 17: [P_ + [(9.99e-7, 'at least 0.000001')], [(0, '1 or more'), (-1, '1 or more'), (10001, 'at most 10,000')]],
          18: [[(6, 'The likeliest value must lie'), (-10001, '-10,000 to 10,000')], [(1, 'The likeliest value must lie'), (13, 'The likeliest value must lie')], [(4, 'The likeliest value must lie'), (10001, '-10,000 to 10,000')], XL], 19: [L_, S_, XL], 20: [H_, S_, L_, XL], 21: [S_, S_, X0], 22: [S_, X0], 23: [[(0, '1 or more'), (-1, '1 or more'), (1001, 'at most 1,000')], S_, X0], 24: [S_, S_, X0], 25: [S_, S_, [(-.01, 'x must be from 0 to 1'), (1.01, 'x must be from 0 to 1')]],
          26: [[(0, '1 or more'), (1001, 'at most 1,000')], P_ + [(9.9e-4, 'at least 0.001')], [(-1, '0 or more'), (10001, 'at most 10,000')]], 27: [[(0, '1 to 1,000'), (1001, '1 to 1,000'), (39, 'K must be from 0 to N')], [(-1, 'K must be from 0 to N'), (51, 'K must be from 0 to N')], [(0, 'n must be from 1 to N'), (51, 'n must be from 1 to N')], [(-1, 'k must be from 0 to n'), (7, 'k must be from 0 to n')]]}
for d, fl in REFUSE.items():
    b = []; n = 0
    for i, l in enumerate(fl):
        for v, w in l:
            f = list(DEF[d]); f[i] = v; n += 1; q = go(d, 1, f, end=())
            if q.err or words(q) or len(q.said) != 1 or w not in q.said[0]: b.append('%s: %s %s' % (f, q.err or words(q)[:1], q.said))
            if i < npar(d):
                q = go(d, 3, (f[:npar(d)], (0, 1)), end=()); n += 1
                if words(q) or not q.said or 'more events' in str(q.err): b.append('a to b, %s: %s' % (f, q.said))
    T('%s: %d entries refused' % (NAME[d], n), not b, '; '.join(b[:3]))
print('      a and b; decimals for a count')
for d, par, a, b_, w in [(1, (0, 1), 1e60, 1, '50 digits'), (1, (0, 1), -1, 10001, '-10,000 to 10,000'), (15, (20, .5), 25, 30, 'from 0 to 20'), (15, (20, .5), -1, 5, 'from 0 to 20'), (17, (.3,), 0, 5, '1 or more'), (27, (50, 40, 15), 2, 9, 'from 5 to 15'), (27, (1, 1, 1), 0, 1, 'only be 1'), (16, (5,), -2, 5, '0 or more'), (16, (5,), 1, 10001, 'at most 10,000'), (26, (3, .4), -1, 4, '0 or more')]:
    q = go(d, 3, (par, (a, b_)), end=()); T('%s, a = %g, b = %g: refused' % (NAME[d], a, b_), not q.err and not words(q) and len(q.said) == 1 and w in q.said[0], q.said)
q = go(27, 1, (50, 40, 15, 3), end=()); T('Hypergeometric 50, 40, 15: k = 3 cannot happen, refused with 5 to 15', not words(q) and 'from 5 to 15' in str(q.said), q.said)
for d, par, a, b_, lo, hi, v in [(1, (0, 1), 1.5, -.5, '-0.5', '1.5', 0.624655260005), (15, (10, .3), 5, 2, '2', '5', 0.803342667)]:     # R: pnorm(1.5)-pnorm(-.5); sum(dbinom(2:5,10,.3))
    q = go(d, 3, (par, (a, b_))); t = [z for z in plot(q) if z.startswith('P(%s' % lo)]
    T('%s, a = %g above b = %g: swapped, and a box says so' % (NAME[d], a, b_), q.ok and len(q.said) == 1 and 'swapped: a = %s, b = %s' % (lo, hi) in q.said[0] and t and abs(num(ans(t[0])[1]) - v) < 6e-7, (q.said, t))
q = go(1, 3, ((0, 1), (1, 1)), NUMB); T('a = b: P is 0, exactly', q.ok and 'P(1 < X < 1) = 0.000000' in plot(q), plot(q)[-2:])
q = go(15, 3, ((20, .5), (10, 10)), NUMB); T('a = b for a count: one bar, 0.176197', q.ok and any(t.endswith('= 0.176197') for t in plot(q)), plot(q)[-2:])      # dbinom(10,20,.5)
for d, f, w, k in [(15, (20.9, .5, 10), 'n must be a whole number: rounded down to 20', 'n = 20'), (15, (20, .5, 10.7), 'k must be a whole number: rounded down to 10', 'P(X ≤ 10)'), (16, (5, 3.2), 'rounded down to 3', 'P(X ≤ 3)'), (17, (.3, 3.9), 'rounded down to 3', 'P(X ≤ 3)'), (23, (3.5, 1, 2), 'rounded down to 3', 'k = 3'), (26, (3.5, .4, 4), 'rounded down to 3', 'r = 3'), (27, (50, 40, 6.5, 5), 'rounded down to 6', 'n = 6'), (27, (50.5, 40.5, 6, 5), 'rounded down to 50', 'N = 50, K = 40')]:
    q = go(d, 1, f); T('%s %s: a box says it is rounded down, and the plot has the number used' % (NAME[d], f), q.ok and any(w in t for t in q.said) and k in ' '.join(plot(q)), (q.why, q.said))
for d, f in [(16, (5, -.5)), (15, (20, .5, -.5)), (26, (3, .4, -.2)), (17, (.3, .5)), (23, (.5, 1, 2)), (26, (.7, .4, 4)), (15, (.5, .5, 0))]:
    q = go(d, 1, f, end=()); T('%s %s: rounded down past the end, so refused' % (NAME[d], f), not words(q) and len(q.said) == 2 and not q.err, q.said)
print('      Cancel, the menus, the gallery, Edit')
C1 = ['Normal', 'Uniform', 'Exponential', 'Triangular', 'Weibull', 'LogNormal', 'Cauchy', 'Laplace', 'Back']; C2 = ['Student t', 'χ²', 'Fisher F', 'Gamma', 'Beta', 'Burr Type XII', 'Weibull', 'Gumbel', 'Frechet', 'Pareto', 'Rayleigh', 'Gompertz', 'Erlang', 'Maxwell-Boltzmann', 'Logistic', 'Back']; C3 = ['Binomial', 'Poisson', 'Geometric', 'Negative Binomial', 'Hypergeometric', 'Back']; EXIT = P(6)
for i, l in ((2, C1), (3, C2), (4, C3)):
    b = []; seen = set()
    for j, n in enumerate(l, 1):
        q = main([P(i), P(j), EXIT] if n == 'Back' else [P(i), P(j), P(0), P(i), P(j), P(4), P(i), P(j), P(1), NO, P(i), P(j), P(3), NO, P(i), P(j), P(3), F(), NO, EXIT])
        if q.err or words(q) or q.ret != 'StatDist: no plot drawn yet': b.append((n, q.why, q.ret))
        if n == 'Back': continue
        q = main([P(i), P(j), P(1), F(), ESC, EXIT]); d = q.G['STID']; seen.add(d); par = [z for z in plot(q)[:1]]
        if not q.ok or not (par and par[0].split(' ')[0] in n or n.split(' ')[0] in par[0]): b.append((n, q.why, par))
        for t in (2, 3):
            q = main([P(i), P(j), P(t), F(), F(), ESC, EXIT] if t == 3 else [P(i), P(j), P(t), F(), ESC, EXIT])
            if not q.ok or q.said: b.append((n, t, q.why, q.said))
    T('menu %d: each of its %d items opens its own family; Cancel at each menu and form comes back' % (i, len(l)), not b, b[:3])
q = main([P(0)]); T('Cancel at the first menu ends it', q.ret == 'StatDist: no plot drawn yet', q.ret)
b = []
for ev, nm_ in [([ENT], 'Normal'), ([K(8), ENT], 'Exponential'), ([K(8), K(8), ENT], 'χ²'), ([K(12), ENT], 'Student'), ([K(12), K(8), T_(1)], 'Binomial'), ([K(12), K(8), K(8), K(8), ENT], 'Poisson'), ([K(12), K(12), K(2), K(2), K(7), ENT], 'Normal'), ([XY(150, 60)], 'Exponential'), ([XY(290, 160)], 'Poisson')]:
    q = main([P(1)] + ev + [P(1), F(), ESC, ESC, EXIT]); w = plot(q)
    if not q.ok or not w or nm_ not in w[0]: b.append((nm_, q.why, w[:1]))
q = main([P(1), T_(5), ENT, XY(1, 1), XY(107, 100), T_(3), T_(6), EXIT]); b += [] if not q.err and q.ret == 'StatDist: no plot drawn yet' else [('help, taps beside, Back', q.why, q.ret)]
T('Gallery: arrows, Enter, Open, taps on a picture and beside one, Help, Back', not b, b[:3])
q = go(1, 1, (100, 15, 130), [T_(6), T_(1), F(100, 10, 130)]); T('Edit: new SD, new P (R: pnorm(3) = 0.998650)', q.ok and ans(plot(q)[-2]) == ('=', '0.998650') and 'σ = 10' in ' '.join(plot(q)), plot(q)[-5:])
q = go(1, 1, (100, 15, 130), [T_(6), T_(1), F(100, 0, 130)]); T('Edit refused (SD 0): the plot stays as it was', not q.err and ans(plot(q)[-2]) == ('=', '0.977250') and len(q.said) == 1, (q.said, plot(q)[-2:]))
q = go(1, 1, (100, 15, 130), [T_(6), T_(1), NO]); T('Edit, Cancel: the plot stays as it was', q.ok and ans(plot(q)[-2]) == ('=', '0.977250') and not q.said, plot(q)[-2:])
q = go(15, 3, ((20, .5), (8, 12)), [T_(6), T_(1), F(5, .5)]); T('Edit to fewer trials than a and b: they go back to their rule, inside 0 to 5', q.ok and q.G['STAV'] >= 0 and q.G['STBV'] <= 5, (q.why, q.G['STAV'], q.G['STBV']))
print('POINT 2. every key and soft key: the P on the screen belongs to the x on the screen')
CDF = {1: lambda x, p: .5 * math.erfc(-(x - p[0]) / p[1] / math.sqrt(2)), 3: lambda x, p: -math.expm1(-p[0] * x) if x > 0 else 0, 4: lambda x, p: -math.expm1(-(x / p[1]) ** p[0]) if x > 0 else 0, 14: lambda x, p: 1 / (1 + math.exp(-(x - p[0]) / p[1])), 19: lambda x, p: .5 + math.atan((x - p[0]) / p[1]) / math.pi, 2: lambda x, p: min(1, max(0, (x - p[0]) / (p[1] - p[0]))), 12: lambda x, p: 1 - (p[0] / x) ** p[1] if x > p[0] else 0,
       15: lambda x, p: sum(math.comb(int(p[0]), k) * p[1] ** k * (1 - p[1]) ** (p[0] - k) for k in range(0, int(x) + 1)), 16: lambda x, p: sum(math.exp(-p[0] + k * math.log(p[0]) - math.lgamma(k + 1)) for k in range(0, int(x) + 1)), 17: lambda x, p: 1 - (1 - p[0]) ** int(x) if x >= 1 else 0}
def read(d, par, p):
    "each picture of the plot: its answer worked out again from the x (or a, b) that it shows"
    b = []
    for _, w, _ in p.pages:
        t = [z for z in w if re.match(r'P\((X|-?[\d.,]+ [<≤] X)', z) and 'X = ' not in z[:6]]
        if not t: continue
        t = t[-1]; r = ans(t); F_ = lambda x: CDF[d](x, par); m = re.match(r'P\(X (≤|>) ' + NUM, t); m3 = re.match(r'P\(' + NUM + ' [<≤] X [<≤] ' + NUM, t)
        if m: v = F_(num(m[2])); v = v if m[1] == '≤' else 1 - v
        elif m3: v = F_(num(m3[2])) - F_(num(m3[1]) - (d in DISC))
        else: b.append('not read: %s' % t); continue
        if r[0] == '=' and abs(num(r[1]) - v) > 5.1e-7 or r[0] == '<' and v > 1.001e-6 or r[0] == '>' and v < .9999994 or r[0] == '?': b.append('%s, is %.8f' % (t, v))
        for t in w:
            m = re.match(r'(<<)? ?([\d.,]+)% beyond( >>)?$', t)
            if m:
                g = p.G
                if p.pages[-1][1] is w: v = 100 * (F_(g['STLO'] - (d in DISC)) if m[1] else 1 - F_(g['STHI'])); b += [] if abs(num(m[2]) - v) < .051 else ['%s, is %.3f' % (t, v)]
    return b
WALK = [K(8), K(8), K(7), K(2), K(8), K(12), K(50), K(50), K(8), K(45), K(45), K(45), K(47), T_(4), T_(5), T_(2), K(7), T_(1), T_(3), XY(80, 90), XY(250, 90), XY(200, 60), K(2), K(8), K(12), K(7), K(47), T_(6), T_(3), T_(2), ENT, T_(4), T_(4), T_(6), T_(2), ENT, ENT, ENT, ENT, ENT, T_(6), T_(1), XY(150, 80)]
for d, par, x in [(1, (0, 1), 1.96), (1, (3.1, .0002), 3.10015), (1, (10000, 1000), 9000), (1, (0, 1e-9), 0), (3, (1000,), .001), (4, (.05, 1000), 1), (14, (0, 1), 5), (19, (0, 1), 1), (2, (0, 1), .5), (12, (1, 3), 2), (12, (1000, .05), 1000), (15, (20, .5), 10), (15, (1, .5), 0), (15, (1000, .5), 500), (16, (5,), 3), (16, (.0001,), 0), (17, (.3,), 3), (17, (.000001,), 1)]:
    q = go(d, 1, par + (x,), WALK); b = read(d, par, q); T('%s %s from x = %g: %d keys and taps, %d pictures' % (NAME[d], ', '.join('%g' % z for z in par), x, len(WALK), len(q.pages)), q.ok and not b, (q.why, b[:3]))
b = []
for sd, (d, par, x) in enumerate([(1, (0, 1), 0), (3, (1,), 1), (14, (0, 1), 0), (15, (20, .5), 10), (16, (5,), 3), (17, (.3,), 3), (4, (2, 1), 1), (19, (0, 1), 0), (12, (1, 3), 2), (1, (100, 15), 110)] * 2):
    r = random.Random(sd); ev = [r.choice([K(7), K(8), K(2), K(12), K(50), K(45), K(47), T_(1), T_(2), T_(3), T_(4), T_(5), XY(r.randint(40, 312), r.randint(30, 130))]) for _ in range(30)]
    q = go(d, 1, par + (x,), ev); b += [(NAME[d], z) for z in [q.why] + read(d, par, q) if z]
T('20 random walks of 30 keys and taps: every P belongs to its x', not b, b[:3])
b = []
for f, k in [((0, 1, 9999), 40), ((0, 1, -10000), 40), ((0, 1, 0), 45), ((0, 1, 0), 50)]:
    q = go(1, 1, f, [K(k) if k in (45, 50) else K(8)] * 40); b += [z for z in [q.why] + read(1, (0, 1), q)[:2] if z]
T('40 times Zoom+, Zoom-, and Right from x = 9,999 and -10,000: it ends, and P stays right', not b, b[:3])
q = go(1, 3, ((0, 1), (-1, 1)), [T_(1), T_(3), XY(100, 80), XY(220, 80)]); w = [' '.join(z[1]) for z in q.pages]; T('a<X<b: the two sentences "tap ... a", "tap ... b" come while they are true, then go', q.ok and any('set a (the lower' in t for t in w) and any('set b (the upper' in t for t in w) and 'tap the plot' not in w[-1], q.why)
q = go(1, 1, (0, 1, 0), [K(50), K(47)]); w = [' '.join(z[1]) for z in q.pages]; T('"zoomed" is there after a zoom and gone after 0', q.ok and any('zoomed' in t for t in w) and 'zoomed' not in w[-1])
print('      the normal approximation, against R')
for d, par, x, tail, v, poor in [(15, (100, .5), 55, 1, .86433393905, 0), (15, (20, .5), 12, 2, .1317762453, 0), (15, (20, .1), 3, 1, .86819035763, 1), (16, (25,), 30, 1, .86433393905, 0), (16, (5,), 3, 2, .74883320626, 1), (15, (1000, .5), 700, 2, 0, 0), (15, (1000, .5), 700, 1, 1, 0)]:    # pnorm((x + .5 - mean) / sd), or 1 minus it
    q = go(d, tail, par + (x,), [T_(6), T_(4)]); t = plot(q)[-1]; m = re.search(r'approx\. (=|<|>) ([\d.]+)', t)
    T('%s %s, %g: %s' % (NAME[d], par, x, t), q.ok and m and (m[1] == '=' and abs(num(m[2]) - v) < 5.1e-5 or m[1] == '<' and v == 0 or m[1] == '>' and v == 1) and ('poor' in t) == bool(poor), q.why)
print('      the Formula page opens for every family (the CAS itself cannot be run on a PC)')
b = []
for d in range(1, 28):
    for t in (1, 2):
        q = go(d, t, DEF[d], [T_(6), T_(6), T_(1), ENT, ENT], end=()); b += [(NAME[d], q.why)] if (q.err and 'script' not in q.err) or q.edge else []; s = ' '.join(words(q)); b += [(NAME[d], 'no Formula page')] if ': the formulas' not in s else []
T('54 pages: no stop, no text past an edge', not b, b[:3])
print('POINT 3. what the program says about its choices')
h = O.run([ENT] * 5, call='st_show_help'); s = [re.sub(r'\s+', ' ', ' '.join(z[1])) for z in h.pages]; T('the help has 5 pages, all inside the screen', h.ok and len(s) == 5 and all('help %d/5' % (i + 1) in t for i, t in enumerate(s)), (h.why, len(s)))
for w in ['x, a, b, k up to 10,000; scales, rates, df, and counts up to 1,000', 'sizes for class problems', 'P is shown to 6 decimals, a density above 1 to 6 figures', '< 0.000001, > 0.999999: too near 0 or 1', '0.1% to 99.9% of the curve', 'P counts all of it', 'np and n(1-p) of 10, or λ of 10 (a rule of thumb)', 'half a bar more at each end (continuity correction)']: T('help 5/5: ' + w, w in s[-1])
q = go(1, 1, (0, 1, 0)); lo, hi = q.G['STLO'], q.G['STHI']; T('"0.1% to 99.9%": the window of N(0, 1) is -3.09 to 3.09', abs(lo + 3.090232) < .001 and abs(hi - 3.090232) < .001, (lo, hi))
q = go(19, 1, (0, 1, 0)); T('"less for a long tail": the Cauchy says what is left off', any('beyond' in t for t in plot(q)))
b = [f for f in O.p.forms2 if 0]; miss = []
for d in range(1, 28):
    q = go(d, 1, DEF[d]); hints = q.forms2[0][1][1]
    if len(hints) != npar(d) + 1 or not all(re.search(r'\d|to N|to b|to n', z) for z in hints): miss.append((NAME[d], hints))
T('each of the 27 forms names the numbers allowed for every box', not miss, miss[:2])
sd = [NAME[d] for d in range(1, 28) for z in (1, 2, 3) if re.search(r'\bsd\b', str(go(d, z, DEF[d]).forms2))]   # round 138
T('beta ver12: no form says "sd"; the log-normal asks for "σ (log std dev):", the Maxwell says "the std dev of each axis"', not sd and 'σ (log std dev):' in str(go(5, 1, DEF[5]).forms2) and 'the std dev of each axis' in str(go(NAME.index('Maxwell'), 1, DEF[NAME.index('Maxwell')]).forms2), sd)
q = [go(16, z, DEF[16]).forms2[0][0] for z in (1, 3)]; T('beta ver04: the form is titled "Poisson", not one use of it (found by ChatGPT)', all('Poisson' in str(x) and 'calls per shift' not in str(x) for x in q), q)
print('beta ver06: a value far from the curve (from pull request 132)')
b = []
for d, form in ((1, (0, 1, -10000)), (1, (0, 1, 10000)), (1, (0, 1, 40)), (7, (10, -9000)), (3, (2, 5000)), (24, (2, 3, 9999)), (1, (100, 15, 9000))):
    for ev in ([], [K(8)], [K(7)], [T_(4)], [T_(5)], [T_(4), T_(4), K(8)]):
        q = go(d, 1, form, ev); G = q.G; hi = max(G['STPD']); wide = sum(y > hi / 100 for y in G['STPD']); t = plot(q)
        if not q.ok or hi <= 0 or wide < 8 or not any('x is off the plot' in z for z in t): b.append((NAME[d], form, len(ev), wide, q.why, [z for z in t if 'off' in z]))
T('x far from the curve: the plot stays on the curve, at least 8 columns wide, and says that x is off the plot, also after the arrows and the zoom', not b, b[:3])
q = go(1, 1, (0, 1, 12)); T('x = 12 for N(0, 1) is still on the plot, with its red line', q.ok and q.G['STLO'] < 0 < 12 <= q.G['STHI'] and not any('off the plot' in z for z in plot(q)), (q.G['STLO'], q.G['STHI']))
q = go(1, 3, ((0, 1), (-9000, 9000))); T('a and b far off: both are named, one under the other', q.ok and {'<< a is off the plot', 'b is off the plot >>'} <= {z for z in plot(q)}, [z for z in plot(q) if 'off' in z])
end(O.n)
