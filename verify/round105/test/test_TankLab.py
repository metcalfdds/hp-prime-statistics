"""test_TankLab.py: beta ver02 (from git) beside beta ver03, one check for each fault mended in round 105.  (Since round 107 the new file is beta ver04.)"""
from kit_games import *
import kit_games
def run(f, ev, **k): return kit_games.run(f, ev, quiet=('kqManyRun',), **k)
NEW = ROOT + 'programs/TankLab_beta_ver08.txt'; OLD = old('programs/TankLab_beta_ver02.txt')
def page(path, k): return shown(run(path, [K(30), S(5)] + [K(30)] * (k - 1) + [K(4), K(4)]), k + 1)
# exact, for N = 300 and k = 5
N, k = 300, 5; pm = {m: math.comb(m - 1, k - 1) / math.comb(N, k) for m in range(k, N + 1)}
rule = lambda m: m + m / k - 1
E = lambda f: sum(p * f(m) for m, p in pm.items())
em, er = E(lambda m: m), E(rule); sm, sr = math.sqrt(E(lambda m: (m - em) ** 2)), math.sqrt(E(lambda m: (rule(m) - er) ** 2)); s2 = 2 * math.sqrt((N - k) * (N + 1) / (12 * k)); below = sum(p for m, p in pm.items() if rule(m) < N)
a, b = page(OLD, 5), page(NEW, 5)
T.ok('help 5/7; exact for N = 300, k = 5: SD %.1f (largest), %.1f (rule), %.1f (twice the average)' % (sm, sr, s2), a[10], b[6:11], sm < sr < s2 and any('it spreads the least' in t for t in b) and not any('spreads the least.' in t for t in b))
T.ok('  the rule averages %.1f and is below N %.1f%% of the time' % (er, 100 * below), a[6:8], b[6], abs(er - N) < 1e-6 and 'average out to N' in b[6])
# the same estimates in both versions for the same random numbers
def est(path):
    p = fresh(path); p.ns['f_KQINIT'](); p.rng.seed(7); p.busy = 1; p.ns['f_KQMANYRUN'](); p.ns['f_KQMANYDRAW'](); p.snap('x'); return [p.G[z] for z in ('KQV1', 'KQV2', 'KQV3')], [t for t in shown(p) if '%' in t]
a, b = est(OLD), est(NEW)
T.ok('the three rules over 1,000 rounds: averages, SDs, proportions below N', a[1], b[1], a == b)
# keys with no job, Help and Cancel on the page of many rounds
def cost(path, ev):
    p = run(path, [K(30), S(4)] + ev + [K(4), K(4)]); return p.screens[3][2] * .00017, shown(p, 2) == shown(p, len(p.screens) - 2), p.err
a, b = cost(OLD, [K(50)]), cost(NEW, [K(50)])
T.ok('many rounds: seconds of work after the key + (0.17 ms a statement)', '%.1f' % a[0], '%.1f' % b[0], b[0] < .1 and not b[2])
b = cost(NEW, [S(5), K(4)]); c = cost(NEW, [S(2), F(None)] ) if 0 else cost(NEW, [S(2), ('form', None)])
T.ok('  the same page stands after Help and after Set with Cancel', '', (b, c), b[1] and c[1] and not b[2] and not c[2])
# a box from the first round
def box(path):
    p = fresh(path); out = []; f = p.ns['f_KQBUSY']; p.ns['f_KQBUSY'] = lambda s: (out.append(s), f(s))[1]; g = p.ns['f_KQMANYRUN']
    def quiet():
        p.busy = 1; g(); p.busy = 0
    p.ns['f_KQMANYRUN'] = quiet; p.run([K(30), S(4), S(2), F(10, 10, 100), K(4), K(4)]); return [s for s in out if '1,000' not in s]
a, b = box(OLD), box(NEW)
T.ok('N = 10, k = 10, 100 rounds: the boxes', a, b, 'Playing 100 rounds ...' in b)
# New round in Menu
a, b = [run(f, [K(30), S(6), P(1), K(4)]) for f in (OLD, NEW)]
T.ok('Menu, New round, with a round open: the note', has(a, 'skipped'), has(b, 'skipped'), len(has(b, 'skipped')) == 1)
# the seed
sd = [K(30), S(6), P(5), F(5, 100, 1000, 42)]
def again(path):
    p = run(path, sd + [S(4), S(1), S(1), K(4), K(4)]); return [has(p, 'Largest seen:', i)[0] for i in frames(p) if has(p, 'Largest seen:', i)]
a, b = again(OLD), again(NEW)
T.ok('seed 42: Many, Again, Again', a, b, len(set(b)) == 3)
def game(path, many):
    p = run(path, sd + ([S(4), K(4)] if many else []) + [S(1), S(1), S(1), K(4)]); return [t.split(':')[1] for i in frames(p) for t in has(p, 'Captured', i)][-3:]
a, b = [(game(f, 0), game(f, 1)) for f in (OLD, NEW)]
T.ok('seed 42: the next three rounds, without and with the page of many rounds', a, b, a[0] != a[1] and b[0] == b[1])
def first(path): return run(path, sd + [K(4)]).G['KQS']
T.ok('  the first round of seed 42', first(OLD), first(NEW), first(OLD) == first(NEW))
a, b = shown(run(OLD, []), 0), shown(run(NEW, []), 0)
# round 133: ChatGPT's first activity stands where the line on the scores stood; the page now names no rule at all
T.ok('the opening page: it does not say that the rule is the one they used', [t for t in a if 'scores' in t], [t for t in b if 'rule' in t], not any('rule' in t for t in b) and 'tap the Guess button, and type your estimate' in ' '.join(b))
T.end()
