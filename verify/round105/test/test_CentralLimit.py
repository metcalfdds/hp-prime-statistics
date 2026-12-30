"""test_CentralLimit.py: beta ver05 (from git) beside beta ver06, one check for each fault mended in round 105.  (Since round 107 the new file is beta ver07.)"""
from kit_games import *
import kit_games, statistics
NEW = ROOT + 'programs/CentralLimit_beta_ver13.txt'; OLD = old('programs/CentralLimit_beta_ver05.txt')
def run(f, ev, **k): return kit_games.run(f, ev, quiet=('cltSample',), **k)
U = [K(30), P(1), F(0, 10, 200)]            # the opening page, a uniform population of 200
sec = lambda p, i: round(p.screens[i][2] * .00017, 1)
def key(path, k, first):
    p = run(path, U + first + [K(k), K(4)]); fr = [i for i in frames(p)]; q = [s for s in p.screens if s[0].startswith('MSGBOX')]
    return sec(p, fr[-1]), p.G['CLTK'], p.G['CLTMADE'], p.msgs, p.err
# 0. n already at an end
for nm, k, first in (('-', 45, []), ('Left', 7, []), ('+', 50, [S(6), P(2), P(10)]), ('Right', 8, [S(6), P(2), P(10)])):
    a, b = key(OLD, k, first), key(NEW, k, first)
    T.ok('the %s key at n = %d: seconds of work, sqrt n, samples, box' % (nm, 1 if not first else 100), a, b, len(b[3]) == 1 and b[0] < 3 and a[0] > 20 and not b[4])
a, b = [run(f, U + [S(3), K(4)]) for f in (OLD, NEW)]
T.ok('  the n- button at n = 1: samples drawn, box', (a.G['CLTMADE'], a.msgs), (b.G['CLTMADE'], b.msgs), b.G['CLTMADE'] == 0 and 'smallest' in b.msgs[0])
a, b = [run(f, U + [K(50), K(50), K(4)], seed=5) for f in (OLD, NEW)]
T.ok('  + twice from n = 1: n = 16, and the same mean and SD of the means', (a.G['CLTK'], a.G['CLTMM'], a.G['CLTMS']), (b.G['CLTK'], b.G['CLTMM'], b.G['CLTMS']), a.G['CLTD2'] == b.G['CLTD2'] and b.G['CLTK'] == 4 and abs(b.G['CLTMS'] - statistics.stdev(b.G['CLTD2'])) < 1e-9 and abs(b.G['CLTMM'] - statistics.mean(b.G['CLTD2'])) < 1e-9)
# 1. Esc stops a run
def stop(path):
    p = Prog(path, seed=2); p.prints = []; p.q = []; p.cnt = 0
    f = p.ns['f_CLTDASH']
    def dash(v):
        r = f(v)
        if v and p.G['CLTMADE'] == 20: p.live = [t[1] for t in visible(p.cur['G0']) if 'Esc' in t[1] or 'drawing' in t[1]]
        return r
    p.ns['f_CLTDASH'] = dash; p.esc = 0; g = p.getkey
    def gk():
        if p.esc == 0 and p.G['CLTMADE'] == 25: p.esc = 2; return 4      # the key is looked at after every sample, drawn or not
        return -1 if p.G['CLTMADE'] < p.G['CLTREPS'] and p.esc == 0 and p.G['CLTMADE'] > 0 else g()
    p.getkey = gk; p.run(U + [S(6), P(1), K(4)], 'CENTRALLIMIT'); return p
a, b = stop(OLD), stop(NEW); i = frames(b)[-1]
T.ok('Esc after sample 25 of 200: samples kept, the panel, the live lines, the list', (a.G['CLTMADE'], has(a, 'samples') or has(a, "'means'"), a.live), (b.G['CLTMADE'], has(b, 'samples'), b.live, len(b.G['CLTD2'])), b.G['CLTMADE'] == 25 == len(b.G['CLTD2']) and has(b, '25 of 200 samples (stopped)') != [] and any('Press Esc to stop' in t for t in b.live) and not b.err and a.G['CLTMADE'] == 200)
T.ok('  the mean and SD of the 25 are those of the list; the program ends as usual', '', (b.G['CLTMM'], b.G['CLTMS'], b.ret), abs(b.G['CLTMM'] - statistics.mean(b.G['CLTD2'])) < 1e-9 and abs(b.G['CLTMS'] - statistics.stdev(b.G['CLTD2'])) < 1e-9)
# 2. a page before a long D1 is read
def d1(path):
    p = Prog(path, seed=1); p.prints = []; r = []; f = p.ns['f_CLTDATAMSG']
    p.ns['f_CLTDATAMSG'] = lambda: (r.append([t[1] for t in visible(p.cur['G0'])][:1]), f())[1]
    p.H['D1'] = [((i * 7919) % 997) / 10 for i in range(1000)]; p.run([K(30), P(6), K(4)], 'CENTRALLIMIT'); return r[0], p.G['CLTNPOP'], p.G['CLTMU'], p.err
a, b = d1(OLD), d1(NEW)
T.ok('D1 with 1,000 numbers: the first line on the screen while it is read; N and the mean', a, b, 'Building' in b[0][0] and a[1:] == b[1:])
# 3. the square-root law with no population
a, b = [run(f, [K(30), P(0), S(6), P(8), K(4), K(4)]) for f in (OLD, NEW)]
i = [j for j in frames(a) if has(a, 'square-root', j)]
T.ok('Menu, Square-root law with no population', shown(a, i[0])[:2], b.msgs, b.msgs != [] and 'Choose a population first' in b.msgs[0] and not [j for j in frames(b) if has(b, 'The square-root law', j)])
b = run(NEW, U + [S(2), S(2), S(6), P(8), K(4), K(4)]); T.ok('  with a population it is drawn', '', [shown(b, j)[:2] for j in frames(b) if has(b, 'square-root', j)], any(has(b, 'The square-root law', j) for j in frames(b)))
# 4. one mean
def one(path, pre):
    p = run(path, U + pre + [S(2), S(6), P(7), K(4), K(4)]); return [t for j in frames(p) for t in shown(p, j) if re.match(r"1 .*(mean)", t)]
a, b = one(OLD, []), one(NEW, [])
T.ok('one mean, n = 1', a, b, "1 'mean' of 1 member" in b and any(t.startswith('1 mean, n = 1') for t in b))
def four(path):
    p = Prog(path, seed=1); p.prints = []; p.ns['f_CLTSAMPLE'] = lambda: 1; p.run(U + [S(6), P(2), P(2), S(2), K(4)], 'CENTRALLIMIT'); return has(p, 'sample mean')
T.ok('  one mean, n = 4', four(OLD), four(NEW), four(NEW) == ['1 sample mean'])
# 5. a finger still down when the menu closes
def finger(path):
    p = Prog(path, seed=1); p.prints = []; p.busy = 0; st = {'n': 0}
    f = p.d_choose
    def ch(t, *it):
        r = f(t, *it)
        if t == 'Central Limit': st['n'] = 3
        return r
    p.d_choose = ch; m = p.mouse
    def ms():
        if st['n'] > 0: st['n'] -= 1; return [[150, 50, 150, 50, 0], []]
        return m()
    p.mouse = ms; w = p.ns['f_CLTSAMPLE']; c = []; p.ns['f_CLTSAMPLE'] = lambda: c.append(1) or 1
    p.run(U + [S(6), P(5), K(4)], 'CENTRALLIMIT'); return len(c)
a, b = finger(OLD), finger(NEW)
T.ok('a finger on the top panel for three readings after the menu closes: runs started', a, b, a == 1 and b == 0)
T.end()
