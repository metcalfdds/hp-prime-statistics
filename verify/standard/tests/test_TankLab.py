"""test_TankLab.py: TankLab beta ver04 against points 1 to 3 of verify/standard/README.md.
Independent numbers: the distribution of the largest of k numbers from 1 to N, P(m) = C(m-1, k-1)/C(N, k), summed with exact fractions."""
from kit_lab import *
from fractions import Fraction as Q
L = Lab('programs/TankLab_beta_ver04.txt', 'TANKLAB', quiet=('kqManyRun',))
E1 = [K(30)]; SET = E1 + [S(6), P(5)]
rule = lambda m, k: Q(m) + Q(m - k, k)
pts = lambda e, n: max(0, int(half(float(100 - 100 * abs(Q(e) - n) / n), 0)))
es = lambda x: fx(float(x), 0 if float(x) == int(x) else 1)
st = lambda r: (r.G['KQK'], r.G['KQLO'], r.G['KQHI'], r.G['KQSEED'])
refusals(L, 'Settings', SET, [5, 100, 1000, 0], {0: ([1, 11, 0, -5, 5.5, 1000000, .0001], ('from 2 to 10', 'whole')), 1: ([9, 10000, 0, -100, 100.5, 1000000], ('from 10 to 9,999', 'whole')),
  2: ([100, 99, 10001, 0, -1000, 1000.5, 1000000], ('above the least N', '10,000', 'whole')), 3: ([-1, 10000, 2.5, 1000000], ('from 0 to 9,999', 'whole'))}, '', st, [K(4)])
MANY = E1 + [S(4)]; OUT = [K(4), K(4)]
refusals(L, 'Many rounds', MANY + [S(2)], [10, 2, 100], {0: ([9, 10001, 0, -300, 300.5, 1000000], ('from 10 to 10,000', 'whole')), 1: ([1, 11, 0, -5, 2.5, 1000000], ('from 2 to 10', 'whole')), 2: ([99, 2001, 0, -100, 100.5, 1000000], ('from 100 to 2,000', 'whole'))}, '',
  lambda r: (r.G['KQMNT'], r.G['KQMK'], r.G['KQMR']), OUT)
# ---- a round: the whole page worked out again from the captured numbers ----
def roundpage(form, g, seed):
    "one round with settings `form`; g(m) is the guess"
    r0 = L.run(SET + [F(*form), K(4)], seed=seed); m, N, s = r0.G['KQM'], r0.G['KQN'], r0.G['KQS']; k = form[0]; v = g(m, N)
    r = L.run(SET + [F(*form), S(2), F(v), K(4)], seed=seed); t = last(r); e = rule(m, k); j = ' '.join(t)
    ok = r.G['KQS'] == s and sorted(set(s)) == s and len(s) == k and max(s) == m <= N and form[1] <= N <= form[2] and not r.err and not r.msgs
    ok = ok and all(fx(z, 0) in j for z in s) and 'The factory made N = %s tanks (the red line).' % fx(N, 0) in t
    d = abs(v - N); w = 'exactly right, 100 points.' if d == 0 else 'off by %s%s, %d point%s.' % (fx(d, 0), ' (%s%%)' % fx(100 * d / N, 1) if d < N else '', pts(v, N), '' if pts(v, N) == 1 else 's')
    ok = ok and 'You guessed %s: %s' % (fx(v, 0), w) in t
    ok = ok and 'Largest seen m = %s: %s' % (fx(m, 0), 'exactly N this time.' if m == N else '%s too low (%s%%).' % (fx(N - m, 0), fx(100 * (N - m) / N, 1))) in t
    pr = pts(e, N); ok = ok and any(mi(z) == 'Rule m + (m \u2212 k)/k = %s: off by %s, %d point%s.' % (es(e), es(abs(e - N)), pr, '' if pr == 1 else 's') for z in t)
    ok = ok and 'Points after 1 round: you %d, the rule %d.' % (pts(v, N), pr) in t and r.G['KQNOTE'] == ''
    ok = ok and any('past the end of the scale' in z for z in t) == (max(v, e) > form[2]) and r.G['TK_VALS'][:5] == [1, pts(v, N), pr, N, v] and abs(r.G['TK_VALS'][5] - e) < 1e-9
    return ok, 'N %d, m %d, guess %s' % (N, m, v), t
for form in ((5, 100, 1000, 0), (2, 10, 11, 1), (10, 10, 11, 9999), (10, 10, 10000, 7), (2, 9999, 10000, 3), (5, 10, 12, 0), (3, 500, 501, 9999)):
    for nm, g in (('m itself', lambda m, N: m), ('N', lambda m, N: N), ('100,000', lambda m, N: 100000), ('2N', lambda m, N: 2 * N), ('N + 1', lambda m, N: N + 1)):
        a, b, t = roundpage(form, g, 11); C.ok('settings %s, guess %s: every number of the page' % (form, nm), a, b if a else t)
hit = [roundpage((k, 10, 60, 0), lambda m, N: m, sd) for k in (2, 5, 10) for sd in range(1, 41)]
C.ok('120 more rounds of small factories (N 10 to 60): every number of the page', all(h[0] for h in hit), next((h for h in hit if not h[0]), ''))
C.ok('  among them the largest number seen was N itself, and the page says "exactly N this time"', sum(any('exactly N this time' in z for z in h[2]) for h in hit) > 3)
r0 = L.run(E1 + [K(4)], seed=4); m = r0.G['KQM']
refusals(L, 'The guess', E1 + [S(2)], [m], {}, '', lambda r: (r.G['KQR'], r.G['KQST']), [K(4)])
for v, w in ((m - 1, 'at least that'), (0, 'at least that'), (-5, 'at least that'), (100001, 'at most 100,000'), (1000000, 'at most 100,000'), (m + .5, 'whole number')):
    r = L.run(E1 + [S(2), F(v), K(4)], seed=4); C.ok('guess %s with m = %d: refused with the reason, and the round is still open' % (v, m), len(r.msgs) == 1 and w in r.msgs[0] and r.G['KQST'] == 1 and r.G['KQR'] == 0, r.msgs)
r = L.run(E1 + [S(2), F(100000), S(2), K(4)], seed=4); C.ok('a second guess in a finished round: a note, no second score', r.G['KQR'] == 1 and any('This round is over' in z for z in last(r)))
r = L.run(E1 + [S(2), CANCEL, S(6), NOPICK, S(6), P(5), CANCEL, K(4)], seed=4); C.ok('Cancel at the guess, the menu and the settings: the same page as before', last(r) == txt(r, 1) and r.G['KQM'] == m and not r.err)
r = L.run(E1 + [S(1), K(4)], seed=4); C.ok('New with a round open: other tanks, and the note that the round was skipped', r.G['KQR'] == 0 and any('skipped' in z for z in last(r)))
r = L.run(E1 + [S(3), K(4)]); C.ok('Rounds with none played: a sentence says what to do', 'tap Guess' in r.msgs[0])
# ---- Rounds: averages, and more than 100 rounds ----
def rounds(n, seed):
    ev = list(E1); r = None; g = []
    ev = [K(30), S(6), P(5), F(5, 10, 200, 77)]; q = L.run(ev + [K(4)]); 
    p = L.fresh(init='kqInit'); G = p.G; G['KQK'], G['KQLO'], G['KQHI'], G['KQSEED'] = 5, 10, 200, 77; L.f('kqGame'); E = [[], [], []]
    for i in range(n):
        v = G['KQM'] + (i * 37) % 90; p.q = [F(v)]; L.f('kqGuess'); N = G['KQN']
        for a, z in zip(E, (v, G['KQM'], rule(G['KQM'], 5))): a.append(Q(z - N) * 100 / N)
        L.f('kqNew')
    p.q = [K(4)]; t = L.draw('kqRounds'); sg = lambda x: ('+' if half(x, 1) > 0 else '') + fx(x, 1) + '%'; ok = True; w = []
    for nm, a in zip(('You', 'Largest seen', 'Rule'), E):
        a = a[:100]; w.append('%s: %s, %s%%' % (nm, sg(float(sum(a) / len(a))), fx(float(sum(map(abs, a)) / len(a)), 1)))
    return all(any(mi(z) == x for z in t) for x in w) and any(('the first 100 rounds' if n > 100 else '%d round' % n) in z for z in t), w
for n in (1, 2, 100, 103): a, w = rounds(n, 1); C.ok('Rounds after %d: the averages and their sizes' % n, a, w)
r = L.run(E1 + [S(5)] + [K(30)] * 5 + [K(4), K(4)]); C.ok('  help 6/7 says what an arrow is', find(r, 'an arrow at an end is an error above 50%') != [])
# ---- many rounds: the page from the estimates, and the estimates against the exact distribution ----
def exact(N, k):
    p = {m: Q(math.comb(m - 1, k - 1), math.comb(N, k)) for m in range(k, N + 1)}; ev = lambda f: sum(x * f(m) for m, x in p.items())
    a = ev(lambda m: m); b = ev(lambda m: rule(m, k)); v = ev(lambda m: (m - a) ** 2)
    return [(float(a), math.sqrt(v), float(1 - p[N])), (float(N + 1), math.sqrt((N - k) * (N + 1) / (3 * k)), None), (float(b), math.sqrt(v) * (k + 1) / k, float(sum(x for m, x in p.items() if rule(m, k) < N)))]
def many(N, k, n, seed=5):
    r = L.run(MANY + [S(2), F(N, k, n)] + OUT, seed=seed); t = txt(r, pages(r)[-2]); V = [r.G[z] for z in ('KQV1', 'KQV2', 'KQV3')]; return r, t
keep = []; L.wrap('kqManyDraw', lambda f, *a: (keep.append([list(L.p.G[z]) for z in ('KQV1', 'KQV2', 'KQV3')]), f(*a))[1])
for N, k, n in ((10, 2, 100), (10, 10, 100), (10, 5, 2000), (10000, 2, 100), (10000, 10, 500), (300, 5, 2000), (11, 10, 500)):
    r, t = many(N, k, n); V = keep[-1]; X = exact(N, k); ok = not r.err and all(len(v) == n for v in V); near = True; w = []
    for nm, v, x in zip(('Largest seen', 'Twice the average', 'Rule m + (m \u2212 k)/k'), V, X):
        a = math.fsum(v) / n; s = math.sqrt(math.fsum((z - a) ** 2 for z in v) / (n - 1)); b = 100 * sum(z < N for z in v) / n; w.append('%s: %s, %s, %s%%' % (nm, fx(a, 1), fx(s, 1), fx(b, 1)))
        ok = ok and any(mi(z) == w[-1] for z in t); near = near and abs(a - x[0]) <= 4.5 * x[1] / n ** .5 + 1e-9 and (x[2] is None or abs(b / 100 - x[2]) <= 4.5 * (x[2] * (1 - x[2]) / n) ** .5 + 1e-9)
    C.ok('Many, N = %d, k = %d, %d rounds: the page is right for its estimates' % (N, k, n), ok and '%s rounds played.  Red line: the true N.' % fx(n, 0) in t, w); C.ok('  and they lie where the exact distribution says (averages %s)' % [round(x[0], 1) for x in X], near)
r = L.run(MANY + OUT, esc=1); t = txt(r, pages(r)[2]); C.ok('Esc at the first look: 100 rounds kept, and the page says stopped', '100 rounds of 1,000 (stopped).  Red line: N.' in t and not r.err, t[1])
r = L.run(MANY + [S(2), CANCEL] + OUT); C.ok('Cancel at the form of Many: the same page stands', txt(r, pages(r)[2]) == txt(r, pages(r)[3]))
# ---- the seed ----
def game(sd, seed): r = L.run(SET + [F(5, 100, 1000, sd), S(1), S(4), K(4), S(1), S(1), K(4)], seed=seed); return r.G['KQS'], r.G['KQN']
C.ok('the same seed twice, with the page of many rounds between: the same tanks', game(42, 1) == game(42, 2) != game(43, 1), game(42, 1)); C.ok('  so with the seeds 1 and 9,999', game(1, 1) == game(1, 9) and game(9999, 1) == game(9999, 9) != game(1, 1))
# ---- the sentences of help 4 and 5, by the exact distribution ----
X = exact(300, 5); h = [z for p in range(3, 5) for z in txt(L.run(E1 + [S(5)] + [K(30)] * p + OUT), p + 2)]
C.ok('help 4: "for N = 300 and k = 5, that is 250.8, about 49 below N"', abs(X[0][0] - 5 * 301 / 6) < 1e-9 and fx(X[0][0], 1) == '250.8' and any('250.8, about 49 below N' in z for z in h))
C.ok('  the rule averages N exactly, for 60 pairs of N and k', all(abs(exact(N, k)[2][0] - N) < 1e-9 for N in (10, 11, 25, 60, 300) for k in (2, 3, 5, 9, 10)))
C.ok('  "it spreads the least" and "spreads less than twice the average does": true for k = 2 to 10 and N to 2,000', all(e[0][1] < e[2][1] <= e[1][1] + 1e-9 for N in (11, 30, 300, 2000) for k in range(2, 11) for e in [exact(N, k)]), [round(x[1], 1) for x in X])
C.ok('  for a small factory m is N often (N = 10, k = 5: half of the time), so the help speaks of a large N', exact(10, 5)[0][2] == .5 and sum('large N' in z for z in h) == 2, [z for z in h if 'large N' in z])
C.ok('  the worked example: 590 + 585/5 = 707', rule(590, 5) == 707 and any('= 590 + 117 = 707' in z for z in h))
a = L.run(E1 + [S(5)] + [K(30)] * 6 + OUT); C.ok('help 1/7: the points are rounded and never below 0 (a guess of 100,000 scores 0); help 5/7: the SD divides by the number of rounds minus 1', find(a, 'rounded,') != [] and find(a, 'and never below 0') != [] and find(a, 'divides by the number of rounds minus 1') != [] and pts(100000, 300) == 0)
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
