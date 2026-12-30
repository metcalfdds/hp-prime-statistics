"""test_AnovaLab.py -- round 105: one check for each fault fixed in AnovaLab beta ver03, beside what beta ver02 did.
The reference values are R's (pchisq, qchisq, pf, qf), for example 11*0.005^2/qchisq(c(.975,.025), 11).  (Since round 124 the new file is beta ver05.)"""
from play_beta import *
O, N = old('AnovaLab_beta_ver02'), new('AnovaLab_beta_ver14'); t = T()
A = [K(30), P(4)]                                                      # the opening page, then Variances
one = lambda s, n, s0, c, alt: [P(1), F(s, n), F(s0, c), P(alt)]
first = A + one(2, 12, 3, .95, 1)                                     # s = 2, n = 12, sigma0 = 3, two-sided
def both(ev): return play(O, ev), play(N, ev)
def line(p, *w): return [x for x in p.scr if all(q in x for q in w)]
# 1. '1 sigma', s = 5, n = 20, then Esc at the next form
a, b = both(first + [SOFT(3), P(1), F(5, 20), F(None)])
t.old(line(a, 'Typed')[:1] + line(a, 'χ² ='))
t.ok('1 a new sample left by Esc leaves the old label with the old problem', line(b, 'Typed: s = 2.000, n = 12') and line(b, '= 4.889') and line(b, 'p = 0.1271') and not b.err, line(b, 'Typed'))
# 2. '2 sigma', all typed, Esc at the alternative
a, b = both(first + [SOFT(4), P(1), F(2, 12, 6, 12), F(.95), P(0)])
t.old(a.scr[:2] + line(a, 'p ='))
t.ok('2 Esc at the alternative keeps the kind of test', b.scr[0].startswith('One σ') and line(b, 'p = 0.1271'), b.scr[:2])
a, b = both(first + [SOFT(4), P(1), F(2, 12, 6, 12), F(.95), P(1), SOFT(3), P(1), F(5, 20), F(3, .95), P(0)])
t.ok('2 the same the other way: the two-sigma test stays', b.scr[0].startswith('Two σ') and line(b, 'p = 0.0010') and line(b, 'Typed (illustrative'), b.scr[:2])
# 3. one-sided, the other direction: R p = 0.9995 and 1.0000
a, b = both(first + [SOFT(4), P(1), F(2, 12, 6, 12), F(.95), P(3)])
t.old(line(a, 'No evidence')); t.ok('3 two sigmas, H1: ratio > 1, p 0.9995', line(b, 'No evidence that σ₁²/σ₂² > 1.  (The CI is two-sided.)') and line(b, 'p = 0.9995') and line(b, '(0.03199, 0.3860)'), line(b, 'No evidence'))
a, b = both(A + one(9, 12, 3, .95, 2))
t.old(line(a, 'No evidence')); t.ok('3 one sigma, H1: sigma < 3, p 1.0000', line(b, 'No evidence that σ < 3.000.') and line(b, 'p = 1.0000'), line(b, 'No evidence'))
b = play(N, first); t.ok('3 the two-sided sentence is as it was', line(b, 'No evidence against it (not proof it holds).'))
# 4. small numbers: R 17.1875, CI for the variance 1.254554e-05 to 7.206971e-05
a, b = both(A + one(.005, 12, .004, .95, 1))
t.old(line(a, 'χ² =') + line(a, 'CI for σ²')); t.ok('4 s = 0.005: the working and the CI can be read', line(b, '2.5000E-05 / 1.6000E-05 = 17.188') and line(b, 'CI for σ²: (1.2546E-05, 7.2070E-05)'), line(b, 'χ² =') + line(b, 'CI for σ²'))   # the runner writes E-05 where the Prime writes E-5
# 5. n = 1,000: the cost of a key that does nothing (statements in the runner, 0.17 ms each on a G1)
ev = A + one(2, 1000, 3, .95, 1) + [K(20), K(20), K(20)]
a, b = both(ev); t.old('three idle keys: %s s each' % [round(c * .00017, 1) for c in a.cost[-3:]])
t.ok('5 a key that does nothing costs only the drawing (under 0.3 s)', max(b.cost[-3:]) * .00017 < .3, [round(c * .00017, 2) for c in b.cost[-3:]])
t.ok('5 the page is the one beta ver02 drew, but for the label of fault 9', all(x == y or x.startswith('Typed') or 'arrow key for another page' in y for x, y in zip(a.scr, b.scr)) and len(a.scr) == len(b.scr), [x for x in zip(a.scr, b.scr) if x[0] != x[1]] or '')
b = play(N, first + [K(30), P(5), F(.2)]); a = play(O, first + [K(30), P(5), F(.2)])
t.ok('5 a new alpha is worked out at once', line(b, 'crit (α = 0.20)') and line(b, 'crit') == line(a, 'crit'), line(b, 'crit'))
# 6. the 1970 draft preset
def busy(path):
    p = fn(path); seen = []; q = p.b_BLIT_P; p.getkey = lambda: -1
    p.b_BLIT_P = lambda *x: (q(*x), seen.append([i[1] for i in p.cur.get('G0', []) if i[0] == 'T']))[0]
    p.f('av_Init'); p.f('av_LdDraft'); r = p.f('av_OCompute'); return [s for s in seen if any('Working' in str(x) for x in s)], r, p
a, b = busy(O), busy(N); t.old('Working pages for 366 values: %d' % len(a[0]))
t.ok('6 the draft preset shows a Working page', len(b[0]) == 1 and b[1] == 1, b[0])
t.ok('6 and its F and p are the same', a[2].G['AV_F'] == b[2].G['AV_F'] and a[2].G['AV_P'] == b[2].G['AV_P'], (b[2].G['AV_F'], b[2].G['AV_P']))
# 7. the curve page
a, b = both(first + [SOFT(2)]); t.old(line(a, 'each), p')); t.ok('7 "area" is said once', line(b, 'other tail of equal area') and line(b, 'each), p')[0].startswith('('), line(b, 'each), p'))
# 8. alpha 0.0125; p = 0.0127 is not under it
a, b = both([K(30), P(7), F(.0125), P(1)]); t.old(line(a, 'α =')); t.ok('8 alpha 0.0125 reads 0.0125', line(b, 'α = 0.0125') and not line(b, '0.013'), line(b, 'α ='))
b = play(N, [K(30), P(7), F(.05 / 3), P(1)]); t.ok('8 the alpha used is the alpha shown', line(b, 'α = 0.0167') and b.G['AVALPHA'] == .0167, b.G['AVALPHA'])
q = fn(N); t.ok('8 a level of 98.75% is written whole', q.f('av_CS', .9875) == '98.75%' and q.f('av_CS', .95) == '95%' and q.f('av_CS', .995) == '99.5%')
# 9. titles and labels
a, b = both([K(30), P(1), K(8), K(8), K(8)]); t.old(a.scr[0]); t.ok('9 the dot plot\'s title is whole', b.scr[0] == 'Dots: Years of sentence by attractiveness' and tw(b.scr[0], 2) <= 312, b.scr[0])
a, b = both(A + one(2, 10000, 2, .95, 1)); t.old(line(a, 'Typed')); t.ok('9 the label of typed numbers is whole', line(b, 'Typed: s = 2.000, n = 10,000 (illustrative numbers)'))
# 10. the help line
a, b = both(first); t.old(a.formsq[0][3][1] if len(a.formsq[0]) > 3 else a.formsq[0]); t.ok('10 the form gives the largest n', any('2 to 10,000' in str(x) for x in b.formsq[0]), b.formsq[0])
# the numbers of 60 random problems are beta ver02's
r = random.Random(5); p, q = fn(O), fn(N); p.f('av_Init'); q.f('av_Init'); same = 1
for i in range(60):
    v = dict(AVVMODE=r.choice([1, 2]), AVVS1=round(r.uniform(.5, 9), 2), AVVN1=r.randint(2, 60), AVVS2=round(r.uniform(.5, 9), 2), AVVN2=r.randint(2, 60), AVVSG0=round(r.uniform(.5, 9), 1), AVVALT=r.choice([1, 2, 3]), AVVCL=r.choice([.9, .95, .99]))
    p.G.update(v); q.G.update(v); p.f('av_VCompute'); q.f('av_VCompute'); same &= all(p.G[k] == q.G[k] for k in ('AV_F', 'AV_P', 'AVVLO', 'AVVHI', 'AVVCRL', 'AVVCRH'))
t.ok('60 random problems give the same statistic, p, limits and CI in both versions', same)
t.end()
