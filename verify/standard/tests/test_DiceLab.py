"""test_DiceLab.py: DiceLab beta ver06 against points 1 to 3 of verify/standard/README.md.
Independent numbers: every outcome of n rolls counted exactly (multinomial), and the closed form of the chi-square tail with 5 df:
P(X > x) = erfc(sqrt(x/2)) + sqrt(2x/pi) e^(-x/2) (1 + x/3)   (R: pchisq(5, 5, lower = FALSE) = 0.41588, pchisq(11.0705, 5, lower = FALSE) = 0.05)."""
from kit_lab import *
from collections import Counter
L = Lab('programs/DiceLab_beta_ver07.txt', 'DICELAB', quiet=('dzManyRun',))
q5 = lambda x: math.erfc(math.sqrt(x / 2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2) * (1 + x / 3)
C.ok('the reference itself: p of 5 and 11.0705 with 5 df as in R', abs(q5(5) - .4158802) < 1e-6 and abs(q5(11.0705) - .05) < 1e-6)
chi = lambda c: sum((a - sum(c) / 6) ** 2 for a in c) * 6 / sum(c)
E1 = [K(30)]; MANY = E1 + [S(6), P(4)]; OUT = [K(4), K(4)]
rolls = []
L.wrap('dzRoll', lambda f, *a: (rolls.append((a, f(*a))), rolls[-1][1])[1])
# ---- the form for many dice: every end, one step past it, 0, negative, decimals, a list, Cancel ----
st = lambda r: (r.G['DZMK'], r.G['DZMA'], r.G['DZMR'])
rg = ('from 6 to 300', 'whole'), ('from 0.001 to 0.2',), ('from 20 to 100', 'whole')
refusals(L, 'Many dice', MANY + [S(2)], [60, .05, 50], {0: ([5, 301, 0, -6, 60.5, 1000000, 0.0001], rg[0]), 1: ([.0009, .2001, 0, -.05, 1, 5, 1000000], rg[1]), 2: ([19, 101, 0, -20, 20.5, 1000000], rg[2])}, '', st, OUT)
def manyok(form, seed=1, q=None):
    pre = E1 + ([S(6), P(5), P(q), F(0)] if q else []); del rolls[:]
    r = L.run(pre + [S(6), P(4), S(2), F(*form)] + OUT, seed=seed); n, al, m = [b if a is None else a for a, b in zip(form, (60, .05, 50))]
    k = [b for b in rolls][-2 * n * m:]; ac = ca = 0       # the rolls of the page: for each die pair n fair and then n loaded
    for i in range(m):
        for j in (0, 1):
            c = Counter(x for _, x in k[(2 * i + j) * n:(2 * i + j + 1) * n]); p = q5(chi([c[z] for z in range(1, 7)]) or 1e-300)
            if p < al: ac += j == 0; ca += j == 1
    t = txt(r, pages(r)[-2]); want = ['%d of %d (%.1f%%)' % (z, m, 100 * z / m) for z in (ac, ca, m - ca)]
    good = not r.err and not r.msgs and all(any(w in s for s in t if s.startswith(h)) for w, h in zip(want, ('Fair dice accused', 'Loaded dice caught', 'Loaded dice missed'))) and 'n = %d rolls' % n in t[0]
    return good, t, want
for form in ((6, .05, 50), (300, .05, 20), (60, .001, 50), (60, .2, 50), (60, .05, 20), (60, .05, 100), (6, .001, 20), (7, .2, 100), (20, .1, 100)):
    g, t, w = manyok(form); C.ok('Many dice %s: taken; the page counts what the rolls give' % (form,), g, (t[0], w))
for q, nm in ((1, 5), (2, 4), (3, 3)):
    g, t, w = manyok((30, .05, 100), q=q); C.ok('Many after Settings, 1 time in %d: the page names that load, and counts it right' % nm, g and any('1 time in %d.' % nm in s for s in t), w)
for a, s in ((.0125, '0.0125'), (.05, '0.050'), (.2, '0.200'), (.001, '0.001'), (.12345678, '0.12345678')):
    t = manyok((6, a, 20))[1]; C.ok('alpha typed %s is shown as typed' % a, t[0].endswith('= ' + s), t[0])
r = L.run(MANY + [CANCEL][:0] + [S(2), CANCEL] + OUT); C.ok('Cancel at that form: the same page stands', txt(r, pages(r)[2]) == txt(r, pages(r)[3]) and not r.err)
r = L.run(MANY + OUT, esc=1); t = txt(r, pages(r)[2]); C.ok('Esc at the first look: 20 dice of each kind are kept and the page says stopped', r.G['DZMP'] == 20 and any('20 dice of each kind of 50 (stopped)' in z for z in t) and not r.err, t[2])
t = L.run(E1 + [S(5)] + [K(30)] * 3 + OUT); C.ok('  and help 4/6 says so', find(t, 'once 20 dice of each kind') != [])
# ---- settings: the load, the seed ----
for v, w in ((1, 1), (9999, 9999), (0, 0)):
    r = L.run(E1 + [S(6), P(5), P(2), F(v), K(4)]); C.ok('Settings, seed %d: taken' % v, r.G['DZSEED'] == w and not r.msgs and not r.err)
refusals(L, 'Settings', E1 + [S(6), P(5), P(3)], [0], {0: ([-1, 10000, 2.5, 1000000, 0.0001], ('from 0 to 9,999', 'whole'))}, '', lambda r: (r.G['DZSEED'], r.G['DZQ'], r.G['DZN']), [K(4)])
r = L.run(E1 + [S(2), S(6), P(5), NOPICK, K(4)]); C.ok('Cancel at the load menu: the open case goes on', r.G['DZN'] == 10 and r.G['DZQ'] == 4 and not r.err)
r = L.run(E1 + [S(2), S(6), P(5), P(1), CANCEL, K(4)]); C.ok('Cancel at the seed form: load, seed and case as before', r.G['DZN'] == 10 and r.G['DZQ'] == 4 and not r.err)
r = L.run(E1 + [S(2), S(6), NOPICK, K(4)]); C.ok('Cancel at the menu: the open case goes on', r.G['DZN'] == 10 and not r.err)
def game(sd, seed): r = L.run(E1 + [S(6), P(5), P(2), F(sd), S(2), S(2), S(4), S(1), S(2), S(3), K(4)], seed=seed); return r.G['DZC'], r.G['DZPTS'], r.G['DZLD'], r.G['DZFACE']
C.ok('the same seed twice: the same dice and points; another seed: others', game(42, 1) == game(42, 2) != game(43, 1), game(42, 1)); C.ok('  the ends of the seed, 1 and 9,999, also repeat', game(1, 1) == game(1, 5) and game(9999, 1) == game(9999, 5))
# ---- rolling: 0, 1, 10, 100, the largest number of rolls; chi-square and p on the screen ----
def shown(r): t = last(r); return next((z for z in t if 'with 5 df' in z), ''), t
def right(r):
    c = r.G['DZC']; x = chi(c); p = q5(x) if x > 0 else 1; s = shown(r)[0]
    return '= %s with 5 df' % fx(x, 2) in s and s.endswith('p-value below 0.001' if p < .001 else 'p-value ' + fx(p, 3))
for ev, n in (([], 0), ([S(1)], 1), ([S(2)], 10), ([S(1)] * 29, 29), ([S(2)] * 3, 30), ([S(6), P(1)], 100), ([S(6), P(1)] * 10, 1000)):
    for sd in (1, 2):
        r = L.run(E1 + ev + [K(4)], seed=sd); t = shown(r)[1]
        C.ok('%d rolls, seed %d: the count, chi-square, p and the caution' % (n, sd), not r.err and r.G['DZN'] == n == sum(r.G['DZC']) and (n == 0 or right(r)) and (any('rough guide' in z for z in t) == (0 < n < 30)) and (n > 0 or any('No rolls yet' in z for z in t)), shown(r)[0])
r = L.run(E1 + [S(6), P(1)] * 10 + [S(1), K(4)]); C.ok('roll 1,001: refused with the limit and its reason', r.G['DZN'] == 1000 and any('At most 1,000 rolls' in z for z in last(r)), last(r)[-1])
worst = 0
for c in ([1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1000], [1] * 6, [166, 167, 167, 167, 167, 166], [2, 0, 0, 0, 0, 0], [50, 50, 50, 50, 50, 49], [17, 13, 9, 12, 8, 1]) :
    L.fresh(init='dzInit'); L.p.G['DZC'] = list(c); L.p.G['DZN'] = sum(c); L.p.G['DZLAST'] = 1; t = L.draw('dzDraw'); x = chi(c); p = q5(x) if x > 0 else 1
    s = next(z for z in t if 'with 5 df' in z); C.ok('the counts %s: chi-square and p' % c, '= %s with' % fx(x, 2) in s and s.endswith('below 0.001' if p < .001 else fx(p, 3)), s)
L.fresh(init='dzInit'); worst = max(abs(L.f('dzUpper', 5, x / 20) - q5(x / 20)) for x in range(1, 4001)); C.ok('the p-value for 4,000 chi-squares from 0.05 to 200: largest difference from the closed form', worst < 1e-12, worst); C.ok('  chi-square 0: p 1', L.f('dzUpper', 5, 0) == 1)
# ---- the call: every outcome, after 0, 1, 10 and 1,000 rolls ----
for n in (0, 1, 10, 1000):
    for ld in (0, 1):
        for v in (1, 2):
            L.fresh(init='dzInit'); L.p.G['DZLD'] = ld; k = n
            while k: L.f('dzRollN', min(k, 100)); k -= min(k, 100)
            L.f('dzCall', v); t = L.draw('dzDraw'); hit = (v == 2) == (ld == 1); pt = round((50 if hit else -50) - n / 10, 1); s = [z for z in t if z.startswith('You said')][0]; q = [z for z in t if z.startswith('Points after')][0]
            C.ok('%d rolls, a %s die called %s: %s points' % (n, ('fair', 'loaded')[ld], ('', 'fair', 'loaded')[v], pt), L.p.G['DZPTS'] == pt and ('right!' in s) == hit and 'less %s for rolls.' % fx(n / 10, 0 if n % 10 == 0 else 1) in s and mi(q) == 'Points after 1 case: %s%s.' % ('+' if pt > 0 else '', fx(pt, 0 if pt % 1 == 0 else 1)) and ('a miss' in s) == (ld == 1 and v == 1) and ('false accusation' in s) == (ld == 0 and v == 2) and ('The die was fair.' in t) == (ld == 0), s)
r = L.run(E1 + [S(3), S(6), P(1), K(4)]); C.ok('Menu, Roll 100 after the call: a note, and no roll', r.G['DZN'] == 0 and any('This case is closed' in z for z in last(r)))
r = L.run(E1 + [S(3), K(4), K(4)]); C.ok('a call without a roll: the page says so, and no longer "No rolls yet" (beta ver07)', not r.err and any('You made this call without a roll.' in z for i in range(len(r.screens)) for z in txt(r, i)) and not any('No rolls yet' in z for z in last(r)), last(r))
r = L.run(E1 + [S(2), S(6), P(2), K(4)]); C.ok('Menu, Next die in the middle of a case: the old counts are gone and a note says what became of the die', r.G['DZN'] == 0 and any('put away, not decided' in z for z in last(r)) and any('No rolls yet' in z for z in last(r)))
r = L.run(E1 + [S(6), P(3), K(4)]); C.ok('Record with no case: a sentence says what to do', 'tap Fair or Loaded' in r.msgs[0] and not r.err)
for ff, fl, lf, ll, ro in ((1, 0, 0, 0, 0), (3, 4, 0, 0, 70), (0, 0, 2, 5, 9), (333, 167, 1, 499, 12345)):
    L.fresh(init='dzInit'); g = L.p.G; g['DZFF'], g['DZFL'], g['DZLF'], g['DZLL'], g['DZROLLS'] = ff, fl, lf, ll, ro; g['DZCS'] = ff + fl + lf + ll; L.p.q = [K(4)]; t = L.draw('dzRecord'); sh = lambda k, n: 'none yet' if n == 0 else '%s of %s (%s%%)' % (fx(k, 0), fx(n, 0), fx(100 * k / n, 1))
    C.ok('Record with %s' % ((ff, fl, lf, ll),), sh(fl, ff + fl) in t and sh(lf, lf + ll) in t and any(z.endswith('on average: ' + fx(ro / g['DZCS'], 1)) for z in t), [z for z in t if '%' in z or 'none' in z])
# ---- the dice: each load's proportions over 60,000 rolls ----
for q in (5, 4, 3):
    L.fresh(seed=9, init='dzInit'); f = [L.f('dzRoll', 1, 3, q) for _ in range(60000)]; c = Counter(f); ok = abs(c[3] / 6e4 - 1 / q) < 4 * (1 / q * (1 - 1 / q) / 6e4) ** .5 and all(abs(c[k] / 6e4 - (1 - 1 / q) / 5) < .006 for k in (1, 2, 4, 5, 6)); C.ok('a die loaded 1 time in %d: its face %.4f of 60,000 rolls, the others alike' % (q, c[3] / 6e4), ok); del rolls[:]
# ---- the sentences under Many, worked out over every outcome ----
def parts(n, k, mx):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(n, mx), -1, -1):
        if a * k < n: break
        for z in parts(n - a, k - 1, a): yield (a,) + z
def ways(c, n):
    m = math.factorial(len(c)); w = math.factorial(n)
    for v in Counter(c).values(): m //= math.factorial(v)
    for a in c: w //= math.factorial(a)
    return m * w
AL = (.001, .005, .01, .05, .1, .2)
def acc(n):
    o = [0] * 6
    for c in parts(n, 6, n):
        p = q5(chi(c)) if chi(c) > 0 else 1
        for i, a in enumerate(AL): o[i] += (p < a) * ways(c, n) / 6 ** n
    return o
R = {n: acc(n) for n in (6, 7, 20, 21, 22, 23, 24, 25, 30, 40)}
C.ok('"With 20 rolls or more, about alpha of the fair dice are accused": within a quarter of alpha for 20 to 40 rolls and six alphas; not so at 7 rolls', all(abs(v / a - 1) < .25 for n, o in R.items() if n >= 20 for v, a in zip(o, AL)) and abs(R[7][3] / .05 - 1) > .6, {n: ['%.4f' % v for v in o] for n, o in R.items() if n in (7, 20, 22, 40)})
def power(n, q, al=.05):
    s = 0
    for f in range(n + 1):
        w = math.comb(n, f) * (1 / q) ** f * ((1 - 1 / q) / 5) ** (n - f)
        for c in parts(n - f, 5, n - f):
            if q5(chi((f,) + c) or 1e-300) < al: s += w * ways(c, n - f)
    return s
W = {(n, q): power(n, q) for n in (6, 7, 20, 30) for q in (5, 4, 3)}; r = L.run(MANY + OUT)
C.ok('"more rolls catch more loaded dice" (exact): false from 6 to 7 rolls, true from 20 to 30, and the line speaks of 20 rolls or more', all(W[7, q] < W[6, q] and W[30, q] > W[20, q] for q in (5, 4, 3)) and any(z.startswith('and more rolls catch') for z in txt(r, pages(r)[2])), {k: round(v, 3) for k, v in W.items()})
C.ok('  a smaller alpha accuses fewer', all(o == sorted(o) for o in R.values()))
C.ok('help 2/6: "about 1 time in 20" (exact at 20 to 40 rolls)', all(.043 < R[n][3] < .051 for n in R if n >= 20) and find(L.run(E1 + [S(5), K(30)] + OUT), 'about 1 time in 20') != [])
# ---- the last line and the list ----
r = L.run(E1 + [S(2), S(4), K(4)]); C.ok('the list DI_VALS and the line returned', r.G['DI_VALS'] == [1, r.G['DZPTS'], r.G['DZFF'], r.G['DZFL'], r.G['DZLF'], r.G['DZLL']] and 'points ' + fx(r.G['DZPTS'], 0 if r.G['DZPTS'] % 1 == 0 else 1) in r.ret.replace('-', '\u2212'), r.ret)
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
