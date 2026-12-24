"""test_StudRange.py -- round 105: beta ver02 beside beta ver03, one check or more for each fault that was fixed.  Run: python3 test_StudRange.py
The runner has no MicroPython, so every number here is the PPL engine's.  Python's part of the file is checked to be unchanged.  (Since round 107 the new file is beta ver04, since round 126 beta ver05.)"""
import subprocess, math, re
from oldnew import *
OLD = 'programs/StudRange_beta_ver02.txt'; NEW = 'programs/StudRange_beta_ver08.txt'
E = K(30); X = K(4)
class Q(S):
    "keys are given to the screens; while the PPL engine builds the plot, GETKEY answers -1, or Esc after `esc` looks"
    esc = 0; looks = 0; built = 0
    def __init__(s, path, ev, esc=(), **k):
        super().__init__(path, ev, **k); s.escs = list(esc); a = [f for f in re.finditer(r'(?ms)^sr_Cache\([^)]*\)\s*?\nBEGIN.*?^END;', s.src)][0]
        s.rng_ = (s.src[:a.start()].count('\n') + 1, s.src[:a.end()].count('\n') + 1)
    def enter(s, n):
        super().enter(n)
        if n == 'sr_Cache': s.looks = 0; s.built += 1; s.esc = s.escs.pop(0) if s.escs else 0
    def getkey(s):
        if s.rng_[0] <= s.ln <= s.rng_[1]:
            s.looks += 1
            if s.esc and s.looks == s.esc: return 4
            return -1
        return super().getkey()
def both(ev): return Q(OLD, ev).go(), Q(NEW, ev).go()
R = r'''
p <- function(q, k, v) integrate(function(t) sapply(t, function(u) { s <- exp(u); d <- exp(log(2) + v/2*log(v/2) - lgamma(v/2) + v*u - v*s*s/2)
  d * k * integrate(function(z) dnorm(z) * pmax(0, pnorm(z + q*s) - pnorm(z))^(k-1), -8, 8, rel.tol=1e-10, subdivisions=500)$value }), -7, 2.5, rel.tol=1e-9, subdivisions=500)$value
g <- function(a, k, v, lo, hi) uniroot(function(q) p(q, k, v) - (1 - a), c(lo, hi), tol=1e-7)$root
cat(sprintf("%.6g\n", c(1 - p(60, 20, 3), 1 - p(100, 20, 3), g(.01, 100, 3, 20, 30), g(.05, 100, 1000, 5, 7), g(.05, 3, 12, 3, 5), g(.05, 4, 28, 3, 5), g(.01, 87, 3, 20, 30))))
'''
r = [float(z) for z in subprocess.run(['Rscript', '-e', R], capture_output=True, text=True, check=True).stdout.split()]
print('R, by double integration: P(Q >= 60; 20, 3) %g, P(Q >= 100; 20, 3) %g; q crit (100, 3, .01) %g, (100, 1000, .05) %g, (3, 12, .05) %g, (4, 28, .05) %g, (87, 3, .01) %g' % tuple(r))
plot = lambda *a: [P('Distribution plot'), F(*a)]
print('\n1. The plot with q obs 100')
o = Q(OLD, plot(20, 3, 100) + [X, P('Quit')]).go(); n = Q(NEW, plot(20, 3, 100) + [P('Quit')]).go(); m = Q(NEW, plot(20, 3, 60) + [X, P('Quit')]).go()
print('  old:', o.err, o.msgs, o.find('q obs = ')[:1]); print('  new:', n.err, n.msgs, '| 60:', m.err, m.find('q obs = ')[:1])
T.ok('old: "q obs = 60.000" for a typed 100, with the p of 60 (R: %.4f, and %.5f for 100)' % (r[0], r[1]), 'q obs = 60.000   p = 0.0004' in o.find('q obs = ')); T.ok('new: refused with a sentence', n.err is None and '0 to 60' in n.msgs[0] and n.built == 0); T.ok('60 is taken', m.has('q obs = 60.000   p = 0.0004'))
print('\n2. and 3. Critical value: the Harter line and the warning')
crit = lambda a, k, v: [P('Critical value'), F(a, k, v), E, P('Quit')]
for a, k, v, warn in ((.05, 3, 12, 0), (.13, 97, 777, 1), (.01, 100, 3, 1), (.01, 87, 3, 1), (.01, 40, 3, 1), (.05, 100, 1000, 1), (.002, 5, 10, 1)):
    o, n = both(crit(a, k, v)); lo, ln = [[l for e, l in z.shots if l and l[0] == 'Critical value q(α)'][0][2:-1] for z in (o, n)]
    print('  k %s df %s α %s  old: %s | new: %s' % (k, v, a, lo[1:], ln[1:]))
    T.ok('same number, %s' % ('warned, no Harter line' if warn else 'no warning, the method line'), n.err is None and n.find('q crit = ')[0] == o.find('q crit = ')[0] and n.has('PPL fallback') == bool(warn) and n.has('Harter') == (not warn) and not n.has('matches Harter') and o.has('(matches Harter 1959 tables)'))
v = float(Q(NEW, crit(.01, 100, 3)).go().find('q crit = ')[0].split('=')[1]); T.ok('the page\'s %.4f is %.2f %% above R\'s %.4f: inside "up to 1 %%"' % (v, 100 * (v / r[2] - 1), r[2]), 0 < v / r[2] - 1 < .01)
v = float(Q(NEW, crit(.01, 87, 3)).go().find('q crit = ')[0].split('=')[1]); T.ok('the largest found in the sweep, k 87: %.4f, R %.4f, %.2f %%' % (v, r[6], 100 * (v / r[6] - 1)), abs(v / r[6] - 1) < .01)
v = float(Q(NEW, crit(.05, 3, 12)).go().find('q crit = ')[0].split('=')[1]); T.ok('k 3, df 12: %.4f, R %.4f' % (v, r[4]), abs(v - r[4]) < 1e-4)
hs = lambda *a: [P('Tukey HSD'), F(*a)]
o, n = both(hs(.01, 100, 8, 1, 3) + [X, P('Quit')]); print('  HSD page:', n.find('PPL fallback'), n.find('may be off')); T.ok('the HSD page warns too, the same HSD', not o.has('PPL fallback') and n.has('q crit, HSD may be off by up to 1 %') and o.find('HSD = q')[0] == n.find('HSD = q')[0])
o, n = both(hs(.05, 4, 8, 1, 0) + [X, P('Quit')]); v = float(n.find('HSD = q')[0].split('= ')[-1]); T.ok('HSD, k 4, m 8, MSE 1: %.4f = R %.4f / sqrt(8) = %.4f' % (v, r[5], r[5] / 8 ** .5), abs(v - r[5] / 8 ** .5) < 1e-4 and n.ret == o.ret.replace('(engine: ', '('))
print('\n4. HSD with df = -5')
o, n = both(hs(.05, 4, 8, 1, -5) + ([X, P('Quit')])); n = Q(NEW, hs(.05, 4, 8, 1, -5) + hs(.05, 4, 8, 1, .5) + [P('Quit')]).go(); print('  old:', o.err, o.msgs, o.find('ν =')[:1]); print('  new:', n.err, n.msgs)
T.ok('old took it as auto (ν = 28); new refuses, -5 and 0.5', any('ν = 28' in t for t in o.find('ν =')) and n.err is None and len(n.msgs) == 2)
print('\n5. The yardstick with 8 groups')
ev = hs(.05, 8, 8, 1, 0) + [E, F(), P('Quit')]; o, n = both(ev); print('  old:', o.forms_[-1][0], ' new:', n.forms_[-1][0]); T.ok('the title says that six of the eight are asked for', o.forms_[-1][0] == 'Group means' and n.forms_[-1][0] == 'First 6 of 8 group means' and len(n.forms_[-1][2]) == 6)
n = Q(NEW, hs(.05, 6, 8, 1, 0) + [E, F(), P('Quit')]).go(); T.ok('six groups: "Group means"', n.forms_[-1][0] == 'Group means'); T.ok('100 groups: %d characters' % len('First 6 of 100 group means'), len('First 6 of 100 group means') <= 31)
print('\n6. Esc while the PPL engine builds the plot')
one = plot(3, 12, 3.5)
o = Q(OLD, one + [K(50), X, P('Quit')], esc=(0, 20)).go(); n = Q(NEW, one + [K(50), X, P('Quit')], esc=(0, 20)).go(); full = Q(NEW, one + [K(50), X, P('Quit')]).go()
hd = lambda z: [t for t in z.find('k = ') if 'ν' in t]
print('  old:', o.err, hd(o), ' looks at the keys while it builds:', o.looks); print('  new:', n.err, hd(n), n.ret); print('  new, not stopped:', full.err, hd(full))
T.ok('old never looks at a key; new stops and shows k = 3 again, the same screen as before', o.looks == 0 and n.err is None and [l for e, l in n.shots if e[0] == 'key'][0] == [l for e, l in n.shots if e[0] == 'key'][1] and hd(n)[-1].startswith('k = 3'))
NL = lambda sh: [[t for t in l if t not in ('.10', '.05', '.025', '.01', '.005')] for l in sh]     # the labels of the ladder of alphas keep clear of each other now
T.ok('not stopped: k = 4, and the old and new screens are the same', hd(full)[-1].startswith('k = 4') and NL([l for e, l in full.shots if e[0] == 'key']) == NL([l for e, l in o.shots if e[0] == 'key']) and full.ret == o.ret.replace('(engine: ', '('))
n = Q(NEW, one + [P('Quit')], esc=(5,)).go(); print('  stopped at the first build:', n.err, n.ret); T.ok('stopped at the first build: the menu, and nothing is claimed', n.err is None and n.ret == 'StudRange: q crit not computed, p not computed, HSD not computed')
n = Q(NEW, crit(.05, 3, 12)[:-1] + one + [P('Quit')], esc=(5,)).go(); T.ok('a q crit before it keeps its engine: ' + str(n.ret), n.err is None and n.ret.endswith('(PPL)'))
class C(Q):
    def getkey(s):
        g = super().getkey()
        if s.rng_[0] <= s.ln <= s.rng_[1]: s.gaps = getattr(s, 'gaps', []) + [s.nst - getattr(s, 'lastk', s.nst)]; s.lastk = s.nst
        return g
c = C(NEW, plot(20, 3, 0) + [X, P('Quit')]).go(); print('  k 20, df 3: the longest time between two looks is some %.1f s on a G1 (by the statement count)' % (max(c.gaps) * .00017)); T.ok('Esc is seen within 4 s', max(c.gaps) * .00017 < 4)
print('\n7. Home\'s K')
def kk(f):
    z = Q(f, one + [X, P('Quit')]); z.H['K'] = 7.5; s = z.src; return re.findall(r'MAKELIST\([^,]*,K,[^)]*\)', s)
print('  old:', kk(OLD), ' new:', kk(NEW)); T.ok('no MAKELIST counts with Home\'s K', len(kk(OLD)) == 4 and not kk(NEW))
src_ = lambda f: re.search(r'(?ms)^#PYTHON.*?^#END', open(src(f), encoding='utf-8').read()).group(0)
# round 126 rewrote the search for q crit and starts the random numbers from RANDOM; those lines are compared as they were
import subprocess as _s; V4 = _s.run(['git', '-C', ROOT, 'show', 'feeadc9:programs/StudRange_beta_ver04.txt'], capture_output=True, check=True).stdout.decode('utf-8').replace('\r\n', '\n')
v4 = re.search(r'(?ms)^#PYTHON.*?^#END', V4).group(0); df = lambda s, n: re.search(r'(?ms)^def %s\(.*?(?=^def |^# ----|^#END)' % n, s).group(0)
T.ok('round 126 changed qsolve, qcrit, simulate and (ver06) main, and no other routine of the MicroPython block', {n for n in re.findall(r'(?m)^def (\w+)', v4) if df(v4, n) != df(src_(NEW), n)} == {'qsolve', 'qcrit', 'simulate', 'main'})
T.ok('the MicroPython block is the same, but for the whole numbers, which are rounded and not cut', src_(OLD) == v4.replace(') + 0.5)', '))') and v4.count(') + 0.5)') == 4)
T.end()
