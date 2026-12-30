"""test_LRLab.py -- the four-point standard (verify/standard/README.md) for LRLab. References: the normal heights and the counts written out, with logarithms and with fractions; the odds after = LR times the odds before; Lucy's printed answers."""
from fractions import Fraction as Q
from kit_number import *
L = Lab('programs/LRLab_beta_ver09.txt', 'LRLAB'); D = S; E_ = K(4); DR = {}; LN10 = math.log(10)
def count(n):
    def g(f, *a): DR[n] = DR.get(n, 0) + 1; return f(*a)
    L.wrap(n, g)
for n in ('lrDrawM', 'lrDrawC', 'lrDrawO', 'lrBuild', 'lrBuildC', 'lrStrip', 'lrBusy'): count(n)
def run(ev, **k): DR.clear(); return L.run([K(1)] + ev + k.pop('end', [E_]), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def lg(T, lab):
    "log10 of the number behind a label (it may be too large for a float), with the sign < or > in front of it"
    for t in reversed(T) if lab == 'LR =' else T:          # the strip has a line "LR = 1" of its own
        m = re.match(r'= ?([<>])? ?([\d.,]+)(?:E ?([\u2212-]?) ?(\d+))?', t[len(lab):].strip()) or re.match(r'()([\d.,]+)(?:E ?([\u2212-]?) ?(\d+))?', t[len(lab):].strip()) or re.match(r'([<>]) ?([\d.,]+)()()', t[len(lab):].strip()) if t.startswith(lab) else None
        if m:
            v = float(m[2].rstrip('.,').replace(',', '')); return m[1] or '', (math.log10(v) if v else -1e9) + (int(m[4]) * (-1 if m[3] else 1) if m[4] else 0)
    return None, None
def same(T, lab, l10, tol=2.6e-4): a, v = lg(T, lab); return a == '<' if l10 < -999 else v is not None and not a and abs(v - l10) < tol
WORD = [(1, 'weak support', 'for '), (2, 'moderate support', 'for '), (3, 'moderately strong', 'support for '), (4, 'strong support', 'for '), (6, 'very strong', 'support for '), (1e9, 'extremely strong', 'support for ')]
def words(l):
    if l is None: return ['Hp is ruled out', 'by the evidence']
    if abs(l) < 1e-10: return ['no support for', 'either account']
    s = 'Hp' if l > 0 else 'Hd'; a = next(w for w in WORD if abs(l) <= w[0] + 1e-12); return [a[1], a[2] + s]
def lh(x, m, s): return (-((x - m) / s) ** 2 / 2 - math.log(s * (2 * math.pi) ** .5)) / LN10
def pct(l): return l - math.log10(1 + 10 ** l) if l < 300 else -10 ** -l / LN10       # log10 of odds / (1 + odds)
def judgeM(name, r, mp, sp, md, sd, x, unit='', own=True):
    if bad(r): return C.ok(name, False, bad(r))
    T = last(r); a, b = lh(x, mp, sp), lh(x, md, sd); l = a - b; q = []; far = abs(x - mp) > 4 * sp and abs(x - md) > 4 * sd
    if not same(T, 'LR =', l) and not (abs(l) < 1e-10 and 'LR = 1' in T): q.append(('LR', l, lg(T, 'LR =')))
    if not same(T, 'Hp ', a) or not same(T, 'Hd ', b): q.append(('heights', a, b))
    q += [w for w in words(l) if w not in T]
    if far != ('it fits neither account.' in T): q.append(('far', far))
    if unit and not any(t.startswith('x = ') and t.endswith(' ' + unit) for t in T): q.append('unit')
    if own and any('cashier' in t for t in T): q.append('the words of the old example')
    g = r.G['LR_VALS']; C.ok('%s: LR %s%s' % (name, '%.4g' % 10 ** l if abs(l) < 300 else '1E%d' % l, ', fits neither' if far else ''), not q, (q, T[-14:]))
def judgeC(name, r, kp, np, k1, n1, k2=1, n2=1):
    if bad(r): return C.ok(name, False, bad(r))
    T = last(r); a = Q(kp, np); b = Q(k1, n1) * Q(k2, n2); v = a / b; l = math.log10(v) if v else None; q = []
    if v == 0:
        if 'LR = 0' not in T: q.append('LR = 0')
    elif not same(T, 'LR =', l): q.append(('LR', float(v)))
    i = T.index('P(E | Hp)'); j = T.index('P(E | Hd)'); eq = lambda A: [t for t in A if t.startswith('= ')][0]
    for w, A in ((a, T[i:j]), (b, T[j:])):
        if w and not same([eq(A)], '', math.log10(w)): q.append((float(w), eq(A)))
        if not w and eq(A) != '= 0': q.append(eq(A))
    q += [w for w in words(l) if w not in T]; g = r.G['LR_VALS']
    if abs(g[0] - float(v)) > 1e-9 * max(1, float(v)): q.append(g)
    n = round(1000 * float(b)); s = [t for t in T if 'show' in t]
    if n >= 1 and not any('about %s show' % format(n, ',') in t for t in s): q.append((n, s))
    C.ok('%s: LR %.5g' % (name, float(v)), not q, (q, T[-16:]))
EX = lambda k: [K(30), P(6), P(k)]
judgeM('Lucy 12.5, height seen by a cashier (1.95; Lucy, rounding, 1.97)', run([]), 181.6, 5.41, 177.5, 9.76, 185.5, 'cm', False)
for k, a in ((2, (1, 1, 683, 1000)), (3, (1, 1, 63, 1000)), (4, (1, 5, 12099, 10430000)), (5, (3, 5, 6, 10)), (6, (2, 6, 34998, 97200000)), (7, (1, 1, 5, 29, 11880, 2154000)), (8, (155, 231, 12, 113))): judgeC('example %d' % k, run(EX(k)), *a)
C.ok('the books: 172 for the trousers, 925.8 for the shoe, 1,052 for the pellets', [round(float(Q(1, 5) / Q(12099, 10430000)), 1), round(float(Q(1, 3) / Q(34998, 97200000)), 1), round(float(1 / (Q(5, 29) * Q(11880, 2154000))))] == [172.4, 925.8, 1052])
def curves(mp, sp, md, sd, x): return [D(1), F(mp, sp), D(2), F(md, sd), D(3), F(x)]
for a in ((100, 5, 120, 5, 110), (100, 5, 100, 5, 130), (0, 1, 3, 2, 1.5), (0, 1, 3, 2, 40), (-10000, 1000, 10000, 1000, 0), (50, .001, 50.01, .1, 50.0005), (10, 1, 10.5, 1, 10.25), (0, .0001, 0, 1000, 0), (181.6, .001816, 177.5, 9.76, 181.6), (0, 1, 1, 1, 10000), (5, 2, 5, 3, 17.1)): judgeM('typed: %s and %s, %s and %s, x = %s' % a, run(curves(*a)), *a)
r = run([D(1), F(181.6, 5.41)]); C.ok('the form left as it stood keeps the words of the example', any('the cashier saw' in t for t in last(r))); judgeM('a new x keeps the words of the example', run([D(3), F(180)]), 181.6, 5.41, 177.5, 9.76, 180, 'cm', False)
r = run([K(8)]); x1 = r.G['LRX']; judgeM('Right', r, 181.6, 5.41, 177.5, 9.76, x1, 'cm', False); r = run([K(12)] * 3 + [K(7)]); judgeM('Down three times, Left', r, 181.6, 5.41, 177.5, 9.76, r.G['LRX'], 'cm', False)
r = run([K(2)] * 9); C.ok('at the end of the chart it says so', 'The chart ends here.' in last(r)); r = run([TAP(100, 80)]); judgeM('a tap on the chart', r, 181.6, 5.41, 177.5, 9.76, r.G['LRX'], 'cm', False)
r = run([TAP(12, 80)]); judgeM('a tap at the left end', r, 181.6, 5.41, 177.5, 9.76, r.G['LRX'], 'cm', False); C.ok('  the strip alone is drawn again for its longer scale', DR.get('lrBuild') == 1 and DR.get('lrStrip') == 2, DR)
for a in ((1, 1, 1, 1000), (0, 5, 3, 10), (5, 5, 10, 10), (3, 7, 3, 7), (1, 10 ** 9, 1, 1), (1, 1, 1, 10 ** 9), (1, 1, 1, 10 ** 9, 1, 10 ** 9), (999, 1000, 1, 3, 2, 3), (1, 1, 1, 10), (1, 1, 1, 100), (1, 1, 1, 10000), (1, 1, 1, 10 ** 6)):
    b = a if len(a) == 6 else a + (1, 1); judgeC('counts typed: %s' % (a,), run(EX(2) + [D(1), F(*b[:2]), D(2), F(*b[2:])]), *b)
r = run(EX(2) + [D(2), F(1, 1000, 1, 1)]); T = last(r); C.ok("the student's own counts take the example's words away", 'Seen: the type that you counted' in T and not any('blood' in t for t in T) and 'about 1 shows the type that was seen.' in T, T[:4]); r = run(EX(2) + [D(2), F(683, 1000, 1, 1)]); C.ok('  the same counts typed again keep them', any('type O' in t for t in last(r)))
# ---- the odds
def judgeO(name, r, l, a, b):
    if bad(r): return C.ok(name, False, bad(r))
    T = next(T for T in (txt(r, i) for i in reversed(pages(r))) if 'Odds before and after the evidence' in T); lp = math.log10(a) - math.log10(b); q = []
    if l is None: q += [w for w in ('Hp is ruled out', 'P(Hp | E) = 0', 'P(Hd | E) = 1') if w not in T]
    lq = None if l is None else lp + l
    for lab, w in [('P(Hp)', lp), ('P(Hd)', -lp)] + ([] if l is None else [('P(Hp | E)', lq), ('P(Hd | E)', -lq)]):
        i, v = lg(T, lab); p = pct(w); ok = (i == '>' if p > math.log10(.99995) else v is not None and (abs(10 ** v - 10 ** p) <= 5.1e-5 if p > -2 else abs(v - p) < 2.3e-3))
        if not ok: q.append((lab, i, v, p))
    if l is not None:
        o = T[T.index('After the evidence') + 1]; m = re.match(r'odds (?:1 to )?([\d.,]+)(?:E(\d+))?', o); v = math.log10(float(m[1].replace(',', ''))) + int(m[2] or 0)
        if abs(v - abs(lq)) > 2.3e-3 or (lq < -.001) != o.startswith('odds 1 to '): q.append((o, lq))
        g = r.G['LR_VALS']
        if abs(lq) < 290 and abs(math.log10(g[4]) - lq) > 1e-8: q.append(g)
    C.ok(name, not q, (q, T))
l0 = lh(185.5, 181.6, 5.41) - lh(185.5, 177.5, 9.76); judgeO('odds 1 to 100 before, the cashier', run([D(4)], end=[E_, E_]), l0, 1, 100)
for a, b in ((1, 1), (231, 113), (1, 10 ** 9), (10 ** 9, 1), (2.5, 7)): judgeO('odds %s to %s typed' % (a, b), run([D(4), D(1), F(a, b)], end=[E_, E_]), l0, a, b)
judgeO('Up twice: 1 to 20', run([D(4), K(2), K(2)], end=[E_, E_]), l0, 1, 20); judgeO('Hp ruled out', run(EX(2) + [D(1), F(0, 5), D(4)], end=[E_, E_]), None, 1, 100)
r = run([D(3), F(400), D(4)], end=[E_, E_]); judgeO('an LR of 1E−241', r, lh(400, 181.6, 5.41) - lh(400, 177.5, 9.76), 1, 100); C.ok('  is "too far from 1", not "too large", and no line is there to drag', has(r, 'This LR is too far from 1 to draw', 'Press an arrow key') and not any('too large' in t for i in pages(r) for t in txt(r, i)) and not any('gray line' in t for t in txt(r, pages(r)[-2])))
r = run(EX(8) + EX(1) + [D(4)], end=[E_, E_]); judgeO('the cashier after the clavicle: the odds are 1 to 100 again', r, l0, 1, 100); r = run([D(4), D(1), F(3, 4)] + EX(1) + [D(4)], end=[E_, E_]); judgeO('  odds that the student typed stay', r, l0, 3, 4)
judgeO('the clavicle: 231 to 113, 0.9281 after', run(EX(8) + [D(4)], end=[E_, E_]), math.log10(Q(155, 231) / Q(12, 113)), 231, 113)
r = run([D(4)] + [K(2)] * 40, end=[E_, E_]); C.ok('the top of the odds, said', any('1E9 to 1 is the top' in t for i in pages(r)[-3:] for t in txt(r, i)))
# ---- pages of numbers
r = run([D(5), K(1)]); T = [t for i in pages(r) for t in txt(r, i)]; C.ok('the table: eight odds times the same LR, the current ones among them', 'LR = 1.947:  weak support for Hp.' in T and '1 to 51.4' in T and '0.0191' in T and '19.5 to 1' in T, T[-30:])
def cross(mp, sp, md, sd):
    "where the LR is 1: the two roots of the quadratic, by numpy"
    import numpy as np; v = np.roots([1 / sd ** 2 - 1 / sp ** 2, 2 * mp / sp ** 2 - 2 * md / sd ** 2, md ** 2 / sd ** 2 - mp ** 2 / sp ** 2 + 2 * math.log(sd / sp)]); return sorted(float(x) for x in v)
r = run([K(30), P(5), K(1)]); a, b = cross(181.6, 5.41, 177.5, 9.76); C.ok('every number: the two places where the LR is 1', any('The LR is above 1 for x from %s to %s cm,' % (('%.4g' % a), ('%.4g' % b)) == t for i in pages(r) for t in txt(r, i)), (a, b, find(r, 'for x from')))
r = run([D(3), F(120), K(30), P(5), K(1)]); C.ok('  and far out: x fits neither curve', has(r, 'In words: extremely strong support for Hd; x fits neither curve.'), find(r, 'In words'))
r = run(EX(7) + [K(30), P(5), K(1)]); C.ok('every number, counted: two parts', has(r, '= 0.1724 × 0.005515 = 0.0009509') or bool(find(r, '0.0009509')), find(r, '×'))
# ---- the forms
st = lambda r: tuple(r.G[k] for k in ('LRMUP', 'LRSDP', 'LRMUD', 'LRSDD', 'LRX', 'LRKP', 'LRNP', 'LRK1', 'LRN1', 'LRK2', 'LRN2', 'LRPO')); X2 = [K(1)] + EX(2)
refusals(L, "Hp's curve", [K(1), D(1)], [181.6, 5.41], {0: ((-10001, 1e99), ('−10,000 to 10,000',)), 1: ((0, .00009, 1001, -5), ('0.0001 to 1,000',))}, None, st, [E_]); refusals(L, "Hd's curve", [K(1), D(2)], [177.5, 9.76], {0: ((10001,), ('−10,000 to 10,000',)), 1: ((0,), ('0.0001 to 1,000',))}, None, st, [E_]); refusals(L, 'the value', [K(1), D(3)], [185.5], {0: ((-10001, 10001, 1e99), ('−10,000 to 10,000',))}, None, st, [E_])
r = run([D(1), F(181.6, .001)]); C.ok('an SD of 0.001 beside 181.6: the refusal names 0.001816, and that is taken', len(r.msgs) == 1 and 'an SD of 0.001816 or more' in r.msgs[0] and not run([D(1), F(181.6, .001816)]).msgs, r.msgs)
refusals(L, 'counts, Hp', X2 + [D(1)], [1, 1], {0: ((-1, 2, .5), ('0 to n',)), 1: ((0, 1.5, 10 ** 9 + 1, -1), ('1 to 1,000,000,000',))}, None, st, [E_]); refusals(L, 'counts, Hd', X2 + [D(2)], [683, 1000, 1, 1], {0: ((0, 1001, 1.5), ('from 1 to its n',)), 1: ((0, 1e10), ('1 to 1,000,000,000',)), 2: ((0, 2), ('from 1 to its n',)), 3: ((0, .5), ('1 to 1,000,000,000',))}, None, st, [E_])
refusals(L, 'the odds', [K(1), D(4), D(1)], [1, 100], {0: ((0, -1, 1e10, .5), ('from 1 to 1,000,000,000',)), 1: ((0, 1e10), ('from 1 to 1,000,000,000',))}, None, st, [E_, E_])
# ---- pages, keys, kept pictures, help
r = run([K(30), P(2), K(30), P(1), K(30), P(2), K(30), P(1)]); C.ok('both evidence pages keep their pictures', not bad(r) and DR['lrBuild'] == 1 and DR['lrBuildC'] == 1 and DR['lrBusy'] == 2 and 'LR = 1.947' in last(r), (bad(r), DR))
for nm, ev, d, end in (('two curves', [K(33), K(50), TAP(250, 150)], 'lrDrawM', [E_]), ('counted evidence', EX(2) + [K(33), K(7), K(2), TAP(100, 100)], 'lrDrawC', [E_]), ('the odds', [D(4), K(33), D(2), TAP(250, 150)], 'lrDrawO', [E_, E_])): r = run(ev, end=end); C.ok('%s: keys and taps without a job draw nothing' % nm, not bad(r) and DR[d] == 1, (bad(r), DR))
for nm, ev, pg, end in (('two curves', [K(30), P(7)], 1, [E_]), ('counted evidence', EX(2) + [D(3)], 3, [E_]), ('the odds', [D(4), D(3)], 4, [E_, E_])):
    r = run(ev + [K(1)] * (10 - pg), end=end); q = [m[1] for i in pages(r) for t in txt(r, i) for m in [re.match(r'LRLab help (\d)/9', t)] if m]; q = [x for i, x in enumerate(q) if i == 0 or q[i - 1] != x]; C.ok('help from %s opens at page %d and runs to 9' % (nm, pg), not bad(r) and q == [str(i) for i in range(pg, 10)], (bad(r), q))
r = run([K(30), P(7), K(1), K(4), TAP(230, 34), F(180), K(30), P(2), TAP(230, 60), F(1, 2), TAP(230, 100), F(1, 7, 1, 1), K(30), P(3), TAP(230, 50), F(2, 3), K(30), P(4), K(1), K(30), P(8)], end=[]); C.ok('Esc leaves the help; taps on the panel open the forms; Quit', not bad(r) and r.ended and st(r)[4:9] == (180, 1, 2, 1, 7) and abs(r.G['LRPO'] - 2 / 3) < 1e-11, (bad(r), st(r)))
r = L.run([K(1), E_]); C.ok('the opening page: what to do, the limit, the version', has(r, 'Which account better predicts the observed', 'Teaching aid only. Not validated for clinical, forensic, or legal use.', 'beta ver09')); C.ok('Home gets the summary', r.ret == 'LRLab: LR = 1.947, weak support for Hp; see LR_VALS', r.ret)
layout(L); C.end()
