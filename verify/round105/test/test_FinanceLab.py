"""test_FinanceLab.py -- round 105: FinanceLab beta ver12 against beta ver11. One check for each fault that was fixed.  (Since round 107 the new file is beta ver13.)"""
from fin5 import *
import subprocess
sys.path.insert(0, ROOT + 'tools')
from msgbox_fit_v1 import box_lines
N = new('programs/FinanceLab_beta_ver18.txt'); V = old('programs/FinanceLab_beta_ver11.txt'); BOX = set()
class S(S):
    def b_RECT_P(s, *a): return Prog.b_RECT_P(s, *a)
    def b_TEXTOUT_P(s, t, *a):
        if str(t).endswith('...'): s.busy.append((t, s.nst - s.mark))
        return Prog.b_TEXTOUT_P(s, t, *a)
def run(f, ev, set_=None, **k):
    p = S(f, ev, **k); p.cur = {}; p.ns['f_FYINIT']()
    if set_: set_(p)
    p.go(); BOX.update(p.said if f == N else [])
    if p.err: print('   ERR', p.err)
    return p
def flows(a, t, i, py=1, wide=0): return lambda p: (p.ns['f_FYCFEXSET'](a, t, i, py), p.G.__setitem__('FYCFWIDE', wide))
cf = lambda f, ev, s=None: run(f, ev + [K(4)], s, call='fyCflo')
sec = lambda p: [round(z[2] * G1, 1) for z in p.pages]
line = lambda p, k, w: [t for t in p.pages[k][1] if w in t]
print('1. a flow of 1000/3'); ev = [T_(1), F(1000 / 3, 3)]
o, n = [cf(f, ev, flows([0], [1], 0)) for f in (V, N)]; O('1000/3 typed 3 times, I% 0', line(o, 2, 'NPV =') + line(o, 2, 'TOTAL')); T('refused, nothing changed', n.said == ['A flow is money, to the cent (at most two decimals), so nothing was changed.'] and n.G['FYCFA'] == [0], n.said)
o, n = [cf(f, [T_(1), F(.015, 999)], flows([0], [1], 0)) for f in (V, N)]; O('0.015 x 999 (14.985)', line(o, 2, 'TOTAL')); T('refused', len(n.said) == 1)
bad = []; rng = random.Random(7)
for i in range(400):
    a = rng.choice([-1, 1]) * round(10 ** rng.uniform(-2, 9), 2); a = min(max(a, -999999999.99), 999999999.99); a = a if abs(a) >= .01 else .01
    p_ = N_ if i else None
    if not i: N_ = S(N, []); N_.cur = {}; N_.ns['f_FYINIT'](); 
    if N_.ns['f_FYCFCHECK'](a, 3, 0) != 1: bad.append(a)
T('400 amounts to the cent, 0.01 to 999,999,999.99: taken', not bad and N_.ns['f_FYCFCHECK'](0, 1, 0) == 1 and N_.said == [], bad)
n = cf(N, [T_(1), F(333.33, 3)], flows([0], [1], 0)); T('333.33 x 3: NPV and TOTAL agree', n.has('NPV = 999.99') and n.has('TOTAL = 999.99'), line(n, 2, 'TOTAL'))
print('2. every flow 0'); ev = [T_(4), T_(6), K(4)]; o, n = [cf(f, ev, flows([0, 0], [1, 1], 10)) for f in (V, N)]
O('IRR%', line(o, 1, 'IRR% =')); T('no rate of return, on the page and on the plot', line(n, 1, 'IRR%:') == ['IRR%: every flow is 0, so there is no rate of return.'] == line(n, 2, 'IRR%:') and n.G['FIN_CFLO'][4:] == [], line(n, 1, 'IRR%:'))
print('4. IRR% and Plot'); ex = flows([-80000, 5000, 4500, 5500, 4000, 115000], [1] * 6, 10.5); ev = [T_(4), T_(4), T_(6), T_(1), K(4)]
o, n = [cf(f, ev, ex) for f in (V, N)]; O('seconds: IRR%, IRR% again, Plot, Wide', sec(o)[1:5] + ['no word']); T('IRR% again at once; words first', sec(n)[2] < .5 and n.busy[0] [0] == 'Working out IRR% ...' and [t for t, _ in n.busy] == ['Working out IRR% ...'] + ['Working out the curve ...'] * 2 and all(k < 60 for _, k in n.busy), [sec(n)[1:5], n.busy])
r = subprocess.run(['Rscript', '-e', 'f<-function(i) sum(c(-80000,5000,4500,5500,4000,115000)/(1+i)^(0:5));cat(sprintf("%.6f",100*uniroot(f,c(0,1),tol=1e-13)$root))'], capture_output=True, text=True).stdout
T('the same rate, R\'s', o.G['FYCFR'] == n.G['FYCFR'] and abs(n.G['FYCFR'][0] - float(r)) < 1e-6 and n.pages[4][1] == o.pages[4][1] and n.G['FYLAST'] == o.G['FYLAST'], [n.G['FYCFR'], r])
o, n = [cf(f, [T_(4)], flows([-180000, 100000, -100000, 0, 200000], [1, 5, 5, 9, 1], 10, 12)) for f in (V, N)]; T("the 19BII's three rates as before", o.G['FYCFR'] == n.G['FYCFR'] and len(n.G['FYCFR']) == 3, n.G['FYCFR'])
print('5. the flows\' diagram'); rng = random.Random(3); A = [-100000.0] + [round(rng.uniform(-50, 900), 2) for _ in range(46)]; TT = [1] + [22] * 45 + [45]
sh = lambda s_: sorted(map(str, [i[:6] if i[0] == 'T' else i for i in s_ if i[0] in 'RLPT']))
for nm, fl in (('1,035 periods in 47 rows', flows(A, TT, 1)), ('360 periods', flows([-200000, 1200], [1, 360], .5)), ('6 flows', ex), ('repeated, some 0', flows([-20000, 0, 1000, -2000, 3000], [1, 4, 4, 4, 4], 2.5))):
    ev = [K(8), K(8), K(22), T_(1), K(8), K(4)]; o, n = [run(f, ev, fl, call='fyCfDiag') for f in (V, N)]
    if nm != 'repeated, some 0': O(nm + ', seconds: first, Right, Right, a dead key, PV, Right', sec(o))
    T(nm + ': faster, the same pictures', max(sec(n)[1:4]) < .3 and sec(n)[0] <= sec(o)[0] + .1 and all(sh(a) == sh(b_) for a, b_ in zip(o.scr, n.scr)), sec(n))
print('3. the forecasting plot, All')
def fc(f, ev, s=None): return run(f, ev + [K(4)], s, call='fyFcPlot')
ev = [T_(5), K(8), K(8), K(22), XY(150, 100), T_(4), K(7), T_(5), K(8)]; many = lambda p: p.ns['f_FYFCEXSET']([round(1 + .37 * i, 2) for i in range(50)], [round(100 * math.exp(.05 * i) + 7 * math.sin(i), 2) for i in range(50)], 3, 1, 9)
for nm, st_ in (('6 pairs', None), ('50 pairs', many)):
    o, n = [fc(f, ev, st_) for f in (V, N)]; O(nm + ', seconds: plot, All, Right, Right, a dead key, a tap, PWR, Left, One, Right', sec(o))
    T(nm + ': a step under half a second (50 pairs: under 1.2)', max(sec(n)[2:5]) < (.5 if nm[0] == '6' else 1.2) and all(sh(a) == sh(b_) for a, b_ in zip(o.scr, n.scr)), sec(n)); T(nm + ': words before All', ('Drawing the curves ...' in [t for t, _ in n.busy]) and n.G['FIN_FCST'] == o.G['FIN_FCST'])
print('6. Amortization while PMT is ?')
def am(f, ev, s): return run(f, ev + [K(4)], s, call='fyAmrt')
def stale(p): p.ns['f_FYEXSET']([360, .4375, 250000, 0, 0], 0, 12, 0, 4); p.ns['f_FYSOLVE'](); p.G['FYR'][1] = .7; p.ns['f_FYSTALE']()   # as typing a new rate does
o, n = [am(f, [], stale) for f in (V, N)]; assert o.G['FYLIT'] == 4 and o.G['FYST'] == 0; O('rate now 0.70, PMT ?', line(o, 0, 'nterest ')[-1:] + line(o, 0, 'balance after')); T('says which register is missing and where a complete loan is (the words are ChatGPT\'s since round 133)', line(n, 0, 'still shows ?') == ['Classic 12C still shows ? for PMT.'] and n.has('Press Enter, then Examples, to use a complete loan.') and not n.G['FIN_AMRT'] and not widths(n), n.pages[0][1])
def solved(p): p.ns['f_FYEXSET']([360, .4375, 250000, 0, 0], 0, 12, 0, 4); p.ns['f_FYSOLVE']()
o, n = [am(f, [], solved) for f in (V, N)]; T('solved: the same schedule, with its i and PMT', o.G['FIN_AMRT'] == n.G['FIN_AMRT'] and n.has('i 0.4375%, PMT -1,380.51'), line(n, 0, 'PMT'))
print('7. the last payment')
def exact(p): p.ns['f_FYEXSET']([328, .875, 35000, -325, 0], 0, 12, 0, 1); p.ns['f_FYSOLVE']()
o, n = [am(f, [T_(5)], exact) for f in (V, N)]; O('n rounded up to 328', line(o, 1, 'balance after')); m = line(n, 1, 'alance after'); T('says so', m and m[0].endswith('; the last one is smaller') and m[0].split(';')[0].split(': ')[1] == line(o, 1, 'balance after')[0].split(' is ')[1][:-1] and not widths(n), m)
bal = 35000.0
for k in range(328): bal = round(bal + round(bal * .00875 + 1e-9, 2) - 325, 2)
T('the balance by a schedule in Python', '%.2f' % bal in m[0].replace('−', '-').replace(',', ''), bal)
def big(p): p.ns['f_FYEXSET']([360, .4375, 250000, -3000, 0], 0, 12, 0, 5); p.ns['f_FYSOLVE']()
n = am(N, [T_(5), T_(4)], big); T('paid off years before: the loan ends sooner; the first bar as before', line(n, 1, 'alance after')[0].endswith('; the loan ends sooner') and line(n, 2, 'balance after')[0].startswith('so the balance') and not widths(n), line(n, 1, 'alance after'))
print('8. help 2/3'); h = run(N, [K(30)] * 3, call='fyCfHelp'); t = ' '.join(h.pages[1][1]); O('for a loan (receive 1,000, pay 1,200) at 25%', 'NPV +40, though the flows cost 20%'); T('no rule on the sign without its condition (since round 133 the page gives none, and its example is an investment)', 'positive NPV' not in t and 'so it earns more than 10.5%' in t and not widths(h) and h.err is None)
print('9. linear programming')
def lp(f, g, c, s, mx): return run(f, [T_(6)] + [K(12)] * 45 + [K(4), K(4)], lambda p: p.ns['f_FYOPEXSET'](mx, g, c, s, ['', '', '', '']), call='fyOpPage')
o, n = [lp(f, [0, 1], [1, 0, 5, 1, 1, 1, 1, 1, 1], [2, 0, 0], 0) for f in (V, N)]; O('MIN P = y, x at least 5', line(o, 0, 'Best')); T('the edge of ties, on the page and on the plot', n.has('From there an edge goes on forever: each mix on it has this P.') and any('along its best edge' in t for t in n.all()) and any('at its best corner' in t for t in o.all()) and not widths(n), line(n, 0, 'Best') + line(n, 0, 'From there'))
import itertools
def brute(g, c, s, mx):   # does P stay at its best along some direction that never leaves the region? integers, exact
    ok = lambda u, v: all(s[k] == 0 or (c[3*k]*u + c[3*k+1]*v <= 0 if s[k] == 1 else c[3*k]*u + c[3*k+1]*v >= 0) for k in range(3))
    ds = [(1, 0), (0, 1)] + [(c[3*k+1], -c[3*k]) for k in range(3) if s[k]] + [(-c[3*k+1], c[3*k]) for k in range(3) if s[k]]
    return any(u >= 0 and v >= 0 and (u or v) and ok(u, v) and g[0]*u + g[1]*v == 0 for u, v in ds)
q = S(N, []); q.cur = {}; q.ns['f_FYINIT'](); bad = 0; cnt = [0, 0]; rng = random.Random(11)
for i in range(3000):
    c = [rng.randint(-3, 5) for _ in range(9)]; s_ = [rng.choice([0, 1, 2]) for _ in range(3)]
    for k in range(3): c[3*k] = c[3*k] or 1
    g = [rng.randint(-2, 3), rng.randint(-2, 3)]
    if g == [0, 0]: continue
    mx = rng.randint(0, 1); q.ns['f_FYOPEXSET'](mx, g, c, s_, ['', '', '', ''])
    if q.G['FYOPOK'] == 1: r = brute(g, c, s_, mx); cnt[r] += 1; bad += r != (q.G['FYOPRY'] == 1)
T('3,000 random problems: the sentence shows exactly when such an edge exists', bad == 0 and cnt[1] > 50, 'with a best mix: %d without, %d with' % tuple(cnt))
print('10. break-even'); be = lambda f, v: run(f, [K(4)], lambda p: (p.G.__setitem__('FYBEV', v), p.G.__setitem__('FYBELIT', 1), p.ns['f_FYBECALC']()), call='fyBrkev')
o, n = [be(f, [0, 299, 250, 150000, 10000]) for f in (V, N)]; O('PRICE 299', line(o, 0, 'Solved')); T('so sell 3,266', line(n, 0, 'Solved') == ['Solved: UNITS = 3,265.3061, so sell 3,266 (round up)'] and 3266 * 49 - 150000 >= 10000 > 3265 * 49 - 150000, line(n, 0, 'Solved'))
n = be(N, [0, 300, 250, 150000, 10000]); T('a whole number: as before, under the new top line', n.pages[0][1][1:] == be(V, [0, 300, 250, 150000, 10000]).pages[0][1][1:] and n.pages[0][1][0] == 'Set the PROFIT row to 0. Tap UNITS for break-even.', line(n, 0, 'Solved')); n = be(N, [0, 1.07, 1, 864197.5, 0]); T('a long one fits', 'round up' in line(n, 0, 'Solved')[0] and not widths(n), line(n, 0, 'Solved')); n = be(N, [0, 1.0007, 1, 86419.7531, 0]); T('no advice beside a whole number (12 digits do not decide its decimals)', 'round up' not in line(n, 0, 'Solved')[0], line(n, 0, 'Solved'))
print('11. depreciation'); de = lambda f: run(f, [K(4)], lambda p: p.ns['f_FYDPEXSET'](999999999.99, 0, 50, 200, 1), call='fyDeprc'); o, n = de(V), de(N); O('the table', [t for t in o.pages[0][1] if t[:2] in ('DB', 'SO', 'SL')][-3:]); T('the names, clear of the numbers', n.has('DB, declining balance, 200%') and n.has("SOYD, sum of years' digits") and n.has('SL, straight line') and not widths(n) and all(i[2] + tw(i[1], 1) + 4 < min(j[2] for j in n.scr[0] if j[0] == 'T' and j[3] == i[3] and j[2] > 100) for i in n.scr[0] if i[0] == 'T' and i[1][:4] in ('DB, ', 'SOYD', 'SL, ')))
T('every message box of these tests takes 5 lines or fewer', all(len(box_lines(m)) <= 5 for m in BOX), len(BOX))
print('random use, plain and with lists typed')
for li in ('', '1'):
    os.environ.pop('LISTS', None)
    if li: os.environ['LISTS'] = '1'
    e = {}; l = set(); lo = set()
    for f, s_ in ((N, l), (V, lo)):
        for sd in range(1, 9):
            w = Walker(f, seed=sd, events=250).go(); s_ |= {re.sub(r'line \d+', '', z) for z in w.overs}
            if w.err: e.setdefault(os.path.basename(f), set()).add(w.err)
    T('8 random walks of 250 events' + (' with lists' if li else ''), os.path.basename(N) not in e and l <= lo, [e, l] if e or l - lo else '')
end()
