"""test_BayesTree.py -- round 105: beta ver03 beside beta ver04, one check or more for each fault that was fixed.  Run: python3 test_BayesTree.py  (Since round 107 the new file is beta ver05.)"""
import subprocess, re
from oldnew import *
sys.path.insert(0, os.path.join(ROOT, 'tools')); import msgbox_fit_v1 as MF
OLD = 'programs/BayesTree_beta_ver03.txt'; NEW = 'programs/BayesTree_beta_ver12.txt'
def both(ev): return S(OLD, ev).go(), S(NEW, ev).go()
E = K(30); X = K(4); CL = P('Close')
# the four-point standard (22 Dec 2026) gave the LRs, the odds line and the break-even more digits and added notes on rounding; its own
# test is verify/standard/tests/test_BayesTree.py.  same() compares everything else on a screen.
NEWD = re.compile(r"LR[+−] = |.*× LR\+|shown rounded|Shown rounded|if prior <|below |Below |The counts are|are worked out|Counts are|Youden|NND|rounding and|diagnostic OR|diagnostic odds ratio|PPV = \d+ / |1 − PPV = \d+ / |All of|table, wh|All are|expected \(")
# beta ver06 (round 123) writes "> 0.999" where the old one rounded to 1.000
# beta ver09 (round 135) says six names of the Diagnostics page in words; the numbers beside them are compared as before
WORDS135 = (('   (the mean of sens and spec)', ''), ('   (harmonic mean of PPV and sens)', ''), ('MCC (Matthews correlation coefficient)', 'MCC'), ('   (agreement beyond chance)', ''))
def plain(t):
    for a, b in WORDS135: t = t.replace(a, b)
    return t
same = lambda l: [plain(t).replace('PV > 0.999', 'PV = 1.000').replace('= > 0.999', '= 1.000').replace('> 0.999', '1.000') for t in l if not NEWD.match(t)]
tree = lambda z: [l for e, l in z.shots if e[0] in ('key', 'raw') and any(t.startswith('odds') or 'LR+' in t for t in l)]
last = lambda z: tree(z)[-1]
pick = lambda l, *k: [t for t in l if any(q in t for q in k)]
R = r'''
f <- function(TP, FN, FP, TN) { N <- TP+FN+FP+TN; p <- (TP+FN)/N; se <- TP/(TP+FN); sp <- TN/(FP+TN)
  q <- min(.999, max(1e-4, p)); s <- min(.999, max(.001, se)); c <- min(.999, max(.001, sp))
  cat(sprintf("%.6f %.6f %.6f %.6f\n", TP/(TP+FP), TN/(TN+FN), q*s/(q*s+(1-q)*(1-c)), (1-q)*c/((1-q)*c+q*(1-s)))) }
f(8,2,0,990); f(1,0,0,999); f(1,0,5,49994); f(90,10,45,855)
'''
r = [[float(z) for z in l.split()] for l in subprocess.run(['Rscript', '-e', R], capture_output=True, text=True, check=True).stdout.splitlines()]
print('R, for each set of counts: PPV and NPV of the counts, then of the tree with its limits'); [print('  ', z) for z in r]
print('\n1. and 2. Enter counts past a limit')
for c, w in zip([(8, 2, 0, 990), (1, 0, 0, 999), (1, 0, 5, 49994)], r):
    o, n = both([P('Enter counts'), F(*c), E, CL, X]); a, b = last(o), last(n)
    print('  %s  old: %s %s | new: %s %s' % (c, pick(a, 'PPV'), o.msgs, pick(b, 'PPV'), n.msgs))
    T.ok('old: PPV %.3f with no word; the counts give %.3f (R)' % (w[2], w[0]), o.err is None and not o.msgs and any('PPV = %.3f' % w[2] == t for t in a) and abs(w[0] - w[2]) > .05)
    T.ok('new: a box and a red line with the counts\' own PPV %.3f and NPV %.3f; the tree\'s number as before' % (w[0], w[1]), n.err is None and 'Your counts: PPV = %.3f, NPV = %.3f' % (w[0], w[1]) in b and 'Your counts: PPV = %.3f, NPV = %.3f.' % (w[0], w[1]) in n.msgs[0] and any('PPV = %.3f' % w[2] == t for t in b))
    T.ok('the box takes %d lines' % len(MF.box_lines(n.msgs[0])), len(MF.box_lines(n.msgs[0])) <= 5)
o, n = both([P('Enter counts'), F(90, 10, 45, 855), X]); T.ok('counts inside the limits: no box, no red line, the same screen', not n.msgs and same(last(o)) == same(last(n)) and not pick(last(n), 'Your counts'))
n = S(NEW, [P('Enter counts'), F(8, 2, 0, 990), K(50), X]).go(); T.ok('the red line goes when a value is changed (+)', n.err is None and pick(tree(n)[0], 'Your counts') and not pick(last(n), 'Your counts') and pick(last(n), 'Drag the red knob.'))
n = S(NEW, [P('Enter counts'), F(0, 5, 0, 95), X]).go(); print('  nobody positive:', n.err, n.msgs); T.ok('0 of 0 is "none"', 'PPV none, NPV = 0.950' in n.msgs[0])
print('\n3. A typed 1 or 0')
o, n = both([P('Enter values'), F(.1, 1, .95, 1000), X]); print('  old:', o.msgs, pick(last(o), '0.999')); print('  new:', n.msgs)
T.ok('old silent, new says so; the same tree', not o.msgs and len(n.msgs) == 1 and same(last(o)) == same(last(n)) and len(MF.box_lines(n.msgs[0])) <= 5)
o, n = both([P('Second test'), F(.9, 1), X]); T.ok('Second test: ' + str(n.msgs), not o.msgs and len(n.msgs) == 1 and same(last(o)) == same(last(n)) and len(MF.box_lines(n.msgs[0])) <= 5)
n = S(NEW, [P('Enter values'), F(.02, .8, .9, 500), X]).go(); T.ok('values inside: no box', not n.msgs and n.err is None)
print('\n4. Forensic labels, a prior above 0.1')
dplus = RAW(0, 110, 55); branch = RAW(0, 100, 80); root = RAW(0, 20, 112); lift = RAW(2)
for pr in (.7, .4, .05, .1):
    ev = [P('Forensic'), E, P('Enter values'), F(pr, None, None, None), root, E, branch, E, X]
    o, n = both(ev); f = lambda z: pick(last(z), '1 in ', 'prior ')[:1] + [t for e, l in z.shots if l and l[0].startswith(('N —', 'Branch: P(source)')) for t in l if '1 in' in t or 'proportion' in t]
    print('  prior %s, old: %s %s' % (pr, o.err, f(o))); print('  prior %s, new: %s %s' % (pr, n.err, f(n)))
    if pr > .1: T.ok('old "1 in %d", new the proportion' % round(1 / pr), '1 in %d' % round(1 / pr + 1e-9) == f(o)[0] and f(n)[0] == 'prior %.3f' % pr and not any('1 in' in t for t in f(n)) and len(f(n)) == 3)
    else: T.ok('unchanged at %s' % pr, f(o) == f(n) and '1 in' in f(n)[0])
o, n = both([P('Forensic'), E, P('Enter values'), F(.3, .9, .5, None), X]); print('  break-even, old:', pick(last(o), 'below'), 'new:', pick(last(n), 'below')); T.ok('the break-even line (1/(1 + 1.8) = 0.357)', pick(last(n), 'below') == ['below prior 0.357'])
print('\n5. Two tests, a tap on D+')
o, n = both([P('Second test'), F(.9, .95), dplus, E, X]); g = lambda z: [l for e, l in z.shots if l and l[0].startswith('D+ —')][0]
print('  old:', g(o)[2:5]); print('  new:', g(n)[2:5]); T.ok('old "Before any test is run"; new "After test 1"', 'Before any test is run.  The prior is the' in g(o) and any('After test 1, before test 2' in t for t in g(n)) and n.err is None)
o, n = both([CL, dplus, E, X]); T.ok('one test: the page as it was', g(o) == g(n) and o.err is None)
print('\n6. The branch line and the numbers on it')
def crossed(z, path):
    "texts of the lower branch numbers whose 7-pixel-high ink a branch line still crosses: a line drawn earlier and not painted over there"
    scr = next(s for s in z.scr if any(i[0] == 'T' and i[2] == 168 for i in s)); bad = []
    for k, t in enumerate(scr):
        if t[0] != 'T' or t[2] != 168: continue
        for j, l in enumerate(scr[:k]):
            if l[0] != 'L' or l[1] != 162: continue
            for q in range(int((ppl2.tw(t[1], 1)))):
                x = 168 + q; y = l[2] + (l[4] - l[2]) * (x - l[1]) / (l[3] - l[1])
                if t[3] + 1 <= y <= t[3] + 9 and not any(v[0] == 'R' and v[1] <= x <= v[3] and v[2] <= y <= v[4] for v in scr[j + 1:k]): bad.append(t[1]); break
    return bad
class V(S):
    scr = None
    def nextev(s): s.scr = (s.scr or []) + [list(s.cur['G0'])]; return super().nextev()
o, n = V(OLD, [CL, X]).go(), V(NEW, [CL, X]).go(); print('  old: line through', crossed(o, OLD), ' new:', crossed(n, NEW)); T.ok('no branch line runs through 1 - sens, 1 - spec or spec', crossed(o, OLD) and not crossed(n, NEW))
print('\n7. and 8. Plain words')
o, n = both([CL, RAW(0, 230, 150), E, E, P('Diagnostics'), E, X])
print('  new:', [t for t in n.find('seldom') + n.find('All of these') + n.find('table, whether')]); T.ok('both sentences', n.err is None and o.has('person, but many people.') and o.has('cell-proportion functions') and n.has('seldom wrong about one person, but it is used on') and n.has("All of these come from the tree's four counts, before") and not n.has('cell-proportion'))
print('\n9. The numbers of the tree are the same, old and new, over 60 settings')
import random; rnd = random.Random(1); bad = 0
for _ in range(60):
    ev = [P('Enter values'), F(rnd.choice([.0001, .001, .02, .1, .5, .9]), round(rnd.uniform(.01, .999), 3), round(rnd.uniform(.01, .999), 3), rnd.choice([100, 1000, 100000])), E, P('Diagnostics'), E, E, P('2×2'), E, X]
    o, n = both(ev); sh = [[(e, same(l)) for e, l in z.shots] for z in (o, n)]
    bad += o.err is not None or n.err is not None or sh[0] != sh[1]
T.ok('60 settings', bad == 0)
T.end()
