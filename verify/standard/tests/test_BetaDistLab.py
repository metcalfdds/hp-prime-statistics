"""test_BetaDistLab.py -- the four-point standard (verify/standard/README.md) for BetaDistLab, a candidate. References: every percent of a page worked out again, with SciPy, from the numbers that the page itself shows; the form's limits in exact hundredths; SciPy's binomial, beta-binomial and truncated normal."""
import glob
from fractions import Fraction as Fr
from scipy import stats as SS
from kit_lab import *
PATH = (glob.glob(REPO + 'candidates/BetaDistLab_beta_ver*.txt') + glob.glob(REPO + 'programs/BetaDistLab_beta_ver*.txt'))[0]
L = Lab(PATH, 'BETADISTLAB'); E_ = K(4); M = '\u2212'
def run(ev, end=(E_,), **k): return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 60), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def num(v):
    q = half(v, 2); return fx(q, 0) if q == int(q) else fx(q, 1) if abs(q * 10 - round(q * 10)) < 1e-9 else fx(q, 2)
def pct(p, q, d=2):
    if p <= 0: return '0%'
    if q <= 0: return '100%'
    t = 1e-6 if d == 4 else 1e-4
    if p < t: return 'under ' + fx(100 * t, d) + '%'
    if q < t: return 'over ' + fx(100 - 100 * t, d) + '%'
    if d == 4 and p < .001: return fx(100 * p, 4) + '%'
    if d == 4 and q < .001: return fx(100 - 100 * q, 4) + '%'
    return fx(100 * p, 2) + '%'
def val(t): return float(t.replace(',', '').replace(M, '-'))
def main_page(name, r, i=-1, title=None, note=None):
    "every number of the main page from the numbers that the page shows: the scale, the mean, the SD and the cutoff"
    if bad(r): return C.ok(name, False, bad(r))
    T = [mi(t) for t in txt(r, pages(r)[i])]; q = []
    m = re.match(r'Scores from (\S+) to (\S+)\.  Mean (\S+), SD (\S+)\.$', next((t for t in T if t.startswith('Scores from')), ''))
    c = re.match(r'At or below (\S+):', next((t for t in T if t.startswith('At or below')), ''))
    if not m or not c: return C.ok(name, False, T)
    lo, hi, mu, sd = (val(x) for x in m.groups()); cu = val(c.group(1)); w = hi - lo; mm = (mu - lo) / w; t_ = mm * (1 - mm) / (sd / w) ** 2 - 1; a, b = mm * t_, (1 - mm) * t_
    x = (cu - lo) / w; tiny = lambda v: max(1e-300, float(v)); nl, nu = tiny(SS.norm.cdf(cu, mu, sd)), tiny(SS.norm.sf(cu, mu, sd)); out = tiny(SS.norm.cdf(lo, mu, sd)) + tiny(SS.norm.sf(hi, mu, sd))
    bl, bu = (0, 1) if x <= 0 else (1, 0) if x >= 1 else (tiny(SS.beta.cdf(x, a, b)), tiny(SS.beta.sf(x, a, b)))
    for t in ('Beta curve: shapes a = %s and b = %s.' % (fx(a, 3), fx(b, 3)), 'At or below %s:  normal %s,  beta %s' % (num(cu), pct(nl, nu), pct(bl, bu)), 'Above %s:  normal %s,  beta %s' % (num(cu), pct(nu, nl), pct(bu, bl)),
              'Normal curve outside %s to %s (red): %s.' % (num(lo), num(hi), pct(out, 1 - out))): mi(t) in T or q.append(t)
    if title and mi('BetaDistLab: ' + title) not in T: q.append(title)
    if note and mi(note) not in T: q.append(note)
    v = [float(z) for z in r.G['BD_VALS']]
    if r.ended and (v[:5] != [lo, hi, mu, sd, cu] or abs(v[8] - bl) > 1e-9 or abs(v[7] - nl) > 1e-12): q.append(v)
    return C.ok(name, not q, (q, T) if q else '')
print('1. The two curves: every number of the page from the numbers that it shows')
main_page('the start: GRE verbal, 1975-76, a cutoff of 700', run([]), title='GRE verbal, 1975-76')
TT = ['GRE verbal, 1975-76', 'GRE quantitative, 1975-76', 'GRE V + Q, assumed r = 0.55', 'IQ scale, an example test', 'an easy quiz (made-up)']
for i, t in enumerate(TT): main_page('preset %d: %s' % (i + 1, t), run([S(1), P(i + 1)]), title=t, note="The preset's numbers are in place.  Its percents are estimates.")
r = run([S(1), P(3)]); C.ok('the design note\'s three benchmark values: 0.947726, 0.834578 and, with the SD as the note has it, 0.934190', all(abs(a - b) < 5e-7 for a, b in (
    (float(run([]).G['BD_VALS'][8]), .947726), (float(run([S(1), P(2)]).G['BD_VALS'][8]), .834578), (float(L.f('bdTails', 2.8150032, 2.7962988, 0.8, 0.2)[0]), .934190))) and abs(float(r.G['BD_VALS'][8]) - SS.beta.cdf(.8, *(lambda m, v: (m * (m * (1 - m) / v - 1), (1 - m) * (m * (1 - m) / v - 1)))(602 / 1200, (233.35 / 1200) ** 2))) < 1e-9)
ED = [S(2)]
for v in ((0, 100, 50, 10, 50), (0, 100, 1, 2.5, 3), (0, 100, 99, 2.5, 120), (0, 100, 50, 45, -20), (-1000, 10000, 4500, 110, 4500), (0, 1, .5, .01, .5), (9999, 10000, 9999.5, .2, 9999.5), (200, 800, 492, 127, 80), (200, 800, 492, 127, 920), (0, 10, 5, 4.5, 5), (0, 10, 2, 3.6, 0), (0, 10, 2, .1, 2)):
    main_page('typed %s' % (v,), run(ED + [F(*v)]), title='GRE verbal, 1975-76' if v[:4] == (200, 800, 492, 127) else 'your numbers')
r = run(ED + [F(0, 50, 31.456, 9.999, 40.004)]); main_page('typed with more than 2 decimals: kept to 2 decimals, and the page says so', r, title='your numbers', note='Numbers are kept to 2 decimals, so yours were rounded.')
r = run([S(1), P(5), S(2), F(None, None, None, None, 95)]); main_page('only the cutoff typed: the preset\'s title stays, and no old number', r, title='an easy quiz (made-up)'); C.ok('  the old cutoff is gone', not find(r, 'below 90', pages(r)[-1]))
for x in (10, 53, 54, 160, 231, 266, 267, 310): main_page('a finger on the plot at column %d' % x, run([TAP(x, 70)]))
r = run([K(8)] * 60); main_page('the right arrow 60 times: the cutoff stops at the end of the window, 920', r); C.ok('  at 920', 'At or below 920:  normal 99.96%,  beta 100%' in last(r), last(r)); r = run([K(7)] * 140, tmax=120); C.ok('the left arrow 140 times: it stops at 80', 'At or below 80:  normal 0.06%,  beta 0%' in last(r), last(r))
r = run([S(3)]); main_page('CDF: the same numbers', r); C.ok('  and the line under the title says what the curves are', 'Each curve: the proportion of scores at or below a score.' in last(r) and not find(r, 'Blue: normal curve', pages(r)[-1]))
print('2. The form of the two curves: unusual entries')
st = lambda r: [float(z) for z in r.G['BD_VALS']]
refusals(L, 'the scale', [K(1), S(2)], [200, 800, 492, 127, 700], {0: ([-1001, -1000.01, 10000, 1e99, 799.5], ['must be']), 1: ([200.99, 10000.01, -5, 150, 1e99], ['must be']), 2: ([205.99, 794.01, 200, 800, 0, 1e7], ['the mean must be from 206 to 794']),
                                                                3: ([5.99, 269.91, 0, -3, 1e7], ['the SD must be from 6 to 269.9']), 4: ([79.99, 920.01, -1e7, 1e99], ['the cutoff must be from 80 to 920'])}, 'Nothing was changed', st, [E_], [CANCEL, E_], [E_])
for v in ((-1000, 10000, 4500, 110, 4500), (9999, 10000, 9999.5, .2, 9999.5), (200, 800, 206, 6, 80), (200, 800, 794, 6, 920), (200, 800, 492, 269.9, 700)):
    r = run(ED + [F(*v)]); C.ok('the ends are taken: %s' % (v,), not bad(r) and not r.msgs and st(r)[:5] == list(map(float, v)), (bad(r), r.msgs))
print('3. Number-correct scores')
def items(name, r, n, mu, sd, k, i=-1):
    if bad(r): return C.ok(name, False, bad(r))
    T = txt(r, pages(r)[i]); p = mu / n; rr = (sd * sd / (n * p * (1 - p)) - 1) / (n - 1); ab = 1 / rr - 1; a, b = p * ab, (1 - p) * ab; q = []
    bu, bl, bbu, bbl = SS.binom.sf(k - 1, n, p), SS.binom.cdf(k - 1, n, p), SS.betabinom.sf(k - 1, n, a, b), SS.betabinom.cdf(k - 1, n, a, b)
    for t in ('Binomial (blue): every student has p = %s; its SD is %s.' % (fx(p, 3), fx((n * p * (1 - p)) ** .5, 2)), 'Beta-binomial (green): p differs by student, Beta(%s, %s).' % (fx(a, 2), fx(b, 2)),
              '%d or more: binomial %s, beta-binomial %s' % (k, pct(bu, bl), pct(bbu, bbl)), 'Fewer than %d: binomial %s, beta-binomial %s' % (k, pct(bl, bu), pct(bbl, bbu))): t in T or q.append(t)
    if not any(t.startswith('%d items.  Mean %s correct, SD %s.' % (n, num(mu), num(sd))) for t in T): q.append('first line')
    if abs(sum(float(z) for z in r.G['BDBBP']) - 1) > 1e-10 or abs(sum(float(z) for z in r.G['BDBINP']) - 1) > 1e-10: q.append('sums')
    return C.ok(name, not q, (q, T) if q else '')
IT = [S(4)]; items('the start: 40 items, a mean of 26, an SD of 6.5, a cutoff of 32', run(IT + [S(6)]), 40, 26, 6.5, 32, -2)
for v in ((5, .25, .5, 0), (5, 4.75, 1.04, 5), (60, 57, 9.53, 60), (60, 3, 2.13, 1), (60, 30, 28.48, 30), (40, 26, 3.56, 32), (40, 26, 18.12, 0), (17, 8.5, 4, 17), (20, 12, 4.13, 15)):
    items('typed %s' % (v,), run(IT + [S(1), F(*v), S(6)]), *v, i=-2)
for x, k in ((10, 0), (16, 0), (22, 0), (23, 1), (34, 2), (160, 20), (302, 40), (318, 40)): items('a finger on the bars at column %d: a cutoff of %d' % (x, k), run(IT + [TAP(x, 70), S(6)]), 40, 26, 6.5, k, -2)
sti = lambda r: [float(r.G[g]) for g in ('BDIN', 'BDIM', 'BDIS', 'BDIK')]
refusals(L, 'the test', [K(1), S(4), S(1)], [40, 26, 6.5, 32], {0: ([4, 61, 40.5, 0, -3, 1e7], ['whole number from 5 to 60']), 1: ([1.99, 38.01, 0, 40, -1], ['the mean must be from 2 to 38']),
                                                              2: ([3.55, 18.13, 3.01, 0, -1, 1e7], ['the SD must be from 3.56 to 18.12', "above the binomial model's own SD"]), 3: ([-1, 41, 2.5, 1e7], ['whole number from 0 to 40'])}, 'Nothing was changed', sti, [E_, E_], [CANCEL, E_, E_], [E_, E_])
C.ok('the lowest SD that the form takes, 3.56, is above the binomial model\'s own SD of 3.02', 3.56 > (40 * .65 * .35) ** .5 and fx((40 * .65 * .35) ** .5, 2) == '3.02')
print('4. Floor and ceiling')
def floor(name, r, f, c, view, i=-2):
    if bad(r): return C.ok(name, False, bad(r))
    T = txt(r, pages(r)[i]); a, b = (f - 100) / 15, (c - 100) / 15; pl, pu = SS.norm.cdf(a), SS.norm.sf(b); tm, tv = SS.truncnorm.stats(a, b, loc=100, scale=15, moments='mv'); q = []
    d1, d2, z = SS.norm.pdf(a), SS.norm.pdf(b), 1 - pl - pu; mc = a * pl + b * pu + d1 - d2; vc = a * a * pl + b * b * pu + z + a * d1 - b * d2 - mc * mc
    W = ['This example test reports scores only from %d to %d.' % (f, c), 'Below %d: %s of people.   Above %d: %s.' % (f, pct(pl, 1 - pl, 4), c, pct(pu, 1 - pu, 4)), 'The range of the test is not the range of ability.']
    W += ['Censored: they are tested, and reported as %d or as %d.' % (f, c), 'All reported scores: mean %s, SD %s.' % (fx(100 + 15 * mc, 2), fx(15 * vc ** .5, 2))] if view == 0 else ['Truncated: they are left out of the data altogether.', 'The scores that remain: mean %s, SD %s.' % (fx(float(tm), 2), fx(float(tv) ** .5, 2))]
    for t in W: t in T or q.append(t)
    return C.ok(name, not q, (q, T) if q else '')
FL = [S(6), P(5)]; floor('the start: 40 to 160, censored', run(FL + [S(6)]), 40, 160, 0); floor('Trunc', run(FL + [S(1), S(6)]), 40, 160, 1); floor('Trunc, then Censor', run(FL + [S(1), S(1), S(6)]), 40, 160, 0)
for f, c in ((40, 130), (95, 105), (40, 105), (95, 160), (70, 130), (85, 115)):
    for vw in (0, 1): floor('typed %d and %d, %s' % (f, c, ('censored', 'truncated')[vw]), run(FL + [S(1)] * vw + [S(2), F(f, c), S(6)]), f, c, vw)
for x, f, c in ((10, 40, 160), (27, 40, 160), (100, 73, 160), (159, 95, 160), (160, 40, 105), (250, 40, 141), (310, 40, 160)): floor('a finger on the plot at column %d' % x, run(FL + [TAP(x, 70), S(6)]), f, c, 0)
stf = lambda r: [float(r.G['BDFL']), float(r.G['BDCE'])]
refusals(L, 'the two limits', [K(1), S(6), P(5), S(2)], [40, 160], {0: ([39, 96, 40.5, -1, 1e7], ['the floor must be a whole number from 40 to 95']), 1: ([104, 161, 110.5, 0, 1e7], ['the ceiling must be a whole number from 105 to 160'])}, 'Nothing was changed', stf, [E_, E_], [CANCEL, E_, E_], [E_, E_])
print('5. The student\'s own scores')
OWN = [S(6), P(6)]; d = [float(200 + (i * 37) % 601) for i in range(300)]; r = run(OWN, H={'D1': list(d)}); mu = sum(d) / 300; sd = (sum((x - mu) ** 2 for x in d) / 299) ** .5
main_page('300 scores in D1: the mean and the SD with (n - 1), kept to 2 decimals', r, title='your scores in D1', note='Mean and SD are from your 300 scores in D1.  Tap CDF.')
C.ok('  they are the list\'s own, and the page counts the scores at or below the cutoff', not bad(r) and st(r)[2:4] == [half(mu, 2), half(sd, 2)] and 'In D1: %d of 300 scores (%s%%) at or below 700.' % (sum(x <= 700 for x in d), fx(100 * sum(x <= 700 for x in d) / 300, 2)) in last(r), (st(r)[2:4], mu, sd, last(r)))
for name, h, w in (('no D1 (in this runner a list that was never filled reads as an empty one)', {}, 'holds 0,'), ('one score', {'D1': [500.0]}, 'holds 1,'), ('an empty list', {'D1': []}, 'holds 0,'), ('1,001 scores', {'D1': [500.0] * 1001}, 'holds 1,001,'), ('a score outside the scale', {'D1': [300.0, 199.0]}, 'Value 2 of list D1 is outside the scale on the page, 200 to 800'),
                   ('all scores equal', {'D1': [500.0] * 5}, 'an SD of 0'), ('all but one at an end', {'D1': [200.0] * 9 + [210.0]}, 'a mean of 201'), ('half at each end', {'D1': [200.0, 800.0] * 4}, 'the SD must be from 6 to 270')):
    r = run(OWN, H=h); C.ok('%s: refused with a sentence, and nothing changes' % name, not bad(r) and len(r.msgs) == 1 and w in r.msgs[0] and st(r)[:5] == [200, 800, 492, 127, 700], (bad(r), r.msgs))
r = run(OWN + [S(2), F(None, None, 500, None, None)], H={'D1': list(d)}); main_page('Edit after the scores: they are set aside, and the page says so', r, title='your numbers', note='Your D1 scores were set aside, because the numbers changed.'); C.ok('  no count of D1 stays on the page', not find(r, 'In D1', pages(r)[-1]))
print('6. Choices explained, Help, and the layout')
r = run([S(5)] + [K(8)] * 7); H = [txt(r, i) for i in pages(r)]; A_ = ' '.join(t for h in H for t in h)
C.ok('Help: six pages in order, after the first page on reading the result (which this runner does not keep as a screen of its own; the verify script and the Virtual Calculator show it)', not bad(r) and [h[0].split(':')[0] for h in H if h and h[0].startswith('BetaDistLab help')] == ['BetaDistLab help %d/6' % i for i in range(1, 7)], bad(r))
for w in ('from 1% of the width of the scale up to', '90% of the largest SD that the mean allows', 'least 1% of the width inside each end', "this program's own", 'Numbers are kept to 2 decimals', 'ASSUMES a correlation of 0.55', 'an assumption, not a published',
          'is an estimate from a model, not a historical percentile rank', 'made-up numbers', 'only an SD above the binomial model\'s own', 'which divides by (n - 1)', '2 to 1,000 scores', 'orange bar is 4 pixels for each 1%', 'A percent shows 2 decimals (4 for a small one on the floor',
          "a normal curve is a model's guess", 'are not counts of real people', 'Table 327.10, the row for 1976', 'Research Bulletin RB-64-06', 'not yet on a calculator', 'not validated for forensic'):
    C.ok('help says: %s' % w, w in A_ or w in A_.replace('  ', ' '))
r = run(IT + [S(5), E_, S(6)]); C.ok('Help on the page of number-correct scores opens page 4', any(t.startswith('BetaDistLab help 4/6') for i in pages(r) for t in txt(r, i)), bad(r)); r = run(FL + [S(5), E_, S(6)]); C.ok('Help on the page of the floor and the ceiling opens page 5', any(t.startswith('BetaDistLab help 5/6') for i in pages(r) for t in txt(r, i)), bad(r))
T = txt(L.run([K(1), E_]), 0); C.ok('the opening page: the question, the supplied example and the version', 'Can a normal curve fit scores that have a lowest' in T and 'The first example is supplied: GRE verbal scores' in T and 'beta ver01' in T, T)
r = run([S(6), NOPICK, S(1), NOPICK, S(2), CANCEL, K(33), K(42), TAP(60, 215), S(6), P(8)], end=()); C.ok('Cancel at the menu, at the presets and at the form, and keys and taps without a job, change nothing; Quit ends the program', not bad(r) and r.ended and r.ret == 'BetaDistLab: at or below 700, normal 94.93%, beta 94.77%; see BD_VALS', (bad(r), r.ret))
r = run([], prec=True); C.ok('with every result rounded to the calculator\'s 12 digits the start is the same', not bad(r) and r.ret == 'BetaDistLab: at or below 700, normal 94.93%, beta 94.77%; see BD_VALS', (bad(r), r.ret))
C.ok('no text past an edge or on another text in %d sessions' % L.n, not L.lay, dict(list(L.lay.items())[:3])); C.end()
