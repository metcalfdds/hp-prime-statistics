#!/usr/bin/env python3
"""test_DNAMixLR.py -- the four-point standard, DNAMixLR: every form, menu, key, tap and drag at its unusual entries.
The right answers: P(E|H) by an own method, exact fractions summed over every multiset of the unknown alleles (NRC II 4.2, each draw
conditioned on the alleles seen), held against R, which listed every ORDERED draw one after another (numbers written below).
Run from any folder; no R and no network needed."""
import os, sys, re, math, random, itertools
from fractions import Fraction as Q
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'round105', 'test')); sys.path.insert(0, os.path.join(H, '..', '..', '..', 'tools'))
from oldnew import *
import msgbox_fit_v1 as MF
FILE = 'programs/DNAMixLR_beta_ver12.txt'; ENT, ESC, QUIT = K(30), K(4), P('Quit'); tried = [0]
def ok(what, c, n=1): tried[0] += n; T.ok(what, bool(c))
def run(ev): return S(FILE, ev).go()
def fr(v): return v if isinstance(v, Q) else Q(str(v))
def prob(p, th, known, typed, x):
    "P(the x unknowns bring every allele of M that the knowns lack, and nothing else)"
    m = len(p); p = [fr(v) for v in p]; th = fr(th)
    if 0 in known: return Q(0)
    need = set(range(1, m + 1)) - set(known)
    if len(need) > 2 * x: return Q(0)
    tot = Q(0); n0 = len(typed); den = Q(1)
    for j in range(2 * x): den *= 1 + (n0 + j - 1) * th
    rise = []
    for a in range(1, m + 1):
        r = [Q(1)]; t = typed.count(a)
        for k in range(2 * x): r.append(r[-1] * ((t + k) * th + (1 - th) * p[a - 1]) / (k + 1))
        rise.append(r)
    def go(a, left):
        if a == m: return rise[a - 1][left] if (left > 0 or a not in need) else Q(0)
        return sum((rise[a - 1][k] * go(a + 1, left - k) for k in range(1 if a in need else 0, left + 1)), Q(0))
    return math.factorial(2 * x) * go(1, 2 * x) / den if x else Q(1)
def LR(p, th, g, hp, hd):
    "g = {who: (a, b)}; hp, hd = (who contributes, unknowns)"
    ty = [a for w in g for a in g[w]]; a, b = [prob(p, th, [q for w in h[0] for q in g[w]], ty, h[1]) for h in (hp, hd)]; return a, b, (a / b if b else None)
RR = [('V 1/2, S 3/3, V+S+1 vs V+2', (.1, .2, .15, .05), .01, dict(V=(1, 2), S=(3, 3)), ('VS', 1), ('V', 2), .04761925878, .01653894803),
      ('S 1/2 alone vs 1, theta 0', (.1081, .2275), 0, dict(S=(1, 2)), ('S', 0), ('', 1), 1, .0491855), ('S 1/2 alone vs 1, theta .0125', (.1081, .2275), .0125, dict(S=(1, 2)), ('S', 0), ('', 1), 1, .05450037722),
      ('p of 0.000001, S 1/1 + 1 vs 2', (.000001, .000001), .01, dict(S=(1, 1)), ('S', 1), ('', 2), 4.805177665e-08, 1.327894224e-10), ('p .999, S 2/2 + 1 vs 2, theta .499', (.999, .0005), .499, dict(S=(2, 2)), ('S', 1), ('', 2), .5006657772, .6004125494),
      ('p add to 1, S 2/3 + 2 vs 3, theta .03', (.5, .3, .2), .03, dict(S=(2, 3)), ('S', 2), ('', 3), .9096754438, .6056014135)]
for n, p, th, g, hp, hd, a, b in RR:
    c = LR(p, th, g, hp, hd); ok('own method = R, %s: %.6g, %.6g, LR %.6g' % (n, c[0], c[1], c[2]), abs(float(c[0]) / a - 1) < 1e-8 and abs(float(c[1]) / b - 1) < 1e-8)
# ---- a session: hypotheses, theta, loci; the numbers read back from the locus page
HY = {'VS|V1': (1, dict(V=1, S=1), ('VS', 0), ('V', 1)), 'S1|2': (2, dict(S=1), ('S', 1), ('', 2)), 'S|1': (3, dict(S=1), ('S', 0), ('', 1)), 'VS1|V2': (4, dict(V=1, S=1), ('VS', 1), ('V', 2))}
def hyp(h):
    if isinstance(h, str): return [P('Hypotheses'), P(HY[h][0])]
    ty, a, b = h; y = lambda s: [int(c in s) for c in 'VST']; return [P('Hypotheses'), P(5), F(*y(ty)), F(*y(a[0]), a[1]), F(*y(b[0]), b[1])]
def two(v): v = list(v); return [F(*v)] if len(v) < 8 else [F(*v[:4]), F(*v[4:])]      # beta ver08: eight alleles in two forms of four
def locus(names, p, g, close=True): return [P('Enter a locus'), F(len(names))] + two(names) + two(p) + [F(*g)] + ([ESC] if close else [])
def val(s):
    s = s.replace(',', '').strip(); return float(s)
def got(l, head): return next((val(re.match(r'[-+]?[\d,.]+(?:E-?\d+)?', t[len(head):]).group()) for t in l if t.startswith(head)), None)
def close(shown, true):
    "the shown text is the true number, rounded where it was cut"
    s = shown.replace(',', ''); m, _, e = s.partition('E'); d = len(m.partition('.')[2]); return abs(float(m) - float(true) / 10.0 ** int(e or 0)) <= .5000001 * 10.0 ** -d
def text(l, head): return next((re.match(r'[-+]?[\d,.]+(?:E-?\d+)?', t[len(head):]).group() for t in l if t.startswith(head)), None)
def page(l, c):
    "the locus page against (P(E|Hp), P(E|Hd), LR); the LR also from the two numbers shown"
    a, b, r = c
    if r is None: return any('no LR' in t for t in l) and text(l, 'P(E|Hd) = ') == '0' and not text(l, 'LR = ')
    if a == 0: return any(t.startswith('LR = 0') for t in l) and text(l, 'P(E|Hp) = ') == '0'
    sa, sb, sr = text(l, 'P(E|Hp) = '), text(l, 'P(E|Hd) = '), text(l, 'LR = '); u = val(sa) / val(sb); m = sr.replace(',', '').partition('E')[0]; d = len(m.partition('.')[2]); e = int(sr.partition('E')[2] or 0)
    return close(sa, a) and close(sb, b) and close(sr, r) and abs(u / 10.0 ** e - float(m)) <= 1.01 * 10.0 ** -d + 1e-12
print('\n1. Theta: 0, tiny, the ends, past them')
D = ((12, 13, 14, 15), (.1, .2, .15, .05), (1, 2, 3, 4)); g4 = dict(V=(1, 2), S=(3, 4))
for th in (0, .000000025, .0001, .001, .01, .0125, .03, .05, .0501, .25, .499, .49999):
    z = run([P('Coancestry'), F(th)] + locus(*D) + [QUIT]); l = z.shots[-3][1] if z.shots[-1][0] != 'end' else []; l = next(l for e, l in z.shots if e == ESC); ok('theta %s: LR %s' % (th, text(l, 'LR = ')), z.err is None and page(l, LR(D[1], th, g4, ('VS', 0), ('V', 1))))
for th in (-.0001, -1, .5, 1, 3):
    z = run([P('Coancestry'), F(th)] + locus(*D) + [QUIT]); ok('theta %s refused: %s; 0.01 stays' % (th, z.msgs), z.err is None and 'from 0 to below 0.5' in z.msgs[0] and len(MF.box_lines(z.msgs[0])) <= 5 and 'θ = 0.010' in next(l for e, l in z.shots if e == ESC))
print('\n2. The locus forms')
for n in (1, 0, -1, 9, 2.7, 1e6): z = run([P('Enter a locus'), F(n), QUIT]); ok('%s alleles refused: %s' % (n, z.msgs), z.err is None and z.msgs == ['Enter a whole number from 2 to 8.'] and z.ret == 'DNAMixLR: no loci')
for nm, w in (((0, 12), 'from 1 to 99'), ((-3, 12), 'from 1 to 99'), ((12, 99.3), 'from 1 to 99'), ((12, 100), 'from 1 to 99'), ((14.35, 12), 'one decimal'), ((12, 12), 'in the list twice'), ((14.3, 14.3), 'in the list twice'), ((1e6, 2), 'from 1 to 99')):
    z = run([P('Enter a locus'), F(2), F(*nm), QUIT]); ok('names %s refused: %s' % (nm, z.msgs), z.err is None and w in z.msgs[0] and 'othing was stored' in z.msgs[0] and z.ret == 'DNAMixLR: no loci' and len(MF.box_lines(z.msgs[0])) <= 5)
for p, w in (((0, .1), 'from 0.000001'), ((-.1, .1), 'from 0.000001'), ((1, .1), 'below 1'), ((.0000009, .1), 'from 0.000001'), ((10, .1), 'below 1'), ((.7, .3001), 'add to 1.0001'), ((.6, .6), 'add to 1.2')):
    z = run([P('Enter a locus'), F(2), F(12, 13), F(*p), QUIT]); ok('frequencies %s refused: %s' % (p, z.msgs), z.err is None and w in z.msgs[0] and z.ret == 'DNAMixLR: no loci' and len(MF.box_lines(z.msgs[0])) <= 5)
for p in ((.000001, .1), (.999, .0005), (.7, .3), (.999999, .000001), (.1081, .2275), (.05, .123456), (.0001, .9), (.5, .5)):
    for th in (0, .01):
        z = run([P('Coancestry'), F(th)] + hyp('S|1') + locus((12, 13), p, (1, 2)) + [QUIT]); l = next(l for e, l in z.shots if e == ESC); c = LR(p, th, dict(S=(1, 2)), ('S', 0), ('', 1)); q = (th + (1 - th) * p[0]) / (1 + th)
        f = next(t for t in l if '/ (1 + 1' in t or 'whatever has been seen' in t); n = [val(t) for t in re.findall(r'\d+(?:\.\d+)?(?:E-?\d+)?', f)]
        sh = (n[0] * n[1] + n[2] * n[3]) / (n[4] + n[5] * n[6]) if th else n[1]; ok('p %s, theta %s: LR %s; the formula line multiplies out: %s' % (p, th, text(l, 'LR = '), f), z.err is None and page(l, c) and (abs(sh - n[-1]) <= 1.01 * 10 ** -4 and abs(n[-1] - q) < 6e-5 if th else abs(n[1] - p[0]) < 1e-9), 2)
for g in ((1, 2, 3, 5), (-1, 2, 3, 4), (1.5, 2, 3, 4), (1, 2, 3, 99)):
    z = run([P('Enter a locus'), F(4), F(*D[0]), F(*D[1]), F(*g), QUIT]); ok('genotypes %s refused: %s' % (g, z.msgs), z.err is None and 'whole, from 1 to 4' in z.msgs[0] and z.ret == 'DNAMixLR: no loci' and len(MF.box_lines(z.msgs[0])) <= 5)
full = [P('Load the worked')]
for i in range(4):
    ev = [P('Enter a locus'), F(4), F(*D[0]), F(*D[1]), F(1, 2, 3, 4)][:i + 1] + [F()]; z = run(full + ev + [P('Results'), ESC, QUIT]); ok('Cancel at form %d of a locus: the 3 loci and their LR stay' % (i + 1), z.err is None and '3,981.5' in z.ret and '3 loci' in z.ret)
for ev in ([P('Coancestry'), F()], [P('Hypotheses'), P(0)], [P('Hypotheses'), P(5), F()], [P('Hypotheses'), P(5), F(1, 1, 0), F()], [P('Hypotheses'), P(5), F(1, 1, 1), F(1, 1, 1, 0), F()]):
    z = run(full + ev + [QUIT]); ok('Cancel at %s: nothing changed' % (ev[-2][1] if ev[-1] == F() else 'the menu',), z.err is None and '3,981.5' in z.ret and '3 loci' in z.ret)
s_ = open(src(FILE), encoding='utf-8').read(); f_ = re.findall(r'INPUT\(\{(\{.*?\})\}\s*,', s_, re.S); ok('a list typed into a field: every field of the %d forms takes a real number only' % len(f_), len(f_) >= 14 and all(x.count('[0]') == x.count('{') for x in f_), len(f_))
print('\n3. Custom hypotheses')
C = lambda a, b, c: [P('Hypotheses'), P(5), F(*a)] + ([F(*b)] if b else []) + ([F(*c)] if c else [])
for a, b, c, w in (((2, 1, 0), None, None, '1 (yes) or 0 (no)'), ((1, .5, 0), None, None, '1 (yes) or 0 (no)'), ((1, 1, 0), (1, 1, 0, 5), (1, 0, 0, 1), '0 to 4'), ((1, 1, 0), (1, 1, 0, 1.5), (1, 0, 0, 1), 'whole number'), ((1, 1, 0), (1, 1, 0, 0), (1, 0, 0, -1), '0 to 4'),
                   ((1, 1, 0), (1, 1, 1, 0), (1, 0, 0, 1), 'must be a typed person'), ((0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 1), 'must be a typed person'), ((1, 1, 0), (3, 1, 0, 0), (1, 0, 0, 1), '1 (yes) or 0 (no)')):
    z = run(full + C(a, b, c) + [QUIT]); ok('%s %s %s refused: %s' % (a, b, c, z.msgs[1:]), z.err is None and w in z.msgs[1] and 'Nothing changed' in z.msgs[1] and '3,981.5' in z.ret and len(MF.box_lines(z.msgs[1])) <= 5)
CASES = [(('VS', ('VS', 0), ('V', 1)), (.1, .2, .15, .05), (1, 2, 3, 3)), (('VS', ('VS', 1), ('V', 2)), (.1, .2, .15, .05), (1, 2, 3, 3)), (('S', ('S', 4), ('', 4)), (.1, .2, .15, .05, .1, .1, .1, .1), (1, 1)), (('S', ('S', 3), ('', 4)), (.001, .002, .001, .003, .001, .002, .001, .001), (1, 2)),
         (('VST', ('VST', 0), ('VT', 1)), (.5, .3, .2), (1, 2, 2, 3, 3, 3)), (('VST', ('VST', 1), ('V', 3)), (.1, .05, .2, .01, .3), (1, 2, 3, 3, 1, 4)), (('', ('', 2), ('', 3)), (.3, .2, .1), ()), (('V', ('V', 1), ('', 2)), (.3, .2, .1), (1, 2)), (('VT', ('VT', 1), ('V', 2)), (.3, .2, .1, .1), (1, 2, 3, 3)),
         (('S', ('S', 0), ('S', 0)), (.2, .3), (1, 2)), (('S', ('', 0), ('S', 0)), (.2, .3), (1, 2)), (('S', ('S', 0), ('', 0)), (.2, .3), (1, 2)), (('VS', ('VS', 0), ('V', 1)), (.1, .2, .3), (0, 1, 2, 3)), (('VS', ('VS', 0), ('V', 1)), (.1, .2, .3), (1, 2, 3, 0)), (('VS', ('V', 1), ('VS', 0)), (.1, .2, .15, .05), (1, 2, 3, 4)), (('S', ('S', 1), ('', 2)), (.6, .3), (1, 1))]
for (ty, hp, hd), p, g in CASES:
    gs = dict(zip(ty, zip(g[::2], g[1::2]))); six = []
    for w in 'VST': six += gs.get(w, (1, 2))
    frm = six if ty not in ('VS', 'S') else [x for w in ty for x in gs[w]]
    for th in (0, .01):
        z = run([P('Coancestry'), F(th)] + hyp((ty, hp, hd)) + locus(range(10, 10 + len(p)), p, frm, False) + [K(45), K(45), K(50), ESC, QUIT]); L = [l for e, l in z.shots if e[0] == 'key']; c = LR(p, th, gs, hp, hd); r = c[2]
        w = 'no combined LR' if r is None else ('EXCLUDED at locus 1' if any(x == 0 for w_ in hp[0] for x in gs[w_]) else 'LR = 0 at locus 1 with this number of contributors: try ') if r == 0 else 'combined LR = '
        ok('typed %s, Hp %s+%d, Hd %s+%d, %s, theta %s: %s' % (ty or 'nobody', hp[0], hp[1], hd[0], hd[1], g, th, z.ret[10:60]), z.err is None and all(page(l, c) for l in (L[0], L[2], L[3])) and w in z.ret and (r is None or r == 0 or close(re.search(r'LR = ([\d,.]+(?:E-?\d+)?)', z.ret).group(1), r)), 2)
print('\n4. A locus that fits neither hypothesis; all dropped; an exclusion; twelve loci')
no = locus((12, 13, 14), (.1, .2, .3), (0, 1, 2, 3)); good = locus((12, 13), (.1, .2), (1, 2, 1, 2)); rest = [P('Results'), ESC, P('Plot: LR by'), K(50), ESC, P("Prosec"), ESC, P('Ladder')] + [ENT, ESC, QUIT]
z = run(no + rest); say = [l for e, l in z.shots if l]; eq = [t for l in say if 'before any locus: LR = 1 (log10 0)' not in l for t in l if 'about equal' in t and 'support' in t or 'LR = 1.000' in t or 'LR 1.000' in t]; ok('alone (it read "Combined LR = 1.000, about equal support for Hp and Hd"): %s | %s' % (z.ret, z.G['DM_LR']), z.err is None and 'no combined LR, 1 locus (1 not counted)' in z.ret and z.G['DM_LR'] == -1 and not eq and sum(any('No combined LR' in t for t in l) for l in say) >= 5, 5)
z = run(no + [P('Plot: LR against'), QUIT]); ok('its theta plot: ' + z.msgs[0], z.err is None and 'No combined LR to plot' in z.msgs[0])
z = run(no + good + rest); c = LR((.1, .2), .01, dict(V=(1, 2), S=(1, 2)), ('VS', 0), ('V', 1))[2]; ok('beside a good locus: "%s"' % z.find('Combined (')[0], z.err is None and z.has('Combined (1 of 2 loci): LR 9.160') and close('9.160', c) and any('LR 9.160 (1 of 2 loci)' == m[0] for m in z.menus_) and z.has('LR 9.16033  (1 of 2 loci)') and '(1 not counted)' in z.ret, 4)
z = run(full + [P('Results'), ENT, K(12), ENT, K(12), ENT, ESC, P('Results'), ESC, QUIT]); L = [l for e, l in z.shots if l and l[0].startswith('Likelihood')]; ok('dropping 1, 2, 3 loci: %s' % [next(t for t in l if 'ombined' in t) for l in L[1:]], z.err is None and [next(t for t in l if 'ombined' in t)[:22] for l in (L[1], L[3], L[5])] == ['Combined (2 of 3 loci)', 'Combined (1 of 3 loci)', 'No combined LR: every '] and 'no combined LR' in z.ret, 3)
z = run(full + [P('Results'), ENT, ENT, K(2), K(2), TAP(100, 55), TAP(100, 55), TAP(100, 170), TAP(2, 44), TAP(2, 44), ESC, QUIT]); ok('drop and restore by key and tap, a tap below the table: the LR is back', z.err is None and '3,981.5' in z.ret and '3 loci,' in z.ret, 6)
ex = locus((12, 13, 14), (.1, .2, .3), (1, 2, 3, 0)); z = run(full + ex + no + [P('Results'), ESC, P('Ladder'), ENT, ESC, QUIT]); ok('an exclusion beside a locus with no LR: ' + z.ret, z.err is None and 'EXCLUDED at locus 4' in z.ret and z.G['DM_LR'] == 0 and not any('support for' in t for l in (l for e, l in z.shots if not any('before any' in t for t in l)) for t in l))
ev = []; prod = Q(1); rr = random.Random(3); tw = []
for i in range(12):
    p = [round(rr.uniform(.01, .2), 4) for _ in range(4)]; c = LR(p, .01, g4, ('VS', 0), ('V', 1))[2]; prod *= c; tw.append(c); ev += locus((8, 9, 10, 11), p, (1, 2, 3, 4))
z = run(ev + [P('Enter a locus'), P('Results'), ESC, P('Ladder')] + [TAP(100, 100), ESC, QUIT]); l = next(l for e, l in z.shots if l and l[0].startswith('Likelihood')); v = [t[3:] for t in l if re.match(r'LR [\d,]', t)]; m = math.prod(val(t) for t in v); s = z.ret.split('LR = ')[1].split(', log')[0]
ok('twelve loci: each LR right, their product %s right and equal to the product of the LRs shown; a 13th refused: %s' % (s, z.msgs), z.err is None and len(v) == 12 and all(close(a, b) for a, b in zip(v, tw)) and close(s, prod) and close(s, m) and 'Twelve loci is the limit' in z.msgs[0], 13)
z = run(full + [P('Clear all'), P('Results'), P('Plot: LR by'), P('Plot: LR against'), P('Ladder'), P('Prosec'), QUIT]); ok('Clear, then every page: a sentence, no old number', z.err is None and len(z.msgs) == 6 and z.ret == 'DNAMixLR: no loci' and z.menus_[-1][0] == 'DNAMixLR  loci 0', 6)
z = run(full + hyp('S1|2') + [QUIT]); ok('other typed persons clear the loci and say so: ' + z.msgs[1], z.ret == 'DNAMixLR: no loci' and '3 stored loci were cleared' in z.msgs[1])
z = run(full + hyp('VS1|V2') + [QUIT]); a = math.prod(LR(p, .01, dict(V=v_, S=s_2), ('VS', 1), ('V', 2))[2] for p, v_, s_2 in (((.1, .2, .15, .05), (1, 2), (3, 4)), ((.3, .25, .1), (1, 1), (2, 3)), ((.2, .3), (1, 2), (1, 2)))); ok('the same typed persons, other hypotheses: every LR anew, %s' % z.ret[10:40], close(z.ret.split('LR = ')[1].split(', log')[0], a))
print('\n5. The plots, the ladder and the fallacy page')
ex3 = [((.1, .2, .15, .05), dict(V=(1, 2), S=(3, 4))), ((.3, .25, .1), dict(V=(1, 1), S=(2, 3))), ((.2, .3), dict(V=(1, 2), S=(1, 2)))]
comb = lambda th, h=1: math.prod(LR([fr(x) / h for x in p], th, g, ('VS', 0), ('V', 1))[2] for p, g in ex3)
for th in (.0012, .0333, .01):
    z = run(full + [P('Coancestry'), F(th), P('Plot: LR against'), ESC, QUIT]); l = next(l for e, l in z.shots if any('log10 LR against' in t for t in l)); ok('theta plot at your own theta %s: %s, as the menu has it' % (th, [t for t in l if t.startswith('LR ')]), z.err is None and close([t for t in l if re.match(r'LR [\d,]', t)][0][3:], comb(th)))
z = run(full + [P('Plot: LR against')] + [K(7)] * 6 + [K(8)] * 25 + [ENT, ESC, QUIT]); L = [l for e, l in z.shots if any('log10 LR against' in t for t in l)]; R_ = [(float(next(t for t in l if re.match(r'θ \d', t))[2:]), [t for t in l if re.match(r'LR [\d,]', t)][0][3:]) for l in L]
ok('31 arrows, stopped at 0 and 0.05, each LR right; Enter keeps 0.05: %s' % z.ret[10:60], z.err is None and min(R_)[0] == 0 and max(R_)[0] == .05 and all(close(b, comb(a)) for a, b in R_) and close(z.ret.split('LR = ')[1].split(', log')[0], comb(.05)), 31)
ok('"0 to 0.03: LR x" for your p and for p halved', any(t == '0 to 0.03: LR × %.3f (your p), × %.3f (halved)' % (comb(.03) / comb(0), comb(.03, 2) / comb(0, 2)) for t in L[0]))
lo, hi = .05, .25
for _ in range(40): mid = (lo + hi) / 2; lo, hi = (mid, hi) if comb(round(mid, 12)) > 1000 else (lo, mid)
ok('the band edge: LR 1,000 at theta %.4f' % lo, any('band edge LR 1,000' in t for t in L[0]) and any('at θ %.4f' % lo in t for t in L[0]))
z = run(full + [P('Plot: LR against'), TAP(40, 100), TAP(228, 100), TAP(134, 100), TAP(300, 100), TAP(100, 5), ESC, QUIT]); L = [next(t for t in l if re.match(r'θ \d', t)) for e, l in z.shots if any('log10 LR against' in t for t in l)]; ok('taps at both ends, in the middle and off the plot: %s' % L, z.err is None and L[1:4] == ['θ 0.0000', 'θ 0.0500', 'θ 0.0250'] and L[5] == L[4] == L[3], 5)
for th, w in ((.0501, 'off the plot'), (.3, 'off the plot')): z = run(full + [P('Coancestry'), F(th), P('Plot: LR against'), ESC, QUIT]); ok('theta %s is said to be off the plot; "no band edge up to 0.25" only below 0.25' % th, z.err is None and z.has(w) and not (th > .25 and z.has('no band edge')))
z = run(full + [P('Plot: LR by'), TAP(80, 100), TAP(80, 100), ESC, P('Plot: LR by'), TAP(300, 100), K(50), K(8), K(8), K(8), K(7), K(7), K(7), K(7), TAP(10, 100), ESC, QUIT]); ok('LR by locus: bars, strip, waterfall, arrows past both ends', z.err is None and z.has('Waterfall') and z.has('Locus 1: 12, 13, 14, 15') and z.has('all'), 12)
z = run(full + [P('Ladder'), ENT, ESC, QUIT]); l = [l for e, l in z.shots if any('to see it again' in t for t in l)]; ok('ladder: ' + next(t for t in l[0] if t.startswith('after')) if l else 'ladder', z.err is None and l and 'after locus 3: LR = 3,981.5 (log10 3.600)' in l[0] and 'strong support for Hp' in l[0])
def fall(z): return [l for e, l in z.shots if l and l[0] == "The prosecutor's fallacy"]
for ev, r, nm in ((full, comb(.01), 'LR 3,981.5'), (hyp('S1|2') + locus((12, 13), (.6, .3), (1, 1)), LR((.6, .3), .01, dict(S=(1, 1)), ('S', 1), ('', 2))[2], 'an LR below 1'), (hyp(('S', ('S', 0), ('S', 0))) + locus((12, 13), (.2, .3), (1, 2)), Q(1), 'an LR of 1'), (hyp('S|1') + locus((12, 13), (.000001, .000001), (1, 2)), LR((.000001, .000001), .01, dict(S=(1, 2)), ('S', 0), ('', 1))[2], 'rare alleles')):
    z = run(ev + [P('Prosec')] + [K(2)] * 6 + [K(12)] * 8 + [TAP(30, 38), TAP(30, 150), TAP(200, 100), ESC, QUIT]); bad = []; seen = set()
    for l in fall(z):
        n = int(next(t for t in l if t.startswith('prior odds')).split(': ')[1].replace(',', '')); seen.add(n); po = r / n; a = next(t for t in l if t.startswith('× LR ')); b = next(t for t in l if t.startswith('= posterior')); x = b.split('odds ')[1].split(' : '); sh = x[0] if x[1] == '1' else x[1]; o = po if x[1] == '1' else 1 / po; q = r / (r + n); s = next(t for t in l if t.startswith('P(Hp | E) = '))[12:]
        u = val(a[5:]) / n if x[1] == '1' else n / val(a[5:]); fa = next(t for t in l if t.startswith('Fallacy')); w = [val(t) for t in re.findall(r'= ([\d,]+(?:\.\d+)?(?:E-?\d+)?);', fa)][0]
        if not (close(a[5:], r) and close(sh, o) and abs(u / float(o) - 1) < 1e-4 and (close(s, q) if s[:4] != '1 - ' else close(s[4:], 1 - q)) and 0 <= w <= 1): bad.append((n, a, b, s, fa))
    ok('fallacy page, %s: 1 : 1 to 1 : 10,000,000, by keys past both ends and by taps; the numbers shown multiply out %s' % (nm, bad[:1]), z.err is None and not bad and seen == {10 ** i for i in range(8)}, 17)
z = run(ex + [P('Prosec'), ESC, QUIT]); ok('fallacy page after an exclusion', 'so the posterior is 0' in fall(z)[0])
print('\n6. Sweeps: P(E|H) in the program against the own method; words and formats at their borders')
q = run([QUIT]); q.ends = 0; bad = []; rr = random.Random(11); nn = 0
for _ in range(1500):
    m = rr.randint(2, 8); x = rr.randint(0, 4 if m < 6 else 3); p = [rr.choice([.000001, .0001, .001, .01, .05, .1, .2, round(rr.random() / m, 4) + .0001]) for _ in range(m)]; p = [v / 1 for v in p] if sum(p) <= 1 else [round(v / sum(p), 6) for v in p]
    ty = [rr.randint(0, m) for _ in range(rr.choice([0, 2, 4, 6]))]; kn = ty[:rr.choice([0, 2, 4])]; th = rr.choice([0, .001, .01, .03, .2, .499]); q.G.update(DMM=m, DMFQ=list(p), DMTH=th); a = q.ns['f_DMPROB'](x, list(kn), list(ty)); b = float(prob(p, th, kn, ty, x)); nn += 1
    if abs(a - b) > 1e-9 * b: bad.append((m, x, p, kn, ty, th, a, b))
ok('%d random loci, 0 to 4 unknowns, theta 0 to 0.499 %s' % (nn, bad[:1]), not bad, nn)
EDGE = [(2, 'about equal'), (10, 'weak'), (100, 'moderate support'), (1000, 'moderately strong'), (10000, 'strong'), (1000000, 'very strong')]; f = q.ns['f_DMVERBAL']
ok('the ENFSI words change at 2, 10, 100, 1,000, 10,000 and 1,000,000, for Hp and for Hd', all(f(e * (1 - 1e-9)).startswith(w) and not f(e).startswith(w + ' ') and f(1 / (e * (1 - 1e-9))).startswith(w) for e, w in EDGE) and f(1) == 'about equal support for Hp and Hd' and f(1e6) == 'extremely strong support for Hp' and f(.4).endswith('weak support for Hd'), 14)
bad = [v for v in (9.9999e-6, .0099999, .00999, 1e6, 9999999, 1e-6, .01, 99.9996, 999999.96, 3.2e40) if not re.fullmatch(r'\d\.\d\dE-?\d+|\d+\.\d+', q.ns['f_DMBIG'](v)) or not close(q.ns['f_DMBIG'](v), v)]; ok('no "10.00E-6": borders of the short form %s' % bad, not bad, 10)
z = run([P('Help'), K(8), K(8), K(8), K(8), P('Help')] + [TAP(100, 100)] * 4 + [QUIT]); a = ' '.join(t for e, l in z.shots for t in l); ok('help: the ENFSI bands, theta 0.01 and 0.03 with their source, what EXCLUDED covers, "teaching aid"', z.err is None and all(w in a for w in ('LR 2-10 weak', '0.01 is usual, 0.03 conservative', 'NRC II (1996)', 'EXCLUDED: an allele not in M.  LR = 0 alone: too few people.', 'Teaching aid')), 5)
z = run(locus((12, 13, 14, 15), (.1, .2, .15, .05), (1, 2, 3, 3)) + [QUIT]); ok('S 14/14 with too few contributors is not called an exclusion: ' + z.ret, z.has('LR = 0: under Hp these are too few people to bring every') and z.has('allele of M.  Not an exclusion: try one more unknown.') and z.ret.startswith('DNAMixLR: LR = 0 at locus 1 with this number of contributors: try one more unknown'))
print('\n8. LR = 0 from too few contributors, and from an allele outside the mixture (beta ver07)')
few = locus((12, 13, 14, 15), (.1, .2, .15, .05), (1, 2, 3, 3)); allp = [P('Results'), ESC, P('Plot: LR by'), K(45), ESC, P('Plot: LR against'), P('Ladder'), ENT, ESC, P('Prosec'), ESC, QUIT]
def said(z): return [t for e, l in z.shots for t in l] + [m[0] for m in z.menus_] + z.msgs + [z.ret or '']
z = run(few + allp); s = said(z); ok('every page of a session with too few contributors: never "excluded" or "dropout"; each says LR = 0 and what to try %s' % [t for t in s if re.search('excl|dropout', t, re.I) and 'ot an exclusion' not in t][:3], z.err is None and not [t for t in s if re.search('excl|dropout', t, re.I) and 'ot an exclusion' not in t] and sum('LR = 0 at locus 1' in t for t in s) >= 6 and sum('one more unknown' in t for t in s) >= 5, 8)
z = run(ex + allp); s = said(z); ok('every page with an allele outside the mixture: "excluded", and never "try"', z.err is None and sum(bool(re.search('EXCLUDED|xcluded', t)) for t in s) >= 8 and not any('more unknown' in t or 'too few' in t for t in s), 8)
z = run(few + ex + allp); s = said(z); ok('a locus of each kind: the exclusion is the one named: ' + z.ret, z.err is None and 'EXCLUDED at locus 2' in z.ret and any('LR 0: too few people' == t for t in s) and any('excluded (LR = 0)' == t for t in s), 3)
bad = []; rq = random.Random(11); cnt = 0
for _ in range(60):
    m = rq.randint(3, 8); p = [round(rq.uniform(.01, .12), 3) for _ in range(m)]; g = tuple(rq.randint(1, m) for _ in range(4)); u = rq.randint(0, 2); gs = dict(V=g[:2], S=g[2:]); need = -(-(m - len(set(g))) // 2) - u
    if need < 1: continue
    z = run(hyp(('VS', ('VS', u), ('V', 4))) + locus(range(10, 10 + m), p, g) + [QUIT]); c0 = LR(p, .01, gs, ('VS', u), ('V', 4))[2]; c1 = LR(p, .01, gs, ('VS', u + need), ('V', 4))[2]; c2 = LR(p, .01, gs, ('VS', u + need - 1), ('V', 4))[2]; cnt += 1
    if z.err or c0 != 0 or c1 <= 0 or c2 != 0 or 'try %s' % ('one more unknown' if need == 1 else '%d more unknowns' % need) not in z.ret: bad.append((m, g, u, need, z.ret, z.err))
ok('%d random loci with too few people: the number of unknowns to try is the smallest that gives an LR above 0 %s' % (cnt, bad[:2]), cnt > 15 and not bad, cnt)
print('\n9. What the Virtual Calculator showed (22 Dec 2026): too few people under Hd, eight alleles, cut lines, no LR at all (beta ver08)')
from ppl2 import tw
def cuts(ev):
    "every text on every screen of a session that is wider than its own limit or the screen"
    z = S(FILE, ev); bad = []; o = z.shot
    def shot(e):
        for i in visible(z.cur.get('G0', [])):
            t, x, y, f = str(i[1]), i[2], i[3], i[4]; w = i[6] if len(i) > 6 and i[6] else 320 - x
            if tw(t, f) > min(w, 320 - x) + .5: bad.append((t, x, round(tw(t, f)), w))
        return o(e)
    z.shot = shot; z.go(); return z, bad
p5 = (.1, .2, .15, .05, .1); g5 = dict(V=(1, 2), S=(3, 4)); five = locus(range(12, 17), p5, (1, 2, 3, 4)); pages = [P('Results'), ESC, P('Plot: LR by'), K(45), K(50), ESC, P('Plot: LR against'), P('Ladder'), ENT, ESC, P('Prosec'), ESC, QUIT]
z, cut = cuts(five + pages); s = said(z); say = 'try one more unknown under Hp and Hd'
ok('five alleles, V + S against V + 1: no page blames the genotypes; %d lines say "%s"; Home: %s' % (sum(say in t for t in s), say, z.ret), z.err is None and not any('Check the genotypes' in t or 'Hd impossible' in t for t in s) and not any('about equal support for' in t and not any('before any locus' in q for q in l) for e, l in z.shots for t in l) and sum(say in t for t in s) >= 6 and say in z.ret and not cut, 8)
ok('   and it is right: with one more on both sides the same locus has an LR (%.4g)' % LR(p5, .01, g5, ('VS', 1), ('V', 2))[2], LR(p5, .01, g5, ('VS', 0), ('V', 1))[2] is None and LR(p5, .01, g5, ('VS', 1), ('V', 2))[2] > 0)
ok('   the ladder marks nothing after the locus, the waterfall draws no total', not any(t.startswith('0.00') for e, l in z.shots for t in l if 'locus' in l and 'all' in l) and any('No combined LR: every locus' in t for t in s))
bad = []; cnt = 0; rq = random.Random(5)
for _ in range(80):
    m = rq.randint(4, 8); p = [round(rq.uniform(.01, .12), 3) for _ in range(m)]; g = tuple(rq.randint(1, m) for _ in range(4)); gs = dict(V=g[:2], S=g[2:]); a, b = rq.randint(0, 2), rq.randint(0, 2)
    kp = max(0, -(-(m - len(set(g))) // 2) - a); kd = max(0, -(-(m - len(set(g[:2]))) // 2) - b)
    if kd < 1: continue
    z = run(hyp(('VS', ('VS', a), ('V', b))) + locus(range(10, 10 + m), p, g) + [QUIT]); cnt += 1; f = LR(p, .01, gs, ('VS', a + kp), ('V', b + kd)); e = LR(p, .01, gs, ('VS', a + kp), ('V', b + kd - 1))[1]; n = lambda k: 'one more unknown' if k == 1 else '%d more unknowns' % k
    w = 'try %s under Hd' % n(kd) if kp == 0 else 'try %s under Hp and Hd' % n(kd) if kp == kd else 'try %s under Hp, %d under Hd' % (n(kp), kd)
    if z.err or not f[2] or e != 0 or w + ',' not in z.ret: bad.append((m, g, a, b, w, z.ret, z.err))
ok('%d random loci with too few people under Hd: the numbers to try are the smallest that give an LR %s' % (cnt, bad[:2]), cnt > 25 and not bad, cnt)
z = run(locus((12, 13, 14), (.1, .2, .3), (0, 1, 2, 3)) + [QUIT]); ok('a victim\'s allele outside the mixture still says "Check the genotypes"', z.has('is left out of the combined LR.  Check the genotypes.'))
p8 = (.01, .02, .03, .04, .05, .06, .07, .08); z, cut = cuts(hyp(('S', ('S', 3), ('', 4))) + locus((8, 9, 10, 11, 12.3, 13.3, 14.3, 15.3), p8, (1, 2), False) + [K(50), ESC, QUIT]); l = [l for e, l in z.shots if e[0] == 'key']; c = LR(p8, .01, dict(S=(1, 2)), ('S', 3), ('', 4))
ok('eight alleles come through in two forms of four, each number in its own place: LR %s' % text(l[0], 'LR = '), z.err is None and z.G['DMLOC'][0][1] == list(p8) and page(l[0], c) and all(len(f[1]) <= 7 for f in z.forms_ if isinstance(f, tuple) and len(f) > 1 and isinstance(f[1], list)))
u = [t for q in l for t in q if 'must supply' in t]; ok('   the line on the unknowns is whole, E-4 and all: %s' % u[-1], not cut and '8 alleles: P = ' in u[-1] and abs(val(u[-1].split('P = ')[1]) / float(c[1]) - 1) < 1e-3, 2)
z = run([P('Enter a locus'), F(8), F(8, 9, 10, 11), F(), QUIT]); ok('Cancel in the second form of names: nothing stored', z.err is None and z.ret == 'DNAMixLR: no loci')
z = run(few + [P('Plot: LR against'), QUIT]); ok('an LR of 0 alone has no curve: ' + z.msgs[0], z.err is None and 'no other locus has an LR to plot' in z.msgs[0] and 'try one more unknown' in z.msgs[0] and len(MF.box_lines(z.msgs[0])) <= 5)
z, cut = cuts(few + locus((12, 13), (.1, .2), (1, 2, 1, 2)) + [P('Plot: LR against'), ESC, QUIT]); u = [t for e, l in z.shots for t in l if 'Curves' in t]; ok('beside another locus the plot says what to try: %s' % u[:1], z.err is None and u and 'try one more unknown' in u[0] and not cut)
z, cut = cuts(hyp('S|1') + locus((12, 13), (.0001, .0002), (1, 2), False) + [K(8), ESC] + [x for _ in range(3) for x in locus((12, 13), (.0001, .0002), (1, 2))] + [P('Plot: LR against'), ESC, QUIT]); u = next(t for e, l in z.shots for t in l if t.startswith('0 to 0.03')); v = [val(t) for t in re.findall(r'× ([\d.]+(?:E-?\d+)?)', u)]
w = [math.prod(LR([fr(x) / h for x in (.0001, .0002)], .03, dict(S=(1, 2)), ('S', 0), ('', 1))[2] / LR([fr(x) / h for x in (.0001, .0002)], 0, dict(S=(1, 2)), ('S', 0), ('', 1))[2] for _ in range(4)) for h in (Q(1), Q(2))]
ok('the factors of a small move have 3 digits, not 0.000: %s' % u, all(a > 0 and abs(a / float(b) - 1) < .006 for a, b in zip(v, w)) and not cut)
z = run(hyp('S|1') + locus((12, 13), (.1, .2), (0, 1), False) + [ESC, QUIT]); ok('"single source" stands only beside an LR above 0', z.has('LR = 0') and not z.has('single source') and run(hyp('S|1') + locus((12, 13), (.1, .2), (1, 2)) + [QUIT]).has('single source'))
z, cut = cuts(hyp(('VST', ('VST', 1), ('V', 3))) + locus(range(10, 18), [.00001] * 7 + [.1], (1, 2, 3, 4, 5, 6)) + [QUIT]); ok('eight narrow boxes with a frequency of 0.00001; V, S and T in the key', z.err is None and not cut and z.has('tiny') and any(all(q in l for q in 'VST') for e, l in z.shots) and '1 locus' in z.ret, 2)
print('entries tried: %d' % tried[0]); T.end()
