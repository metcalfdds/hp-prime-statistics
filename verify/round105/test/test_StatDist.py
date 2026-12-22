"""test_StatDist.py -- round 105: StatDist beta ver02 against beta ver01. One check for each fault that was fixed.  (Since round 107 the new file is beta ver03.)"""
from fin5 import *
import subprocess
sys.path.insert(0, ROOT + 'tools')
from msgbox_fit_v1 import returned_lines
N = new('programs/StatDist_beta_ver03.txt'); V = old('programs/StatDist_beta_ver01.txt')
def Rn(*e): return [float(z) for z in subprocess.run(['Rscript', '-e', 'cat(sprintf("%.12f",c(' + ','.join(e) + ')))'], capture_output=True, text=True).stdout.split()]
def ses(f, d, tail, form, ev=(), **k):
    "one family: st_Run(d) with its defaults, the tail picked, the form filled"
    p = S(f, [P(tail), F(*form)] + list(ev), call='st_Run', args=(d, None, 0), **k); p.cur = {}; p.ns['f_ST_INIT'](); p.args = (d, p.ns['f_ST_DEF'](d), 0); return p.go()
ans = lambda p, k=2: [t for t in p.pages[k][1] if t.startswith('P(')][-1]
print('1. right entries refused')
C = [('Normal', 1, 1, (10000, 1, 10000), 'pnorm(10000,10000,1)'), ('LogNormal', 5, 1, (9, 1, 8000), 'plnorm(8000,9,1)'), ('LogNormal, an income', 5, 2, (10.8, .5, 9000), 'plnorm(9000,10.8,.5,lower=F)'),
     ('Exponential', 3, 1, (.00005, 9000), 'pexp(9000,.00005)'), ('Gamma', 24, 1, (100, 1000, 9000), 'pgamma(9000,100,scale=1000)'), ('Geometric', 17, 1, (.0002, 5000), 'pgeom(4999,.0002)'),
     ('Negative binomial', 26, 1, (1000, .05, 10000), 'pnbinom(10000,1000,.05)'), ('Laplace', 6, 1, (10000, 1, 9999), '.5*exp(-1)'), ('Gumbel', 11, 1, (10000, 1, 10000), 'exp(-1)'),
     ('Logistic', 14, 1, (10000, 1, 10000), 'plogis(0)'), ('Cauchy', 19, 1, (10000, 1, 10000), '.5'), ('Frechet', 20, 1, (3, 1000, 10000, 10000), '0'), ('LogNormal 100, 10', 5, 1, (100, 10, 100), '0')]
for n, d, t, fm, r in C:
    o = ses(V, d, t, fm, [K(4)]); q = ses(N, d, t, fm, [K(4)])
    if d == 1: O('N(10,000, 1), x = 10,000', o.said)
    if n == 'LogNormal 100, 10': O(n, o.said); T(n + ': drawn', not q.said and q.err is None and ans(q) == 'P(X ≤ 100) < 0.000001', ans(q) + ' | R: pnorm((log(100) - 100)/10) = %.1e' % 0.5 * 1 if False else ans(q)); continue
    a = ans(q) if len(q.pages) > 2 else str(q.said); x = Rn(r)[0]; v = float(a.split(' = ')[-1].split(' < ')[-1]); ok = (abs(v - x) < 6e-7) if ' < 0.000001' not in a else x < 1e-6
    T(n + ' ' + str(fm), o.said and ('must be from -10,000' in o.said[0] or n == 'Frechet') and q.err is None and not q.said and ok and not (set(widths(q)) - set(widths(ses(V, d, t, st_ := (fm[:-1] + (fm[-1],)), [K(4)])))), a + ' | R %.6f' % x)
def btw(f, d, par, ab, ev): p = S(f, [P(3), F(*par), F(*ab)] + ev, call='st_Run'); p.cur = {}; p.ns['f_ST_INIT'](); p.args = (d, p.ns['f_ST_DEF'](d), 0); return p.go()
q = btw(N, 1, (0, 1), (-20000, 1), []); T('a typed bound past 10,000 is still refused', q.said == ['x must be from -10,000 to 10,000 here.'], q.said)
q = btw(N, 1, (10000, 1), (None, None), [K(4)]); T('Between with the bounds that the form offers', not q.said and '0.682689' in ans(q, 3), ans(q, 3))
print('2. time on a G1, seconds')
def tm(f, d):
    p = S(f, [P(1), F(), K(50), K(47), K(47), T_(6), T_(3), K(4)], call='st_Run'); p.cur = {}; p.ns['f_ST_INIT'](); p.args = (d, p.ns['f_ST_DEF'](d), 0); p.nst = 0; p.go(); assert p.err is None, p.err; return p
for d, n, lim in ((24, 'Gamma', 8), (25, 'Beta', 6.5), (9, 'Fisher F', 6), (1, 'Normal', 1.5)):
    a, b_ = tm(V, d), tm(N, d); ca, cb = [[round(z[2] * G1, 1) for z in p.pages[2:]] for p in (a, b_)]
    O(n + ': first plot, zoom, refit, refit again, More, CDF', ca[:6]); T(n, cb[0] < lim and cb[3] < .7 and cb[1] < ca[1] and cb[2] < ca[2] and cb[0] + cb[5] < ca[0] + ca[5] + .05, cb[:6])
    sh = lambda s_: [i[:6] for i in s_ if i[0] in 'LRP']; T(n + ': the same pictures, dot for dot, the CDF curve too', all(sh(x) == sh(y) for x, y in zip(a.scr[2:8], b_.scr[2:8])))
class W2(S):
    def b_TEXTOUT_P(s, t, *a):
        if t == 'Working ...': s.busy.append(s.nst - s.mark)
        return Prog.b_TEXTOUT_P(s, t, *a)
p = W2(N, [P(1), F(), K(50), K(4)], call='st_Run'); p.cur = {}; p.ns['f_ST_INIT'](); p.args = (24, p.ns['f_ST_DEF'](24), 0); p.go(); T('"Working ..." within a tenth of a second of the form', p.busy and p.busy[0] < 600, p.busy)
bad = []; rng = random.Random(8)
for d in range(1, 28):       # a drag shows the number of the version before, at every column, with the CDF curve off and on
    r = []
    for f in (V, N):
        p = S(f, [], call='st_Run'); p.cur = {}; p.ns['f_ST_INIT'](); G = p.G; G['STID'] = d; df = p.ns['f_ST_DEF'](d); G['STPAR'] = df[:3]; G['STXV'], G['STAV'], G['STBV'] = df[3:]; G['STTL'] = 1; G['STDISC'] = p.ns['f_ST_DISC'](d); p.ns['f_ST_FIT'](1); p.ns['f_ST_CACHE'](); G['STDRG'] = 1; o_ = []
        for cdf in (0, 1):
            G['STOVC'] = cdf
            if cdf and f == N and not G['STDISC']: p.ns['f_ST_CDFILL']()
            for c in (40, 73, 120, 177, 203, 260, 314):
                v = p.ns['f_ST_VAL'](c); o_ += [p.ns['f_ST_CDFAT'](v), p.ns['f_ST_SFAT'](v)]
        r.append(o_)
    if max(abs(x - y) for x, y in zip(*r)) > 1e-10: bad.append((d, max(abs(x - y) for x, y in zip(*r))))
T('all 27 families: F(x) and P(X > x) under a drag as before (to 1E-10)', not bad, bad)
print('3, 6. between, for a count; the names x and k')
def men(f, d): return ses(f, d, 1, (), [T_(6), T_(6), T_(6), K(4)])
o, q = men(V, 15), men(N, 15); O('menu', o.menus2[0][1]); T('Binomial: menu', q.menus2[0][1][:3] == ['Lower tail: P(X ≤ k)', 'Upper tail: P(X > k)', 'Between: P(a ≤ X ≤ b)'], q.menus2[0][1])
key = lambda p: [i[1] for i in p.scr[2] if i[0] == 'M'][-1][:3]; T('Binomial: soft key', key(q)[2] == 'a≤X≤b' and key(o)[2] == 'a<X<b', key(q)); q = men(N, 1); T('Normal: menu x, and a < X < b stays', q.menus2[0][1][:3] == ['Lower tail: P(X ≤ x)', 'Upper tail: P(X > x)', 'Between: P(a < X < b)'] and key(q)[2] == 'a<X<b')
q = btw(N, 15, (10, .3), (2, 5), [K(4)]); x = Rn('sum(dbinom(2:5,10,.3))', 'sum(dbinom(3:4,10,.3))'); T('n = 10, p = 0.3, 2 and 5: both ends counted, as the menu now says', '%.6f' % x[0] in ans(q, 3), ans(q, 3) + ' | R %.6f, without the ends %.6f' % tuple(x))
q = btw(N, 16, (4,), (2, 5), [K(4)]); x = Rn('sum(dpois(2:5,4))'); T('Poisson 4', '%.6f' % x[0] in ans(q, 3), ans(q, 3))
h = S(N, [K(30)] * 4, call='st_show_help').go(); T('help 2/4 says it, on the page', 'ends are counted.' in ' '.join(h.pages[1][1]) and not widths(h) and h.err is None)
print("4. the LogNormal's mu"); o = ses(V, 5, 1, (-100, 1, 1)); q = ses(N, 5, 1, (-100, 1, 1)); O('mu -100, the form says -100 to 100', o.said); T('the range', q.said == ['For the LogNormal, μ must be from -15 to 100 here.'] and any('-15 to 100' in str(z) for z in q.forms2), q.said)
T('mu -15 is taken at sd 0.001 to 10', all(not ses(N, 5, 1, (-15, s_, 1e-6), [K(4)]).said for s_ in (.001, .01, .1, 1, 10)))
print('5. a probability just below 1'); o = ses(V, 1, 2, (10, 1, 2), [K(4)]); q = ses(N, 1, 2, (10, 1, 2), [T_(6), T_(2), K(30), K(4)]); O('N(10, 1), P(X > 2)', ans(o)); T('> 0.999999', ans(q) == 'P(X > 2) > 0.999999' and any('P(X > 2.0000) > 0.999999' in t for t in q.pages[4][1]), [ans(q), q.pages[4][1][-2:], 'R: 1 - %.1e' % 6.2e-16])
q = ses(N, 15, 1, (10, .3, 10), [K(4)]); T('Binomial n = 10, P(X ≤ 10) is 1', ans(q) == 'P(X ≤ 10) = 1.000000', ans(q)); q = ses(N, 15, 2, (50, .9, 5), [K(4)]); T('Binomial 50, 0.9, P(X > 5)', ans(q).endswith('> 0.999999'), ans(q))
q = btw(N, 2, (0, 1), (0, 1), [K(4)]); T('Uniform, all of it, is 1', ans(q, 3).endswith('= 1.000000'), ans(q, 3)); q = ses(N, 3, 1, (1, 40), [K(4)]); T('Exponential, P(X ≤ 40)', ans(q).endswith('> 0.999999'), ans(q)); q = ses(N, 1, 1, (0, 1, 1.96), [K(4)]); T('an ordinary one as before', ans(q) == ans(ses(V, 1, 1, (0, 1, 1.96), [K(4)])) == 'P(X ≤ 1.96) = 0.975002', ans(q))
print('7. the line in Home')
def home(f): return S(f, [P('Common'), P(1), P(1), F(0, 1, 1.96), K(4), P('Exit')]).go()
O('returned', home(V).ret); r = home(N); T('names the distribution', r.ret == 'StatDist: Normal, μ = 0, σ = 1: P(X ≤ 1.96) = 0.975002', r.ret)
mx = 0; rng = random.Random(6); q = S(N, [], call='st_Run'); q.cur = {}; q.ns['f_ST_INIT'](); G = q.G; seen = 0
rv = lambda: rng.choice([lambda: rng.randint(1, 1000), lambda: round(rng.uniform(0, 1000), 4), lambda: rng.uniform(0.0001, 1), lambda: -round(rng.uniform(1000, 9999), 4)])()
q.ns['f_ST_PROB'] = lambda: 0.123456; q.ns['f_ST_PDFAT'] = lambda x: 0.123456
for i in range(1500):
    d = rng.randint(1, 27); G['STID'] = d; G['STPAR'] = [rv(), rv(), rv()]; G['STDISC'] = q.ns['f_ST_DISC'](d); G['STTL'] = rng.randint(1, 3); G['STMU'] = G['STVR'] = 1
    G['STXV'], G['STAV'], G['STBV'] = [rng.randint(0, 9999) if G['STDISC'] else rv() for _ in range(3)]; q.ns['f_ST_PANEL'](); mx = max(mx, len(returned_lines('StatDist_beta_ver03', ('StatDist: ' + G['STLAST']).replace('η', 'μ')))); seen += ', ' in G['STLAST'].split(':')[0]
T('1,500 random plots: the box of the Program Catalog holds the line (5 lines)', mx <= 5, 'most lines %d; with its parameters %d of 1,500' % (mx, seen))
print('8. American spelling')
c_ = [open(f, encoding='utf-8').read().split('BEGIN', 1)[1] for f in (V, N)]
O('"re-offence" in the code', [c_[0].count('re-offence')]); T('"re-offense" in its place', c_[1].count('re-offence') == 0 and c_[1].count('time to re-offense') == c_[0].count('time to re-offence'), c_[1].count('time to re-offense'))
print('random use, plain and with lists typed')
for li in ('', '1'):
    os.environ.pop('LISTS', None)
    if li: os.environ['LISTS'] = '1'
    e = {}; l = set(); lo = set()
    for f, s_ in ((N, l), (V, lo)):
        for sd in range(1, 7):
            w = Walker(f, seed=sd, events=120, maxst=8e6).go(); s_ |= {re.sub(r'line \d+', '', z) for z in w.overs}
            if w.err: e.setdefault(os.path.basename(f), set()).add(w.err)
    T('6 random walks of 120 events' + (' with lists' if li else ''), os.path.basename(N) not in e and l <= lo, [e, l, lo] if e or l - lo else '')
end()
