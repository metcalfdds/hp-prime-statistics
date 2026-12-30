"""test_LineupLab.py -- the four-point standard (verify/standard/README.md) for LineupLab. References: the counts of the two studies written out here, and every rate, ratio, area and proportion with exact fractions."""
from fractions import Fraction as Q
import random
from kit_number import *
L = Lab('programs/LineupLab_beta_ver08.txt', 'LINEUPLAB'); D = S; E_ = K(4); DR = {}
def tick(k): return lambda f, *a: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a)
for k in ('luDraw', 'luBuild1', 'luBuild2'): L.wrap(k, tick(k))
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def sig(v, d):
    if v == 0: return '0'
    k = math.floor(math.log10(v) + 1e-12)
    if v < .0001: return fx(float(v) / 10 ** k, d - 1) + 'E%d' % k
    s = fx(float(v), max(0, d - 1 - k)); return s
def sureT(r): return next((txt(r, i) for i in pages(r)[::-1] if 'Guilty suspects:' in txt(r, i)), [])
def pct(v): v = float(v); return '100%' if v >= 1 else '> 99.9%' if v >= .9995 else '0%' if v <= 0 else '< 0.1%' if v < .0005 else fx(100 * v, 1) + '%'
class Kd:
    def __init__(s, nm, c, f, p, a, m): s.nm, s.c, s.f, s.p, s.a, s.m = nm, c, f, p, a, m; n = len(c); s.h = [Q(sum(c[i:]), p) for i in range(n)]; s.r = [Q(sum(f[i:]), m * a) for i in range(n)]
    def area(s, q):
        x0 = y0 = t = Q(0)
        for x, y in zip(s.r[::-1], s.h[::-1]):
            if x0 >= q: break
            if x > q: y = y0 + (y - y0) * (q - x0) / (x - x0); x = q
            t += (x - x0) * (y0 + y) / 2; x0, y0 = x, y
        return t
    def right(s, a, b, g=None):
        x, y = Q(sum(s.c[a:b + 1])), Q(sum(s.f[a:b + 1]), s.m)
        if g is None: return x / (x + y) if x + y else None
        h, f = x / s.p, y / s.a; d = g * h + (1 - g) * f; return g * h / d if d else None
S1 = ([0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100], Kd('US lineups', [1, 2, 7, 12, 23, 27, 31, 45, 33, 25, 14], [11, 8, 8, 25, 41, 51, 50, 65, 31, 17, 8], 571, 577, 6), Kd('UK lineups', [3, 0, 2, 3, 8, 9, 14, 27, 18, 12, 14], [15, 2, 12, 27, 26, 51, 48, 65, 56, 33, 18], 554, 503, 9))
S2 = ([10, 20, 30, 40, 50, 60, 70, 80, 90, 100], Kd('Simultaneous', [1, 0, 3, 3, 0, 6, 12, 9, 16, 17], [0, 2, 6, 0, 1, 4, 9, 3, 3, 9], 135, 141, 1), Kd('Sequential', [3, 0, 2, 3, 5, 11, 10, 0, 0, 21], [1, 2, 0, 4, 7, 6, 5, 0, 0, 8], 132, 148, 1))
def groups(lv, each):
    if each: return [(i, i) for i in range(len(lv))]
    o = []
    for lo, hi in ((-1, 70), (70, 90), (90, 1000)):
        i = [j for j, v in enumerate(lv) if lo <= v < hi]
        if i: o.append((i[0], i[-1]))
    return o
def roc(name, r, st, j):
    if bad(r): return C.ok(name, False, bad(r))
    T = last(r); lv, *kk = st; q = []; e = min(k.r[0] for k in kk)
    w = [fx(lv[j], 0) + ' or more:']
    for k in kk: w += ['culprit ' + pct(k.h[j]), 'innocent ' + pct(k.r[j]), 'area ' + sig(k.area(e), 3), 'ratio ' + sig(k.h[j] / k.r[j], 3) if k.r[j] else 'none: no false IDs']
    q = [x for x in w if x not in T]; return C.ok(name, not q, (q, T[-22:]) if q else '')
def sure(name, r, st, g, br=None, each=0, own=0):
    if bad(r): return C.ok(name, False, bad(r))
    T = sureT(r); lv, *kk = st; a, b = groups(lv, each)[g]; pre = '' if br is None else 'yours: ' if own else 'study: '
    w = ['%s:' % (fx(lv[a], 0) if a == b else '%s to %s' % (fx(lv[a], 0), fx(lv[b], 0))), '%s%% of them' % fx(float(100 * br), 0) if br is not None else 'as in your counts' if own else 'as in the study']
    for k in kk: v = k.right(a, b, br); x, y = sum(k.c[a:b + 1]), Q(sum(k.f[a:b + 1]), k.m); w += ['no suspect chosen' if v is None else pct(v) + ' right', '%s%s culprit' % (pre, fx(x, 0)), '%s%s innocent' % (pre, fx(float(y), 0 if k.m == 1 else 1))]
    q = [x for x in w if x not in T]; return C.ok(name, not q, (q, T[-16:]) if q else '')
print('1. The ROC curve: both studies, every level')
for j in range(11): roc('US and UK, %d or more' % S1[0][j], run([K(7)] * j), S1, j)
for j in range(10): roc('look-alike, %d or more' % S2[0][j], run([D(1), P(2)] + [K(7)] * j), S2, j)
r = run([K(8), K(8)]); C.ok('Right at the lowest level stays there', r.G['LUJ'] == 1); r = run([K(7)] * 14); C.ok('Left at the highest level stays there', r.G['LUJ'] == 11)
print('2. The sure witnesses')
for g in range(3): sure('US and UK, group %d' % (g + 1), run([D(2)] + [K(7)] * (2 - g)), S1, g); sure('look-alike, group %d' % (g + 1), run([D(1), P(2), D(2)] + [K(7)] * (2 - g)), S2, g)
for g in (0, 4, 7, 9): sure('look-alike, level %d alone' % S2[0][g], run([D(1), P(2), D(2), D(3)] + [K(7)] * (9 - g)), S2, g, each=1)
for p in (1, 10, 25, 50, 99): sure('%d%% guilty: the counts are named as the study\'s' % p, run([D(2), D(4), P(2), F(p)]), S1, 2, Q(p, 100))
r = run([D(2), D(4), P(2), F(99), K(2)]); C.ok('Up at 99% stays at 99% and says so', not bad(r) and abs(r.G['LUBR'] - .99) < 1e-9 and 'From 1% to 99%: 99% is the end, so nothing changed.' in sureT(r), (bad(r), r.G['LUBR']))
r = run([D(2), D(4), P(2), F(1), K(12)]); C.ok('Down at 1% stays at 1% and says so', not bad(r) and abs(r.G['LUBR'] - .01) < 1e-9 and 'From 1% to 99%: 1% is the end, so nothing changed.' in sureT(r), (bad(r), r.G['LUBR']))
r = run([D(2)] + [K(2)] * 12); C.ok('Up twelve times never goes down', abs(r.G['LUBR'] - .99) < 1e-9); sure('one Up from the study', run([D(2), K(2)]), S1, 2, Q(55, 100)); sure('back to the study\'s own', run([D(2), K(2), D(4), P(1), K(33)]), S1, 2)
print('3. Every number')
def every(name, ev, st, H=None):
    r = run(ev + [D(4)] + [K(1)] * (len(st)), H=H); lv, *kk = st
    if bad(r): return C.ok(name, False, bad(r))
    PG = [txt(r, i) for i in pages(r)][-1 - len(st):-1]; q = []; e = min(k.r[0] for k in kk)
    if len(kk) == 2: q += [x for x in ('%s %s and %s %s.' % (kk[0].nm, sig(kk[0].area(e), 3), kk[1].nm, sig(kk[1].area(e), 3)), 'The larger one did better here; a small gap can be luck.') if x not in PG[0]]
    for k, T in zip(kk, PG[1:]):
        for j in range(len(lv)):
            w = [fx(lv[j], 0), fx(k.c[j], 0), fx(k.f[j] / k.m, 0 if k.m == 1 else 1), pct(k.h[j]), pct(k.r[j]), sig(k.h[j] / k.r[j], 3) if k.r[j] else 'none']
            v = w[:5] + ([w[5]] if not k.r[j] else [w[5], sig(k.h[j] / k.r[j] * (1 - Q(1, 10 ** 9)), 3)])
            if not any(T[i:i + 5] == w[:5] and T[i + 5] in v[5:] for i in range(len(T) - 5)): q.append(w)
    return C.ok(name, not q, (q[:3], PG[1][:30]) if q else '')
every('US and UK: every row', [], S1); every('look-alike: every row', [D(1), P(2)], S2)
print('4. Your own counts')
def own(lv, a, b=None): return [D(1), P(3), P(2 if b else 1), F(1), F(2, 3, a.p, a.a, a.m)] + ([F(4, 5, b.p, b.a, b.m)] if b else [])
def lists(lv, a, b=None): return {'D1': lv, 'D2': a.c, 'D3': a.f, **({'D4': b.c, 'D5': b.f} if b else {})}
OW = {'one kind, 3 levels, 10% guilty': ([0, 50, 100], Kd('Lineup A', [5, 10, 40], [20, 10, 3], 100, 900, 6)), 'two kinds': ([10, 60, 75, 95], Kd('Lineup A', [3, 8, 9, 20], [6, 9, 3, 1], 80, 75, 5), Kd('Lineup B', [1, 4, 12, 9], [9, 2, 0, 0], 60, 61, 1)), 'nobody sure and wrong': ([20, 90], Kd('Lineup A', [2, 9], [4, 0], 30, 30, 1)), 'large counts': ([1, 2], Kd('Lineup A', [30000, 60000], [100, 5], 100000, 100000, 20))}
for n, st in OW.items(): H = lists(*st); roc('%s: the curve' % n, run(own(*st), H=H), st, 0); g = len(groups(st[0], 0)) - 1; sure('%s: the sure ones' % n, run(own(*st) + [D(2)], H=H), st, g, own=1); sure('%s: 30%% guilty' % n, run(own(*st) + [D(2), D(4), P(2), F(30)], H=H), st, g, Q(30, 100), own=1); every('%s: every row' % n, own(*st), st, H)
st = OW['one kind, 3 levels, 10% guilty']; r = run(own(*st) + [D(2), D(4), P(1)], H=lists(*st)); ch = [s[0] for s in r.screens if s[0].startswith('CHOOSE')]; C.ok('with your own counts nothing says "study" or "about half"', not bad(r) and not any('study' in t for t in sureT(r)) and 'as in your counts' in sureT(r), sureT(r)[-6:])
print('5. Forms: refused with the limits, and they come back')
r0 = run([])
def same(r): return r.G['LUST'] == 1 and list(r.G['LUCA']) == S1[1].c and list(r.G['LULV']) == S1[0]
H = lists(*OW['one kind, 3 levels, 10% guilty']); G5 = [2, 3, 100, 900, 6]
for i, v, w in ((0, 10, 'D0 to D9'), (0, 1.5, 'D0 to D9'), (1, -1, 'D0 to D9'), (2, 0, '1 to 100,000'), (2, 100001, '1 to 100,000'), (3, 2.5, '1 to 100,000'), (4, 0, '1 to 20'), (4, 21, '1 to 20'), (4, 1.5, '1 to 20'), (2, 54, 'only 54 lineups with'), (3, 32, 'only 32 lineups without'), (0, 8, 'one count for each of the 3 levels')):
    f = list(G5); f[i] = v; r = run([D(1), P(3), P(1), F(1), F(*f), ('form', [None] * 5), CANCEL], H=H); C.ok('field %d typed %s: refused, comes back, refused again, nothing changed' % (i + 1, v), not bad(r) and len(r.msgs) == 2 and all(w in m for m in r.msgs) and same(r), (bad(r), r.msgs))
r = run([D(1), P(3), P(1), F(12), F(1), F(2, 3, 100, 900, 0), F(*G5)], H=H); C.ok('after two refusals a good form is taken', not bad(r) and len(r.msgs) == 2 and r.G['LUST'] == 3 and list(r.G['LUCA']) == [5, 10, 40], (bad(r), r.msgs))
for n, l, w in (('one level', [50], '2 to 11 levels'), ('twelve levels', list(range(12)), '2 to 11 levels'), ('a level of 101', [0, 101], '0 to 100'), ('levels that fall', [50, 20], 'low to high'), ('two equal levels', [50, 50], 'low to high')):
    r = run([D(1), P(3), P(1), F(1), CANCEL], H={'D1': l}); C.ok('levels, %s: refused' % n, not bad(r) and len(r.msgs) == 1 and w in r.msgs[0] and same(r), (bad(r), r.msgs))
for n, l, w in (('a count of 1.5', [5, 1.5, 3], 'whole number from 0 to 100,000'), ('a count below 0', [5, -1, 3], 'whole number from 0 to 100,000'), ('no choices', [0, 0, 0], 'no choices at all')):
    r = run([D(1), P(3), P(1), F(1), F(*G5), CANCEL], H={**H, 'D2': l}); C.ok('counts, %s: refused' % n, not bad(r) and len(r.msgs) == 1 and w in r.msgs[0] and same(r), (bad(r), r.msgs))
for v in (0, 100, -5, 200): r = run([D(2), D(4), P(2), F(v), ('form', [None]), CANCEL]); C.ok('%s%% guilty: refused, comes back' % v, not bad(r) and len(r.msgs) == 2 and 'from 1 to 99' in r.msgs[0] and r.G['LUBR'] == -1, (bad(r), r.msgs))
r = run([D(2), D(4), P(2), ('form', [[1, 2]])]); C.ok('a list is not taken by the number field', not r.err and r.G['LUBR'] == .5, (r.err, r.G['LUBR']))
print('6. Pictures, keys, help and layout')
r = run([D(2), D(2), D(2), D(2), D(2)]); C.ok('each chart is drawn once, however often they are changed', not bad(r) and DR['luBuild1'] == 1 and DR['luBuild2'] == 1, DR); r = run([D(2), K(2), D(2), D(3), D(2)]); C.ok('a new percent redraws one chart, Area the other', DR['luBuild1'] == 2 and DR['luBuild2'] == 2, DR)
r = run([K(33), K(2), K(12), TAP(250, 100), TAP(100, 200)]); C.ok('keys and taps without a job draw nothing', not bad(r) and DR['luDraw'] == 1, DR); r = run([D(2), K(47), TAP(300, 150)]); C.ok('on the second chart too', not bad(r) and DR['luDraw'] == 3, DR)
L.p.withstale = True; r = run([D(2), D(4), P(2), F(20)]); C.ok('a key still down after a form does nothing', not bad(r) and abs(r.G['LUBR'] - .2) < 1e-9 and '20% of them' in sureT(r), bad(r)); L.p.withstale = False
def helps(r): return [txt(r, i) for i in pages(r) if any(' help ' in t for t in txt(r, i)[:3])]
for ev, p in (([D(5)], 4), ([D(2), D(5)], 6)): r = run(ev + [E_]); h = helps(r); C.ok('Help opens page %d' % p, not bad(r) and len(h) == 1 and 'help %d/9' % p in h[0][0], bad(r))
r = run([K(30), P(6)] + [K(1)] * 9); h = helps(r); A = ' '.join(t for x in h for t in x); C.ok('nine help pages, in order', not bad(r) and [x[0].split(':')[0] for x in h] == ['LineupLab help %d/9' % i for i in range(1, 10)], bad(r))
for w in ('A correct ID is a choice of the culprit', 'can be luck', 'cannot say whether one', '2 to 11 levels', 'Seale-Carlisle and Mickes, Royal', 'beta ver08', 'not validated for forensic'): C.ok('help says: ' + w, w in A)
C.ok('help 7: 90.4% and 75.9%', [pct(S1[1].right(9, 10, Q(1, k))) for k in (2, 4)] == ['90.4%', '75.9%'] and '90.4%' in A and '75.9%' in A)
r = L.run([K(1), E_]); T = txt(r, 0); C.ok('the opening page: what to do, the version, the limit', 'When a witness makes an identification, how often is it' in T and 'beta ver08' in T and 'Teaching aid only. Not validated for clinical, forensic, or legal use.' in T, T)
C.ok('Home gets the numbers', len(r.G['LU_VALS']) == 10 and abs(r.G['LU_VALS'][1] - 220 / 571) < 1e-9 and r.ret == 'LineupLab, 0 or more: US lineups 38.5% and 9.1%, UK lineups 19.9% and 7.8%; see LU_VALS', r.ret)
C.ok('no line is cut and no text runs into another on any screen of this test', not L.lay, L.lay)
C.end()
