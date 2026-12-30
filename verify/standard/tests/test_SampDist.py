"""test_SampDist.py -- the four-point standard (verify/standard/README.md) for SampDist. Reference: the normal tail by erfc, its inverse by bisection, and the numbers on the page worked out again from each other."""
from kit_number import *
import statistics as ST
P = lambda n: ('pick', n); L = Lab('programs/SampDist_beta_ver07.txt', 'SAMPDIST'); GO = [K(30)]; END = [K(4), P(0)]; XB = '\ue000'
run = lambda ev, **k: L.run(GO + ev, tmax=k.pop('tmax', 40), **k)
lowt = lambda z: math.erfc(-z / 2 ** .5) / 2
def inv(p):
    a, b = -40., 0.
    for _ in range(200): m = (a + b) / 2; a, b = (m, b) if lowt(m) < p else (a, m)
    return a
def prob(k, mu, se, a, b=None):
    if k == 1: return lowt((a - mu) / se)
    if k == 2: return lowt((mu - a) / se)
    if k == 4: return lowt((a - mu) / se) + lowt((mu - b) / se)
    za, zb = (a - mu) / se, (b - mu) / se
    return lowt(-za) - lowt(-zb) if za > 0 else lowt(zb) - lowt(za)
num = lambda s: float(s.replace(',', '').replace('\u2212', '-'))
def rel(p, d, top=1, empty=False):
    t = 10 ** -d
    return ' = ' + '%.*f' % (d, half(p, d)) if empty or t <= p <= top - t else ' < ' + '%.*f' % (d, t) if p < t else ' > ' + '%.*f' % (d, top - t)
def judge(name, r, k, mu, sg, n, a, b, p, crit=0):
    if r.err or r.left: return C.ok(name, False, (r.err, r.left, r.msgs))
    t = last(r); T = ' | '.join(t); e = []; se = sg / n ** .5; G = r.G; em = k >= 3 and a == b
    if abs(G['EP_SD_SE'] / se - 1) > 1e-9 or abs(G['EP_SD_P'] - p) > 1e-9 or abs(G['EP_SD_LO'] - a) > 1e-6 * se + 1e-9 * abs(a) or abs(G['EP_SD_ZLO'] - (a - mu) / se) > 1e-5 * max(1, abs((a - mu) / se)): e.append(('Home', G['EP_SD_P'], p, G['EP_SD_LO'], a))
    s1 = next((x for x in t if x.startswith('P(')), ''); s2 = next((x for x in t if x.startswith('z = ')), ''); s3 = next((x for x in t if x.startswith('σ = ')), '')
    if not s1.endswith(rel(p, 6, empty=em)) or not s2.endswith('shaded area' + rel(100 * p, 3, 100, em) + '%'): e.append(('p', s1, s2, p))
    bs = [num(x) for x in re.findall(r'[\u2212-]?[\d,]+\.\d+', s1.split(')')[0])]; dp = [len(x.split('.')[1]) for x in re.findall(r'[\d,]+\.\d+', s1.split(')')[0])]
    for x, y, d in zip(bs, (a, b), dp):
        if abs(x - y) > .5001 * 10 ** -d or 10 ** -d > se / 9: e.append(('bound', x, y))
    # sigma/sqrt(n) from the numbers on the page
    m = re.fullmatch(r'σ = ([\d.,]+),  σ' + XB + r' = ([\d.,]+)/√([\d,]+) = ([\d.,]+)', s3)
    if m:
        q = num(m[1]) / num(m[3]) ** .5
        if m[1] != m[2] or num(m[3]) != n or abs(q - num(m[4])) > .51 * 10 ** -len(m[4].split('.')[1]) + 1e-4 * q: e.append(('by hand', s3, q))
    elif not s3.startswith('σ = ') or len(s3) > 51: e.append(('s3', s3))
    z = [num(x) for x in re.findall(r'[\u2212-]?[\d,]+\.\d{4}(?!\d)', s2.split(';')[0])]
    if any(abs(x - (y - mu) / se) > 5.1e-5 for x, y in zip(z, (a, b))): e.append(('z', z))
    say = next((x for x in t if 'in the shaded part' in x), None); m = say and re.fullmatch(r'About ([\d,]+) of ([\d,]+) samples have a mean in the shaded part\.', say)
    if say and m and abs(num(m[1]) / num(m[2]) - p) > .52 / num(m[2]): e.append(('say', say, p))
    if say and not m and not (p < 5.1e-5 and say.startswith('Fewer than 1 of 10,000') or p > 1 - 5.1e-5 and say.startswith('All but a few')): e.append(('say', say, p))
    if not say and not any('outside the picture' in x for x in t): e.append('no sentence')
    if any('outside the picture' in x for x in t) and max(abs(a - mu), abs((b if k > 2 else a) - mu)) < max(4 * se, min(3.5 * sg, 16 * se)): e.append('note without a reason')
    return C.ok(name, not e, e[:3])
rng = random.Random(5); CASES = [(0, 1, 30), (100, 15, 30), (100, 15, 1), (.125, .004, 40), (10000, 1000, 1), (-10000, 1000, 10000), (0, 1000, 7), (5, .0001, 9), (98.6, .7, 10000), (3.14159, 2.71828, 12)] + [(round(rng.uniform(-9999, 9999), rng.choice((0, 1, 3))), round(10 ** rng.uniform(-2, 3), 4), rng.choice((1, 2, 3, 17, 99, 1234, 10000))) for _ in range(12)]
for mu, sg, n in CASES:
    se = sg / n ** .5
    for k in (1, 2, 3, 4):
        q = sorted((round(mu + rng.gauss(0, 1.5) * se, 7), round(mu + rng.gauss(0, 1.5) * se, 7)))
        a, b = q; r = run([P(1), F(mu, sg, n), P(k), F(a) if k < 3 else F(b, a) if n % 2 else F(a, b)] + END); judge('μ %s, σ %s, n %s, region %d' % (mu, sg, n, k), r, k, mu, sg, n, a, b if k > 2 else a, prob(k, mu, se, a, b))
    for k in (1, 2, 3):
        al = rng.choice((.001, .01, .05, .1, .2, .0333)); z = -inv(al / 2 if k == 3 else al); a, b = (mu - z * se, mu + z * se) if k == 3 else (mu - z * se if k == 1 else mu + z * se,) * 2
        r = run([P(2), F(mu, sg, n, al), P(k)] + END); judge('μ %s, σ %s, n %s, α %s, critical value %d' % (mu, sg, n, al, k), r, k, mu, sg, n, a, b, 1 - al if k == 3 else al, 1)
for a, b, k in ((500, 600, 3), (-600, -500, 3), (-1, 2e4, 3), (-2e4, 2e4, 3), (.1, .1, 3), (.1, .1, 4), (40, None, 1), (40, None, 2), (-2e4, 2e4, 4), (-.9, .9, 4)):
    r = run([P(1), F(0, 1, 30), P(k), F(a) if b is None else F(a, b)] + END); judge('far and empty regions: %s, %s, region %d' % (a, b, k), r, k, 0, 1, 30, a, a if b is None else b, prob(k, 0, 1 / 30 ** .5, a, a if b is None else b))
    if a in (500, 40): C.ok('a bound far away: the curve keeps its width, and a note says so', has(r, 'A bound is outside the picture. The number is right.') and '-2' in [x.replace('\u2212', '-') for x in last(r)])
# the ends of the limits
r = run([P(1), F(10000, 1000, 1), P(3), F()] + END); judge('the bounds that the form offers at μ = 10,000 are taken', r, 3, 1e4, 1e3, 1, 9e3, 11e3, prob(3, 1e4, 1e3, 9e3, 11e3))
# refusals: every form, every unusual number, asked again
for i, (nm, base) in enumerate((('probability', [0, 1, 30]), ('critical value', [0, 1, 30, .05]), ('compare', [100, 15, 10, 40, 160]), ('watch', [100, 15, 30]))):
    BAD = [(0, 10000.5, 'μ must be from'), (0, -1e99, 'μ must be from'), (1, 0, 'σ must be above 0, and at most 1,000'), (1, -3, 'σ must be above 0'), (1, 1000.01, 'σ can be at most 1,000'), (1, 1e-12, 'too small'), (2, 0, 'n must be a whole number from 1 to 10,000'), (2, 2.5, 'n must be a whole number'), (2, -5, 'n must be'), (2, 10001, 'n can be at most 10,000'), (2, 1e12, 'n can be at most')] + ([(3, 0, 'α must be from 0.001 to 0.2'), (3, .5, 'α must be'), (3, 1, 'α must be'), (3, .0009, 'α must be')] if i == 1 else [(3, 0, 'n must be'), (4, 1.5, 'n must be'), (4, 10001, 'n can be')] if i == 2 else [])
    for f, v, w in BAD:
        q = list(base); q[f] = v; r = run([P(i + 1), F(*q), CANCEL, P(0)]); C.ok('%s: field %d = %s is refused in words, and asked again' % (nm, f + 1, v), not r.err and not r.left and len(r.msgs) == 1 and w in r.msgs[0], r.msgs or r.err)
    q = [None] * len(base); q[-1] = [1, 2]; r = run([P(i + 1), F(*q), *([P(0)] if i < 2 else [K(1), K(1)]), P(0)], tmax=60); C.ok('%s: a list is not taken' % nm, not r.err and r.msgs[:1] == ['(field refused a list)'], r.err)
for k in (1, 3):
    r = run([P(1), F(0, 1, 30), P(k), F(*[20001] * (1 if k == 1 else 2)), CANCEL, P(0)]); C.ok('bound 20,001 is refused in words (region %d)' % k, not r.err and not r.left and '-20,000 to 20,000' in r.msgs[0], r.msgs)
# the live graph: every key, against numbers worked out from what the page says
LAD = [1, 2, 4, 5, 10, 16, 20, 25, 30, 40, 50, 64, 100, 160, 200, 400]
r = run([P(1), F(100, 15, 30), P(2), F(104), S(2)] + END); judge('n+: 30 to 40', r, 2, 100, 15, 40, 104, 104, prob(2, 100, 15 / 40 ** .5, 104))
r = run([P(1), F(100, 15, 30), P(2), F(104), S(1)] + END); judge('n-: 30 to 25', r, 2, 100, 15, 25, 104, 104, prob(2, 100, 3, 104))
r = run([P(1), F(100, 15, 30), P(2), F(104), S(3), S(3)] + END); judge('n x 4 twice: 480', r, 2, 100, 15, 480, 104, 104, prob(2, 100, 15 / 480 ** .5, 104))
r = run([P(1), F(100, 15, 400), P(1), F(99), S(2), S(3), S(3)] + END); C.ok('n stops at 1,600, and the page says so', not r.err and has(r, 'n+ stops at 400', '4 stops at n = 1,600'))
r = run([P(1), F(100, 15, 1), P(1), F(99), S(1)] + END); C.ok('n stops at 1, and the page says so', not r.err and has(r, 'n is already at its smallest, 1'))
r = run([P(1), F(100, 15, 30), P(1), F(97), K(7), S(5), S(5)] + END); C.ok('one bound moved, then Tail to Between: symmetric about μ, no old bound', not r.err and abs(r.G['EP_SD_LO'] + r.G['EP_SD_HI'] - 200) < 1e-9 and r.G['EP_SD_LO'] < 97, (r.G['EP_SD_LO'], r.G['EP_SD_HI']))
r = run([P(1), F(100, 15, 30), P(4), F(96, 103), K(12), K(8), K(8), K(2), K(7)] + END); a, b = r.G['EP_SD_LO'], r.G['EP_SD_HI']; judge('arrows move one bound, then the other', r, 4, 100, 15, 30, a, b, prob(4, 100, 15 / 30 ** .5, a, b)); C.ok('they moved', a < 96 and b > 103, (a, b))
for al, k, mv in ((.05, 1, 7), (.05, 2, 8), (.05, 3, 7), (.2, 1, 8), (.001, 2, 8)):
    r = run([P(2), F(100, 15, 30, al), P(k)] + [K(mv)] * 14 + END); p = r.G['EP_SD_P']; q = 1 - p if k == 3 else p; C.ok('critical value %d, line moved 14 steps: α stays between 0.001 and 0.2, and fits the line' % k, not r.err and .001 - 1e-9 <= q <= .2 + 1e-9 and abs(prob(k, 100, 15 / 30 ** .5, r.G['EP_SD_LO'], r.G['EP_SD_HI']) - p) < 1e-6, (q,))
r = run([P(1), F(100, 15, 30), P(1), F(97), S(4), F(50, 5, 25), F(48)] + END); judge('μ,σ on the graph', r, 1, 50, 5, 25, 48, 48, prob(1, 50, 1, 48))
r = run([P(1), F(100, 15, 30), P(1), F(97), S(4), F(50, 0, 25)] + END); C.ok('a σ of 0 on the graph is refused, and nothing changed', not r.err and 'Nothing changed' in r.msgs[0] and has(r, 'P(' + XB + ' < 97.000)'), r.msgs)
r = run([P(1), F(100, 15, 30), P(1), F(97), ('tap', 200, 80)] + END); a = r.G['EP_SD_LO']; judge('a tap in the plot moves the bound there', r, 1, 100, 15, 30, a, a, prob(1, 100, 15 / 30 ** .5, a)); C.ok('it is where the finger was', abs(a - (100 - 16 * 15 / 30 ** .5 + 160 / 274 * 32 * 15 / 30 ** .5)) < .6, a) if 16 * 15 / 30 ** .5 < 52.5 else C.ok('it is where the finger was', abs(a - (100 - max(4 * 15 / 30 ** .5, min(52.5, 16 * 15 / 30 ** .5)) * (1 - 2 * 160 / 274))) < .6, a)
# compare: three standard errors, the cursor
for q in ((100, 15, 10, 40, 160), (.95, .01, 7, 40, 1), (-10000, 1000, 1, 10000, 2), (0, 1, 5, 5, 5)):
    r = run([P(3), F(*q), K(1), ('tap', 172, 100), K(1), P(0)], tmax=60); t = last(r); mu, sg = q[:2]; e = [n for n in q[2:] if not any(x.startswith('n = %s: σ%s = ' % (fx(n, 0), XB)) and abs(num(x.split('= ')[-1]) - sg / n ** .5) < max(5.1e-5, 6e-4 * sg / n ** .5) for x in t)]
    i = next((i for i, x in enumerate(t) if x.startswith('P(' + XB + ' < ')), None); x0 = mu - 4 * sg / min(q[2:]) ** .5; xx = x0 + 142 / 284 * 2 * (mu - x0)
    C.ok('compare %s: the three σ/√n; the cursor at μ reads 0.5000 three times' % (q,), not r.err and not r.left and not e and i is not None and t[i + 1:i + 4] == ['0.5000'] * 3, (r.err, r.left, e, t[-8:]))
r = run([P(3), F(100, 15, 10, 40, 160), K(1), ('tap', 40, 100), K(1), P(0)], tmax=60); t = last(r); i = next(i for i, x in enumerate(t) if x.startswith('P(' + XB)); C.ok('compare, cursor far left: "< 0.0001", never 0.0000', '< 0.0001' in t[i + 1:i + 4] and not any(x == '0.0000' for x in t), t[i:])
# watch: the forty means against theory, over many runs
zs = []; sds = []
for sd in range(25):
    r = L.run(GO + [P(4), F(100, 15, 30 if sd % 2 else 400), K(1), K(1), P(0)], seed=sd, tmax=60); t = last(r); g = [x for x in t if 'of the 40' in x]; m = num(re.search(r'= ([\d.,]+)', g[0])[1]); s = num(re.search(r'= ([\d.,]+)', g[1])[1]); se = 15 / (30 if sd % 2 else 400) ** .5; zs.append((m - 100) / (se / 40 ** .5)); sds.append(s / se)
C.ok('watch, 25 runs: the means of the 40 are off by a z of SD near 1, and their SD is near σ/√n', abs(ST.mean(zs)) < .7 and .65 < ST.stdev(zs) < 1.4 and .93 < ST.mean(sds) < 1.07, (ST.mean(zs), ST.stdev(zs), ST.mean(sds)))
said = []; L.wrap('sd_Busy', lambda f, m: (said.append(m), f(m))[1]); r = L.run(GO + [P(4), F(100, 15, 100), K(1), K(1), P(0)], tmax=60); r2 = run([P(1), F(0, 1, 30), P(1), F(0), S(2)] + END); C.ok('watch after a skip, and a new n on the graph, say that they are working', not r.err and not r.left and not r2.err and [x.split(':')[0] for x in said] == ['Working', 'Working'], said)
# help and the opening page
r = run([P(5), K(1), K(1), K(1), P(5), K(4), P(1), F(0, 1, 30), P(1), F(0), K(30), P(4), K(1), K(1), K(1)] + END); C.ok('help: three pages, Esc leaves, and Enter on the graph opens it; the limits have their reasons', not r.err and not r.left and has(r, 'help 3/3', 'The curve is exact when the population is normal.', 'SD: standard deviation', 'half of it in each tail', 'for real problems', 'would take too long', 'SampDist beta ver07'), r.err or r.left)
from kit_touch import touching
r = L.run(GO + [P(1), F(0, 1000, 1), P(1), F(0), K(4), P(0)], tmax=40); C.ok('one value and an SD of 1,000: "population" does not lie on "Press Enter for the menu." (beta ver03; found in random use)', not r.err and has(r, 'population (σ = 1,000)', 'Press Enter for the menu.') and not [x for i in pages(r) for x in touching(r.screens[i][1])], (r.err, [x for i in pages(r) for x in touching(r.screens[i][1])]))
print('Round 127: the small faults of the Virtual Calculator check')
r = run([P(3), F(100, 15, 10, 40, 160), K(1), TAP(166, 100), K(1), P(0)], tmax=60); t = last(r); i = next(i for i, x in enumerate(t) if x.startswith('P(' + XB)); x0 = num(t[i].split('< ')[1].rstrip('):')); C.ok('compare: the three probabilities belong to the x that is shown', all(abs(num(a) - math.erfc(-(x0 - 100) / (15 / n ** .5) / 2 ** .5) / 2) < 5.1e-5 for a, n in zip(t[i + 1:i + 4], (10, 40, 160))), t[i:i + 4])
a, b = (run([P(4), F(50, 10, n), K(1), K(1), P(0)], tmax=60) for n in (1, 5)); C.ok('40 means: with n = 1 the two curves are the same', has(a, 'With n = 1 both curves are the same') and not has(a, 'not the wide gray one') and has(b, 'not the wide gray one'), (a.err, a.left, last(a)[-4:]))
layout(L); C.end()
