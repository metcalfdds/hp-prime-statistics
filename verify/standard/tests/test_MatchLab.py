"""test_MatchLab.py: MatchLab beta ver05 against points 1 to 3 of verify/standard/README.md, in the second runner.
Independent numbers: exact fractions, worked out here from the city and the match rate, and a simulation of the model itself."""
from fractions import Fraction as Fr
from decimal import Decimal
import itertools, random
from kit_lab import *
FILE = next(p for p in ('candidates/MatchLab_beta_ver05.txt', 'programs/MatchLab_beta_ver05.txt') if os.path.exists(REPO + p))
L = Lab(FILE, 'MATCHLAB')
E1 = [K(30)]; END = [K(4)]; OUT = [K(4), K(4)]; TI, DV, Q = '\u00d7', '\u00f7', '"'
CITY = lambda n, x: [S(2), F(n, x)]; M = lambda n: [S(6), P(n)]
FIRST = [('tap', 160, 100)]
STEPN = [int(a * 10 ** k) for k in (4, 5, 6) for a in (1, 2, 5)] + [10 ** 7]; STEPX = [a * 10 ** k for k in (2, 3, 4, 5) for a in (1, 2, 5)] + [10 ** 6]
def sig(v, n):
    "an exact fraction kept to n significant digits, halves up"
    e = 0
    while v >= Fr(10) ** (e + 1): e += 1
    while v < Fr(10) ** e: e -= 1
    q = Fr(10) ** (n - 1 - e); return Fr(math.floor(v * q + Fr(1, 2))) / q
def tx(v):
    "a fraction with as many decimals as it has"
    s = '{:,.9f}'.format(Decimal(v.numerator) / Decimal(v.denominator)); return s.rstrip('0').rstrip('.')
def rd(v, d): q = 10 ** d; return Fr(math.floor(v * q + Fr(1, 2)), q)
def odds(m, lr):
    "-> (which side is ahead, k, the text)"
    if m >= lr: k = sig(m / lr, 4); return 0, k, '1 to ' + tx(k)
    k = sig(lr / m, 4); return 1, k, tx(k) + ' to 1'
def pct(sd, k, who):
    small = 100 / (1 + k); big = who == sd and k != 1
    if small < Fr(1, 10000): return 'over 99.9999%' if big else 'under 0.0001%'
    small = rd(small, 1) if small >= 10 else sig(small, 2); return tx(100 - small if big else small) + '%'
def oth(m): return '1 other match' if m == 1 else tx(m) + ' other matches'
one = lambda t: re.sub(' +', ' ', ' '.join(t))

# ---- point 2: the model.  Is 1/(1 + N/X) the probability?  The model is played out person by person ----
rng = random.Random(5); b = []
for N, X in ((40, 10), (20, 20), (60, 6), (30, 100)):
    left = seen = 0
    for _ in range(400000):
        src = rng.randrange(N + 1)                       # person 0 is the defendant; anyone may have left the sample
        if src == 0: seen += 1; left += 1
        elif rng.random() < 1 / X: seen += 1            # the defendant matches by coincidence
    p, q = left / seen, 1 / (1 + N / X)
    if abs(p - q) > 4.5 * math.sqrt(q * (1 - q) / seen): b.append((N, X, p, q))
C.ok('the model played out 400,000 times for each of 4 small cities: among the times that the defendant matches, the defendant left the sample 1/(1 + N/X) of the time', not b, b)
# the same with a second piece of evidence that is independent of the match under each hypothesis (LR 5), and with one that is not
b = []; q1, q0 = .5, .1
for N, X in ((40, 10), (20, 20), (60, 6)):
    got = []
    for free in (1, 0):
        left = seen = 0
        for _ in range(400000):
            if rng.randrange(N + 1) == 0: hit = rng.random() < q1; seen += hit; left += hit
            elif rng.random() < 1 / X: seen += rng.random() < (q0 if free else q1)     # not free: the same trait gives the match and the evidence
        got.append((left / seen, seen))
    q = 5 / (5 + N / X); p, n_ = got[0]
    if abs(p - q) > 4.5 * math.sqrt(q * (1 - q) / n_) or got[1][0] > q - .05: b.append((N, X, got, q))
C.ok('played out with other evidence that has an LR of 5: LR/(LR + N/X) when it is independent of the match under both hypotheses, and too high when it is not', not b, b)
b = []
for N, X, lr in itertools.product(STEPN, STEPX, (Fr(1), Fr(10), Fr(100), Fr(10000), Fr(1, 100))):
    prior, like = Fr(1, N + 1), Fr(1, X); post = prior * lr / (prior * lr + (1 - prior) * like)
    if post != lr / (lr + Fr(N, X)): b.append((N, X, lr))
C.ok('Bayes\' theorem in exact fractions gives LR/(LR + N/X) for all %d cities, match rates and kinds of evidence' % (len(STEPN) * len(STEPX) * 5), not b, b[:2])

# ---- point 2: every page for a city and a match rate ----
def city(N, X, own=None, prec=False):
    ev = E1 + (CITY(N, X) if (N, X) != (10 ** 6, 10 ** 5) else []) + [S(1), S(1), K(4), S(2), K(4), S(3), K(4), K(4), S(3)] + [K(12)] * 4 + ([S(1), F(own)] if own is not None else []) + OUT
    r = L.run(ev, prec=prec); bad = []
    if r.err or r.left: return [(r.err, r.left, r.msgs)]
    pg = [txt(r, i) for i in pages(r)]; m = sig(Fr(N, X), 4); exact = m * X == N; sd, k, od = odds(m, Fr(1)); al = [one(t) for t in pg]
    main = pg[1 if (N, X) == (10 ** 6, 10 ** 5) else 2]; mn = one(main); i0 = pg.index(main)
    def want(t, *z): bad.extend([(w, t[:900]) for w in z if w not in t])
    want(mn, '{:,}'.format(N), '1 in {:,}'.format(X), '{:,} {} {:,} = {}{}'.format(N, DV, X, '' if exact else 'about ', oth(m)))
    shown = min(59, int(rd(m, 0))); men = sum(1 for z in r.screens[pages(r)[i0]][1] if z[0] == 'R' and z[3] - z[1] == 8 and z[4] - z[2] == 5 and z[2] >= 90); bad += [] if men == shown + 1 else [('figures', men, shown)]
    want(mn, *(['About {} people match. Which is the defendant?'.format(tx(rd(1 + m, 0)))] if m >= Fr(1, 2) else ['Did the defendant leave the sample?', 'Expect fewer than 1 other match on average.']))
    if rd(m, 0) > 59: want(mn, 'Magenta shows 59 of about {} expected other matches.'.format(tx(rd(m, 0))))
    cl, wl, wp, wd = al[i0 + 1], al[i0 + 2], al[i0 + 4], al[i0 + 6]
    want(cl, 'would match is 1 in {:,}.'.format(X), 'someone else left the sample is 1 in {:,}.'.format(X), 'A match narrows the field.'); want(cl, *(['It flips the question. Expect about {} other matches.'.format(tx(rd(m, 0)))] if m >= Fr(3, 2) else ['This reverses the question and ignores the city size.']))
    want(cl, *(['About {} people match, so the match is worth nothing.'.format(tx(rd(1 + m, 0)))] if m >= 1 else ['Other people could match, too.']))
    want(wl, 'For your city, {:,} other people {} {:,} = {}{}, on average.'.format(N, DV, X, '' if exact else 'about ', oth(m)), 'A match is {:,} times as likely if the defendant left it as if someone else did.'.format(X))
    c = tx(sig(Fr(100, X), 4)) + '%'; want(wp, '1 in {:,} is {}'.format(X, c), 'Expect ' + oth(m) + ' plus the person who left the sample.', 'someone else left it is {} {} {} = {}.'.format(tx(m), DV, tx(1 + m), pct(sd, k, 0)), 'The claim was {}. This model gives {}.'.format(c, pct(sd, k, 0)))
    want(wd, 'the probability the defendant left the sample is 1 {} {} = {}.'.format(DV, tx(1 + m), pct(sd, k, 1)), 'The defendant started with a probability of 1 in {:,}. After the match, '.format(N + 1)); want(wd, *(['it rose to 1 in about {}. Expect about {} among {:,}.'.format(tx(1 + m), oth(m), N)] if m >= 1 else ['we expect fewer than 1 other match among {:,} people.'.format(N)]))
    lrs = [Fr(1), Fr(10), Fr(100), Fr(10000), Fr(1, 100)] + ([sig(Fr(str(own)), 4)] if own is not None else [])
    for j, lr in enumerate(lrs):
        t = pg[i0 + 9 + j]; s2, k2, o2 = odds(m, lr); a, z = t.index('The match alone'), t.index('With both pieces of evidence')
        by = DV + ' 100' if j == 4 else TI + ' ' + tx(lr)
        if t[a + 1:a + 3] != [od, pct(sd, k, 1)] or t[z + 1:z + 3] != [o2, pct(s2, k2, 1)] or t[z - 1] != by: bad.append(('evidence', j, t[a:z + 3], od, o2, by))
        bars = [q for q in r.screens[pages(r)[i0 + 9 + j]][1] if q[0] == 'R' and q[1] == 115]; pr = float(k2 / (1 + k2) if s2 else 1 / (1 + k2)); w = math.floor(195 * pr + .5)
        if w > 0 and not any(abs(q[3] - q[1] + 1 - w) <= 1 for q in bars): bad.append(('bar', j, w, bars))
    V = r.G['MK_VALS']; lr = lrs[-1]; f = lambda s_, k_: float(k_ / (1 + k_) if s_ else 1 / (1 + k_))
    good = V[:2] == [N, X] and abs(V[2] - m) < 1e-9 * float(m) and abs(V[3] - f(sd, k)) < 1e-9 and abs(V[4] - lr) < 1e-9 * float(lr) and abs(V[5] - f(*odds(m, lr)[:2])) < 1e-9 and V[6:] == [0, 0]
    return bad + ([] if good and r.ret == 'MatchLab. ' + oth(m) + ' to expect. See MK_VALS' else [('kept', V, r.ret)])
b = [(n, x, z) for n in STEPN for x in STEPX for z in [city(n, x)] if z]; C.ok('all %d cities and match rates of the arrow keys: the first page with its figures, the three claims, the three reasons, five kinds of evidence with their bars, MK_VALS and the returned line' % (len(STEPN) * len(STEPX)), not b, b[:1] or '')
odd = [(10000, 999999, .0001), (9999999, 100, .0001234), (10 ** 7, 777777, 3.7), (9999999, 123457, 999999), (12345, 6789, .5), (10001, 10000, 1), (10000, 10001, 12.34567), (33333, 100, 333.3), (99999, 66667, 1e6), (59000, 1000, 59), (59499, 1000, 2), (59501, 1000, .02), (14999, 10000, 1.5), (15001, 10000, 7), (4999999, 1000000, .3333), (10 ** 7, 100, 1e6), (10000, 1000000, 1e6)]
b = [(q, z) for q in odd for z in [city(*q)] if z]; C.ok('%d typed cities and match rates, and own evidence from 0.0001 to 1,000,000: the same' % len(odd), not b, b[:1] or '')
b = [(q, z) for q in odd + [(n, x, 7.7) for n in STEPN[::3] for x in STEPX[::3]] for z in [city(*q, prec=True)] if z]; C.ok('  and with every result rounded to the 12 digits that the calculator keeps', not b, b[:1] or '')
r = L.run(E1 + CITY(10 ** 6, 10 ** 6) + [S(1), S(3)] + OUT); t = one(txt(r, pages(r)[-3])); C.ok('with 1 in 1,000,000 the page on the defender\'s fallacy says "1 other match", not "1 other matches"', 'it rose to 1 in about 2. Expect about 1 other match among 1,000,000.' in t, t)
r = L.run(E1 + [S(3), K(12), K(12)] + OUT); t = one(txt(r, pages(r)[-2])); C.ok('the first city with Moderate evidence: 1 to 10, then 10 to 1 and 90.9%', '1 to 10 9.1%' in t and '10 to 1 90.9%' in t, t[:200])

# ---- the arrow keys and the boxes ----
w = lambda r: (r.G['MKN'], r.G['MKX'])
def walk(k, n): return [w(L.run(E1 + [K(k)] * j + END)) for j in range(n)]
up, dn, le, ri = walk(2, 6), walk(12, 9), walk(7, 12), walk(8, 6)
C.ok('Up and Down step the city, Left and Right the match rate, and each stops at its end', [a for a, _ in up] == [10 ** 6, 2 * 10 ** 6, 5 * 10 ** 6, 10 ** 7, 10 ** 7, 10 ** 7] and [a for a, _ in dn] == STEPN[6::-1] + [10000] * 2 and [x for _, x in le] == STEPX[9::-1] + [100] * 2 and [x for _, x in ri] == [10 ** 5, 2 * 10 ** 5, 5 * 10 ** 5, 10 ** 6, 10 ** 6, 10 ** 6], (up, dn))
r = L.run(E1 + [K(2)] * 4 + [K(8)] * 4 + END); C.ok('  with a note on the page at the end', find(r, 'Use 10,000 to 10,000,000 other people.') != [] and find(r, 'Use a match rate from 1 in 100 to 1 in 1,000,000.') != [])
C.ok('  the boxes with a minus and a plus do the same', [w(L.run(E1 + [TAP(x, y)] + END)) for x, y in ((266, 30), (300, 30), (266, 67), (300, 67))] == [(5 * 10 ** 5, 10 ** 5), (2 * 10 ** 6, 10 ** 5), (10 ** 6, 5 * 10 ** 4), (10 ** 6, 2 * 10 ** 5)])
C.ok('  a tap anywhere else on the page changes nothing', all(w(L.run(E1 + [TAP(x, y)] + END)) == (10 ** 6, 10 ** 5) for x, y in ((10, 30), (200, 30), (300, 49), (300, 100), (160, 200))))
C.ok('  from a typed 1,234,567 people and 1 in 77,777 an arrow goes to the next step', [w(L.run(E1 + CITY(1234567, 77777) + [K(k)] + END)) for k in (2, 12, 8, 7)] == [(2 * 10 ** 6, 77777), (10 ** 6, 77777), (1234567, 10 ** 5), (1234567, 5 * 10 ** 4)])

# ---- point 1: the forms ----
refusals(L, 'City and match rate', E1 + [S(2)], [10 ** 6, 10 ** 5], {0: ([9999, 0, -5, 10000001, 1e300, 10000.5], ('from 10,000 to 10,000,000', 'whole number', 'Settings unchanged.')), 1: ([99, 0, -100, 1000001, 1e300, 0.00001, 100.5], ('from 100 to 1,000,000', 'whole number', 'Settings unchanged.'))}, '', w, END)
refusals(L, 'My own evidence', E1 + [S(3), S(1)], [1], {0: ([0, -1, .00009999, 1000001, 1e300], ('from 0.0001 to 1,000,000', 'Settings unchanged.'))}, '', lambda r: (r.G['MKOW'], r.G['MKEV']), OUT)
r = L.run(E1 + [S(3), S(1), F(12.34567)] + OUT); C.ok('own evidence of 12.34567 is kept to four digits, with a sentence', r.G['MKOW'] == 12.35 and r.G['MKEV'] == 6 and r.msgs == ['Rounded to 12.35 (four significant digits).'], r.msgs)
r = L.run(E1 + CITY(50000, 1000) + [S(3), K(12), S(1), CANCEL] + OUT); C.ok('Cancel in the form of the evidence keeps the line that was chosen', r.G['MKEV'] == 2 and w(r) == (50000, 1000) and not r.msgs)
C.ok('a tap picks each of the six lines of evidence, and one beside them picks none', [L.run(E1 + [S(3), TAP(50, 32 + 25 * i)] + OUT).G['MKEV'] for i in range(6)] == [1, 2, 3, 4, 5, 6] and L.run(E1 + [S(3), TAP(200, 82)] + OUT).G['MKEV'] == 1)

# ---- the quiz ----
KEY = {}; b = []
sys.path.insert(0, REPO + 'verify/matchlab_ver03'); from words import QUIZ, HELP; sys.path.insert(0, REPO + 'verify/round105/test'); import new_words; HELP = new_words.today('MatchLab', HELP)
C.ok('the quiz has six quotes, two of each kind', sorted(g for g, _, _ in QUIZ) == [1, 1, 2, 2, 3, 3])
norm = lambda s: re.sub(' +', ' ', s.replace('\u201c', Q).replace('\u201d', Q))
orders = set()
for sd in range(1, 25):
    right = sd % 7; L.p.ticks = sd; r0 = L.run(E1 + [S(4)] + OUT, seed=sd); od_ = [int(z) for z in r0.G['MKQO']]; orders.add(tuple(od_)); ev = []
    for i, n in enumerate(od_): g = QUIZ[n - 1][0]; ev += [S(g if i < right else g % 3 + 1)] + ([S(4)] if i < 5 else [])
    L.p.ticks = sd; r = L.run(E1 + [S(4)] + ev + OUT, seed=sd); t = [one(txt(r, i)) for i in pages(r)]; qs = [z for z in t if z.startswith('Who Got It Right?')]
    want = ['quiz %d of 6 right' % min(right, 6)]
    if sorted(od_) != list(range(1, 7)) or r.err or r.left or want[0] not in r.ret or r.G['MK_VALS'][6:] != [min(right, 6), 6] or 'You got %d of 6 right.' % min(right, 6) not in qs[-1]: b.append((sd, od_, r.err, r.ret, qs[-1][-200:]))
    for i, n in enumerate(od_):
        g, q, why = QUIZ[n - 1]; a = qs[2 * i + 1]; name = ('It is valid.', "It is the prosecutor's fallacy.", "It is the defender's fallacy.")[g - 1]
        if norm(q) not in a or norm(why) not in a or ('Right. ' if i < right else 'Not quite. ') + name not in a: b.append((sd, n, a))
C.ok('24 quizzes in %d different orders, with 0 to 6 right answers: each quote, its answer, its reason, the count, MK_VALS and the returned line' % len(orders), not b and len(orders) > 15, b[:1] or '')
r = L.run(E1 + [S(4), S(1), S(1), S(2), K(50)] + OUT); C.ok('a quote takes one answer, and an empty key does nothing', r.G['MKQN'] == 1 and r.G['MKQI'] == 1)
r = L.run(E1 + [S(4), K(42), K(30), K(43), K(8), K(44), S(4)] + OUT); C.ok('the keys 1, 2 and 3 answer, and Enter and Right go on', r.G['MKQN'] == 3 and r.G['MKQI'] == 4 and not r.err)
r = L.run(E1 + [S(4), S(1), S(4), S(1)] + OUT + []); r2 = L.run(E1 + [S(4), S(1), S(4), S(1), K(4), S(4)] + OUT); C.ok('leaving the quiz and coming back goes on where it was', r2.G['MKQN'] == 2 and r2.G['MKQI'] == 2)
o = set()
for tk in (1000, 1001, 5317, 98765): L.p.ticks = tk; o.add(tuple(L.run(E1 + END).G['MKQO']))
L.p.ticks = 0; C.ok('calculators whose RANDOM starts at the same place show the quotes in different orders, because the clock is mixed in', len(o) > 1, o)

# ---- the ways through ----
r = L.run(E1 + CITY(50000, 1000) + [S(3), K(12), K(4), S(4), S(1), K(4)] + M(5) + END); C.ok('Start over brings back the first city, no other evidence and a new quiz, and says so', w(r) == (10 ** 6, 10 ** 5) and r.G['MKEV'] == 1 and r.G['MKQN'] == 0 and find(r, 'Original city restored. The quiz starts over.') != [])
r = L.run(E1 + M(7)); C.ok('Quit ends the program', r.ended and not r.left and r.ret == 'MatchLab. 10 other matches to expect. See MK_VALS', r.ret)
seen = []
for i, ti in enumerate(('Three Claims About One Match', 'Add the Other Evidence', None, 'Who Got It Right?', None, 'MatchLab help 1/9: Start Here'), 1):
    if ti: r = L.run(E1 + M(i) + OUT); seen.append(ti in txt(r, pages(r)[2]))
r = L.run(E1 + M(3) + [F(20000, 200)] + END); C.ok('each line of the menu opens its page or form', all(seen) and w(r) == (20000, 200), seen)
r = L.run(E1 + [S(1), TAP(100, 50), K(4), TAP(100, 110), K(4), TAP(100, 180), K(4), K(42), K(4), K(43), K(4), K(44), K(4), S(4), K(4), S(5), K(4)] + OUT); t = [txt(r, i)[0] for i in pages(r)]
C.ok('on the page of claims a tap on a box, or the keys 1 to 3, opens its reason; Other and Help open theirs', [z for z in t if z.startswith(('The Lab', 'Prosec', 'Defend'))] == ['The Lab: Correct', "Prosecutor's Fallacy: Wrong", "Defender's Fallacy: Wrong"] * 2 and 'Add the Other Evidence' in t and "MatchLab help 3/9: The Lab's Number" in t and not r.err, t)
C.ok('Help opens at the page that belongs to the screen', [txt(r_, pages(r_)[3])[0][:16] for r_ in (L.run(E1 + [S(n), S(5), K(4)] + OUT) for n in (1, 3, 4))] == ['MatchLab help 3/', 'MatchLab help 6/', 'MatchLab help 4/'])

# ---- point 3: what is chosen and not measured is said ----
r = L.run(E1 + [S(5)] + [K(8)] * 9 + END); H_ = [one(txt(r, i)) for i in pages(r)[2:-1]]; every = ' '.join(H_); print('      the help has %d pages, %d words' % (len(H_), len(every.split())))
C.ok('the help has 9 pages, each with its words', len(H_) == 9 and all('help %d/9: ' % (i + 1) + ti in h and all(norm(p) in h for _, p in ps) for i, (h, (ti, ps)) in enumerate(zip(H_, HELP))), len(H_))
for z in ('We chose 10 for Weak, 100 for Moderate, and 10,000 for Strong.', "These examples use LRLab's ranges. Each label covers many values.", 'Find the LR first. Then choose a label.', 'Anyone else matches with a probability of 1 in 100,000. Multiply the starting odds by 100,000.', 'We assume the match and other evidence are independent whether the defendant or someone else left the sample.', 'pp. 17 to 18. LRLab adapts the labels.', 'Points away divides the odds by 100, as an alibi might. We picked 100 for this example.', 'No. We expect 10 other matches. If everyone starts equally likely, the probability that the defendant left the sample is 1 in 11 with the match alone.', 'In this model the person who left the sample always matches.', 'Everyone starts equally likely. In real cases some people could not have been there.', 'Close relatives may match more often than strangers.', 'A lab can mix up two samples.', 'It never calculates a probability of guilt.', 'The city, the match rate, and the quotes are made up.', 'Ten is an average.'): C.ok('the help says "%s"' % z, z in every)
r = L.run(E1 + [S(3)] + OUT); t = one(txt(r, pages(r)[-2])); C.ok('the page of evidence says who chose its numbers, that the evidence must be separate from the match, and that no percent is a probability of guilt', all(z in t for z in ("We chose the upper ends of LRLab's ranges for Weak, Moderate, and Strong (10, 100, and 10,000). Values can vary.", 'Use the multiplier only for independent evidence.', 'Neither gives a probability of guilt.')))
r = L.run(E1 + END); t = one(txt(r, 0)); C.ok('the opening page asks the question, gives the first step and carries the approved warning', all(z in t for z in ('What does a "1 in 100,000" match mean?', 'Tap Claims to compare three statements.', 'It cannot tell us who is guilty.', 'Teaching aid only. Not validated for clinical, forensic, or legal use.')))
r = L.run(E1 + [S(1), S(3), K(4)] + OUT); t = one(txt(r, pages(r)[3])); C.ok("the page on the defender's fallacy calls 1 in 11 right when nothing else is known, and names the two mistakes", 'Everyone starts equally likely here. With the match alone,' in t and '= 9.1%.' in t and 'Mistake 1. "The match is worth nothing."' in t and 'Mistake 2. Ignoring other evidence.' in t)
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
