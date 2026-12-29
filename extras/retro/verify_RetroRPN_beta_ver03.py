#!/usr/bin/env python3
"""verify_RetroRPN_beta_ver03.py -- checks of RetroRPN beta ver03 in the PC runner (tools/ppl_run_v3e.py with the device facts of prime_facts_v1.py).

    HPKIT=/path/to/hp-prime-kit python3 extras/retro/verify_RetroRPN_beta_ver03.py

A  the numbers, against mpmath, exact whole numbers and round trips        D  numbers as text: they fit, they read back, a small one never shows as 0
B  the stack, UNDO and the data, against a calculator written in Python    E  every screen of the random sessions: inside the glass, no letter without dots
C  typing a number, against the same                                       F  every refusal, and the stack unchanged after it; help; the file itself"""
import decimal, math, os, random, re, subprocess, sys
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path[:0] = [os.path.join(REPO, 'tools'), os.path.join(HERE, 'build')]
import ppl_run_v3e as R, prime_facts_v1 as PF, font57 as T
PF.apply(); mp.mp.dps = 40
FILE = os.path.join(HERE, 'RetroRPN_beta_ver03.txt'); SRC = open(FILE, encoding='utf-8').read()
good = bad = 0


def ok(what, cond, note=''):
    global good, bad
    if cond: good += 1
    else: bad += 1
    print(('  ok    ' if cond else '  FAIL  ') + what + ('' if cond else '   ' + str(note)[:400]), flush=True)


class H(R.Harness):
    """the runner, with every text kept where rtTx (small letters) and rtBigTx (large ones) draw it"""
    def __init__(s, **k): R.Harness.__init__(s, [FILE], **k); s.rec = []; s.base = []; s.frames = []; s.std_device = True     # numbers as StdProbe beta 1 showed them
    def call(s, name, *a):
        n = name.lower()
        if n in ('rttx', 'rtbigtx'): s.rec.append((n[2:],) + a)
        if n in ('rtbase', 'rtdraw', 'rtpage'):
            keep = s.rec; s.rec = []; r = R.Harness.call(s, name, *a); got, s.rec = s.rec, keep
            if n == 'rtbase': s.base = got
            else: s.frames.append((n, (s.base if n == 'rtdraw' else []) + got))
            return r
        return R.Harness.call(s, name, *a)


h = H(); h.call('rtInit'); G = h.globals_


def do(op, *stack, deg=1):
    "operation op on a stack (level 1 last) -> ('v', value) or ('no', message); the stack is checked in both cases"
    st = [float(x) for x in reversed(stack)]; G['rtS'] = [777.0] * 0 + list(st); G['rtEd'] = 0.0; G['rtE'] = ''; G['rtA'] = float(deg); G['rtN1'] = G['rtN2'] = ''
    r = h.call('rtDo', float(op)); k = int(h.call('rtNeed', float(op)))
    if r == 1: assert G['rtS'][1:] == st[k:], (op, stack); return 'v', G['rtS'][0]
    assert G['rtS'] == st, (op, stack); return 'no', (G['rtN1'] + ' ' + G['rtN2']).strip()


def near(a, b, t=1e-11): return abs(mp.mpf(a) - mp.mpf(b)) <= t * max(abs(mp.mpf(b)), mp.mpf('1e-300'))


def many(what, cases, t=1e-11):
    miss = []
    for op, st, want, *deg in cases:
        a = do(op, *st, deg=deg[0] if deg else 1)
        if a[0] != 'v' or not near(a[1], want, t): miss.append((op, st, a, mp.nstr(mp.mpf(want), 15)))
    ok('%s: %d cases' % (what, len(cases)), not miss, miss[:3])


rng = random.Random(57); U = lambda a=1e6: rng.choice((-1, 1)) * round(rng.uniform(0, a), rng.randint(0, 6)); M = mp.mpf
print('A. the numbers')
many('+, -, x, /, percent, percent change, MOD, square, 1/x, change of sign, absolute value, whole part', [(op, (y, x), f(M(y), M(x))) for _ in range(150) for y, x in [(U() or 1, U() or 2)] for op, f in (
    (1, lambda y, x: y + x), (2, lambda y, x: y - x), (3, lambda y, x: y * x), (4, lambda y, x: y / x), (41, lambda y, x: y * x / 100), (42, lambda y, x: 100 * (x - y) / y), (8, lambda y, x: x * x), (6, lambda y, x: 1 / x),
    (19, lambda y, x: -x), (20, lambda y, x: abs(x)), (44, lambda y, x: mp.floor(x) if x >= 0 else mp.ceil(x)))], 1e-9)
b = [(y, x) for y, x in [(17, 5), (-17, 5), (17, -5), (5.5, 2), (-0.5, 3), (10, 2.5)] if do(43, y, x) != ('v', float(M(y) - M(x) * mp.floor(M(y) / M(x))))]; ok('MOD takes the sign of its divisor: 6 cases', not b, b)
def dev(n, data):
    G['rtX'] = [float(v) for v in data]; r = h.call('rtStat', float(n)); G['rtX'] = []; return ('v', r[1]) if r[0] == 1 else ('no', r[1] + ' ' + r[2])
b = [(y, x) for y, x in [(1e15, 7), (1e12, 7), (-1e15, 7), (1e22, 9), (1e22, 360)] if do(43, y, x) != ('v', float(int(y) % x))]; ok('MOD of large whole numbers is exact: 5 cases', not b, b)
b = [(y, x) for y, x, w in [(.3, .1, 0), (1e20, .7, .6), (.0375, .0125, 0), (-.3, .2, .1), (.7, -.2, -.1)] if do(43, y, x) != ('v', float(w))]; ok('MOD of numbers with decimals, as on the calculator: 5 cases', not b, b)
b = [(d, dev(64, d)) for d in [(1e-300, 2e-300), (3e-299, 5e-299, 9e-299), (1e300, 2e300), (-4e299, 8e299, 1e298), (1e-170, 1.5e-170)] if not (lambda r: r[0] == 'v' and near(r[1] * 10 ** -math.floor(math.log10(max(map(abs, d)))), mp.sqrt(sum((M(v) - sum(map(M, d)) / len(d)) ** 2 for v in d) / (len(d) - 1)) * mp.mpf(10) ** -math.floor(math.log10(max(map(abs, d)))), 1e-9))(dev(64, d))]
ok('SD of very small and of very large data (beta ver01 gave 0, or a wrong number): 5 cases', not b, b)
import stat12_model as S12
b, back = S12.compare(4000, 7); ok('total, mean, SD and median of 4,000 random sets over the whole range, in a model of the Prime\'s 12 digits: beta ver03 is never wrong, and never farther off than beta ver01 was', not b and not back, (b, back[:2]))
many('powers, whole and broken, of positive numbers', [(5, (y, x), M(y) ** M(x)) for _ in range(300) for y, x in [(abs(U(500)) or 1, U(30))] if abs(x * math.log10(y)) < 290])
many('powers of negative numbers', [(5, (-y, n), M(-y) ** n) for y in (2, 3.5, 10, 0.25) for n in range(-9, 10)])
many('roots: the x-th root of y, and odd roots of negative numbers', [(22, (y, n), mp.root(M(y), n)) for y in (2, 27, 1000, 0.5) for n in (1, 2, 3, 5, 10)] + [(22, (-y, n), -mp.root(M(y), n)) for y in (8, 27, 1000) for n in (1, 3, 5)])
many('square root, LN, LOG, e^x, 10^x', [(op, (x,), f(M(x))) for _ in range(200) for x in [abs(U(600)) or 1] for op, f in ((7, mp.sqrt), (15, mp.log), (17, mp.log10), (16, mp.exp), (18, lambda x: M(10) ** x)) if not (op == 18 and x > 300)])
rad = lambda d: M(d) * mp.pi / 180
many('SIN, COS, TAN in degrees', [(op, (d,), f(rad(d)), 1) for _ in range(300) for d in [U(720)] for op, f in ((9, mp.sin), (10, mp.cos), (11, mp.tan)) if min(d % 90, 90 - d % 90) > .01], 2e-9)
ex = [(9, 30, .5), (9, 150, .5), (9, 210, -.5), (10, 60, .5), (10, 90, 0), (10, 270, 0), (10, -90, 0), (9, 180, 0), (9, 0, 0), (9, 90, 1), (11, 45, 1), (11, 135, -1), (11, 180, 0), (10, 0, 1), (10, 180, -1), (9, 36000030, .5), (9, -30, -.5)]
b = [z for z in ex if do(z[0], z[1]) != ('v', z[2])]; ok('SIN 30 is 0.5 exactly, and 16 others like it', not b, b)
many('SIN, COS, TAN in radians', [(op, (x,), f(M(x)), 0) for _ in range(200) for x in [U(20)] for op, f in ((9, mp.sin), (10, mp.cos), (11, mp.tan))], 1e-9)
many('ASIN, ACOS, ATAN in degrees and in radians', [(op, (x,), f(M(x)) * (180 / mp.pi if d else 1), d) for _ in range(150) for x in [round(rng.uniform(-1, 1), 6)] for d in (0, 1) for op, f in ((12, mp.asin), (13, mp.acos), (14, mp.atan))], 6e-11)
b = [z for z in ((12, .5, 30), (13, .5, 60), (14, 1, 45), (12, 1, 90), (12, -1, -90), (13, 1, 0), (13, -1, 180), (14, 0, 0)) if do(z[0], z[1]) != ('v', z[2])]; ok('ASIN 0.5 is 30 exactly, and 7 others like it', not b, b)
many('nCr and nPr, against exact whole numbers', [(op, (n, k), f(n, k)) for _ in range(300) for n in [rng.choice((rng.randint(0, 60), rng.randint(0, 900)))] for k in [rng.randint(0, n)] for op, f in ((51, math.comb), (52, math.perm)) if 0 < f(n, k) < 10 ** 300], 1e-10)
many('nCr with a large n', [(51, (n, k), math.comb(n, k)) for n, k in ((1000000, 3), (1000000, 0), (1000000, 1000000), (1000000, 40), (99999, 60), (52, 5), (49, 6), (100, 50))], 1e-10)
many('x! from 0 to 170', [(53, (n,), math.factorial(n)) for n in range(171)], 1e-12)
Q = lambda z: mp.erfc(M(z) / mp.sqrt(2)) / 2
tsf = lambda d, t: mp.betainc(M(d) / 2, M(1) / 2, 0, M(d) / (M(d) + M(t) ** 2), regularized=True) / 2 if t >= 0 else 1 - tsf(d, -t)
csf = lambda d, x: mp.gammainc(M(d) / 2, M(x) / 2, regularized=True)
fsf = lambda a, c, f: mp.betainc(M(c) / 2, M(a) / 2, 0, M(c) / (M(c) + M(a) * M(f)), regularized=True)
Z = [round(rng.uniform(-6, 12), 4) for _ in range(120)] + [0, 1.96, 30]
many('the area above z', [(81, (z,), Q(z)) for z in Z], 1e-9)
many('the area above t', [(82, (d, t), tsf(d, t)) for _ in range(200) for d, t in [(rng.choice((1, 2, 3, 9, 30, rng.randint(1, 2000))), round(rng.uniform(-6, 12), 4))]], 1e-8)
many('the area above chi-square, df to 1,000', [(83, (d, x), csf(d, x)) for _ in range(160) for d in [rng.choice((1, 2, 3, 9, 30, rng.randint(1, 1000)))] for x in [round(d * rng.uniform(0.2, 3) + rng.uniform(0, 30), 3)] if x <= 1400], 1e-9)
many('the area above F', [(84, (a, c, f), fsf(a, c, f)) for _ in range(160) for a, c, f in [(rng.randint(1, 60), rng.randint(1, 400), round(rng.uniform(0.05, 9), 4))]], 1e-8)
P = [1e-6, .0001, .001, .005, .01, .025, .05, .1, .25, .5, .75, .9, .95, .975, .99, .999, .999999]; b = []
for p in P:
    a = do(85, p); b += [] if near(Q(a[1]), p, 1e-8) else [(p, a)]
    for d in (1, 2, 5, 9, 30, 200): a = do(86, d, p); b += [] if near(tsf(d, a[1]), p, 1e-7) else [('t', d, p, a)]
    for d in (1, 2, 5, 9, 30, 200): a = do(87, d, p); b += [] if near(csf(d, a[1]), p, 1e-7) else [('chi2', d, p, a)]
    for d, e in ((1, 5), (2, 33), (5, 1), (10, 10), (3, 200)): a = do(88, d, e, p); b += [] if near(fsf(d, e, a[1]), p, 1e-7) else [('F', d, e, p, a)]
ok('INV: %d values, each with its area worked out again by mpmath' % (len(P) * 18), not b, b[:3])
b = []
for _ in range(250):
    X = [U(rng.choice((10, 1000, 1e6))) for _ in range(rng.randint(1, 40))]; G['rtX'] = [float(x) for x in X]; m = sum(map(M, X)) / len(X); s = sorted(X); k = len(X)
    want = {63: m, 65: m * k, 66: M(s[k // 2]) if k % 2 else (M(s[k // 2 - 1]) + M(s[k // 2])) / 2, 67: s[0], 68: s[-1]}
    if k > 1: want[64] = mp.sqrt(sum((M(x) - m) ** 2 for x in X) / (k - 1))
    for op, w in want.items():
        a = do(op)
        if a[0] != 'v' or abs(M(a[1]) - M(w)) > 1e-9 * max(1, abs(M(w)), max(map(abs, X))): b.append((op, X[:6], a, mp.nstr(M(w), 14)))
G['rtX'] = [1000000001.0, 1000000002.0, 1000000003.0]; a = do(64); ok('mean, SD, median, smallest, largest, total: 250 sets of data', not b, b[:2]); ok('the SD of 1,000,000,001, ...02, ...03 is 1', a == ('v', 1.0), a); G['rtX'] = []

print('B and C. the stack and the typing, against a calculator written in Python')
K = dict(zip('0123456789', (47, 42, 43, 44, 37, 38, 39, 32, 33, 34))); INV = {v: k for k, v in K.items()}


class Calc:
    """the calculator as its help pages describe it: a stack, a number being typed, UNDO, the last number, pages of soft keys, data"""
    def __init__(c): c.s = []; c.t = None; c.u = None; c.l = None; c.x = []; c.p = 'main'; c.sh = False; c.clr = False; c.deg = True; c.f = 1; c.d = 4; c.stop = False; c.big = False
    def keep(c): c.u = (list(c.s), list(c.x))
    def enter(c):
        if c.t in (None, '', '-'): c.t = None; return True
        t = c.t + ('0' if c.t[-1] in 'E-' else '')
        if len(c.s) >= 99 or math.isinf(float(t)): return False      # the runner's numbers end at 1.8E308, the Prime's at 9.99E499
        c.keep(); c.s.insert(0, float(t)); c.t = None; return True
    def type(c, ch):
        t = c.t or ''; c.t = t
        if ch == '-':
            if 'E' in t: a, e = t.split('E'); c.t = a + 'E' + (e[1:] if e[:1] == '-' else '-' + e)
            elif t: c.t = t[1:] if t[0] == '-' else '-' + t
        elif ch == 'E': c.t = t if 'E' in t else (t if t not in ('', '-') else t + '1') + 'E'
        elif ch == '.': c.t = t if 'E' in t or '.' in t else (t if t not in ('', '-') else t + '0') + '.'
        elif 'E' in t: c.t = t + ch if len(t.split('E')[1].lstrip('-')) < 3 else t
        elif len(re.sub('[-.]', '', t).lstrip('0')) < 12 and len(t) < 20: c.t = {'0': '', '-0': '-'}.get(t, t) + ch
    def op(c, n, f):
        if not c.enter(): return
        if len(c.s) < n or (n == 0 and len(c.s) >= 99): return
        a = c.s[:n]
        try: v = f(*reversed(a))
        except OverflowError: c.big = True; return            # past 1.8E308, where the runner's numbers end and the Prime's do not
        except (ValueError, ZeroDivisionError): return
        c.keep(); c.l = a[0] if a else c.l; c.s = [v] + c.s[n:]
    def move(c, what):
        if what == 'undo':
            c.t = None
            if c.u: (s, x), _ = c.u, c.keep(); c.s, c.x = s, x
            return
        if not c.enter(): return
        n = len(c.s)
        if what == 'last':
            if c.l is not None and n < 99: c.keep(); c.s.insert(0, c.l)
            return
        if n < {'drop': 1, 'dup': 1, 'clear': 1}.get(what, 2) or (n >= 99 and what in ('over', 'dup')): return
        c.keep(); s = c.s
        c.s = {'swap': lambda: [s[1], s[0]] + s[2:], 'drop': lambda: s[1:], 'roll': lambda: s[1:] + s[:1], 'back': lambda: s[-1:] + s[:-1], 'over': lambda: [s[1]] + s, 'dup': lambda: s[:1] + s, 'clear': lambda: []}[what]()
    def data(c, what, again=False):
        if not c.enter(): return
        if what == '+':
            if c.s: c.keep(); c.x.append(c.s[0]); c.s = c.s[1:]
        elif what == '-':
            if c.x and len(c.s) < 99: c.keep(); c.s.insert(0, c.x[-1]); c.x = c.x[:-1]
        elif c.x:
            if again: c.keep(); c.x = []
            else: c.clr = True
    def stat(c, f, least=1):
        def g():
            if len(c.x) < least: raise ValueError
            return f(c.x)
        c.op(0, g)
    def mode(c, f):
        if c.t in (None, ''): return
        v = float(c.t) if 'E' not in c.t and c.t != '-' else -1
        if v == int(v) and 0 <= v <= 11: c.f, c.d, c.t = f, int(v), None


def cp(y, x):
    if y == 0 and x <= 0: raise ValueError
    if y < 0 and x != int(x): raise ValueError
    if y != 0 and x * math.log10(abs(y)) <= -300: return 0.0
    return float(y) ** x
def croot(y, x):
    if x == 0: raise ValueError
    if y < 0 and x == int(x) and int(x) % 2: return -cp(-y, 1 / x)
    return cp(y, 1 / x)
def cdiv(y, x): return y / x
def cln(f):
    def g(x):
        if x <= 0: raise ValueError
        return f(x)
    return g
def whole(v, a, b): return a <= v <= b and v == int(v)
def cnt(f):
    def g(n, r):
        if not whole(n, 0, 1000000) or not whole(r, 0, n): raise ValueError
        return float(f(int(n), int(r)))
    return g
def cfact(x):
    if not whole(x, 0, 170): raise ValueError
    return float(math.factorial(int(x)))
def trig(f):
    def g(c):
        def k(x):
            if not c.deg: return f(x)
            d = dmod(x, 360)
            if f is math.tan and d in (90, 270): raise ValueError
            if (f is math.cos and d in (90, 270)) or (f is not math.cos and d in (0, 180)): return 0.0
            v = f(math.radians(d)); return float('%.10e' % v)
        return k
    return g


def dmod(y, x):
    "y MOD x on 12 decimal digits, as the calculator does it (EdgeProbe beta 1, 26 Dec 2026)"
    if not x: raise ZeroDivisionError
    with decimal.localcontext() as z:
        z.prec = 400; y, x = decimal.Decimal('%.11e' % y), decimal.Decimal('%.11e' % x); r = y % x        # the sign of y; the calculator has the sign of x
        return float(r + x if r and (r < 0) != (x < 0) else r)


def press(c, k):
    "one key of the keyboard (a number) or one soft key ('F1' ...)"
    clr, c.clr = c.clr, False
    if isinstance(k, str):
        n = int(k[1]); c.sh = False; p = c.p
        if p == 'main': c.p = ('stk', 'math', 'prob', 'stat', 'mode', 'help')[n - 1]
        elif n == 6: c.p = {'more': 'stat', 'tail': 'prob', 'inv': 'prob'}.get(p, 'main')
        elif p == 'stk': c.move(('swap', 'drop', 'roll', 'over', 'undo')[n - 1])
        elif p == 'math': (lambda: c.op(2, lambda y, x: y * x / 100), lambda: c.op(2, lambda y, x: 100 * (x - y) / y), lambda: c.op(2, dmod), lambda: c.op(1, lambda x: float(math.trunc(x))),
                           lambda: c.op(1, lambda x: x if c.f == 1 or x == 0 else round(x, c.d) if c.f == 2 else float('%.*e' % (c.d, x))))[n - 1]()
        elif p == 'prob':
            if n == 5: c.p = 'tail'
            elif n == 1: c.op(2, cnt(math.comb))
            elif n == 2: c.op(2, cnt(math.perm))
            elif n == 3: c.op(1, cfact)
        elif p == 'stat':
            if n == 5: c.p = 'more'
            elif n < 3: c.data('+-'[n - 1])
            elif n == 3: c.stat(lambda x: sum(x) / len(x))
            else: c.stat(lambda x: math.sqrt(sum((v - sum(x) / len(x)) ** 2 for v in x) / (len(x) - 1)), 2)
        elif p == 'more':
            if n == 5: c.data('clear', clr)
            else: c.stat((sum, lambda x: (sorted(x)[(len(x) - 1) // 2] + sorted(x)[len(x) // 2]) / 2, min, max)[n - 1])
        elif p == 'mode':
            if n == 1: c.f = 1
            elif n == 5: c.deg = not c.deg
            else: c.mode(n)
        return
    sh, c.sh = c.sh, False
    if k == 41: c.sh = not sh; return
    if not sh:
        if k in INV: return c.type(INV[k])
        if k in (48, 31): return c.type('.' if k == 48 else 'E')
        if k == 27: return c.type('-') if c.t else c.op(1, lambda x: -x)
        two = {50: lambda y, x: y + x, 45: lambda y, x: y - x, 40: lambda y, x: y * x, 35: cdiv, 20: cp}
        one = {21: trig(math.sin)(c), 22: trig(math.cos)(c), 23: trig(math.tan)(c), 24: cln(math.log), 25: cln(math.log10), 26: lambda x: x * x}
        if k in two: return c.op(2, two[k])
        if k in one: return c.op(1, one[k])
        if k == 4:
            if c.t is not None: c.t = None
            elif c.p != 'main': c.p = {'more': 'stat', 'tail': 'prob', 'inv': 'prob'}.get(c.p, 'main')
            else: c.stop = True
            return
    else:
        one = {35: lambda x: 1 / x, 24: lambda x: math.exp(x) if x > -690 else 0.0, 25: lambda x: cp(10, x), 26: math.sqrt, 27: abs, 34: cfact}
        arc = {21: math.asin, 22: math.acos, 23: math.atan}
        if k in arc: return c.op(1, lambda x: (lambda v: float('%.10e' % math.degrees(v)) if c.deg else v)(arc[k](x)))
        if k == 20: return c.op(2, croot)
        if k in one: return c.op(1, one[k])
        if k == 44: return c.op(0, lambda: 3.14159265359)
        if k == 50: return c.move('last')
        if k == 4: c.t = None; return c.move('clear')
        return                                             # after Shift, any other key is no input
    if k in (30, 49, 29):
        if c.t: c.enter()
        elif k == 30: c.move('dup')
    elif k == 19:
        if c.t is not None: c.t = c.t[:-1] or None; c.t = None if c.t == '-' else c.t
        else: c.move('drop')
    elif k in (7, 8): c.move('swap')
    elif k == 12: c.move('roll')
    elif k == 2: c.move('back')
    elif k == 13: c.p = 'main'


def session(keys, **kw):
    "-> what the program left, and the runner; a soft key is tapped anywhere on its drawing, 48 pixels by 19"
    g = H(idle_key=4, **kw); q = random.Random(len(keys))
    for k in keys: g.tap(8 + 51 * (int(k[1]) - 1) + q.randint(0, 48), q.randint(213, 231)) if isinstance(k, str) else g.press(k)
    g.execute('RetroRPN()'); return g


same = lambda a, b: len(a) == len(b) and all(x == y or abs(x - y) <= 1e-9 * max(abs(x), abs(y)) + 1e-300 for x, y in zip(a, b))
b = []; texts = {}; big = set(); lost = 0; NS = int(os.environ.get('SESSIONS', 700))
for seed in ([int(z) for z in os.environ['SEEDS'].split(',')] if 'SEEDS' in os.environ else range(NS)):
    q = random.Random(seed); keys = []; c = Calc()
    for _ in range(q.randint(5, 60)):
        z = q.random()
        if z < .46: k = q.choice([K[d] for d in '0123456789'] * 3 + [48] * 4 + [31, 27, 27])
        elif z < .60: k = 30
        elif z < .76: k = q.choice((50, 45, 40, 35, 50, 45, 40, 35, 26, 27, 20, 21, 22, 23, 24, 25))
        elif z < .84: k = q.choice((19, 7, 8, 2, 12, 13, 49, 29, 4, 41, 41, 41, 41))
        else: k = 'F%d' % q.randint(1, 6)
        # the pages that a run in Python does not follow: help (its own test), RAND, the tails (A), and a program that ends early
        if isinstance(k, str) and (c.p == 'main' and k == 'F6' or c.p == 'prob' and k in ('F4', 'F5')): continue
        d = Calc(); d.__dict__.update({a: (list(v) if isinstance(v, list) else v) for a, v in c.__dict__.items()}); press(d, k)
        if d.stop or d.big or (d.s and any(abs(v) > 1e140 or (v and abs(v) < 1e-140) for v in d.s[:2])): continue
        c = d; keys.append(k)
    g = session(keys, home_minus=bool(seed % 2)); left = g.globals_['RPN_STK']
    # the Esc keys that end the session: a typed number is thrown away, and Esc after Shift clears the stack
    while not c.stop: press(c, 4)
    if not same(left, c.s) or not same(g.globals_['rtX'], c.x) or [z for z in g.warnings if 'no DRAWMENU' not in z]: b.append((seed, keys[-14:], left[:4], c.s[:4], g.globals_['rtX'][:3], c.x[:3], g.warnings[:1]))
    for kind, f in g.frames:
        for z in f: (texts if z[0] == 'tx' else {}).setdefault((z[1], z[2], z[3]), z[4] if len(z) > 4 else 0); big.add(z[1:]) if z[0] == 'bigtx' else None
ok('%d random sessions of up to 60 keys: the same stack and the same data as the calculator in Python, and no warning' % NS, not b, b[:2])
c0 = 0; b = []
for seed in range(4000):
    q = random.Random(seed); c = Calc(); G['rtEd'] = 0.0; G['rtE'] = ''; G['rtS'] = []; G['rtN1'] = ''
    for _ in range(q.randint(1, 26)):
        ch = q.choice('0123456789' * 3 + '.....EE--00000'); c.type(ch); h.call('rtType', ch)
    if (c.t or '') != G['rtE']: b.append((seed, c.t, G['rtE']))
    h.call('rtEnd'); c.enter()
    if not same(G['rtS'], c.s): b.append((seed, G['rtS'], c.s))
ok('4,000 numbers typed at random, with points, powers and signs anywhere: the same text and the same number', not b, b[:3])

print('D. numbers as text')
wid = lambda s: sum(9 if ch in '.,' else 18 for ch in s); 

def eng(v, d):
    "v in engineering form with d + 1 digits, a tie away from 0, as EngProbe beta 1 showed the Prime's"
    D = decimal.Decimal; x = D('%.11e' % v); x = x.quantize(D(1).scaleb(x.adjusted() - d), decimal.ROUND_HALF_UP); e = x.adjusted(); return '%.*f\u1d07%d' % (max(0, d - e % 3), x.scaleb(-(e - e % 3)), e - e % 3)


rd = lambda s: M(s.replace(',', '').replace('\u2212', '-').replace('\u1d07', 'E')); b = []; n = 0
for _ in range(6000):
    e = rng.choice((0, 0, 0, 1, 3, 6, 9, 11, 12, 15, -1, -2, -4, -8, -12, 40, -40, 120, -120)); v = float('%.11e' % (rng.choice((-1, 1)) * rng.uniform(1, 10) * 10.0 ** e)); v = rng.choice((v, v, float(round(v)) if abs(v) < 1e12 else v))
    f, d = rng.randint(1, 4), rng.randint(0, 11); G['rtF'], G['rtD'] = float(f), float(d); s = h.call('rtNum', v, 270.0); n += 1
    x = rd(s) if s else None; m = re.match(r'[-\u2212]?[\d,]+(?:\.(\d*))?(?:[E\u1d07](.+))?$', s); last = M(10) ** (int((m[2] or '0').replace('\u2212', '-')) - len(m[1] or ''))
    whole_ = re.match(r'[-\u2212]?([\d,]+)', s)[1]
    if f == 4 and v:
        want = next((z for z in (eng(v, k) for k in range(d, -1, -1)) if wid(z) <= 270), None)
        if s.replace('\u2212', '-') != want: b.append((v, 'ENG', d, s, want))
        continue
    if wid(s) > 270 or set(s) - set(T.BIG) or (v and x == 0) or abs(x - M(v)) > last * M('0.50001') or ('E' not in s and '\u1d07' not in s and whole_ != '{:,}'.format(int(whole_.replace(',', '')))): b.append((v, f, d, s))
ok('%d numbers in STD, FIX, SCI and ENG: at most 270 pixels, right to the last digit shown, commas in place, none shown as 0 that is not' % n, not b, b[:4])
G['rtF'] = 1.0; G['rtD'] = 4.0; b = [(v, h.call('rtNum', v, 270.0), w) for v, w in ((7.0, '7'), (0.0, '0'), (1234567.8901, '1,234,567.8901'), (-0.5, '-0.5'), (123456789012.0, '123,456,789,012')) if h.call('rtNum', v, 270.0).replace('\u2212', '-') != w]; ok('five by hand in STD', not b, b)
G['rtF'] = 2.0; b = [(v, h.call('rtNum', v, 270.0), w) for v, w in ((7.0, '7.0000'), (0.0, '0.0000'), (1234567.8901, '1,234,567.8901'), (0.00001234, '1.2340E-5')) if h.call('rtNum', v, 270.0).replace('\u2212', '-').replace('\u1d07', 'E') != w]; ok('four by hand in FIX 4: a number too small for 4 decimals keeps its digits', not b, b); G['rtF'] = 1.0

print('E. the screens of the random sessions')
small = {(t, x, y) for (t, x, y) in texts if t}
b = [z for z in small if set(z[0]) - set(T.CHARS)]; ok('%d different small texts: every letter has its dots' % len(small), not b, b[:4])
b = [z for z in small if not (z[1] >= 8 and z[1] + 12 * len(z[0]) - 1 <= 313 and 18 <= z[2] and z[2] + 15 <= 233)]; ok('  and every text stands inside the glass', not b, b[:4])
b = [z for z in big if z[1] < 12 or z[1] + wid(z[0]) > 311 or z[2] < 18 or z[2] + 22 > 212]; ok('%d different large numbers inside the glass, clear of the soft keys' % len(big), not b, b[:4])
b = [z for z in big if z[2] != 174 and z[1] < 36 + 2]; ok('  and clear of the names of the levels', not b, b[:4])
top = [t for t, x, y in small if y == 22 and x == 12]; ok('the top line (%d different ones) leaves room for the time' % len(top), top and max(len(t) for t in top) <= 16, sorted(top, key=len)[-2:])
G['rtA'], G['rtF'], G['rtD'], G['rtX'] = 0.0, 4.0, 11.0, [1.0] * 999; h.rec = []; h.call('rtTop'); w = [z for z in h.rec if z[0] == 'tx']; ok('  at its longest too: ' + w[0][1], 12 + 12 * len(w[0][1]) + 12 <= w[1][2], w); G['rtA'], G['rtF'], G['rtD'], G['rtX'] = 1.0, 1.0, 4.0, []
b = [z[0] for z in small if z[2] in (171, 179, 189) and len(z[0]) > 25]; small_msgs = sorted({z[0] for z in small if z[2] in (171, 179, 189)}); ok('no message line of more than 25 letters', not b, b[:4])

print('F. refusals, help, and the file')
no = [((4, 5, 0), 'Nothing can be divided by 0.'), ((6, 0), '1 divided by 0 has no value.'), ((7, -4), 'A negative number has no real square root.'), ((5, 0, 0), '0 to that power has no value.'), ((5, 0, -2), '0 to that power has no value.'),
      ((5, -8, .5), 'That power of a negative number is not real.'), ((5, 10, 500), 'The answer is too big: over 9.99E499.'), ((22, 5, 0), 'There is no 0th root.'), ((22, -8, 2), 'That power of a negative number is not real.'),
      ((15, 0), 'LN takes a number above 0.'), ((17, -1), 'LOG takes a number above 0.'), ((16, 1200), 'The answer is too big: over 9.99E499.'), ((18, 500), 'The answer is too big: over 9.99E499.'), ((8, 1e250), 'The answer is too big: over 9.99E499.'),
      ((11, 90), 'TAN of 90 degrees has no value.'), ((11, 1170), 'TAN of 1,170 degrees has no value.'), ((12, 1.5), 'ASIN takes a number from -1 to 1.'), ((13, -1.01), 'ACOS takes a number from -1 to 1.'), ((42, 0, 5), 'A change from 0 has no percent.'), ((43, 5, 0), 'Nothing can be divided by 0.'),
      ((51, 5.5, 2), 'Level 2 holds n: whole, from 0 to 1,000,000.'), ((51, 1000001, 2), 'Level 2 holds n: whole, from 0 to 1,000,000.'), ((51, 5, 6), 'Level 1 holds r: whole, from 0 to n.'), ((52, 5, -1), 'Level 1 holds r: whole, from 0 to n.'), ((51, 2000, 1000), 'The answer is too big: over 9.99E499.'),
      ((52, 1000000, 90), 'The answer is too big: over 9.99E499.'), ((53, 254), 'x! takes a whole number from 0 to 253.'), ((53, 2.5), 'x! takes a whole number from 0 to 253.'), ((53, -1), 'x! takes a whole number from 0 to 253.'),
      ((82, 0, 2), 'Level 2 holds the df, a whole number from 1.'), ((82, 2.5, 2), 'Level 2 holds the df, a whole number from 1.'), ((83, 1001, 2), 'Level 2 holds the df, from 1 to 1,000.'), ((83, 4, -1), '\u03c7\u00b2 goes from 0 to 2,200.'), ((83, 4, 2200.5), '\u03c7\u00b2 goes from 0 to 2,200.'), ((84, 2, 0, 3), 'Levels 3 and 2 hold the two df, whole, from 1.'), ((84, 2, 5, -3), 'F is never negative.'),
      ((85, 0), 'Level 1 holds an area, 0.000001 to 0.999999.'), ((86, 9, 1), 'Level 1 holds an area, 0.000001 to 0.999999.'), ((63,), 'No data yet: type a value and tap \u03a3+.'), ((1, 5), 'That key needs 2 numbers on the stack.'), ((7,), 'That key needs a number on the stack.'), ((84, 1, 2), 'That key needs 3 numbers on the stack.')]
G['rtX'] = []; b = [(z, do(z[0][0], *z[0][1:])) for z in no if do(z[0][0], *z[0][1:]) != ('no', z[1])]; ok('%d refusals, each in its own words, and the stack as it was' % len(no), not b, b[:3])
G['rtX'] = [5.0]; a = do(64); ok('an SD of one value is refused', a == ('no', 'An SD needs 2 values or more.'), a); G['rtX'] = []
g = session([K['9']] * 14); ok('a 13th digit is refused, and the 12 stay', any(z[1] == '12 digits are all that' for _, f in g.frames for z in f if z[0] == 'tx') and any(z[1] == '999,999,999,999' for _, f in g.frames for z in f if z[0] == 'bigtx'))
g = session([K['1'], 31, K['5'], K['0'], K['0'], 30]); ok('1E500 is refused in a sentence', any(z[1] == 'The largest power of ten' for _, f in g.frames for z in f if z[0] == 'tx'))
msg = lambda g: [' '.join(z[1] for z in f if z[0] == 'tx' and z[3] in (171, 189)) for _, f in g.frames]
NV = 'Not a valid RetroRPN input. Help has the keys.'; b = []
for k in (0, 1, 5, 6, 10, 11, 14, 15, 16, 17, 18, 28, 36, 46):
    g = session([K['7'], 30, K['2'], k]); m = msg(g)
    if m.count(NV) != 1 or g.globals_['RPN_STK'] != [7.0]: b.append((k, m[-6:], g.globals_['RPN_STK']))
ok('14 keys that an old calculator would not know: "Not a valid RetroRPN input", and nothing else changes', not b, b[:2]); b = []
for k in list(K.values())[:3] + [30, 19, 7, 12, 2, 13, 48, 31, 45, 40, 0, 5, 49, 9, 3]:
    g = session([K['7'], 30, 41, k]); m = msg(g)
    if m.count(NV) != 1 or g.globals_['RPN_STK'] != [7.0] or [f for n, f in g.frames if n == 'rtpage']: b.append((k, m[-6:], g.globals_['RPN_STK']))
ok('  18 keys with no blue job, after Shift: the same', not b, b[:2])
used = [50, 45, 40, 35, 20, 21, 22, 23, 24, 25, 26, 27, 30, 19, 7, 8, 12, 2, 13, 9, 48, 31, 49, 29] + list(K.values()); b = [k for k in used if NV in msg(session([K['7'], 30, K['2'], k]))]
ok('  and none of the %d keys with a job says it' % len(used), not b, b)
g = session([K['2']] + [30] * 101 + [50]); L = g.globals_['RPN_STK']; ok('the stack stops at 99 numbers, with a message', len(L) == 98 and any(z[1] == 'The stack is full:' for _, f in g.frames for z in f if z[0] == 'tx'), len(L))
pages = lambda g: [f for n, f in g.frames if n == 'rtpage']; g = session([3, 8, 8, 8, 8, 8, 7, 7, 4]); p = pages(g); ok('Help: five pages in a ring, forward and back', [f[1][1] for f in p] == ['1/5', '2/5', '3/5', '4/5', '5/5', '1/5', '5/5', '4/5'], [f[1][1] for f in p])
b = [(z[1], len(z[1])) for f in p for z in f if z[0] == 'tx' and (len(z[1]) > 25 or set(z[1]) - set(T.CHARS) or z[2] + 12 * len(z[1]) > 314)]; ok('  no line of more than 25 letters', not b, b)
g = session(['F6', 'F2', 'F2', 'F1', 'F6', K['8'], 30]); ok('  its soft keys NEXT, PREV and BACK', [f[1][1] for f in pages(g)] == ['1/5', '2/5', '3/5', '2/5'] and g.globals_['RPN_STK'] == [8.0], [f[1][1] for f in pages(g)])
g = session([K['3'], 30, 9, 9, 9, K['4'], 50]); ok('View goes through the three LCDs, and the stack stays', g.globals_['RPN_STK'] == [7.0] and g.globals_['rtLk'] == 1)
g = H(idle_key=4); g.press(K['3'], 30, K['4'], 30); g.execute('RetroRPN()'); g.press(50); r = g.execute('RetroRPN()'); ok('the stack is still there the next time, and level 1 is what the program returns', r == 7.0 and g.globals_['RPN_STK'] == [7.0], r)
g = H(idle_key=4); r = g.execute('RetroRPN()'); ok('with an empty stack it returns a sentence', r == 'RetroRPN: the stack is empty', r)
ok('every letter of the program is one of the typeface of build/font57.py, run by run', all([int(x) for x in G['rtGl'][i]] == (T.runs(ch) or [0]) for i, ch in enumerate(T.CHARS)) and G['rtCh'] == T.CHARS)
for f_ in ('chance', 'share'): ok('no text says "%s"' % f_, not re.search(r'"[^"]*\b%s' % f_, SRC, re.I))
r = subprocess.run([sys.executable, os.path.join(REPO, 'tools', 'case_scan_v3.py'), '--strict', FILE], capture_output=True, text=True); ok('case_scan_v3 --strict', r.returncode == 0, r.stdout[-300:])
NM = {z.strip().upper() for z in open(os.path.join(REPO, 'tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8')}; code = re.sub(r'"[^"]*"', '""', re.sub(r'//.*', '', SRC)); b = sorted(n for n in set(re.findall(r'\b[a-z][A-Za-z0-9_]*\b', code)) if n.upper() in NM)
ok('no name of the program is spelled like one of HP\'s, in any case (taN was a Syntax Error at Check)', not b, b)
b = [n for n, s in re.findall(r'LOCAL ([^;:]*)(;)', code) if n.count(',') > 7]; ok('no LOCAL of more than 8 names', not b, b)
b = [(i, z) for i, z in enumerate(re.sub(r'"[^"]*"', '""', SRC).split('\n'), 1) if any(ord(ch) > 127 for ch in z.split('//')[0])]; ok('the code is plain ASCII outside its texts', not b, b[:2])
ok('the first line and the four Home settings', SRC.startswith('#pragma mode( separator(.,;) integer(h32) )') and 'HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;' in SRC)
r = subprocess.run([sys.executable, os.path.join(HERE, 'build', 'make_retrorpn.py')], capture_output=True, text=True); ok('the build writes this file again, character for character', open(FILE, encoding='utf-8').read() == SRC, r.stdout + r.stderr)
print('\n%d checks passed, %d failed' % (good, bad)); sys.exit(1 if bad else 0)
