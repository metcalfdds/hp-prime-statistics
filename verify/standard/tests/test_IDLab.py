"""test_IDLab.py -- the four-point standard (verify/standard/README.md) for IDLab. References: every LR again from the paper's numbers (verify/round43/source_numbers.json) with exact fractions and math.erf; sex and stature taken together by adding up the four cells; every number on the pages from there."""
from fractions import Fraction as Q
import json
from kit_number import *
L = Lab('programs/IDLab_beta_ver08.txt', 'IDLAB'); D = S; E_ = K(4); DR = {}
SRC = json.load(open(REPO + 'verify/round43/source_numbers.json'))['steadman_2006']
def tick(k): return lambda f, *a: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a)
for k in ('idDraw', 'idStatD'): L.wrap(k, tick(k))
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def N(m, v, x): return math.exp(-(x - m) ** 2 / 2 / v) / math.sqrt(2 * math.pi * v)
s = SRC['stature']; b = s['cov'] / s['var_stature']
def dens(f):
    m = lambda h: s['reference_mean_femur'] + b * (h - s['reference_mean_stature'])
    return (N(m(s['johnson_stature_mm']), s['var_femur'] - s['cov'] ** 2 / s['var_stature'], f), N(m(s['male_mean_stature']), s['male_var_stature'] / s['var_stature'] * s['var_femur'], f), N(m(s['female_mean_stature']), s['female_var_stature'] / s['var_stature'] * s['var_femur'], f))
SX = SRC['sex']; M, W = Q(SX['males_scored_male'], SX['males']), Q(SX['females_scored_male'], SX['females']); FR = [(x[0].replace(' (leg)', ''), x[2], x[3]) for x in SRC['fracture']['samples']]
sex = float(M / ((M + W) / 2)); age = SRC['age']['both_stage2_given_44_46'] / SRC['age']['both_stage2_population']
def stat(f): h, m, w = dens(f); return h / ((m + w) / 2)
def both(f): h, m, w = dens(f); return float(M) * h / ((float(M) * m + float(W) * w) / 2)
def lrs(f=476, mt=0, fr=0): return [sex, age, stat(f), 29153 / (mt + 1), FR[fr][1] / FR[fr][2]]
def sig(x):
    if x >= 999.5e9 or x < 1e-6: e = math.floor(math.log10(x)); return fx(x / 10 ** e, 2) + 'E%d' % e
    for lim, d, w in ((999.5e6, 1e9, ' billion'), (1e6, 1e6, ' million')):
        if x >= lim: return sig(x / d) + w
    for lim, d in ((99.95, 0), (9.995, 1), (.9995, 2), (.09995, 3), (.009995, 4), (.0009995, 5)):
        if x >= lim: return fx(x, d)
    return fx(x, 6)
def words(x): return 'favors someone else' if x < 1 else 'inconclusive' if x == 1 else 'limited support' if x < 10 else 'moderate support' if x <= 100 else 'strong support' if x <= 1000 else 'very strong support'
def pct(p): return 'over 99.9%' if p >= .9995 else 'under 0.1%' if p < .0005 else fx(100 * p, 1) + '%'
def near(a, b): return abs(a - b) <= 1e-9 * abs(b)
print('1. The chart: every LR, the product and the probability')
def chart(name, r, v, use=None, n=40479, title="W. Johnson's case", i=-1):
    if bad(r): return C.ok(name, False, bad(r))
    T = [mi(t) for t in txt(r, pages(r)[i])]; use = use or [1] * len(v); p = math.prod(x for x, u in zip(v, use) if u); k = sum(use); q = []
    if not all(near(a, c) for a, c in zip(map(float, r.G['IDLR']), v)) or not near(float(r.G['IDALL']), p): q.append('LRs')
    for t in ('%s: %d of %d in use' % (title, k, len(v)), 'Product of %d: LR %s, %s' % (k, sig(p), words(p)), 'If he is 1 of %s, the probability that it is him: %s' % (fx(n, 0), pct(p / (p + n - 1)))): mi(t) in T or q.append(t)
    if (len(v) <= 7) != ('Likelihood ratios (LR): a longer bar to the right favors him more.' in T): q.append('sentence')
    I = [float(x) for x in r.G['ID_VALS']]
    if not (near(I[0], p) and abs(I[1] - math.log10(p)) < 1e-9 and I[2:4] == [k, n] and near(I[4], p / (p + n - 1)) and len(I) == 5 + len(v)): q.append(('ID_VALS', I))
    return C.ok(name, not q, (q, T) if q else '')
r = run([]); chart('the case: 3.16 million, 98.7%', r, lrs()); C.ok('  the line that goes back to Home', r.ret == 'IDLab: LR 3.16 million from 5 of 5; with N = 40,479, it is him with probability 98.7%; see ID_VALS', r.ret)
SEL = ['Sex: male by the pelvis; LR 1.96', 'Age: both joints of the pelvis at stage 2; LR 1.61', 'Stature: a femur 476 mm long; LR 1.09', 'Teeth: 0 of 29,152 people matched; LR 29,153', 'Fracture: 258 of 8,147 (Korean War MIAs); LR 31.6']
for i, t in enumerate(SEL): r = run([K(12)] * i); C.ok('row %d: %s' % (i + 1, t), t in last(r), bad(r) or last(r)); r = run([TAP(30, 40 + 20 * i)]); C.ok('  a tap picks it', t in last(r) and int(r.G['IDSEL']) == i + 1, bad(r))
for i in range(5): u = [int(j != i) for j in range(5)]; r = run([K(12)] * i + [D(1)]); chart('without ' + SEL[i].split(':')[0], r, lrs(), u); C.ok('  its line says left out', SEL[i] + ', left out' in last(r)); r = run([K(12)] * i + [K(45), K(50)]); chart('  minus and plus put it back', r, lrs())
r = run([D(1), K(12)] * 5); C.ok('the last piece cannot be dropped, and the box says why', len(r.msgs) == 1 and 'At least one piece of evidence must stay in use' in r.msgs[0] and r.G['IDKU'] == 1, r.msgs)
print('2. Stature')
def sta(name, ev, f):
    r = run([K(12), K(12), D(2)] + ev + [D(6)]); T = [mi(t) for t in txt(r, pages(r)[-2])]; h, m, w = dens(f); o = (m + w) / 2; q = []
    if bad(r): return C.ok(name, False, bad(r))
    for t in ('Femur %d mm: %s if him, %s if someone else' % (f, sig(h), sig(o)), 'LR = %s/%s = %s: %s' % (sig(h), sig(o), sig(h / o), words(h / o)), 'With sex: 1.96 × %s = %s, but together %s' % (sig(h / o), sig(sex * h / o), sig(both(f)))): mi(t) in T or q.append(t)
    C.ok(name, not q, (q, T[-6:]) if q else ''); chart('  back on the chart' + (', "your numbers"' if f != 476 else ''), r, lrs(f), title="W. Johnson's case" if f == 476 else "Johnson's case, your numbers")
sta('the femur of the case: 2.13 multiplied, 1.26 together', [], 476); sta('30 mm more: 14.7 and 7.60', [K(2)] * 3, 506); sta('one mm less: below 1', [K(7)], 475); sta('a tap at 543 mm', [TAP(40 + round(1.5 * 163), 100)], 543); sta('the left end', [TAP(20, 100)], 380); sta('the right end', [TAP(319, 100)], 560); sta('there and back: the name of the case stays', [K(8), K(7)], 476)
C.ok('taken together 1.264, multiplied 2.133: 1.87 and 3.16 million, 46 to 1, 97.9%', [fx(both(476), 3), fx(sex * stat(476), 3)] == ['1.264', '2.133'] and sig(math.prod(lrs()) / sex / stat(476) * both(476)) == '1.87 million' and round(math.prod(lrs()) / sex / stat(476) * both(476) / 40478) == 46 and pct(1 / (1 + 40478 / (math.prod(lrs()) / sex / stat(476) * both(476)))) == '97.9%')
C.ok('  help 6: over 1 from 476 to 543 mm, largest 7.6 at 509', [f for f in range(380, 561) if stat(f) > 1] == list(range(476, 544)) and max(range(380, 561), key=stat) == 509 and fx(stat(509), 1) == '7.6')
r = run([K(12), K(12), D(2), K(8), K(8), K(33), K(7), D(6)]); C.ok('the two curves are worked out once', DR['idStatD'] < 200, DR)
print('3. Teeth and fracture')
for ev, m in (([], 0), ([K(8)], 1), ([K(2), K(8), K(7), K(7), K(2)], 19), ([K(7)], 0), ([K(2), K(12), K(12)], 0)):
    r = run([K(12)] * 3 + [D(2)] + ev + [D(6)]); T = txt(r, pages(r)[-2]); x = 29153 / (m + 1); C.ok('teeth: %d of 29,152 match' % m, not bad(r) and 'Of 29,152 people, %d had this pattern, so its frequency is' % m in T and '(%d + 1)/(29,152 + 1), and LR = %s: %s.' % (m, sig(x), words(x)) in T, bad(r) or T[-5:]); chart('  back on the chart', r, lrs(mt=m), title="W. Johnson's case" if m == 0 else "Johnson's case, your numbers")
for i in range(7):
    r = run([K(12)] * 4 + [D(2)] + ([TAP(100, 48 + 14 * i)] if i % 2 else [K(12)] * i) + [D(6)]); T = txt(r, pages(r)[-2]); g, n, k = FR[i]; C.ok('fracture: %s, %d of %d' % (g, k, n), not bad(r) and fx(n, 0) in T and sig(n / k) in T and int(r.G['IDFR']) == i + 1, bad(r) or T); chart('  back on the chart', r, lrs(fr=i), title="W. Johnson's case" if i == 0 else "Johnson's case, your numbers")
r = run([K(12)] * 4 + [D(2), K(2), D(6)]); C.ok('Up from the first group goes to the last', int(r.G['IDFR']) == 7, bad(r))
r = run([K(12)] * 2 + [D(2), K(2), D(6)] + [K(12), D(2), K(8), D(6), D(3), TAP(310, 80), D(6), D(6), P(1)]); chart("Menu, W. Johnson's case after what-ifs and N = 1 billion: everything is back", r, lrs())
print('4. The prior')
def prior(name, ev, n, x=None):
    r = run([D(3)] + ev + [D(6)]); T = [mi(t) for t in txt(r, pages(r)[-2])]; p = math.prod(lrs()); o = p / (n - 1); q = []
    if bad(r): return C.ok(name, False, bad(r))
    for t in ('N = %s: prior odds 1 to %s; LR 3.16 million' % (fx(n, 0), fx(n - 1, 0)), 'Posterior odds = LR × prior odds = ' + (sig(o) + ' to 1' if o >= 1 else '1 to ' + sig(1 / o)), 'The probability that it is him: ' + pct(p / (p + n - 1)), 'Dashed: old standards for guilt, 99 to 1 (red), 10 to 1 (orange).'): mi(t) in T or q.append(t)
    C.ok(name, not q, (q, T) if q else ''); chart('  back on the chart', r, lrs(), n=n)
prior('N of the case: 78.0 to 1', [], 40479); prior('Up: 105,847, 96.8%', [K(2)], 105847); prior('Down: 2', [K(12)], 2); prior('Up three times: around', [K(2)] * 3, 40479); prior('Right: 50,000', [K(8)], 50000); prior('Left: 20,000', [K(7)], 20000); prior('the right end: a billion, 1 to 317', [TAP(319, 100)], 10 ** 9); prior('  and Right stays there', [TAP(319, 100), K(8)], 10 ** 9); prior('the left end: 2', [TAP(30, 100)], 2); prior('  and Left stays there', [TAP(30, 100), K(7)], 2); prior('the middle', [TAP(190, 100)], 100000)
print('5. My LRs in D1')
def mine(name, v, ev=(), use=None): r = run([D(6), P(2)] + list(ev), H={'D1': v}); chart(name, r, [float(x) for x in v], use, title='My LRs in D1'); return r
mine('one LR of 1: inconclusive', [1]); mine('seven LRs', [100, .01, 1, 3.2, 1000, .5, 20]); mine('eight LRs: no room for the sentence', [2] * 8); r = mine('ten LRs at the limits', [1e20, 1e-20, 1, 3.2, 1e10, .5, 20, 1000, 1e6, 7.123]); mine('ten times 1E20: 1E200', [1e20] * 10); mine('ten times 1E-20', [1e-20] * 10); mine('the second left out', [5, 7], [K(12), D(1)], [1, 0]); mine('LRs that round up', [999.6, 99.96, 9.996, .99951]); mine('999,999.7 and 1', [999999.7, 1])
r = run([D(6), P(2), D(2)], H={'D1': [3, 4]}); C.ok('Detail of an LR from D1: said in words', len(r.msgs) == 1 and 'came from D1' in r.msgs[0], r.msgs)
for v, w in (([], 'from 1 to 10 LRs'), ([1] * 11, 'from 1 to 10 LRs'), ([1, 0], 'LR 2 of D1 cannot be used'), ([-3], 'LR 1 of D1 cannot be used'), ([1e21], 'LR 1 of D1 cannot be used'), ([1, 1e-21], 'LR 2 of D1 cannot be used'), ([1, 'two'], 'not a number'), ([[1, 2], 3], 'not a number')):
    r = run([D(6), P(2)], H={'D1': v}); C.ok('D1 = %s: refused, and the case stays' % (str(v)[:30],), not bad(r) and len(r.msgs) == 1 and w in r.msgs[0] and r.G['IDSET'] == 1 and near(float(r.G['IDALL']), math.prod(lrs())), (bad(r), r.msgs))
r = run([D(6), P(2)]); C.ok('no D1: said in words' , not bad(r) and len(r.msgs) <= 1 and (r.G['IDSET'] == 1), (bad(r), r.msgs))
print('6. Keys, help and the layout')
r = run([K(33), K(42), TAP(100, 190), D(4), TAP(30, 45), K(33)]); C.ok('keys and taps without a job draw nothing', not bad(r) and DR['idDraw'] == 1, (bad(r), DR))
for i, (row, w) in enumerate(((2, 'help 6/12'), (3, 'help 7/12'), (4, 'help 8/12'))): r = run([K(12)] * row + [D(2), D(5), K(7), E_, D(6)]); t = [txt(r, j)[0] for j in pages(r)]; C.ok('Help on that page opens %s, left goes back one' % w, not bad(r) and [x.split(':')[0][6:] for x in t if 'IDLab help' in x] == [w, 'help %d/12' % (row + 3)], (bad(r), t))
r = run([D(3), D(5), E_, D(6)]); C.ok('Help on Prior opens page 10', not bad(r) and any('help 10/12' in txt(r, j)[0] for j in pages(r)), bad(r)); r = run([D(5), E_]); C.ok('Help on the chart opens page 3', not bad(r) and any('help 3/12' in txt(r, j)[0] for j in pages(r)), bad(r))
r = run([D(2), K(1), K(12), D(2), K(1)]); A = ' '.join(t for j in pages(r) for t in txt(r, j)); C.ok('sex and age: their terms are on the page', not bad(r) and all(w in A for w in ('three features of the pubic bone', 'Pubic symphysis: where', 'Auricular surface: where', '427/432 = 0.9884', 'LR = 0.9884/0.5039 = 1.96', 'LR 1.30 and 1.51', 'LR = 0.0381/0.0237 = 1.61')), bad(r))
r = run([D(6), P(5)] + [K(8)] * 12); H = [txt(r, i) for i in pages(r) if any('IDLab help' in t for t in txt(r, i))]; A = ' '.join(t for h in H for t in h)
C.ok('twelve help pages, in order', not bad(r) and [h[0].split(':')[0] for h in H] == ['IDLab help %d/12' % i for i in range(1, 13)], (bad(r), [h[0] for h in H]))
for w in ('Sex and height go together too', '1.96 × 1.09 = 2.13', 'Taken together they give 1.26', 'the product is then 1.87 million', 'With N = 40,479 that is 46 to 1, or 97.9%, not 98.7%', '40,479 adults of 18 to 99', "To get the paper's numbers back, choose W.", 'Multiply only LRs of independent evidence', 'cannot identify anyone', 'not validated for forensic', 'beta ver08'): C.ok('help says: ' + w, w in A)
T = txt(L.run([K(1), E_]), 0); C.ok('the opening page: what to do first, and the version', 'How does each finding affect an identification?' in T and 'beta ver08' in T, T)
layout(L); C.end()
