#!/usr/bin/env python3
"""make_blackjack.py -- builds extras/games/Blackjack_beta_ver01.txt from Blackjack_template.txt.

Its helpers are Roulette beta ver01's word for word, with the prefix rw changed to bq (from rwCm to rwPgEnd); its tables
and numbers come from blackjack_model.py, in exact fractions, written with 12 significant digits; its help page 8 is
page_origins.py's.  Roger Metcalf & Claude, 17 Dec 2026.

    python3 extras/games/build/make_blackjack.py
"""
import os, re, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); GAMES = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from fractions import Fraction as Fr
import blackjack_model as M
from page_origins import page, gosset
from scipy.stats import norm

tpl = open(os.path.join(HERE, 'Blackjack_template.txt'), encoding='utf-8').read()
rw = open(os.path.join(GAMES, 'Roulette_beta_ver01.txt'), encoding='utf-8').read()

# ---- the helpers: Roulette's, from its comma routine to rwPgEnd, with the prefix changed ----
a = rw.index('// ------------------------------------------------------------\n// SMALL HELPERS')
b = rw.index('// ------------------------------------------------------------\n// THE WHEEL AND THE BETS')
helpers = re.sub(r'\brw([A-Z])', r'bq\1', rw[a:b].rstrip() + '\n')
assert 'rw' not in re.sub(r'//.*', '', helpers)

# ---- the model ----
dists = [M.hand_dist(M.STRATS[k]) for k in ('basic', 'copy', 'nobust')]
evs = [M.ev(d) for d in dists]
sds = [math.sqrt(M.var(d)) for d in dists]
hard, soft, hardL, softL = M.basic_tables()
code = {1: 'H', 2: 'S', 3: 'D'}
g12 = lambda x: '%.12g' % float(x)


def lst(xs): return '{' + ', '.join(xs) + '}'


def cum(d):
    c, out = Fr(0), []
    for o in M.OUT:
        c += d[o]; out.append(g12(c))
    out[-1] = '1'
    return lst(out)


tables = []
tables.append('  // ---- basic strategy, written by make_blackjack.py from blackjack_model.py: for each total (hard 5 to 21,')
tables.append('  //      soft 13 to 21), the action against the dealer\'s 2, 3, ..., 10 and ace: H hit, S stand, D double;')
tables.append('  //      the tables L, where doubling is not allowed ----')
tables.append('  bqHard := ' + lst('"%s"' % ''.join(code[x] for x in hard[t]) for t in range(5, 22)) + ';')
tables.append('  bqSoft := ' + lst('"%s"' % ''.join(code[x] for x in soft[t]) for t in range(13, 22)) + ';')
tables.append('  bqHardL := ' + lst('"%s"' % ''.join(code[x] for x in hardL[t]) for t in range(5, 22)) + ';')
tables.append('  bqSoftL := ' + lst('"%s"' % ''.join(code[x] for x in softL[t]) for t in range(13, 22)) + ';')
tables.append('  // ---- a hand\'s net: basic strategy\'s exact probabilities; the nets in bets and in half bets; the')
tables.append('  //      cumulative probabilities of the three strategies (the last set to 1) ----')
tables.append('  bqDist := {' + lst(g12(dists[0][o]) for o in M.OUT) + ', {-2, -1, 0, 1, 1.5, 2}, {-4, -2, 0, 2, 3, 4},')
tables.append('    ' + cum(dists[0]) + ',')
tables.append('    ' + cum(dists[1]) + ',')
tables.append('    ' + cum(dists[2]) + '};')
tables.append('  bqEV := ' + lst(g12(e) for e in evs) + ';')
tables.append('  bqSD := ' + lst(g12(s) for s in sds) + ';')
tables = '\n'.join(tables)
assert len(tables.split('bqHard := ')[1].split(';')[0]) < 400

# ---- the numbers for the header ----
both = sum(M.CARD[u] * (1 - M.p_dealer_bj(u)) * M.dealer_final(u)[22] for u in M.CARD) * M.dealer_from(0, False)[22]
dbust = sum(M.CARD[u] * (1 - M.p_dealer_bj(u)) * M.dealer_final(u)[22] for u in M.CARD)
bonus = Fr(1, 2) * dists[1][Fr(3, 2)]
pct = lambda x, d=2: ('%.' + str(d) + 'f') % (100 * float(x))
numbers = '\n'.join([
    '//   Expected net of a hand, in bets, and its SD: basic strategy %s (SD %.4f),' % (g12(evs[0]), sds[0]),
    '//   copy the dealer (hit below 17, never double) %s (SD %.4f), never bust' % (g12(evs[1]), sds[1]),
    '//   (stand on any hard 12 or more, never double) %s (SD %.4f).  The' % (g12(evs[2]), sds[2]),
    '//   dealer busts in %s%% of hands; a player who copies the dealer busts' % pct(dbust, 1),
    '//   as often, and both bust in %s%% of hands, which the player loses;' % pct(both, 1),
    '//   the 3-to-2 blackjack gives back %s%%.  A blackjack is dealt to the' % pct(bonus, 1),
    '//   player with a probability of 8/169 = %s%%.' % pct(Fr(8, 169)),
])

E = 'bqMn'
why = '\n'.join([
    '  bqLn("Copy the dealer, hitting below 17, and you bust as often as", 74, bqBLK);',
    '  bqLn("the dealer does, in %s%% of hands.  You both bust in %s%%" , 87, bqBLK);' % (pct(dbust, 1), pct(both, 1)),
    '  bqLn("of hands, and you lose them all: that is the house\'s edge.", 100, bqBLK);',
    '  bqLn("The 3-to-2 blackjack gives back %s%%, so copying the dealer", 113, bqBLK);' % pct(bonus, 1),
    '  bqLn("loses %s%% of every chip bet, on average." , 126, bqBLK);' % pct(-evs[1]),
    '  bqLn("Basic strategy, the best play for these rules, stands on", 144, bqMAG);',
    '  bqLn("low totals when the dealer is likely to bust, and doubles", 157, bqMAG);',
    '  bqLn("when you are likely to win.  It cuts the loss to %s%% of" , 170, bqMAG);' % pct(-evs[0]),
    '  bqLn("every chip bet, and no way of playing these rules does better.", 183, bqMAG);',
]).replace('%" , ', '%", ').replace('" , ', '", ')


def fmt(x, d):
    s = ('{:,.%df}' % d).format(x)
    return s


def ahead(n): return norm.cdf((n * float(evs[0]) - 0.25) / (sds[0] * math.sqrt(n)))


longrun = '\n'.join([
    '  bqLn("One hand is a gamble, for you and for the house.  With", 30, bqBLK);',
    '  bqLn("basic strategy a hand nets " + bqMn + "%s bets on average, with an SD" , 43, bqBLK);' % ('%.4f' % -float(evs[0])),
    '  bqLn("of %.2f bets: the luck of one hand is 100 times the edge.", 56, bqBLK);' % sds[0],
    '  bqLn("After 100 hands of 1 chip the house expects %s chips, and", 74, bqBLUE);' % fmt(-100 * float(evs[0]), 2),
    '  bqLn("the SD is %s: about %d players in 100 are still ahead.", 87, bqBLUE);' % (fmt(10 * sds[0], 1), round(100 * ahead(100))),
    '  bqLn("After 10,000 hands it expects %s chips, the SD is %s," , 105, bqBLUE);' % (fmt(-10000 * float(evs[0]), 0), fmt(100 * sds[0], 0)),
    '  bqLn("and about %d players in 100 are ahead.  After 1,000,000" , 118, bqBLUE);' % round(100 * ahead(10000)),
    '  bqLn("hands it expects %s, and the SD is %s: almost no one is" , 131, bqBLUE);' % (fmt(-1e6 * float(evs[0]), 0), fmt(1000 * sds[0], 0)),
    '  bqLn("still ahead.  The expected loss grows like n, the spread", 144, bqBLUE);',
    '  bqLn("only like " + CHAR(8730) + "n.", 157, bqBLUE);',
    '  bqLn("A casino plays millions of hands, so its take is almost", 175, bqMAG);',
    '  bqLn("exactly %s%% of the chips bet: for the house, blackjack is" , 188, bqMAG);' % pct(-evs[0]),
    '  bqLn("not a gamble at all.", 201, bqMAG);',
]).replace('" , ', '", ')
assert 'is 100 times the edge' in longrun and abs(sds[0] / -float(evs[0]) - 100) < 5

d0 = dists[0]
basic = '\n'.join([
    '  bqLn("Basic strategy is the best play for these rules, worked out", 30, bqBLK);',
    '  bqLn("exactly for every total and every dealer\'s card.  Hint shows", 43, bqBLK);',
    '  bqLn("it, and Hands counts how often you played by the book.", 56, bqBLK);',
    '  bqLn("Here it stands on 17 or more; stands on 13 to 16 against a", 74, bqBLUE);',
    '  bqLn("2 to 6 and hits against a 7 or more; stands on 12 against a", 87, bqBLUE);',
    '  bqLn("4 to 6; doubles 11 against a 2 to 10, and 10 against a 2 to 9.", 100, bqBLUE);',
    '  bqLn("A hand\'s net, in bets, and its exact probability with basic", 118, bqBLK);',
    '  bqLn("strategy: lose 2, %s%%; lose 1, %s%%; push, %s%%;" , 131, bqBLK);' % (pct(d0[Fr(-2)], 1), pct(d0[Fr(-1)], 1), pct(d0[Fr(0)], 1)),
    '  bqLn("win 1, %s%%; blackjack, %s%%; win 2, %s%%.  Hands draws" , 144, bqBLK);' % (pct(d0[Fr(1)], 1), pct(d0[Fr(3, 2)], 1), pct(d0[Fr(2)], 1)),
    '  bqLn("your own proportions beside these.", 157, bqBLK);',
    '  bqLn("The expected net of a hand: basic strategy " + bqMn + "%s%%, copy" , 175, bqMAG);' % pct(-evs[0]),
    '  bqLn("the dealer " + bqMn + "%s%%, and never bust " + bqMn + "%s%% of the bet." , 188, bqMAG);' % (pct(-evs[1]), pct(-evs[2])),
]).replace('" , ', '", ')
# the rules of thumb in the text, checked against the tables
ups = list(range(2, 11)) + [1]
H = lambda t, u: code[hard[t][ups.index(u)]]
assert all(H(t, u) == 'S' for t in range(17, 22) for u in ups)
assert all(H(t, u) == ('S' if 2 <= u <= 6 else 'H') for t in range(13, 17) for u in ups)
assert all(H(12, u) == ('S' if 4 <= u <= 6 else 'H') for u in ups)
assert all(H(11, u) == ('D' if u != 1 else 'H') for u in ups) and all(H(10, u) == ('D' if 2 <= u <= 9 else 'H') for u in ups)

out = tpl.replace('%%HELPERS%%', helpers).replace('%%TABLES%%', tables).replace('%%NUMBERS%%', numbers)
out = out.replace('%%WHY%%', why).replace('%%LONGRUN%%', longrun).replace('%%BASIC%%', basic).replace('%%ORIGINS%%', page('bq', 8, 9)).replace('%%GOSSET%%', gosset('bq'))
assert '%%' not in out
open(os.path.join(GAMES, 'Blackjack_beta_ver01.txt'), 'w', encoding='utf-8').write(out)
print('wrote Blackjack_beta_ver01.txt, %d characters; basic %.6f copy %.6f nobust %.6f' % (len(out), evs[0], evs[1], evs[2]))
