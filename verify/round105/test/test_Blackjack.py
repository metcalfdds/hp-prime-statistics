"""test_Blackjack.py: beta ver01 (from git) beside beta ver02, one check for each fault mended in round 105.  (Since round 107 the new file is beta ver03.)"""
from kit_games import *
sys.path.insert(0, ROOT + 'extras/games/build')
sys.dont_write_bytecode = True
import blackjack_model as bm
NEW = ROOT + 'extras/games/Blackjack_beta_ver04.txt'; OLD = old('extras/games/Blackjack_beta_ver01.txt')
UP = list(range(2, 11)) + [1]; W = {1: 'hit', 2: 'stand', 3: 'double'}
def aces(path):
    p = fresh(path); p.ns['f_BQINIT'](); out = []
    for u in UP:
        p.G['BQYOU'] = [1, 1]; p.G['BQYOUS'] = [1, 2]; p.G['BQDLR'] = [u, 5]; p.G['BQDLRS'] = [1, 1]; p.G['BQHOLE'] = 1; p.G['BQST'] = 1; p.ns['f_BQHINT'](); note = p.G['BQNOTE']
        p.G['BQDEC'] = p.G['BQBOOK'] = 0; p.ns['f_BQTALLY'](1); out.append((W[p.ns['f_BQBASIC'](1)], W[p.ns['f_BQBASIC'](0)], p.G['BQBOOK']))
    return out, note
ex = [bm.basic_action(12, True, u, True) for u in UP]
a, b = aces(OLD), aces(NEW)
T.ok('two aces against 2 to 10 and ace: (first two cards, no double allowed, a hit counted by the book); the exact model says ' + ', '.join(W[x] for x in ex), a, b, all(x == ('hit', 'hit', 1) for x in b[0]) and set(ex) == {1})
print('      exact expected nets of two aces (hit, stand, double):', '; '.join('%s: %.3f %.3f %.3f' % (u, bm.hit_ev(12, True, u), bm.stand_ev(12, u), bm.double_ev(12, True, u)) for u in UP))
# every other hand is as it was, and as the model has it
def every(path):
    p = fresh(path); p.ns['f_BQINIT'](); r = {}
    for c1 in range(1, 11):
        for c2 in range(c1, 11):
            if (c1, c2) == (1, 1): continue
            for u in UP:
                p.G['BQYOU'] = [c1, c2]; p.G['BQDLR'] = [u, 5]; r[c1, c2, u] = [p.ns['f_BQBASIC'](q) for q in (1, 0)]
    return r
a, b = every(OLD), every(NEW); bad = 0
for (c1, c2, u), v in b.items():
    t, s = bm.add(*bm.add(0, False, c1), c2)
    bad += v != [bm.basic_action(t, s, u, True), bm.basic_action(t, s, u, False)]
T.ok('the other %d first hands: the same as before, and as the exact model' % len(b), '', 'different from before %d, from the model %d' % (sum(a[k] != b[k] for k in a), bad), a == b and bad == 0)
def sett(path):
    for sd in range(1, 60):
        p = Prog(path, seed=sd); p.prints = []; p.run([K(30), S(1), S(6), P(4)] + ([] if path == NEW else [F(0)]), 'BLACKJACK')
        q = p.screens[2][1]
        if any(t[0] == 'T' and 'Your turn' in t[1] for t in q): break
    return shown(p)[-1], p.G['BQST'], p.G['BQYOU']
a, b = sett(OLD), sett(NEW)
T.ok('Deal, Menu, Settings in the middle of a hand: the note, the state (1 = the hand is on), your cards', a, b, 'Finish this hand first' in b[0] and b[1] == 1 and len(b[2]) == 2 and a[2] == [])
b = run(NEW, [K(30), S(6), P(4), F(7), K(4)])
T.ok('  between hands Settings opens as before', '', (b.G['BQSEED'], shown(b)[-1]), b.G['BQSEED'] == 7)
T.end()
