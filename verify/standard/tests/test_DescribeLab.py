"""test_DescribeLab.py -- the four-point standard (verify/standard/README.md) for DescribeLab. References: classes, counts and every statistic with exact fractions from the raw values; the ogive's gray steps column by column."""
from fractions import Fraction as Q
import random
from kit_number import *
L = Lab('programs/DescribeLab_beta_ver05.txt', 'DESCRIBELAB'); D = S; E_ = K(4); DR = {}
def counted(f, *a): DR['n'] = DR.get('n', 0) + 1; return f(*a)
L.wrap('dscDraw', counted)
def steps(f, *a): DR['s'] = DR.get('s', 0) + 1; return f(*a)
L.wrap('dscSteps', steps)
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def M(i): return [D(6), P(i)]
src = open(REPO + 'programs/DescribeLab_beta_ver05.txt', encoding='utf-8').read()
RA, RP, RW = ([int(x) for x in re.search(r'%s := \{([^}]*)\}' % n, src)[1].split(',')] for n in ('dscRA', 'dscRP', 'dscRW'))
class G:
    "a grouped table and its statistics, exactly"
    def __init__(s, x=None, w=None, a=None, unit=1, marks=None, f=None):
        s.x = sorted(Q(str(v)) for v in x) if x else None
        if x:
            w, a, u = Q(str(w)), Q(str(a)), Q(str(unit)); s.b0 = a - u / 2; s.k = math.floor((s.x[-1] - s.b0) / w) + 1; s.f = [0] * s.k
            for v in s.x: s.f[math.floor((v - s.b0) / w)] += 1
        else: m = [Q(str(v)) for v in marks]; w = m[1] - m[0]; s.b0 = m[0] - w / 2; s.k = len(m); s.f = list(f)
        s.w = w; s.n = n = sum(s.f); s.m = [s.b0 + (j + Q(1, 2)) * w for j in range(s.k)]; s.c = [sum(s.f[:j + 1]) for j in range(s.k)]
        s.mean = sum(f * m for f, m in zip(s.f, s.m)) / n; s.v = sum(f * (m - s.mean) ** 2 for f, m in zip(s.f, s.m)) / (n - 1) if n > 1 else None
    def pct(s, p):
        t = Q(s.n * p, 100); j = next(i for i in range(s.k) if s.c[i] >= t); return s.b0 + j * s.w + (t - (s.c[j] - s.f[j])) / s.f[j] * s.w
    def mode(s):
        mx = max(s.f); j = s.f.index(mx); a = mx - (s.f[j - 1] if j else 0); b = mx - (s.f[j + 1] if j + 1 < s.k else 0)
        return None if s.f.count(mx) > 1 else s.b0 + j * s.w + a / Q(a + b) * s.w
    def raw(s):
        x, n = s.x, s.n; h = n // 2; med = lambda z: (z[(len(z) - 1) // 2] + z[len(z) // 2]) / 2; m = sum(x) / n; v = sum((i - m) ** 2 for i in x) / (n - 1) if n > 1 else None
        cnt = {i: x.count(i) for i in set(x)}; top = max(cnt.values()); md = [i for i in cnt if cnt[i] == top]
        return m, med(x), ('none' if top == 1 and n > 0 else 'tie' if len(md) > 1 else md[0]), med(x[:h]) if n > 1 else x[0], med(x[n - h:]) if n > 1 else x[0], v
NM = ['n', 'Mean ' + chr(57344), 'Median', 'Mode', 'Q1', 'Q3', 'IQR', 's', 's²', 'Range', 's, Sheppard']
def stats(name, g, st, raw=True):
    "the texts of page 4 (dscST), against exact numbers"
    q = []; R_ = g.raw() if raw else (0,) * 6; num = lambda s: float(s.replace(',', '').replace('\u2212', '-').replace('≤ ', '')) if s not in ('', 'tie', 'none') else s
    def close(row, col, v):
        t = st[3 * row - 3 + col]
        if v in ('tie', 'none') or v is None: (t == (v or 'none')) or q.append((NM[row - 1], t, v)); return
        d = len(t.split('.')[1]) if '.' in t and 'E' not in t else 0
        if not isinstance(num(t), float) or abs(num(t) - float(v)) > .5 * 10 ** -d + 1e-9 * max(1, abs(float(v))): q.append((NM[row - 1], t, float(v)))
        elif col == 0 and v and 'E' not in t and len(t.replace(',', '').replace('.', '').lstrip('\u2212-≤ 0')) < 4 and d < 2 and float(v) % 1: q.append((NM[row - 1], t, 'too few digits'))
    for row, a, b in ((1, g.n, g.n), (2, g.mean, R_[0]), (3, g.pct(50), R_[1]), (4, g.mode() if g.mode() is not None else 'tie', R_[2]), (5, g.pct(25), R_[3]), (6, g.pct(75), R_[4])): close(row, 0, a); raw and close(row, 1, b)
    if g.n > 1:
        close(8, 0, float(g.v) ** .5); close(9, 0, g.v)
        if raw: close(8, 1, float(R_[5]) ** .5); close(9, 1, R_[5])
    else: q += [x for x in (st[21], st[24]) if x != 'none']
    close(7, 0, g.pct(75) - g.pct(25)); raw and close(7, 1, R_[4] - R_[3])
    if g.n > 1 and len(st) > 30 and st[30] not in ('', 'none') and g.v > g.w ** 2 / 12: close(11, 0, float(g.v - g.w ** 2 / 12) ** .5)
    if abs(num(st[18]) - (num(st[15]) - num(st[12]))) > 1e-9: q.append(('IQR', st[18]))
    if raw and [x for x in st[1:3]] != [fx(g.n, 0), '']: q.append(('n', st[:3]))
    if raw:
        close(10, 1, g.x[-1] - g.x[0])
        for i in (2, 3, 5, 6, 8, 9):
            a, b, c = st[3 * i - 3:3 * i]
            if c and 'E' not in a + b + c and isinstance(num(a), float) and isinstance(num(b), float) and abs(num(a) - num(b) - float(c.replace(',', '').replace('\u2212', '-'))) > 1e-9: q.append(('off by', NM[i - 1], a, b, c))
    close(10, 0, g.k * g.w); return q
print('1. Classes, counts and statistics against exact fractions')
def full(name, r, g, raw=True):
    if bad(r): return C.ok(name, False, bad(r))
    G_ = r.G; q = []
    if [int(x) for x in G_['DSCFQ']] != g.f or abs(float(G_['DSCB0']) - float(g.b0)) > 1e-9 * max(1, abs(float(g.b0))) or abs(float(G_['DSCW']) - float(g.w)) > 1e-9 * float(g.w): q.append((G_['DSCFQ'], g.f, G_['DSCB0'], float(g.b0)))
    q += stats(name, g, list(G_['DSCST']), raw)
    if list(G_['DSC_F']) != list(G_['DSCFQ']) or [round(float(a), 9) for a in G_['DSC_M']] != [round(float(a), 9) for a in g.m]: q.append('exports')
    return C.ok(name, not q, q or '')
full('ages, width 3 from 15', run([D(4)]), G(RA, 3, 15)); full('ages, one width up: 4 from 16', run([K(50)]), G(RA, 4, 16)); full('ages, one width down: 2 from 16', run([K(45)]), G(RA, 2, 16)); full('ages, two widths down: 1 from 17', run([K(45), K(45)]), G(RA, 1, 17))
full('ages, start one lower', run([K(7)]), G(RA, 3, 17)); full('prior convictions', run([D(5), P(2)]), G(RP, 2, 0)); full('weeks', run([D(5), P(3)]), G(RW, 8, 0))
full('ages typed: 5 from 13', run(M(1) + [F(13, 5)]), G(RA, 5, 13)); full('ages typed: 270, one class', run(M(1) + [F(17, 270)]), G(RA, 270, 17)); full('ages typed: width 1', run(M(1) + [F(17, 1)]), G(RA, 1, 17))
def mine(x): return run([D(5), P(4), P(1)], H={'C1': x})
rnd = random.Random(5); LS = {'halves': [round(rnd.uniform(2, 9) * 2) / 2 for _ in range(60)], 'below 0': [rnd.randint(-40, 25) for _ in range(75)], 'hundredths': [round(rnd.gauss(1.5, .02), 2) for _ in range(120)], 'thousands': [rnd.randint(20000, 90000) for _ in range(50)], 'two values': [3, 8], 'five equal and one more': [7, 7, 7, 7, 7, 9]}
for n, x in LS.items():
    r = mine(x)
    if bad(r): C.ok('my list, ' + n, False, bad(r)); continue
    full('my list, ' + n, r, G(x, repr(float(r.G['DSCW'])), repr(round(float(r.G['DSCL1']), 6)), repr(float(r.G['DSCU']))))
r = mine([5]); C.ok('a list of one value: one class, s is none', not bad(r) and list(r.G['DSCFQ']) == [1] and r.G['DSCST'][21] == 'none', (bad(r), r.G['DSCST'][:3])); r = mine([4] * 9); C.ok('nine equal values: s = 0', not bad(r) and list(r.G['DSCFQ']) == [9] and float(r.G['DSCGS'][2]) == 0, bad(r))
r = run([D(5), P(5), P(1), P(1)], H={'C1': [10, 20, 30, 40], 'C2': [1, 5, 3, 2]}); full('my table of marks and counts', r, G(marks=[10, 20, 30, 40], f=[1, 5, 3, 2]), False)
r = run([D(5), P(5), P(1), P(1)], H={'C1': [24.5, 34.5, 44.5], 'C2': [0, 100000, 7]}); full('my table, a class without values', r, G(marks=[24.5, 34.5, 44.5], f=[0, 100000, 7]), False)
print('2. The ogive: the gray steps are those of every column, worked out once')
def gray(name, r):
    g = r.G; lo = float(g['DSCB0']) - float(g['DSCW']) / 2; hi = float(g['DSCB0']) + (float(g['DSCK']) + .5) * float(g['DSCW']); x = [float(v) for v in g['DSCSRT']]; n = len(x); py = 160; want = []
    for c in range(37, 313):
        v = lo + (c - 36) / 276 * (hi - lo); y = 160 - int(sum(i <= v for i in x) / n * 130 + .5)
        if y != py: want.append((c, y)); py = y
    got = list(zip([int(v) for v in g['DSCOX']], [int(v) for v in g['DSCOY']])); C.ok(name, not bad(r) and got == want, bad(r) or (len(got), len(want), [p for p in zip(got, want) if p[0] != p[1]][:3]))
gray('ages', run([D(3)])); gray('ages, width 1', run(M(1) + [F(17, 1), D(3)])); gray('prior convictions', run([D(5), P(2), D(3)])); gray('hundredths', run([D(5), P(4), P(1), D(3)], H={'C1': LS['hundredths']})); gray('1,200 finer values', run([D(5), P(4), P(1), D(3)], H={'C1': [round(rnd.gauss(50, 9), 5) for _ in range(1200)]}))
r = run([D(3), K(2), K(2), K(12), TAP(100, 60), TAP(100, 120), D(1), D(3)]); C.ok('eight draws of the ogive, one working out', not bad(r) and DR['s'] == 1, DR); r = run([D(3), K(50), K(8)]); C.ok('new classes, new steps', DR['s'] == 3, DR); gray('after new classes', r)
for p, y in ((77, 60), (31, 120)): r = run([D(3), TAP(100, y)]); g = G(RA, 3, 15); T = ' '.join(last(r)); C.ok('a tap at %d%%: the percentile from the table' % p, not bad(r) and 'P%d = %s: ' % (p, fx(float(g.pct(p)), 2)) in T, T[-220:])
print('3. The statistics in words')
r = run([D(4)] + [K(12)] * 10); W = ['n: how many', 'Mean: the sum', 'Median: half', 'Mode: where', 'Q1, the first quartile', 'Q3, the third quartile', 'IQR, the interquartile range', 's, the standard deviation', 'The variance', 'Range: the greatest', 's, corrected']
seen = [t for i in pages(r) for t in txt(r, i)]; C.ok('each row says what it is', not bad(r) and all(any(t.startswith(w) for t in seen) for w in W[1:]), [w for w in W if not any(t.startswith(w) for t in seen)])
r = run([D(4), K(2)]); C.ok('n too', any(t.startswith(W[0]) for t in last(r)), last(r)[-4:]); C.ok('the mode is no longer said to spread its class evenly', 'quartiles, mode' not in src and any('fullest class, nearer its larger neighbor' in t for t in seen))
print('4. Forms: the limits on the form, and what was typed comes back')
def form(name, vals, w, n=1):
    r = run(M(1) + [F(*vals), ('form', [None, None]), CANCEL]); C.ok('%s: %s refused, and again when OK is pressed on it; the classes stay' % (name, vals), not bad(r) and len(r.msgs) == 2 * n and w in ' '.join(r.msgs[:n]) and r.G['DSCW'] == 3 and r.G['DSCL1'] == 15, (bad(r), r.msgs))
form('width', (15, 0), '1 or more here'); form('width', (15, -3), '1 or more here'); form('width', (15, 271), 'width 270'); form('width', (15, 2.5), "whole multiple of the data's unit, 1"); form('start', (14, 3), 'from 15 to 17', 2); form('start', (18, 3), 'from 15 to 17', 2); form('start', (15.5, 3), "whole multiple of the data's unit, 1")
r = run(M(1) + [CANCEL]); hp = str(r.forms); C.ok('the form names the limits', 'From 1 to 270, a whole number' in hp and 'Must hold the least value, 17' in hp, hp)
for v in (0, 100, 50.5, -1): r = run(M(3) + [F(v), ('form', [None]), CANCEL]); C.ok('percent %s: refused twice, the marker stays' % v, not bad(r) and len(r.msgs) == 2 and '1 to 99' in r.msgs[0] and r.G['DSCOP'] == 50, (bad(r), r.msgs))
for v in (1, 99): r = run(M(3) + [F(v)]); C.ok('percent %s is taken' % v, not bad(r) and not r.msgs and r.G['DSCOP'] == v and any('P%d = ' % v in t for t in last(r)), bad(r))
r = run(M(1) + [('form', [[1, 2], 3])]); C.ok('a list is not taken by the number field', not r.err and r.G['DSCL1'] == 15, r.err)
B = 'so nothing was changed'
for n, c1, c2, w in (('marks that fall', [30, 20, 10], [1, 2, 3], 'must rise'), ('marks of two widths', [10, 20, 40], [1, 2, 3], 'one width, 10'), ('a count of 1.5', [10, 20, 30], [1, 1.5, 3], 'whole numbers from 0 to 100,000'), ('a count of 100,001', [10, 20, 30], [1, 100001, 3], 'whole numbers from 0 to 100,000'), ('a count below 0', [10, 20, 30], [1, -1, 3], 'whole numbers from 0 to 100,000'), ('counts all 0', [10, 20, 30], [0, 0, 0], 'all 0')):
    r = run([D(5), P(5), P(1), P(1)], H={'C1': c1, 'C2': c2}); C.ok('my table, %s: refused' % n, not bad(r) and len(r.msgs) == 1 and w in r.msgs[0] and B in r.msgs[0] and r.G['DSCSRC'] == 1, (bad(r), r.msgs))
r = run([D(5), P(4)]); C.ok('no list yet: said, nothing changed', not bad(r) and 'No list of C0-C9' in ' '.join(r.msgs) and r.G['DSCSRC'] == 1, (bad(r), r.msgs))
print('5. Keys, waiting, help and layout')
r = run([K(33), K(42), TAP(300, 200), K(47)]); C.ok('keys and taps without a job draw nothing', not bad(r) and DR['n'] == 1, DR); r = run([D(2), TAP(315, 100), TAP(5, 60)]); C.ok('a tap beside the histogram draws nothing', not bad(r) and DR['n'] == 2, DR)
L.p.withstale = True; r = run(M(1) + [F(15, 5)] + M(3) + [F(20)]); C.ok('a key still down after a form does nothing', not bad(r) and r.G['DSCW'] == 5 and r.G['DSCOP'] == 20 and r.G['DSCVIEW'] == 3, bad(r)); L.p.withstale = False
BU = []; L.wrap('dscBusy', lambda f, *a: BU.append(a[0]) or f(*a)); r = run([D(5), P(4), P(1), D(4), K(30), K(1)], H={'C1': list(range(1, 1502))}); C.ok('a box says so while it counts and works', not bad(r) and any('1,501 values' in b for b in BU) and any('Working' in b for b in BU), (bad(r), BU))
for v, p in ((1, 3), (2, 4), (3, 5), (4, 6)): r = run([D(v)] + M(4) + [E_]); C.ok('Help on page %d opens help page %d' % (v, p), not bad(r) and any('help %d/9' % p in t for i in pages(r) for t in txt(r, i)) and not any('help %d/9' % (p - 1) in t for i in pages(r) for t in txt(r, i)), bad(r))
r = run(M(5) + [K(1)] * 9); H = [txt(r, i) for i in pages(r) if any(' help ' in t for t in txt(r, i))]; A = ' '.join(t for h in H for t in h); C.ok('nine help pages, in order', not bad(r) and [h[0].split(':')[0] for h in H] == ['DescribeLab help %d/9' % i for i in range(1, 10)], bad(r))
for w in ('standard deviation', 'IQR, the interquartile', '40 classes at most', '10,000 values', 'Sturges HA (1926)', 'beta ver05'): C.ok('help says: ' + w, w in A)
T = txt(r, 0); g = G(RA, 3, 15); C.ok('the opening page: what to do, the version, and an example that the Data menu has', 'How many men in the example had each number of' in T and 'beta ver05' in T and 'Tap Data and choose Rossi: prior convictions.' in T, T)
for i in (1, 7, 10, 11): r = run([D(4)] + [K(2)] * ((2 - i) % 11) + [K(30)]); C.ok('row %d: its box' % i, not bad(r) and r.msgs, bad(r))
for i in (2, 3, 4, 5, 6, 8, 9): r = run([D(4)] + [K(12)] * (i - 2) + [K(30), K(1)]); T = [t for j in pages(r) for t in txt(r, j)]; C.ok('row %d: its work ends in the number shown' % i, not bad(r) and any(t.endswith(r.G['DSCST'][3 * i - 3]) and '=' in t for t in T), bad(r))
print('Round 127: the small faults of the Virtual Calculator check')
r = run([D(5), P(5), P(1), P(1)], H={'C1': [10, 20, 30, 40], 'C2': [1, 5, 3, 2]}); C.ok('a typed table: the word Table stands once in the title', not bad(r) and has(r, 'Table C1, C2') and not has(r, 'Table: Table'), last(r)[:3])
for k in (5, 9, 12, 19, 25, 40):
    r = mine([v for v in range(k) for _ in range(2)]); r = run([D(5), P(4), P(1)] + M(1) + [F(0, 1), D(2)], H={'C1': [v for v in range(k) for _ in range(2)]}); V = [(t[2], float(t[1].replace('\u2212', '-'))) for t in visible(r.screens[pages(r)[-1]][1]) if re.fullmatch(r'[\u2212-]?\d+\.5', t[1])]; V.sort(); st_ = {round(b[1] - a[1], 6) for a, b in zip(V, V[1:])}
    C.ok('%d classes of width 1: the labels under the histogram have even steps' % k, not bad(r) and len(V) > 2 and len(st_) == 1, (bad(r), V))
C.ok('no line is cut and no text runs into another on any screen of this test', not L.lay, L.lay)
C.end()
