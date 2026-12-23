"""test_GaltonBoard.py -- the four-point standard (verify/standard/README.md) for GaltonBoard. References: the binomial with exact fractions; the normal area from math.erf; the Poisson from math.exp; every count of a board added up again from the pegs it passed."""
from fractions import Fraction as Q
from kit_number import *
L = Lab('programs/GaltonBoard_beta_ver04.txt', 'GALTONBOARD', quiet=('gbDropAnim', 'gbPour')); D = S; E_ = K(4); DR = {}
def counted(f, *a): DR['n'] = DR.get('n', 0) + 1; return f(*a)
L.wrap('gbScene', counted)
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def M(i): return [K(30), P(i)]
def phi(z): return .5 * (1 + math.erf(z / 2 ** .5))
def binom(R, p, k): return math.comb(R, k) * p ** k * (1 - p) ** (R - k)
def ptxt(p):
    for d in range(1, 5):
        if abs(p * 10 ** d - round(p * 10 ** d)) < 1e-6: return '%.*f' % (d, p)
    return '%.4f' % p
print('1. The board: every number again from the counts, and the sentence at the top')
def board(name, r, i=-1, ovl=1):
    if bad(r): return C.ok(name, False, bad(r))
    g = r.G; T = [mi(t) for t in txt(r, pages(r)[i])]; R, p, n, c = int(g['GBR']), float(g['GBP']), int(g['GBN']), [int(x) for x in g['GBCNT']]; q = []
    def want(s): s = mi(s); s in T or q.append(s)
    sm = sum(k * x for k, x in enumerate(c)); 
    if len(c) != R + 1 or sum(c) != n or sm != g['GBSUM'] or sum(k * k * x for k, x in enumerate(c)) != g['GBSQ']: q.append(('counts', c, n))
    peg = g['GB_PEG']
    for a in range(R):
        if sum(int(peg[a][b]) for b in range(a + 1)) != n: q.append(('row', a + 1))
    if n and [int(peg[R - 1][b]) for b in range(R)] and sum((b) * int(peg[R - 1][b]) for b in range(R)) > sm: q.append('last row')
    want('n = ' + fx(n, 0)); want('R = %d, p = %s' % (R, ptxt(p))); want('Rp = ' + fx(R * p, 2)); want('√Rp(1-p) = ' + fx((R * p * (1 - p)) ** .5, 2))
    poor = R * p < 5 - 1e-9 or R * (1 - p) < 5 - 1e-9
    if n: m = sm / n; av = fx(m, 2)
    if ovl < 2 or not poor: want("A ball's bin is the number of times it bounces right." if not n else 'Right bounces per ball: %s on average; theory says %s.' % (av, fx(R * p, 2)))
    elif n: want('Average %s, theory %s. The normal curve may be a rough fit.' % (av, fx(R * p, 2)))
    else: want('The usual rule calls the normal curve rough here: ' + ('Rp = ' + fx(R * p, 2) if R * p < 5 else 'R(1-p) = ' + fx(R * (1 - p), 2)) + ' < 5.')
    if n > 1: want('s = ' + fx((sum(x * (k - m) ** 2 for k, x in enumerate(c)) / (n - 1)) ** .5, 2))
    return C.ok(name, not q, q or '')
board('the start: 8 rows, p = 0.5, no balls', run([])); board('100 balls (+)', run([K(50)])); board('one ball (Drop)', run([D(1)])); board('ten balls (x10)', run([D(2)]))
board('1,000 balls (menu)', run(M(4), seed=4)); board('12 rows, p = 0.3333, 100 balls', run(M(6) + [F(12)] + M(7) + [F(.3333), K(50)]))
board('3 rows, p = 0.95, 100 balls', run(M(6) + [F(3)] + M(7) + [F(.95), K(50)])); board('the normal curve on, no balls', run(M(8)), ovl=2); board('the normal curve on, 200 balls', run(M(8) + [K(50), K(50)]), ovl=2)
board('11 rows, the normal curve on: the rule holds, so no warning', run(M(8) + M(6) + [F(11), K(50)]), ovl=2); board('p = 0.9 with 12 rows: R(1-p) is the small one', run(M(8) + M(6) + [F(12)] + M(7) + [F(.9)]), ovl=2)
r = run([K(50)] * 2 + M(5), tmax=60); C.ok('Fill to 5,000 with 200 on the board: 4,800 more, and the line says the board is full', not bad(r) and r.G['GBN'] == 5000 and any('4,800 balls' in t and 'board full' in t for t in last(r)), bad(r) or last(r)[-8:]); board('the full board', r, ovl=2)
print('2. A bar\'s numbers')
def bar(name, R, p, k, pre=(), n=0):
    ev = (M(6) + [F(R)] if R != 8 else []) + (M(7) + [F(p)] if p != .5 else []) + [K(50)] * n; bw = min(40, 300 // (R + 1)); x = 160 - (R + 1) * bw // 2 + k * bw + bw // 2
    r = run(ev + [TAP(x, 170), E_]); T = [mi(t) for t in txt(r, pages(r)[-2])]; f = Q(str(p)); P_ = float(binom(R, f, k)); q = []
    def want(s): s = mi(s); s in T or q.append(s)
    if bad(r): return C.ok(name, False, bad(r))
    s = (R * p * (1 - p)) ** .5; c = math.comb(R, k); poor = R * p < 5 - 1e-9 or R * (1 - p) < 5 - 1e-9; h = round(100 * P_)
    want('Bin %d (%d right bounce%s of %d)' % (k, k, 's' * (k != 1), R)); want('normal area %.1f to %.1f = %s%s' % (k - .5, k + .5, fx(phi((k + .5 - R * p) / s) - phi((k - .5 - R * p) / s), 4), ' (rough: Rp or R(1-p) < 5)' if poor else ''))
    want('C(%d,%d) = %s path%s to this bin' % (R, k, fx(c, 0), ' leads' if c == 1 else 's lead')); want('So about %d of every 100 balls should land in this bin.' % h if P_ >= .005 else 'So fewer than 1 of every 100 balls should land in this bin.')
    if not any(t.strip().startswith('= ' + fx(P_, 4)) or t.endswith('= ' + fx(P_, 4)) for t in T): q.append(fx(P_, 4))
    if n: want('observed: %d of %d = %s' % (r.G['GBCNT'][k], 100 * n, fx(r.G['GBCNT'][k] / 100 / n, 3))); want('expected count n P(k) = ' + fx(100 * n * P_, 1))
    return C.ok(name, not q, (q, T) if q else '')
for R, p, k, n in ((8, .5, 4, 1), (8, .5, 0, 0), (8, .5, 8, 2), (12, .5, 6, 1), (12, .05, 12, 1), (3, .95, 3, 1), (10, .37, 1, 0), (9, .3333, 2, 1)): bar('%d rows, p = %s, bin %d, %d balls' % (R, p, k, 100 * n), R, p, k, n=n)
r = run([TAP(160, 170), D(1), K(1), E_]); T = [t for i in pages(r) for t in txt(r, i)]; C.ok('Paths: all 70 paths to bin 4 are drawn, then back to the panel', not bad(r) and 'drawn: 70' in T and 'C(8,4) = 70 paths lead to bin 4, any key = back' in T and any(t.startswith('Bin 4') for t in txt(r, pages(r)[-2])), bad(r))
r = run([TAP(20, 170), TAP(20, 170), K(1), E_]); T = [t for i in pages(r) for t in txt(r, i)]; C.ok('a tap on a bar at the edge: 1 path, not 1 paths', not bad(r) and 'C(8,0) = 1 path leads to bin 0, any key = back' in T, bad(r))
r = run(M(6) + [F(12), TAP(20, 170), D(1), K(1), E_]); T = [t for i in pages(r) for t in txt(r, i)]; C.ok('12 rows: the limit is named, not "too many" for one path', not bad(r) and 'Paths are drawn for up to 8 rows; here C(12,0) = 1.' in T and not any('too many' in t for t in T), bad(r))
print('3. The Poisson page')
def pois(name, R, p, k, keys, dec=False):
    r = run((M(6) + [F(R)] if R != 8 else []) + (M(7) + [F(p)] if p != .5 else []) + M(14) + keys + [E_]); T = [mi(t) for t in txt(r, pages(r)[-2])]
    if bad(r): return C.ok(name, False, bad(r))
    m = R * p; v = [binom(j * R, p / j, k) if k <= j * R else 0 for j in (1, 4, 16)] + [m ** k * math.exp(-m) / math.factorial(k)]; q = [fx(x, 4) for x in v if not {fx(x, 4), fx(x - 1e-9, 4)} & set(T)]; d = abs(v[2] - v[3])
    if not dec: s = 'With %s rows the binomial and the Poisson %s.' % (fx(16 * R, 0), 'agree to 4 decimals' if d < .00005 else 'differ by ' + fx(d, 4)); s in T or q.append(s)
    if dec and not ('the limit is the Poisson formula all the same:' in T and not any('no exact limit' in t for t in T)): q.append('limit')
    if not any(t.endswith('= ' + fx(v[3], 4)) or '= ' + fx(v[3], 4) + ' (Poisson)' in t for t in T): q.append('formula')
    return C.ok(name, not q, (q, T) if q else '')
pois('8 rows, p = 0.5: opens at k = 4', 8, .5, 4, []); pois('k + 1 three times', 8, .5, 7, [D(2), K(8), K(8)]); pois('k - 1 past 0', 8, .5, 0, [D(1)] + [K(7)] * 5); pois('12 rows, p = 0.05', 12, .05, 0, []); pois('3 rows, p = 0.95, k = 5 is beyond 3 rows', 3, .95, 5, [K(8)] * 3)
pois('p = 0.3333: the limit exists, and the page says so', 8, .3333, 2, [], True)
r = run(M(7) + [F(.3333)] + M(14) + [E_]); C.ok('its mean is shown whole: 2.6664', any('stays 2.6664.' in t for t in txt(r, pages(r)[-2])), bad(r))
r = run(M(14) + [TAP(300, 100), TAP(200, 30), E_]); C.ok('a tap picks a bar; a tap beside the chart does nothing', not bad(r) and r.G['GBPSK'] == 11, (bad(r), r.G['GBPSK']))
print('4. The arrows stop at their limits, and keep the balls')
def step(name, ev, key, msg, R, p):
    r = run(ev + [K(50), key]); C.ok(name, not bad(r) and msg in last(r) and r.G['GBN'] == 100 and r.G['GBR'] == R and abs(r.G['GBP'] - p) < 1e-9, bad(r) or (last(r)[-7:], r.G['GBN']))
step('Up at 12 rows', M(6) + [F(12)], K(2), '12 rows is the most: nothing changed', 12, .5); step('Down at 3 rows', M(6) + [F(3)], K(12), '3 rows is the fewest: nothing changed', 3, .5)
step('Left at 0.05', M(7) + [F(.05)], K(7), 'p = 0.05 is the smallest here: nothing changed', 8, .05); step('Right at 0.95', M(7) + [F(.95)], K(8), 'p = 0.95 is the largest here: nothing changed', 8, .95)
for k, m, g in ((K(2), '9 rows: the counts were cleared (new board)', (9, .5)), (K(12), '7 rows: the counts were cleared (new board)', (7, .5)), (K(7), 'p = 0.45: the counts were cleared (new board)', (8, .45)), (K(8), 'p = 0.55: the counts were cleared (new board)', (8, .55))):
    r = run([K(50), k]); C.ok(m, not bad(r) and m in last(r) and r.G['GBN'] == 0 and (r.G['GBR'], round(r.G['GBP'], 9)) == g, bad(r))
r = run(M(7) + [F(.07), K(7)]); C.ok('Left from 0.07 goes to 0.05, not below', abs(r.G['GBP'] - .05) < 1e-9 and 'p = 0.05: the counts were cleared (new board)' in last(r), bad(r))
print('5. Forms: refused with the limits, and the form comes back with what was typed')
for i, v, w in ((6, 2, 'R must be a whole number from 3 to 12.'), (6, 13, 'R must be a whole number from 3 to 12.'), (6, 4.5, 'R must be a whole number from 3 to 12.'), (6, -8, 'R must be a whole number from 3 to 12.'), (7, 0, 'p must be from 0.05 to 0.95.'), (7, 1, 'p must be from 0.05 to 0.95.'), (7, .04, 'p must be from 0.05 to 0.95.'), (7, 1.5, 'p must be from 0.05 to 0.95.')):
    r = run([K(50)] + M(i) + [F(v), ('form', [None]), CANCEL]); C.ok('%s typed %s: refused; the form comes back with it, so OK is refused again; the balls stay' % ('R' if i == 6 else 'p', v), not bad(r) and len(r.msgs) == 2 and all(m.startswith(w) for m in r.msgs) and r.G['GBN'] == 100, (bad(r), r.msgs))
for i, v in ((6, 3), (6, 12), (7, .05), (7, .95)): r = run(M(i) + [F(v)]); C.ok('%s = %s is taken' % ('R' if i == 6 else 'p', v), not bad(r) and not r.msgs and abs(r.G['GBR' if i == 6 else 'GBP'] - v) < 1e-9, bad(r))
r = run([K(50)] + M(6) + [F(8)] + M(7) + [F(.5)]); C.ok('the same R and p again: the balls stay', r.G['GBN'] == 100, bad(r)); r = run(M(6) + [('form', [[1, 2]])]); C.ok('a list is not taken by the number field', not r.err and r.G['GBR'] == 8, r.err)
print('6. Keys')
L2 = Lab('programs/GaltonBoard_beta_ver04.txt', 'GALTONBOARD', quiet=('gbDropAnim',)); PO = []; L2.wrap('gbPour', lambda f, *a: PO.append(a) or 0)
r = L2.run([K(1), K(47), K(42), D(4), D(2), E_], tmax=30); C.ok('0 pours (key 47), the 1 key does not; Pour and x10 as before', not bad(r) and PO == [(2, 0), (2, 0), (3, 10)], (bad(r), PO))
r = run([K(33), K(42), TAP(5, 100), K(33)]); C.ok('keys and taps without a job draw nothing', not bad(r) and DR['n'] == 1, (bad(r), DR))
L.p.withstale = True
r = run([K(50)] + M(6) + [F(9)] + M(8)); C.ok('a key still down after a form or the menu does nothing on the board', not bad(r) and r.G['GBR'] == 9 and r.G['GBN'] == 0 and r.G['GBOVL'] == 2, (bad(r), r.G['GBR'], r.G['GBN']))
L.p.withstale = False
r = run([K(50)]); C.ok('leaving hands the board to Home', r.ret == 'Galton Board: 100 balls, R = 8, p = 0.5; bins in GB_CNT, pegs in GB_PEG' and list(r.G['GB_CNT']) == list(r.G['GBCNT']) and r.G['GB_N'] == 100, r.ret)
r = run([K(50)] + M(12)); C.ok('D1 and D2 get the bins and the counts', list(r.H.get('D1', r.G.get('D1', []))) == list(range(9)) and list(r.H.get('D2', r.G.get('D2', []))) == list(r.G['GBCNT']), (bad(r), r.H))
print('7. Counts inside bars stand clear of the squares')
def clear(name, r):
    q = []; g = r.G; E = g['GBEY']
    for b, y in enumerate(g['GBLBY']):
        if y >= 0 and not (E[b] + 2 < y or E[b] - 2 > y + 9) : q.append((b, y, E[b]))
    C.ok(name, not bad(r) and not q, bad(r) or q or '')
for s in (1, 2, 3): clear('100 balls, seed %d' % s, run([K(50)], seed=s))
clear('200 balls with the normal curve', run(M(8) + [K(50), K(50)])); clear('1,000 balls at p = 0.2', run(M(7) + [F(.2)] + M(4)))
print('8. Help, the opening page and the layout')
r = run(M(15) + [K(1)] * 6); H = [txt(r, i) for i in pages(r) if any('help' in t for t in txt(r, i))]; C.ok('six help pages, in order', not bad(r) and [h[0].split(':')[0] for h in H] == ['GaltonBoard help %d/6' % i for i in range(1, 7)], (bad(r), [h[0] for h in H]))
A = ' '.join(t for h in H for t in h)
for w in ('n: how many balls', 's: their standard deviation', 'Rp: the average', 'P(k): the probability', 'C(R,k): how many paths', 'continuity correction', 'k! is 1 times 2', '3 to 12 rows', '5,000 at most', 'Francis Galton', 'beta ver04'): C.ok('help explains: ' + w, w in A)
r = run([TAP(160, 170), D(5), E_, E_]); C.ok("Help from a bar's numbers opens page 4", 'help 4/6' in ' '.join(txt(r, pages(r)[-3])), bad(r)); r = run(M(14) + [D(5), E_, E_]); C.ok('Help from the Poisson page opens page 5', any('help 5/6' in t for t in txt(r, pages(r)[-3])), bad(r))
import kit_python as KP
for p in (.5, .3):
    O_ = [KP.run(KP.block(KP.newest('GaltonBoard')), {'GB_R': 8, 'GB_P': p, 'GB_PYN': 20000}, t)[0]['GB_PYO'] for t in (70001, 70002, 950000, 70001)]; bins = [[o[36 + k + 1] for k in range(9)] for o in O_]; mu = [sum(k * x for k, x in enumerate(b)) / 20000 for b in bins]
    C.ok('since beta ver04 "Drop 100,000" starts from the clock, p = %s: another time gives another board, 20,000 balls on each, average near %s' % (p, 8 * p), O_[0] != O_[1] != O_[2] != O_[0] and O_[0] == O_[3] and all(sum(b) == 20000 for b in bins) and all(abs(m - 8 * p) < .05 for m in mu), mu)
r = L.run([K(1), E_], tmax=20); T = txt(r, 0); C.ok('the opening page: what to do first, and the version', any(t.startswith('What to do:') for t in T) and 'GaltonBoard beta ver04' in T, T)
C.ok('no line is cut and no text runs into another on any screen of this test', not L.lay, L.lay)
s = open(REPO + 'programs/GaltonBoard_beta_ver04.txt', encoding='utf-8').read(); C.ok('MicroPython rounds what it reads', 'ppl("GB_R")) + 0.5)' in s and 'ppl("GB_PYN")) + 0.5)' in s)
C.end()
