"""test_RRLab.py -- the four-point standard (verify/standard/README.md) for RRLab. References: who has the trait and who says yes counted again from the people's own random numbers; estimate and margin with their formulas written here."""
from kit_number import *
L = Lab('programs/RRLab_beta_ver05.txt', 'RRLAB'); D = S; E_ = K(4); DR = {}
for k in ('qyDraw', 'qyManyDraw', 'qyMany', 'qyNew'): L.wrap(k, lambda f, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a))
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=40, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
SEED = lambda s: [D(6), P(4), F(s)]; T_ = lambda t: TAP(math.floor(152 + 1.5 * t + .5), 132); P_ = lambda p: TAP(math.floor(152 + 3.75 * (p - 20) / 2 + .5), 150)
def pg(r, w): return next(([mi(t) for t in txt(r, i)] for i in reversed(pages(r)) if any(w in t for t in txt(r, i)[:2])), [])
near = lambda s, v, d: s in {fx(v, d), fx(v + 1e-9, d), fx(v - 1e-9, d)}
def has_(T, pre, v, d, post): return any(t.startswith(pre) and t.endswith(post) and near(t[len(pre):len(t) - len(post)], v, d) for t in T)
print('1. The survey')
q = []
for s in range(1, 5):
    for t, p in ((20, 50), (0, 50), (100, 50), (20, 100), (100, 100), (0, 100), (95, 20), (1, 98), (50, 20), (37, 70)):
        r = run(SEED(s) + [T_(t), P_(p), D(2)]); G = r.G; u, w = ([float(x) for x in G[k]] for k in ('QYU', 'QYW')); tr = [a < t / 100 for a in u]; yes = sum(a or b >= p / 100 for a, b in zip(tr, w)); T = [mi(x) for x in last(r)]; A = [mi(x) for i in pages(r) for x in txt(r, i)]
        if bad(r) or (int(G['QYPI']), int(G['QYP'])) != (t, p): q.append((s, t, p, bad(r), G['QYPI'], G['QYP'])); continue
        est = (yes / 200 - (1 - p / 100)) / (p / 100) * 100; Y = yes / 200; mar = 196 * (Y * (1 - Y) / 200) ** .5 / (p / 100); same = yes in (0, 200); lam = p * t / 100 + 100 - p
        ok = {'yes': 'Said yes: %d (%s%%)' % (yes, fx(yes / 2, 1)) in T, 'trait': 'Have the trait: %d' % sum(tr) in T, 'hidden': 'Have the trait: hidden' in A, 'est': has_(T, 'Estimate: ', est, 1, '%'), 'mar': 'Give or take: none, all agree' in T if same else has_(T, 'Give or take: ', mar, 1, ''), 'miss': has_(T, 'Missed the truth by ', abs(est - t), 1, ''),
              'who': {50: 'Heads: answer the real question.  Tails: say yes.', 100: 'Everyone answers the real question; no coin is flipped.'}.get(p, '%d people in 100 get the real question; the others say yes.' % p) in T,
              'blue': ('Blue: said yes.  With no coin, a yes gives the person away.' if p == 100 else 'Blue: said yes.  All have the trait, so a yes hides nothing.' if t == 100 else 'Blue: said yes.  Nobody can tell why a person said yes.') in A, 'red': ('Red: has the trait.  With no coin, each yes shows it.' if p == 100 else 'Red: has the trait.  The researcher never sees this.') in T,
              'of yes': 'With these two settings nobody says yes.' in T if lam == 0 else has_(T, 'Of the people who say yes, about ', 100 * t / lam, 0, '% have the trait.'), 'sum': has_(T, 'Estimate: (%s%% \u2212 %d%%) / %d%% = ' % (fx(yes / 2, 1), 100 - p, p), est, 1, '%')}
        if not (p == 100 and any('Nobody can tell' in x for x in T)) and not all(ok.values()): q.append((s, t, p, [k for k, v in ok.items() if not v], T))
        v = [float(x) for x in G['RR_VALS']]
        if v[:3] != [t, p, yes] or abs(v[3] - est) > .0501 or (v[4] != -1 if same else abs(v[4] - mar) > .0501): q.append(('RR_VALS', v))
C.ok('40 surveys: the counts, the estimate, the margin, the miss and every sentence', not q, q[:2])
print('2. The 100 surveys and what the help says')
EST = []; q = []
for t, p in ((20, 50), (20, 100), (20, 20), (0, 100), (100, 60), (95, 20)):
    r = run(SEED(3) + [T_(t), P_(p), D(3)], end=(E_, E_)); G = r.G; T = pg(r, '100 surveys'); lam = (p * t / 100 + 100 - p) / 100; m0 = 196 * (lam * (1 - lam) / 200) ** .5 / (p / 100); e = [float(x) for x in G['QYES']]
    if bad(r): q.append(bad(r)); continue
    n = sum(abs(x - t) <= m0 for x in e)
    if len(e) != 100 or 'True proportion %d%%, real question to %d%% of people.' % (t, p) not in T or not has_(T, 'Mean of the 100 estimates: ', sum(e) / 100, 1, '%.') or not has_(T, 'Give or take ', m0, 1, ' (the orange lines) holds %d of 100.' % n): q.append((t, p, sum(e) / 100, m0, n, T))
    if any(abs((x * p / 100 + 100 - p) * 2 - round((x * p / 100 + 100 - p) * 2)) > 1e-7 for x in e): q.append('estimates')
C.ok('six settings: the mean, the margin, how many it holds', not q, q[:2])
mm = lambda p: 196 * ((l := (p * .2 + 100 - p) / 100) * (1 - l) / 200) ** .5 / (p / 100); C.ok('help 3: 5.5, 13.6 and 25.4', [fx(mm(p), 1) for p in (100, 50, 20)] == ['5.5', '13.6', '25.4'], [mm(p) for p in (100, 50, 20)])
L.fresh(seed=2, init='qyInit'); a = []
for _ in range(10): L.f('qyMany'); a += [float(x) for x in L.p.G['QYES']]
C.ok('1,000 surveys at 20% with a coin: the mean near 20, about 95 in 100 within 13.6', abs(sum(a) / 1000 - 20) < .7 and 930 <= sum(abs(x - 20) <= mm(50) for x in a) <= 975, (sum(a) / 1000, sum(abs(x - 20) <= mm(50) for x in a)))
r = run([D(3), D(3), T_(40), D(3)], end=(E_, E_)); C.ok('Many after a slider has moved: drawn again', not bad(r) and DR['qyMany'] == 2 and r.G['QYMPI'] == 40); r = run([D(3), D(3), D(3)], end=(E_, E_)); C.ok('and not when none has', DR['qyMany'] == 1)
print('3. The seed')
def ppl_(ev, s=5): r = run(SEED(s) + ev, end=(E_,)); return None if bad(r) else [round(float(x), 9) for x in r.G['QYU']]
a = ppl_([D(1)]); C.ok('the second set of people of seed 5 is the same with and without a look at Many', a is not None and ppl_([D(3), D(3), D(1)]) == a == ppl_([D(3), D(1), D(3), D(1)])); C.ok('and with New people in the menu', ppl_([D(6), P(1)]) == a); C.ok('the sets of one seed differ, and those of two seeds', ppl_([]) != a and ppl_([], 6) != ppl_([]))
x, y = run(SEED(5) + [D(3)], end=(E_, E_)), run(SEED(5) + [D(3), D(1)], end=(E_, E_)); C.ok('Again with a seed draws other surveys', x.G['QYES'] != y.G['QYES'] and has(y, 'One hundred new surveys.')); C.ok('seed 0 after a seed: other people', ppl_(SEED(0)) not in (a, ppl_([])))
print('4. The form, the keys, help and the words')
for v in (-1, 10000, .5, 1E99): r = run(SEED(v) + [F(9)]); C.ok('a seed of %s is refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and 'from 0 to 9,999' in r.msgs[0] and r.G['QYSEED'] == 9, r.msgs or r.err)
C.ok('a list is not taken by the number field', run(SEED([1, 2])).msgs[:1] == ['(field refused a list)']); r = run([K(33), D(4), TAP(60, 60)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR['qyDraw'] == 1, DR); r = run([D(3), D(2)], end=(E_, E_)); C.ok('nor the empty key on Many', DR['qyManyDraw'] == 1)
r = run([TAP(148, 132), TAP(148, 150)]); C.ok('the left ends of the sliders: 0% and 20%', (r.G['QYPI'], r.G['QYP']) == (0, 20)); r = run([TAP(310, 132), TAP(310, 150)]); C.ok('the right ends: 100% and 100%', (r.G['QYPI'], r.G['QYP']) == (100, 100))
for ev, p, e in (([], 1, 1), ([D(2)], 2, 1), ([D(3)], 3, 2)): r = run(ev + [D(5), E_], end=(E_,) * e); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/4' % p))
r = run([D(5), K(8), K(8), K(8), K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/4', ' '.join(txt(r, i)[0] for i in pages(r))) == list('12343')); C.ok('the opening page: what to do, and not validated; help 3: when the margin is rough', has(r, 'Can a class estimate how many people have a sensitive', 'not validated for forensic or legal use', 'The margin is rough when nearly everyone says the same.'))
r = run([D(6), P(6)], end=()); C.ok('Quit gives the words of the end', r.ended and re.fullmatch(r'RRLab: \d+ of 200 said yes; estimate -?\d+\.\d%, give or take \d+\.\d; see RR_VALS', r.ret) is not None, r.ret)
print('Round 127: the small faults of the Virtual Calculator check')
N0 = 'New people, without a seed.'; N1 = 'New people with the new seed.'; a, b = (run([D(6), P(4), F(s)]) for s in (0, 5)); C.ok('seed 0 and seed 5: the note says which', has(a, N0) and not has(a, N1) and has(b, N1) and not has(b, N0), (last(a)[-3:], last(b)[-3:]))
layout(L); C.end()
