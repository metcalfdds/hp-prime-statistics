"""test_DNAMixLR.py -- round 105: beta ver04 beside beta ver05, one check or more for each fault that was fixed.  Run: python3 test_DNAMixLR.py  (Since round 107 the new file is beta ver06.)"""
import subprocess, math
from oldnew import *
OLD = 'programs/DNAMixLR_beta_ver04.txt'; NEW = 'programs/DNAMixLR_beta_ver09.txt'
def both(ev): return S(OLD, ev).go(), S(NEW, ev).go()
# an independent calculation, in R: every ordered draw of the unknown alleles, one after another (NRC II 4.2)
R = r'''
pr <- function(p, th, kn, ty, x) { m <- length(p); if (any(kn == 0)) return(0); if (x == 0) return(as.numeric(all(1:m %in% kn)))
  g <- as.matrix(expand.grid(rep(list(1:m), 2 * x))); s <- 0
  for (i in 1:nrow(g)) { if (!all(1:m %in% c(kn, g[i, ]))) next; seen <- ty; q <- 1
    for (a in g[i, ]) { n <- length(seen); q <- q * (sum(seen == a) * th + (1 - th) * p[a]) / (1 + (n - 1) * th); seen <- c(seen, a) }
    s <- s + q }
  s }
o <- function(...) cat(sprintf("%.10g", c(...)), "\n")
p1 <- c(.1,.2,.15,.05); p2 <- c(.3,.25,.1); p3 <- c(.2,.3)
for (th in c(0, .01)) o(1 / pr(p1, th, 1:2, 1:4, 1), 1 / pr(p2, th, c(1,1), c(1,1,2,3), 1), 1 / pr(p3, th, 1:2, c(1,2,1,2), 1))
a <- pr(c(.6,.3), .01, c(1,1), c(1,1), 1); b <- pr(c(.6,.3), .01, integer(0), c(1,1), 2); o(a, b, a / b, (a/b) / (a/b + 1e5), (a/b) / (a/b + 1))
'''
r = [[float(z) for z in l.split()] for l in subprocess.run(['Rscript', '-e', R], capture_output=True, text=True, check=True).stdout.splitlines()]
print('R, worked example: theta 0 ', r[0], 'product', math.prod(r[0])); print('R, worked example: theta 0.01', r[1], 'product', math.prod(r[1]))
print('R, p 0.6/0.3, suspect 12/12: P(E|Hp), P(E|Hd), LR, P(Hp|E) at 1:100,000 and at 1:1', r[2])
locus = lambda *n: [P('Enter a locus'), F(len(n)), F(*n)]
print('\n1. An allele named twice')
ev = locus(10, 10, 10, 10)
o, n = S(OLD, ev + [F(.1, .1, .1, .1), F(1, 2, 3, 4), K(4), P('Quit')]).go(), S(NEW, ev + [P('Quit')]).go()
print('  old:', o.err, '|', o.find('LR = ')[0], '|', o.ret); print('  new:', n.err, '|', n.msgs, '|', n.ret)
T.ok('old took 10, 10, 10, 10 as four alleles (LR = 45.080)', o.has('LR = 45.080'))
T.ok('new refuses with a sentence and stores nothing', n.err is None and 'Allele 10 is in the list twice' in n.msgs[0] and n.ret == 'DNAMixLR: no loci')
q = S(NEW, locus(12, 14.3, 13, 14.3) + [P('Quit')]).go(); T.ok('a microvariant twice: ' + str(q.msgs), 'Allele 14.3 is in the list twice' in q.msgs[0])
q = S(NEW, locus(12, 13, 14, 15) + [F(.1, .2, .15, .05), F(1, 2, 3, 4), K(4), P('Quit')]).go(); T.ok('four different names go through: ' + str(q.ret), q.err is None and '56.7' in q.ret)
print('\n2. The theta plot says that it is working')
ev = [P('Load the worked'), P('Plot: LR against'), K(8), K(30), K(4), P('Quit')]
class W(S):
    "keeps what is on the screen (G0) while dmCurves and dmEdge run"
    during = None
    def enter(s, n):
        super().enter(n)
        if n in ('dmCurves', 'dmEdge'): s.during = (s.during or []) + [(n, [t for t in s.seen_() if 'Working' in t])]
o, n = W(OLD, ev).go(), W(NEW, ev).go()
print('  old:', o.during); print('  new:', n.during)
T.ok('old: nothing on the screen while it works', all(not t for _, t in o.during))
T.ok('new: a line on the screen each time', n.err is None and all(t for _, t in n.during) and len(n.during) == 3)
T.ok('the message is gone from the plot itself', not any('Working' in t for e, l in n.shots if e[0] == 'key' for t in l))
T.ok('old: on a freshly started calculator the plot never came, for G1 had no size (Virtual Calculator, 22 Dec 2026); now it comes', 'DIMGROB_P' in str(o.err) and any('log10 LR against' in t for e, l in n.shots for t in l))
print('\n3. The main menu')
ev = [P('Load the worked'), P('Results'), K(12), K(30), K(4), P('Hypotheses'), P(2), P('Quit')]
o, n = both(ev)
print('  old:', [m[0] for m in o.menus_], '|', o.menus_[0][1][0]); print('  new:', [m[0] for m in n.menus_], '|', n.menus_[0][1][0])
T.ok('old: a title and an item over 31 characters', any(len(m[0]) > 31 for m in o.menus_) and len(o.menus_[0][1][0]) == 49)
big = []
# beta ver07 (round 123) keeps the reason of each locus: 1, an allele outside the mixture is "EXCLUDED"; 2, too few contributors is "LR = 0"

for lc, nl, ex, dr, lr in [(e, a, b, c, d) for e in (1, 2) for a in (1, 9, 12) for b in (0, 1, a) for c in (0, 1, a - 1) for d in (999999.9, 9.99e12, 1.23e-100, 1)]:
    q = S(NEW, [P('Quit')]); q.G.update(DMNL=nl); 
    sv = q.ns['f_DMINIT']
    def init(q=q, sv=sv, v=(nl, ex, dr, lr), lc=lc): sv(); q.G['DMNL'], q.G['DMEXCL'], q.G['DMNDROP'], q.G['DMCOMB'] = v; q.G['DMWHY'] = [lc] * v[0]; return 0
    q.ns['f_DMINIT'] = init; q.go(); big += [q.menus_[0][0]] if q.menus_ else ['ERR ' * 9 + str(q.err)]
print('  longest titles:', sorted(set(big), key=len)[-3:])
T.ok('new: every title 31 characters or less, over 1 to 12 loci, dropped or not, excluded or not', max(map(len, big)) <= 31)
T.ok('new: every item 31 characters or less', all(len(i) <= 31 for m in n.menus_ for i in m[1]))
T.ok('new: a dropped locus and an exclusion are in the title', 'EXCLUDED at locus 1 (1 locus)' in big and 'LR = 0 at locus 1 (1 locus)' in big and any('of 12 loci)' in t for t in big))
print('\n4. Help page 2: theta')
o, n = both([P('Help'), K(8), K(4), P('Quit')])
print('  old:', o.find('p_a)/(1')); print('  new:', n.find('p_a)/(1'))
T.ok('old has "th", new has the sign', 'th + (1-th) p_a)/(1 + (n-1) th)' in o.find('p_a)/(1') and 'θ + (1-θ) p_a)/(1 + (n-1) θ)' in n.find('p_a)/(1'))
print('\n5. The fallacy page with an LR below 1')
ev = [P('Hypotheses'), P(2), P('Enter a locus'), F(2), F(12, 13), F(.6, .3), F(1, 1), K(4), P("Prosecutor's"), K(2), K(4), P('Quit')]
o, n = both(ev); lr = r[2][2]
print('  old:', o.err, o.find('Fallacy')[:1]); print('  new:', n.err, n.find('Fallacy')[:1], '| R: LR %.4f, 1/LR %.4f, P(Hp|E) %.4g' % (lr, 1 / lr, r[2][3]))
T.ok('old printed a probability above 1', 'P(Hd|E) = 1/LR = 1.165' in o.find('Fallacy')[0])
T.ok('new prints LR and the true P(Hp|E), as R has them', n.find('Fallacy')[0] == 'Fallacy: P(Hp|E) = LR = %.3f; truly %s' % (lr, '%.2fE%d' % (r[2][3] / 10 ** math.floor(math.log10(r[2][3])), math.floor(math.log10(r[2][3])))))
o, n = both([P('Load the worked'), P("Prosecutor's"), K(4), P('Quit')]); T.ok('LR above 1: the line is as it was: ' + n.find('Fallacy')[0], o.find('Fallacy') == n.find('Fallacy'))
print('\n6. The numbers of the worked example are R\'s, and the old version\'s')
for th, row in ((0, r[0]), (.01, r[1])):
    v = []
    for f in (OLD, NEW):
        q = S(f, [P('Quit')]).go(); q.ends = 0; q.ns['f_DMEXAMPLE'](); q.G['DMTH'] = th; q.ns['f_DMRECALC'](); v.append(q.G['DMLR'] + [q.G['DMCOMB']])
    T.ok('theta %g: %s' % (th, ['%.4f' % z for z in v[1]]), v[0] == v[1] and all(abs(a / b - 1) < 1e-8 for a, b in zip(v[1], row + [math.prod(row)])))
T.end()
