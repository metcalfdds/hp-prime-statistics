"""test_BetaDistLab.py: BetaDistLab beta ver04 against points 1 to 3 of verify/standard/README.md.
Independent numbers: SciPy's normal, beta, binomial and beta-binomial curves; SciPy's truncated normal curve and an integral for the censored one;
the scores' own CDF counted score by score; and the lines of the page Math worked out again from nothing but the numbers that the page shows."""
from kit_lab import *
import numpy as np
from scipy import stats as ST, integrate as IN
FILE = next(p for p in ('candidates/BetaDistLab_beta_ver04.txt', 'programs/BetaDistLab_beta_ver04.txt') if os.path.exists(REPO + p))
L = Lab(FILE, 'BETADISTLAB')
SRC = open(REPO + FILE, encoding='utf-8').read()
E1 = [K(30)]; END = [K(4)]; OUT = [K(4), K(4)]; MN, LE, GE, TI = '\u2212', '\u2264', '\u2265', '\u00d7'
num = lambda t: float(t.replace(',', '').replace(MN, '-').rstrip('%.'))
fs = lambda x: next(fx(x, d) for d in (0, 1, 2) if d == 2 or abs(half(x, d) - half(x, 2)) < 1e-9)      # a score as the pages write it: up to two decimals
def sh(v):
    "one of the beta curve's two numbers as a page writes it: three decimals, fewer from 100 on, more for a very small one until two digits that count show"
    if v >= 100: return fx(v, 1) if v < 10000 else fx(v, 0)
    d = 3
    while d < 6 and half(v, d) < 10 ** (1 - d) - 1e-15: d += 1
    return fx(v, d)
dec = lambda t: len(t.partition('.')[2])
plain = lambda z: bool(re.fullmatch(r'0\.\d{4}', z))                                                  # a proportion written as a number
PRE = {1: (200, 800, 492, 127, 700, 'GRE verbal 1975-76'), 2: (200, 800, 510, 138, 660, 'GRE quantitative 1975-76'), 3: (400, 1600, 1002, 233.35, 1360, 'GRE combined (assumed r = 0.55)'),
       4: (40, 160, 100, 15, 130, 'IQ example, 40 to 160'), 5: (0, 20, 15.57, 4, 18, 'A made-up quiz')}
def ab(lo, hi, m, s): t = (m - lo) * (hi - m) / s ** 2 - 1; return t * (m - lo) / (hi - lo), t * (hi - m) / (hi - lo)
mu_lim = lambda lo, hi: (math.ceil(round(100 * (lo + .01 * (hi - lo)), 6)) / 100, math.floor(round(100 * (hi - .01 * (hi - lo)), 6)) / 100)
sd_lim = lambda lo, hi, m: (math.ceil(round(hi - lo, 6)) / 100, math.floor(round(100 * math.sqrt((m - lo) * (hi - m) / 1.01), 6)) / 100)
def agrees(s, p, exact=False):
    """a proportion as a page writes it, against the true one.  exact: the true one is exactly 0 or 1 (the beta curve at an end of the scale, a cutoff of 0 questions),
    and only then may the page write 0 or 1; a tail that a PC's arithmetic rounds to 0 or 1 is still "< 0.0001" or "> 0.9999" """
    if exact: return s == '%d' % p
    if s == '< 0.0001': return p < 0.00005 + 1e-12
    if s == '> 0.9999': return p >= 0.99995 - 1e-12
    return plain(s) and 0 < num(s) < 1 and abs(num(s) - p) <= 0.00005 + 1e-9
TX = lambda r, i=-1: [mi(z) for z in txt(r, i)]          # the texts of a page; the PC runner's hyphen before a number reads as the calculator's minus sign
st = lambda r: (r.G['BDLO'], r.G['BDHI'], r.G['BDMU'], r.G['BDSD'], r.G['BDCT'], r.G['BDTTL'])
def mainpage(r, i=None):
    t = TX(r, pages(r)[-1] if i is None else i); k, j = t.index('Normal curve'), t.index('Beta curve')
    return NS(t=t, title=next(z for z in t if ': mean ' in z), n=t[k + 1:k + 4], b=t[j + 1:j + 4], cut=t[k - 3:k], lines=t[j + 4:])
def main_ok(r, lo, hi, m, s, c, title):
    "every number and sentence of the last main page of r, against SciPy and against the numbers that the page itself shows"
    p = mainpage(r); a, b = ab(lo, hi, m, s); nd = ST.norm(m, s); bd = ST.beta(a, b, loc=lo, scale=hi - lo); bad = []; end = c <= lo or c >= hi
    off = nd.cdf(lo) + nd.sf(hi)
    if p.title != mi('%s: mean %s, SD %s' % (title, fs(m), fs(s))): bad.append(p.title)
    if p.cut != ['P(X %s %s)' % (LE, fs(c)), 'P(X > %s)' % fs(c), 'off the scale']: bad.append(p.cut)
    if not (agrees(p.n[0], nd.cdf(c)) and agrees(p.n[1], nd.sf(c)) and agrees(p.n[2], off)): bad.append(('normal', p.n, nd.cdf(c), nd.sf(c), off))
    if not (agrees(p.b[0], float(bd.cdf(c)), end) and agrees(p.b[1], float(bd.sf(c)), end) and p.b[2] == '0'): bad.append(('beta', p.b, bd.cdf(c), bd.sf(c)))
    if not end and (set(p.n) | set(p.b[:2])) & {'0', '1'}: bad.append(('a 0 or a 1 inside the scale', p.n, p.b))
    # the sentence about 10,000 scores says what the table's number says
    w = {'< 0.0001': 'fewer than 1', '> 0.9999': 'nearly all'}.get(p.n[2]) or fx(10000 * num(p.n[2]), 0)
    if 'The normal model puts %s in 10,000 scores off the scale.' % w not in p.lines: bad.append(('scores', w, p.lines[:1]))
    # a and b, and the words after them, which go by the two numbers as shown
    w = 'The beta curve (a = %s, b = %s) %s' % (sh(a), sh(b), 'rises at both ends.' if num(sh(a)) < 1 and num(sh(b)) < 1 else 'rises at one end.' if num(sh(a)) < 1 or num(sh(b)) < 1 else 'stays on the scale.')
    if w not in p.lines: bad.append(('a and b', w, p.lines[1:2]))
    # the two proportions of a row are parts of one whole
    for row in (p.n, p.b):
        if plain(row[0]) and plain(row[1]) and abs(num(row[0]) + num(row[1]) - 1) > 1e-9: bad.append(('sum', row))
    v = r.G['BD_VALS']
    if not (abs(v[0] - a) <= 1e-9 * a and abs(v[1] - b) <= 1e-9 * b and abs(v[2] - nd.cdf(c)) < 1e-9 and abs(v[3] - bd.cdf(c)) < 1e-9 and abs(v[4] - off) < 1e-9): bad.append(('BD_VALS', v))
    if mi(r.ret) != 'BetaDistLab at or below %s, normal %s, beta %s. See BD_VALS' % (fs(c), p.n[0], p.b[0]): bad.append(('returns', r.ret))
    return bad
def rand_form(rng):
    while True:
        R = 10 ** rng.uniform(0, 5.3); lo = round(rng.uniform(-99999, 99999 - R), rng.choice((0, 0, 1, 2))); hi = round(min(99999, lo + R), rng.choice((0, 0, 2)))
        if hi - lo < 1: continue
        a, b = mu_lim(lo, hi); m = round(rng.choice((rng.uniform(a, b), rng.uniform(a, a + .04 * (hi - lo)), rng.uniform(b - .04 * (hi - lo), b))), 2)
        if not a <= m <= b: continue
        a, b = sd_lim(lo, hi, m); s = round(math.exp(rng.uniform(math.log(a), math.log(b))), 2)
        if a <= s <= b: return lo, hi, m, s, round(rng.choice((rng.uniform(lo, hi), lo, hi, m)), 2)
rng = __import__('random').Random(140)
# ---- point 2: the main page ----
for i, p in PRE.items():
    r = L.run(E1 + ([S(1), P(i)] if i > 1 else []) + END); bad = main_ok(r, *p) if not r.err else [r.err]
    C.ok('the example "%s": every proportion is SciPy\'s to the digits shown, the sentence about 10,000 scores says what the table says, and the program returns the line of its last page' % p[5], not bad, bad[:2] or '')
FORMS = [rand_form(rng) for _ in range(60)] + [(0, 1, .5, .49, .5), (0, 100, 50, 1, 60), (0, 100, 50, 1, 40), (0, 100, 1, 1, 0), (0, 100, 99, 1, 100), (-99999, 99999, 0, 99502.72, 0), (-99999, 99999, 0, 1999.98, 99999),
                                                 (0, 100, 50, 28.87, 50), (0, 100, 50, 28.86, 50), (40, 160, 100, 15, 40.5), (40, 160, 100, 15, 159.5), (0, 99999, 50000, 1000, 50000)]
bad = []; kinds = set()
for f in FORMS:
    r = L.run(E1 + [S(2), F(*f)] + END)
    if r.err or r.msgs: bad.append((f, r.err, r.msgs)); continue
    b_ = main_ok(r, *f, 'Your numbers'); p = mainpage(r); kinds |= set(z for z in p.n + p.b if not plain(z))
    if b_: bad.append((f, b_[:2]))
C.ok('%d sets of numbers typed into the form, from a range of 1 to a range of 199,998, means 1%% inside an end, the smallest SD and the largest, cutoffs at the ends and at the mean: the same' % len(FORMS), not bad, bad[:1] or '')
C.ok('  among them tails written "< 0.0001" and "> 0.9999" (a far tail, never 0 or 1 inside the scale) and the exact 0 and 1 of the beta curve at an end of the scale', kinds >= {'< 0.0001', '> 0.9999', '0', '1'}, kinds)
r = L.run(E1 + [S(2), F(0, 100, 50, 1, 60)] + END); p = mainpage(r); C.ok('a cutoff 10 SDs above the mean, inside the scale: the normal curve reads "> 0.9999" and "< 0.0001", not 1 and 0', p.n[:2] == ['> 0.9999', '< 0.0001'] and p.b[:2] == ['> 0.9999', '< 0.0001'], (p.n, p.b))
r = L.run(E1 + [S(2), F(40, 160, 100, 15, 100)] + END); p = mainpage(r); C.ok('a cutoff at the mean of a curve that is even on both sides, a statistic of 0: both models read 0.5000', p.n[:2] == ['0.5000', '0.5000'] and p.b[:2] == ['0.5000', '0.5000'], (p.n, p.b))
# very small a and b: never 0.000 (found on the Virtual Calculator, where a test of 100 questions read "Beta(0.020, 0.000)")
for f, w in (((0, 100, 1, 9.9, 50), 'The beta curve (a = 0.00010, b = 0.010) rises at both ends.'), ((0, 1000, 80, 269.94, 500), 'The beta curve (a = 0.00080, b = 0.0092) rises at both ends.'), ((0, 100, 50, 35, 50), 'The beta curve (a = 0.520, b = 0.520) rises at both ends.'),
             ((0, 20, 15.57, 4, 18), 'The beta curve (a = 2.578, b = 0.733) rises at one end.'), ((0, 100, 2, 3, 5), 'The beta curve (a = 0.416, b = 20.362) rises at one end.')):
    r = L.run(E1 + [S(2), F(*f)] + END); p = mainpage(r); a, b = ab(*f[:4])
    C.ok('mean %s and SD %s on the scale %s to %s, a = %.6f and b = %.6f: the line reads "%s"%s' % (fs(f[2]), fs(f[3]), fs(f[0]), fs(f[1]), a, b, w, ', with the decimals that show two digits that count, never 0.000' if a < .0095 else ''), w in p.lines and not main_ok(r, *f, 'Your numbers'), p.lines[1:2])
r = L.run(E1 + [S(6), P(2), S(1), F(100, 99, 9.85, 100), K(4), K(4)]); t = TX(r, pages(r)[-2])
C.ok('number-correct scores, 100 questions, mean 99, SD 9.85: "Beta-binomial lets p vary by student as Beta(0.020, 0.00021)." ("Beta(0.020, 0.000)" before)', 'Beta-binomial lets p vary by student as Beta(0.020, 0.00021).' in t, t[-3:])
# a = 0.9997 reads 1.000: the words after it must not say that the curve rises at an end (the borderline of the sentence; found by this standard)
r = L.run(E1 + [S(2), F(0, 100, 50, 28.87, 50), S(4), K(30)] + END); p = mainpage(r); a, b = ab(0, 100, 50, 28.87); mt = TX(r, pages(r)[-2])
C.ok('a and b of 0.9997, which read 1.000 on the main page: the line says "stays on the scale", and speaks of no rise at an end beside a 1.000', a < 1 and 'The beta curve (a = 1.000, b = 1.000) stays on the scale.' in p.lines, p.lines[1:2])
C.ok('  and the page Math, which shows a = 1.000 too, says "If a or b is 1 or less, there is no single peak inside.", true of 0.9997 and of the 1.000 beside it', any(z.endswith('= 1.000') for z in mt) and 'If a or b is 1 or less, there is no single peak inside.' in mt, mt[5:7])
r = L.run(E1 + [S(2), F(0, 100, 50, 28.86, 50), S(4), K(30)] + END); p = mainpage(r); mt = TX(r, pages(r)[-2])
C.ok('  one step of the SD further, a and b of 1.0008: "stays on the scale" and "Both a and b exceed 1. The curve has one peak inside."', 'The beta curve (a = 1.001, b = 1.001) stays on the scale.' in p.lines and 'Both a and b exceed 1. The curve has one peak inside.' in mt, (p.lines[1:2], mt[-3:]))
# no old number stays after a change
same = lambda ev1, ev2: txt(L.run(E1 + ev1 + END), -1) == txt(L.run(E1 + ev2 + END), -1)
C.ok('after another example, a form, a change of view and back, or a visit to another page, the main page is the page of a fresh start with those numbers: no old number, label or title stays',
     same([S(1), P(2), S(1), P(4)], [S(1), P(4)]) and same([S(1), P(5), S(2), F(40, 160, 100, 15, 130)], [S(2), F(40, 160, 100, 15, 130)]) and same([S(3), S(3)], []) and same([S(6), P(2), S(1), F(10, 5, 2, 3), K(4), S(6), P(3), S(3), K(4), S(6), P(1), K(30)], [])
     and same([S(1), P(4), S(3)], [S(3), S(1), P(4)]))
r = L.run(E1 + [S(2), F(200, 800, 492, 127, 650)] + END); r2 = L.run(E1 + [S(2), F(200, 800, 492, 127.5, 650)] + END)
C.ok('the form with only a new cutoff keeps the example\'s name; a new SD turns the title to "Your numbers"', mainpage(r).title == mi('GRE verbal 1975-76: mean 492, SD 127') and mainpage(r2).title == 'Your numbers: mean 492, SD 127.5', (mainpage(r).title, mainpage(r2).title))
r = L.run(E1 + [S(2), F(200.004, 800.004, 492.126, 127.004, 700.005)] + END); p = mainpage(r)
C.ok('numbers typed with more than two decimals are kept to two, and the page shows what was kept (mean 492.13, cutoff 700.01); help page 2 says so', st(r)[:5] == (200, 800, 492.13, 127, 700.01) and p.title == 'Your numbers: mean 492.13, SD 127' and p.cut[0] == 'P(X %s 700.01)' % LE and 'Set rounds to two decimal places.' in SRC, (st(r), p.title))
# ---- point 2: the page Math, with the student's own arithmetic ----
def math_ok(r, i=-2):
    "the page Math against nothing but its own numbers: each line worked out again from the numbers of the lines above it"
    t = TX(r, pages(r)[i]); bad = []; g = lambda pat: next((m_ for m_ in (re.fullmatch(pat, z) for z in t) if m_), None); N = r'([\u2212\d,.]+)'
    try:
        lo, hi, R = (num(x) for x in g(r'L = %s, U = %s\. Range = %s\.' % (N, N, N[:-1] + '?)')).groups()); m, A = (num(x) for x in g(r'The mean of %s is %s above the low end' % (N, N)).groups())
        B, s = (num(x) for x in g(r'and %s below the high end\. SD = %s\.' % (N, N[:-1] + '?)')).groups()); tl = g(r't = %s %s %s/%s\^2 %s 1 = %s' % (N, TI, N, N, MN, N)); al = g(r'a = t %s %s/%s = %s' % (TI, N, N, N)); bl = g(r'b = t %s %s/%s = %s' % (TI, N, N, N))
        cm = g(r'Mean = L \+ \(U %s L\) a/\(a \+ b\) = %s' % (MN, N)); cs = g(r'SD = \(U %s L\) \(ab/\(\(a \+ b\)\^2 \(a \+ b \+ 1\)\)\)\^0\.5 = %s' % (MN, N)); mx = g(r'\(%s %s %s\)\^0\.5 = %s\.' % (N, TI, N, N[:-1] + '?)'))
        T, P, Q = num(tl.group(4)), num(al.group(3)), num(bl.group(3)); d, e = dec(tl.group(4)), dec(al.group(3))
    except (AttributeError, TypeError) as x: return [('a line is missing', str(x), t[:9])], 0
    if abs(R - (hi - lo)) > 1e-9 or abs(A - (m - lo)) > 1e-9 or abs(B - (hi - m)) > 1e-9: bad.append('the distances')
    if [num(x) for x in tl.groups()[:3]] != [A, B, s] or [num(x) for x in al.groups()[:2]] != [A, R] or [num(x) for x in bl.groups()[:2]] != [B, R] or dec(bl.group(3)) != e: bad.append('the numbers of the three steps')
    if abs(half(A * B / s ** 2 - 1, d) - T) > 1e-9: bad.append(('t', T, A * B / s ** 2 - 1))
    if abs(half(T * A / R, e) - P) > 1e-12 or abs(half(T * B / R, e) - Q) > 1e-12: bad.append(('a and b from the t shown', T, P, Q, T * A / R, T * B / R))
    mm = lo + R * P / (P + Q); ss = R * math.sqrt(P * Q / ((P + Q) ** 2 * (P + Q + 1)))
    if abs(half(mm, 2) - num(cm.group(1))) > 1e-9 or abs(half(ss, 2) - num(cs.group(1))) > 1e-9 or num(cm.group(1)) != m or num(cs.group(1)) != s: bad.append(('the check from the a and b shown', P, Q, mm, ss, cm.group(1), cs.group(1)))
    if [num(x) for x in mx.groups()[:2]] != [A, B] or abs(half(math.sqrt(A * B), 2) - num(mx.group(3))) > 1e-9 or s > num(mx.group(3)) + 1e-9: bad.append('the largest SD')
    if ('Both a and b exceed 1. The curve has one peak inside.' in t) != (P > 1 and Q > 1) or ('If a or b is 1 or less, there is no single peak inside.' in t) == (P > 1 and Q > 1): bad.append('the sentence about the peak')
    return bad, e
r = L.run(E1 + [S(2), F(200, 800, 478.83, 168.56, 500), S(4), K(30)] + END); p = mainpage(r); a, b = ab(200, 800, 478.83, 168.56); mt = TX(r, pages(r)[-2])
C.ok('an a of 1.0000002, above 1 by less than three decimals show: the page Math shows it with the seven decimals that put it on the right side of 1, beside "Both a and b exceed 1. The curve has one peak inside."; the main page reads a = 1.000 and "stays on the scale"',
     1 < a < 1.0000005 and any(z.endswith('= 1.0000002') for z in mt) and 'Both a and b exceed 1. The curve has one peak inside.' in mt and not math_ok(r)[0] and 'The beta curve (a = 1.000, b = 1.152) stays on the scale.' in p.lines, (a, mt[5:7], p.lines[1:2]))
bad = []; digs = {}
for f in list(PRE.values()) + [f + ('',) for f in FORMS + [rand_form(rng) for _ in range(240)]]:
    r = L.run(E1 + ([S(1), P(next(k for k, v in PRE.items() if v == f))] if f in PRE.values() else [S(2), F(*f[:5])]) + [S(4), K(30)] + END)
    b_, e = math_ok(r) if not (r.err or r.msgs) else ([r.err, r.msgs], 0); digs[e] = digs.get(e, 0) + 1
    if b_: bad.append((f, b_[:2]))
    if f[:5] == PRE[1][:5]: gre = TX(r, pages(r)[-2])
C.ok('the page Math for the five examples and %d sets of numbers: a student who works with nothing but the numbers of the page gets every line of it: t from the two distances and the SD, a and b from the t shown, the mean and the SD of the check from the a and b shown, '
     'and these are the mean and the SD that were entered (a and b are shown with %s decimals: as many as the check needs)' % (sum(digs.values()) - 5, ', '.join('%d: %d' % kv for kv in sorted(digs.items()))), not bad and len(digs) >= 5, bad[:1] or '')
C.ok('  for the GRE verbal scores it reads t = 292 %s 308/127^2 %s 1 = 4.5760, a = 2.227 and b = 2.349, with three decimals' % (TI, MN), 't = 292 %s 308/127^2 %s 1 = 4.5760' % (TI, MN) in gre and 'a = t %s 292/600 = 2.227' % TI in gre and 'b = t %s 308/600 = 2.349' % TI in gre, gre[4:7])
# ---- point 2: percentiles ----
QS = (.001, .01, .05, .25, .5, .75, .95, .99, .999); bad = []; stars = 0; edge = 0
for f in list(PRE.values()) + [f + ('Your numbers',) for f in FORMS[:40]] + [(200, 800, 492, 132.4, 700, 'Your numbers')]:
    lo, hi, m, s, c, title = f; r = L.run(E1 + ([S(1), P(next(k for k, v in PRE.items() if v == f))] if f in PRE.values() else [S(2), F(*f[:5])]) + [S(6), P(1), K(30)] + END); t = TX(r, pages(r)[-2])
    if r.err or r.msgs: bad.append((f, r.err, r.msgs)); continue
    a, b = ab(lo, hi, m, s); bd = ST.beta(a, b, loc=lo, scale=hi - lo); k = t.index('0.1%'); body = t[k:t.index(next(z for z in t if z.startswith(('* The normal', 'All nine'))))]; rows = []; cur = []
    for z in body:
        if z.endswith('%') or 'median' in z: cur = [z]; rows.append(cur)
        else: cur.append(z)
    any_star = False; last_n = last_b = -1e99
    for q, row in zip(QS, rows):
        star = '*' in row; v = [z for z in row[1:] if z != '*']; qn, qb = ST.norm.ppf(q, m, s), float(bd.ppf(q)); d = dec(v[0]); any_star |= star; stars += star
        if len(v) != 2 or dec(v[1]) != d or abs(num(v[0]) - qn) > .5001 * 10 ** -d + 1e-9 * abs(qn) or abs(num(v[1]) - qb) > .5001 * 10 ** -d + 2e-9 * (hi - lo): bad.append((f, q, row, qn, qb))
        if star != (num(v[0]) < lo or num(v[0]) > hi) or not lo <= num(v[1]) <= hi or num(v[0]) < last_n or num(v[1]) < last_b: bad.append((f, q, row, 'star or order'))
        edge += (qn > hi or qn < lo) and not star; last_n, last_b = num(v[0]), num(v[1])
    if len(rows) != 9 or ('* The normal model gives a score outside the scale.' in t) != any_star or ('All nine normal estimates fall within the scale.' in t) == any_star or mi(title + '. Estimates, not norms.') not in t: bad.append((f, 'the sentence', t[-5:]))
C.ok('the page of percentiles for the five examples and 41 sets of numbers: each of the 18 is SciPy\'s to the decimals shown and they rise down the page; a star stands beside every percentile of the normal curve that reads as a score off the scale (%d) and beside no other; '
     'the sentence below says which of the two it is; every percentile of the beta curve is on the scale' % stars, not bad and stars > 20, bad[:1] or '')
C.ok('  a 99th percentile of the normal curve of 800.01, which reads 800.0: no star beside a score that the test can give (the borderline; found by this standard)', edge >= 1, edge)
# ---- point 1: the form of the scale and the scores ----
G0 = [200, 800, 492, 127, 700]; SD_HI = sd_lim(200, 800, 492)[1]
refusals(L, 'Score Scale and Cutoff', E1 + [S(2)], G0, {0: ([-100000, 799.5, 800, 1000000], ('Use scores from', 'The highest must be at least 1 above the lowest', 'Nothing was changed')), 1: ([100000, 200.5, 200, 0, -800], ('to 99,999.', 'Nothing was changed')),
          2: ([205.99, 794.01, 0, -492, 1000000, 200, 800], ('Enter a mean from 206 to 794', '1% of the range', 'Nothing was changed')),
          3: ([5.99, SD_HI + .01, 0, -127, 1000000], ('For this mean and scale', 'an SD from 6 to %s' % fs(SD_HI), 'Nothing was changed')),
          4: ([199.99, 800.01, -700, 1000000, 0], ('Enter a cutoff from 200 to 800', 'Nothing was changed'))}, '', st, END)
bad = []
for f in ((-99999, 99999, 0, 1999.98, 0), (0, 1, .5, .01, .5), (200, 800, 206, 6, 200), (200, 800, 794, 6, 800), (200, 800, 492, 6, 700), (200, 800, 492, SD_HI, 700), (200, 800, 492, 127, 200), (200, 800, 492, 127, 800), (-.01, .99, .5, .49, .99)):
    r = L.run(E1 + [S(2), F(*f)] + END); b_ = main_ok(r, *f, 'Your numbers' if f[:4] != PRE[1][:4] else PRE[1][5]) if not (r.err or r.msgs) else [r.err, r.msgs]
    if b_: bad.append((f, b_[:2]))
C.ok('the smallest and the largest number of each field (a scale from %s to 99,999, a range of 1, the mean 1%% inside an end, the SD at both its ends, the cutoff at both ends of the scale): taken, and every number of the page is SciPy\'s' % fx(-99999, 0), not bad, bad[:1] or '')
r = L.run(E1 + [S(1), NOPICK, S(2), CANCEL, S(6), NOPICK, S(1), P(6), CANCEL] + END); C.ok('Cancel at the list of examples, at the form, at the menu and at the form reached by "Your own numbers": the page and the numbers of the start stand', st(r) == PRE[1] and not r.msgs and not r.err and not main_ok(r, *PRE[1]), (st(r), r.msgs))
# ---- the arrows and the tap ----
step = lambda R: next(k * 10 ** e for e in range(-3, 6) for k in (1, 2, 5) if k * 10 ** e >= R / 60 - 1e-12)
bad = []
for f in list(PRE.values()) + [(0, 1, .5, .2, .5, ''), (-99999, 99999, 0, 5000, 0, ''), (0, 7.5, 3, 1, 3.33, '')]:
    lo, hi, m, s, c = f[:5]; pre = [S(1), P(next(k for k, v in PRE.items() if v == f))] if f in PRE.values() else [S(2), F(lo, hi, m, s, c)]; sp = step(hi - lo)
    for ev, want in (([K(8)], min(hi, lo + sp * (math.floor(round((c - lo) / sp, 6)) + 1))), ([K(7)], max(lo, lo + sp * (math.ceil(round((c - lo) / sp, 6)) - 1))), ([K(2)], min(hi, lo + sp * (math.floor(round((c - lo) / sp, 6)) + 5))), ([K(12)], max(lo, lo + sp * (math.ceil(round((c - lo) / sp, 6)) - 5))),
                     ([K(8)] * 70, hi), ([K(12)] * 20, lo)):
        r = L.run(E1 + pre + ev + END); note = 'The cutoff has reached one end of the scale.' in mainpage(r).lines
        if r.err or abs(r.G['BDCT'] - want) > 1e-9 or main_ok(r, lo, hi, m, s, round(want, 6), f[5] or 'Your numbers') or note != (len(ev) > 1): bad.append((f, len(ev), r.G['BDCT'], want, note))
C.ok('the arrows on eight scales: Right and Left move the cutoff one step (1, 2 or 5 times a power of ten, the smallest that is at least a 60th of the scale), Up and Down five; at an end of the scale the cutoff stays and the page says "The cutoff has reached one end of the scale."; '
     'the page after each move is SciPy\'s for the new cutoff', not bad, bad[:1] or '')
r = L.run(E1 + [TAP(160, 60)] + END); r2 = L.run(E1 + [TAP(160, 8), TAP(5, 60), TAP(316, 60), TAP(160, 135), TAP(160, 200)] + END); r3 = L.run(E1 + [TAP(10, 60), TAP(310, 100)] + END)
C.ok('a tap in the picture puts the cutoff at the nearest step under the finger (500 for the middle of the GRE scale); taps on the title, the margins, the table and the sentences change nothing; a tap at the far right edge gives the highest score',
     r.G['BDCT'] == 500 and not main_ok(r, 200, 800, 492, 127, 500, 'GRE verbal 1975-76') and st(r2) == PRE[1] and r3.G['BDCT'] == 800 and not r.err and not r2.err and not r3.err, (r.G['BDCT'], st(r2), r3.G['BDCT']))
# ---- number-correct scores ----
NCF = E1 + [S(6), P(2)]; nst = lambda r: (r.G['BDNI'], r.G['BDNM'], r.G['BDNS'], r.G['BDNK'])
nc_lim = lambda n, m: (math.ceil(round(100 * math.sqrt(m * (1 - m / n) * (1 + (n - 1) * .001)), 6)) / 100, math.floor(round(100 * math.sqrt(m * (1 - m / n) * (1 + (n - 1) * .99)), 6)) / 100)
def nc_ok(r, n, m, s, k, i=-2):
    "the page of number-correct scores against SciPy's binomial and beta-binomial"
    t = TX(r, pages(r)[i]); bad = []; p = m / n; v = n * p * (1 - p); rho = (s * s / v - 1) / (n - 1); tt = 1 / rho - 1; a, b = p * tt, (1 - p) * tt; bi, bb = ST.binom(n, p), ST.betabinom(n, a, b)
    try: i1, i2 = t.index('Binomial'), t.index('Beta-binomial'); r1, r2 = t[i1 + 1:i1 + 4], t[i2 + 1:i2 + 4]
    except ValueError: return [t[:6]]
    if t[0] != 'Number right on %d questions. Mean %s, SD %s' % (n, fs(m), fs(s)) or t[i1 - 3:i1] != ['P(X %s %d)' % (GE, k), 'P(X < %d)' % k, 'SD']: bad.append((t[0], t[i1 - 3:i1]))
    if not (agrees(r1[0], float(bi.sf(k - 1)), k == 0) and agrees(r1[1], float(bi.cdf(k - 1)), k == 0) and r1[2] == fx(math.sqrt(m * (1 - m / n)), 2)): bad.append(('binomial', r1, bi.sf(k - 1), math.sqrt(v)))
    if not (agrees(r2[0], float(bb.sf(k - 1)), k == 0) and agrees(r2[1], float(bb.cdf(k - 1)), k == 0) and r2[2] == fx(s, 2) and abs(float(bb.std()) - s) < 1e-6): bad.append(('beta-binomial', r2, bb.sf(k - 1), bb.std()))
    pt = next(fx(p, d) for d in range(5) if d == 4 or abs(half(p, d) - half(p, 4)) < 1e-12)
    if 'The binomial model uses p = %s for every student.' % pt not in t or 'Beta-binomial lets p vary by student as Beta(%s, %s).' % (sh(a), sh(b)) not in t: bad.append(('sentences', pt, sh(a), sh(b), t[-3:]))
    for row in (r1, r2):
        if plain(row[0]) and plain(row[1]) and abs(num(row[0]) + num(row[1]) - 1) > 1e-9: bad.append(('sum', row))
    return bad
r = L.run(NCF + OUT); b_ = nc_ok(r, 40, 26, 7.5, 32); C.ok('the made-up test of 40 questions: P(X %s 32) is 0.0303 by the binomial and 0.2646 by the beta-binomial, SciPy\'s numbers; the SDs are 3.02 and 7.50' % GE, not b_ and '0.0303' in TX(r, pages(r)[-2]) and '0.2646' in TX(r, pages(r)[-2]), b_[:2] or '')
def rand_nc(rng):
    while True:
        n = rng.choice((2, 3, 5, 10, 20, 40, 60, 100, rng.randint(2, 100))); m = round(rng.uniform(n / 100, 99 * n / 100), rng.choice((0, 1, 2)))
        if not n / 100 <= m <= 99 * n / 100: continue
        a, b = nc_lim(n, m)
        if a > b: continue
        return n, m, round(rng.choice((a, b, rng.uniform(a, b))), 2), rng.choice((0, n, rng.randint(0, n)))
bad = []; NC = [rand_nc(rng) for _ in range(60)] + [(2, .69, .68, 1), (2, 1, nc_lim(2, 1)[0], 0), (2, 1, nc_lim(2, 1)[1], 2), (100, 1, nc_lim(100, 1)[0], 0), (100, 99, nc_lim(100, 99)[1], 100), (40, .4, nc_lim(40, .4)[1], 0), (40, 39.6, nc_lim(40, 39.6)[0], 40), (40, 26, 3.08, 32), (40, 26, 18.98, 32), (100, 50, 5.25, 50)]
for f in NC:
    r = L.run(NCF + [S(1), F(*f)] + OUT); b_ = nc_ok(r, *f) if not (r.err or r.msgs) else [r.err, r.msgs]
    if b_: bad.append((f, b_[:2]))
C.ok('%d tests typed into the form, from 2 to 100 questions, means of 1%% and 99%% of the questions, the smallest and the largest SD that the form names, cutoffs of 0, of all questions and between: every proportion, both SDs, p, a and b are SciPy\'s; '
     'only a cutoff of 0 reads exactly 1 and 0' % len(NC), not bad, bad[:1] or '')
r = L.run(NCF + [S(1), F(2, .69, .68, 1)] + OUT); t = TX(r, pages(r)[-2]); k = t.index('Beta-binomial')
C.ok('2 questions, mean 0.69, SD 0.68, cutoff 1: the beta-binomial\'s two parts are 0.56575 and 0.43425, both on a half; the page reads 0.5658 and 0.4342, which add up to 1 (0.5658 and 0.4343 before; found by this standard)', t[k + 1:k + 3] == ['0.5658', '0.4342'], t[k + 1:k + 3])
lo_, hi_ = nc_lim(40, 26)
refusals(L, 'Number-Correct Scores', NCF + [S(1)], [40, 26, 7.5, 32], {0: ([1, 101, 0, -40, 40.5, 1000000], ('Enter a whole number of questions from 2 to 100', 'Nothing was changed')), 1: ([.39, 39.61, 0, -26, 1000000], ('Enter a mean from 0.4 to 39.6', '1% to 99% of the questions', 'Nothing was changed')),
          2: ([lo_ - .01, hi_ + .01, 0, -7.5, 1000000], ('Enter an SD from %s to %s' % (fs(lo_), fs(hi_)), 'more spread than the binomial (SD 3.02)', 'Nothing was changed')), 3: ([-1, 41, 32.5, 1000000], ('Enter a whole number of correct answers from 0 to 40', 'Nothing was changed'))}, '', nst, OUT)
r = L.run(NCF + [S(1), F(10, 5, 2, 3), S(2)] + OUT); r0 = L.run(NCF + OUT); C.ok('Reset after a test of one\'s own: the made-up test and its page are back', nst(r) == (40, 26, 7.5, 32) and TX(r, pages(r)[-2]) == TX(r0, pages(r0)[-2]) and not r.err, nst(r))
r = L.run(NCF + [K(8)] * 9 + [K(7)] * 45 + OUT); pg = [TX(r, i) for i in pages(r)]
C.ok('Right to the last question and Left to 0: the cutoff stops at 40 and at 0, and the page says "The cutoff is already at the highest possible score." and "The cutoff is at 0 correct answers."; at 0 it reads P(X %s 0) = 1 and P(X < 0) = 0' % GE,
     nst(r)[3] == 0 and any('The cutoff is already at the highest possible score.' in z for z in pg) and 'The cutoff is at 0 correct answers.' in pg[-2] and not nc_ok(r, 40, 26, 7.5, 0) and not r.err, pg[-2][-3:])
r = L.run(NCF + [S(1), CANCEL, S(5), K(4)] + OUT); hp = [TX(r, i) for i in pages(r)]; C.ok('Cancel at its form changes nothing; Help there opens the help at page 7, Number-correct scores', nst(r) == (40, 26, 7.5, 32) and any(z[0] == mi('BetaDistLab help 7/11: Number-Correct Scores') for z in hp) and not r.msgs and not r.err, [z[0] for z in hp])
# ---- floor and ceiling ----
ZF = E1 + [S(6), P(3)]; zst = lambda r: (r.G['BDZM'], r.G['BDZS'], r.G['BDZF'], r.G['BDZC'])
z_lim = lambda m, s: (math.ceil(round(100 * (m - 4.5 * s), 6)) / 100, math.floor(round(100 * (m + 4.5 * s), 6)) / 100)
def pc(v):
    q = 100 * v; return next(fx(q, d) + '%' for d, lim in ((1, 9.95), (2, .995), (3, .0995), (4, .00005)) if q >= lim) if q >= .00005 else 'under 0.0001%'
def z_ok(r, m, s, f, c, i=-2):
    "the page of floor and ceiling: the censored mean and SD by an integral, the truncated ones from SciPy's truncated normal curve"
    t = TX(r, pages(r)[i]); bad = []; zf, zc = (f - m) / s, (c - m) / s; pf, pc_ = ST.norm.cdf(zf), ST.norm.sf(zc)
    e1 = zf * pf + zc * pc_ + IN.quad(lambda z: z * ST.norm.pdf(z), zf, zc, epsabs=1e-13, epsrel=1e-13)[0]
    v1 = (zf - e1) ** 2 * pf + (zc - e1) ** 2 * pc_ + IN.quad(lambda z: (z - e1) ** 2 * ST.norm.pdf(z), zf, zc, epsabs=1e-13, epsrel=1e-13)[0]; tn = ST.truncnorm(zf, zc)
    want = {'No limits': [fx(m, 2), fx(s, 2), 'Keep the score'], 'Censored': [fx(m + s * e1, 2), fx(s * math.sqrt(v1), 2), 'Use that limit'], 'Truncated': [fx(m + s * float(tn.mean()), 2), fx(s * float(tn.std()), 2), 'Omit the score']}
    if t[0] != 'Normal model with mean %s and SD %s' % (fs(m), fs(s)) or t[1:4] != [fs(m - 3 * s), fs(m), fs(m + 3 * s)]: bad.append(t[:4])
    for k, w in want.items():
        if k not in t or t[t.index(k) + 1:t.index(k) + 4] != w: bad.append((k, t[t.index(k) + 1:t.index(k) + 4] if k in t else '', w))
    if 'The model puts %s below the floor of %s.' % (pc(pf), fs(f)) not in t or 'The model puts %s above the ceiling of %s.' % (pc(pc_), fs(c)) not in t: bad.append((t[-3:], pc(pf), pc(pc_)))
    return bad
r = L.run(ZF + OUT); b_ = z_ok(r, 100, 15, 40, 160); C.ok('the IQ test with a floor of 40 and a ceiling of 160, 4 SDs from the mean: 0.0032% of the model lies past each limit, and the three means and SDs are the integral\'s and SciPy\'s', not b_ and "A test's score limits do not define the limits of ability." in TX(r, pages(r)[-2]), b_[:2] or '')
def rand_z(rng):
    while True:
        m = round(rng.uniform(-9999, 9999), rng.choice((0, 1, 2))); s = round(10 ** rng.uniform(-1, 2.99), 2); a, b = z_lim(m, s)
        if not .1 <= s <= 999: continue
        f = round(rng.choice((a, rng.uniform(a, m + 3 * s))), 2); c = round(rng.choice((b, f + s / 2, rng.uniform(f + s / 2, b))), 2)
        if a <= f and c <= b and c - f >= s / 2 - 1e-6: return m, s, f, c
bad = []; ZS = [rand_z(rng) for _ in range(60)] + [(100, 15, 32.5, 167.5), (100, 15, 96, 103.5), (100, 15, 32.5, 40), (100, 15, 160, 167.5), (-9999, .1, -9999.45, -9998.55), (9999, 999, 5503.5, 14494.5), (100, 15, 70, 130), (0, 1, -.25, .25)]
for f in ZS:
    r = L.run(ZF + [S(2), F(*f)] + OUT); b_ = z_ok(r, *f) if not (r.err or r.msgs) else [r.err, r.msgs]
    if b_: bad.append((f, b_[:2]))
C.ok('%d models typed into the form: means from %s to 9,999, SDs from 0.1 to 999, limits at 4.5 SDs, limits only half an SD apart (the narrowest; a censored SD lost digits there before it was a sum of squares), both limits on one side of the mean: the same' % (len(ZS), fx(-9999, 0)), not bad, bad[:1] or '')
refusals(L, 'Normal Model and Score Limits', ZF + [S(2)], [100, 15, 40, 160], {0: ([-10000, 10000, 1000000], ('Enter a mean from', '9,999 to 9,999', 'Nothing was changed')), 1: ([.09, 999.01, 0, -15, 1000000], ('Enter an SD from 0.1 to 999', 'Nothing was changed')),
          2: ([32.49, -1000000, 0], ('within 4.5 SDs of the mean, from 32.5 to 167.5', 'Nothing was changed')), 3: ([167.51, 1000000], ('within 4.5 SDs of the mean, from 32.5 to 167.5', 'Nothing was changed'))}, '', zst, OUT)
s0 = zst(L.run(ZF + OUT))
for f in ((100, 15, 160, 160), (100, 15, 152.51, 160), (100, 15, 40, 47.49), (100, 15, 160, 40)):
    r = L.run(ZF + [S(2), F(*f)] + OUT); C.ok('floor %s and ceiling %s, less than half an SD apart: refused, nothing changed' % f[2:], len(r.msgs) == 1 and 'Set the ceiling at least half an SD (7.5 points) above the floor' in r.msgs[0] and 'Nothing was changed' in r.msgs[0] and zst(r) == s0 and not r.err, r.msgs or r.err)
r = L.run(ZF + [S(4)] * 3 + [S(2), CANCEL] + OUT); pg = [TX(r, i) for i in pages(r)]; r2 = L.run(ZF + [S(4)] * 3 + [S(2), F(*zst(r))] + OUT)
C.ok('Widen three times: the limits stop at 32.5 and 167.5, 4.5 SDs from the mean, the page says so, and the form takes the limits that Widen left (a ceiling 0.005 past them was refused before it was mended)',
     zst(r) == (100, 15, 32.5, 167.5) and any('Each limit can be at most 4.5 SDs from the mean.' in z for z in pg) and not z_ok(r, 100, 15, 32.5, 167.5) and not r2.msgs and zst(r2) == zst(r), (zst(r), r2.msgs))
r = L.run(ZF + [S(3)] * 14 + OUT); pg = [TX(r, i) for i in pages(r)]; f, c = zst(r)[2:]
C.ok('Narrow fourteen times: each press moves both limits a third of an SD inward; they stop while still half an SD apart, and the page says "Keep the floor and ceiling at least half an SD apart."', c - f >= 7.5 - 1e-6 and c - f < 7.5 + 10 + 1e-6 and any('Keep the floor and ceiling at least half an SD apart.' in z for z in pg) and not z_ok(r, 100, 15, f, c) and not r.err, (f, c))
r = L.run(ZF + [S(1), S(1), S(1), S(5), K(4)] + OUT); hp = [TX(r, i) for i in pages(r)]; C.ok('View three times comes round to the first picture with the same numbers; Help there opens the help at page 8, Floor and ceiling', r.G['BDZV'] == 1 and hp[2] == hp[5] and any(z[0] == mi('BetaDistLab help 8/11: Floor and Ceiling') for z in hp) and not r.err, [z[0] for z in hp])
# ---- your own scores: lists of every kind ----
QUIZ = [20, 20, 20, 19, 19, 19, 19, 18, 18, 18, 18, 18, 17, 17, 17, 17, 16, 16, 16, 15, 15, 14, 14, 13, 12, 12, 10, 9, 7, 4]
dst = lambda r: (r.G['BDDN'], list(r.G['BDDV']), list(r.G['BDDW']), r.G['BDDL'], r.G['BDDU'])
def own_ok(r, v, w, lo, hi, name, i=-2):
    "the page of your own scores: n, the mean and the SD from the list; the curves fitted to the mean and the SD as shown; the largest gap counted score by score"
    t = TX(r, pages(r)[i]); bad = []; x = np.repeat(np.array(v, float), w) if w else np.array(v, float); n = len(x); m, s = half(float(x.mean()), 2), half(float(x.std(ddof=1)), 2)
    fit = mu_lim(lo, hi)[0] <= m <= mu_lim(lo, hi)[1] and sd_lim(lo, hi, m)[0] <= s <= sd_lim(lo, hi, m)[1]; nd = ST.norm(m, s); a, b = ab(lo, hi, m, s) if fit else (0, 0); bd = ST.beta(a, b, loc=lo, scale=hi - lo) if fit else None
    gn = gb = 0; before = 0
    for u in sorted(set(x)):
        after = float((x <= u).sum()) / n; gn = max(gn, abs(nd.cdf(u) - before), abs(nd.cdf(u) - after)); gb = max(gb, abs(bd.cdf(u) - before), abs(bd.cdf(u) - after)) if fit else 0; before = after
    if 'Scores: %s, n = %s' % (name, fx(n, 0)) not in t or mi('Mean %s, SD %s. Scale %s to %s' % (fx(m, 2), fx(s, 2), fs(lo), fs(hi))) not in t: bad.append((t[2:6], n, m, s))
    k = t.index('Normal curve') if 'Normal curve' in t else None
    if k is None or t[k + 1] != fx(gn, 3) or not agrees(t[k + 2], nd.cdf(lo) + nd.sf(hi)): bad.append(('normal', t[k + 1:k + 3] if k else '', gn, nd.cdf(lo) + nd.sf(hi)))
    if fit and ('Beta curve, a = %s, b = %s' % (sh(a), sh(b)) not in t or t[t.index('Beta curve, a = %s, b = %s' % (sh(a), sh(b))) + 1:][:2] != [fx(gb, 3), '0']): bad.append(('beta', a, b, gb, t[k + 3:k + 6]))
    if not fit and "This mean or SD falls outside the lab's beta fit limits." not in t: bad.append(('no curve', t[k:]))
    return bad
DAT = E1 + [S(1), P(5), S(6), P(4)]
r = L.run(DAT + OUT); b_ = own_ok(r, QUIZ, [], 0, 20, 'a made-up quiz'); t = TX(r, pages(r)[-2])
C.ok('the made-up quiz of 30 students: mean 15.57, SD 4.00; the largest gap is 0.176 for the normal curve and 0.131 for the beta curve, counted score by score against SciPy\'s curves; the normal curve puts 0.1341 off the scale', not b_ and 'Mean 15.57, SD 4.00. Scale 0 to 20' in t and t[t.index('Normal curve') + 1:][:2] == ['0.176', '0.1341'] and '0.131' in t, b_[:2] or t[5:14])
big = [round(.2 * (i % 101), 1) for i in range(100)]
for nm, d1, d2 in (('3 scores', [5, 10, 15], []), ('ties', [10, 10, 12, 12, 12, 15], []), ('one far-out score', [10, 10, 11, 11, 12, 20, 11, 10], []), ('scores of 0.0001 and of the two ends', [.0001, 10, 20, 0], []), ('100 scores, the most', big, []), ('counts in D2', [4, 9, 12, 15, 18, 20], [1, 2, 5, 9, 6, 3]),
                   ('counts of 9,999, the largest', [6, 12, 18], [9999, 9999, 9999]), ('counts of 1', [6, 12, 18, 19], [1, 1, 1, 1]), ('a spread too large for any beta curve', [0, 0, 0, 20, 20, 20], []), ('a mean within 1% of an end', [20, 20, 20, 20, 20, 20, 20, 20, 20, 19], []),
                   ('scores with three decimals', [10.125, 11.375, 12.625, 9.875, 14.001], [])):
    r = L.run(DAT + [S(1), P(2)] + OUT, H={'D1': d1, 'D2': d2}); b_ = own_ok(r, d1, d2, 0, 20, 'your lists D1 and D2' if d2 else 'your list D1') if not (r.err or r.msgs) else [r.err, r.msgs]
    C.ok('D1 and D2, %s: taken; n, the mean, the SD, a, b and both gaps are right, and the lists are as they were' % nm, not b_ and r.H['D1'] == d1 and r.H['D2'] == d2, b_[:2] or '')
r = L.run(DAT + [S(1), P(3)] + OUT, H={'C1': [4, 9, 12, 15, 18, 20], 'C2': [1, 2, 5, 9, 6, 3], 'D1': [], 'D2': [1]}); b_ = own_ok(r, [4, 9, 12, 15, 18, 20], [1, 2, 5, 9, 6, 3], 0, 20, 'your lists C1 and C2') if not (r.err or r.msgs) else [r.err, r.msgs]
C.ok('the same scores in C1 and C2 (Statistics 2Var): the same page, named after C1 and C2, whatever D1 and D2 hold', not b_, b_[:2] or '')
s0 = dst(L.run(DAT + OUT))
for nm, d1, d2, w in (('an empty D1', [], [], 'in D1. You have 0 entries'), ('1 score', [10], [], 'Use 3 to 100 scores in D1'), ('2 scores', [10, 12], [], 'You have 2 entries'), ('101 scores', big + [5], [], 'You have 101 entries'), ('all scores equal', [10] * 5, [], 'The SD rounds to 0.00'),
                      ('a spread that rounds to 0.00', [10] * 9 + [10.01], [], 'The SD rounds to 0.00'), ('lists of different lengths', [5, 10, 15], [1, 2], 'D1 has 3 scores and D2 has 2 counts'), ('a score of 1,000,000', [5, 10, 1000000], [], 'Enter numbers from 0 to 20 in D1'),
                      ('a score below the scale', [5, 10, -.0001], [], 'Enter numbers from 0 to 20 in D1'), ('a count of 0', [5, 10, 15], [1, 0, 2], 'whole numbers from 1 to 9,999 for counts in D2'), ('a count of 2.5', [5, 10, 15], [1, 2.5, 2], 'whole numbers from 1 to 9,999 for counts in D2'),
                      ('a count of 10,000', [5, 10, 15], [1, 10000, 2], 'whole numbers from 1 to 9,999 for counts in D2'), ('a negative count', [5, 10, 15], [1, -3, 2], 'whole numbers from 1 to 9,999 for counts in D2'), ('a word among the scores', [5, 'ten', 15], [], 'Enter numbers from 0 to 20 in D1'),
                      ('a list among the scores', [5, [1, 2], 15], [], 'Enter numbers from 0 to 20 in D1'), ('a number where the list D1 should be', 7, [], 'You have 0 entries')):
    r = L.run(DAT + [S(1), P(2)] + OUT, H={'D1': d1, 'D2': d2}); C.ok('D1 and D2, %s: refused with the reason ("%s"), and the quiz stands' % (nm, w), len(r.msgs) == 1 and w in r.msgs[0] and r.msgs[0].rstrip().endswith(('othing was changed.',)) and dst(r) == s0 and not r.err and r.H['D1'] == d1, r.msgs or r.err)
r = L.run(DAT + [S(1), P(3)] + OUT, H={'C1': [5, 10], 'C2': []}); C.ok('C1 with 2 scores: the sentence names C1 and C2', len(r.msgs) == 1 and 'Use 3 to 100 scores in C1' in r.msgs[0] and 'Counts in C2 are optional' in r.msgs[0], r.msgs)
r = L.run(E1 + [S(6), P(4), S(1), P(2)] + OUT, H={'D1': [5, 10, 15], 'D2': []}); C.ok('scores of 5, 10 and 15 while the main page has the GRE scale: refused, and the sentence names that scale, 200 to 800, and Set', len(r.msgs) == 1 and 'from 200 to 800 in D1. Use Set on the main screen' in r.msgs[0], r.msgs)
r = L.run(DAT + [S(1), NOPICK, S(5), K(4)] + OUT, H={'D1': ['x'], 'D2': 5}); hp = [TX(r, i) for i in pages(r)]
C.ok('Esc at the list "Choose Scores": nothing is read and nothing changes, whatever the lists hold; Help there opens the help at page 9, Your own scores', dst(r) == s0 and not r.msgs and not r.err and any(z[0] == mi('BetaDistLab help 9/11: Your Own Scores') for z in hp), r.msgs or [z[0] for z in hp])
r = L.run(E1 + [S(3), S(4), K(30), S(6), P(1), K(30), S(6), P(2), K(4), S(6), P(3), K(4), S(5), K(4)] + END, H={'D1': 'words', 'D2': [[1]], 'C1': -1, 'C2': ['a']}); C.ok('a session that never asks for the lists never reads them: D1, D2, C1 and C2 full of things that are not scores do no harm', not r.err and not r.msgs)
# ---- point 3: the choices are explained on the help pages, one key away ----
r = L.run(E1 + [S(5)] + [K(30)] * 11 + END); hp = [TX(r, i) for i in pages(r)[2:-1]]; text = ' '.join(' '.join(z[1:-1]) for z in hp)
C.ok('the help has 11 pages, each with its number and name in the title, and the main page comes back after the last', [z[0][:len('BetaDistLab help 11/11')].rstrip(':') for z in hp] == [mi('BetaDistLab help %d/11' % i) for i in range(1, 12)] and mainpage(r).title == mi('GRE verbal 1975-76: mean 492, SD 127'), [z[0] for z in hp])
for what, words in (('numbers are kept to two decimals', 'Set rounds to two decimal places.'), ('the mean stays 1% of the range inside each end', 'Keep the mean at least 1% of the range from each end.'), ('the SD\'s range, and that a refusal names it', 'The SD must be at least 1% of the range. Its upper limit depends on the mean and scale. If the SD is out of range, the lab shows the allowed SDs.'),
                    ('what an arrow does', 'The left and right arrow keys move one step, up and down five. On the GRE verbal scale, one step is 10 points.'), ('a tap goes to the nearest step', 'Tap the graph to move to the nearest step.'), ('how to read a tail that rounds to 0 or 1', 'Read < 0.0001 as less than 1 in 10,000 and > 0.9999 as more than 9,999 in 10,000.'),
                    ('exact 0 and 1 at the ends of the scale', 'The beta CDF is 0 at the lowest possible score and 1 at the highest.'), ('the method of fitting, and that there are others', 'This lab uses only the method of moments.'), ('the decimals of the page Math', 'Math shows the steps and enough decimals to check the result.'),
                    ('what a row of the percentiles is', 'In the 95% row, each model places 95% of scores at or below the score in its column.'), ('the star of the percentiles', 'A red star marks a displayed normal estimate below the lowest or above the highest possible score.'), ('the range of the SD for number-correct scores', 'Set requires an SD above the binomial SD. An error message gives the allowed range.'),
                    ('the plain beta curve from 0 to 1 in place of Lord\'s', 'Lord (1964) used a four-parameter beta model. Here p follows a two-parameter beta distribution on 0 to 1.'), ('Narrow and Widen move about a third of an SD', 'Narrow and Widen move each limit by about a third of an SD per step, within the allowed range.'), ('how many scores a list may hold', 'Put 3 to 100 scores in D1'),
                    ('the curves are fitted to the rounded mean and SD', 'The fit uses the mean and sample SD rounded to two decimals.'), ('the SD divides by (n - 1)', 'Sample variance uses (n %s 1) as its divisor.' % MN), ('the gap describes, it does not test', 'There is no statistical test or p-value.'),
                    ('the assumed correlation of the combined score', 'The combined GRE SD of 233.35 assumes a correlation of 0.55 between sections.'), ('the IQ limits belong to this example', mi('limits of 40 and 160 from the NIH WAIS-IV full scale entry. These limits apply to this example. Other tests may differ.')), ('the limits of the program', 'Main scores range from %s to 99,999. The SD must be at least 1%% of the range. Use 2 to 100 questions for number right or 3 to 100 scores in a list.' % mi('-99,999')),
                    ('it is not for judging a person', "These estimates cannot tell you how to interpret one person's score."), ('what it was checked on', 'G1, G2, and iOS tests and hardware timing are pending.')):
    C.ok('the help says %s: "%s"' % (what, words), words in text, '' if words in text else text[:0])
C.ok('the limits of 4.5 SDs and of half an SD, and the counts from 1 to 9,999, are named where they act: in the sentence that refuses a number past them (checked above)', 'within 4.5 SDs of the mean' in SRC and 'at least half an SD' in SRC and 'whole numbers from 1 to 9,999' in SRC)
C.ok('every sentence that refuses an entry ends "nothing was changed." (%d of them in the program)' % len(re.findall(r'bdMsg\(', SRC)), all(re.search(r'[nN]othing was changed\."\)?;?\s*$', z) for z in re.findall(r'bdMsg\((.*)', SRC)[1:]), [z[-60:] for z in re.findall(r'bdMsg\((.*)', SRC)[1:] if not re.search(r'[nN]othing was changed\."\)?;?\s*$', z)][:2])
C.ok('the second soft key of the page of number-correct scores reads "Reset" ("Example" was a pixel wider than its slot)', 'DRAWMENU({"Set", "Reset", "", "", "Help", "Back"})' in SRC)
C.ok('no page of any session above had two texts on one spot or a text past the edge of the screen (%d sessions)' % L.n, not L.lay, list(L.lay.items())[:2])
C.end()
