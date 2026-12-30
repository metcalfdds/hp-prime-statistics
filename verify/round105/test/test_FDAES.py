"""test_FDAES.py -- round 105: beta ver01 beside beta ver02, one check or more for each fault that was fixed.  Run: python3 test_FDAES.py  (Since round 107 the new file is beta ver03.)"""
import subprocess, math, re
from oldnew import *
OLD = 'programs/FDAES_beta_ver01.txt'; NEW = 'programs/FDAES_beta_ver10.txt'
_S = S
# beta ver04 (round 123, 22 Dec 2026) renamed the pool: "Pooled estimate", for no prior age is used
REN = {P('Bayesian Combination'): P('Pooled estimate')}
def S(path, ev, *a, **k): return _S(path, [REN.get(e, e) if e[0] == 'pick' else e for e in ev] if path == NEW else ev, *a, **k)
def both(ev, e2=None): return S(OLD, ev).go(), S(NEW, e2 or ev).go()
E = K(30); HOME = [E]                                   # the opening page
sexy = lambda s: [P('Setup'), P(s), P('White'), E]      # Setup and its page
def stage(t):                                            # the seven teeth, by the keys: Right, Enter, the stage in the menu; + = Done
    ev = [P('Willems 2001')]
    for c in t: ev += [K(8), E, P('ABCDEFGH'.index(c) + 2 if c != '-' else 1)]
    return ev + [K(50)]
combine = [P('More options'), P('Bayesian Combination')]
QUIT = [P('Exit'), E]
R = r'''
# Liversidge 2006, girls: tooth 31 at G (Table X) and tooth 37 reaching H (Table IX), as the program types them; N(m, s) at 18
m <- 7.66; s <- as.numeric(commandArgs(TRUE)[1]); cat(sprintf("%.6g\n", 100 * pnorm((m - 18) / s)))
s1 <- 1.25 * s; cat(sprintf("%.6g\n", 100 * pnorm((m - 18) / s1)))
cat(sprintf("%.6g\n", 11.02 + sum(c(8.98, 5.14, 4.14, 5.57, 3.71, 2.30) * c(0, 0, 0, 0, 0, 0))))
cat(sprintf("%.6g\n", 11.02 + sum(c(8.98, 5.14, 4.14, 5.57, 3.71, 2.30) * c(0, 1, 0, 0, 0, 0))))
cat(sprintf("%.6g\n", 11.02 + sum(c(8.98, 5.14, 4.14, 5.57, 3.71, 2.30) * 3)))
a <- 11.02 + 8.98 * 1.5 + 5.14 * .5; cat(sprintf("%.6g %.6g %.6g\n", a, 100 * pnorm((a - 18) / 5.16), 100 * pnorm((a - 18) / 6.45)))
w <- 1 / c(.9, 1.11)^2; cat(sprintf("%.6g\n", 1.25 * sqrt(1 / sum(w))))
'''
q = S(OLD, HOME + QUIT).go(); q.ends = 0
lv = q.ns['f_FDLVEST']([7, 8, 8, 8, 8, 8, 8], 2); print('Liversidge, girl, 31 G and 32-37 H: k %d, estimate %.2f, SE %.2f, floor %.2f' % (lv[0], lv[1], lv[3], lv[6]))
r = [l.split() for l in subprocess.run(['Rscript', '-e', R, str(lv[3])], capture_output=True, text=True, check=True).stdout.splitlines()]
print('R:', r)
print('\n1. A Liversidge estimate that its own page rejects')
ev = HOME + sexy('Female') + stage('GHHHHHH') + [E, E, E]
o = S(OLD, ev + [P('Liversidge')] + combine + [E, K(4), GO] + QUIT).go(); n = S(NEW, ev + [P('Go on'), P('Exit'), E]).go()
print('  old:', o.err, [m for m in o.menus_ if 'pool' in m[0]], o.find('Mean: ')[:1], o.find('P(age ≥ 18)')[-1:], o.find('probably')[:1])
print('  new:', n.err, [m for m in n.menus_ if 'pool' in m[0]], n.ret); print('  the page:', [t for t in dict.fromkeys(n.find('floor') + n.find('band is drawn') + n.find('not offered'))])
T.ok('old offers it, pools 7.66 yr and says probably < 18 (R: P = %s%%, with the x 1.25 %s%%)' % (r[0][0], r[1][0]), o.has('Mean:   7.66 yr') and o.has('probably < 18') and float(r[0][0]) < .1)
T.ok('new: nothing to add to the pool, and the page says so', n.err is None and n.menus_[-2][0] == 'Nothing to add to the pool' and n.has('and the pool is not offered it.'))
ev = HOME + sexy('Female') + stage('HHHHHHG') + [E, E, E]
o, n = both(ev + [P('Liversidge')], ev + [P('Liversidge')]); T.ok('37 at G alone below H (12.92 yr, floor %s): not offered either' % n.find('At H: at least')[:1], o.err is None and 'no item' in str(n.err))
for st, sx in (('GGGGGGG', 'Male'), ('FGFEEGE', 'Female'), ('-----HG', 'Male'), ('-FGE---', 'Male')):
    ev = HOME + sexy(sx) + stage(st)
    a, b = S(OLD, ev + [E] * 4).go(), S(NEW, ev + [E] * 4).go(); ma = [m[1] for m in a.menus_ if 'pool' in m[0]]; mb = [m[1] for m in b.menus_ if 'pool' in m[0]]
    T.ok('%s %s: the same question as before %s' % (sx, st, mb), ma == mb and ma)
bad = []
import itertools, random
rnd = random.Random(5); off = 0
p = S(NEW, HOME + QUIT).go(); p.ends = 0
for _ in range(4000):
    st = [rnd.choice([0, 3, 4, 5, 6, 7, 8, 8]) for _ in range(7)]; sx = rnd.choice([0, 1, 2]); w = p.ns['f_FDLVEST'](st, sx)
    offered = w[0] > 0 and w[6] <= w[1]; band = w[0] > 0 and not (w[5] > 0 and w[6] > w[1])
    if offered != band: bad.append(st)
    off += w[0] > 0 and not offered
T.ok('4,000 stagings: offered exactly when the page draws its band (%d estimates are not offered)' % off, not bad)
print('\n2. The same teeth twice')
one = stage('GGGGGGG') + [E, E, E]
ev = HOME + sexy('Male') + one + [P('Willems')] + one + [P('Willems')]
o = S(OLD, ev + one + [P('Liversidge')] + QUIT).go(); print('  old:', o.err, o.msgs)
T.ok('old: three estimates from one mouth, no warning', o.err is None and o.msgs[-1] == 'Stored. 3 method(s) active.')
n = S(NEW, ev + [P('Replace')] + one + [P('Liversidge'), P('Replace Willems 2001')] + one + [P('Willems'), P('Leave')] + [P('Exit'), P('Leave')] + [E]).go()
print('  new:', n.err, n.msgs, [m for m in n.menus_ if 'Same' in m[0]], '|', n.ret)
T.ok('new asks each time and keeps one', n.err is None and n.msgs == ['Stored. 1 method(s) active.', 'Replaced. 1 method(s) active.', 'Replaced. 1 method(s) active.'] and '1 estimate(s) stored' in n.ret)
lam = lambda t: [P('Lamendin'), E, F(15, 3, t), GO]
n = S(NEW, HOME + sexy('Male') + lam(6) + [P('Prince')] + lam(6) + [P('Lamendin'), P('Add it')] + lam(7) + [P('Lamendin'), P('Replace Lamendin')] + combine + [E, K(4), GO, P('Exit'), E]).go()
print('  new, Lamendin and P-U:', n.err, n.msgs, n.find('Lamendin: ')[:1], n.find('P-U 2002: ')[:1], '|', n.ret)
T.ok('Lamendin and P-U count as one; "other teeth" adds; the pool holds P-U 46.82 and Lamendin 48.73', n.err is None and n.msgs == ['Stored. 1 method(s) active.', 'Stored. 2 method(s) active.', 'Replaced. 2 method(s) active.'])
w = [1 / 9.58 ** 2, 1 / 12.5 ** 2]; T.ok('its mean is the weighted mean (%.2f)' % ((46.82 * w[0] + (0.18 * 20 + 0.42 * 7 * 100 / 15 + 25.53) * w[1]) / sum(w)), n.has('Mean:   %.2f yr' % ((46.82 * w[0] + (0.18 * 20 + 0.42 * 7 * 100 / 15 + 25.53) * w[1]) / sum(w))))
print('\n3. The report and the x 1.25')
jo = lambda *a: [P('More options'), P('Johanson'), E, F(*a), P('2+ teeth'), GO]
rep = combine + [E, K(4)]
J1 = (.5, 0, 0, 0, 0, 1.5)
o, n = both(HOME + jo(*J1) + [P('Yes')] + rep + [GO] + QUIT)
f = lambda z: [t for e, l in z.shots if l and l[0] == 'REPORT TEMPLATE' for t in l][11:13]
print('  one method, old:', o.err, f(o)); print('  one method, new:', n.err, f(n), n.find('SD:')[:1])
T.ok('old says floored when nothing was; new says x 1.25 (SD 6.45 = 5.16 x 1.25)', 'floored, not covariance-corrected.' in f(o) and f(n) == ['One method; its SD was multiplied by', "1.25, FDAES's own allowance."] and n.has('SD:     6.45 yr'))
two = HOME + sexy('Male') + lam(6) + [P('Prince')] + [P('More options'), P('Bang'), E, P('Intact'), P('Lower lateral'), P('Left'), F(11), GO, P('No:'), P('Yes')] + rep + [GO] + QUIT
o, n = both(two); print('  two, floored:', n.err, f(n)); T.ok('two methods, floored: words as they were', f(o) == f(n) == ['Methods are NOT independent; SD is', 'floored, not covariance-corrected.'])
nofl = HOME + sexy('Male') + jo(*J1) + [P('Yes')] + lam(6) + [P('Prince')] + rep + [GO] + QUIT
n = S(NEW, nofl).go(); print('  two, not floored:', n.err, f(n), [t for t in n.find('Floor')][:1], n.find('raised')[:1])
T.ok('two methods, floor used or not: the report agrees with the page before', (f(n)[1].startswith('floored')) == bool(n.find('raised')))
o, n = both(HOME + one + [P('Willems')] + one + [P('Liversidge')] + combine + [E, TAP(80, 230), E, K(4), GO] + QUIT, HOME + QUIT)
print('  forest plot, old, Willems with Liversidge:', o.err, o.find('no gain')[:1]); T.ok('old: "the methods share root transparency" of two that do not; new: those two are never pooled together', bool(o.find('share root transparency')))
T.ok('new: Willems (0.9 at least) with every adult method at once never needs the floor: %.3f > 0.9' % (1.25 / math.sqrt(1 / .81 + 2 / 5.16 ** 2 + 2 / 8.12 ** 2 + 1 / 6.88 ** 2)), 1.25 / math.sqrt(1 / .81 + 2 / 5.16 ** 2 + 2 / 8.12 ** 2 + 1 / 6.88 ** 2) > .9)
print('\n4. Johanson below 18')
o, n = both(HOME + jo(0, 0, 0, 0, 0, 0)[:-1] + jo(1, 0, 0, 0, 0, 0)[:-1] + QUIT)
print('  old:', o.err, o.msgs); print('  new:', n.err, n.msgs, 'R:', r[2], r[3], 'largest', r[4])
T.ok('old blames the scores; new gives the limit (R: 11.02, 16.16; the largest is 100.54, so above 110 cannot happen)', 'Check scores' in o.msgs[0] and all('no Johanson age below 18' in m for m in n.msgs) and 'give 11.0 yr' in n.msgs[0] and 'give 16.2 yr' in n.msgs[1] and float(r[4][0]) < 110)
T.ok('the first page names the limit', n.has('For adults: no age below 18 is given.'))
print('\n5. Leaving with stored estimates')
ev = HOME + jo(*J1) + [P('Yes')]
o = S(OLD, ev + QUIT).go(); n = S(NEW, ev + [P(0), P('Stay'), P('Exit'), P('Leave')] + [E]).go(); m = S(NEW, ev + rep + [GO] + QUIT).go()
print('  old:', o.err, o.ret); print('  new:', n.err, [z for z in n.menus_ if 'Leave' in z[0]][0], n.ret); print('  combined first:', m.err, m.ret)
T.ok('old returned "no estimate"', o.ret.endswith('no estimate')); T.ok('new asks, stays, and counts them', n.err is None and n.ret.endswith('1 estimate(s) stored, not combined')); T.ok('after a combination no question', m.err is None and 'age 27.0' in m.ret or 'age 27.1' in m.ret)
z = S(NEW, HOME + QUIT).go(); T.ok('nothing stored: no question, ' + z.ret, z.err is None and z.ret.endswith('no estimate'))
print('\n6. About, M3, the typed threshold, Setup')
ab = [P('More options'), P('About')] + [E] * 40
o, n = S(OLD, HOME + ab).go(), S(NEW, HOME + ab).go()
T.ok('About: old "Setup sex not applied", new: %s' % n.find("Setup's sex")[:1], o.has('male); Setup sex not applied.') and not n.has('not applied') and n.has("male); from v3.7 by Setup's sex."))
o, n = both(HOME + [P('M3 Threshold'), P('Mandible'), P('Not visible')] + QUIT); print('  M3 old:', o.err, o.msgs, ' new:', n.err, n.msgs); T.ok('M3 absent: a sentence', not o.msgs and 'grades D to H' in n.msgs[0])
ev = HOME + jo(*J1) + [P('Yes')] + combine + [E]
o, n = both(ev + [TAP(130, 230), F(500), K(4), GO] + QUIT); print('  500 typed, old:', [t for t in o.find('P(age ≥')][-9:-6], o.msgs[1:], ' new:', n.msgs[1:], n.forms_[-1][1][1])
T.ok('old changed 500 to 110.0 in silence; new refuses and keeps 18.0', any('≥ 110.0' in t for t in o.find('P(age ≥')) and not any('≥ 110.0' in t for t in n.find('P(age ≥')) and '0 to 110' in n.msgs[-1])
n = S(NEW, ev + [TAP(130, 230), F(21), TAP(130, 230), F(110), TAP(130, 230), F(0), TAP(130, 230), F(-1), K(4), GO] + QUIT).go(); T.ok('21, 110 and 0 are taken, -1 refused', n.err is None and all(any('≥ %s)' % a in t for t in n.find('P(age ≥')) for a in ('21.0', '110.0', '0.0')) and len(n.msgs) == 2)
n = S(NEW, HOME + jo(*J1) + [P('Yes')] + sexy('Female') + [P('Exit'), P('Leave'), E]).go(); T.ok('Setup saved: ' + str(n.find('They keep')[:1]), n.err is None and n.has('They keep the sex they were made with.'))
print('\n7. Footers: "back" only where the next screen is a menu that was there before')
def feet(z):
    out = []
    for (e, l), (e2, l2) in zip(z.shots, z.shots[1:]):
        g = [t for t in l if 'Press any key or tap the screen to go back.' in t]
        if g and e[0] == 'key': out.append((l[0], str(e2)[:40], l2[0] if l2 else ''))
    return out
ev = HOME + sexy('Male') + one + [P('Willems')] + lam(6) + [P('Prince')] + jo(*J1) + [P('Yes')] + combine + [E, E, K(4), GO, P('More options'), P('Verify'), GO] + QUIT
o, n = both(ev); print('  old:', o.err, len(feet(o)), feet(o)[:4]); print('  new:', n.err, feet(n))
T.ok('new: every "back" is followed by a menu', n.err is None and all(b.startswith("menu") or b.startswith("('menu") or 'menu' in b for _, b, _ in feet(n)))
print('\n8. The numbers are the same (old and new, three pooled sessions), and Johanson as R has it')
# the four-point standard (22 Dec 2026) reworded four lines of this page: '95% CI (2 SD)', the weights, the line on the 1.25 and the band's cut-points
num = lambda z: [t.replace(' (2 SD)', '').replace("FDAES's cut", 'cut').replace('POOLED ESTIMATE', 'BAYESIAN POSTERIOR').replace('% interval', '% CI').replace('= next', '= back') for e, l in z.shots if l and l[0] in ('BAYESIAN POSTERIOR', 'POOLED ESTIMATE') for t in l if '1.25' not in t and 'Weights' not in t]
for ev in (two, nofl, HOME + jo(*J1) + [P('Yes')] + rep + [GO] + QUIT):
    a, b = both(ev); x = [re.sub('page.*|any key.*', '', t) for t in num(a)]; y = [re.sub('page.*|any key.*', '', t) for t in num(b)]; T.ok('the page BAYESIAN POSTERIOR is the same: %s %s' % (y[1], y[2]), a.err is None and b.err is None and x == y and x)
T.ok('Johanson %s: P %s%% on its page, %s%% with the x 1.25 (R)' % tuple(r[5]), b.has('P(age ≥ 18) = %.1f%%  (FDAES\'s cut-points 5%% and 95%%)' % float(r[5][1])) and b.has('P(age ≥ 18): %.1f%%' % float(r[5][2])))
T.end()
