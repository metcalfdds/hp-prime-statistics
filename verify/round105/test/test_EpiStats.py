"""test_EpiStats.py -- round 105: one check for each fault fixed in EpiStats beta ver04, beside what beta ver03 did.
The reference values are R's: fisher.test, power.t.test, qnorm, binom.test (the commands are in the change note).  (Since round 107 the new file is beta ver05.)"""
from play_beta import *
O, N = old('EpiStats_beta_ver03'), new('EpiStats_beta_ver05'); t = T()
RT = K(8)                                                             # the right arrow: the next page
def tab(m, *v): return [P(m), K(50), F(*v)]                            # menu item m, + (Values), the four counts
def both(ev): return play(O, ev), play(N, ev)
def L(p, *w): return [x for x in p.scr if all(q in str(x) for q in w)]
def nxt(p, s, k=1): return p.scr[p.scr.index(s) + k]
# 1. the tests page
for v, w in (((10, 10, 9, 11), 'No p here is under 0.05: not significant at α = 0.05'), ((12, 5, 8, 30), '* p < 0.05 in every test: significant at α = 0.05'), ((9, 3, 5, 11), None)):
    a, b = both(tab(1, *v) + [RT, RT])
    if v[0] == 10: t.old('10, 10, 9, 11: ' + str(L(a, 'Significant')))
    ps = [x for x in b.scr if re.fullmatch(r'[<\d. ]+( \*)?', str(x))]
    w = w or '* marks p < 0.05.  The tests disagree: a borderline result.'
    t.ok('1 the verdict of %s' % (v,), L(b, w) and not b.err, b.err or ps)
# 2. and 13. the risk module: R: RR 1.1111, CI 0.472 to 2.614
a, b = both(tab(2, 10, 90, 9, 91)); t.old(L(a, 'Exposure') + L(a, 'higher'))
t.ok('2 page 1 states the data and the CI, not a cause', L(b, 'Risk was higher in the exposed group') and L(b, '1.11 times the risk in the unexposed group') and L(b, 'The 95% CI of the RR includes 1: it may be no difference.') and not L(b, 'INCREASES'))
b = play(N, tab(2, 40, 60, 10, 90)); t.ok('2 a clear difference: the CI does not include 1; 13: 4.00 times', L(b, '4.00 times the risk') and L(b, 'does not include 1'))
b = play(N, tab(2, 10, 90, 40, 60)); t.ok('13 a lower risk uses the same ratio, Re/Ru', L(b, 'Risk was lower') and L(b, '0.25 times the risk in the unexposed'))
a, b = both(tab(2, 10, 90, 9, 91) + [RT, RT]); t.old(L(a, 'due to exposure'))
t.ok('2 page 3 says "if the exposure is the cause"', len(L(b, 'if the exposure is the cause')) == 3 and not L(b, 'due to exposure'), L(b, 'if the exposure'))
# 3. PPV and NPV
a, b = both(tab(3, 0, 0, 10, 90)); t.old('PPV ' + nxt(a, 'PPV:')); t.ok('3 no positive test: PPV undefined', nxt(b, 'PPV:') == 'undef (no Test+)', nxt(b, 'PPV:'))
a, b = both(tab(3, 10, 90, 0, 0)); t.old('NPV ' + nxt(a, 'NPV:')); t.ok('3 no negative test: NPV undefined', nxt(b, 'NPV:') == 'undef (no Test-)', nxt(b, 'NPV:'))
b = play(N, tab(3, 90, 10, 20, 80)); t.ok('3 an ordinary table still gives them', nxt(b, 'PPV:') == '90.0%' and nxt(b, 'NPV:') == '80.0%')
# 4. the power
def size(path, pw, i=1): return play(path, [P(6), P(i), F(.5, .3, .05, pw) if i == 1 else F(1, 2, .05, pw)])
t.old('n for a power of 0.2, 0.025, 0.001, 0.0001: %s' % [L(size(O, q), 'n = ')[0] for q in (.2, .025, .001, .0001)])
for i in (1, 2): t.ok('4 form %d refuses a power under 0.5 and over 0.999' % i, all(size(N, q, i).boxes == ['Power must be from 0.5 to 0.999 (0.80 is usual).'] for q in (.2, .025, .001, .0001, .4999, .9995, 1)))
t.ok('4 powers of 0.5, 0.8 and 0.999 give R\'s n (46.1, 94.2 and 306.05 rounded up)', [L(size(N, q), 'n = ')[0] for q in (.5, .8, .999)] == ['n = 47', 'n = 95', 'n = 307'], [L(size(N, q), 'n = ')[0] for q in (.5, .8, .999)])
# 5. Fisher's test: R's p for eleven tables, and the cost of the largest
R = {(500, 500, 500, 500): 1, (520, 480, 470, 530): 0.028393696, (10, 10, 9, 11): 1, (12, 5, 8, 30): 0.00072900718, (0, 10, 5, 5): 0.03250774, (3, 0, 0, 7): 0.0083333333, (25, 7, 31, 4): 0.32854817, (900, 100, 850, 150): 0.00089508754, (1, 99, 900, 1000): 1.1523487e-25, (400, 1, 0, 300): 1.393249e-204}
p, q = fn(O), fn(N); p.f('es_Init'); q.f('es_Init')
from fractions import Fraction
def exact(a, b, c, d):
    r, s, k = a + b, c + d, a + c; w = [math.comb(r, i) * math.comb(s, k - i) if 0 <= k - i <= s else 0 for i in range(r + 1)]; o = w[a]
    return float(Fraction(sum(x for x in w if x * 10 ** 9 <= o * (10 ** 9 + 1)), sum(w)))
T5 = list(R)
t.ok('5 the exact p of ten tables (whole-number arithmetic; R agrees)', all(abs(q.f('es_FisherExact', *v) / exact(*v) - 1) < 2e-7 for v in T5) and all(abs(exact(*v) / w - 1) < 2e-6 for v, w in R.items()), ['%.6g' % q.f('es_FisherExact', *v) for v in T5])
r = random.Random(3); bad = 0
for i in range(300):
    v = [r.randint(0, r.choice([3, 12, 60])) for _ in range(4)]
    if sum(v) == 0: continue
    x, y = p.f('es_FisherExact', *v), q.f('es_FisherExact', *v); bad += abs(x - y) > 1e-8 * max(x, 1e-9) + 1e-12
    p.f('es_HyperFill', *v); q.f('es_HyperFill', *v); bad += any(p.G[k] != q.G[k] for k in ('ESQN', 'ESQLO', 'ESQCUT', 'ESQSEL', 'ESQK')) or max(abs(m - n) for m, n in zip(p.G['ESQP'], q.G['ESQP'])) > 1e-9 or abs(p.G['ESQPV'] - q.G['ESQPV']) > 1e-9
t.ok('5 300 random tables: the same p and the same bars as beta ver03', bad == 0, bad)
ev = tab(1, 500, 500, 500, 500) + [RT, RT, RT, RT, RT, RT]; a, b = both(ev)
sec = lambda z: [round(c * .00017, 1) for c in z.cost[1:]]
t.old('seconds for the results and pages 2 to 7 of 500, 500, 500, 500: %s' % sec(a)); t.ok('5 the largest table: every page in 6 s or less', max(sec(b)) <= 6, sec(b))
def busy(path):
    z = Play(path, seed=1, maxst=3e7, events=10 ** 9).setup(tab(1, 500, 500, 500, 500) + [RT] * 6); hit = []; g = z.b_TEXTOUT_P; z.b_TEXTOUT_P = lambda x, *k: (hit.append(x) if str(x).startswith('Working') else 0, g(x, *k))[1]; z.go(); return hit
t.old('messages before the work: %d' % len(busy(O))); t.ok('5 "Working ..." comes before the results and before page 7', len(busy(N)) == 2)
# 6. exact and Wilson for 0 of 100: R 0.03621669; the help page
t.ok('6 0 of 100: exact 3.62 %, Wilson 3.70 %, so exact is the shorter', abs(q.f('es_CPInt', 0, 100, .025, 0)[1] - .03621669) < 1e-6 and abs(q.f('es_WilsonCI', 0, 100)[1] - .03699351) < 1e-6)
a, b = both([P(7), P(14)]); t.old(L(a, 'wider')); t.ok('6 help 14 says usually', L(b, 'so it is usually wider than Wilson (conservative).'))
# 7. 999 is a number: OR 999, CI 59.79 to 16,691.54
a, b = both(tab(1, 27, 1, 1, 37)); t.old(L(a, 'OR = ad/bc')); t.ok('7 an OR of 999 is shown', L(b, 'OR = ad/bc = 999.000   (59.79-16,691.54)'), L(b, 'OR = ad/bc'))
rate = lambda *v: [P(4), F(*v)]
a, b = both(rate(1099, 100, 100, 100) + [RT]); t.old(L(a, 'undef')); t.ok('7 a rate ratio of 10.99: ERR 9.990 (999.0%)', L(b, '9.990 (999.0%)') and not L(b, 'undef'), L(b, '9.990'))
a, b = both(rate(1, 1, 999, 9999) + [RT, RT]); t.old('waiting times ' + str(L(a, 'undef'))); t.ok('7 waiting times of 999 and 9,999', L(b, '999.00') and L(b, '9,999.00') and not L(b, 'undef'))
a, b = both(tab(2, 1, 998, 0, 1000) + [RT] * 4); t.old(L(a, 'RD = 0')); t.ok('7 an NNT of 999 has its page', L(b, 'NNT = 1/|RD|') and L(b, 'round up: 999'), L(b, 'NNT = '))
b = play(N, tab(1, 5, 5, 0, 10)); t.ok('7 an undefined ratio still reads undef', L(b, 'RR = Re/Ru = undef') and L(b, 'OR = ad/bc = undef'))
def home(path, ev):
    z = Play(path, seed=1, maxst=3e7, events=10 ** 9).setup(ev); z.cur = {}; z.q = []; z.ln = 0; z.ns['f_EPISTATS'](); return z.G
g0, g1 = home(O, tab(3, 0, 0, 0, 90) + [K(4), P(8)]), home(N, tab(3, 0, 0, 0, 90) + [K(4), P(8)])
t.ok('7 in Home an undefined result is 999, as help page 8 says', all(g1[k] == g0[k] == 999 for k in ('EP_LRPOS', 'EP_LRNEG', 'EP_YOUDEN', 'EP_OR', 'EP_RR')) and g1['EP_PPV'] == 999 and not any(v == -1e99 or (isinstance(v, list) and -1e99 in v) for k, v in g1.items() if k.startswith('EP_')), {k: g1[k] for k in ('EP_LRPOS', 'EP_PPV', 'EP_SENS', 'EP_KAPPA')})
g1 = home(N, tab(1, 0, 10, 0, 5) + [K(4), P(8)]); t.ok('7 and no -1E99 is left after the 2x2 module', not any(v == -1e99 or (isinstance(v, list) and -1e99 in v) for k, v in g1.items() if k.startswith('EP_')) and g1['EP_OR'] == 999 and g1['EP_RR_CI'] == [0, 999])
# 8. the attributable fractions
a, b = both(tab(2, 0, 10, 5, 5) + [RT, RT]); t.old('AF exposed ' + nxt(a, 'AF (exposed) = (Re-Ru)/Re:')); t.ok('8 no case in the exposed: AF undefined', nxt(b, 'AF (exposed) = (Re-Ru)/Re:') == 'undef')
a, b = both(rate(0, 10, 100, 100) + [RT]); t.old('AP exposed ' + nxt(a, 'AP (exposed):')); t.ok('8 the same on the rates page', nxt(b, 'AP (exposed):') == 'undef', nxt(b, 'AP (exposed):'))
b = play(N, tab(2, 40, 60, 10, 90) + [RT, RT]); t.ok('8 an ordinary table still gives 75.0%', nxt(b, 'AF (exposed) = (Re-Ru)/Re:') == '75.0%')
# 9. to 11. the stratified module
strat = lambda u, v: [P(5), P(1), K(50), F(*u), K(50), F(*v)]
S = strat((2, 0, 0, 100), (5, 0, 0, 50))
a, b = both(S + [RT, RT]); t.old(L(a, 'no log-scale')); t.ok('9 a CI past the plot is too wide, not missing', L(b, 'OR = 1,005: CI too wide to draw') or L(b, 'OR = 1,005.00: CI too wide to draw'), L(b, 'too wide'))
a, b = both(S + [RT]); t.old(L(a, 'Breslow-Day')); t.ok('10 the reason for no Breslow-Day test', L(b, 'Breslow-Day: undefined (the M-H OR is undefined)') and L(b, 'No Breslow-Day test (the M-H OR is undefined):'), b.err or '')
b = play(N, strat((5, 5, 0, 0), (8, 12, 10, 10)) + [RT]); t.ok('10 an empty row is still the reason when it is one', L(b, 'Breslow-Day: undefined (an empty margin)') and L(b, 'No Breslow-Day test (an empty row or column'))
b = play(N, strat((0, 5, 5, 5), (0, 12, 10, 10)) + [RT]); t.ok('10 an M-H OR of 0 is named', L(b, 'Breslow-Day: undefined (the M-H OR is 0)') and L(b, 'No Breslow-Day test (the M-H OR is 0):'))
a, b = both(strat((20, 10, 10, 10), (8, 12, 10, 10)) + [RT]); t.old(L(a, 'homogeneous')); t.ok('11 a large p is no proof of equal ORs', L(b, 'No sign that the strata ORs differ (Breslow-Day p = 0.21):') and L(b, 'small strata can hide a difference'))
# 12. kappa
a, b = both(tab(1, 20, 0, 0, 0) + [K(12), K(12)]); t.old(L(a, 'Kappa')); t.ok('12 kappa with one answer is undefined', L(b, 'Kappa = (po-pe)/(1-pe) = undef (only one answer was used)'))
a, b = both(tab(3, 20, 0, 0, 0) + [RT]); t.old(nxt(a, "Cohen's Kappa:")); t.ok('12 the same in the diagnostic module', nxt(b, "Cohen's Kappa:") == 'undef' and L(b, '(one answer only)'))
b = play(N, tab(1, 40, 5, 10, 45) + [K(12), K(12)]); t.ok('12 an ordinary kappa is unchanged (0.700)', L(b, 'Kappa = (po-pe)/(1-pe) = 0.700 (Substantial)'))
# 14. two minus signs; 15. large ratios
a, b = both(tab(2, 0, 10, 5, 5) + [RT]); t.old(L(a, '--')); t.ok('14 a negative upper end', L(b, '(-81.0 to -19.0%)') and not L(b, '--'), L(b, '-81'))
b = play(N, tab(2, 10, 90, 9, 91) + [RT]); t.ok('14 other intervals keep their form', any(re.search(r'\(-\d+\.\d-\d+\.\d%\)', x) for x in L(b, '95% CI')))
a, b = both(tab(1, 1000, 3, 7, 1000) + [RT] * 4); t.old(nxt(a, 'Odds Ratio (OR):')); v = nxt(b, 'Odds Ratio (OR):'); t.ok('15 a ratio above 9,999 is a whole number and clears "(tap)"', v == '47,619' and 170 + tw(v, 2) < 222, v)
# 16. to 18. words
a, b = both([P(7), P(11)]); t.old(L(a, 'rare disease')); t.ok('16 help 11', L(b, 'A rare disease can make most positives false.'))
b = size(N, .8, 2); t.ok('17 two means: n = 63, called a normal approximation (R power.t.test: 63.77)', L(b, 'n = 63') and L(b, 'Normal approximation: a t-test needs slightly more.'))
a, b = both(tab(1, 12, 5, 8, 30) + [RT] * 6); t.old(L(a, 'nearer')); t.ok('18 page 7\'s note', L(b, "The exact OR fixes all four totals, as Fisher's test does.") and L(b, 'It is nearer to 1 than ad/bc; in a big table the two agree.') and max(tw(x, 1) for x in L(b, 'exact OR') + L(b, 'nearer')) < 308)
t.end()
