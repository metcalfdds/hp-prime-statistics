#!/usr/bin/env python3
"""test_BayesTree.py -- the four-point standard, BayesTree: every form, key, drag, tap and menu item at its unusual entries.
The right answers come from exact fractions (Bayes' theorem written with p, sens and spec as typed), held against numbers worked out in R
(1 + 1, dbinom-free: p*se/(p*se + (1-p)*(1-sp)) and so on), which are written below. Run from any folder; no R and no network needed."""
import os, sys, re, random
from fractions import Fraction as Q
from decimal import Decimal, ROUND_HALF_UP
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'round105', 'test')); sys.path.insert(0, os.path.join(H, '..', '..', '..', 'tools'))
from oldnew import *
import msgbox_fit_v1 as MF
FILE = 'programs/BayesTree_beta_ver13.txt'; E, X, CL = K(30), K(4), P('Close'); tried = [0]
def ok(what, c, n=1): tried[0] += n; T.ok(what, c)
def run(ev): return S(FILE, ev).go()
def trees(z): return [l for e, l in z.shots if e[0] in ('key', 'raw') and any('× LR+' in t for t in l)]
def tree(z): return trees(z)[-1]
def one(l, head): return next((t for t in l if t.startswith(head)), None)
def rnd(v, d): return str(Decimal(str(float(v))).quantize(Decimal(1).scaleb(-d), ROUND_HALF_UP))
def f3(v, d=3): return '< ' + rnd(10.0 ** -d, d) if 0 < v < Q(1, 10 ** d) else '> ' + rnd(1 - 10.0 ** -d, d) if v < 1 and float(rnd(v, d)) >= 1 else rnd(v, d)
def rel(a, v): s = f3(v); return a + (' ' if s[0] in '<>' else ' = ') + s
def bayes(p, se, sp):
    p, se, sp = (Q(str(z)) if not isinstance(z, Q) else z for z in (p, se, sp))
    return p * se / (p * se + (1 - p) * (1 - sp)), (1 - p) * sp / ((1 - p) * sp + p * (1 - se)), se / (1 - sp), (1 - se) / sp
def clip(p, se, sp, lo='0.01'):
    c = lambda v, a: min(Q('0.999'), max(Q(a), v if isinstance(v, Q) else Q(str(v)))); return c(p, '0.0001'), c(se, lo), c(sp, lo)
def num(t): return float(re.search(r'-?\d[\d,]*\.?\d*(?=[^\d]*$)', t).group().replace(',', ''))
# R: p, sens, spec: PPV, NPV, LR+, LR-
RN = {(.1, .9, .95): (.6666666667, .9884393064, 18, .1052631579), (.01, .95, .95): (.1610169492, .9994686504, 19, .0526315789), (.0001, .9, .95): (.0017969452, .9999894727, 18, .1052631579),
      (.999, .9, .95): (.9999443919, .0094199306, 18, .1052631579), (.1, .999, .999): (.9910714286, .9998887900, 999, .0010010010), (.1, .01, .01): (.0011210762, .0833333333, .0101010101, 99),
      (.0125, .9876, .9543): (.2147937102, .9998355483, 21.6105032823, .0129938175), (.358, .9, .5): (.5009328358, .8996636771, 1.8, .2)}
ok('the fractions used here agree with R at 8 settings', all(abs(float(a) / b - 1) < 1e-7 for k, v in RN.items() for a, b in zip(bayes(*k), v)), 8)
def show(l, p, se, sp, N, two=None):
    "every number of the tree against the fractions; '' or what is wrong"
    pp, nn, lp, lm = bayes(p, se, sp); bad = []; root = p
    if two: root = bayes(p, *two)[0]; pp, nn = bayes(root, se, sp)[:2]; N = N * (p * two[0] + (1 - p) * (1 - two[1]))
    for w in (rel('PPV', pp), rel('NPV', nn)): bad += [w] if l.count(w) != 2 else []
    for h, v in (('LR+ = ', lp), ('LR− = ', lm)):
        if abs(num(one(l, h)) / float(v) - 1) > 6e-4: bad.append(one(l, h))
    d = N * root; c = {'D+ ': d, 'D− ': N - d}; L = [t for t in l if re.match(r'T[+−] [\d,]+$', t)][-4:]
    for h, v in c.items():
        if abs(num(one(l, h)) - float(v)) > 1.001: bad.append(one(l, h))
    lv = [num(t) for t in L]; want = [d * se, d * (1 - se), (N - d) * (1 - sp), (N - d) * sp]
    if any(abs(a - float(b)) > 1.001 for a, b in zip(lv, want)): bad.append(str(L))
    if lv[0] + lv[1] != num(one(l, 'D+ ')) or lv[2] + lv[3] != num(one(l, 'D− ')): bad.append('the leaves do not add up')
    exact = all(z.denominator == 1 for z in want + [1000 * root, 1000 * se, 1000 * sp])
    if ('shown rounded' in l) == exact: bad.append('shown rounded: %s' % (not exact))
    if exact and lv[0] + lv[2] and rnd(lv[0] / (lv[0] + lv[2]), 3) != rnd(pp, 3): bad.append('ratio')
    o = one(l, 'odds') or next(t for t in l if '× LR+' in t); a, b = [float(z.replace(',', '')) for z in re.findall(r'[\d,]+\.?\d*', o)]
    if abs(a * num(one(l, 'LR+ = ')) - b) > max(1.6e-3 * b, 1.1e-7): bad.append(o)
    be = 1 / (1 + lp * (two[0] / (1 - two[1]) if two else 1)); s = one(l, 'if prior < '); sh = float(re.search(r'< ([\d.]+)', s).group(1)) / 100
    if abs(sh / float(be) - 1) > .06 or (p * 1000).denominator == 1 and p < Q(str(round(sh, 9))) and pp > Q(1, 2): bad.append(s)
    return bad
print('1. Enter values: the ends, one step past them, 0, 1, decimals, a list, Cancel')
VA = [(p, .9, .95, 1000) for p in (0, .0001, .0002, .001, .0125, .5, .998, .999, 1)] + [(.1, s, .95, 1000) for s in (0, .009, .01, .011, .999, .9995, 1)] + [(.1, .9, s, 1000) for s in (0, .009, .01, .011, .5, .999, .9995, 1)] \
    + [(.1, .9, .95, n) for n in (10, 11, 99999, 100000)] + [(.358, .9, .5, 1000), (.357, .9, .5, 1000), (.01, .95, .95, 1000), (.0125, .9876, .9543, 777), (.5, .5, .5, 1000), (0, 0, 0, 10), (1, 1, 1, 100000)]
for v in VA:
    z = run([P('Enter values'), F(*v), X]); c = clip(*v[:3]); cut = any(a != Q(str(b)) for a, b in zip(c, v)); w = show(tree(z), *c, v[3]) if z.err is None else [z.err]
    m = len(z.msgs) == cut and all('from 0.0001 to 0.999' in q and 'from 0.01 to 0.999' in q for q in z.msgs)
    ok('prior %s, sens %s, spec %s, N %s: %s%s' % (*v, rel('PPV', bayes(*c)[0]), ', and a box names the limits' if cut else ''), not w and m); print('' if not w else '      %s' % w, end='')
first = tree(run([CL, X]))
for v, w in [((-.1, .9, .95, 1000), 'from 0 to 1'), ((1.0001, .9, .95, 1000), 'from 0 to 1'), ((.1, -.0001, .95, 1000), 'from 0 to 1'), ((.1, 90, .95, 1000), 'from 0 to 1'), ((.1, .9, 1.01, 1000), 'from 0 to 1'), ((.1, .9, -1, 1000), 'from 0 to 1'),
             ((1e60, .9, .95, 1000), 'from 0 to 1'), ((.1, .9, .95, 9), '10 to 100,000'), ((.1, .9, .95, 100001), '10 to 100,000'), ((.1, .9, .95, 0), '10 to 100,000'), ((.1, .9, .95, -5), '10 to 100,000'), ((.1, .9, .95, 1000.7), 'whole number'), ((.1, .9, .95, 1e99), '10 to 100,000')]:
    z = run([P('Enter values'), F(*v), X]); ok('%s is refused: %s' % (v, z.msgs), z.err is None and len(z.msgs) == 1 and w in z.msgs[0] and 'Nothing changed' in z.msgs[0] and tree(z) == first and len(MF.box_lines(z.msgs[0])) <= 5)
z = run([P('Enter values'), F(.2, .8, .7, 500), E, P('Enter values'), F(), E, P('Enter counts'), F(), E, P('Second test'), F(), E, P(0), X]); r = trees(z)
ok('Cancel at every form and at the menu: the tree stays as it was', z.err is None and len(r) == 5 and all(l == r[0] for l in r) and not z.msgs, 4)
src_ = open(src(FILE), encoding='utf-8').read(); forms = re.findall(r'INPUT\(\{(.*?)\}\s*,\s*"', src_, re.S)
ok('a list typed into a field: every field of the %d forms takes a real number only ({name,[0]})' % len(forms), len(forms) == 3 and all(f.count('[0]') == f.count('{') for f in forms), 10)
print('2. Enter counts: a cell, a row, a column of 0; all equal; a total of 1; very large; decimals')
CO = [(8, 2, 0, 990), (8, 0, 3, 90), (0, 8, 3, 90), (8, 2, 5, 0), (0, 5, 0, 95), (5, 0, 95, 0), (1, 0, 0, 1), (0, 1, 1, 0), (1, 1, 1, 1), (25000, 25000, 25000, 25000), (2, 1, 5, 95), (90, 10, 45, 855), (1, 0, 0, 999), (1, 0, 5, 49994), (1, 1, 1, 99997), (99997, 1, 1, 1), (50000, 0, 0, 50000), (3, 7, 2, 11)]
for c in CO:
    tp, fn, fp, tn = c; N = sum(c); raw = (Q(tp + fn, N), Q(tp, tp + fn), Q(tn, fp + tn)); cl = clip(*raw, lo='0.001'); cut = cl != raw; z = run([P('Enter counts'), F(*c), X]); l = tree(z); w = [z.err] if z.err else show(l, *cl, N)
    own = 'Your counts: PPV%s, NPV%s' % tuple(' none' if b == 0 else rel('', Q(a, b)) for a, b in ((tp, tp + fp), (tn, tn + fn)))
    ok('counts %s: %s%s' % (c, own if cut else rel('PPV', bayes(*raw)[0]), ' (box and red line)' if cut else ''), not w and (own in l) == cut and len(z.msgs) == cut and all(own in m and len(MF.box_lines(m)) <= 5 for m in z.msgs)); print('' if not w else '      %s' % w, end='')
for c, w in [((0, 0, 5, 5), 'at least 1'), ((5, 5, 0, 0), 'at least 1'), ((0, 0, 0, 0), 'at least 1'), ((1, 0, 0, 0), 'at least 1'), ((0, 0, 0, 1), 'at least 1'), ((-1, 2, 3, 4), '0 or more'), ((8.7, 2, 3, 90), 'whole number'), ((8, 2, 3, 90.5), 'whole number'), ((100000, 1, 1, 1), '100,000'), ((1e60, 1, 1, 1), '100,000'), ((100001, 0, 0, 0), '100,000')]:
    z = run([P('Enter counts'), F(*c), X]); ok('counts %s are refused: %s' % (c, z.msgs), z.err is None and len(z.msgs) == 1 and w in z.msgs[0] and 'Nothing changed' in z.msgs[0] and tree(z) == first and len(MF.box_lines(z.msgs[0])) <= 5)
print('3. Second test, Reset')
for a in ((.8, .9), (0, .9), (1, .9), (.8, 0), (.8, 1), (.01, .01), (.999, .999), (.5, .5), (.0099, .9995)):
    z = run([P('Second test'), F(*a), X]); s2 = clip(.1, *a); w = [z.err] if z.err else show(tree(z), s2[0], s2[1], s2[2], 1000, two=(Q('0.9'), Q('0.95'))); cut = any(p != Q(str(q)) for p, q in zip(s2[1:], a))
    ok('test 2 with sens %s, spec %s: %s' % (*a, one(tree(z), 'PPV')), not w and len(z.msgs) == cut); print('' if not w else '      %s' % w, end='')
ok('R: 0.1, 0.9/0.95 then 0.8/0.9 gives PPV 0.9411765, NPV 0.6923077, break-even 0.006896552', all(t in tree(run([P('Second test'), F(.8, .9), X])) for t in ('PPV = 0.941', 'NPV = 0.692', 'if prior < 0.69 %')))
for a in ((-.1, .9), (1.1, .9), (.8, 70), (.8, -1)):
    z = run([P('Second test'), F(*a), X]); ok('test 2 %s refused: %s' % (a, z.msgs), z.err is None and 'from 0 to 1' in z.msgs[0] and tree(z) == first)
z = run([P('Second test'), F(.8, .9), E, P('Second test'), F(.7, .6), E, P('Reset'), X]); r = trees(z); ok('a second "Second test" replaces test 2; Reset gives the first tree back, with no old line', not z.err and not show(r[1], Q('0.1'), Q('0.7'), Q('0.6'), 1000, two=(Q('0.9'), Q('0.95'))) and r[2] == first, 2)
z = run([P('Enter counts'), F(8, 2, 0, 990), E, P('Second test'), F(.8, .9), E, P('Reset'), K(50), X]); r = trees(z); ok('the red line of cut counts goes with a second test and comes back only with the same values', [any('Your counts' in t for t in l) for l in r] == [True, False, True, False], 3)
print('4. The keys and the touch at their ends')
P0 = lambda p, a, b: clip(p, a, b)
def walk(ev, want, what, n):
    z = run([CL] + ev + [X]); w = [z.err] if z.err else show(tree(z), *want, 1000); ok(what + ': ' + str(one(tree(z), 'PPV')), not w, n); print('' if not w else '      %s' % w, end='')
walk([K(2)] * 14, (Q('0.1'), Q('0.999'), Q('0.95')), 'Up 14 times: sens stays at 0.999', 14)
walk([K(12)] * 95, (Q('0.1'), Q('0.01'), Q('0.95')), 'Down 95 times: sens stays at 0.01', 95)
walk([K(8)] * 8, (Q('0.1'), Q('0.9'), Q('0.999')), 'Right 8 times: spec stays at 0.999', 8)
walk([K(7)] * 98, (Q('0.1'), Q('0.9'), Q('0.01')), 'Left 98 times: spec stays at 0.01', 98)
walk([K(50)] * 14, (Q('0.99'), Q('0.9'), Q('0.95')), '+ 14 times: the prior stays at 0.99', 14)
walk([K(45)] * 9, (Q('0.001'), Q('0.9'), Q('0.95')), '- 9 times: the prior stays at 0.001', 9)
z = run([P('Enter values'), F(.0001, None, None, None), K(45), E, P('Enter values'), F(.999, None, None, None), K(50), X]); r = trees(z); ok('- at a typed prior of 0.0001 and + at 0.999 change nothing', len(r) == 4 and r[0] == r[1] and r[2] == r[3], 2)
for x, p in ((174, '0.001'), (310, '0.999'), (168, '0.001'), (316, '0.999'), (242, '0.5')): walk([RAW(0, x, 10), RAW(2, x, 10)], (Q(p), Q('0.9'), Q('0.95')), 'the slider at x = %d: prior %s' % (x, p), 1)
walk([RAW(0, 242, 10), RAW(1, 5000, 10), RAW(1, -40, 10), RAW(1, 242, 9999), RAW(2, 0, 0)], (Q('0.5'), Q('0.9'), Q('0.95')), 'a slide that leaves the glass keeps the last prior', 3)
walk([RAW(0, 185, 60), RAW(1, 185, 40), RAW(1, 185, 0), RAW(2, 185, 0)], (Q('0.1'), Q('0.999'), Q('0.95')), 'the D+ pair dragged to the top: sens 0.999', 2)
walk([RAW(0, 185, 30), RAW(1, 185, 60), RAW(1, 185, 240), RAW(2, 185, 240)], (Q('0.1'), Q('0.01'), Q('0.95')), 'dragged to the bottom: sens 0.01', 2)
walk([RAW(0, 185, 140), RAW(1, 185, 160), RAW(1, 185, 240), RAW(2, 185, 240)], (Q('0.1'), Q('0.9'), Q('0.55')), 'the D- pair dragged 80 pixels down: spec 0.95 - 80 x 0.005 = 0.55', 2)
def views(item, ev, base=(.1, .9, .95, 1000), pre=()):
    z = run([P('Enter values'), F(*base), E, *pre, P(item)] + ev + [X, X]); return z
z = views('PPV vs', [K(7)] * 9 + [K(8)] * 20); L = [l for e, l in z.shots if l and l[0].startswith('PPV & NPV')]; v = [re.search(r'prior (?:= )?([\d.<]+)', ' '.join(t for t in l if t.startswith('prior'))).group(1) for l in L]
ok('PPV view: 29 arrows, the ends 0.001 and 0.99, every PPV and NPV right', z.err is None and v[9] == '0.001' and v[-1] == '0.990' and all(rel('PPV', bayes(a, .9, .95)[0]) in l and rel('NPV', bayes(a, .9, .95)[1]) in l for a, l in zip(v, L)), 29)
z = views('PPV vs', [RAW(0, 100, 100), RAW(1, 0, 100), RAW(1, 320, 100), RAW(1, 9999, 50), RAW(1, 165, 100), RAW(2, 165, 100)]); L = [l for e, l in z.shots if l and l[0].startswith('PPV & NPV')]
ok('PPV view: a drag to both edges and off the glass: 0.001, 0.999, 0.5', z.err is None and [one(l, 'prior') for l in L][2:7] == ['prior = 0.001:', 'prior = 0.999:', 'prior = 0.999:', 'prior = 0.500:', 'prior = 0.500:'] and rel('PPV', bayes(.5, .9, .95)[0]) in L[-1], 5)
z = views('ROC', []); l = next(l for e, l in z.shots if l and l[0].startswith('ROC')); ok("ROC of 0.9 / 0.95: d' 2.926, AUC 0.981 (R: 2.926405, 0.9807401)", "d' = 2.926,  AUC = 0.981" in l)
ok('beta ver13: the axes of the ROC picture are named in words', 'True positive rate (sens)' in l and 'False positive rate (1 - spec)' in l and 'TPR' not in l and not any(str(q).startswith('FPR') for q in l))
import kit_lab as KL
from kit_touch import touching
LB = KL.Lab(FILE, 'BAYESTREE'); bad = []
for vals in (None, (.1, .999, .95, 1000), (.5, .01, .01, 1000), (.001, .999, .999, 1000)):      # the first try of ver10 put the name of the upright axis on its "1.0"
    r = LB.run(([KL.P(1), KL.F(*vals), KL.K(30)] if vals else []) + [KL.P(3)]); t = touching(r.screens[-1][1]); at = [(i[2], i[3]) for i in KL.visible(r.screens[-1][1]) if i[1] == 'True positive rate (sens)']
    if r.err or t or at != [(44, 19)]: bad.append((vals, r.err, t, at))
ok('beta ver13: on the ROC picture no text lies on another, at ordinary numbers and at three sets of extreme ones', not bad, 4) if not bad else T.ok('beta ver13: on the ROC picture no text lies on another: %s' % (bad[:2],), False)
z = views('ROC', [K(7), K(8), K(8)]); L = [l for e, l in z.shots if l and l[0].startswith('ROC')]; ok('ROC: Left to spec 0.96 has sens 0.880, Right twice to 0.94 has 0.915 (R: pnorm(d - qnorm(spec)) = 0.8801, 0.9149)', 'sens = 0.880' in L[1] and 'spec = 0.960' in L[1] and 'sens = 0.915' in L[3] and 'spec = 0.940' in L[3], 3)
for b, t in (((.1, .01, .01, 1000), "d' = -4.653,  AUC < 0.001"), ((.1, .999, .999, 1000), "d' = 6.180,  AUC > 0.999"), ((.1, .5, .5, 1000), "d' = 0.000,  AUC = 0.500")):
    z = views('ROC', [RAW(0, 40, 100), RAW(1, 290, 100), RAW(1, 165, 100), RAW(2, 165, 100)], b); L = [l for e, l in z.shots if l and l[0].startswith('ROC')]; g = [(num(one(l, 'sens')), num(one(l, 'spec')), l) for l in L]
    ok('ROC of sens %s, spec %s: %s; the PPV at each dragged point is right' % (b[1], b[2], t), z.err is None and any(t.split(',')[0] in q for q in L[0]) and all(rel('PPV', bayes(.1, a, c)[0]) in l for a, c, l in g) and all(.01 <= a <= .999 and .01 <= c <= .999 for a, c, l in g), 4)
z = views('ROC', [K(7), K(7)], (.1, .9, .999, 1000)); L = [l for e, l in z.shots if l and l[0].startswith('ROC')]; ok('ROC: Left at a spec of 0.999 stays there (it went down to 0.990)', 'spec = 0.999' in L[-1] and 'spec = 0.999' in L[1])
z = views('Fagan', [K(45)] * 8 + [K(50)] * 20); L = [l for e, l in z.shots if l and l[0].startswith('Fagan')]; g = [one(l, 'LR+ = ') for l in L]
ok('Fagan: the prior by keys from 0.1 down to 0.001 and up to 0.99, posterior right each time', z.err is None and ': 0.001'.replace(': ', ':  ') in g[8] and '0.990' in g[-1] and all(t.endswith(rel('PPV', bayes(re.search(r':  ([\d.]+)', t).group(1), .9, .95)[0])) for t in g), 28)
z = views('Fagan', [RAW(0, 60, 100), RAW(1, 60, 0), RAW(1, 60, 240), RAW(2, 60, 240)], (.0001, .9, .95, 1000)); g = [one(l, 'LR+ = ') for e, l in z.shots if l and l[0].startswith('Fagan')]; h = [one(l, 'LR− = ') for e, l in z.shots if l and l[0].startswith('Fagan')]
ok('Fagan from a prior of 0.0001, dragged past both ends of the axis: %s' % g[-1], z.err is None and g[0].endswith('< 0.001 → PPV = 0.002') and ('0.001' in g[2] or '0.999' in g[2]) and all(t.endswith(rel('PPV', bayes(re.search(r':  ([\d.]+)', t).group(1), .9, .95)[0])) for t in g[1:]), 4)
print('5. The screens beside the arithmetic')
for b in ((.1, .9, .95, 1000), (.01, .95, .95, 1000), (.0001, .9, .95, 1000), (.999, .9, .95, 1000), (.5, .01, .01, 10), (.0125, .9876, .9543, 777), (.1, .999, .999, 100000)):
    c = clip(*b[:3]); pp, nn = bayes(*c)[:2]; z = run([P('Enter values'), F(*b), E, P('2×2'), E, E, P('Icon'), E, E, P('three prev'), E, E, P('Forensic'), E, P('2×2'), E, E, P('Icon'), E, X]); by = lambda h: [l for e, l in z.shots if l and l[0] == h]
    t2 = by('2 × 2 Table')[0]; n_ = [num(t) for t in t2 if re.fullmatch(r'[\d,]+', t)]; tp, fn, d, fp, tn, h, tt, tm, N = n_; add = tp + fn == d and fp + tn == h and tp + fp == tt and fn + tn == tm and d + h == N == b[3]
    says = any('counts are rounded' in t for t in t2); follows = all(abs(a * m - k) < 1e-6 for a, m, k in ((c[1], d, tp), (c[2], h, tn), (pp, tt, tp), (nn, tm, tn))); fo = by('2 × 2 Table')[1]
    ok('2x2 %s: totals add up, PPV and NPV right; "rounded" said exactly when the counts do not give them (%s)' % (b, says), z.err is None and add and any(rel('PPV', pp) in t and rel('NPV', nn) in t for t in t2) and says == (not follows) and any('Counts are rounded' in t for t in fo) == says, 2)
    ic = by('1,000 people (icon array)'); k = [num(one(ic[0], h)) for h in ('TP ', 'FP ', 'FN ', 'TN ')]; w = [1000 * z_ for z_ in (c[0] * c[1], (1 - c[0]) * (1 - c[2]), c[0] * (1 - c[1]), (1 - c[0]) * c[2])]; s = one(ic[0], 'PPV = '); s2 = one(ic[1], '1 − PPV = ')
    exact = k[0] + k[1] and Q(int(k[0]), int(k[0] + k[1])) == pp
    ok('icons %s: 1,000 in all, each within 1; %s' % (b, s), sum(k) == 1000 and all(abs(a - float(m)) < 1 for a, m in zip(k, w)) and (exact or s.endswith('(before rounding' + rel('', pp) + ')')) and (exact or s2.endswith('(before rounding' + rel('', 1 - pp) + ')')), 2)
    th = by('Same test, three prevalences')[0]; ok('three prevalences %s' % (b[1:3],), [t for t in th if t.startswith('PPV') and 'green' not in t] == [rel('PPV', bayes(q, c[1], c[2])[0]) for q in ('0.001', '0.01', '0.1')], 3)
z = run([P('Enter counts'), F(2, 1, 5, 95), E, P('Diagnostics'), E, X]); l = next(l for e, l in z.shots if l and l[0].startswith('2×2 Diag'))
ok('Diagnostics of 2, 1, 5, 95 as R has them: 0.942, 0.808, J 0.61667, NND 1.622, OR 38.000, F1 0.400, MCC 0.412, kappa 0.374; 1/J shown is the NND shown', all(any(t.startswith(w) for t in l) for w in ('accuracy = 0.942', 'balanced accuracy = 0.808   (the mean of sens and spec)', 'Youden J = 0.61667', 'NND (number needed to diagnose, 1/J) = 1.622', 'diagnostic odds ratio = 38.000', 'F1 = 0.400   (harmonic mean of PPV and sens)', 'MCC (Matthews correlation coefficient) = 0.412', 'Cohen κ = 0.374   (agreement beyond chance)')) and rnd(1 / .61667, 3) == '1.622', 8)
for b, j, d in (((.1, .5, .5, 1000), 'undef (J ≤ 0)', '1.000   (LR+'), ((.1, .5003, .5, 1000), '2,000 or more (J near 0)', '1.001   (LR+'), ((.1, .501, .5, 1000), '1,000.000', '1.004   (LR+'), ((.1, .4, .5, 1000), 'undef (J ≤ 0)', '0.667   (LR+'), ((.1, .999, .5, 1000), '2.004', '999.000   (at the 0.999 cap)'), ((.1, .9987, .5, 1000), '2.005', '768.231   (LR+'), ((.1, .999, .999, 1000), '1.002', '998,001   (at')):
    z = run([P('Enter values'), F(*b), E, P('Diagnostics'), E, X]); l = next(l for e, l in z.shots if l and l[0].startswith('2×2 Diag')); ok('Diagnostics sens %s, spec %s: NND %s, OR %s)' % (b[1], b[2], one(l, 'NND'), one(l, 'diagnostic odds ratio')), z.err is None and j in one(l, 'NND') and d in one(l, 'diagnostic odds ratio'), 2)
bad = []; rr = random.Random(7); q = run([X]); q.ends = 0
for _ in range(20000):
    p, a, b = rr.randrange(1, 1000), rr.randrange(10, 1000), rr.randrange(10, 1000); be = q.ns['f_BT_BEP'](a / 1000, b / 1000); s = q.ns['f_BT_PCT'](be); pp = bayes(Q(p, 1000), Q(a, 1000), Q(b, 1000))[0]
    if Q(p, 1000) < Q(s.split()[0]) / 100 and pp >= Q(1, 2) or Q(p, 1000) > Q(s.split()[0]) / 100 and pp <= Q(1, 2) and be >= .01: bad.append((p, a, b, s))
ok('"most T+ are false if prior < x %%" is true for 20,000 settings with 3 decimals %s' % bad[:3], not bad, 20000)
bad = []; nf = 0
for _ in range(20000):
    a, b = rr.randrange(500, 1000), rr.randrange(500, 1000); be = q.ns['f_BT_BEP'](a / 1000, b / 1000)
    if be > .1: continue
    s = q.ns['f_BT_BEN'](be); lim = 1 / Q(s.split('in ')[1].replace(',', '')); nf += 1
    for p in {max(1, round(be * 1000) + k) for k in (-1, 0, 1)}:
        pp = bayes(Q(p, 1000), Q(a, 1000), Q(b, 1000))[0]
        if Q(p, 1000) < lim and pp >= Q(1, 2) or not 1 / Q(be) - Q(1, 1000) <= 1 / lim <= 1 / Q(be) + (Q(1, 10) if be > .01 else 1): bad.append((p, a, b, s))
ok('forensic "below 1 in N, most matches are not the source" is true for %d settings, priors just around it %s' % (nf, bad[:2]), nf > 1000 and not bad, nf)
bad = []
for a, b, c, d in [(rr.uniform(.0001, .999), rr.uniform(.001, .999), rr.uniform(.001, .999), 10 ** rr.uniform(1, 5)) for _ in range(5000)]:
    r = q.ns['f_BT_RCNT'](q.ns['f_BT_BOOK'](a, d, b, c)); s = q.ns['f_BT_RPRB'](q.ns['f_BT_BOOK'](a, d, b, c)); n = r[0]
    if r[1] + r[2] != n or r[3] + r[4] != r[1] or r[5] + r[6] != r[2] or min(r) < 0 or abs(sum(s[2:]) - 1) > 1e-9: bad.append((a, b, c, d))
ok('5,000 random trees: counts and proportions as shown always add up', not bad, 5000)
NB = {1: (20, 112), 2: (110, 55), 3: (110, 175), 4: (240, 38), 5: (240, 90), 6: (240, 155), 7: (240, 206), 8: (115, 80), 9: (115, 140)}
for b in ((.1, .9, .95, 1000), (.01, .95, .95, 1000), (.0001, .999, .01, 100000), (.7, .5, .5, 10)):
    for fo in (0, 1):
        z = run([P('Enter values'), F(*b)] + ([E, P('Forensic')] if fo else []) + [q_ for k in NB.values() for q_ in (RAW(0, *k), E)] + [q_ for k in ((185, 35), (185, 80), (185, 155), (185, 196)) for q_ in (RAW(0, *k), RAW(2, *k), E)] + [X]); pg = [l for e, l in z.shots if any(t == 'Press any key or tap the screen to go back.' for t in l)]
        c = clip(*b[:3]); d = b[3] * c[0]; W = [b[3], d, b[3] - d, d * c[1], d * (1 - c[1]), (b[3] - d) * (1 - c[2]), (b[3] - d) * c[2]]; got = [num(re.match(r'count = ([\d,]+)', l[1]).group(1)) for l in pg[:7]]
        inexact = any(w.denominator > 1 for w in map(Q, W[1:])) or any((1000 * w).denominator > 1 for w in c)
        ok('the 13 pages behind the tree, %s%s' % (b, ', forensic' if fo else ''), z.err is None and len(pg) == 13 and all(abs(a - float(w)) <= 1 for a, w in zip(got, W)) and all(any('Shown rounded' in t for t in l) == inexact for l in pg[1:7]), 13)
print('6. Forensic labels, the Exact page, the limits explained')
for p in (.0001, .001, .05, .1, .1001, .4, .7, .999):
    z = run([P('Forensic'), E, P('Enter values'), F(p, .9, .999, 100000), X]); l = tree(z); pp = bayes(p, .9, .999)[0]; w = '1 in {:,}'.format(round(1 / p)) if p <= .1 else 'prior ' + rnd(p, 3)
    ok('forensic prior %s: "%s", %s' % (p, w, rel('1−PPV', 1 - pp)), z.err is None and w in l and l.count(rel('1−PPV', 1 - pp)) == 2 and 'RMP = 0.001' in l and 'NPV' not in ' '.join(l))
for ev, say in (([P('Enter counts'), F(8, 2, 0, 990)], True), ([P('Enter values'), F(.1, 1, .95, 1000)], True), ([P('Enter values'), F(.0001, .9, .95, 1000)], True), ([P('Enter values'), F(.1, .9, .95, 1000)], False)):
    z = run(ev + [E, P('Exact'), E, E, X]); l = next(l for e, l in z.shots if l and l[0] == 'Exact answers'); ok('Exact page: %s, the limit is named: %s' % (ev[1][1], say), z.err is None and any("stands at the tree's limit" in t for t in l) == say)
z = run([P('Enter values'), F(.1, .999, .999, 1000), E, P('Second test'), F(.999, .999), E, P('Forensic'), E, P('Exact'), E, E, E, P('Help')] + [E] * 5 + [X]); a = ' '.join(t for e, l in z.shots for t in l)
ok('help: the limits, why, "shown rounded", the normal curves of the ROC, the independence of two tests', all(w in a for w in ('Limits: prior 0.0001 to 0.999', 'so that nothing is divided by 0', "'shown rounded'", 'normal curves with the same SD', 'tests err independently', 'log scale')), 5)
ok('two tests of 0.999: break-even %s (exact 1/998,002)' % [t for t in z.find('prior = ') if '%' in t][:1], '    prior = 0.0000010 = 0.00010 %  (decimal)' in z.find('prior = ') and '1 in 998,002' in a)
z = run([P('Leaves'), E, P('Enter values'), F(.0125, .9876, .9543, 777), X]); l = tree(z); v = [num(t) for t in l if re.match(r'T[+−] ', t)][-4:]; ok('leaves as proportions add to 1.000: %s' % v, z.err is None and abs(sum(v) - 1) < 1e-9 and all(abs(a - float(b)) < .0011 for a, b in zip(v, (Q('.0125') * Q('.9876'), Q('.0125') * Q('.0124'), Q('.9875') * Q('.0457'), Q('.9875') * Q('.9543')))), 4)
z = run([P('Enter values'), F(.01, .95, .95, 1000), X]); ok('back in Home: ' + str(z.ret), 'PPV = 0.161, NPV = 0.999 (prior 0.010, sens 0.950, spec 0.950)' in z.ret)
# beta ver07: what the Virtual Calculator showed (22 Dec 2026)
for fo in (0, 1):
    z = run([P('Enter values'), F(.01, .95, .9, 1000), E, P('Second test'), F(.9, .95)] + ([E, P('Forensic')] if fo else []) + [E, P('Exact'), E, E, X]); l = next(l for e, l in z.shots if l and l[0] == 'Exact answers'); n = len(l)
    ok('Exact page with two tests%s: %d lines, the last sentence is there: %s' % (', forensic' if fo else '', n - 3, l[-2]), z.err is None and any('is more likely NOT the source' in t or 'more likely free of it' in t for t in l) and any('tests err independently' in t for t in l))
z = run([P('Enter values'), F(.0001, .9, .95, 1000), RAW(0, 250, 60), RAW(2, 250, 60), RAW(3, 250, 60), E, X, X]); ok('no page of a box says "0.000 of N"', not any('0.000 of N' in t for e, l in z.shots for t in l))
q = S(FILE, [X]).go(); q.ends = 0
print('7. Never a false 1.000 (beta ver06)')
z = run([P('Enter values'), F(.0001, .9, .95, 1000), RAW(0, 130, 178), X, X]); s = [t for e, l in z.shots for t in l]; ok('the box of the people without it: "1,000 × 0.9999" and never "= 1.000" %s' % [t for t in s if '× 0.99' in t][:1], z.err is None and any('N × (1 − prior) = 1,000 × 0.9999' in t for t in s) and not any('1.000' in t for t in s), 2)
f = S(FILE, [CL, X]); f.go(); f.ends = 0; p3, n3, q3 = (f.ns['f_' + k] for k in ('BT_FMTP', 'BT_FMTN', 'BT_FMTQ')); rq = random.Random(2)
ok('0.9994, 0.9995, 0.99989, 1 and 1.0004', [p3(v, 3) for v in (.9994, .9995, .99989, 1, 1.0004)] == ['0.999', '> 0.999', '> 0.999', '1.000', '1.000'] and [q3(1, .9999), q3(1, 1), q3(0, .0001), q3(.999, .9994)] == ['> 0.999', '1.000', '< 0.001', '0.999'], 9)
ok('as a number to work with', [n3(v) for v in (.9, .9994, .9999, .99988, .999999, 1)] == ['0.900', '0.999', '0.9999', '0.99988', '0.999999', '1.000'], 6)
bad = [v for v in [1 - 10 ** -rq.uniform(1, 9) for _ in range(2000)] if p3(v, 3).startswith('1') or n3(v).startswith('1')]; ok('2,000 proportions below 1: none reads 1.000 %s' % bad[:2], not bad, 2000)
print('entries tried: %d' % tried[0]); T.end()
