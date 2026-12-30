"""test_ProfileLab.py -- the four-point standard (verify/standard/README.md) for ProfileLab. References: NIST's counts as read from its own spreadsheet (verify/round33/nist1036_codis20_counts.json), Lucy's Table 14.3 typed here, and every probability, LR and paternity index with exact fractions."""
from fractions import Fraction as Q
import json
from kit_number import *
L = Lab('programs/ProfileLab_beta_ver08.txt', 'PROFILELAB'); D = S; E_ = K(4); DR = {}; MN = '-'
def tick(k): return lambda f, *a: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a)
for k in ('pfDrawP', 'pfDrawQ', 'pfDrawD', 'pfBusy'): L.wrap(k, tick(k))
def run(ev, end=(E_, E_), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
_txt = txt
def txt(r, i): return [t.replace('\u2212', '-') for t in _txt(r, i)]
def last(r): return txt(r, -1)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left not in ([], [E_]) else None     # one Esc may be left: the profile page needs one, the others two
J = json.load(open(REPO + 'verify/round33/nist1036_codis20_counts.json')); NM = J['loci']; GR = J['groups']; GN = ['African American', 'Asian', 'Caucasian', 'Hispanic', 'Turkey']
TK = {'TPOX': {6: 6, 8: 506, 9: 94, 10: 63, 11: 294, 12: 38}, 'vWA': {14: 86, 15: 67, 16: 276, 17: 300, 18: 205, 19: 48, 20: 1, 21: 1}, 'TH01': {6: 295, 7: 147, 8: 184, 9: 232, 9.3: 26, 10: 116}}
def tab(g, l):
    if g == 4: return {a: Q(n, 1000) for a, n in TK[l].items()}
    c = J['counts'][l]; n = sum(c[GR[g]]); return {a: Q(k, n) for a, k in zip(c['alleles'], c[GR[g]]) if k}
def lg(v):
    k = math.floor(math.log10(float(v)) + 1e-13); v = Q(v)
    while Q(10) ** k > v: k -= 1
    while Q(10) ** (k + 1) <= v: k += 1
    return k
def rnd(v, d): v = Q(v) * 10 ** d; n = math.floor(v + Q(1, 2)); s = str(n).rjust(d + 1, '0'); s = s if d == 0 else s[:-d] + '.' + s[-d:]; a, _, b = s.partition('.'); return '{:,}'.format(int(a)) + ('.' + b if b else '')
def ev(v, n):
    k = lg(v); m = rnd(Q(v) / Q(10) ** k, n - 1)
    if m.startswith('10'): k += 1; m = rnd(Q(v) / Q(10) ** k, n - 1)
    return m + 'E' + str(k).replace('-', MN)
def IN(v): return ev(v, 4) if v < Q(1, 10000) else ev(v, 3) if v >= Q('999999.5') else rnd(v, max(0, 3 - lg(v)))
def SG(v, d): return '0' if v == 0 else ev(v, d) if v < Q(1, 10000) or v >= 10 ** 12 else rnd(v, max(0, d - 1 - lg(v)))
def PR(v): return '> 0.9999' if v >= Q('0.99995') else rnd(v, 4) if v >= Q(1, 100) else SG(v, 3)
def AL(a): return '%g' % a
def gt(p, q, t): t = Q(str(t)); d = (1 + t) * (1 + 2 * t); return (2 * t + (1 - t) * p) * (3 * t + (1 - t) * p) / d if q is None else 2 * (t + (1 - t) * p) * (t + (1 - t) * q) / d
class Pf:
    "a profile: {locus: (allele, allele)}, a trio {locus: ((child), (mother), (father))} and the table"
    def __init__(s, g, pr, tr): s.g, s.pr, s.tr = g, pr, tr; s.o = [l for l in NM if l in pr]; s.qo = [l for l in NM if l in tr]
    def loc(s, l, t): a, b = s.pr[l]; T = tab(s.g, l); return gt(T[a], None if a == b else T[b], t)
    def all(s, t):
        v = Q(1)
        for l in s.o: v *= s.loc(l, t)
        return v
    def pi(s, l):
        c, m, f = s.tr[l]; T = tab(s.g, l); ps = lambda w, x: Q((w[0] == x) + (w[1] == x), 2)
        if c[0] == c[1]: return ps(f, c[0]) / T[c[0]]
        return (ps(m, c[0]) * ps(f, c[1]) + ps(m, c[1]) * ps(f, c[0])) / (ps(m, c[0]) * T[c[1]] + ps(m, c[1]) * T[c[0]])
    def cpi(s):
        v = Q(1)
        for l in s.qo: v *= s.pi(l)
        return v
LU = Pf(4, {'TPOX': (6, 9), 'vWA': (17, 17), 'TH01': (9, 9.3)}, {'TPOX': ((6, 9), (6, 12), (8, 9)), 'vWA': ((17, 17), (16, 17), (17, 17)), 'TH01': ((7, 9), (9, 10), (7, 9))})
def common(g, top=None):
    pr, tr = {}, {}
    for l in NM: a = sorted(tab(g if top is None else top, l).items(), key=lambda z: (-z[1], z[0])); a = [z[0] for z in a[:4]]; o = lambda *z: tuple(sorted(z)); pr[l] = o(a[0], a[1]); tr[l] = (o(a[0], a[1]), o(a[0], a[2]), o(a[1], a[3]))
    return Pf(g, pr, tr)
def fs(g, v): return SG(v, 3) if g < 4 else ('%.6f' % float(v)).rstrip('0')
def prof(name, r, x, l, t):
    if bad(r): return C.ok(name, False, bad(r))
    T = next(txt(r, i) for i in pages(r)[::-1] if 'How rare is this DNA profile?' in txt(r, i)); a, b = x.pr[l]; A = tab(x.g, l); h, v = x.all(0), x.all(t)
    w = [GN[x.g], '\u03b8 = ' + ('%g' % t), '1 in ' + IN(1 / h), '1 in ' + IN(1 / v), 'LR = ' + IN(1 / v), 'Locus %d: %s' % (x.o.index(l) + 1, l), '%s, %s' % (AL(a), AL(b)), fs(x.g, A[a]) + (' twice' if a == b else ', ' + fs(x.g, A[b])), '1 in ' + IN(1 / x.loc(l, t))]
    q = [z for z in w if z not in T]; return C.ok(name, not q, (q, T[-24:]) if q else IN(1 / v))
def after(o, p): o = o * p / (1 - p); return o / (1 + o)
def pat(name, r, x, l):
    if bad(r): return C.ok(name, False, bad(r))
    T = next(txt(r, i) for i in pages(r)[::-1] if 'Paternity: the index at each locus' in txt(r, i)); c, m, f = x.tr[l]; j = lambda z: ', '.join(map(AL, z)); v = x.cpi(); i = x.pi(l)
    w = [GN[x.g], IN(v) if v else '0', 'Locus %d: %s' % (x.qo.index(l) + 1, l), 'child ' + j(c), 'mother ' + j(m), j(f), 'PI = ' + SG(i, 4) if i else 'PI = 0: he lacks the', 'is 1/2, after: ' + PR(after(v, Q(1, 2))) if v else 'He is excluded.']
    q = [z for z in w if z not in T]; return C.ok(name, not q, (q, T[-22:]) if q else IN(v) if v else '0')
from decimal import Decimal as De, getcontext
getcontext().prec = 60
def coin(X, N): X = De(X.numerator) / De(X.denominator) if isinstance(X, Q) else De(X); return Q(1 - ((1 - 1 / X).ln() * De(int(N))).exp()) if X > 1 else Q(1)
def db(name, r, X, N, typed):
    if bad(r): return C.ok(name, False, bad(r))
    T = next(txt(r, i) for i in pages(r)[::-1] if 'Matches by coincidence in a database' in txt(r, i)); X = Q(X); xs = rnd(X, max(0, 3 - lg(X))) if typed and X < Q('9999999999.5') else IN(X)
    w = [xs, '(typed)' if typed else '(the profile, \u03b8)', 'N = ' + rnd(N, 0), IN(N / X), PR(coin(X, N)), 'The LR, in two views:', 'NRC (1996), 1/(N p):', IN(X / N), 'most others, about 1/p:']
    q = [z for z in w if z not in T] + ([] if T.count(xs) >= 2 else ['1/p']); return C.ok(name, not q, (q, T[-20:]) if q else PR(coin(X, N)))
print('1. The table of alleles in the program against NIST\'s own spreadsheet')
r = run([]); t0 = r.G
import copy
b = [l for i, l in enumerate(NM) if [list(map(float, z)) for z in L.p.ns['f_PFTBL'](float(i + 1))] != [list(map(float, J['counts'][l]['alleles']))] + [list(map(float, J['counts'][l][g])) for g in GR]] if 'f_PFTBL' in L.p.ns else ['no pfTbl']
C.ok('all 20 loci, all four groups: every allele and every count', not b, b)
print('2. The profile: the product rule and theta')
for i, l in enumerate(LU.o): prof('Lucy\'s stain, ' + l, run([TAP(36 + 56 * i, 100)]), LU, l, 0)
for t in (.001, .01, .03, .05, .1): prof('Lucy\'s stain, theta %g' % t, run([D(3), F(t)]), LU, 'TPOX', t)
prof('theta by the keys: Up twice, Right three times, Left once', run([K(2), K(2), K(8), K(8), K(8), K(7)]), LU, 'TPOX', .022); prof('theta by a finger at the end of the track', run([TAP(200, 170)]), LU, 'TPOX', .1)
prof('the example with theta 0.03: 1 in 39,799', run([D(6), P(5), P(2)]), LU, 'TPOX', .03); C.ok('  as Lucy\'s formula gives', IN(1 / LU.all(.03)) == '39,799' and IN(1 / LU.all(0)) == '816,502')
CM = [common(g) for g in range(4)]
for g in range(4): prof('common types, %s' % GN[g], run([D(6), P(5), P(4)] if g == 0 else [D(6), P(5), P(4), D(2), P(g + 1), D(6), P(5), P(4)]), CM[g], 'CSF1PO', .01)
def possible(x, g): return all(a in tab(g, l) for l in x.o for a in x.pr[l]) and all(a in tab(g, l) for l in x.qo for a in x.tr[l][0])
for g in range(1, 4):
    x = Pf(g, CM[0].pr, CM[0].tr); r = run([D(6), P(5), P(4), D(2), P(g + 1)])
    if possible(x, g): prof('the same person\'s types against the %s table' % GN[g], r, x, 'CSF1PO', .01); pat('  and the same trio', run([D(6), P(5), P(4), D(2), P(g + 1), D(4)]), x, 'CSF1PO')
    else: C.ok('the %s table lacks an allele: refused, with the way out' % GN[g], not bad(r) and len(r.msgs) == 1 and 'Common types' in r.msgs[0] and r.G['PFGRP'] == 1, (bad(r), r.msgs))
for g in range(1, 5):
    r = run([D(2), P(g)]); ok = possible(LU, g - 1)
    if ok: prof('Lucy\'s types against the %s table' % GN[g - 1], r, Pf(g - 1, LU.pr, LU.tr), 'TPOX', 0)
    else: C.ok('Lucy\'s types, %s: refused in words, nothing changed' % GN[g - 1], not bad(r) and len(r.msgs) == 1 and 'was not changed' in r.msgs[0] and 'Common types' in r.msgs[0] and r.G['PFGRP'] == 5, (bad(r), r.msgs))
print('3. Paternity')
for i, l in enumerate(LU.qo): pat('Lucy\'s case, ' + l, run([D(4), TAP(36 + 56 * i, 100)]), LU, l)
for g in range(4): pat('common types, %s' % GN[g], run([D(6), P(5), P(4), D(2), P(g + 1), D(6), P(5), P(4), D(4)] if g else [D(6), P(5), P(4), D(4)]), CM[g], 'CSF1PO')
def trio(*z): return Pf(4, LU.pr, {**LU.tr, 'TPOX': (tuple(sorted(z[:2])), tuple(sorted(z[2:4])), tuple(sorted(z[4:])))})
for z in ((6, 9, 6, 9, 6, 9), (9, 6, 12, 6, 9, 9), (8, 8, 8, 9, 8, 11), (8, 11, 11, 8, 11, 11), (6, 9, 6, 12, 8, 8), (9, 9, 9, 12, 10, 11), (6, 9, 6, 13, 9, 30)): pat('typed trio child %g, %g, mother %g, %g, father %g, %g' % z, run([D(4), D(1), P(1), F(*z)]), trio(*z), 'TPOX')
r = run([D(4), D(3)]); T = page(r, 'The probability that he is the father'); v = LU.cpi(); w = [f(after(v, p)) for p in map(Q, ('0.1', '0.25', '0.5', '0.75', '0.9')) for f in (PR, lambda u: PR(1 - u))]; C.ok('five probabilities before, after, and that he is not', not bad(r) and all(x in T for x in w), [x for x in w if x not in T])
C.ok('Lucy\'s case: PI 60.31, and 0.9837 after 1/2', IN(v) == '60.31' and PR(after(v, Q(1, 2))) == '0.9837')
print('4. A database search')
db('Lucy\'s stain and 18 million', run([D(5)]), 1 / LU.all(0), 18000000, 0)
for x, n in ((2, 1), (2, 3), (500, 20000), (10 ** 6, 10000), (10 ** 9, 100000), (10 ** 9, 10 ** 10), (123456, 77), (10 ** 20, 10 ** 10), (10 ** 60, 5), (10 ** 99, 10 ** 10)): db('typed 1 in %s, N %s' % ('{:,}'.format(x) if x < 10 ** 10 else '%.0E' % x, '{:,}'.format(n)), run([D(5), D(1), F(float(x) if x > 10 ** 15 else x), D(2), F(n)]), x, n, 1)
db('Aitken and Taroni: 1 in a million, 10,000', run([D(6), P(5), P(5)]), 10 ** 6, 10000, 1); db('the Handbook: 1 in a billion, 100,000', run([D(6), P(5), P(6)]), 10 ** 9, 100000, 1); db('the 20 common types and 18 million', run([D(6), P(5), P(4), D(6), P(5), P(7)]), 1 / CM[0].all(.01), 18000000, 0)
for ks, n in (([K(8)], 20000000), ([K(7)], 10000000), ([K(2)], 180000000), ([K(12)], 1800000), ([K(2)] * 4, 10 ** 10), ([K(12)] * 9, 1), ([K(7)] * 30, 1)): db('N by the keys: %d of key %d' % (len(ks), ks[0][1]), run([D(5)] + ks), 1 / LU.all(0), n, 0)
r = run([D(5), D(1), F(1000), D(3)]); db('Reset p gives the profile\'s own again', r, 1 / LU.all(0), 18000000, 0)
print('5. A profile that everyone has')
AL1 = [D(1), P(3), D(1), P(3), D(1), P(2), F(9, 9, 1, 1)]; r = run(AL1); T = last(r); C.ok('one locus, frequency 1: 1 in 1.000, LR = 1.000', not bad(r) and 'LR = 1.000' in T and 'Product rule:' in T, (bad(r), T[-12:]))
for t in (0, .1): r = run(AL1 + [D(3), F(t), D(5)]); T = page(r, 'Matches by coincidence'); C.ok('  the search page, theta %g: at least one is 1, and says why' % t, not bad(r) and '1: everyone has it' in T, (bad(r), T[-14:]))
r = run(AL1 + [D(5), D(6), P(4), K(1), K(1)]); C.ok('  the numbers page: none 0, at least one 1', not bad(r) and has(r, 'p)^N: 0', 'at least one: 1, because everyone has it'), bad(r))
r = run([D(5), D(1), F(500), D(6), P(4), K(1), K(1)]); C.ok('a probability of none that is too small to hold is not called 0', not bad(r) and has(r, 'p)^N: below 1E'), bad(r))
print('6. Every number')
def every(name, ev, x, t):
    r = run(ev + [D(6), P(4)] + [K(1)] * (math.ceil(len(x.o) / 10) + math.ceil(len(x.qo) / 10) + 1))
    if bad(r): return C.ok(name, False, bad(r))
    T = [z for i in pages(r) if any(s.startswith('Every number') for s in txt(r, i)[:2]) for z in txt(r, i)]; INS = lambda v: ev_(v) if v >= Q('99999.5') else rnd(v, max(0, 3 - lg(v))); ev_ = lambda v: ev3(v); q = []
    for l in x.o: a, b = x.pr[l]; A = tab(x.g, l); w = [l, '%s, %s' % (AL(a), AL(b)), fs(x.g, A[a]) + ('' if a == b else ', ' + fs(x.g, A[b])), INS(1 / x.loc(l, 0)), INS(1 / x.loc(l, t))]; q += [] if any(T[i:i + 5] == w for i in range(len(T))) else [w]
    for l in x.qo: j = lambda z: ', '.join(map(AL, z)); w = [l] + [j(z) for z in x.tr[l]] + [SG(x.pi(l), 4)]; q += [] if any(T[i:i + 5] == w for i in range(len(T))) else [w]
    q += [z for z in ('The whole profile by the product rule: 1 in ' + IN(1 / x.all(0)), 'With \u03b8: 1 in %s, so LR = %s' % ((IN(1 / x.all(t)),) * 2), 'All the loci together: PI = ' + IN(x.cpi())) if z not in T]
    return C.ok(name, not q, q[:3])
def ev3(v): return ev(v, 3)
every('Lucy, all three pages', [], LU, 0); every('20 common types, all five pages', [D(6), P(5), P(4)], CM[0], .01)
print('7. Forms: refused with the limits, and they come back')
def same(r): return r.G['PFGRP'] == 5 and r.G['PFTH'] == 0 and r.G['PFDN'] == 18000000 and r.G['PFDT'] == 0 and r.G['PFA1'][3] == 6 and r.G['PFQ1'][3] == .006
def refuse(name, ev, fv, w, n):
    r = run(ev + [F(*fv), ('form', [None] * n), CANCEL]); return C.ok(name + ': refused, comes back as typed, nothing changed', not bad(r) and len(r.msgs) == 2 and all(w in m for m in r.msgs) and same(r), (bad(r), r.msgs))
for v in (-.01, .11, 1, 5): refuse('theta %g' % v, [D(3)], (v,), 'from 0 to 0.1', 1)
for v in (0, 1.5, -3, 10 ** 10 + 1): refuse('N %g' % v, [D(5), D(2)], (v,), 'from 1 to 10,000,000,000', 1)
for v in (1, 0, -5, 1.9): refuse('1 in %g' % v, [D(5), D(1)], (v,), 'from 2 to 1E99', 1)
LF = [D(1), P(2)]
for v, w in (((0, 9, .1, .1), '1 to 99'), ((100, 9, .1, .1), '1 to 99'), ((9.35, 9, .1, .1), 'one decimal'), ((8, 9, 0, .1), '0.0001 to 1'), ((8, 9, .1, 1.1), '0.0001 to 1'), ((8, 9, .6, .5), 'add up to 1 or less'), ((9, 9, .1, .2), 'must be the same')): refuse('locus %s' % (v,), LF, v, w, 4)
for v, w in (((7, 9, 9, 10, 7, 9), 'It has 6, 8, 9, 10, 11, 12'), ((6, 9, 11, 12, 8, 9), 'neither of the child'), ((6, 9, 6, 0, 8, 9), '1 to 99'), ((13, 9, 9, 10, 7, 9), 'It has 6, 8, 9')): refuse('trio %s' % (v,), [D(4), D(1), P(1)], v, w, 6)
r = run([D(6), P(5), P(4), D(4), TAP(45, 100), D(1), P(1), F(5, 5, 5, 5, 5, 5), CANCEL]); C.ok('a long table is given by its ends', not bad(r) and len(r.msgs) == 1 and re.search(r'It has \d+ alleles from [\d.]+ to [\d.]+\.', r.msgs[0]), (bad(r), r.msgs))
r = run([D(6), P(5), P(4), D(5), D(1), ('form', [None])]); C.ok('"1 in": OK alone changes nothing', not bad(r) and not r.msgs and r.G['PFDT'] == 0 and abs(r.G['PFDX'] * float(CM[0].all(.01)) - 1) < 1e-9, (bad(r), r.G['PFDX']))
r = run([D(3), ('form', [[1, 2]])]); C.ok('a list is not taken by a number field', not r.err and same(r), r.err)
print('8. Keys, help and layout')
r = run([K(33), K(47), TAP(250, 208), TAP(100, 208), TAP(120, 10)]); C.ok('keys and taps without a job draw nothing', not bad(r) and DR['pfDrawP'] == 1, DR)
r = run([D(4), K(33), K(2), K(12), TAP(100, 210)]); C.ok('on the family page too', not bad(r) and DR['pfDrawQ'] == 1, DR); r = run([D(5), K(33), TAP(250, 212)]); C.ok('on the search page too', not bad(r) and DR['pfDrawD'] == 1, DR)
r = run([D(6), P(5), P(4), D(2), P(1)]); C.ok('"Working ..." shows for 20 loci and for a group', DR.get('pfBusy') == 2, DR)
r = run([K(7)]); C.ok('Left at theta 0 says that it is the end', has(r, 'already at the end of its track')); r = run([K(2)] * 11); C.ok('Up at theta 0.1 says so too', has(r, 'already at the end of its track') and abs(r.G['PFTH'] - .1) < 1e-12)
L.p.withstale = True; r = run([D(3), F(.02)]); C.ok('a key still down after a form does nothing', not bad(r) and abs(r.G['PFTH'] - .02) < 1e-9, bad(r)); L.p.withstale = False
def helps(r): return [txt(r, i) for i in pages(r) if any(' help ' in t for t in txt(r, i)[:3])]
for ev_, p in (([], 2), ([D(4)], 5), ([D(5)], 7)): r = run(ev_ + [D(6), P(6), E_]); h = helps(r); C.ok('Help for this page opens page %d' % p, not bad(r) and len(h) == 1 and 'help %d/9' % p in h[0][0], bad(r))
r = run([K(30), P(7)] + [K(1)] * 9); h = helps(r); A = ' '.join(t for x in h for t in x); C.ok('nine help pages, in order', not bad(r) and [x[0].split(':')[0] for x in h] == ['ProfileLab help %d/9' % i for i in range(1, 10)], bad(r))
for w in ('1 in 816,502', '1 in 39,799', '60.31 / 61.31 = 0.9837', "prosecutor's fallacy", 'an allele that a survey'.replace('an', 'An', 1), 'no mutation', 'beta ver08', 'not validated for forensic'): C.ok('help says: ' + w, w in A)
r = L.run([K(1), E_]); T = txt(r, 0); C.ok('the opening page: what to do, the version, the limit', 'How common is a particular DNA profile under the' in T and 'beta ver08' in T and 'Teaching aid only. Not validated for clinical, forensic, or legal use.' in T, T)
G = r.G['PF_VALS']; C.ok('Home gets the numbers', len(G) == 6 and abs(G[0] / float(LU.all(0)) - 1) < 1e-9 and abs(G[4] / float(LU.cpi()) - 1) < 1e-9 and r.ret == 'ProfileLab: 1 in 816,502 with \u03b8 = 0; see PF_VALS', r.ret)
layout(L); C.end()
