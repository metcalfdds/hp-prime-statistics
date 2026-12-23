"""test_FirstDigitLab.py -- the four-point standard (verify/standard/README.md) for FirstDigitLab_Claude. Reference: whole numbers of any length and the exact chi-square tail in Python."""
from kit_number import *
L = Lab('math-theory-claude/FirstDigitLab_Claude.txt', 'FIRSTDIGITLAB_CLAUDE'); GO = [K(30)]; END = [K(4), P(7)]; BEN = [math.log10(1 + 1 / d) for d in range(1, 10)]
sys.set_int_max_str_digits(0)
def tail(x): h = x / 2; return math.exp(-h) * (1 + h + h * h / 2 + h ** 3 / 6)        # chi-square with 8 df
def lead(v):
    v = abs(v); s = '%.13e' % v if not isinstance(v, int) else str(v); return int(s[0])
def cnt(vals): c = [0] * 9; [c.__setitem__(d - 1, c[d - 1] + 1) for d in vals]; return c
dc = lambda v: 4 if v < 1 else 3 if v < 10 else 2
def judge(name, r, c, rule, note=None):
    "Chart, Table and Test of one result against the counts c"
    n = sum(c); T = [' | '.join(txt(r, i)) for i in pages(r)][-3:]; e = []; ex = [n * b for b in BEN]; k = [(a - b) ** 2 / b for a, b in zip(c, ex)]; x = sum(k); p = tail(x); mad = sum(abs(a / n - b) for a, b in zip(c, BEN)) / 9
    ps = 'p < 0.0001' if p < 1e-4 else 'p > 0.9999' if p > .9999 else 'p = ' + fx(p, 6 if round(p, 4) == .05 else 4)
    if r.err or r.left: return C.ok(name, False, (r.err, r.left))
    if [int(v) for v in r.G['FDG_COUNTS']] != c: e.append(('counts', r.G['FDG_COUNTS'], c))
    if any('n = %s   Chi-square %s   %s' % (fx(n, 0), fx(x, 2), ps) not in t for t in T): e.append(('line', x, ps))
    say = 'Few numbers: random variation alone can be this large.' if n * BEN[8] < 5 else ('The bars do not follow the red line.' if rule else 'Farther from the red line than random variation explains.') if p < .05 else ('The bars follow the red line.' if rule else 'No farther from the red line than random variation explains.')
    if say not in T[0]: e.append(('say', T[0][-90:]))
    for d in range(9):
        if ' | '.join(['', str(d + 1), fx(c[d], 0), fx(100 * c[d] / n, 1), fx(100 * BEN[d], 1), fx(ex[d], dc(ex[d])), fx(k[d], 2), '']) not in T[1] + ' | ': e.append(('row', d + 1))
        q = half(ex[d], dc(ex[d]))
        if abs((c[d] - q) ** 2 / q - k[d]) > .006 + .002 * k[d]: e.append(('by hand', d + 1))
    w = 'too few numbers for the words' if n < 1000 else 'close conformity' if mad <= .006 else 'acceptable conformity' if mad <= .012 else 'marginally acceptable' if mad <= .015 else 'nonconformity'
    if 'MAD = %s: %s' % (fx(mad, 6 if round(mad, 4) in (.006, .012, .015) else 4), w) not in T[2] or 'Chi-square = %s   df = 8' % fx(x, 3) not in T[2] or ('p < 0.05: reject H0. They do not fit' in T[2]) != (p < .05): e.append(('test', mad, w))
    if ('Caution: the expected count for 9 is ' + fx(ex[8], 1) in T[2]) != (ex[8] < 5) or ('are no random' in T[2]) != (rule and ex[8] >= 5) or 'test is valid' in T[2]: e.append('caution')
    if note and note not in T[0]: e.append(('note', T[0][:120]))
    return C.ok(name, not e, e[:3])
V = [S(2), S(3)]
for b, n in ((2, 1000), (10, 100), (3, 2000), (1000, 2000), (7, 1), (9, 109), (9, 110), (5, 999), (31, 1000), (999, 2000)):
    judge('powers of %d, %s terms' % (b, fx(n, 0)), L.run(GO + [P(1), F(b, n)] + V + END), cnt([int(str(b ** k)[0]) for k in range(1, n + 1)]) if b < 900 or n <= 1000 else cnt([int(z[0]) for z in map(str, __import__('itertools').accumulate([b] * n, lambda x, y: x * y))]), True, 'Powers %s^1 to %s^%s' % (fx(b, 0), fx(b, 0), fx(n, 0)))
fb = [1, 1]; fc = [1]
while len(fb) < 2000: fb.append(fb[-1] + fb[-2])
for k in range(2, 2001): fc.append(fc[-1] * k)
FB = [int(str(v)[0]) for v in fb]; FC = [int(str(v)[0]) for v in fc]
for n in (1, 2, 3, 110, 1000, 2000):
    judge('Fibonacci numbers, %s terms' % fx(n, 0), L.run(GO + [P(2), F(n)] + V + END), cnt(FB[:n]), True); judge('factorials, %s terms' % fx(n, 0), L.run(GO + [P(3), F(n)] + V + END), cnt(FC[:n]), True)
# powers: every base with the 12 digits of the calculator against whole numbers
from decimal import Decimal as D_, getcontext
getcontext().prec = 12; bad = []
for b in range(2, 1001, 3):
    m = D_(1); lg = math.log10(b); q = 1
    for k in range(1, 1001):
        m *= b; q *= b
        while m >= 10: m /= 10
        if k % 50 == 0 and int(m) != int(str(q)[0]): bad.append((b, k))
C.ok('12 digits are enough: the first digit of every 50th power to the 1,000th, 333 bases', not bad, bad[:3])
rng = random.Random(4); SETS = {'five amounts': [12, 250, 3100, 47, 5], 'zeros and signs': [0, -3.5, 27, 0, 0.00041, -900], 'one number': [7], 'edges': [999.999999999, 1000, .1, .099999999999, 1e12, 9.99999999999, 1e-12, 1e100, 1e-100], 'very wide': [1e300, 1e-300, 2], '200 log amounts': [round(10 ** (1 + 3 * rng.random()), 2) for _ in range(200)], '1,500 heights': [round(rng.gauss(170, 9), 1) for _ in range(1500)], '3,000 log amounts': [round(10 ** (4 * rng.random()), 3) for _ in range(3000)]}
for nm, v in SETS.items():
    u = [x for x in v if x]; z = len(v) - len(u); sp = fx(math.log10(max(map(abs, u))) - math.log10(min(map(abs, u))), 1)
    for li, pk in (('L1', 1), ('L0', 10)):
        r = L.run(GO + [P(4), P(pk)] + V + END, tmax=60, H={li: list(v)})
        judge('your own data, %s in %s' % (nm, li), r, cnt([lead(x) for x in u]), False, '%s: %s value%s span%s %s powers of 10%s' % (li, fx(len(u), 0), '' if len(u) == 1 else 's', 's' if len(u) == 1 else '', sp, '' if not z else ', 1 zero skipped' if z == 1 else ', %d zeros skipped' % z))
for v, w in (([], 'L1 is empty'), ([0, 0], 'no nonzero values'), ([1, 'a', 3], 'Item 2 of L1 is not an ordinary number'), ([1, 2, [3]], 'Item 3 of L1 is not')):
    r = L.run(GO + [P(4), P(1), P(7)], H={'L1': v}); C.ok('list %s: refused in words' % (v,), not r.err and not r.left and len(r.msgs) == 1 and w in r.msgs[0], r.msgs or r.err)
r = L.run(GO + [P(4), NOPICK, P(7)]); C.ok('Esc in the choice of a list goes to the menu', not r.err and not r.left)
rej = [0, 0]
for i in range(60):
    for k in (1, 2):
        r = L.run(GO + [P(5), P(k), F(500)] + V + END, seed=100 + i); c = [int(x) for x in r.G['FDG_COUNTS']]; rej[k - 1] += tail(sum((a - 500 * b) ** 2 / (500 * b) for a, b in zip(c, BEN))) < .05
        if i < 2: judge('simulated amounts, kind %d, run %d' % (k, i + 1), r, c, False)
C.ok('60 honest sets of 500: H0 is rejected in 0 to 8; 60 made-up sets: in all', rej[0] <= 8 and rej[1] == 60, rej)
def sim(n, k=4000):
    np = __import__('numpy'); g = np.random.default_rng(1); c = g.multinomial(n, BEN, k) / n; return (abs(c - np.array(BEN)).mean(1) > .015).mean()
q = [sim(n) for n in (110, 300, 1000)]; C.ok("honest sets above Nigrini's 0.015: %.0f%% with 110 numbers, %.0f%% with 300, %.1f%% with 1,000, where the words begin" % (100 * q[0], 100 * q[1], 100 * q[2]), q[0] > .8 and q[1] > .25 and q[2] < .01)
for pk, nm in ((2, 'Fibonacci'), (3, 'factorials')): asks(L, nm, GO + [P(pk)], 1, 2000, ['from 1 to 2,000'], [P(7)], taken=END)
asks(L, 'amounts', GO + [P(5), P(1)], 1, 2000, ['from 1 to 2,000'], [P(7)], taken=END)
for q in ((1, 10), (1001, 10), (2.5, 10), (-2, 10), (2, 0), (2, 2001), (2, 1.5), (1e99, 10)):
    r = L.run(GO + [P(1), F(*q), CANCEL, P(7)]); C.ok('base %s, terms %s: refused in words, asked again' % q, not r.err and not r.left and len(r.msgs) == 1 and '2 to 1,000' in r.msgs[0] and '1 to 2,000' in r.msgs[0], r.err or '')
L.fresh(); C.ok('a p that rounds to 0.0500 gets six decimals', L.f('BLPTxt', .04996) == 'p = 0.049960' and L.f('BLPTxt', .05004) == 'p = 0.050040' and L.f('BLPTxt', .0512) == 'p = 0.0512')
r = L.run(GO + [P(1), F(2, 100), S(5), K(4), S(3), S(4), K(4)] + END); C.ok('the reasons are in the help: 1,000 numbers, 110, 2,000 terms, 10,000 values', not r.err and has(r, 'need 1,000 numbers or', 'so use 110 numbers or more.', 'Up to 2,000 terms, so that the wait stays short.', 'list can hold up to 10,000 numbers.'))
r = L.run(GO + [P(6)] + [S(2)] * 6 + [S(1), K(4), P(7)]); C.ok('About: six pages; its numbers', not r.err and has(r, 'against 301.0 expected; chi-square 0.16.', 'chi-square 0.17.', 'chi-square 8.68,', 'p = 0.37') and abs(tail(8.6817) - .37) < .005)
print('Round 127: the small faults of the Virtual Calculator check')
r = L.run(GO + [P(4), P(11), P(7)], H={'STATISTICS_1VAR.D1': []}); C.ok('an empty D1: the box names the app where it is filled', not r.err and not r.left and r.msgs == ['D1 is empty. Enter your data in the Statistics 1Var app first.'], (r.err, r.msgs))
layout(L); C.end()
