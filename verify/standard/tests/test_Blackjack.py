"""test_Blackjack.py: Blackjack beta ver04 against points 1 to 3 of verify/standard/README.md.
Independent numbers: an exact solver with fractions, written new for this test (not extras/games/build/blackjack_model.py); it finds the best play
and the exact probability of each net for an endless shoe, a dealer who stands on every 17, blackjack 3 to 2, double on two cards, no split."""
from kit_lab import *
from fractions import Fraction as Q
from functools import lru_cache
import statistics as ST, random, re
L = Lab('extras/games/Blackjack_beta_ver06.txt', 'BLACKJACK', quiet=('bqManyRun',))
# ---- the solver ----
PR = {c: Q(1, 13) for c in range(1, 10)}; PR[10] = Q(4, 13)
def val(h, a): return (h + 10, 1) if a and h + 10 <= 21 else (h, 0)          # h: aces as 1; a: an ace is in it
@lru_cache(None)
def deal(h, a):
    t = val(h, a)[0]
    if t >= 17: return ((min(t, 22), Q(1)),)
    d = {}
    for c, p in PR.items():
        for k, q in deal(h + c, a or c == 1): d[k] = d.get(k, 0) + p * q
    return tuple(d.items())
@lru_cache(None)
def dealer(u):
    d = {}; tot = 0
    for c, p in PR.items():
        if (u, c) in ((1, 10), (10, 1)): continue
        tot += p
        for k, q in deal(u + c, u == 1 or c == 1): d[k] = d.get(k, 0) + p * q
    return {k: v / tot for k, v in d.items()}
@lru_cache(None)
def stand(t, u): return sum(q * (1 if k == 22 or t > k else -1 if t < k else 0) for k, q in dealer(u).items())
@lru_cache(None)
def hit(h, a, u): return sum(p * (-1 if h + c > 21 else max(stand(val(h + c, a or c == 1)[0], u), hit(h + c, a or c == 1, u))) for c, p in PR.items())
@lru_cache(None)
def double(h, a, u): return sum(p * (-2 if h + c > 21 else 2 * stand(val(h + c, a or c == 1)[0], u)) for c, p in PR.items())
@lru_cache(None)
def best(h, a, u, can):
    if val(h, a)[0] >= 21: return 2
    o = {2: stand(val(h, a)[0], u), 1: hit(h, a, u)}
    if can: o[3] = double(h, a, u)
    return max(o, key=o.get)
def dist(play):
    d = {}
    def add(k, p): d[k] = d.get(k, 0) + p
    def go(h, a, u, first, p):
        x = play(h, a, u, first)
        for c, q in ([(0, Q(1))] if x == 2 else PR.items()):
            m = 2 if x == 3 else 1; b = a or c == 1
            if h + c > 21: add(-m, p * q)
            elif x == 1: go(h + c, b, u, False, p * q)
            else:
                for k, r in dealer(u).items(): t = val(h + c, b)[0]; add(m * (1 if k == 22 or t > k else -1 if t < k else 0), p * q * r)
    for u, pu in PR.items():
        bj = PR[10] if u == 1 else PR[1] if u == 10 else 0
        for c1, p1 in PR.items():
            for c2, p2 in PR.items():
                p = pu * p1 * p2; h = c1 + c2; a = 1 in (c1, c2)
                if val(h, a)[0] == 21: add(0, p * bj); add(Q(3, 2), p * (1 - bj)); continue
                add(-1, p * bj); go(h, a, u, True, p * (1 - bj))
    m = sum(k * v for k, v in d.items()); return {float(k): float(v) for k, v in d.items()}, float(m), float(sum((k - m) ** 2 * v for k, v in d.items())) ** .5
copy = lambda h, a, u, f: 1 if val(h, a)[0] < 17 else 2; never = lambda h, a, u, f: 1 if (val(h, a)[0] < 17 if val(h, a)[1] else h <= 11) else 2
EX = [dist(best), dist(copy), dist(never)]; L.fresh(init='bqInit'); G = L.p.G; NET = (-2, -1, 0, 1, 1.5, 2)
C.ok('the exact probabilities of the six nets with basic strategy', all(abs(a - EX[0][0].get(k, 0)) < 1e-11 for k, a in zip(NET, G['BQDIST'][0])), [round(EX[0][0][k], 6) for k in NET])
for i, nm in enumerate(('basic strategy', 'copy the dealer', 'never bust')):
    cum = []; s = 0
    for k in NET: s += EX[i][0].get(k, 0); cum.append(s)
    C.ok('%s: expected net %.6f, SD %.6f, and the table that Many draws from' % (nm, EX[i][1], EX[i][2]), abs(G['BQEV'][i] - EX[i][1]) < 1e-11 and abs(G['BQSD'][i] - EX[i][2]) < 1e-9 and all(abs(a - b) < 1e-11 for a, b in zip(cum, G['BQDIST'][3 + i])))
# ---- every first hand (all 55 pairs, two aces too), against every card: Hint ----
bad = []; n = 0; W = {1: 'hit', 2: 'stand', 3: 'double'}
for r1 in range(1, 14):
    for r2 in range(r1, 14):
        for u in range(1, 14):
            for chips in (100, 1):
                G['BQYOU'], G['BQYOUS'], G['BQDLR'], G['BQDLRS'], G['BQHOLE'], G['BQST'], G['BQCHIPS'], G['BQBETA'] = [r1, r2], [1, 2], [u, 5], [1, 1], 1, 1, chips, 1; a, b, c = min(r1, 10), min(r2, 10), min(u, 10)
                if val(a + b, 1 in (a, b))[0] == 21: continue
                L.f('bqHint'); w = W[best(a + b, 1 in (a, b), c, chips == 100)]; n += 1
                if G['BQNOTE'] != 'Basic strategy says: %s.' % w: bad.append((r1, r2, u, chips, G['BQNOTE'], w))
C.ok('Hint for all %d first hands, with chips to double and without: the best play' % n, not bad, bad[:4])
bad = []
for h in range(6, 21):
    for a in (False, True):
        for u in range(1, 11):
            cards = ([1] + [2] * ((h - 1) // 2) + [1] * ((h - 1) % 2) if a else [2] * ((h - 3 * (h % 2)) // 2) + [3] * (h % 2))
            if len(cards) < 3 or sum(cards) != h: continue
            G['BQYOU'] = cards; G['BQYOUS'] = [1] * len(cards); G['BQDLR'] = [u, 5]; G['BQCHIPS'] = 100; L.f('bqHint'); w = W[best(h, a or 1 in cards, u, False)]
            if G['BQNOTE'] != 'Basic strategy says: %s.' % w: bad.append((cards, u, G['BQNOTE'], w))
C.ok('Hint for hands of three cards or more, totals 6 to 20, hard and soft', not bad, bad[:4])
# ---- hands on the screen, card by card ----
CARDS = []; L.p.ns['f_BQNEWCARD'] = (lambda f: lambda: [CARDS.pop(0), 1] if CARDS else f())(L.p.ns['f_BQNEWCARD'])
def hands(cards, acts, bet=1, pre=()): CARDS[:] = cards; r = L.run([K(30)] + list(pre) + ([S(2), F(bet)] if bet != 1 else []) + [S(1)] + acts + [K(4), K(4), K(4)]); r.t = next(txt(r, i) for i in reversed(pages(r))); return r
H, D, X = S(1), S(2), S(3)
for nm, c, a, bet, text, net in (('blackjack', [1, 9, 13, 8], [], 1, 'Blackjack, paid 3 to 2! You win 1.5.', 1.5), ('blackjack, bet 100', [10, 9, 1, 8], [], 100, 'Blackjack, paid 3 to 2! You win 150.', 150), ('blackjack, bet 5', [1, 9, 11, 8], [], 5, 'Blackjack, paid 3 to 2! You win 7.5.', 7.5), ('two blackjacks', [1, 1, 12, 10], [], 7, 'Two blackjacks. A push.', 0),
        ('the dealer has blackjack under a ten', [9, 13, 10, 1], [], 7, 'The dealer has blackjack. You lose 7.', -7), ('21 with three cards against blackjack does not come up: the dealer looks first', [5, 1, 6, 11], [], 2, 'The dealer has blackjack. You lose 2.', -2), ('win by standing', [10, 7, 10, 10], [D], 3, 'Your 20 beats 17. You win 3.', 3), ('lose by standing', [10, 9, 7, 10], [D], 3, "The dealer's 19 beats 17. You lose 3.", -3),
        ('a push', [10, 9, 9, 10], [D], 3, 'Both 19. A push.', 0), ('bust', [10, 6, 6, 10, 10], [H], 100, 'You bust. You lose 100.', -100), ('the dealer busts', [10, 6, 2, 10, 10], [D], 4, 'The dealer busts. You win 4.', 4), ('double and win', [5, 6, 6, 10, 10, 10], [X], 50, 'The dealer busts. You win 100.', 100), ('double and lose', [5, 10, 6, 10, 2], [X], 50, "The dealer's 20 beats 13. You lose 100.", -100),
        ('double and push', [5, 10, 6, 10, 9], [X], 20, 'Both 20. A push.', 0), ('double and bust', [10, 6, 6, 10, 10], [X], 50, 'You doubled and bust. You lose 100.', -100), ('two aces, hit, hit to a soft 21', [1, 6, 1, 10, 9, 10], [H], 1, 'The dealer busts. You win 1.', 1), ('two aces, stand on a soft 12', [1, 10, 1, 7], [D], 1, "The dealer's 17 beats 12. You lose 1.", -1),
        ('the dealer stands on a soft 17', [10, 6, 8, 1], [D], 2, 'Your 18 beats 17. You win 2.', 2), ('the dealer draws on a soft 16', [10, 5, 8, 1, 13, 2], [D], 2, 'Both 18. A push.', 0), ('21 with three cards stands by itself', [5, 10, 6, 7, 10], [H], 2, 'Your 21 beats 17. You win 2.', 2)):
    r = hands(c, a, bet); sg = lambda v: ('+' if v > 0 else '') + fx(v, 0 if v == int(v) else 1); C.ok('%s: "%s"' % (nm, text), text in [z.replace('  ', ' ') for z in r.t] and r.G['BQCHIPS'] == 100 + net and mi('Hands 1   First bets %d   Your net %s' % (bet, sg(net))) in map(mi, r.t) and not r.err, r.t[-3:])
rnd = random.Random(4); bad = []; tot = 0
L.fresh(seed=3, init='bqInit'); G = L.p.G
for i in range(1500):
    if G['BQCHIPS'] < 1 or G['BQCHIPS'] > 1e5: G['BQCHIPS'] = 100
    b = rnd.randint(1, max(1, min(100, int(G['BQCHIPS'])))); G['BQBETA'] = b; ch = G['BQCHIPS']; bt = G['BQBETT']; L.f('bqDeal'); dbl = 1
    while G['BQST'] == 1:
        x = rnd.choice((1, 1, 2, 3)); k = len(G['BQYOU'])
        if x == 1: L.f('bqHit')
        elif x == 2: L.f('bqStand')
        else:
            can = k == 2 and G['BQCHIPS'] >= 2 * b; L.f('bqDouble')
            if can: dbl = 2
            elif G['BQST'] != 1 or not ('first two cards' in G['BQNOTE'] or 'Doubling needs' in G['BQNOTE']): bad.append('double refused')
    y, d = [[min(c, 10) for c in G[z]] for z in ('BQYOU', 'BQDLR')]; ty, td = [val(sum(z), 1 in z)[0] for z in (y, d)]
    if len(d) == 2 and td == 21: w = 0 if len(y) == 2 and ty == 21 else -1
    elif len(y) == 2 and ty == 21: w = 1.5
    elif ty > 21: w = -dbl
    else: w = dbl * (1 if td > 21 or ty > td else -1 if ty < td else 0)
    tot += b
    if G['BQCHIPS'] != ch + w * b or G['BQBETT'] != bt + b or G['BQHANDS'] != i + 1 or (ty <= 21 and len(d) > 2 and val(sum(d[:-1]), 1 in d[:-1])[0] >= 17): bad.append((y, d, dbl, b, G['BQCHIPS'] - ch, w))
C.ok('1,500 hands played at random with random bets: each settled as the rules say', not bad, bad[:3] or 'first bets %d' % tot)
G['BQNOTE'] = ''; t = L.draw('bqTable'); C.ok('  the net that basic strategy expects on those bets', any('expects ' + fx(EX[0][1] * tot, 2) + ' chips' in mi(z) for z in t), t[-1]); t = L.draw('bqRecDraw'); o = G['BQOUT']; m = sum(a * b for a, b in zip(o, NET)) / 1500
C.ok('  Hands: the average net, the blackjacks, the decisions by the book', any('Your average net a hand: %s%s bets' % ('+' if m > 0 else '', fx(m, 3)) in mi(z) for z in t) and any('Blackjacks: %d of 1,500 hands (%s' % (G['BQBJS'], fx(100 * G['BQBJS'] / 1500, 1)) in z for z in t) and any('%d of %s decisions' % (G['BQBOOK'], fx(G['BQDEC'], 0)) in z for z in t), t[-4:])
C.ok('  "probability 4.73%" of a blackjack: 2 (4/13)(1/13) = 8/169', '%.2f' % (100 * 8 / 169) == '4.73')
# ---- the bet, the last chip, the caps ----
refusals(L, 'Bet', [K(30), S(2)], [1], {0: ([0, 101, -1, .5, 1.5, 1000000, .0001], ('whole number of chips from 1 to 100', 'not changed'))}, '', lambda r: (r.G['BQBETA'], r.G['BQCHIPS']), [K(4)])
for b in (1, 100): r = L.run([K(30), S(2), F(b), K(4)]); C.ok('bet %d: taken' % b, r.G['BQBETA'] == b and not r.msgs and 'Bet %d' % b in ' '.join(last(r)))
def table(chips, bet=1, hands_=0):
    L.fresh(init='bqInit'); G = L.p.G; G['BQCHIPS'], G['BQBETA'], G['BQHANDS'] = chips, bet, hands_; CARDS[:] = [5, 6, 6, 10]; L.f('bqDeal'); return G['BQST'], G['BQNOTE'], L.draw('bqTable')
for ch, bet, hd, st, w in ((0, 1, 0, 0, 'No chips left.  Tap Menu'), (.5, 1, 0, 0, 'Only half a chip left.  Tap Menu'), (1, 1, 0, 1, ''), (1.5, 1, 0, 1, ''), (5, 6, 0, 0, 'more than your chips'), (100, 1, 99998, 1, ''), (100, 1, 99999, 0, '99,999 hands'), (999999.5, 1, 5, 1, ''), (1000000, 1, 5, 0, 'You broke the bank, 1,000,000 chips')):
    a, note, t = table(ch, bet, hd); C.ok('%s chips, bet %d, %s hands, Deal: %s' % (ch, bet, fx(hd, 0), w or 'a new hand'), a == st and w in note and ('Chips ' + fx(ch, 0 if ch == int(ch) else 1)) in t[1], note)
for ch, ok in ((1, 0), (1.5, 0), (2, 1)):
    table(ch); L.f('bqDouble'); C.ok('Double with %s chips on a bet of 1: %s' % (ch, 'played' if ok else 'refused, says "Doubling needs 2 chips"'), (L.p.G['BQST'] == 0) == bool(ok) and (ok or 'Doubling needs 2 chips' in L.p.G['BQNOTE']))
r = hands([5, 6, 6, 2, 2], [H, X, K(4), K(4)]); C.ok('Double after a hit: a note, and the hand goes on', find(r, 'only on your first two cards') != [])
r = hands([5, 6, 6, 2], [S(6), P(5), S(6), P(4), S(6), P(7), S(6), NOPICK, S(4), S(5)]); C.ok('new game, settings and quit in the middle of a hand: "Finish this hand first", and the hand stands', len(find(r, 'Finish this hand first')) == 3 and r.G['BQHANDS'] == 0 and not r.err)
r = L.run([K(30), S(2), CANCEL, S(6), NOPICK, S(6), P(4), CANCEL, S(4), S(2), NOPICK, S(2), P(2), CANCEL, K(4), K(4)]); C.ok('Cancel at every form and menu: nothing changed', last(r) == txt(r, 1) and r.G['BQMS'] == 1 and not r.err)
refusals(L, 'Settings', [K(30), S(6), P(4)], [0], {0: ([-1, 10000, 1.5, 1000000], ('from 0 to 9,999', 'whole'))}, '', lambda r: r.G['BQSEED'], [K(4)])
def game(sd, seed): r = L.run([K(30), S(6), P(4), F(sd), S(1), S(2), S(1), S(2), K(4), K(4)], seed=seed); return r.G['BQYOU'], r.G['BQDLR'], r.G['BQCHIPS']
C.ok('the same seed twice: the same cards; seeds 1, 9,999 too; seed 0: new cards', all(game(s, 1) == game(s, 2) for s in (1, 42, 9999)) and game(1, 1) != game(9999, 1) and game(0, 1) != game(0, 5))
# ---- many players ----
MANY = [K(30), S(4)]; OUT = [K(4), K(4)]
refusals(L, 'Many players', MANY + [S(2), P(1)], [20, 10], {0: ([19, 501, 0, -20, 20.5, 1000000], ('from 20 to 500', 'whole')), 1: ([9, 201, 0, -10, 10.5, 1000000], ('from 10 to 200', 'whole'))}, '', lambda r: (r.G['BQMP'], r.G['BQMH'], r.G['BQMS']), OUT)
r = L.run(MANY + [S(2), P(1), F(500, 41)] + OUT); C.ok('500 players of 41 hands (20,500): refused with the limit and its reason', '20,000 or fewer, to keep the wait short' in r.msgs[0] and r.G['BQMP'] == 100)
def many(i, n, h, seed):
    r = L.run(MANY + [S(2), P(i), F(n, h)] + OUT, seed=seed); return r
keep = []; L.wrap('bqManyDraw', lambda f, *a: (keep.append(list(L.p.G['BQMD'])), f(*a))[1])
for i, n, h, sd in ((1, 20, 10, 1), (1, 500, 40, 2), (1, 100, 200, 3), (2, 200, 50, 4), (3, 200, 100, 5), (3, 20, 200, 6), (1, 20, 10, 7), (2, 20, 10, 8)):
    r = many(i, n, h, sd); t = [mi(z) for z in txt(r, pages(r)[-2])]; v = [x / 2 for x in keep[-1]]; m = ST.fmean(v); s = 1.959964 * ST.stdev(v) / n ** .5; e = h * EX[i - 1][1]; sg = lambda x: ('+' if half(x, 2) > 0 else '') + fx(x, 2); a = sum(x > 0 for x in v)
    p = .5 * math.erfc(-(e - .25) / (EX[i - 1][2] * h ** .5) / 2 ** .5); w = ['Average net %s; 95%% CI %s to %s' % (sg(m), sg(m - s), sg(m + s)), 'Expected net %s (dashed); the CI %s it.' % (sg(e), 'holds' if m - s <= e <= m + s else 'misses'), 'Ahead: %d of %d (%s%%); the normal curve: ' % (a, n, fx(100 * a / n, 1))]
    q = next((z for z in t if z.startswith('Ahead')), ''); pp = float(q.split('curve: ')[1].rstrip('.%')) if q else 9; near = abs(m - e) < 4.5 * EX[i - 1][2] * (h / n) ** .5
    C.ok('Many, %s, %d players of %d hands: every number of the page' % (('basic', 'copy', 'never bust')[i - 1], n, h), len(v) == n and all(any(z.startswith(x) for z in t) for x in w) and abs(pp - p) < .0006 and near and not r.err, (w, round(p, 4)))
r = L.run(MANY + OUT, esc=1); C.ok('Esc at the first look: 20 players are kept', 'Many players: 20 players' in txt(r, pages(r)[2]) and not r.err)
# ---- the numbers of the help pages ----
r = L.run([K(30), S(5)] + [K(30)] * 8 + OUT); h = ' '.join(z for q in pages(r) for z in txt(r, q)); h = mi(re.sub(' +', ' ', h))
db = sum(PR[a] * dict(deal(a, a == 1)).get(22, 0) for a in PR); bj = Q(8, 169) * (1 - Q(8, 169)) / 2; nd = dist(lambda h, a, u, f: best(h, a, u, False))[1]; pd = sum(PR[u] * (1 - (PR[10] if u == 1 else PR[1] if u == 10 else 0)) * PR[a] * PR[b] for u in PR for a in PR for b in PR if val(a + b, 1 in (a, b))[0] < 21 and best(a + b, 1 in (a, b), u, True) == 3)
sd = EX[0][2]; ev = EX[0][1]; ph = lambda z: .5 * math.erfc(-z / 2 ** .5)
for nm, w in (('the dealer busts', 'in %.1f%% of hands' % (100 * db)), ('both bust', '%.1f%% of hands' % (100 * db * db)), ('the 3-to-2 blackjack', 'gives back %.1f%%' % (100 * bj)), ('copy the dealer', 'loses %.2f%% of every chip bet' % (-100 * EX[1][1])), ('basic strategy', 'cuts the loss to %.2f%% of the first bets' % (-100 * ev)), ('no chips to double', 'loses %.2f%% of the bets, not 1.09%%' % (-100 * nd)),
        ('one hand', '\u2212%.4f bets on average, with an SD of %.2f bets' % (-ev, sd)), ('100 hands', 'expects %.2f chips, and the SD is %.1f: about %.0f players in 100' % (-100 * ev, 10 * sd, 100 * ph((100 * ev - .25) / sd / 10))), ('10,000 hands', 'expects %.0f chips, the SD is %.0f, and about %.0f players in 100' % (-1e4 * ev, 100 * sd, 100 * ph((1e4 * ev - .25) / sd / 100))), ('1,000,000 hands', 'expects %s, and the SD is %s' % (fx(-1e6 * ev, 0), fx(1000 * sd, 0))),
        ('the six nets', 'lose 2, %.1f%%; lose 1, %.1f%%; push, %.1f%%; win 1, %.1f%%; blackjack, %.1f%%; win 2, %.1f%%' % tuple(100 * EX[0][0][k] for k in NET)), ('the three strategies', 'basic strategy \u2212%.2f%%, copy the dealer \u2212%.2f%%, and never bust \u2212%.2f%% of the first bet' % tuple(-100 * z[1] for z in EX))): C.ok('help, %s: "%s"' % (nm, w), w in h)
C.ok('  1.09%% is of the first bets: a double comes up in %.2f%% of hands, so of all chips bet it would be %.2f%%; no page says "of every chip bet" of it' % (100 * pd, -100 * ev / (1 + float(pd))), h.count('of every chip bet') == 1 and '1.09% of the chips bet' not in h)
C.ok('  the words on basic strategy (help 5/9), each against the solver', all(best(t, False, u, False) == 2 for t in range(17, 21) for u in PR) and all(best(t, False, u, False) == (2 if 2 <= u <= 6 else 1) for t in range(13, 17) for u in PR) and all(best(12, False, u, False) == (2 if 4 <= u <= 6 else 1) for u in PR) and all((best(11, False, u, True) == 3) == (u != 1) and (best(10, False, u, True) == 3) == (2 <= u <= 9) for u in PR))
rnd = random.Random(5)
def cover(n, h, i, reps):
    d, e, s = EX[i]; k = list(d); w = list(d.values()); hold = 0
    for _ in range(reps): v = [math.fsum(rnd.choices(k, w, k=h)) for _ in range(n)]; m = ST.fmean(v); hold += abs(m - h * e) <= 1.959964 * ST.stdev(v) / n ** .5
    return hold / reps
c = cover(20, 10, 0, 4000); C.ok('  "93 to 95 runs in 100" hold the expected net: 4,000 runs of 20 players, the fewest', .92 < c < .95, c)
r = L.run([K(30), S(6), P(3), K(4), K(4)]); C.ok('the page Why with no hands: 0 chips, and 1.09%', find(r, 'Your first bets: 0 chips in 0 hands.') != [] and find(r, 'still keeps 1.09% of the first bets') != [])
r = L.run([K(30), S(3), K(4), K(4)]); C.ok('Hands with none played: a sentence, no division by 0', find(r, 'No hands yet') != [] and not r.err)
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
