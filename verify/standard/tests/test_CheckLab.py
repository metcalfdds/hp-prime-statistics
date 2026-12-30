"""test_CheckLab.py -- the four-point standard (verify/standard/README.md) for CheckLab. Reference: tails of t, F, chi-square and z from the incomplete beta and gamma functions, in kit_dist.py, apart from the program."""
from kit_number import *
from kit_dist import *
P = lambda n: ('pick', n); L = Lab('programs/CheckLab_beta_ver07.txt', 'CHECKLAB'); D = S; DR = {}
for k in ('kzDraw', 'kzTDraw', 'kzHlpPg'): L.wrap(k, (lambda k: lambda f, *a: DR.setdefault(k, []).append(a) or f(*a))(k))
def run(ev, end=(K(4),), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 40), **k)
bad = lambda r: (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
p4 = lambda p: 'below 0.0001' if p < .00005 else 'above 0.9999' if .99995 <= p < 1 else fx(p, 4)
near = lambda s, x, d: (x < .00005 + 1e-9 if s == 'below 0.0001' else x >= .99995 - 1e-9 if s == 'above 0.9999' else abs(float(s.replace(',', '').replace('\u2212', '-')) - x) <= .5001 * 10 ** -d)
def verdict(k, v, a, b, p, ds, dp):
    h, g = .5 * 10 ** -ds, .5 * 10 ** -dp; lo, hi = pv(k, abs(v) + h, a, b), pv(k, max(0, abs(v) - h), a, b); q = pv(k, v, a, b); ok = lo < p + g and hi >= p - g - 1e-13
    return q, lo, hi, 1 if ok else 3 if (p <= .05) != (q <= .05) else 2, int(not ok and k in (1, 4) and lo / 2 < p + g and hi / 2 >= p - g - 1e-13)
def form(k, v, a, b, p, ds, dp): return F(*([v] + ([a] if k in (1, 3) else [a, b] if k == 2 else []) + [p, ds, dp]))
def result(name, k, v, a, b, p, ds, dp, ev=None):
    r = run(ev or [D(1), P(k), form(k, v, a, b, p, ds, dp)])
    if bad(r): return C.ok(name, False, bad(r))
    T = last(r); t = ' | '.join(T); q, lo, hi, ver, one = verdict(k, v, a, b, p, ds, dp); e = []
    lab = {1: 't(%d) = ' % a, 2: 'F(%d, %d) = ' % (a, b), 3: 'chi-square(%d) = ' % a, 4: 'z = '}[k] + fx(v, ds).replace('\u2212', '-')
    if 'As printed: %s, p = %s' % (lab, fx(p, dp)) not in t.replace('\u2212', '-'): e.append(('label', T[1]))
    m = re.search(r'Worked out again: p (is|=) ([^|]*)\. \|', t); e += [] if m and near(m[2], q, 4) else [('p', m and m[2], q)]
    m = re.search(r'rounding: (?:from (.*?) to (.*?)|(below 0.0001) too)\. \|', t); e += [] if m and (hi < .00005 + 1e-9 if m[3] else near(m[1], lo, 4) and near(m[2], hi, 4)) else [('ends', m and m[0], lo, hi)]
    W = {1: 'The printed p-value agrees.', 2: 'The printed p-value does not agree.', 3: 'It does not agree, and the verdict changes.'}; e += [('verdict', ver, T[-14:])] if [w for w in W.values() if w in t] != [W[ver]] else []
    if (ver == 3) != ('one p-value rejects, and the other does not' in t) or (ver == 2) != ('both give the same verdict' in t): e.append('level')
    if one != ('one-tailed p-value (half of it) would agree' in t): e.append(('one tail', one))
    if '0.0000' in t.replace('below 0.0001', ''): e.append('a p-value shown as 0.0000')
    G = r.G['CK_VALS']; e += [] if abs(G[5] - q) <= 1e-9 + 1e-7 * q and G[6] == ver else [('CK_VALS', G)]
    return C.ok(name, not e, e)
fm = lambda v, d: fx(0 if abs(v) < .5 * 10 ** -d else v, d).replace('\u2212', '-')
print('1. A result, and its verdict')
for i, x in enumerate([(1, 2.2, 28, 1, .04, 2, 2), (1, 1.7, 28, 1, .04, 2, 2), (2, 3.1, 2, 57, .03, 2, 2), (3, 3.7, 1, 1, .06, 2, 2), (4, 1.9, 1, 1, .06, 2, 2)]): result('made-up case %d' % (i + 1), *x, ev=[D(2), P(i + 1)])
result('t(20) = 2.20, p = .05: both reject, so the verdict stays', 1, 2.2, 20, 1, .05, 2, 2); result('t(20) = 1.90, p = .05: .05 rejects and .072 does not', 1, 1.9, 20, 1, .05, 2, 2); result('z = 1.70, p = .05: one tail would agree', 4, 1.7, 1, 1, .05, 2, 2); result('t(28) = 1.70, p = .05: one tail', 1, 1.7, 28, 1, .05, 2, 2)
result('t(1) = 12.71, p = .05', 1, 12.71, 1, 1, .05, 2, 2); result('a t below 0', 1, -2.5, 12, 1, .03, 2, 2); result('a statistic of 0', 1, 0, 9, 1, 1, 2, 2); result('F = 0', 2, 0, 3, 9, 1, 2, 2); result('chi-square = 0', 3, 0, 1, 1, 1, 2, 2)
result('z = 9,999', 4, 9999, 1, 1, .0001, 0, 4); result('F = 9,999', 2, 9999, 200, 200, .05, 0, 2); result('chi-square = 9,999 with 199 df', 3, 9999, 199, 1, .5, 0, 2); result('F(1, 1)', 2, 3, 1, 1, .33, 2, 2)
R = random.Random(115); n = 0
for i in range(120):
    k = R.choice([1, 2, 3, 4]); a, b = R.choice([1, 2, 3, 5, 10, 28, 57, 120, 200]), R.choice([1, 2, 4, 12, 60, 200]); ds = R.choice([1, 2, 2, 3]); dp = R.choice([2, 2, 3, 4]); p0 = R.choice([.001, .01, .04, .05, .06, .3]) * R.uniform(.5, 1.6)
    v = round(abs(crit(k, p0 / (2 if k in (1, 4) else 1), a, b)), ds)
    if v > 9000: continue
    p = max(10 ** -dp, round(min(1, R.choice([p0, p0, p0 / 2, p0 * 1.5, .05])), dp)); q, lo, hi, *_ = verdict(k, v, a, b, p, ds, dp); g = .5 * 10 ** -dp
    if min(abs(lo - p - g), abs(hi - p + g), abs(q - .05), abs(lo / 2 - p - g), abs(hi / 2 - p + g)) < 1e-9: continue
    n += 1; result('random %d: kind %d, %s, df %d %d, p = %s' % (n, k, v, a, b, p), k, v, a if k < 4 else 1, b if k == 2 else 1, p, ds, dp)
print('2. The picture says what it shows')
def says(name, ev, *w): r = run(ev); t = last(r); return C.ok(name, not bad(r) and all(any(x in s for s in t) for x in w), (bad(r), t[2:]))
OFF, SM = 'The statistic is off the picture, so no blue area shows.', 'The area beyond the statistic (the p-value) is too small to see.'
says('z = 20: off the picture', [D(1), P(4), F(20, .05, 0, 2)], OFF, 'below 0.0001 too'); says('t(28) = 6: too small to see', [D(1), P(1), F(6, 28, .0001, 2, 4)], SM); says('F(2, 2) = 3, p = .0001: its place is named', [D(1), P(2), F(3, 2, 2, .0001, 2, 4)], 'The statistic for p = 0.0001 would be off the picture.')
says('t(28) = 2.20 has a blue area', [], 'Blue: the area beyond the statistic, which is the p-value.')
print('3. A value of a table')
def area(p): return 'less than 0.0000001' if p < 5e-8 else 'more than 0.9999999' if p >= .99999995 else None
def table(name, k, a, b, tail, v, dc, ev=None):
    r = run(ev or [D(3), D(1), P(k), F(*(([a] if k in (1, 3) else [a, b] if k == 2 else []) + [tail, v, dc]))], end=(K(4), K(4)))
    if bad(r): return C.ok(name, False, bad(r))
    T = [s.replace('\u2212', '-') for s in txt(r, pages(r)[-2])]; t = ' | '.join(T); x = crit(k, tail, a, b); u = round(abs(round(v * 10 ** dc) - round(x * 10 ** dc))); e = []
    nm = {1: "Student's t, df (degrees of freedom) = %d" % a, 2: 'F, df (degrees of freedom) = %d and %d' % (a, b), 3: 'Chi-square, df (degrees of freedom) = %d' % a, 4: 'Normal z'}[k]
    if not T[1].startswith(nm + ', upper tail '): e.append(T[1])
    if fm(v, dc) not in T or fm(x, dc) not in T or 'to two more places: %s.' % fm(x, dc + 2) not in t: e.append(('values', T[2:8], x))
    W = {0: 'The printed value is right.', 1: 'It is off by one in its last place.'}.get(u, 'The printed value is wrong.'); e += [] if W in t else [('verdict', u)]
    if u > 1 and 'It misses by %s units of its last place.' % '{:,}'.format(u) not in t: e.append(('units', u))
    q = gq(a, v) if k == 3 else up(k, v, a, b); m = re.search(r'cuts off an upper tail of (.*?)\. \|', t)
    if not m or (m[1] != area(q) if area(q) else abs(float(m[1]) - q) > 5.1e-8): e.append(('cuts off', m and m[1], q))
    return C.ok(name, not e, e)
table('the page opens with 0.290 for 1.290', 1, 100, 1, .1, .29, 3, ev=[D(3)]); table('3.690 under 0.001', 1, 27, 1, .001, 3.69, 3, ev=[D(3), D(2), P(2)]); table('15.764 for 15.767', 1, 7, 1, .0000005, 15.764, 3, ev=[D(3), D(2), P(3)])
for k, w in ((2, 2.124), (3, 31.41), (4, 1.645)): r = run([D(3), D(1), P(k), ('form', {})], end=(K(4), K(4))); C.ok('the form of kind %d starts with a right value' % k, not bad(r) and r.G['CK_VALS'][9] == 1 and abs(r.G['CK_VALS'][7] - w) < .0006, (bad(r), r.G['CK_VALS']))
table('z printed as 9', 4, 1, 1, .05, 9, 3); table('a negative t', 1, 12, 1, .975, -2.179, 3); table('a tail of 0.0000001', 4, 1, 1, .0000001, 5.199, 3); table('a tail of 0.9999999', 4, 1, 1, .9999999, -5.199, 3); table('off by one', 3, 10, 1, .05, 18.308, 3); table('six decimals', 2, 5, 12, .01, 5.064343, 6)
for i in range(40):
    k = R.choice([1, 2, 3, 4]); a, b = R.choice([1, 2, 4, 9, 30, 120, 200]), R.choice([2, 3, 8, 25, 200]); q = R.choice([.1, .05, .025, .01, .005, .001, .9, .5, .25]); dc = R.choice([2, 3, 3, 4]); x = crit(k, q, a, b); v = round(x, dc) + R.choice([0, 0, 1, -1, 7]) * 10 ** -dc
    if abs(x) > 9000 or (k in (2, 3) and v < 0): continue
    table('random table value %d: kind %d, df %d %d, tail %s' % (i + 1, k, a, b, q), k, a if k < 4 else 1, b if k == 2 else 1, q, round(v, dc), dc)
print('4. Unusual entries')
def refuse(name, open_, f, word, page=1):
    good = F(2.2, 20, .04, 2, 2) if page == 1 else F(20, .05, 1.725, 3); r = run(open_ + [f, CANCEL], end=(K(4),) * page); x = run(open_ + [f, good], end=(K(4),) * page)
    C.ok(name + ': refused in words, and the form comes back', not r.err and not r.left and len(r.msgs) == 1 and word in r.msgs[0] and 'nothing was changed' in r.msgs[0] and not x.err and not x.left and len(x.msgs) == 1, (r.err, r.left, r.msgs, x.err, x.msgs))
A = [D(1), P(1)]; B = [D(3), D(1), P(1)]
for n, f, w in [('decimals 5', F(2.2, 20, .04, 5, 2), 'decimals of the statistic'), ('decimals 1.5', F(2.2, 20, .04, 1.5, 2), 'decimals of the statistic'), ('p decimals 1', F(2.2, 20, .04, 2, 1), 'p-value must be 2, 3, or 4'), ('statistic 10,000', F(10000, 20, .04, 2, 2), '9,999'), ('statistic 1E99', F(1e99, 20, .04, 2, 2), '9,999'), ('2.205 with 2 decimals', F(2.205, 20, .04, 2, 2), 'more decimals'), ('df 0', F(2.2, 0, .04, 2, 2), '1 to 200'), ('df 201', F(2.2, 201, .04, 2, 2), '1 to 200'), ('df 2.5', F(2.2, 2.5, .04, 2, 2), '1 to 200'), ('p 0', F(2.2, 20, 0, 2, 2), '0.0001 to 1'), ('p 1.1', F(2.2, 20, 1.1, 2, 2), '0.0001 to 1'), ('p -0.04', F(2.2, 20, -.04, 2, 2), '0.0001 to 1'), ('p .045 with 2 decimals', F(2.2, 20, .045, 2, 2), 'more decimals')]: refuse(n, A, f, w)
for n, f, w in [('table df 0', F(0, .05, 1.7, 3), '1 to 200'), ('table df 1E99', F(1e99, .05, 1.7, 3), '1 to 200'), ('table df -3', F(-3, .05, 1.7, 3), '1 to 200'), ('tail 0', F(20, 0, 1.7, 3), '0.0000001'), ('tail 1', F(20, 1, 1.7, 3), '0.0000001'), ('tail 5', F(20, 5, 1.7, 3), '0.0000001'), ('printed -10,000', F(20, .05, -10000, 3), '9,999'), ('decimals 7', F(20, .05, 1.7, 7), '0 to 6'), ('1.7251 with 3', F(20, .05, 1.7251, 3), 'more decimals'), ('t(1), tail 0.0000001', F(1, .0000001, 5, 3), '10,000 or more'), ('t(1), tail 0.9999999', F(1, .9999999, 5, 3), '10,000 or more')]: refuse(n, B, f, w, 2)
r = run([D(1), P(3), F(-1, 4, .05, 2, 2), CANCEL]); C.ok('a chi-square below 0 is refused', not r.err and len(r.msgs) == 1 and '0 to 9,999' in r.msgs[0], r.msgs); r = run([D(1), P(2), F(2, 4, 300, .05, 2, 2), CANCEL]); C.ok('the second df of an F is named', not r.err and len(r.msgs) == 1 and 'second degrees' in r.msgs[0], r.msgs)
r = run([D(1), P(1), CANCEL, D(1), P(0), D(2), P(0)]); C.ok('Cancel everywhere changes nothing', not bad(r) and r.G['CK_VALS'][:5] == [1, 2.2, 28, 1, .04], (bad(r), r.G['CK_VALS'])); r = run([D(1), P(1), F([1, 2], 20, .04, 2, 2)]); C.ok('a list in a number field is not taken', not r.err and not r.left and r.msgs[:1] == ['(field refused a list)'], (r.err, r.msgs))
print('5. Help, keys and pages')
for nm, ev, p in (('the result', [], 1), ('the table', [D(3)], 3)):
    r = run(ev + [D(5), K(4)], end=[K(4)] * (1 if p == 1 else 2)); C.ok('Help on %s opens at its own page' % nm, not bad(r) and [a[0] for a in DR['kzHlpPg']] == [p], (bad(r), DR.get('kzHlpPg')))
    r = run(ev + [D(6), P(3), K(4)], end=[K(4)] * (1 if p == 1 else 2)); C.ok('and from the menu', not bad(r) and [a[0] for a in DR['kzHlpPg']] == [p], DR.get('kzHlpPg'))
r = run([D(5)] + [K(8)] * 5); C.ok('five help pages, then back', not bad(r) and [a[0] for a in DR['kzHlpPg']] == [1, 2, 3, 4, 5], (bad(r), DR.get('kzHlpPg'))); C.ok('help says that .05 rejects, and explains df, F(2, 57), upper tail and one tail', has(r, 'So p = .05 rejects.', 'df: the degrees of freedom', 'F(2, 57)', 'Upper tail: the area', 'may have used one tail'))
r = run([D(5), K(8), K(7), K(7), K(4)]); C.ok('Left goes back a page and stops at the first', not bad(r) and [a[0] for a in DR['kzHlpPg']] == [1, 2, 1, 1], DR.get('kzHlpPg'))
r = run([K(33), K(2), D(4), TAP(160, 80), K(33)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and len(DR['kzDraw']) == 1, (bad(r), DR)); r = run([D(3), K(33), TAP(50, 60)], end=(K(4), K(4))); C.ok('nor on the table page', not bad(r) and len(DR['kzTDraw']) == 1, DR)
r = run([K(30), P(2), K(30), P(1), D(3), K(4)], end=(K(30), P(4))); C.ok('the menu changes the page, Esc goes back, Quit ends', not bad(r) and r.val is not None if hasattr(r, 'val') else not bad(r), bad(r))
L.p.withstale = True; r = run([D(1), P(1), F(2.2, 20, .04, 2, 2), D(3)], end=(K(4), K(4))); C.ok('keys still down after a form do no harm', not r.err and not r.left, (r.err, r.left)); L.p.withstale = False
print('Round 127: the small faults of the Virtual Calculator check')
V_ = lambda r, i=-1: visible(r.screens[pages(r)[i]][1])
for v, w in ((.05004, '0.05004'), (.04996, '0.04996'), (.05, '0.0500'), (.0500012, '0.050001'), (.0512, '0.0512'), (.04, '0.0400'), (.00001, 'below 0.0001')): s = L.f('kzP4', v); C.ok('p = %s is written %s' % (v, w), s == w, s)
layout(L); C.end()
