"""test_CICatcher.py -- the four-point standard (verify/standard/README.md) for CICatcher. Reference: every interval worked out again from the sample's own values, exact binomial sums, and the tolerance factor by a fine sum, written here apart from the program (compared with R in verify/round115/check.R)."""
from kit_number import *
from kit_dist import *
import functools
P = lambda n: ('pick', n); L = Lab('programs/CICatcher_beta_ver10.txt', 'CICATCHER'); D = S; DR = {}
L.wrap('cqDraw', lambda f, *a: DR.__setitem__('d', DR.get('d', 0) + 1) or f(*a))
def run(ev, end=(K(4),), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
bad = lambda r: (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
cl = lambda T: [s.replace('\u2212', '-') for s in T]
N = lambda z: math.erfc(-z / 2 ** .5) / 2; near = lambda s, x, d: abs(float(s.replace(',', '')) - x) <= .5001 * 10 ** -d + 1e-9 * abs(x)
Zq = functools.lru_cache(None)(lambda q: crit(4, 1 - q)); Tq = functools.lru_cache(None)(lambda q, v: crit(1, 1 - q, v))
B = lambda n, p, k: math.comb(n, k) * p ** k * (1 - p) ** (n - k)
@functools.lru_cache(None)
def cp(k, n, a):
    def sol(f):
        lo, hi = 0., 1.
        for _ in range(70): m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) else (lo, m)
        return lo
    return (0. if k == 0 else sol(lambda p: math.fsum(B(n, p, j) for j in range(k, n + 1)) < a), 1. if k == n else sol(lambda p: math.fsum(B(n, p, j) for j in range(0, k + 1)) > a))
def rho(d, P_):
    lo, hi = d, d + 9
    for _ in range(50): m = (lo + hi) / 2; lo, hi = (m, hi) if N(d + m) - N(d - m) < P_ else (lo, m)
    return lo
@functools.lru_cache(None)
def tolk(n, P_, g):
    "the exact factor k: P(the interval holds P_ of a normal population) = g"
    M = 80; h = 7 / M; T = [(i * h, (1 if i in (0, M) else 4 if i % 2 else 2) * h / 3 * 2 * math.exp(-(i * h) ** 2 / 2) / (2 * math.pi) ** .5) for i in range(M + 1)]; R = [rho(t / n ** .5, P_) for t, _ in T]
    f = lambda k: math.fsum(w * gq(n - 1, (n - 1) * (r / k) ** 2) for (_, w), r in zip(T, R)); lo, hi = .5, 2.
    while f(hi) < g: hi *= 2
    for _ in range(36): m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) < g else (lo, m)
    return lo
TY = {1: 'z', 2: 't', 3: 'Wald', 4: 'Wilson', 5: 'Exact'}
def ends(ty, e, s, n, L_, sg, tol=0):
    if tol: k = tolk(n, tol, L_); return e - k * s, e + k * s
    q = (1 + L_) / 2
    if ty == 1: h = Zq(q) * sg / n ** .5
    elif ty == 2: h = Tq(q, n - 1) * s / n ** .5
    elif ty == 3: h = Zq(q) * (e * (1 - e) / n) ** .5
    elif ty == 5: return cp(round(e * n), n, round((1 - L_) / 2, 10))
    else: z = Zq(q); D_ = 1 + z * z / n; c = (e + z * z / 2 / n) / D_; h = z * (e * (1 - e) / n + z * z / 4 / n / n) ** .5 / D_; return c - h, c + h
    return e - h, e + h
def setup(ty, tr, sg, n, lv, tol=0): return [P(6), P({.9: 1, .95: 2, .99: 3}[tol])] + [F(tr, sg, n, lv)] if tol else [P(ty), F(tr, sg, n, lv) if ty <= 2 else F(tr, n, lv)]
def pc(a, b): return '--' if b == 0 else '< 0.1' if 0 < a / b < .0005 else '> 99.9' if .9995 <= a / b < 1 else fx(100 * a / b, 1)
def look(name, r, ty, tr, sg, n, lv, tol=0, i=-1):
    "the whole state against the sample's own values, and the lines of the screen"
    if bad(r): return C.ok(name, False, bad(r))
    G = r.G; T = cl(txt(r, i)); vis = G['CQVIS']; L_ = G['CQL'] / 1000; e = []; hit = 0; al = lv
    if abs(L_ - al) > 1e-9: e.append(('level', L_, al))
    for s in range(vis):
        x = G['CQRAW'][s * n:(s + 1) * n]; m = math.fsum(x) / n; sd = (math.fsum((v - m) ** 2 for v in x) / (n - 1)) ** .5
        if abs(m - G['CQEST'][s]) > 1e-8 * (1 + abs(m)) or (ty <= 2 and abs(sd - G['CQSD'][s]) > 1e-8 * (1 + sd)): e.append(('sample', s))
        a, b = ends(ty, m, sd, n, L_, sg, tol)
        if tol: h = N((b - tr) / sg) - N((a - tr) / sg); ok = h >= tol; close = abs(h - tol) < 1e-7
        else: ok = a <= tr <= b; close = min(abs(a - tr), abs(b - tr)) < 1e-9
        ok2 = G['CQCAT'][s] <= G['CQL']; hit += ok2
        if ok != ok2 and not close: e.append(('caught', s, a, b, ok2))
    if vis and sum(G['CQHIST']) != G['CQTOT'] or G['CQHIT'] != sum(G['CQHIST'][:G['CQL'] - 499]): e.append('the tally')
    if vis == G['CQTOT'] and hit != G['CQHIT']: e.append('hits')
    if vis:
        w = [('' if tol else 'hits: ') + '%d of %d' % (hit, vis) + (' hold it (' if tol else ' (') + pc(hit, vis) + ' %),', 'all %s: %s %%' % ('{:,}'.format(G['CQTOT']), pc(G['CQHIT'], G['CQTOT'])), 'target %s %%' % (fx(100 * L_, 0) if G['CQL'] % 10 == 0 else fx(100 * L_, 1))]; e += [x for x in w if x not in T]
        if abs(G['CQ_COVER'] - G['CQHIT'] / G['CQTOT']) > 1e-9: e.append('CQ_COVER')
    if G['CQSEL'] == 0:
        nd = ('%d' % (G['CQL'] // 10), ' in 100') if G['CQL'] % 10 == 0 else ('%d' % G['CQL'], ' in 1,000'); w = 'Batting average: about %s hits%s. A hit holds %d %% or more.' % (nd + (round(100 * tol),)) if tol else ('Target batting average: %s hits%s, but Wald often falls short.' if ty == 3 else 'Batting average: about %s hits%s, averaged over every p.' if ty == 4 else 'Batting average: at least %s hits (blue)%s, whatever p is.' if ty == 5 else 'Batting average: in the long run, about %s hits (blue)%s.') % nd; e += [] if w in T else [w]
    else:
        s = G['CQSEL'] - 1; m, sd = G['CQEST'][s], G['CQSD'][s]; a, b = ends(ty, m, sd, n, L_, sg, tol); d = G['CQVDEC']; t = next((x for x in T if x.startswith('mean ') or x.startswith('proportion ')), ''); q = re.fullmatch(r'(?:mean (\S+)(?:, SD (\S+))?|proportion (\d+)/(\d+) = (\S+)): (\S+) to (\S+), (.*)', t)
        if not q: e.append(('panel', T[-9:]))
        else:
            if not near(q[1] or q[5], m, d) or (q[2] and not near(q[2], sd, d)) or not near(q[6], a, d) or not near(q[7], b, d) or (q[3] and (int(q[3]), int(q[4])) != (round(m * n), n)): e.append((t, m, sd, a, b))
            ok = G['CQCAT'][s] <= G['CQL']
            if tol: h = 100 * (N((b - tr) / sg) - N((a - tr) / sg)); v = re.fullmatch(r'holds (> )?(\S+) %', q[8]); e += [] if v and (h >= 99.95 - 1e-9 if v[1] else near(v[2], h, len((v[2] + '.').split('.')[1]))) and (v[1] or (float(v[2]) >= 100 * tol) == ok or abs(h - 100 * tol) < .06) else [(q[8], h)]
            elif ok != (q[8] == 'a hit') or (not ok and not near(q[8].split()[-1], max(a - tr, tr - b), len((q[8] + '.').split('.')[1]))): e.append((q[8], a, b))
    return C.ok(name, not e, e[:3])
print('1. Every kind of interval, every line on the screen')
R = random.Random(1152); CS = [(1, 100, 15, 10, .95, 0), (2, 100, 15, 10, .95, 0), (3, .1, 0, 20, .95, 0), (4, .1, 0, 20, .95, 0), (5, .1, 0, 20, .95, 0), (2, 100, 15, 10, .95, .9), (2, 0, 1, 2, .99, .95), (2, -9999.12, 999.123, 7, .999, .99), (2, 50, .001, 100, .5, 0), (5, .99, 0, 5, .8, 0), (3, .5, 0, 100, .9, 0), (4, .01, 0, 5, .99, 0), (1, 0, 1000, 3, .75, 0)]
for ty, tr, sg, n, lv, tol in CS:
    nm = ('tolerance %s' % tol if tol else TY[ty]) + ', truth %s, n = %d, level %s' % (tr, n, lv); A = setup(ty, tr, sg, n, lv, tol); look(nm + ': no line yet', run(A), ty, tr, sg, n, lv, tol); look(nm + ': +50', run(A + [D(3)]), ty, tr, sg, n, lv, tol)
    q = R.randint(1, 50); look(nm + ': +50, +10 and a picked line', run(A + [D(3), D(2)] + [K(8)] * min(q, 12)), ty, tr, sg, n, lv, tol)
for up_ in (3, 6): L1 = min(1000, 950 + 10 * up_); L1 = {980: .98, 1000: .999}.get(L1, .999); look('t: Up %d times' % up_, run(setup(2, 100, 15, 10, .95) + [D(3)] + [K(2)] * up_ + [K(8)]), 2, 100, 15, 10, L1)
look('Exact: Down 5 times', run(setup(5, .1, 0, 20, .95) + [D(3)] + [K(12)] * 5 + [K(8)]), 5, .1, 0, 20, .9); look('tolerance: Conf 99 %', run(setup(2, 100, 15, 10, .95, .9) + [D(3), D(4), P(4), K(8)]), 2, 100, 15, 10, .99, .9)
for k in range(4): look('+1 with few lines, %d' % (k + 1), run(setup(2, 100, 15, 5, .8) + [D(1)] * (k + 1)), 2, 100, 15, 5, .8)
n9 = DR.get('d'); r = run(setup(2, 100, 15, 10, .95) + [D(3)]); a0 = DR['d']; r = run(setup(2, 100, 15, 10, .95) + [D(3), D(1)]); C.ok('+1 with 50 lines draws 4 frames, not 9', not bad(r) and DR['d'] - a0 == 4, (DR['d'], a0)); look('and is right', r, 2, 100, 15, 10, .95); r = run(setup(2, 100, 15, 10, .95) + [K(45)]); C.ok('the first +1 has all 9 frames', DR['d'] == 10, DR)
print('2. The numbers on the help pages')
cov = lambda f, p, n, lv: math.fsum(B(n, p, k) for k in range(n + 1) if (lambda a, b: a <= p <= b)(*ends(f, k / n, 0, n, lv, 0)))
H = [cl(txt(r, i)) for r in [run(setup(1, 100, 15, 10, .95) + [D(6), P(3)] + [K(1)] * 8)] for i in pages(r)]; H = [' '.join(x) for x in H if any(s.startswith('CICatcher help') for s in x)]; C.ok('eight pages', len(H) == 8 and all('help %d/8' % (i + 1) in h for i, h in enumerate(H)), len(H))
C.ok('t(9) = 2.262, z = 1.960', 't(9) = 2.262 against z = 1.960' in H[1] and fx(Tq(.975, 9), 3) == '2.262' and fx(Zq(.975), 3) == '1.960'); C.ok('z with s at n = 10 captures 91.8 %', 'would capture only 91.8 %' in H[1] and fx(100 * (1 - 2 * up(1, Zq(.975), 9)), 1) == '91.8')
C.ok('Wald 87.6, 12.2, 93.2; Wilson 95.7', all(x in H[2] for x in ('87.6 %', '12.2 %', '95.7 %', '93.2 %')) and [fx(100 * v, 1) for v in (cov(3, .1, 20, .95), .9 ** 20, cov(4, .1, 20, .95), cov(3, .1, 100, .95))] == ['87.6', '12.2', '95.7', '93.2'], [cov(3, .1, 20, .95), cov(4, .1, 20, .95), cov(3, .1, 100, .95)])
C.ok('Exact 98.9 and 95.7; 0.168', all(x in H[3] for x in ('98.9 %', '80 % or 90 % it still captures 95.7 %', '0.168')) and [fx(100 * cov(5, .1, 20, v), 1) for v in (.95, .9, .8)] == ['98.9', '95.7', '95.7'] and fx(1 - .025 ** .05, 3) == '0.168', [cov(5, .1, 20, v) for v in (.95, .9, .8)])
W = [cp(k, 20, .025) for k in range(21)]; w = min(math.fsum(B(20, p, k) for k in range(21) if W[k][0] <= p <= W[k][1]) for e in W for x in e for p in (x - 1e-9, x + 1e-9) if 0 < p < 1); C.ok('Exact, n = 20: the worst case over every p is 95.8 %', 'every p is 95.8 %' in H[3] and fx(100 * w, 1) == '95.8', w)
C.ok('k = 2.856 at n = 10, 95 %, 90 % of the population', 'k = 2.856' in H[4] and fx(tolk(10, .9, .95), 3) == '2.856' and 'z = 1.645' in H[4] and fx(Zq(.95), 3) == '1.645', tolk(10, .9, .95)); a, b = ends(3, .38, 0, 100, .95, 0); C.ok('the survey: 28.5 % to 47.5 %', 'from 28.5 % to 47.5 %' in H[5] and (fx(100 * a, 1), fx(100 * b, 1)) == ('28.5', '47.5'), (a, b))
C.ok('the pages say what x-bar, s, p-hat, SE and alpha are, and name the sources', "the sample's mean.  s: its SD." in H[1] and "the sample's proportion of yes.  SE: the standard error." in H[2] and '= 1 - the level: 0.05 at 95 %.' in H[3] and all(x in H[7] for x in ('Student (1908)', 'Wilson (1927)', 'Clopper and Pearson (1934)', 'Wald and Wolfowitz (1946)', 'Howe (1969)')))
for t in (.9, .95, .99): r = run(setup(2, 100, 15, 10, .95, t) + [D(6), P(3)] + [K(1)] * 4 + [K(4)]); C.ok('help 5 of a %d %% run says %d %%' % (100 * t, 100 * t), not bad(r) and has(r, 'The green band is the middle %d %% of the population.' % round(100 * t), 'line holds at least %d %% of the population' % round(100 * t), 'whose line holds its %d %%. The \'all\' rate' % round(100 * t)), bad(r))
print('3. Unusual entries')
def ref(name, ty, b, good, word): r = run([P(ty), F(*b), F(*good)]); x = run([P(ty), F(*b), CANCEL], end=()); C.ok(name + ': refused in words, and the form comes back', not r.err and not r.left and len(r.msgs) == 1 and word in cl(r.msgs)[0] and not x.err and not x.left and x.ret == 'CICatcher: no interval chosen', (r.err, r.left, r.msgs, x.ret))
G1 = (100, 15, 10, .95); G3 = (.1, 20, .95)
for nm, b, w in (('mean 1E99', (1e99, 15, 10, .95), '-10,000 to 10,000'), ('SD 0', (100, 0, 10, .95), 'greater than 0'), ('SD -1', (100, -1, 10, .95), 'greater than 0'), ('SD 1,001', (100, 1001, 10, .95), 'at most 1,000'), ('SD 1E-300', (100, 1e-300, 10, .95), 'too small'), ('n = 1', (100, 15, 1, .95), '2 to 100'), ('n = 2.5', (100, 15, 2.5, .95), '2 to 100'), ('n = 101', (100, 15, 101, .95), '2 to 100'), ('level 0.4', (100, 15, 10, .4), '0.50 to 0.999'), ('level 100', (100, 15, 10, 100), '0.50 to 0.999'), ('level -1', (100, 15, 10, -1), '0.50 to 0.999')): ref(nm, 2, b, G1, w)
for nm, b, w in (('p = 0', (0, 20, .95), '0.01 to 0.99'), ('p = 1.5', (1.5, 20, .95), '0.01 to 0.99'), ('n = 4', (.1, 4, .95), '5 to 100'), ('n = 1E9', (.1, 1e9, .95), '5 to 100')): ref('a proportion, ' + nm, 5, b, G3, w)
look('95 typed for 0.95', run([P(1), F(100, 15, 10, 95), D(3)]), 1, 100, 15, 10, .95); r = run([P(1), F([1, 2], 15, 10, .95)]); C.ok('a list in a number field is not taken', not r.err and r.msgs[:1] == ['(field refused a list)'], (r.err, r.msgs))
for v in (0, 1, 2.5, 101, -5, 1e99): r = run(setup(1, 100, 15, 10, .95) + [D(5), F(v), F(20), D(3)]); C.ok('the form for n: %s is refused, and comes back' % v, not r.err and not r.left and len(r.msgs) == 1 and '2 to 100' in r.msgs[0] and r.G['CQN'] == 20, (r.err, r.msgs))
r = run([P(1), F(10000, .0009, 5, .95), D(5), F(100), F(10)]); C.ok('n that makes the spread too small for the digits is refused', not r.err and not r.left and len(r.msgs) >= 1 and all('too small' in m for m in r.msgs), (r.err, r.left, r.msgs))
r = run([P(0)], end=()); C.ok('no interval chosen, in words', not bad(r) and r.ret == 'CICatcher: no interval chosen', r.ret); r = run([P(6), P(0)], end=()); C.ok('nor for a tolerance interval', not bad(r) and r.ret == 'CICatcher: no interval chosen', r.ret)
for nm, ev in (('Conf', [D(4), P(0)]), ('n', [D(5), CANCEL]), ('the menu', [D(6), P(0)]), ('a new setup', [D(6), P(1), P(0)])): r = run(setup(1, 100, 15, 10, .95) + [D(3)] + ev); C.ok('Esc or Cancel on %s changes nothing' % nm, not bad(r) and r.G['CQTOT'] == 50, bad(r))
print('4. Keys, taps and pages')
A = setup(2, 100, 15, 10, .95); r = run(A + [D(3)]); n0 = DR['d']; r = run(A + [D(3), K(33), TAP(100, 5), K(33), TAP(300, 205)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR['d'] == n0, (DR['d'], n0)); r = run(A + [D(3)] + [K(2)] * 6); n1 = DR['d']; r = run(A + [D(3)] + [K(2)] * 9); C.ok('nor does Up at 99.9 %', DR['d'] == n1 or DR['d'] - n1 <= 1, (DR['d'], n1))
r = run(A + [D(3), TAP(150, 60)]); look('a tap on a line picks it', r, 2, 100, 15, 10, .95); C.ok('its row', r.G['CQSEL'] == 50 - 10, r.G['CQSEL']); r = run(A + [D(3), TAP(150, 60), K(33), TAP(150, 205)]); C.ok('a tap on the panel closes it', not bad(r) and r.G['CQSEL'] == 0, r.G['CQSEL']); r = run(A + [D(3), TAP(315, 40)]); C.ok('a tap on the right edge sets the level', not bad(r) and r.G['CQL'] > 990, r.G['CQL'])
r = run(A + [D(3), D(6), P(2)]); C.ok('Reset empties the counts', not bad(r) and r.G['CQTOT'] == 0 and any('No intervals yet' in t for t in last(r)), bad(r)); r = run(A + [D(6), P(4)], end=()); C.ok('Quit with nothing drawn', r.ret.startswith('CICatcher: no intervals drawn'), r.ret); r = run(A + [D(3), D(6), P(4)], end=()); C.ok('Quit gives the count', re.fullmatch(r'CICatcher: \d+ of 50 lines were hits \([\d.]+ %\) at 95 %, t, \u03bc = 100, \u03c3 = 15, n = 10; see CQ_COVER', r.ret) is not None, r.ret); T = txt(run(A), 0); C.ok('the opening page: the version and what to do first', 'beta ver10' in T and 'Then tap the +50 button to draw 50 samples.' in ' '.join(T), T)
r = run(setup(5, .01, 0, 5, .95) + [D(3)] + [K(8)]); look('Exact, a line with 0 yes: its numbers', r, 5, .01, 0, 5, .95)
L.p.withstale = True; r = run(A + [D(5), F(20), D(2)]); C.ok('keys still down after a form do no harm', not r.err and not r.left, (r.err, r.left)); L.p.withstale = False
print('Round 127: the small faults of the Virtual Calculator check')
V_ = lambda r, i=-1: visible(r.screens[pages(r)[i]][1])
for ty, w in ((3, 'Target batting average: 95 hits in 100, but Wald often falls short.'), (4, 'Batting average: about 95 hits in 100, averaged over every p.'), (5, 'Batting average: at least 95 hits (blue) in 100, whatever p is.')):
    r = run(setup(ty, .1, 0, 20, .95) + [D(3)]); C.ok(TY[ty] + ': its own batting average', not bad(r) and w in last(r), last(r)[-6:])
layout(L); C.end()
