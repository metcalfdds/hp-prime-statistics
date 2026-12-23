"""test_Keno.py: Keno beta ver05 against points 1 to 3 of verify/standard/README.md.
Independent numbers: exact fractions of whole counts, C(k, c) C(80-k, 20-c) / C(80, 20)."""
from kit_lab import *
from fractions import Fraction as Q
import statistics as ST, random, re
L = Lab('extras/games/Keno_beta_ver06.txt', 'KENO', quiet=('keManyRun',))
prob = lambda k, c: Q(math.comb(k, c) * math.comb(80 - k, 20 - c), math.comb(80, 20)) if c <= 20 else Q(0)
PAY = {1: (0, 3), 2: (0, 0, 12), 3: (0, 0, 1, 42), 4: (0, 0, 1, 4, 120), 5: (0, 0, 0, 2, 18, 500), 6: (0, 0, 0, 1, 5, 75, 1800), 7: (0, 0, 0, 1, 2, 15, 300, 5000), 8: (0, 0, 0, 0, 0, 10, 90, 1500, 25000), 9: (0, 0, 0, 0, 0, 4, 45, 350, 4000, 40000), 10: (0, 0, 0, 0, 0, 2, 20, 150, 1000, 5000, 100000)}
RET = {k: sum(prob(k, c) * v for c, v in enumerate(PAY[k])) for k in PAY}; SD = {k: float(sum(prob(k, c) * (v - RET[k]) ** 2 for c, v in enumerate(PAY[k]))) ** .5 for k in PAY}
odds = lambda p: '%s%%' % fx(100 * p, 2) if p >= .001 else '1 in ' + fx(1 / p, 0) if 1 / p < 1e6 else '1 in %s million' % fx(1 / p / 1e6, 1)
L.fresh(init='keInit'); G = L.p.G
C.ok('the probability of every catch, 65 of them: largest relative difference from the exact fractions', max(abs(L.f('keProb', k, c) / float(prob(k, c)) - 1) for k in PAY for c in range(k + 1)) < 1e-12); C.ok('  the pays in the program are those of its pay table', all(tuple(G['KEPAYS'][k - 1]) == PAY[k] for k in PAY))
cell = lambda i: TAP(10 + 30 * ((i - 1) % 10) + 12, 22 + 17 * ((i - 1) // 10) + 7); spots = lambda k: [cell(i) for i in range(1, k + 1)]
def nums(t): return [mi(re.sub(' +', ' ', z)) for z in t]
for k in PAY:
    r = L.run([K(30)] + spots(k) + [S(6), P(2), K(4), K(4)]); q = [i for i in pages(r) if any(z.startswith('The pay table for') for z in txt(r, i))][0]; t = nums(txt(r, q)); rest = float(sum(prob(k, c) for c, v in enumerate(PAY[k]) if v == 0))
    ok = t[0] == 'The pay table for %d spot%s' % (k, '' if k == 1 else 's')
    for c, v in enumerate(PAY[k]):
        if v: w = [str(c), fx(v, 0) + ' for 1', odds(float(prob(k, c))), fx(float(prob(k, c) * v), 4)]; ok = ok and any(t[i:i + 4] == w for i in range(len(t)))
    ok = ok and 'Any other catch pays nothing: %s.' % odds(rest) in t and any('comes back as %s chips' % fx(float(RET[k]), 4) in z for z in t) and any('the house keeps %s%%.' % fx(100 - 100 * float(RET[k]), 2) in z for z in t)
    adds = sum(half(float(prob(k, c) * v), 4) for c, v in enumerate(PAY[k]) if v); C.ok('%d spots: the pay table, every pay, probability and product; %.4f comes back (the rounded column adds up to %.4f, and the page says "before rounding")' % (k, RET[k], adds), ok and any('the sum of Adds before rounding' in z for z in t) and not r.err and abs(adds - float(RET[k])) < 2.6e-4)
    tb = nums(last(r)); C.ok('  the table: spots, and what the house keeps', 'Spots %d (up to 10); the house keeps %s%% of a chip.' % (k, fx(100 - 100 * float(RET[k]), 2)) in tb)
# ---- every catch of every number of spots: the pay on the table, the chips, the record ----
def draw(k, c, chips, bet, seed=None):
    "a draw that catches exactly c of the first k numbers"
    L.fresh(init='keInit'); G = L.p.G; G['KEPICK'] = [1] * k + [0] * (80 - k); G['KEK'] = k; G['KECHIPS'] = chips; G['KEBET'] = bet; want = list(range(1, c + 1)) + list(range(k + 1, k + 21 - c)); perm = list(range(1, 81)); rq = []
    for i in range(20): j = perm.index(want[i]); rq.append(j + 1); perm[i], perm[j] = perm[j], perm[i]
    return rq
def catch(k, c, chips, bet):
    draws = draw(k, c, chips, bet)
    seq = iter(draws); G = L.p.G; save = L.p.rng.randint; L.p.rng.randint = lambda a, b: next(seq)
    try: L.f('keDraw')
    finally: L.p.rng.randint = save
    return G
bad = []; n = 0
for k in PAY:
    for c in range(k + 1):
        for bet in (1, 100):
            G = catch(k, c, 100, bet); v = PAY[k][c] * bet; n += 1
            w = 'You caught %d of %d: ' % (c, k) + ('paid %s for a bet of %d!' % (fx(v, 0), bet) if v else 'no pay this time.')
            if G['KECHIPS'] != 100 - bet + v or G['KERES'] != w or sum(G['KEDRAWN']) != 20 or G['KEREC'][(k - 1) * 11 + c] != 1 or abs(G['KEEXPT'] - bet * (float(RET[k]) - 1)) > 1e-9: bad.append((k, c, bet, G['KECHIPS'], G['KERES'], w))
C.ok('every catch of 1 to 10 spots with a bet of 1 and of 100, %d draws: the pay, the chips, the words, the record' % n, not bad, bad[:3])
# ---- the board: ends, the 11th spot, taking off, gaps ----
r = L.run([K(30)] + spots(10) + [cell(80), K(4)]); C.ok('an 11th spot: refused, 10 stay', sum(r.G['KEPICK']) == 10 and r.G['KEK'] == 10 and any('10 spots at most' in z for z in last(r)))
r = L.run([K(30), cell(1), cell(80), cell(80), K(4)]); C.ok('the first and the last number; a second tap takes a spot off', r.G['KEPICK'][0] == 1 and sum(r.G['KEPICK']) == 1 == r.G['KEK'])
r = L.run([K(30), TAP(38, 25), TAP(12, 38), TAP(311, 60), TAP(5, 60), K(4)]); C.ok('taps between the cells and beside the board: no spot', r.G['KEK'] == 0 and not r.err)
r = L.run([K(30), S(1), K(4)]); C.ok('Draw with no spot: a sentence says what to do', any('Pick 1 to 10 numbers first' in z for z in last(r)) and r.G['KEGAMES'] == 0)
r = L.run([K(30), S(2), S(1), S(3), K(4)]); C.ok('Quick picks 5 spots, Draw plays, Clear takes all off', r.G['KEGAMES'] == 1 and r.G['KEK'] == 0 and sum(r.G['KEPICK']) == 0 == sum(r.G['KEDRAWN']))
r = L.run([K(30)] + spots(5) + [S(1), cell(3), K(4)]); C.ok('a tap after a draw: the old draw and its result leave the board', sum(r.G['KEDRAWN']) == 0 and not find(r, 'You caught', pages(r)[-1]))
# ---- chips, bets, caps ----
for ch, bet, g, w in ((0, 1, 0, 'No chips left'), (1, 1, 0, None), (5, 6, 0, 'more than your chips'), (100, 1, 99998, None), (100, 1, 99999, '99,999 games'), (999999, 1, 3, None), (1000000, 1, 3, 'You broke the bank, 1,000,000 chips')):
    draw(5, 0, ch, bet); G = L.p.G; G['KEGAMES'] = g; L.f('keDraw'); C.ok('%s chips, bet %d, %s games, Draw: %s' % (fx(ch, 0), bet, fx(g, 0), w or 'played'), (G['KEGAMES'] == g + 1) if w is None else (G['KEGAMES'] == g and w in G['KENOTE']))
SETB = [K(30), S(6), P(5)]
refusals(L, 'Settings', SETB, [1, 0], {0: ([0, 101, -1, .5, 1.5, 1000000, .0001], ('whole number of chips from 1 to 100', 'nothing was changed')), 1: ([-1, 10000, 2.5, 1000000], ('from 0 to 9,999', 'whole'))}, '', lambda r: (r.G['KEBET'], r.G['KESEED'], r.G['KECHIPS']), [K(4)])
r = L.run([K(30), S(2), S(1), S(6), P(5), F(100, 0), K(4)]); C.ok('a new bet, the same seed: the game goes on', r.G['KEBET'] == 100 and r.G['KEGAMES'] == 1)
r = L.run([K(30), S(2), S(1), S(6), P(5), F(3, 9999), K(4)]); C.ok('a new seed: a new game, as the form says, with the new bet', r.G['KEBET'] == 3 and r.G['KEGAMES'] == 0 and r.G['KECHIPS'] == 100)
def game(sd, seed): r = L.run([K(30), S(6), P(5), F(1, sd), S(2), S(1), S(1), K(4)], seed=seed); return r.G['KEPICK'], r.G['KEDRAWN']
C.ok('the same seed twice: the same spots and draws (1, 42, 9,999); seed 0: new ones', all(game(s, 1) == game(s, 2) for s in (1, 42, 9999)) and game(1, 1) != game(9999, 1) and game(0, 1) != game(0, 2))
r = L.run([K(30), S(6), NOPICK, S(6), P(5), CANCEL, S(5), S(2), CANCEL, K(4), K(4)]); C.ok('Cancel at every form and menu: the table as before', last(r) == txt(r, 1) and r.G['KEMP'] == 100 and not r.err)
# ---- the net on the table, and the page Caught ----
L.fresh(seed=5, init='keInit'); G = L.p.G; rnd = random.Random(2); exp = 0; bet = 0; rec = {}
for i in range(400):
    k = rnd.randint(1, 10); b = rnd.randint(1, 100); G['KEPICK'] = [0] * 80; G['KECHIPS'] = max(G['KECHIPS'], 200) if G['KECHIPS'] < 1e6 else 200
    for j in rnd.sample(range(80), k): G['KEPICK'][j] = 1
    G['KEK'] = k; G['KEBET'] = b; ch = G['KECHIPS']; L.f('keDraw'); c = sum(x and y for x, y in zip(G['KEPICK'], G['KEDRAWN'])); exp += b * (RET[k] - 1); bet += b; rec.setdefault(k, []).append(c); assert G['KECHIPS'] == ch - b + b * PAY[k][c] and sum(G['KEDRAWN']) == 20
G['KENOTE'] = ''; L.f('keTable'); t = nums([z[1] for z in visible(L.p.cur['G1'])]); C.ok('400 random tickets: each paid by the table, 20 different numbers drawn; the expected net', 'The pay table expects %s chips on those bets.' % fx(float(exp), 2) in t and any('Games 400 Chips bet %s ' % fx(bet, 0) in z for z in t), t[-1])
for k in PAY:
    G['KEK'] = k; t = nums(L.draw('keRecDraw')); v = rec[k]; win = sum(PAY[k][c] > 0 for c in v); pw = float(sum(prob(k, c) for c in range(k + 1) if PAY[k][c])); w = ['Your catches with %d spot%s: %d games' % (k, '' if k == 1 else 's', len(v)), 'Your catches a game, on average: %s; expected %d/4 = %s.' % (fx(ST.fmean(v), 2), k, fx(k / 4, 2)), 'Paid: %d of %d games (%s%%); probability %s%%.' % (win, len(v), fx(100 * win / len(v), 1), fx(100 * pw, 2))]
    C.ok('Caught, %d spots: the average catch, the paid tickets, the probability' % k, all(x in t for x in w), [x for x in w if x not in t] or w[2])
r = L.run([K(30), S(4), K(4), K(4)]); C.ok('Caught with no games: a sentence, no division by 0', find(r, 'No games with 5 spots yet') != [] and not r.err)
# ---- many players ----
MANY = lambda k: [K(30)] + spots(k) + [S(5)]; OUT = [K(4), K(4)]
refusals(L, 'Many players', MANY(5) + [S(2)], [20, 10], {0: ([19, 501, 0, -20, 20.5, 1000000], ('from 20 to 500', 'whole')), 1: ([9, 501, 0, -10, 10.5, 1000000], ('from 10 to 500', 'whole'))}, '', lambda r: (r.G['KEMP'], r.G['KEMG']), OUT)
r = L.run(MANY(5) + [S(2), F(101, 100)] + OUT); C.ok('101 players of 100 games (10,100): refused with the limit and its reason', '10,000 or fewer, to keep the wait short' in r.msgs[0] and r.G['KEMP'] == 100)
keep = []; L.wrap('keManyDraw', lambda f, *a: (keep.append(list(L.p.G['KEMD'])), f(*a))[1]); sg = lambda x, d: ('+' if half(x, d) > 0 else '') + fx(x, d)
for k, n, g, sd in ((1, 100, 50, 1), (2, 20, 10, 2), (2, 500, 20, 3), (5, 100, 50, 4), (8, 20, 500, 5), (10, 200, 50, 6), (10, 21, 10, 7), (3, 333, 30, 8)):
    r = L.run(MANY(k) + [S(2), F(n, g)] + OUT, seed=sd); t = nums(txt(r, pages(r)[-2])); v = keep[-1]; m = ST.fmean(v); s = 1.959964 * ST.stdev(v) / n ** .5; e = g * float(RET[k] - 1); a = sum(x > 0 for x in v); o = sorted(v); q = lambda f: o[math.ceil(f * n - 1e-9) - 1]; cap = math.floor(min(q(.98), max(q(.75) + 3 * (q(.75) - q(.25)), q(.9)))); past = sum(x > cap for x in v)
    w = ['Average net %s; rough 95%% CI %s to %s' % (sg(m, 2), sg(m - s, 2), sg(m + s, 2)), "Median net %s: the middle of the players' nets." % sg(ST.median(v), 1), 'Expected net %s (dashed); the CI %s' % (sg(e, 2), 'holds it.' if m - s <= e <= m + s else 'misses it' + (': few big prizes.' if e > m + s else '.')), 'Ahead: %d of %d (%s%%).' % (a, n, fx(100 * a / n, 1))]
    C.ok('Many, %d spots, %d players of %d games: average, interval, median, ahead, and %d players past the chart' % (k, n, g, past), all(x in t for x in w) and any('and %d more up to %s' % (past, sg(max(v), 0)) in z for z in t) == (past > 0) and all(x >= -g for x in v) and not r.err, [x for x in w if x not in t] or w[0])
def bars(v):
    "since beta ver04: green when all in the bar are ahead, red when all are behind, gray otherwise; the bars of the last drawing against the nets"
    G = L.p.G; o = [i for i in L.p.cur['G1'] if i[0] == 'R' and i[4] == 140 and 34 <= i[1] <= 311 and i[5] in (G['KEGRN'], G['KERED'], G['KEGRAY'])]; return o
bad = []; seen = set()
for k in range(1, 11):
    for n, g in ((60, 50), (200, 20), (40, 200)):
        G = L.p.G; G['KEK'], G['KEMP'], G['KEMG'] = k, n, g; L.f('keManyRun'); G['KEMK'] = len(G['KEMD']); v = list(G['KEMD']); L.f('keManyDraw'); o = bars(v); c = [i[5] for i in o]; seen |= set(c)
        ok = c == sorted(c, key=[G['KERED'], G['KEGRAY'], G['KEGRN']].index) and c.count(G['KEGRAY']) <= 1 and (G['KEGRAY'] in c) <= (min(v) <= 0 <= max(v)) and (min(v) >= 0 or G['KERED'] in c or G['KEGRAY'] in c) and (0 not in v or G['KEGRAY'] in c)
        if k == 2 and not any(x == 0 for x in v) and G['KEGRAY'] in c: ok = ok and any(x < 0 for x in v) and any(x > 0 for x in v)
        if not ok: bad.append((k, n, g, c))
C.ok('30 histograms: red bars, at most one gray bar (a mix, or a net of 0), green bars, in this order', not bad and len(seen) == 3, bad[:2])
r = L.run(MANY(5) + OUT, esc=1); C.ok('Esc at the first look: 20 players are kept', 'Many players: 20 players' in txt(r, pages(r)[-2]) and not r.err)
L.fresh(seed=1, init='keInit'); G = L.p.G; G['KEK'], G['KEMP'], G['KEMG'] = 5, 500, 20; v = []
for _ in range(6): L.f('keManyRun'); v += G['KEMD']
C.ok('3,000 players of 20 games of 5 spots: how many never win against the exact probability of 0.9031 to the 20th', abs(sum(x == -20 for x in v) / 3000 - float(1 - sum(prob(5, c) for c in (3, 4, 5))) ** 20) < .03, sum(x == -20 for x in v) / 3000)
# ---- the numbers of the help pages ----
r = L.run([K(30), S(6), P(7)] + [K(30)] * 8 + OUT); h = mi(re.sub(' +', ' ', ' '.join(z for q in pages(r) for z in txt(r, q))))
none5 = float(prob(5, 0) + prob(5, 1) + prob(5, 2)); d = {0: 1.0}
for _ in range(50):
    e = {}
    for x, p in d.items():
        for c, y in enumerate(PAY[5]): e[x + y] = e.get(x + y, 0) + p * float(prob(5, c))
    d = {x: p for x, p in e.items() if p > 1e-16}
s = 0
for x in sorted(d):
    s += d[x]
    if s >= .5: med = x - 50; break
ahead = sum(p for x, p in d.items() if x > 50)
for nm, w in (('5 spots that pay nothing', '%.1f%% of tickets pay nothing at all' % (100 * none5)), ('5 of 5', '1 in %s pays 500' % fx(float(1 / prob(5, 5)), 0)), ('50 games', 'the mean, is \u2212%.2f chips' % (50 * float(1 - RET[5]))), ('the median, from the exact distribution of 50 games', 'ends at \u2212%d' % -med), ('ahead after 50 games', 'About %.0f in 100 such players end ahead' % (100 * ahead)), ('the SD of a ticket', '(%.1f chips with 5 spots)' % SD[5]),
        ('the catches with 5 spots', '0 catches %.2f%%, 1 catch %.2f%%, 2 catches %.2f%%, 3 catches %.2f%%, 4 catches %.2f%%, and 5 catches 1 time in 1,551' % tuple(100 * prob(5, c) for c in range(5))), ('10 of 10', '1 time in %.1f million tickets' % (float(1 / prob(10, 10)) / 1e6)), ('the edges', 'keeps %.0f%% to %.0f%% of each chip bet' % (100 - 100 * max(RET.values()), 100 - 100 * min(RET.values()))), ('roulette', '%.2f%% of every chip bet, and %.2f%% with the 00' % (100 / 37, 200 / 38)), ('blackjack', '1.09% when you play basic strategy')): C.ok('help, %s: "%s"' % (nm, w), w in h)
C.ok('  "ten times roulette\'s edge": 25% against 2.70%, 9 to 11 times', all(9 < (1 - float(x)) * 37 < 11 for x in RET.values())); C.ok('  the median 34 chips down lies below the mean', med == -34 < 50 * float(RET[5] - 1))
C.ok('  help 6/9 gives the two limits of the chart, the gray bars and the interval', 'no lower than the 90th percentile and no higher than the 98th' in h and 'gray for a net of 0 or' in h and 'a mix.' in h and '\u00b1 1.96 SD/\u221aplayers' in h)
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
