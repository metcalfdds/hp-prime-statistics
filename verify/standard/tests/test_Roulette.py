"""test_Roulette.py: Roulette beta ver03 against points 1 to 3 of verify/standard/README.md.
Independent numbers: the pockets each bet covers, written out below; exact binomial sums with fractions; the chi-square tail by numerical integration."""
from kit_lab import *
from fractions import Fraction as Q
import statistics as ST, random, re, numpy as np
L = Lab('extras/games/Roulette_beta_ver06.txt', 'ROULETTE', quiet=('rwManyRun',))
RED = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}; EU = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26]
US = [0, 28, 9, 26, 30, 11, 7, 20, 32, 17, 5, 22, 34, 15, 3, 24, 36, 13, 1, 37, 27, 10, 25, 29, 12, 8, 19, 31, 18, 6, 21, 33, 16, 4, 23, 35, 14, 2]
N36 = set(range(1, 37)); nm = lambda p: '00' if p == 37 else str(p); col = lambda p: 'green' if p in (0, 37) else 'red' if p in RED else 'black'
BETS = [(1, 0, 'Red', RED, 1), (2, 0, 'Black', N36 - RED, 1), (3, 0, 'Odd', {n for n in N36 if n % 2}, 1), (4, 0, 'Even', {n for n in N36 if n % 2 == 0}, 1), (5, 0, 'Low, 1 to 18', set(range(1, 19)), 1), (6, 0, 'High, 19 to 36', set(range(19, 37)), 1)]
BETS += [(7, d, 'Dozen %d to %d' % (12 * d - 11, 12 * d), set(range(12 * d - 11, 12 * d + 1)), 2) for d in (1, 2, 3)] + [(8, n, 'Number ' + nm(n), {n}, 35) for n in range(38)]
nums = lambda t: [mi(re.sub(' +', ' ', z)) for z in t]; sg = lambda x, d=2: ('+' if half(x, d) > 0 else '') + fx(x, d)
AM = [S(6), P(5), P(2), F(0)]
class rolls:
    "the next random whole numbers that the program asks for"
    def __init__(s, v): s.v = iter(v)
    def __enter__(s): s.f = L.p.rng.randint; L.p.rng.randint = lambda a, b: next(s.v)
    def __exit__(s, *a): L.p.rng.randint = s.f
def fresh(am, seed=1): L.fresh(seed=seed, init='rwInit'); G = L.p.G; G['RWAM'] = am; L.f('rwGame'); return G
# ---- the wheels, and every bet on every pocket ----
for am, w in ((0, EU), (1, US)):
    G = fresh(am); C.ok('the %s wheel: %d pockets in the order of a real one, each number once' % (('European', 'American')[am], len(w)), list(G['RWSEQ']) == w and sorted(w) == list(range(37 + am)))
    bad = []; n = 0; tot = {}
    for k, b, name, win, pay in BETS:
        if b == 37 and not am: continue
        for i, p in enumerate(w, 1):
            for st in (1, 100):
                G['RWCHIPS'], G['RWSPINS'], G['RWBET'], G['RWBK'], G['RWBN'], G['RWSTAKE'] = 100, 0, 0, k, b, st; n += 1
                with rolls([i] * 10): L.f('rwSpin') if st == 1 and k in (1, 8) and p < 3 else (G.__setitem__('RWLAST', p), L.f('rwSettle', p))
                v = st * pay if p in win else -st; tot[name] = tot.get(name, 0) + v; t = '%s, %s: you %s %s.' % (nm(p), col(p), 'win' if v > 0 else 'lose', fx(abs(v), 0))
                if G['RWCHIPS'] != 100 + v or G['RWRES'] != t or G['RWSPINS'] != 1 or G['RWBET'] != st or L.f('rwBetS') != name: bad.append((name, p, st, G['RWCHIPS'], G['RWRES'], t))
    C.ok('  every bet on every pocket, %d spins of 1 and of 100 chips: the pay, the chips and the words' % n, not bad, bad[:3]); C.ok('  so every bet loses exactly %d chips when each pocket comes up once: %s%%' % (1 + am, fx(100 * (1 + am) / (37 + am), 2)), set(tot.values()) == {-(1 + am) * 101} and abs(L.f('rwEdge') - (1 + am) / (37 + am)) < 1e-14)
# ---- through the menus: every bet, its words on the table ----
for pre, am in (([], 0), (AM, 1)):
    bad = []
    for k, b, name, win, pay in BETS:
        if b == 37 and not am: continue
        r = L.run([K(30)] + pre + [S(2), P(k)] + ([P(b)] if k == 7 else [F(b)] if k == 8 else []) + [S(1), K(4)], seed=b + k); t = nums(last(r)); G = r.G; p = G['RWLAST']; v = pay if p in win else -1
        w = ['Your bet: ' + name, 'Stake 1 chip; pays %d to 1' % pay, 'Chips: %d' % (100 + v), '%s, %s: you %s %d.' % (nm(p), col(p), 'win' if v > 0 else 'lose', abs(v)), 'Your net: %s chip%s' % (sg(v, 0), '' if abs(v) == 1 else 's'), 'Expected net: ' + sg(-(1 + am) / (37 + am)), 'The house keeps %s%%' % fx(100 * (1 + am) / (37 + am), 2), 'average: 1 \u2212 36/%d.' % (37 + am)]
        if r.err or r.msgs or any(x not in t for x in w): bad.append((name, [x for x in w if x not in t], r.err))
    C.ok('the %s wheel: each of its bets chosen in the menu and spun, every line of the table' % ('European', 'American')[am], not bad, bad[:2])
refusals(L, 'One number, one zero', [K(30), S(2), P(8)], [17], {0: ([-1, 37, 38, 17.5, 1000000, .0001], ('whole number from 0 to 36', 'not changed'))}, '', lambda r: (r.G['RWBK'], r.G['RWBN']), [K(4)])
refusals(L, 'One number, with the 00', [K(30)] + AM + [S(2), P(8)], [17], {0: ([-1, 38, 36.5, 1000000], ('from 0 to 36, or 37 for the 00',))}, '', lambda r: (r.G['RWBK'], r.G['RWBN']), [K(4)])
refusals(L, 'Stake', [K(30), S(3)], [1], {0: ([0, 101, -1, .5, 1.5, 1000000, .0001], ('whole number of chips from 1 to 100', 'not changed'))}, '', lambda r: r.G['RWSTAKE'], [K(4)])
refusals(L, 'Settings', [K(30), S(6), P(5), P(2)], [0], {0: ([-1, 10000, 1.5, 1000000], ('from 0 to 9,999', 'whole'))}, '', lambda r: (r.G['RWSEED'], r.G['RWAM']), [K(4)])
r = L.run([K(30), S(2), NOPICK, S(2), P(7), NOPICK, S(2), P(8), CANCEL, S(3), CANCEL, S(6), NOPICK, S(6), P(5), NOPICK, S(6), P(5), P(2), CANCEL, S(5), S(2), CANCEL, K(4), K(4)]); C.ok('Cancel at every form and menu: the table as before', last(r) == txt(r, 1) and not r.err)
r = L.run([K(30), S(2), P(8), F(5), S(1), S(1)] + AM + [K(4)]); t = nums(last(r)); C.ok('a new wheel: a new game, no old number, bet or net', 'Your bet: Red' in t and 'Chips: 100' in t and 'American wheel, 0 and 00' in t and r.G['RWHIST'] == [] and 'Expected net: 0.00' in [z.replace('\u2212', '') for z in t])
r = L.run([K(30)] + AM + [S(2), P(8), F(37), S(6), P(5), P(1), F(0), K(4)]); C.ok('a bet on 00, then the European wheel: the bet is not left on a number that is gone', r.G['RWBK'] == 1 and r.G['RWAM'] == 0)
# ---- the last chip, the caps ----
for ch, st, tot, sp, w in ((0, 1, 0, 0, 'No chips left'), (1, 1, 0, 0, None), (5, 6, 0, 0, 'more than your chips'), (100, 1, 99999, 0, None), (100, 1, 100000, 0, 'The record is full (100,000 spins)'), (100, 1, 0, 99999, None), (100, 1, 0, 100000, '100,000 spins with a bet'), (999999, 1, 0, 0, None), (1000000, 1, 0, 0, 'You broke the bank, 1,000,000 chips')):
    G = fresh(0); G['RWCHIPS'], G['RWSTAKE'], G['RWTOT'], G['RWSPINS'] = ch, st, tot, sp; L.f('rwSpin'); C.ok('%s chips, stake %d, %s spins counted, %s with a bet, Spin: %s' % (fx(ch, 0), st, fx(tot, 0), fx(sp, 0), w or 'played'), G['RWSPINS'] == sp + (w is None) and (w or '') in G['RWNOTE'], G['RWNOTE'])
G = fresh(0); G['RWCHIPS'] = 3; G['RWBK'] = 2
with rolls([2, 2, 2, 2, 2, 2, 2, 2, 2, 2]): L.f('rwSpin10')
C.ok('ten spins with 3 chips, all lost: it stops at 0 chips and says so', G['RWCHIPS'] == 0 and G['RWSPINS'] == 3 and 'No chips left' in G['RWNOTE'])
def game(sd, seed): r = L.run([K(30), S(6), P(5), P(1), F(sd), S(1), S(1), S(6), P(1), K(4)], seed=seed); return r.G['RWHIST']
C.ok('the same seed twice: the same numbers (1, 42, 9,999); seed 0: new ones', all(game(s, 1) == game(s, 2) for s in (1, 42, 9999)) and game(1, 1) != game(9999, 1) and game(0, 1) != game(0, 2), game(42, 1))
r = L.run([K(30), S(6), P(1), S(6), P(1), K(4)]); C.ok('the last 15 numbers, the newest first', len(r.G['RWHIST']) == 15 and r.G['RWHIST'][0] == r.G['RWLAST'] and r.G['RWSPINS'] == 20)
# ---- where the ball landed ----
def upper(df, x):
    a = x ** .5; b = a + 14 + df ** .5; t = np.linspace(a, b, 20001); w = np.ones(20001); w[1:-1:2] = 4; w[2:-1:2] = 2
    with np.errstate(divide='ignore'): y = np.exp((df - 1) * np.log(t) - t * t / 2 - (df / 2 - 1) * math.log(2) - math.lgamma(df / 2))
    return float((y * w).sum() * (b - a) / 60000)
for am in (0, 1):
    n = 37 + am
    for nmx, cnt in (('one spin', [1] + [0] * (n - 1)), ('every spin on one number', [0] * (n - 1) + [1000]), ('all counts equal', [100] * n), ('one spin short of the rough guide', [5] * (n - 1) + [4]), ('enough for the test', [5] * n), ('1,000 random spins', None), ('100,000 spins', None)):
        G = fresh(am, 7)
        if cnt is None:
            for _ in range(1 if '1,000' in nmx else 100): L.f('rwAddSpins', 1000)
            cnt = list(G['RWCNT'])
        else: G['RWCNT'] = list(cnt); G['RWTOT'] = sum(cnt)
        T = sum(cnt); t = nums(L.draw('rwRecDraw')); order = [0] + ([37] if am else []) + list(range(1, 37)); x = sum((c - T / n) ** 2 for c in cnt) * n / T; p = upper(n - 1, x) if x > 0 else 1; c3 = [sum(c for c, q in zip(cnt, order) if col(q) == z) for z in ('red', 'black', 'green')]
        pt = 'p-value below 0.001' if p < .001 else 'p-value'; w = ['\u03c7\u00b2 = %s with %d df, ' % (fx(x, 2), n - 1), 'Red %s%%, black %s%%, green %s%% of the spins.' % tuple(fx(100 * c / T, 1) for c in c3), 'A fair wheel: %s%%, %s%%, and %s%%.' % (fx(1800 / n, 1), fx(1800 / n, 1), fx(100 * (n - 36) / n, 1))]
        z = next((q for q in t if 'df, p-value' in q), '');
        g = p < .001 and z.endswith('below 0.001') or p >= .001 and abs(float(re.findall(r'[\d.]+', z.split('p-value')[1])[0]) / (100 if z.rstrip('.').endswith('%') else 1) - p) < .0006
        C.ok('Landed, %d pockets, %s: chi-square, p, the colors, the caution' % (n, nmx), all(any(q.startswith(a) for q in t) for a in w) and g and any('rough guide' in q for q in t) == (T < 5 * n), z)
G = fresh(0); G['RWTOT'] = 99500; L.f('rwAddSpins', 1000); C.ok('+1000 with 99,500 spins: refused with the limit', G['RWTOT'] == 99500 and '100,000 spins at most' in G['RWNOTE'])
r = L.run([K(30), S(1), S(4), S(1), S(3), K(4), K(4)]); C.ok('Clear: the record is empty, the chips are not touched', r.G['RWTOT'] == 0 and sum(r.G['RWCNT']) == 0 and r.G['RWSPINS'] == 1 and find(r, 'No spins yet') != [])
# ---- many players ----
MANY = [K(30), S(5)]; OUT = [K(4), K(4)]
refusals(L, 'Many players', MANY + [S(2)], [20, 10], {0: ([19, 1001, 0, -20, 20.5, 1000000], ('from 20 to 1,000', 'whole')), 1: ([9, 1001, 0, -10, 10.5, 1000000], ('from 10 to 1,000', 'whole'))}, '', lambda r: (r.G['RWMP'], r.G['RWMS']), OUT)
def ahead(cv, n, s):
    "P(36 K / cv > s), K binomial(s, cv/n), exactly"
    p = Q(cv, n); return float(sum(math.comb(s, k) * p ** k * (1 - p) ** (s - k) for k in range(s + 1) if Q(36 * k, cv) > s))
keep = []; L.wrap('rwManyDraw', lambda f, *a: (keep.append(list(L.p.G['RWMD'])), f(*a))[1])
for (k, b, cv), am, n, s, sd in (((1, 0, 18), 0, 20, 10, 1), ((1, 0, 18), 0, 1000, 10, 2), ((8, 17, 1), 0, 200, 10, 3), ((8, 0, 1), 1, 20, 10, 4), ((7, 2, 12), 0, 200, 100, 5), ((8, 37, 1), 1, 300, 1000, 6), ((4, 0, 18), 1, 1000, 1000, 7), ((8, 17, 1), 0, 200, 36, 8), ((7, 3, 12), 1, 50, 30, 9)):
    r = L.run([K(30)] + (AM if am else []) + [S(2), P(k)] + ([P(b)] if k == 7 else [F(b)] if k == 8 else []) + [S(5), S(2), F(n, s)] + OUT, seed=sd); t = nums(txt(r, pages(r)[-2])); v = [36 / cv * x - s for x in keep[-1]]; m = math.fsum(v) / n; S1 = ST.stdev(v) if n > 1 else 0; h = 1.959964 * S1 / n ** .5; N = 37 + am; e = -s * (1 + am) / N; a = sum(x > 0 for x in v); p = ahead(cv, N, s)
    w = ['Average net %s; 95%% CI %s to %s' % (sg(m), sg(m - h), sg(m + h)), 'Expected net %s (dashed); the CI %s it.' % (sg(e), 'holds' if m - h <= e <= m + h else 'misses')]; z = next((q for q in t if q.startswith('Ahead: %d of %s (%s%%); exact probability ' % (a, fx(n, 0), fx(100 * a / n, 1)))), ''); pp = z.split('probability ')[1].rstrip('.') if z else '9'; q = float(pp.rstrip('%')) / (100 if pp.endswith('%') else 1) if re.match(r'^[\d.]+%?$', pp) else -1
    ends = [z for z in t if re.match(r'^\+[\d,]+ chips$', z)]; top = s * (36 // cv - 1); true = ends and float(ends[0].split()[0].replace(',', '')) <= top
    C.ok('Many, %s, %s wheel, %d players of %d spins: every number, and an end of the scale (%s) that can be won' % (L.f('rwBetS'), ('European', 'American')[am], n, s, ends[0] if ends else '?'), all(x in t for x in w) and abs(q - p) < .0006 and true and not r.err, [x for x in w if x not in t] or (w[0], round(p, 4), pp))
for k, b, n, s in ((1, 0, 20, 10), (7, 1, 20, 10), (1, 0, 20, 1000)):
    G = fresh(0); G['RWBK'], G['RWBN'], G['RWMS'], G['RWMP'], G['RWMK'], G['RWMD'] = k, b, s, n, n, [s] + [s // 2] * (n - 1); t = nums(L.draw('rwManyDraw')); top = s * (1 if k == 1 else 2); C.ok('a player who wins all %d spins on %s: the right end of the chart reads +%s chips, the most there is' % (s, L.f('rwBetS'), fx(top, 0)), '+%s chips' % fx(top, 0) in t, [z for z in t if z.endswith(' chips')])
r = L.run(MANY + OUT, esc=1); C.ok('Esc at the first look: 20 players are kept', 'Many players: 20 players' in txt(r, pages(r)[-2]) and not r.err)
bad = 0
for cv, N, s in ((18, 37, 10), (1, 37, 1000), (1, 38, 10), (12, 38, 100), (18, 38, 1000)):
    fresh(N - 37); L.f('rwMakeCdf', s, cv / N); c = 0.0; p = Q(cv, N); cdf = L.p.G['RWCDF']
    for i in range(s + 1): c += math.exp(math.lgamma(s + 1) - math.lgamma(i + 1) - math.lgamma(s - i + 1) + i * math.log(cv / N) + (s - i) * math.log(1 - cv / N)); bad = max(bad, abs(cdf[i] - min(c, 1)))
C.ok('the table from which the players\' wins are drawn, five cases to 1,000 spins, against the binomial: largest difference', bad < 1e-9, bad)
# ---- the pages Why and Help ----
for pre, am in (([], 0), (AM, 1)):
    e = fx(100 * (1 + am) / (37 + am), 2); r = L.run([K(30)] + pre + [S(3), F(10), S(1), S(1), S(6), P(4), K(4), K(4)], seed=3); t = nums(txt(r, pages(r)[-2])); C.ok('the page Why, %d pockets: the bets, the expected net, the edge' % (37 + am), 'You have bet 20 chips in 2 spins.' in t and 'Expected net: %s chips, \u2212%s%% of the chips bet.' % (sg(-20 * (1 + am) / (37 + am)), e) in t and any('loses %s%% of itself' % e in z for z in t) and any('keeps about %s%%' % e in z for z in t), t[1:4])
r = L.run([K(30), S(6), P(7)] + [K(30)] * 8 + OUT); h = mi(re.sub(' +', ' ', ' '.join(z for q in pages(r) for z in txt(r, q))))
tail = lambda n, s: ahead(18, 37, s)
for a, w in (('2.70% and 5.26%', '%.2f%% of every chip bet on the European wheel, %.2f%% on the American' % (100 / 37, 200 / 38)), ('that line holds for both wheels', 'every bet loses that much on average, whatever came before'), ('100 spins', 'expects to end %.1f chips down' % (100 / 37)), ('10,000 spins', 'expects %.0f chips, and the SD is only %.0f' % (1e4 / 37, 100 * (4 * 18 * 19 / 37 ** 2) ** .5)), ('with the 00', '%.1f chips, %.0f chips, and %.2f%% in their place' % (200 / 38, 2e4 / 38, 200 / 38)), ('the degrees of freedom', '36 df (37 with the 00)'), ('the reason of the rough guide', 'Under 5 spins a number (185, or 190)'), ('the interval', '\u00b1 1.96 SD/\u221aplayers')): C.ok('help, %s: "%s"' % (a, w), w in h)
z = lambda c, n: .5 * math.erfc((n / 37) / (36 / c * (c / 37 * (1 - c / 37) * n) ** .5) / 2 ** .5); C.ok('  "almost no one is still ahead" after 10,000 spins on red: %.4f; on one number: %.2f, so the page says "a bet on one number takes longest"' % (z(18, 1e4), z(1, 1e4)), z(18, 1e4) < .005 and .25 < z(1, 1e4) < .4 and find(L.run(MANY + OUT), 'a bet on one number takes longest') != [])
rnd = np.random.default_rng(3); cov = lambda c, N, n, s: float(np.mean([(lambda v: abs(v.mean() + s * (N - 36) / N) <= 1.959964 * v.std(ddof=1) / n ** .5)(36 / c * rnd.binomial(s, c / N, n) - s) for _ in range(4000)]))
q = [cov(1, 37, 20, 10), cov(18, 37, 200, 100), cov(1, 37, 200, 100)]; C.ok('  "about 90 to 95 runs in 100 give a CI that holds the expected net": 4,000 runs of each of three settings', all(.88 < x < .96 for x in q), q)
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
