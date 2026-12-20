#!/usr/bin/env python3
"""make_keno.py -- builds extras/games/Keno_beta_ver01.txt from Keno_template.txt.

Its helpers are Roulette beta ver01's word for word, with the prefix rw changed to ke; its pay table and the numbers
of its help come from keno_model.py, in exact fractions; its help pages 8 and 9 are page_origins.py's.
Roger Metcalf & Claude, 17 Dec 2026.

    python3 extras/games/build/make_keno.py
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); GAMES = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from fractions import Fraction as Fr
import keno_model as K
from page_origins import page, gosset

tpl = open(os.path.join(HERE, 'Keno_template.txt'), encoding='utf-8').read()
rw = open(os.path.join(GAMES, 'Roulette_beta_ver01.txt'), encoding='utf-8').read()
a = rw.index('// ------------------------------------------------------------\n// SMALL HELPERS')
b = rw.index('// ------------------------------------------------------------\n// THE WHEEL AND THE BETS')
helpers = re.sub(r'\brw([A-Z])', r'ke\1', rw[a:b].rstrip() + '\n')
assert 'rw' not in re.sub(r'//.*', '', helpers)

rets = {k: K.ret(k) for k in K.PAYS}
lo, hi = min(rets.values()), max(rets.values())
assert round(100 * float(lo)) == 71 and round(100 * float(hi)) == 75 and round(100 - 100 * float(hi)) == 25 and round(100 - 100 * float(lo)) == 29

tables = ['  // ---- the pay table, written by make_keno.py from keno_model.py: for 1 to 10 spots, what a ticket pays for a',
          '  //      chip with 0, 1, ..., k catches ----']
rows = ['{' + ', '.join(str(K.PAYS[k].get(c, 0)) for c in range(k + 1)) + '}' for k in range(1, 11)]
tables.append('  kePays := {' + rows[0] + ', ' + rows[1] + ', ' + rows[2] + ', ' + rows[3] + ',')
tables.append('    ' + ', '.join(rows[4:7]) + ',')
tables.append('    ' + ', '.join(rows[7:10]) + '};')
tables = '\n'.join(tables)

numbers = ['//   The chips that come back for each chip bet, on average (the house',
           '//   keeps the rest), and a ticket\'s SD, for 1 to 10 spots:']
for k in range(1, 11, 2):
    numbers.append('//     %2d spots %.6f (SD %.2f), %2d spots %.6f (SD %.2f)' % (k, float(rets[k]), float(K.var(k)) ** .5,
                                                                         k + 1, float(rets[k + 1]), float(K.var(k + 1)) ** .5))
numbers.append('//   10 catches of 10 spots: 1 time in %s.' % '{:,.0f}'.format(float(1 / K.p_catch(10, 10))))
numbers = '\n'.join(numbers)

why = '\n'.join([
    '  keLn("Every pay table here keeps 25% to 29% of each chip bet:", 113, keMAG);',
    '  keLn("ten times roulette\'s edge.  The big prizes, up to 100,000", 126, keMAG);',
    '  keLn("for 1, hide it well, because they are rare and cost the", 139, keMAG);',
    '  keLn("house little: 10 catches of 10 spots come up about 1 time", 152, keMAG);',
    '  keLn("in %s million tickets, and pay 100,000 of the %s million", 165, keMAG);' % (('%.1f' % (float(1 / K.p_catch(10, 10)) / 1e6),) * 2),
    '  keLn("chips those tickets bring in.", 178, keMAG);',
])

# the net of 50 games of 5 spots, 1 chip a game: its exact distribution, by convolution
one = {}
for c in range(6):
    v = K.PAYS[5].get(c, 0) - 1
    one[v] = one.get(v, 0) + K.p_catch(5, c)
dist = {0: Fr(1)}
for _ in range(50):
    nd = {}
    for s, p in dist.items():
        for v, q in one.items():
            nd[s + v] = nd.get(s + v, 0) + p * q
    dist = nd
cum, med = Fr(0), None
for s in sorted(dist):
    cum += dist[s]
    if med is None and cum >= Fr(1, 2): med = s
mean = sum(s * p for s, p in dist.items())
ahead = sum(p for s, p in dist.items() if s > 0)
assert abs(float(mean) - 50 * (float(rets[5]) - 1)) < 1e-9
nopay = 1 - sum(K.p_catch(5, c) for c in K.PAYS[5])
MN = '" + keMn + "'
longrun = '\n'.join([
    '  keLn("A keno ticket\'s net is skewed: most tickets lose their chip,", 30, keBLK);',
    '  keLn("and a few pay a lot.  With 5 spots, %.1f%% of tickets pay", 43, keBLK);' % (100 * float(nopay)),
    '  keLn("nothing at all, and 1 in %s pays 500 for 1.", 56, keBLK);' % '{:,.0f}'.format(float(1 / K.p_catch(5, 5))),
    '  keLn("So for a player of 50 games of 5 spots, 1 chip a game, the", 74, keMAG);',
    '  keLn("expected net, the mean, is %s%.2f chips, but the median, the", 87, keMAG);' % (MN, -float(mean)),
    '  keLn("player in the middle, ends at %s%d: the few big winners pull", 100, keMAG);' % (MN, -med),
    '  keLn("the mean up.  About %d in 100 such players end ahead.", 113, keMAG);' % round(100 * float(ahead)),
    '  keLn("The law of large numbers still holds: the average net of", 131, keBLUE);',
    '  keLn("many games closes in on the expected value, but slowly,", 144, keBLUE);',
    '  keLn("because a ticket\'s SD is large (%.1f chips with 5 spots)." , 157, keBLUE);' % (float(K.var(5)) ** .5),
    '  keLn("The casino sells millions of tickets, so its take is almost", 175, keBLUE);',
    '  keLn("exactly what the pay table says.", 188, keBLUE);',
]).replace('" , ', '", ')
assert med < 0 and float(mean) > med

pc = lambda c: '%.2f%%' % (100 * float(K.p_catch(5, c)))
hyper = '\n'.join([
    '  keLn("Your catches follow the hypergeometric distribution: the", 30, keBLK);',
    '  keLn("house draws 20 of the 80 numbers without replacement, and k", 43, keBLK);',
    '  keLn("of the 80 are yours.  The probability of exactly c catches is", 56, keBLK);',
    '  keLn("   C(k, c) " + CHAR(215) + " C(80 ' + MN + ' k, 20 ' + MN + ' c) / C(80, 20),", 72, keMAG);',
    '  keLn("where C(n, r) is the number of ways to choose r of n things.", 88, keBLK);',
    '  keLn("With 5 spots: 0 catches %s, 1 catch %s, 2 catches", 106, keBLUE);' % (pc(0), pc(1)),
    '  keLn("%s, 3 catches %s, 4 catches %s, and 5 catches" , 119, keBLUE);' % (pc(2), pc(3), pc(4)),
    '  keLn("1 time in %s.", 132, keBLUE);' % '{:,.0f}'.format(float(1 / K.p_catch(5, 5))),
    '  keLn("On average you catch k/4 of k spots, because 1 number in 4", 150, keBLK);',
    '  keLn("is drawn.  Caught draws your catches beside these", 163, keBLK);',
    '  keLn("probabilities, and the pay table adds them up into its", 176, keBLK);',
    '  keLn("expected value.", 189, keBLK);',
]).replace('" , ', '", ')

out = tpl.replace('%%HELPERS%%', helpers).replace('%%TABLES%%', tables).replace('%%NUMBERS%%', numbers)
out = out.replace('%%WHY%%', why).replace('%%LONGRUN%%', longrun).replace('%%HYPER%%', hyper)
out = out.replace('%%ORIGINS%%', page('ke', 8, 9)).replace('%%GOSSET%%', gosset('ke'))
assert '%%' not in out
open(os.path.join(GAMES, 'Keno_beta_ver01.txt'), 'w', encoding='utf-8').write(out)
print('wrote Keno_beta_ver01.txt, %d characters; median of 50 games of 5 spots %d, mean %.2f, P(ahead) %.4f'
      % (len(out), med, float(mean), float(ahead)))
