"""test_CentralLimit.py: CentralLimit beta ver08 against points 1 to 3 of verify/standard/README.md.
Independent numbers: Python's statistics module on the lists CLT_POP and CLT_MEANS that the program leaves in Home, exact fractions for the
Irwin-Hall density, and the textbook mean and SD of each shape."""
from kit_lab import *
import statistics as ST
from fractions import Fraction as Q
L = Lab('programs/CentralLimit_beta_ver09.txt', 'CENTRALLIMIT', quiet=('cltSample',))
live = [0]
def dash(f, v):
    "the pictures drawn while samples come in are checked once in 20, to save time"
    if v: live[0] += 1
    return f(v) if not v or live[0] % 20 == 1 else 1
L.wrap('cltDash', dash)
XB = chr(57344); O = [K(30)]; dec = lambda s: 2 if s <= 0 else min(4, max(0, 2 - math.floor(math.log10(s) + 1e-12)))
def start(k, *form): return O + [P(k)] + ([F(*form)] if form else [])
def page(r, t=None):
    "every number of the dashboard, from the two lists"
    t = t or last(r); pop, m, k = r.G['CLT_POP'], r.G['CLT_MEANS'], r.G['CLTK']; j = '\n'.join(map(mi, t)); mu, sg = math.fsum(pop) / len(pop), ST.pstdev(pop); d, e = dec(sg), dec(sg / k)
    w = ['N = %s' % fx(len(pop), 0), '\u03bc = %s  \u03c3 = %s' % (fx(mu, d), fx(sg, d)), 'n = %d' % (k * k)]
    if len(m) >= 2:
        sd = ST.stdev(m); se = sg / k
        w += ["mean of the %s's = %s    (\u03bc = %s)" % (XB, fx(math.fsum(m) / len(m), e + 1), fx(mu, e + 1)), "SD of %s's = %s; \u03c3/\u221an = %s (standard error)" % (XB, fx(sd, e), fx(se, e))]
        if sd > 1e-12: w += ['\u03c3/SD = ' + fx(sg / sd, 2), '\u221an = %d' % k] + ['%s%% in %d SE' % (fx(100 * sum(abs(x - mu) <= z * se * (1 + 1e-12) for x in m) / len(m), 0), z) for z in (1, 2)]
    return [x for x in w if x not in j], w[1:]
state = lambda r: (r.G['CLTPOP'], r.G['CLTNPOP'], len(r.G['CLTD1']), r.G['CLTMADE'], r.G['CLTWANT'])
# ---- the five population forms: ends, past the ends, 0, negative, decimals, a list, Cancel ----
W = 'did not change'; Nbad = ([19, 3001, 0, -50, 20.9, 100.5, 1000000], ('whole number from 20 to 3,000', W)); M = ([10000.01, -10000.01, 1000000], ('from -10,000 to 10,000', W))
FORMS = {1: ('Uniform', [0, 10, 200], {0: M, 1: M, 2: Nbad}), 2: ('Normal', [50, 10, 200], {0: M, 1: ([0, -1, .0099, 1000.1, 1000000], ('from 0.01 to 1,000', W)), 2: Nbad}), 3: ('Exponential', [5, 200], {0: ([0, -5, .0099, 1000.1, 1000000], ('from 0.01 to 1,000', W)), 1: Nbad}),
         4: ('Geometric', [.3, 200], {0: ([0, 1, -1, .0009, .9991, 5], ('from 0.001 to 0.999', W)), 1: Nbad}), 5: ('Bimodal', [2, 8, 200], {0: M, 1: M, 2: Nbad})}
for i, (nm, base, bad) in FORMS.items(): refusals(L, nm, start(1, 0, 1, 25) + [S(6), P(4), P(i)], base, bad, '', state, [K(4)])
for a, b in ((5, 5), (8, 2), (0, .0099), (0, 0)): r = L.run(start(1, a, b, 100) + [K(4)]); C.ok('Uniform from %s to %s: refused with the smallest range' % (a, b), len(r.msgs) == 1 and 'at least 0.01 larger' in r.msgs[0] and r.G['CLTPOP'] == 0 and not r.err, r.msgs)
good = {1: [(0, 10, 20), (0, 10, 3000), (-10000, 10000, 500), (0, .01, 100), (9999.99, 10000, 60)], 2: [(-10000, .01, 100), (10000, 1000, 3000), (0, 1, 20)], 3: [(.01, 20), (1000, 3000), (5, 500)], 4: [(.001, 300), (.999, 300), (.3, 500)], 5: [(-10000, 10000, 100), (0, 0, 20), (2, 8, 3000)]}
def theory(i, f):
    if i == 1: return (f[0] + f[1]) / 2, (f[1] - f[0]) / 12 ** .5
    if i == 2: return f[0], f[1]
    if i == 3: return f[0], f[0]
    if i == 4: return 1 / f[0], (1 - f[0]) ** .5 / f[0]
    return (f[0] + f[1]) / 2, (1 + ((f[1] - f[0]) / 2) ** 2) ** .5
for i, v in good.items():
    for f in v:
        r = L.run(start(i, *f) + [K(12), K(12), K(12), S(6), P(2), P(4), K(4)], seed=6); miss, w = page(r); mu, sd = theory(i, f); pop = r.G['CLT_POP']; N = len(pop)
        far = abs(ST.fmean(pop) - mu) > 5 * sd / N ** .5; C.ok('%s %s, then 200 samples of n = 16: every number of the dashboard, and the population lies where theory says' % (FORMS[i][0], f), not r.err and not r.msgs and N == f[-1] and len(r.G['CLT_MEANS']) == 200 and not miss and not far, miss or w[:3])
# ---- the number of samples ----
base = start(1, 0, 10, 100) + [S(6), P(3)]
refusals(L, 'Number of samples', base, [200], {0: ([9, 2001, 0, -20, 10.5, 200.9, 1000000, .0001], ('whole number from 10 to 2,000', 'nothing was changed'))}, '', state, [K(4)])
for n, item, k in ((10, 1, 1), (2000, 1, 1), (2000, 10, 10), (601, 10, 10), (600, 10, 10), (2000, 5, 5)):
    r = L.run(start(1, 0, 10, 100) + [S(6), P(2), P(item), S(6), P(3), F(n), K(4)], seed=2); m = len(r.G['CLT_MEANS']); cap = min(n, 60000 // k ** 2); t = last(r); lab = ("%s of %s samples (quick)" % (fx(cap, 0), fx(n, 0))) if cap < n else fx(n, 0) + (" 'means' of 1 member each" if k == 1 else ' sample means')
    C.ok('%d samples asked at n = %d: %d drawn, and the panel says so' % (n, k * k, cap), m == cap and lab in t and not page(r)[0] and not r.err, [z for z in t if 'sample' in z or 'means' in z][:1])
r = L.run(start(1, 0, 10, 100) + [S(6), P(11), K(30), K(4), K(4)]); C.ok('  help 2/3 gives the 60,000 members of a run, and why', find(r, 'at most 60,000 members, to stay quick') != [] and find(r, 'at most 600 samples') != [])
C.ok('  help 1/3 says what the two SDs divide by', find(r, '\u03c3 divides by N, and the SD of the means by their number') != [])
# ---- stopping early, and single samples afterwards ----
def stopped(at, more):
    p = L.p; g = p.getkey; made = lambda: p.G['CLTMADE']; done = [0]
    def gk():
        if p.busy and not done[0] and made() == at: done[0] = 1; return 4
        return g()
    p.getkey = gk
    try: return L.run(start(3, 5, 100) + [S(6), P(1)] + [S(2)] * more + [K(4)], seed=3)
    finally: del p.getkey
for at, more, lab in ((1, 0, '1 of 200 samples (stopped)'), (25, 0, '25 of 200 samples (stopped)'), (199, 0, '199 of 200 samples (stopped)'), (199, 1, "200 'means' of 1 member each"), (199, 3, "202 'means' of 1 member each")):
    r = stopped(at, more); C.ok('Esc after sample %d, then %d single samples: %s' % (at, more, lab), lab in last(r) and len(r.G['CLT_MEANS']) == at + more and not page(r)[0] and not r.err, [z for z in last(r) if 'of 200' in z or 'member' in z])
# ---- D1: every row of the table for lists ----
def mine(v, more=(), H=None): return L.run(O + [P(6)] + list(more) + [K(4)], H={'D1': v} if H is None else H, seed=4)
for nm, v, w in (('empty', [], 'at least two numbers'), ('1 value', [5], 'at least two numbers'), ('100,001 in it', [1, 2, 100001], '-100,000 to 100,000'), ('-1,000,000 in it', [1, 2, -1000000], '-100,000 to 100,000'), ('an SD of 0.0009', [0, .0018], 'SD is under 0.001'), ('text in it', [1, 2, 'a', 4], 'not a number'), ('text first', ['a', 2], 'not a number')):
    r = mine(v); C.ok('D1, %s: refused in words, no population' % nm, not r.err and len(r.msgs) == 1 and w in r.msgs[0] and r.G['CLTPOP'] == 0 and any('No population yet' in z for z in last(r)), r.msgs or r.err)
r = mine(None, H={}); C.ok('no D1 at all: the same sentence', not r.err and len(r.msgs) == 1 and 'at least two numbers' in r.msgs[0])
r = L.run(start(1, 0, 10, 50) + [S(6), P(1), S(6), P(4), P(6), K(4)], H={'D1': [1, 'a', 3]}); C.ok('a bad D1 leaves the population and its means on show', r.G['CLTPOP'] == 1 and r.G['CLTMADE'] == 200 and not page(r)[0])
for nm, v in (('2 values', [1, 2]), ('3 values', [1, 2, 4]), ('all equal', [7] * 12), ('all equal and tiny', [1e-300] * 5), ('ties', [1, 1, 1, 2, 2, 9]), ('one far-out value', list(range(50)) + [100000]), ('values of 0.0001 to 0.01', [.0001 * i for i in range(1, 100)]), ('the largest numbers allowed', [-100000, 100000, 0, 5]), ('zeros and one 1', [0] * 99 + [1])):
    r = mine(v, [K(50), S(2), S(2)]); miss, w = page(r); C.ok('D1, %s: the dashboard at n = 4' % nm, not r.err and not r.msgs and not miss and len(r.G['CLT_MEANS']) == 202, miss or w[:4])
big = [((i * 7919) % 9973) / 10 for i in range(10000)]; r = mine(big, [S(2), S(2)]); C.ok('D1 with 10,000 values', not r.err and not page(r)[0] and r.G['CLT_POP'] == big, page(r)[1][:2])
r = mine([7] * 12, [K(50), S(6), P(8), K(4)]); C.ok('  all equal, Square-root law: "no spread to shrink", no division by 0', not r.err and find(r, 'no spread to shrink') != [])
# ---- the box of a bar: what it says is counted again from the list ----
def tips(pre, seed, panel=2):
    bad = []; n = 0; r = L.run(pre + [K(4)], seed=seed); G = r.G; vals = G['CLT_MEANS'] if panel == 2 else G['CLT_POP']; lo, w, cnt = (G['CLTMLO'], G['CLTMW'], G['CLTMCNT']) if panel == 2 else (G['CLTPLO'], G['CLTPW'], G['CLTPCNT']); ends = set()
    p = L.p
    for b, c in enumerate(cnt, 1):
        if not c: continue
        p.G['CLTTIP'], p.G['CLTTIPB'], p.G['CLTTIPX'] = panel, b, 100; p.q = []; t = [mi(z).replace(',', '') for z in L.draw('cltDash', 0)]; n += 1
        s = next(z for z in t if re.match('(%s (from|below|=)|x from|values? )' % XB, z)); q = [float(z.replace('\u2212', '-')) for z in re.findall('\u2212?[0-9.]+', s)]; e = w * 1e-7
        if ' below' in s: k = sum(v < q[0] - e for v in vals); ends.add('below')
        elif 'or more' in s: k = sum(v >= q[0] - e for v in vals); ends.add('more')
        elif s.startswith('value ='): k = sum(v == q[0] for v in vals)
        elif s.startswith('values'): k = sum(q[0] <= v <= q[1] for v in vals)
        else: k = sum(q[0] - e <= v < q[1] - e for v in vals)
        if k != c or not any(z == 'count = %d' % c for z in t) or not any('= %s%% of %d' % (fx(100 * c / len(vals), 1), len(vals)) in z for z in t): bad.append((s, k, c))
    p.G['CLTTIP'] = 0; return bad, n, ends
import re
E = set()
for nm, pre in (('Exponential, n = 1', start(3, 5, 3000) + [S(6), P(3), F(2000)]), ('Geometric 0.05, n = 1', start(4, .05, 3000) + [S(6), P(3), F(2000)]), ('Uniform, n = 9', start(1, 0, 10, 100) + [S(6), P(2), P(3)]), ('one far-out value in D1, n = 4', None), ('Normal, n = 100', start(2, 50, 10, 500) + [S(6), P(2), P(10)]), ('one low value in D1, n = 1', 0)):
    if pre is None or pre == 0: pre = start(6) + [K(50)] if pre is None else start(6) + [S(6), P(3), F(2000)]
    f0 = L.run
    if pre[1] == P(6): L.run = lambda ev, seed=1, _f=f0, _v=(list(range(50)) + [400] if 'far' in nm else [-400] + list(range(50))): _f(ev, seed=seed, H={'D1': _v})
    a, n, e = tips(pre, 8); L.run = f0; E |= e; C.ok('%s: the boxes of all %d bars of the means hold the means that they say' % (nm, n), not a, a[:2] or sorted(e))
C.ok('  both kinds of end bar came up: "below" and "or more"', E == {'below', 'more'}, E)
for nm, pre in (('Uniform', start(1, 0, 10, 300)), ('Geometric 0.02', start(4, .02, 400)), ('Geometric 0.5', start(4, .5, 400)), ('Bimodal', start(5, -3, 40, 300))): a, n, e = tips(pre, 8, 1); C.ok('%s: the boxes of all %d bars of the population' % (nm, n), not a, a[:2])
# ---- the two plots and the square-root law ----
for i, f in ((1, (0, 10, 100)), (3, (.01, 100)), (4, (.001, 100))):
    r = L.run(start(i, *f) + [S(6), P(2), P(3), S(6), P(6), K(8), K(4), S(6), P(2), P(10), S(6), P(2), P(1), S(6), P(8), K(4), K(4)], seed=3); pop = r.G['CLT_POP']; sg = ST.pstdev(pop); a = [q for q in pages(r) if 'The population' in txt(r, q)][0]; b = [q for q in pages(r) if 'The sample means' in txt(r, q)][0]; c = [q for q in pages(r) if 'The square-root law' in txt(r, q)][0]
    C.ok('%s: the plot Pop' % FORMS[i][0], '\u03bc = %s  \u03c3 = %s' % (fx(ST.fmean(pop), dec(sg)), fx(sg, dec(sg))) in map(mi, txt(r, a)) and not r.err); C.ok('  the plot Means: count, n, standard error', '200 means, n = 9' in txt(r, b) and any('\u03c3/\u221an = %s (' % fx(sg / 3, dec(sg / 3)) in z for z in txt(r, b)))
    d = dec(sg / 10); t = txt(r, c); C.ok('  the square-root law: the SDs of the three n tried, and \u03c3/\u221an', all(fx(r.G['CLTLAWSD'][k - 1], d) in t and fx(sg / k, d) in t for k in (1, 3, 10)) and r.G['CLTLAWM'][1] == 0, [fx(sg / k, d) for k in (1, 3, 10)])
L.run(start(1, 0, 10, 100) + [K(4)]); L.p.G['CLTLAWM'] = [2] + [0] * 9; L.p.G['CLTLAWSD'] = [L.p.G['CLTSG'] * 1.4] + [0] * 9; L.p.q = [K(4)]; L.f('cltLaw')
C.ok('  an SD 1.4 times \u03c3 (possible with 2 samples) has room on the plot', max(L.p.G['CLTSG'] * 1.15, 1.05 * L.p.G['CLTLAWSD'][0]) > L.p.G['CLTLAWSD'][0] and 'lwYm := MAX(cltSg*1.15, cltLMax(cltLawSD)*1.05)' in open(REPO + 'programs/CentralLimit_beta_ver09.txt', encoding='utf-8').read())
r = L.run(start(1, 0, 10, 100) + [K(50), S(6), P(4), P(3), F(5, 100), S(6), P(8), K(4), K(4)]); C.ok('a new population: no old mean, n = 1 again, an empty record of the law', r.G['CLTK'] == 1 and r.G['CLT_MEANS'] == [] and find(r, 'No n tried yet:') != [] and any('No samples yet' in z for z in last(r)) and any(z.startswith('Exponential, N = 100') for z in last(r)))
r = L.run(start(1, 0, 10, 100) + [S(6), P(1), S(6), NOPICK, S(6), P(2), NOPICK, S(6), P(3), CANCEL, S(6), P(4), NOPICK, S(6), P(4), P(2), CANCEL, K(4)], seed=9); C.ok('Cancel at every menu and form: the page as before', not page(r)[0] and last(r) == last(L.run(start(1, 0, 10, 100) + [S(6), P(1), K(4)], seed=9)) and not r.err)
r = L.run(O + [NOPICK, S(1), S(2), S(3), S(4), S(5), S(5), K(2), TAP(100, 50), S(6), P(1), S(6), P(6), S(6), P(7), S(6), P(8), K(4)]); C.ok('no population: every button and plot asks for one, and nothing stops', not r.err and r.ret == 'No population was chosen.' and all('Choose a population first' in z for z in r.msgs), r.err or len(r.msgs))
# ---- the exact curve and the coin flips ----
def ih(n, s): s = Q(s); return float(sum((-1) ** k * math.comb(n, k) * (s - k) ** (n - 1) for k in range(int(s) + 1)) / math.factorial(n - 1)) if n > 1 else 1.0
w = 0
for n in (1, 4, 9, 16, 25, 36, 49):
    pk = ih(n, Q(n, 2))
    for i in range(1, 40): x = Q(n * i, 40); w = max(w, abs(L.f('cltIH', n, float(x), float(math.factorial(n - 1))) - ih(n, x)) / pk)
C.ok('the exact (Irwin-Hall) density for n = 1 to 49 against exact fractions, as a part of the peak: largest difference', w < .02, w)
g = {n: max(abs(ih(n, Q(n * i, 80)) - math.exp(-(float(Q(n * i, 80)) - n / 2) ** 2 / (n / 6)) * (6 / math.pi / n) ** .5) for i in range(1, 80)) / ((6 / math.pi / n) ** .5) for n in (1, 4, 16, 49)}
C.ok('help 3/3 "they differ at n = 1 and 4; by 16 they agree": the largest gap, as a part of the peak', g[1] > .2 and g[4] > .03 and g[16] < .012, {n: round(v, 4) for n, v in g.items()})
r = L.run(start(1, 0, 10, 100) + [S(6), P(10), K(4), S(6), P(9), K(4), K(4)]); C.ok('the coin flips without the CAS: M(1) for n = 1, 4, 16, 10,000 and e^(1/2)', any('M(1) = %.4f, %.4f, %.4f, %.4f' % tuple(math.cosh(n ** -.5) ** n for n in (1, 4, 16, 10000)) in z for z in find(r, 'M(1)')) and find(r, '= 1.6487, N(0, 1)') != [] and not r.err, find(r, 'M(1)'))
# ---- how often: the 68-95 readout and the SD of the means over many samples ----
L.run(start(3, 5, 1000) + [K(4)], seed=1); p = L.p; tot = [0, 0]
p.G['CLTWANT'] = 2000; p.G['CLTK'] = 4; L.f('cltSample'); m = p.G['CLTD2']; sg = p.G['CLTSG']; C.ok('2,000 samples of n = 16 from a skewed population: mean and SD of the means against \u03bc and \u03c3/4', abs(ST.fmean(m) - p.G['CLTMU']) < 5 * sg / 4 / 2000 ** .5 and abs(ST.stdev(m) / (sg / 4) - 1) < .1, (round(ST.fmean(m) - p.G['CLTMU'], 3), round(ST.stdev(m) / (sg / 4), 3)))
# ---- beta ver08: when a run draws the page, and that the drawings change no number ----
L.run(start(3, 5, 1000) + [K(4)], seed=1); at = []; tk = [0]; old = L.p.ns['f_CLTDASH']; b0 = L.p.builtin0
def drawn(v): at.append(L.p.G['CLTMADE']) if v else None; return 1
L.p.ns['f_CLTDASH'] = drawn
def runs(want, k, ms):
    "the counts of samples at which a run draws; each look at the clock takes ms milliseconds"
    at.clear(); tk[0] = 0; L.p.G['CLTWANT'] = want; L.p.G['CLTK'] = k
    def clock(u):
        if u != 'TICKS': return b0(u)
        tk[0] += ms; return tk[0]
    L.p.builtin0 = clock; L.p.rng.seed(4); L.f('cltSample'); return list(at), list(L.p.G['CLTD2'])
d200, m200 = runs(200, 1, 1); d2k, _ = runs(2000, 1, 1); d10, _ = runs(10, 1, 1); slow, mslow = runs(200, 1, 500)
C.ok('200 samples: drawn after 1 to 5, 10, 20, 50, 100, and at the end: 10 pictures (it was 55)', d200 == [1, 2, 3, 4, 5, 10, 20, 50, 100], d200)
C.ok('2,000 samples: also at 200, 500 and 1,000; 10 samples: 1 to 5', d2k == [1, 2, 3, 4, 5, 10, 20, 50, 100, 200, 500, 1000] and d10 == [1, 2, 3, 4, 5], (d2k, d10))
C.ok('a slow calculator (each sample half a second): never more than 7 samples, 3.5 seconds, without a picture', max(b - a for a, b in zip([0] + slow, slow + [200])) <= 7, slow[:14])
C.ok('the drawings change no sample: the same means either way', m200 == mslow and len(m200) == 200)
L.p.ns['f_CLTDASH'] = old; L.p.builtin0 = b0
T_ = txt(L.run([K(30), NOPICK, K(4)]), 0); C.ok('the opening page promises no bell at every n (at n = 1 the means of a skewed population are skewed); since round 133 it says that larger samples give less variable means', 'Larger samples give less variable means.' in T_ and not any('bell' in t for t in T_), T_)
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
