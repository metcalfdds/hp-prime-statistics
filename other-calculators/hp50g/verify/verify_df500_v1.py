"""Checks of TTEST beta 2b and STATDIST beta 1c (HP 50g) in the PC model rpl_model_v1.py.

    python3 verify_df500_v1.py        (about half a minute; needs mpmath)

This is a test on a PC. No 50g, real or emulated, takes part in it. The model
works in 12-digit decimals, as the calculator does, and is judged by mpmath in
40 digits, which shares nothing with the programs' formulas.

What is new in the two programs is what they do from 500 degrees of freedom up.
The calculator's own UTPT, UTPC and UTPF round each df to a whole number and
then stop with error 203, "Bad Argument Value", when it is 500 or more. The
model is given that rule here, so the older versions stop in it as well.
"""
import os, random, re, sys
from decimal import Decimal as D, ROUND_HALF_UP
import mpmath
from mpmath import mpf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rpl_model_v1 import *

mpmath.mp.dps = 40
ok = bad = 0
def check(name, cond, note=''):
    global ok, bad
    if cond: ok += 1
    else:
        bad += 1; print('FAIL', name, note)
        if bad > 15: print('stopped after 15 failures'); sys.exit(1)


# ---- commands that rpl_model_v1 does not have, or has without the limit ----------
def q12(v):
    "a result as the 50g keeps it: 12 digits, 0 below 1E-499, 9.99999999999E499 above"
    if v == 0 or abs(v) < mpf(10) ** -499: return D(0)
    if abs(v) >= mpf(10) ** 500: return D('9.99999999999E499').copy_sign(D(1 if v > 0 else -1))
    return dec(v)
m_ = lambda x: mpf(str(x))
def one(name, f, dom=lambda x: True):
    def g(s):
        x = s.pop(); assert isr(x), name
        if not dom(x): raise RPLError('Bad Argument Value', 0x203)
        s.push(q12(f(m_(x))))
    CMDS[name] = g
one('EXP', mpmath.exp); one('EXPM', mpmath.expm1); one('LN', mpmath.log, lambda x: x > 0)
one('LNP1', mpmath.log1p, lambda x: x > -1); one('TAN', mpmath.tan)
one('!', lambda x: mpmath.gamma(x + 1))
def _pow(s):
    b = s.pop(); a = s.pop()
    if isinstance(a, list): return s.push([q12(m_(i) ** m_(b)) for i in a])
    s.push(q12(m_(a) ** m_(b)))
CMDS['^'] = _pow
def whole(v):
    n = int(v.to_integral_value(rounding=ROUND_HALF_UP))
    if n < 1 or n >= 500: raise RPLError('Bad Argument Value', 0x203)
    return mpf(n)
def Qn(z): return mpmath.erfc(z / mpmath.sqrt(2)) / 2
def Qt(v, t):
    p = mpmath.betainc(v / 2, mpf(1) / 2, 0, v / (v + t * t), regularized=True) / 2
    return p if t >= 0 else 1 - p
def Qc(v, x): return mpmath.gammainc(v / 2, x / 2, regularized=True) if x > 0 else mpf(1)
def Qf(a, b, x): return mpmath.betainc(b / 2, a / 2, 0, b / (b + a * x), regularized=True) if x > 0 else mpf(1)
def _utpn(s): x, v, m = (m_(s.pop()) for _ in '123'); s.push(q12(Qn((x - m) / mpmath.sqrt(v))))
def _utpt(s): x = s.pop(); v = s.pop(); s.push(q12(Qt(whole(v), m_(x))))
def _utpc(s): x = s.pop(); v = s.pop(); s.push(q12(Qc(whole(v), m_(x))))
def _utpf(s): x = s.pop(); b = s.pop(); a = s.pop(); s.push(q12(Qf(whole(a), whole(b), m_(x))))
CMDS.update({'UTPN': _utpn, 'UTPT': _utpt, 'UTPC': _utpc, 'UTPF': _utpf})
CMDS['BOX'] = CMDS['LINE']; CMDS['PIXON'] = lambda s: s.pict.items.append(('p', *map(int, s.pop())))
def _stream(s):
    f = s.pop(); L = s.pop(); s.push(L[0])
    for i in L[1:]: s.push(i); s.run(f.body)
CMDS['STREAM'] = _stream
CMDS['COMB'] = lambda s: s.push((lambda k, n: q12(mpmath.binomial(int(n), int(k))))(s.pop(), s.pop()))


def load(f): return compile_rpl(open(os.path.join(HERE, '..', 'source', f), encoding='ascii').read())[0]
TNEW, TOLD, SNEW, SOLD = map(load, ('TTEST_beta2b.txt', 'TTEST_beta2a.txt', 'STATDIST_beta1c.txt', 'STATDIST_beta1b.txt'))
real = lambda *v: [D(str(i)) for i in v]


# ---- the helpers alone, taken out of the programs ---------------------------------
def helper(prog, name):
    "the program that the source stores under this name"
    out = []
    def walk(b):
        for i, it in enumerate(b):
            if it[0] == 'lit' and isinstance(it[1], Sym) and it[1] == name and i and b[i - 1][0] == 'lit' and isinstance(b[i - 1][1], Prog) and b[i + 1] == ('cmd', 'STO'): out.append(b[i - 1][1])
            for x in it[1:]: go(x)
    def go(x):
        if isinstance(x, Prog): walk(x.body)
        elif isinstance(x, (list, tuple)):
            if x and isinstance(x, list) and all(isinstance(i, tuple) and i and isinstance(i[0], str) for i in x): walk(x)
            else:
                for i in x:
                    if isinstance(i, (list, tuple, Prog)): go(i)
    walk(prog.body); assert len(out) == 1, (name, len(out)); return out[0]
def call(prog, args, env=None):
    c = Calc([]); c.flags.update({-105: 1, -3: 1, -17: 1}); c.env = [env or {}]; c.st = list(args); c.run(prog.body);
    assert len(c.st) == 1; return c.st[0]
def fails(f):
    try: f(); return False
    except RPLError as e: return e.num == 0x203


random.seed(500)
worst = {}
def judge(tag, got, true, tol):
    e = abs(m_(got) - true); worst[tag] = max(worst.get(tag, (0,)), (float(e), str(got))); check(tag, e <= tol, (got, mpmath.nstr(true, 14)))

for nm, new, old in (('TTEST', TNEW, TOLD), ('STATDIST', SNEW, SOLD)):
    new, old = helper(new, 'tail'), helper(old, 'tail')
    vs = [D(i) for i in (500, 501, 502, 599, 1000, 2500, 5000, 10 ** 5, 10 ** 9)] + real('499.5', '499.73', '500.4', '733.21', '4999.9') + [D(random.randint(500, 5000)) for _ in range(60)]
    for v in vs:
        for x in real(0, '.001', '-.001', '.5', '1.2817', '-1.6479', '1.9647', 3, '-3.3', '4.999', 5, 8) + [D(str(round(random.uniform(-6, 6), 4))) for _ in range(8)]:
            g = call(new, [x, v]); judge(nm + ' t', g, Qt(m_(v), m_(x)), mpf('2e-11'))
            if x >= 3: tr = Qt(m_(v), m_(x)); check(nm + ' t, small tails', abs(m_(g) / tr - 1) < mpf('1e-9'), (v, x, g, mpmath.nstr(tr, 13)))
    for v in real(500, '499.5', '499.73', 599): check(nm + ' t: the older version stops', fails(lambda: call(old, [D(2), v])), v)
    for v in real(1, 2, '2.5', 30, '99.5', 100, '250.3', 499, '499.4', '499.49'):
        for x in real(-2, 0, 1, '2.9', '3.1', 6): check(nm + ' t: unchanged below the limit', call(new, [x, v]) == call(old, [x, v]), (v, x))
    # the two methods meet: 499 by UTPT, 500 by the new formula, 499.5 between them
    a, b, c = (m_(call(new, [D(2), D(v)])) for v in ('499', '499.5', '500')); check(nm + ' t: no jump at the limit', a > b > c and a - c < mpf('1e-6'), (a, b, c))

cq = helper(SNEW, 'cQ')
# u - ln(1 + u) loses digits to subtraction when u is small, which sets the 1E-9; the screen shows 4 decimals
for v in [500, 502, 501, 600, 999, 1000, 3000, 5000, 20000, 10 ** 6] + [random.randint(500, 10000) for _ in range(80)]:
    sd = (2 * v) ** .5
    for z in [0, 1e-6, -1e-6, .01, -.3, 1, -1, 1.645, -1.96, 2.3263, 3, -3, 5, -5, 8, -8, 30, -14] + [random.uniform(-4, 4) for _ in range(8)]:
        x = D(repr(max(v + z * sd, 1e-9))[:14]); g = call(cq, [D(v), x]); tr = Qc(mpf(v), m_(x)); judge('chi-square to 10,000 df' if v <= 10000 else 'chi-square to 1,000,000', g, tr, mpf('1e-9') if v <= 10000 else mpf('1e-8'))
        if tr < mpf('.01') and tr > mpf('1e-15'): check('chi-square, small tails', abs(m_(g) / tr - 1) < mpf('1e-8'), (v, x, g, mpmath.nstr(tr, 13)))
for v, x in ((500, '1E-12'), (500, '1E12'), (5000, '1E-300'), (5000, '1E300')): judge('chi-square, far out', call(cq, [D(v), D(x)]), Qc(mpf(v), m_(D(x))) if x[2] == '-' else mpf(0), mpf('1e-11'))
a, c = (m_(call(cq, [D(v), D(v)])) for v in (499, 500)); check('chi-square: no jump at the limit', abs(a - c) < mpf('1e-4'), (a, c))

# F from 500 df up: the incomplete beta that the program already had for df with decimals
bi, env = helper(SNEW, 'bI'), {n: helper(SNEW, n) for n in ('lng', 'bcf')}
for a, b in [(500, 1), (1, 500), (5, 500), (500, 10), (500, 500), (499, 500), (3, 5000), (5000, 5000), (20, 100000), (1000, 100000)] + [(random.randint(1, 20), random.randint(500, 9000)) for _ in range(20)]:
    for x in [.2, .5, .8, .95, 1, 1.05, 1.2, 1.7, 2.5, 4, 8]:
        x = D(str(x)); y = C12.divide(C12.multiply(D(a), x), C12.add(C12.multiply(D(a), x), D(b))); g = 1 - m_(call(bi, [D(a) / 2, D(b) / 2, y], env)); judge('F', g, Qf(mpf(a), mpf(b), m_(x)), mpf('2e-6'))


# ---- the whole programs, keys and all ---------------------------------------------
NAMES = 'Student t,Chi-square,F,Poisson,Erlang,Gamma'.split(',')
ASK = {'c': ('P(X <= x)', 'P(X <= k)'), 'u': ('P(X > x)', 'P(X > k)'), 'b': ('P(a < X < b)', 'P(a <= X <= b)'), 'q': ('x from a P', 'k from a P')}
def statdist(prog, fam, ask, nums, H=80):
    k = [fam, ASK[ask][fam == 'Poisson'], real(*nums), 'F1', 'F6']
    c = run(prog, k, height=H); assert not k; return c
def text(c):
    out = []
    for kind, g in c.screens:
        if kind == 'page': out.append([(x, y, t, n) for x, y, t, n in lines(g)])
        elif kind == 'msg': out.append(g)
    return out
def shape(c):
    "the lines of the picture: how many different rows does the curve use?"
    g = [g for kind, g in c.screens if kind == 'page'][0]; return {i[2] for i in g.items if i[0] in 'lp'} | {i[4] for i in g.items if i[0] == 'l'}
def drawn(c): return [i for i in [g for kind, g in c.screens if kind == 'page'][0].items if i[0] in 'lp']
def shown(c):
    "the answer on the picture's first line"
    g = [g for kind, g in c.screens if kind == 'page'][0]; return lines(g)[0][2]
def p4(p):
    p = mpf(p)
    if p >= mpf('.99995'): return '> 0.9999'
    if p < mpf('.00005'): return '< 0.0001'
    return '= ' + str(D(mpmath.nstr(p, 30)).quantize(D('.0001'), rounding=ROUND_HALF_UP))
CDF = {'Student t': lambda x, v: 1 - Qt(v, x), 'Chi-square': lambda x, v: 1 - Qc(v, x), 'F': lambda x, a, b: 1 - Qf(a, b, x),
       'Poisson': lambda x, l: Qc(2 * mpmath.floor(x) + 2, 2 * l), 'Erlang': lambda x, k, r: 1 - Qc(2 * k, 2 * r * x), 'Gamma': lambda x, k, s: 1 - Qc(2 * k, 2 * x / s)}

ABOVE = [('Student t', (500,), (2, -1, 1)), ('Student t', ('499.5',), (2, -1, 1)), ('Student t', (5000,), ('1.96', -2, 2)),
         ('Chi-square', (500,), (553, 480, 530)), ('Chi-square', (501,), (440, 480, 530)), ('Chi-square', (5000,), (5100, 4900, 5100)),
         ('F', (500, 10), ('2.5', '.5', 2)), ('F', (5, 500), ('2.23', '.5', 2)), ('F', (500, 500), ('1.1', '.9', '1.1')), ('F', (3, 5000), ('2.6', '.5', 2)), ('F', (499, 500), ('1.1', '.9', '1.1')),
         ('Poisson', (250,), (249, 240, 260)), ('Poisson', (1000,), (1040, 950, 1050)), ('Poisson', (2,), (300, 260, 300)),
         ('Erlang', (250, 1), (260, 240, 260)), ('Erlang', (2000, 4), (510, 490, 510)),
         ('Gamma', (250, 2), (520, 480, 520)), ('Gamma', ('250.5', 2), (520, 480, 520)), ('Gamma', (4000, '.5'), (2040, 1950, 2050))]
BELOW = [('Student t', (499,), (2, -1, 1)), ('Student t', ('2.5',), (2, -1, 1)), ('Student t', ('499.49',), (2, -1, 1)), ('Chi-square', (499,), (553, 480, 530)), ('Chi-square', (1,), ('3.84', 1, 2)),
         ('Chi-square', ('7.3',), (9, 5, 9)), ('F', (499, 499), ('1.1', '.9', '1.1')), ('F', (10, 15), ('2.5', '.5', 2)), ('F', ('2.5', 9), ('2.5', '.5', 2)), ('Poisson', (5,), (3, 2, 8)), ('Poisson', (180,), (190, 170, 248)),
         ('Erlang', (249, 1), (260, 240, 260)), ('Erlang', (3, 1), (2, 0, 3)), ('Gamma', ('249.5', 2), (520, 480, 520)), ('Gamma', ('2.5', 2), (4, 0, 5)), ('Gamma', ('.7', 2), (4, 0, 5))]
def truth(fam, ask, par, xs):
    f = lambda x: CDF[fam](m_(D(str(x))), *(m_(D(str(p))) for p in par))
    if ask == 'c': return f(xs[0])
    if ask == 'u': return 1 - f(xs[0])
    return f(xs[2]) - f(xs[1] - 1 if fam == 'Poisson' else xs[1])
for fam, par, xs in ABOVE:
    for ask in 'cubq':
        nums = par + ((xs[1], xs[2]) if ask == 'b' else ('.95',) if ask == 'q' else (xs[0],))
        old = fails(lambda: statdist(SOLD, fam, ask, nums)); check('STATDIST 1b stops', old or (fam == 'Poisson' and ask == 'q' and par[0] < 249), (fam, par, ask))
        for H in (80, 64):
            c = statdist(SNEW, fam, ask, nums, H); t = shown(c)
            if ask == 'q':
                # the answer is left in the text rounded; judge the unrounded one by a second run
                q = c.st[-1]; check('STATDIST 1c names an answer', '0.95' in q, q)
            else: check('STATDIST 1c', t.endswith(p4(truth(fam, ask, par, xs))), (fam, par, ask, t, p4(truth(fam, ask, par, xs))))
            fam == 'Poisson' or check('STATDIST 1c draws a curve', len(shape(c)) > 8, (fam, par, ask, sorted(shape(c))))
for fam, par, xs in BELOW:
    for ask in 'cubq':
        nums = par + ((xs[1], xs[2]) if ask == 'b' else ('.95',) if ask == 'q' else (xs[0],))
        n, o = statdist(SNEW, fam, ask, nums), statdist(SOLD, fam, ask, nums)
        check('STATDIST: the same words below the limit', text(n) == text(o) and n.st == o.st, (fam, par, ask))
        fam == 'Poisson' or check('STATDIST 1c draws a curve', len(shape(n)) > 8, (fam, par, ask))
        # the old picture was already flat for the biggest of these (chi-square and F with 499 df, Gamma with k = 249.5)
        flat_before = fam != 'Poisson' and len(shape(o)) <= 4; check('STATDIST 1b: flat only for big df', not flat_before or float(par[0]) > 249, (fam, par))
        if not flat_before: check('STATDIST: the same picture below the limit', drawn(n) == drawn(o), (fam, par, ask))
# the picture: with beta 1b's densities the numbers leave the calculator's range and the curve is a flat line
src = open(os.path.join(HERE, '..', 'source', 'STATDIST_beta1c.txt'), encoding='ascii').read()
for fam, par, xs, a, b in (('Chi-square', (500,), (553, 480, 530), 'x p1 / LN * x p1 - 2. / - EXP', 'x LN * x 2. / - EXP'), ('F', (500, 500), ('1.1', '.9', '1.1'), 'p2 + p1 p2 + / LN * - EXP', 'p2 + LN * - EXP'),
                           ('Erlang', (400, 1), (420, 380, 420), 'x p2 * p1 / LN * p2 x * p1 - - EXP', 'x LN * p2 x * - EXP'), ('Gamma', (250, 2), (520, 480, 520), 'x p2 / p1 / LN * x p2 / p1 - - EXP', 'x LN * x p2 / - EXP')):
    assert src.count(a) == 1; c = statdist(compile_rpl(src.replace(a, b))[0], fam, 'c', par + (xs[0],)); check('the old density draws no curve', len(shape(c)) <= 4, (fam, sorted(shape(c))))
# a percentile looks 5 SDs above the mean, so for Poisson the old stop came earlier: at a rate of about 182
check('STATDIST 1b stops: Poisson percentile, rate 182', fails(lambda: statdist(SOLD, 'Poisson', 'q', (182, '.95'))))
check('STATDIST 1b runs: Poisson percentile, rate 181', not fails(lambda: statdist(SOLD, 'Poisson', 'q', (181, '.95'))))
# the percentiles themselves, from the helper's own arithmetic
for fam, par, ask in ((f, p, 'q') for f, p, _ in ABOVE):
    for P in ('.01', '.5', '.975'):
        c = statdist(SNEW, fam, 'q', par + (P,)); r = c.st[-1]; x = m_(D(re.match(r'^[xk] = (-?[\d.,]+)', r).group(1).replace(',', ''))); f = lambda y: CDF[fam](y, *(m_(D(str(p))) for p in par)); P_ = m_(D(P))
        if fam == 'Poisson': check('Poisson percentile', f(x) >= P_ and (x == 0 or f(x - 1) < P_), (par, P, r))
        else:
            # nf shows fewer decimals for bigger numbers; the answer must be right to the last one shown
            u = mpf('.51') if abs(x) >= 1000 else mpf('.051') if abs(x) >= 100 else mpf('.0051') if abs(x) >= 10 else mpf('.00051') if abs(x) >= 1 else mpf('.000051')
            check('percentile', f(x - u) <= P_ <= f(x + u), (fam, par, P, r))


def ttest(prog, tt, hy, nums, H=80):
    k = [['One sample', 'Two, SDs equal', 'Two, SDs differ'][tt - 1], ['Not equal to ', 'Less than ', 'More than '][hy - 1] + ('mu' if tt == 1 else 'm2'), real(*nums, '.05'), 'F1', 'F6']
    c = run(prog, k, height=H); assert not k; return c
def tdf(tt, a):
    a = [m_(D(str(i))) for i in a]
    if tt == 1: m, sd, n, mu = a; return (m - mu) / (sd / mpmath.sqrt(n)), n - 1
    m1, m2, s1, s2, n1, n2 = a; u, w = s1 ** 2 / n1, s2 ** 2 / n2
    if tt == 2: v = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2); return (m1 - m2) / mpmath.sqrt(v * (1 / n1 + 1 / n2)), n1 + n2 - 2
    return (m1 - m2) / mpmath.sqrt(u + w), (u + w) ** 2 / (u ** 2 / (n1 - 1) + w ** 2 / (n2 - 1))
T_ABOVE = [(1, ('52.3', '4.1', 501, '51.9')), (1, ('100.2', 15, 5000, 100)), (1, (99, 15, 900, 100)), (2, (10, '10.2', 2, 2, 251, 251)), (2, ('10.3', 10, 2, 3, 300, 400)),
           (3, (10, '10.3', 2, '2.5', 300, 280)), (3, ('10.3', 10, 1, 4, 900, 900)), (3, (10, '10.1', 1, '1.02', 251, 251))]
T_BELOW = [(1, ('52.3', '4.1', 500, '51.9')), (1, ('52.3', '4.1', 12, 50)), (2, (10, '10.2', 2, 2, 251, 250)), (2, ('25.1', '22.4', '3.2', '3.8', 10, 12)),
           (3, ('25.1', '22.4', '3.2', '3.8', 10, 12)), (3, (20, 9, 2, 5, 4, 3)), (3, (10, '10.3', 2, '2.5', 200, 280))]
for tt, a in T_ABOVE + T_BELOW:
    t, v = tdf(tt, a); check('TTEST: the case is on its side of the limit', (v >= 499.5) == ((tt, a) in T_ABOVE), (a, v))
    for hy in (1, 2, 3):
        p = [2 * Qt(v, abs(t)), Qt(v, -t), Qt(v, t)][hy - 1]
        for H in (80, 64):
            n = ttest(TNEW, tt, hy, a, H); w = 'p ' + p4(p)
            check('TTEST 2b', w in n.st[-1], (tt, hy, a, n.st[-1], w)); check('TTEST: decision', any(('so REJECT' if p < .05 else 'DO NOT') in ' '.join(x[2] for x in pg) for pg in [sum((i for i in text(n)[1:]), [])]), (tt, hy, a))
            if (tt, a) in T_BELOW: o = ttest(TOLD, tt, hy, a, H); check('TTEST: the same words below the limit', text(n) == text(o) and n.st == o.st, a)
        if (tt, a) in T_ABOVE: check('TTEST 2a stops', fails(lambda: ttest(TOLD, tt, hy, a)), a)

print('largest differences from the exact areas:')
for k, (e, g) in worst.items(): print(f'  {k:22s} {e:.1e}')
print(f'{ok} checks passed, {bad} failed')
sys.exit(bad > 0)
