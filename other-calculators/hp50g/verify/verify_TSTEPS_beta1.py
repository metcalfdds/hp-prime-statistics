"""Checks of TSTEPS beta 1 (HP 50g) in the PC model rpl_model_v1.py.

    python3 verify_TSTEPS_beta1.py            (about a minute; needs mpmath)
    python3 verify_TSTEPS_beta1.py --pictures (also draws the sample screens; needs Pillow)

This is a test on a PC. No 50g, real or emulated, takes part in it.

The arithmetic is judged by code that shares nothing with the program: Python's
own fractions, mpmath for the p-value, and a small RPN machine that follows the
words on the screen ("Type 22/5, press -") and must end each step with the very
stack that the screen shows.
"""
import os, random, re, sys
from decimal import Decimal as D
from fractions import Fraction as F
from math import isqrt
import mpmath
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rpl_model_v1 import *

SRC = os.path.join(HERE, '..', 'source', 'TSTEPS_beta1.txt')
TEXT = open(sys.argv[sys.argv.index('--file') + 1] if '--file' in sys.argv else SRC, encoding='ascii').read()
ok = bad = 0


def check(name, cond, note=''):
    global ok, bad
    if cond: ok += 1
    else:
        bad += 1; print('FAIL', name, note)
        if bad > 15: print('stopped after 15 failures'); sys.exit(1)


PROG, PARSER = compile_rpl(TEXT)
KEYS = ['NEXT', 'BACK', 'SKIP', 'HELP', 'EXIT']


def body(g, H=80):
    "the lines of a page without its soft keys, and the soft keys"
    lh = 8 if H == 80 else 7
    L = lines(g); keys = [(x, t) for x, y, t, n in L if y >= H - lh]; rest = [(y // lh, x, t, n) for x, y, t, n in L if y < H - lh]
    assert all(n for x, y, t, n in L if y >= H - lh), 'soft keys are white on black'
    rows = [r[0] for r in rest]; assert len(set(rows)) == len(rows), 'two texts in one row'
    for y, x, t, n in rest: assert x + 4 * len(t) <= 131 and len(t) <= 32, 'too wide: ' + t
    for a, b in zip(keys, keys[1:]): assert a[0] + 4 * len(a[1]) < b[0], 'soft keys touch'
    return [r[2] for r in rest], [k[1] for k in keys]


def pages(c): return [g for k, g in c.screens if k == 'page']


longest = [0]


def stack_of(L):
    "the stack that a step's page shows: level 1 first"
    out, joined = [], None
    for i, t in enumerate(L):
        m = re.match(r'^(\d):(.*)$', t)
        if m:
            v = m.group(2).strip()
            longest[0] = max(longest[0], len(v))
            out.append((int(m.group(1)), v))
    out.sort(); vals = [v for _, v in out]
    while vals and vals[-1] == '': vals.pop()
    assert '' not in vals
    return vals


def expect(xs, mu):
    n = len(xs); m = sum(xs, F(0)) / n; v = sum((x - m) ** 2 for x in xs) / (n - 1); t2 = (m - mu) ** 2 * n / v
    return n, m, v, t2


def root(f):
    a, b = isqrt(f.numerator), isqrt(f.denominator)
    return F(a, b) if a * a == f.numerator and b * b == f.denominator else None


def pval(t2, df):
    x = mpmath.mpf(t2.numerator) / t2.denominator
    return mpmath.betainc(mpmath.mpf(df) / 2, .5, 0, df / (df + x), regularized=True)


class Student:
    "follows the words on the screen, in exact fractions"
    def __init__(s): s.st = []
    def step(s, act):
        m = re.match(r'^Type (-?\d+(?:/\d+)?)(?:, press (\+|-|/ \(divide\)))?$', act)
        if m:
            s.st.append(F(m.group(1))); op = m.group(2)
        else:
            op = {'Press +': '+', 'Press / (divide)': '/', 'Press the x^2 key': 'sq', 'Press the square root key': 'rt',
                  'Press root key, then ->NUM': 'rtnum', 'Press the +/- key': 'neg'}[act]
        if op in ('+', '-') or (op or '').startswith('/'):
            b = s.st.pop(); a = s.st.pop(); s.st.append(a + b if op == '+' else a - b if op == '-' else a / b)
        elif op == 'sq': s.st.append(s.st.pop() ** 2)
        elif op == 'rt': s.st.append(root(s.st.pop()))
        elif op == 'rtnum':
            f = s.st.pop(); assert root(f) is None, 'told to round a root that is exact'
            s.st.append(mpmath.sqrt(mpmath.mpf(f.numerator) / f.denominator))
        elif op == 'neg': s.st.append(-s.st.pop())


def same(shown, v):
    if isinstance(v, F): return shown == (str(v.numerator) if v.denominator == 1 else f'{v.numerator}/{v.denominator}')
    return abs(mpmath.mpf(shown) - v) <= abs(v) * mpmath.mpf('2e-11')


def dec4(f): return f'{D(mpmath.nstr(f, 20)).quantize(D("0.0001")):f}'


def walk(xs, mu, H=80, tag='', **kw):
    "the whole lesson from the first step to the menu, every page judged"
    n, m, v, t2 = expect(xs, mu); neg = m < mu; tot = (n + 1) + 4 * n + 7 + neg
    def script(s):
        k = s.screens[-1][0]
        if k == 'menu': return 'Type a list' if s.screens[-1][1][0].startswith('Where') else 'Exit'
        if k == 'form': return [[D(str(float(x))) if x.denominator != 1 else D(int(x)) for x in xs], D(str(float(mu)))]
        return 'F1'
    c = run(PROG, script, height=H, **kw); P = pages(c); u = Student(); part = {}
    for i, g in enumerate(P[:tot]):
        L, keys = body(g, H); check('soft keys', keys == KEYS, keys)
        if L[0].endswith(': step 1 of ' + L[0].split()[-1]): u.st = []          # each part starts with an empty stack
        u.step(L[1]); shown = stack_of(L)
        check('stack', len(shown) == len(u.st) and all(same(a, b) for a, b in zip(shown, u.st[::-1])), (tag, L, u.st))
        top = u.st[-1]
        if L[-1].startswith('Level 1 is'):
            w = L[-1].split()[-1]; exact = 'about' not in L[-1]
            check('about only when rounded', exact or 'E' in w or F(w.replace(',', '')) != top, (L[-1], top))
            if 'E' in w: check('decimal', abs(F(w) / top - 1) < F(1, 1900), (L[-1], top))
            else: check('decimal', abs(F(w.replace(',', '')) - top) <= (0 if exact else F(1, 19999) if abs(top) < 1000 else F(1, 199)), (L[-1], top))
        else: check('no decimal line only for whole numbers and roots', not isinstance(top, F) or top.denominator == 1 or 'root' in L[1] or '+/-' in L[1], L)
        part[L[0].split(':')[0]] = top
        a, b = map(int, re.search(r'step (\d+) of (\d+)$', L[0]).groups()); check('step count', a <= b)
        if L[2].startswith('Value') and ' is ' in L[2]: check('value as typed', F(L[2].split(' is ')[1][:-1]) == xs[int(L[2].split()[1]) - 1], L)
    check('mean', part['MEAN'] == m, tag); check('variance', part['VARIANCE'] == v, tag)
    r = root(t2); t = (r if r is not None else mpmath.sqrt(mpmath.mpf(t2.numerator) / t2.denominator)) * (-1 if neg else 1)
    check('t', abs(part['t STATISTIC'] - t) < 1e-15 if isinstance(t, F) else mpmath.almosteq(part['t STATISTIC'], t), tag)
    # the results
    R = [];
    for g in P[tot:]: R += body(g, H)[0]
    check('df line', R[0] == f'RESULTS: n = {n}, df = {n - 1}', R[0])
    def val(lb):
        i = next(i for i, l in enumerate(R) if l.startswith(lb)); s = R[i][10:].strip()
        if not s: s = R[i + 1].strip()
        return s
    fr = lambda f: str(f.numerator) if f.denominator == 1 else f'{f.numerator}/{f.denominator}'
    def shown(s, f):
        "the fraction f, and after it its decimal value unless there is no room"
        if f.denominator == 1: return s == fr(f)
        m1 = re.match(r'^(-?[\d/]+)(?: = |, about )(\S+)$', s)
        if not m1: return s == fr(f) and len(fr(f)) + 8 + len(f'{float(f):,.4f}' if abs(f) < 1000 else f'{float(f):,.2f}') > 30
        w = m1.group(2); tol = 0 if ' = ' in s else abs(f) / 1900 if 'E' in w else F(1, 19999) if abs(f) < 1000 else F(1, 199)
        return m1.group(1) == fr(f) and abs(F(w.replace(',', '')) - f) <= tol
    check('results', shown(val('Mean'), m) and shown(val('Variance'), v) and shown(val('t squared'), t2), (tag, R))
    def near(s, x):
        w = s.replace(' (decimal)', '').replace(',', ''); return abs(mpmath.mpf(w) - x) <= max(abs(x) * (.0006 if 'E' in w else 0), (.0000501 if abs(x) < 1000 else .00501) if 'E' not in w else 0)
    sd = root(v); s = val('SD'); check('SD', shown(s, sd) if sd is not None else s.endswith('(decimal)') and near(s, mpmath.sqrt(mpmath.mpf(v.numerator) / v.denominator)), (s, v))
    s = val('t   '); check('t line', shown(s, t) if r is not None else s.endswith('(decimal)') and near(s, t), (s, t))
    p = pval(t2, n - 1); s = val('p   '); check('p line', s == '< 0.0001 (decimal)' if p < .00005 else near(s, p), (s, p))
    check('p is said to be a decimal', 'The p-value is always a decimal' in ' '.join(R))
    # what is left on the stack
    z = c.st[-6:]; check('labels', [q.t for q in z] == ['n', 'Mean', 'Var', 't^2', 't', 'p'], z)
    check('n on the stack', type(z[0].o) is int and z[0].o == n, z); z = z[1:]
    for q, f in zip(z, (m, v, t2)): check('exact on the stack', (q.o if type(q.o) is int else q.o.f) == f, z)
    check('t left', abs(mpmath.mpf(str(z[3].o)) - mpmath.mpf(t.numerator) / t.denominator if isinstance(t, F) else mpmath.mpf(str(z[3].o)) - t) <= 3e-11 * max(1, abs(t)), z)
    check('p left', abs(mpmath.mpf(str(z[4].o)) - p) < 1e-9 * max(p, 1e-4) * 100, (z, p))
    return c, P


ex = [F(x) for x in (2, 4, 4, 5, 7)]

# A. the text itself
check('ASCII and trigraphs only', TEXT.isascii()); check('header', TEXT.startswith('%%HP: T(3)A(R)F(.);'))
check('no number without a decimal point, so it compiles alike in either mode', PARSER.zints == [], PARSER.zints)
for s in re.findall(r'"([^"]*)" MSGBOX', re.sub(r'\s+', ' ', TEXT)):
    ln, cur = 0, ''
    for w in s.split():
        if len(cur) + len(w) + 1 > 15 and cur: ln += 1; cur = w
        else: cur = (cur + ' ' + w).strip()
    check('message box: 6 lines of 15', ln + 1 <= 6, s)
used = PARSER.cmds; print('A. text: compiles in the model;', len(used), 'different commands')

# B. the example, against the published numbers
c, P = walk(ex, F(3)); n, m, v, t2 = expect(ex, F(3))
check('example', (m, v, t2) == (F(22, 5), F(33, 10), F(98, 33)))
R = body(P[33])[0]; check('example p', any('0.1599' in l for l in R)); check('example t', any('1.7233' in l for l in R)); check('33 steps', len(P) == 35, len(P)); check('decimals beside the fractions', R[1:4] == ['Mean      22/5 = 4.4', 'Variance  33/10 = 3.3', 't squared 98/33, about 2.9697'], R)
print('B. example: 22/5, 33/10, 98/33, t 1.7233, p 0.1599;', len(P), 'pages')

# C. other data: random, decimals, the ends of the range, exact roots, t = 0
rng = random.Random(50); N = 0
sets = [(ex, F(5)), ([F(1), F(2), F(3)], F(2)), ([F(0), F(0), F(0), F(1)], F(0)), ([F(-999), F(999)], F(0)), ([F(-999), F(-998)], F(999)),
        ([F(1), F(3)], F(0)), ([F(5, 2), F(7, 4), F(3)], F(1, 10)), ([F(1, 100), F(2, 100)], F(999)), ([F(3), F(5)], F(5))]
sets += [([F(rng.randint(-99900, 99900), 100) for _ in range(30)], F(rng.randint(-99900, 99900), 100)) for _ in range(6)]
sets += [([F(99900 - rng.randint(0, 1), 100) for _ in range(29)] + [F(99899, 100)], F(-99899, 100)), ([F(99900 * (-1) ** i, 100) for i in range(29)] + [F(-99899, 100)], F(-99899, 100))]
sets += [([F(rng.choice([-1, 1]) * (99900 - rng.randint(0, 99)), 100) for _ in range(30)], F(-99899, 100)) for _ in range(4)]
for _ in range(120):
    k = rng.randint(2, 12); d = rng.choice([1, 1, 1, 10, 100]); w = rng.choice([5, 30, 999])
    sets.append(([F(rng.randint(-w * d if rng.random() < .4 else 0, w * d), d) for _ in range(k)], F(rng.randint(0, w * d), d)))
for xs, mu in sets:
    if len(set(xs)) == 1: continue
    for H in (80, 64) if N % 6 == 0 else (80,):
        c, P = walk(xs, mu, H, tag=(xs, mu)); N += 1
print('C. whole lessons judged step by step:', N, '; the longest number on the stack had', longest[0], 'characters'); check('room for 30', 27 <= longest[0] <= 29)
# the longest t squared possible: n = 30, dz = 100, M = 99900, S = the sum, mu = -999:
# (S + n M)^2 (n - 1) over at most (n M)^2 - S^2, for every S
nM = 30 * 99900; check('no fraction can be longer than 29', max(len(str(29 * (S + nM) ** 2)) + 1 + len(str(nM ** 2 - S ** 2)) for S in range(-nM + 1, nM, 101)) <= 29)


# D. moving about: BACK undoes NEXT, SKIP, HELP, EXIT, the menu
def play(seq, data=ex, mu=F(3), H=80, stack=(), **kw):
    seq = list(seq); first = ['Example, 5 values', ['keep', 'keep']]
    return run(PROG, first + seq, height=H, stack=stack, **kw)


tx = lambda g: body(g)[0]
c = play(['F1'] * 33 + ['F1'] + ['F1'] + ['Steps again'] + ['F1'] * 32 + ['F2'] * 32 + ['F6']); P = [tx(g) for g in pages(c)]
fwd = P[35:35 + 33]; back = P[35 + 32:35 + 65]; check('steps again', fwd == P[:33]); check('BACK shows the same pages', back == fwd[::-1])
c = play(['F3'] * 5 + ['F1', 'Results again', 'F1', 'F1', 'Exit']); P = [tx(g)[0] for g in pages(c)]
check('SKIP', P[:5] == ['MEAN: step 1 of 6', 'MEAN: step 6 of 6', 'VARIANCE: step 20 of 20', 't STATISTIC: step 7 of 7', 'RESULTS: n = 5, df = 4'], P)
def helper(s):
    k, g = s.screens[-1]
    if k == 'menu': return 'Example, 5 values'
    if k == 'form': return ['keep', 'keep']
    keys = body(g, s.H)[1]; s.log.append(tx(g) if s.H == 80 else body(g, 64)[0])
    if 'HELP' in keys: return 'F4' if len(s.log) < 3 else 'F6'
    return 'F1'
for H in (80, 64):
    c = run(PROG, helper, height=H); check('HELP comes back to the same step', c.log[0] == c.log[-1] or len(c.log) > 3, c.log[-1])
    alltext = ' '.join(' '.join(p) for p in c.log); check('HELP is read whole', 'HOW THE STACK WORKS' in alltext and 'Teaching aid only. Not validated for clinical, forensic or legal use.' in alltext)
c = play(['F2', ['keep', 'keep'], 'F6']); check('BACK from step 1 goes to the form', [k for k, _ in c.screens].count('form') == 2)
print('D. moving about: NEXT, BACK, SKIP, HELP, EXIT and the menu')

# E. every setting comes back, from any start, at EXIT and at the ON key; the stack below is left alone
starts = [dict(flags={-105: a, -3: b, -17: r, -51: f, -40: k, -120: q, -102: g, -103: x}, fmt=m) for a, b, r, f, k, q, g, x, m in
          [(0, 0, 0, 0, 0, 0, 0, 0, ('STD', 0)), (1, 1, 1, 1, 1, 1, 1, 1, ('FIX', 3)), (1, 0, 0, 1, 1, 0, 1, 0, ('SCI', 2)), (0, 1, 1, 0, 1, 0, 0, 1, ('FIX', 2))]]
under = [D(7), 'text']; W = 0
for kw in starts:
    want = dict(Calc([], **kw).flags); full = ['F1'] * 35 + ['Exit']
    for cut in list(range(0, 35, 4)) + [33, 34]:
        for end in ('F6', 'ON'):
            try: c = Calc(['Example, 5 values', ['keep', 'keep']] + ['F1'] * cut + [end], **kw); c.st = list(under); c.run(PROG.body); stopped = False
            except RPLError as e: stopped = True; check('the ON key is passed on', e.msg == 'Interrupted' and end == 'ON', e.msg)
            check('ON stops it', stopped == (end == 'ON')); W += 1
            check('settings back', c.flags == want and c.fmt == kw['fmt'], (end, cut, c.flags, c.fmt))
            check('stack below untouched', c.st[:2] == under and (end == 'ON' or len(c.st) == (8 if cut >= 33 else 2)), c.st)
    c = play(full, stack=under, **kw); check('settings back', c.flags == want and c.fmt == kw['fmt']); check('six answers', len(c.st) == 8)
    for scr in ([None], ['Type a list', None, None], ['Example, 5 values', None, None]):
        c = Calc(list(scr), **kw); c.st = list(under); c.run(PROG.body); check('cancel leaves all as it was', c.st == under and c.flags == want and c.fmt == kw['fmt'])
print('E. settings and stack restored at EXIT and at the ON key:', W, 'stops, from', len(starts), 'different settings')

# F. what is refused, and the form keeps what was typed
big = [D(i) for i in range(31)]
for dat, mu, word in [([D(3)], D(1), 'at least 2'), (big, D(1), '30 numbers or fewer'), ([D(1), 'a'], D(1), 'ordinary numbers'), ([D(1), [D(2)]], D(1), 'ordinary numbers'),
                      ([D(1), D(1000)], D(1), 'from -999'), ([D(1), D('1.234')], D(1), '2 decimals'), ([D(1), D(2)], D('1000'), 'from -999'), ([D(1), D(2)], D('.001'), '2 decimals'),
                      ([D(4), D(4), D(4)], D(1), 'All the values are equal'), (NOVAL, D(1), 'both boxes'), ([D(1), D(2)], NOVAL, 'both boxes'), ([], D(1), 'at least 2')]:
    c = Calc(['Type a list', [dat, mu], None, None]); c.run(PROG.body)
    msg = [g for k, g in c.screens if k == 'msg']; forms = [g for k, g in c.screens if k == 'form']
    check('refused', len(msg) == 1 and word in msg[0], (word, msg)); check('typed values kept', forms[1][2] == [dat, mu], forms[1:]); check('nothing left behind', c.st == [], c.st)
print('F. wrong input: 12 kinds refused with a sentence')

# G. a list on the stack, exact whole numbers in it, and the 30-value limit
for L, good in (([2, 4, 4, 5, 7], True), ([D(2), 4, D('4'), 5, 7], True)):
    c = Calc(['List on the stack', ['keep', D(3)]] + ['F3'] * 4 + ['F1', 'F1', 'Exit']); c.st = [L]; c.run(PROG.body); check('list on the stack', c.st[0] == L and str(c.st[2]) == ":Mean:'22/5'", c.st)
c = run(PROG, ['Type a list', [[D(i) for i in range(1, 31)], D(10)]] + ['F3'] * 4 + ['F1', 'F1', 'Exit']); check('30 values', c.st[1].o.f == F(31, 2) and c.st[2].o.f == F(155, 2), c.st)

for under2 in (3, D(3), D('2.5')):      # mu waits on level 2 above the list
    c = Calc(['List on the stack', ['keep', 'keep']] + ['F3'] * 4 + ['F1', 'F1', 'Exit']); c.st = ['x', under2, [2, 4, 4, 5, 7]]; c.run(PROG.body)
    check('mu from level 2', c.st[:3] == ['x', under2, [2, 4, 4, 5, 7]] and c.st[6].o.f == expect(ex, F(str(under2)))[3], c.st)
for st0, want in ((['x', [2, 4, 4, 5, 7]], NOVAL), ([[2, 4, 4, 5, 7]], NOVAL), ([[], [2, 4, 5]], NOVAL)):
    c = Calc(['List on the stack', None, None]); c.st = list(st0); c.run(PROG.body); check('no number on level 2', [g for k, g in c.screens if k == 'form'][0][2][1] is want and c.st == st0, c.screens)
for it, mean, var in (('With an outlier', 12, F(65, 2)), ('Outlier left out', F(19, 2), F(5, 3))):
    c = run(PROG, [it, ['keep', 'keep']] + ['F3'] * 4 + ['F1', 'F1', 'Exit']); check('outlier pair', [q.o if type(q.o) is int else q.o.f for q in c.st[1:3]] == [mean, var], c.st)
walk([F(8), F(9), F(10), F(11), F(22)], F(0)); walk([F(8), F(9), F(10), F(11)], F(0))

# the checks that ChatGPT's copy of 26 December asks for
for mu, steps, t2, tline, pline, tleft in ((F(3), 33, F(98, 33), '1.7233 (decimal)', '0.1599 (decimal)', D('1.72328087371')), (F(29, 5), 34, F(98, 33), '-1.7233 (decimal)', '0.1599 (decimal)', D('-1.72328087371')),
                                       (F(22, 5), 33, F(0), '0', '1.0000 (decimal)', D(0))):
    c, P = walk(ex, mu); R = sum((body(g)[0] for g in P[steps:]), []); check('its example', len(P) == steps + 2 and 'df = 4' in R[0] and R[6] == 't         ' + tline and R[7] == 'p         ' + pline, R)
    check('its values left on the stack', c.st[4].t == 't' and c.st[4].o == tleft and expect(ex, mu)[3] == t2, c.st)
    check('its p-value sentence is whole on one page', ' '.join(' '.join(body(P[-1])[0]).split()) == 'The p-value is always a decimal on this screen. If the test assumptions hold and the population mean is ' + f'{float(mu):g}' + ', p is the probability of a t this far from zero or farther, in either direction.', body(P[-1])[0])
worst = max(len(body(g)[0]) for m in ('-999', '-998.99', '0', '-0.01', '12.5') for g in pages(run(PROG, ['Type a list', [[D(1), D(3)], D(m)]] + ['F3'] * 4 + ['F1', 'F1', 'Exit'])))
check('nine rows at most', worst <= 9, worst)
c = Calc(['Type a list', [[D(4)] * 3, D(1)], None, None]); c.run(PROG.body); check('SD 0', ('msg', 'All the values are equal. SD is 0, so t is undefined.') in c.screens)
def f4(at):
    "HELP from step `at`: read every page of it and come back"
    def go(s):
        k, g = s.screens[-1]
        if k == 'menu': return 'Example, 5 values'
        if k == 'form': return ['keep', 'keep']
        L, keys = body(g); s.log.append((L, keys)); n = len(s.log)
        return 'F1' if n <= at else 'F4' if n == at + 1 else 'F1' if 'HELP' not in keys else 'F6'
    c = run(PROG, go); H = [L for L, K in c.log[at + 1:-1]]
    check('F4 and back to the same step', c.log[at] == c.log[-1] and len(H) == 5 and H[0][0] == 'HOW THE STACK WORKS' and c.log[-2][1] == ['BACK', 'EXIT'], (at, len(H)))
for at in (0, 7, 20, 32): f4(at)

# H. TTEST beta 2a, our program that ran on the emulator and as beta 1 on a real 50g, given the mean and the SD
tt, _ = compile_rpl(open(os.path.join(HERE, '..', 'source', 'TTEST_beta2a.txt')).read())
c = run(tt, ['One sample', 'Not equal to mu', [D('4.4'), D('1.81659021246'), D(5), D(3), D('.05')], 'F1', 'F1', 'Exit']); check('TTEST agrees', c.st == ['t = 1.723,  df = 4, p = 0.1599'], c.st)
# I. the model itself, on a program whose answers on the emulator are on record (PCTILE_beta1_CHANGES_v2.md)
pc, _ = compile_rpl(open(os.path.join(HERE, '..', 'source', 'PCTILE_beta1.txt')).read())
c = run(pc, ["HP's example", ['keep', 'keep']] + ['F1'] * 6 + ['Exit']); check('PCTILE as on the emulator', repr(c.st[0]) == ':P75:{ 5. 5.5 5. 5. 5.5 5.75 5.25 5.58333333333 5.5625 }', c.st)
print('G to I. a list on the stack, 30 values, TTEST beta 2a, PCTILE beta 1 as on the emulator, and the checks in ChatGPT\'s copy')

if '--pictures' in sys.argv:
    from PIL import Image
    c = play(['F1'] * 35 + ['Exit']); P = pages(c); pick = [P[i] for i in (1, 5, 11, 25, 31, 32)] + [P[33], P[34]]
    ims = [picture(g, 3) for g in pick]; w, h = ims[0].size; sheet = Image.new('RGB', (4 * (w + 16) + 16, 2 * (h + 16) + 16), (150, 160, 140))
    for i, im in enumerate(ims): sheet.paste(im, (16 + (i % 4) * (w + 16), 16 + (i // 4) * (h + 16)))
    sheet.save(os.path.join(HERE, 'TSTEPS_beta1_model_screens.png'))
print(f'{ok} checks passed, {bad} failed'); sys.exit(bad > 0)
