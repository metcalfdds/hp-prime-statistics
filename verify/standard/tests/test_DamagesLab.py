"""test_DamagesLab.py: DamagesLab beta ver05 against points 1 to 3 of verify/standard/README.md, in the second runner.
Independent numbers: 50-digit decimals that discount every payment on its own date, a bank account carried forward payment by
payment, the worked table of the Federal Judicial Center's guide, and FinanceLab itself, run on the numbers that DamagesLab gives."""
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
import copy, random
from kit_lab import *
getcontext().prec = 50
FILE = next(p for p in ('candidates/DamagesLab_beta_ver05.txt', 'programs/DamagesLab_beta_ver05.txt') if os.path.exists(REPO + p))
L = Lab(FILE, 'DAMAGESLAB')
E1 = [K(30)]; END = [K(4)]; OUT = [K(4), K(4)]; MI, TI, DV = '\u2212', '\u00d7', '\u00f7'
CASE = lambda *a: [S(2), F(*a)]; M = lambda n: [S(6), P(n)]; TIM = lambda t: M(2) + ([S(t + 1)] if t else []) + [K(4)]
one = lambda t: mi(re.sub(' +', ' ', ' '.join(t)))       # the runner writes a hyphen where the calculator writes a minus sign
d_ = lambda x: D(str(x))
WHEN = lambda k, T: D(k) - D(T) / 2                                    # years from today to payment k
def pay(W, g, k, T): return d_(W) * (1 + d_(g) / 100) ** WHEN(k, T)
def now(W, g, r, k, T): return pay(W, g, k, T) / (1 + d_(r) / 100) ** WHEN(k, T)
def lump(W, N, g, r, T=0): return sum(now(W, g, r, k, T) for k in range(1, N + 1))
def total(W, N, g, T=0): return sum(pay(W, g, k, T) for k in range(1, N + 1))
def net(g, r): return 100 * ((1 + d_(r) / 100) / (1 + d_(g) / 100) - 1)
def rd(x, n=0): return x.quantize(D(1).scaleb(-n), ROUND_HALF_UP)
def tx(x, n=9): s = '{:,.{}f}'.format(rd(d_(x), n), n); s = s.rstrip('0').rstrip('.') if '.' in s else s; return ('0' if s in ('-0', '') else s).replace('-', MI)
usd = lambda x: '${:,}'.format(int(rd(x)))
def near(t, x, rel=D('2E-11')):
    "the dollars t, as shown, are x rounded; in 12 digits a sum of 50 payments may miss the last place of a very large one"
    return abs(D(t.replace('$', '').replace(',', '')) - x) <= D('0.5') + abs(x) * rel
def acct(W, N, g, r, T):
    "a bank account carried forward: what is left after each year when the lump sum earns r and each payment comes out on its day"
    b = lump(W, N, g, r, T); q = 1 + d_(r) / 100; out = [b]; t = D(T) / 2
    for k in range(1, N + 1): b = (b * q ** (1 - t) - pay(W, g, k, T)) * q ** t; out.append(b)
    return out
YRS = lambda n: '1 year' if n == 1 else '%d years' % n
WH = ('at the end of', 'in the middle of', 'at the start of')

# ---- point 2: the model, apart from the program ----
CASES = [(50000, 20, 3, 5, 0), (50000, 20, 3, 5, 1), (50000, 20, 3, 5, 2), (1000, 1, -5, 15, 0), (500000, 50, 10, 0, 0), (500000, 50, 10, 0, 1), (500000, 50, 10, 0, 2), (1000, 50, -5, 15, 1), (500000, 50, -5, 15, 2), (72345, 33, 4, 4, 0), (72345, 33, 4, 4, 1), (72345, 33, 4, 4, 2), (50000, 1, 0, 0, 0), (50000, 50, 0, 0, 1),
         (61250, 7, 2.375, 6.125, 0), (61250, 7, 2.375, 6.125, 1), (99999, 41, 3.001, 3, 0), (99999, 41, 3, 3.001, 2), (123456, 29, -4.875, 0.125, 1), (400001, 50, 9.875, 14.875, 0), (45678, 12, 0, 7.5, 2), (31000, 38, 3.25, 0, 0)]
b = [(c, a[-1]) for c in CASES for a in [acct(*c)] if abs(a[-1]) > D('1E-20') or min(a[:-1]) <= 0]
C.ok('an account opened with the lump sum, carried forward with interest and payments, ends at 0 for all %d cases and not before' % len(CASES), not b, b[:1] or '')
b = [c for c in CASES if abs(sum(d_(c[0]) / (1 + net(c[2], c[3]) / 100) ** WHEN(k, c[4]) for k in range(1, c[1] + 1)) - lump(*c)) > D('1E-20')]
C.ok('level payments of today\'s pay at the net discount rate give the same lump sum', not b, b)
C.ok('Table 2, p. 453, of the guide (Reference Manual on Scientific Evidence, 3rd ed.) shows $100, $105 and $110 for years 0, 1 and 2. The test uses exact 5% growth, so year 2 is $110.25. Discounting at 5% gives $100 per payment and $300 total', lump(100, 3, 5, 5, 2) == 300 and [pay(100, 5, k, 2) for k in (1, 2, 3)] == [100, 105, D('110.25')] and [now(100, 5, 5, k, 2) for k in (1, 2, 3)] == [100] * 3)
infl = lambda x, i: ((1 + d_(x) / 100) / (1 + d_(i) / 100) - 1) * 100
b = [(c, i) for c in CASES for i in (2, 3.5) if abs(lump(c[0], c[1], infl(c[2], i), infl(c[3], i), c[4]) - lump(*c)) > D('1E-18')]
C.ok('inflation taken out of both rates in the same way leaves every lump sum as it was, whenever in the year the payments fall', not b, b)

# ---- point 2: every page for a case ----
EX = ((4, 4), (2.5, 5.5))
def case(W, N, g, r, T, prec=False, ex=EX):
    first = (W, N, g, r) == (50000, 20, 3, 5); bank = sorted({1, 2, N // 2, N - 1, N} & set(range(1, N + 1)))
    ev = E1 + TIM(T) + ([] if first else CASE(W, N, g, r)) + [S(1)] + ([S(1), F(*ex[0]), S(2), F(*ex[1])] if ex != EX else []) + [K(4), S(3), K(4), S(4)] + [K(8)] * (N - 1) + [K(4)] + M(3) + [K(4)] + END
    s = L.run(ev, prec=prec); bad = []
    if s.err or s.left or s.msgs: return [(s.err, s.left, s.msgs)]
    pg = [txt(s, i) for i in pages(s)]; al = [one(t) for t in pg]; X, A, j = lump(W, N, g, r, T), total(W, N, g, T), net(g, r)
    def want(t, *z): bad.extend([(w, t[:700]) for w in z if w not in t])
    def money(t, before, x, after=''):
        m = re.search(re.escape(before) + r'(\$[\d,]+)' + re.escape(after), t); bad.extend([] if m and near(m.group(1), x) else [(before, m and m.group(1), str(x)[:20], t[:300])])
    i0 = max(i for i, t in enumerate(pg) if t[0] == 'Two Honest Experts') - 1
    while pg[i0][0] != 'DamagesLab': i0 -= 1
    mn = al[i0]; want(mn, ' %s%% ' % tx(g), ' %s%% ' % tx(r), '%s a year today. %s. Paid %s each year.' % (usd(d_(W)), YRS(N), WH[T]))
    money(mn, 'Total lost pay = ', A); money(mn, 'Lump sum today = ', X); money(mn, 'Year %d: the pay is ' % N, pay(W, g, N, T), '.'); money(mn, '. It is worth ', now(W, g, r, N, T), ' today.')
    # the bars: height of the pay and of its worth, against the tallest
    top = max([pay(W, g, k, T) for k in (1, N)] + [now(W, g, r, k, T) for k in (1, N)]); q = s.screens[pages(s)[i0]][1]; slot = min(30, 304 // N)
    for k in range(1, N + 1):
        x = 8 + slot * (k - 1); hs = [z[4] - z[2] + 1 for z in q if z[0] == 'R' and z[1] == x and z[4] == 178]; w = [h for h in (62 * pay(W, g, k, T) / top, 62 * now(W, g, r, k, T) / top)]
        w = [h for h in w if h >= D('0.5')]; bad += [] if len(hs) in (len(w), len(w) + (1 if min(w + [D(1)]) < D('0.51') else 0)) and all(abs(a_ - b_) <= D('0.51') for a_, b_ in zip(hs, w)) else [('bar', k, hs, w)]
    # the experts
    a_, b_ = ex; e = al[max(i for i, t in enumerate(pg) if t[0] == 'Two Honest Experts')]; Z = lambda gg, rr: rd(lump(W, N, gg, rr, T))
    AA, BB, GB, RB = Z(*a_), Z(*b_), Z(b_[0], a_[1]), Z(a_[0], b_[1])
    how = lambda y: 'falls by ' if y < AA else 'rises by '
    money(e, 'Expert A ', AA); money(e, 'Expert B ', BB); m = re.findall(r"A with B's (?:discount|growth) (\$[\d,]+)", e); bad += [] if len(m) == 2 and near(m[0], RB) and near(m[1], GB) else [('cells', m)]
    two = lambda t, x: bad.extend([] if abs(D(t.replace('$', '').replace(',', '')) - abs(x)) <= 1 else [('gap', t, x)])
    if AA != BB: two(re.search(r'The estimates are (\$[\d,]+) apart', e).group(1), AA - BB)
    for w, y in (('pay growth', GB), ('discount rate', RB)):
        m = re.search("Change only A's " + w + r" to B's. A's estimate (falls by |rises by |does not change)(\$[\d,]+)?", e)
        if y == AA: bad += [] if m and m.group(1) == 'does not change' else [(w, e)]
        elif abs(y - AA) > 1: bad += [] if m and m.group(1) == how(y) else [(w, m and m.group(0))]; two(m.group(2), y - AA)
    want(e, 'A: %s%%' % tx(a_[0]), 'A: %s%%' % tx(a_[1]), 'B: %s%%' % tx(b_[0]), 'B: %s%%' % tx(b_[1]), 'One worker: %s a year today, %s of lost pay.' % (usd(d_(W)), YRS(N)))
    # the graph
    gi = next(i for i, t in enumerate(pg) if t[0] == 'How Much Do the Rates Matter?'); t = al[gi]; q = s.screens[pages(s)[gi]][1]
    money(t, 'At %s%%, the lump sum is ' % tx(r), X, '.'); want(t, 'pay growth %s%%.' % tx(g), 'Dashes: equal rates, %d %s %s.' % (N, TI, usd(d_(W))))
    for lab, y in (('Discount rate +1 percentage point = ', lump(W, N, g, d_(r) + 1, T)), ('Pay growth +1 percentage point = ', lump(W, N, d_(g) + 1, r, T))):
        money(t, lab, y); m = re.search(re.escape(lab) + r'\$[\d,]+, (?:(up|down) ([\d,.]+)%|(no change))\.', t); ch = 100 * (rd(y) - rd(X)) / rd(X)
        if ch == 0 or m and m.group(3): bad += [] if ch == 0 and m and m.group(3) and T == 2 and N == 1 else [(lab, m and m.group(0), ch)]; continue
        bad += [] if m and abs(D(m.group(2).replace(',', '')) - abs(ch)) <= D('0.0501') and (m.group(1) == ('down' if ch < 0 else 'up') or abs(ch) < D('0.06')) else [(lab, m and m.group(0), ch)]
    lab = [z[1] for z in q if z[0] == 'T' and z[1].startswith('$') and z[2] < 66 and z[3] > 25]; top = D(re.sub('[$,]| million', '', lab[-1])) * (10 ** 6 if 'million' in lab[-1] else 1)
    f0, eq = lump(W, N, g, 0, T), D(N) * W; bad += [] if max(f0, eq) <= top * D('1.0000001') and top <= 4 * max(f0, eq) and 2 <= len(lab) <= 5 and lab[0] == '$0' else [('axis', lab, f0, eq)]
    y_ = lambda v: 142 - 104 * v / top
    cur = [z for z in q if z[0] == 'L' and z[5] == s.G['DJBLUE']][::2]
    for i, z in enumerate(cur, 1):
        if z[1] != 66 + 4 * i or abs(z[4] - y_(lump(W, N, g, D(i) / 4, T))) > D('0.51'): bad.append(('curve', i, z)); break
    bad += [] if len(cur) == 60 else [('points', len(cur))]
    dot = [z for z in q if z[0] == 'R' and z[3] - z[1] == 6 and z[4] - z[2] == 6]; bad += [] if len(dot) == 1 and abs(dot[0][1] + 3 - (70 + 16 * d_(r))) <= D('0.5') and abs(dot[0][2] + 3 - y_(X)) <= D('0.51') else [('dot', dot)]
    dash = {z[2] for z in q if z[0] == 'L' and z[5] == s.G['DJMAG']}; bad += [] if len(dash) == 1 and abs(dash.pop() - y_(eq)) <= D('0.51') else [('dashes',)]
    # the bank, every year
    bk = [i for i, t in enumerate(pg) if t[0] == 'Put the Lump Sum in the Bank']; ac = acct(W, N, g, r, T); mx = max(ac)
    if len(bk) != N: bad.append(('bank pages', len(bk)))
    for k, i in enumerate(bk, 1):
        t = al[i]; v = [re.search(w + r' (\$' + MI + r'?[\d,]+)', t) for w in ('Starting balance', 'Plus interest earned', 'Minus lost pay withdrawn', 'Ending balance')]
        want(t, 'Year %d of %d' % (k, N), 'earns %s%% a year. The worker withdraws pay %s each year. Amounts are in whole dollars.' % (tx(r), WH[T]))
        if not all(v): bad.append(('bank', k, t)); break
        n_ = [int(z.group(1).replace('$', '').replace(',', '').replace(MI, '-')) for z in v]; inte = ac[k] + pay(W, g, k, T) - ac[k - 1]
        if not (near(str(n_[0]), ac[k - 1]) and (near(str(n_[2]), pay(W, g, k, T)) or n_[1] == 0 and abs(n_[2] - pay(W, g, k, T)) <= D('1.51')) and near(str(n_[3]), ac[k]) and n_[0] + n_[1] - n_[2] == n_[3] and abs(n_[1] - inte) <= D('1.51') + mx * D('4E-11') and n_[1] >= 0): bad.append(('bank', k, n_, [str(z)[:14] for z in (ac[k - 1], inte, pay(W, g, k, T), ac[k])])); break
        if ('The last payment leaves $0. The lump sum was just enough.' in t) != (k == N): bad.append(('last year', k))
        hs = {z[1]: z[4] - z[2] + 1 for z in s.screens[pages(s)[i]][1] if z[0] == 'R' and z[4] == 118}; sl = min(30, 304 // (N + 1))
        if any(abs(hs.get(8 + sl * m_, 0) - 68 * ac[m_] / mx) > D('0.51') for m_ in range(N + 1)): bad.append(('bank bars', k)); break
    # FinanceLab
    t = al[-2]; f = lump(W, N, g, r, 0 if T == 1 else T); m = re.search(r'PV to the nearest dollar = ' + MI + r'([\d,]+)\. ', t)
    bad += [] if m and near(m.group(1), f) else [('FinanceLab', m and m.group(1), f)]
    want(t, 'n %d years of lost pay' % N, 'i %s net discount rate (%%)' % tx(j), 'PMT {:,} current annual pay'.format(W), 'choose %s.' % ('Begin' if T == 2 else 'End'))
    want(t, *(['For midyear, multiply the deposit by %s, the square root of (1 + i %s 100), to get ' % (tx((1 + rd(j, 9) / 100).sqrt()), DV)] if T == 1 else ['Here i = 100 %s (%s %s %s %s 1).' % (TI, tx(1 + d_(r) / 100), DV, tx(1 + d_(g) / 100), MI)]))
    if T == 1: money(t, 'to get ', X, '.')
    V = s.G['DMG_VALS']; w = [W, N, g, r, 1 - T / 2, rd(A), rd(X), rd(j, 9), AA, BB, 0, 0]
    if len(V) != 12 or any(abs(D(repr(float(a))) - d_(b__)) > D('1E-9') + abs(d_(b__)) * D('2E-11') + (1 if i in (5, 6, 8, 9) and abs(d_(b__)) > 10 ** 9 else 0) for i, (a, b__) in enumerate(zip(V, w))): bad.append(('DMG_VALS', V, w))
    m = re.fullmatch(r'DamagesLab\. The lump sum is (\$[\d,]+)\. See DMG_VALS', s.ret or ''); bad += [] if m and near(m.group(1), X) else [('returned', s.ret)]
    return bad
part = os.environ.get('PART', 'all')
if part in ('all', '1'):
    b = [(c, z) for c in CASES for z in [case(*c)] if z]; C.ok('%d cases, each at every page: the first page with its bars, the experts, the graph with its curve, every year of the bank, FinanceLab\'s numbers, DMG_VALS and the returned line' % len(CASES), not b, b[:1] or '')
rng = random.Random(7); RND = [(rng.randint(1000, 500000), rng.randint(1, 50), rng.randint(-5000, 10000) / 1000, rng.randint(0, 15000) / 1000, rng.randint(0, 2)) for _ in range(40)]
if part in ('all', '2'):
    b = [(c, z) for c in CASES[::2] + RND[:15] for z in [case(*c, prec=True)] if z]; C.ok('  the same with every result rounded to the 12 digits that the calculator keeps, %d cases, 15 of them at random' % len(CASES[::2] + RND[:15]), not b, b[:1] or '')
if part in ('all', '3'):
    XX = [((-5, 0), (10, 15)), ((10, 0), (-5, 15)), ((3, 5), (3, 5)), ((3, 3), (5, 5)), ((2.375, 6.125), (2.375, 4)), ((1, 7.777), (4.321, 7.777))]
    b = [(c, x, z) for c, x in zip(RND[15:], XX * 5) for z in [case(*c, ex=x)] if z]; C.ok('  %d cases at random with other experts: higher, lower, equal answers, one rate in common' % len(RND[15:]), not b, b[:1] or '')
if part not in ('all', '4'): C.end()

# ---- its numbers in FinanceLab itself ----
sys.path.insert(0, REPO + 'verify/round105/test')
import fin5
FL = fin5.S(fin5.new('programs/FinanceLab_beta_ver18.txt'), [], maxst=10 ** 12)
def finl(call, ev, pre):
    p = FL; p.q2 = list(ev) + [K(4)]; p.pages = []; p.said = []; p.menus2 = []; p.forms2 = []; p.scr = []; p.busy = []; p.ret = None; p.mark = p.nst; p.cur = {}; p.ln = 0; p.ns['f_FYINIT'](); pre(p); p.call = call; p.go(); return p
bad = []; n = cents = 0
for prec in (False, True):
    FL.prec = prec
    for W, N, g, r, T in CASES + RND:
        s = L.run(E1 + TIM(T) + CASE(W, N, g, r) + M(3) + [K(4)] + END, prec=prec); t = one(txt(s, pages(s)[-2]))
        i = float(re.search(r' i (' + MI + r'?[\d.]+) net', t).group(1).replace(MI, '-')); w = re.search(r'PV to the nearest dollar = (' + MI + r'[\d,]+)\. ', t).group(1); n += 1
        p = finl('fyClassic', [fin5.T_(6)], lambda p: p.ns['f_FYEXSET']([N, i, 0, W, 0], 1 if T == 2 else 0, 1, 0, 3)); a = next((mi(z) for z in p.pages[-1][1] if 'PV = ' in z), str(p.pages[-1][1]) + str(p.said)); m = re.search(r'PV = (' + MI + r'[\d,]*\.?\d*(?:E\d+)?)', a)
        v = lambda z: D(z.replace(',', '').replace(MI, '-').rstrip('.'))
        u = D(1).scaleb(v(m.group(1)).as_tuple().exponent) / 2 if m else 0; cents += bool(m) and '.' in m.group(1) and 'E' not in m.group(1)
        if not m or abs(v(m.group(1)) - v(w)) > D('0.5') + u or ('E' in m.group(1)) and 'Large amounts may use E.' not in t: bad.append(((W, N, g, r, T), i, w, a))
C.ok('FinanceLab beta ver18, run on the five numbers of the page, gives the PV that the page names, to the dollar or to the last digit that FinanceLab shows: %d times, %d of them shown in cents' % (n, cents), not bad, bad[:2] or '')
FL.prec = False; bad = []
for W, N, g, r, T in [c for c in CASES if c[4] == 0] + [(c[0], c[1], c[2], c[3], 0) for c in RND[:10]]:
    fl = [0] + [float(rd(pay(W, g, k, 0), 2)) for k in range(1, N + 1)]; p = finl('fyCflo', [], lambda p: p.ns['f_FYCFEXSET'](fl, [1] * (N + 1), r, 1)); v = p.G['FIN_CFLO'] if 'FIN_CFLO' in p.G else p.H.get('FIN_CFLO')
    if not v or abs(D(repr(v[0])) - lump(W, N, g, r)) > D('0.3') or abs(D(repr(v[3])) - total(W, N, g)) > D('0.3'): bad.append(((W, N, g, r), v, lump(W, N, g, r)))
C.ok('FinanceLab\'s Cash flows page, given each year\'s pay to the cent, has the lump sum as its NPV and the pay added up as its TOTAL', not bad, bad[:1] or '')

# ---- the arrow keys, the boxes, the taps ----
w = lambda r: (r.G['DJG'], r.G['DJR']); st = lambda r: (r.G['DJW'], r.G['DJN'], r.G['DJG'], r.G['DJR'])
def walk(k, n, pre=()): return [w(L.run(E1 + list(pre) + [K(k)] * j + END)) for j in range(n)]
C.ok('Up and Down step the pay growth by half a percent, Left and Right the discount rate, and each stops at its end', [a for a, _ in walk(2, 17)] == [3 + j / 2 for j in range(15)] + [10] * 2 and [a for a, _ in walk(12, 19)] == [3 - j / 2 for j in range(17)] + [-5] * 2 and [x for _, x in walk(7, 13)] == [5 - j / 2 for j in range(11)] + [0] * 2 and [x for _, x in walk(8, 23)] == [5 + j / 2 for j in range(21)] + [15] * 2)
r = L.run(E1 + [K(2)] * 15 + [K(12)] * 31 + [K(7)] * 11 + [K(8)] * 31 + END); C.ok('  with a note on the page at each end', len(find(r, 'Choose yearly pay growth from ' + MI + '5% to 10% a year.')) == 2 and len(find(r, 'Choose a yearly discount rate from 0% to 15%.')) == 2)
C.ok('  the boxes with a minus and a plus do the same', [w(L.run(E1 + [TAP(x, y)] + END)) for x, y in ((266, 29), (300, 29), (266, 64), (300, 64))] == [(2.5, 5), (3.5, 5), (3, 4.5), (3, 5.5)])
C.ok('  a tap beside them changes no rate', all(w(L.run(E1 + [TAP(x, y)] + END)) == (3, 5) for x, y in ((10, 30), (200, 30), (300, 47), (300, 100), (160, 200))))
C.ok('  from a typed 2.375% and 6.125% an arrow goes to the next half percent', [w(L.run(E1 + CASE(50000, 20, 2.375, 6.125) + [K(k)] + END)) for k in (2, 12, 8, 7)] == [(2.5, 6.125), (2, 6.125), (2.375, 6.5), (2.375, 6)])
b = []
for N in (1, 2, 7, 20, 33, 50):
    sl = min(30, 304 // N)
    for k in sorted({1, 2, N // 2 + 1, N} & set(range(1, N + 1))):
        for x in (8 + sl * (k - 1), 8 + sl * (k - 1) + sl - 3):
            r = L.run(E1 + CASE(50000, N, 3, 5) + [TAP(x, 150)] + END); t = one(last(r))
            if 'Year %d: the pay is %s. It is worth %s today.' % (k, usd(pay(50000, 3, k, 0)), usd(now(50000, 3, 5, k, 0))) not in t: b.append((N, k, x, t[-200:]))
C.ok('a tap on a bar gives that year\'s pay and what it is worth today', not b and L.run(E1 + CASE(50000, 5, 3, 5) + [TAP(300, 150)] + END).G['DJY'] == 5, b[:1] or '')
b = [(x, z) for x in range(62, 320, 5) for z in [L.run(E1 + [S(3), TAP(x, 90)] + OUT).G['DJR']] if z != max(0, min(15, math.floor((x - 70) / 8 + .5) / 2))]
C.ok('a tap on the graph sets the discount rate to the nearest half percent, and one outside it changes nothing', not b and w(L.run(E1 + [S(3), TAP(30, 90), TAP(200, 190), TAP(200, 10)] + OUT)) == (3, 5), b)
r = L.run(E1 + [S(3), K(2), K(2), K(12), K(8), K(8), K(7), S(1), F(60000, 10, 1, 2), S(4), K(4)] + OUT); C.ok('the arrow keys, Case and Bank work from the graph', st(r) == (60000, 10, 1, 2) and find(r, 'pay growth 4%.') != [] and find(r, 'At 6%, the lump sum') != [] and find(r, 'Year 1 of 10') != [] and not r.err)
r = L.run(E1 + [S(3)] + [K(2)] * 15 + [K(8)] * 21 + OUT); C.ok('  with the notes at the ends', find(r, 'Choose yearly pay growth') != [] and find(r, 'Choose a yearly discount rate') != [])
yr = lambda *e: re.search(r'Year (\d+) of', one(txt(q_ := L.run(E1 + [S(4)] + list(e) + OUT), pages(q_)[-2]))).group(1)
C.ok('in the bank Prev, Next, First, Last, the arrows and a tap on a bar choose the year, from 1 to the last', [yr(), yr(S(1)), yr(K(7)), yr(S(2)), yr(K(8), K(8)), yr(S(4)), yr(S(4), S(2)), yr(S(4), K(8)), yr(S(4), S(1)), yr(S(4), S(3)), yr(TAP(10, 90)), yr(TAP(8 + 14 * 7 + 3, 90)), yr(TAP(315, 90)), yr(TAP(100, 180))] == ['1', '1', '1', '2', '3', '20', '20', '20', '19', '1', '1', '7', '20', '1'])
b = []
for W, g, r_ in ((50000, 3, 5), (1000, -5, 15), (500000, 10, 0), (72345, 4, 4)):
    for T in (0, 1, 2):
        s = L.run(E1 + TIM(T) + CASE(W, 1, g, r_) + [S(3)] + OUT); t = one(txt(s, pages(s)[-2])); z = re.findall(r'point = \$[\d,]+, ([^.]+(?:\.\d)?%?)\.', t)
        if len(z) != 2 or ('no change' in t) != (T == 2) or (T == 2 and z != ['no change'] * 2) or '0.0%' in t: b.append((W, g, r_, T, z))
C.ok('one year of pay: paid at the start of the year, one point more changes nothing, and the page says "no change" and not "up 0.0%"; at the end or in the middle it says up and down', not b, b[:2] or '')
ch = lambda N, g, r_, T: min(abs(lump(1000, N, g, r_ + 1, T) / lump(1000, N, g, r_, T) - 1), abs(lump(1000, N, g + 1, r_, T) / lump(1000, N, g, r_, T) - 1))
low = min(ch(N, g, r_, T) for N in (1, 2, 3, 10, 50) for g in (-5, 0, 5, 10) for r_ in (0, 5, 10, 15) for T in (0, 1, 2) if (N, T) != (1, 2))
C.ok('  in every other case one point changes the lump sum by 0.3%% or more (the least of 224 is %.2f%%), so no change is ever shown as 0.0%%' % (100 * low), low >= D('0.003'), low)
tm = lambda *e: L.run(E1 + M(2) + list(e) + OUT).G['DJT']
C.ok('the three times of payment: soft keys, the keys 1 to 3, the arrows, taps', [tm(), tm(S(2)), tm(S(3)), tm(S(3), S(1)), tm(K(43)), tm(K(44)), tm(K(12)), tm(K(12), K(12), K(12)), tm(K(12), K(12), K(2)), tm(K(2)), tm(TAP(100, 50)), tm(TAP(100, 90)), tm(TAP(100, 130)), tm(TAP(100, 180))] == [0, 1, 2, 0, 1, 2, 1, 2, 1, 0, 0, 1, 2, 0])
b = []
for g, r_ in ((3, 5), (5, 3), (4, 4), (-5, 15), (10, 0)):
    s = L.run(E1 + CASE(50000, 20, g, r_) + M(2) + OUT); t = one(txt(s, pages(s)[-2])); v = [lump(50000, 20, g, r_, T) for T in (0, 1, 2)]
    if [m for m in re.findall(r'\$[\d,]+', t)] != [usd(z) for z in v] or ('so you need a larger lump sum' in t) != (v[0] < v[1] < v[2]) or ('so you need a smaller lump sum' in t) != (v[0] > v[1] > v[2]) or ('so the timing does not matter' in t) != (g == r_): b.append((g, r_, t))
C.ok('the page on the time of payment has all three lump sums, and says larger, smaller or no matter as the numbers do', not b, b[:1] or '')

# ---- point 1: the forms ----
BG = ([-5.001, -50, 10.001, 300, 1e300], ('Enter pay growth', 'from ' + MI + '5% to 10%', 'Settings unchanged')); BR = ([-0.001, -5, 15.001, 500, 1e300], ('Enter a discount rate', 'from 0% to 15%', 'Settings unchanged'))
refusals(L, 'The case', E1 + [S(2)], [50000, 20, 3, 5], {0: ([999, 0, -50000, 500001, 1e300, 50000.5], ('annual pay in whole dollars', 'from 1,000 to 500,000', 'Settings unchanged')), 1: ([0, -3, 51, 1e300, 12.5], ('1 to 50 whole years', 'Settings unchanged')), 2: BG, 3: BR}, '', st, END)
for n_, e in ((1, 'DJEA'), (2, 'DJEB')): refusals(L, 'Expert ' + 'AB'[n_ - 1], E1 + [S(1), S(n_)], [4, 4], {0: BG, 1: BR}, '', lambda r: (r.G['DJEA'], r.G['DJEB'], st(r)), OUT)
r = L.run(E1 + CASE(50000, 20, 3.12345, 5.6789) + END); C.ok('typed rates are kept to three decimals, each with a sentence', w(r) == (3.123, 5.679) and r.msgs == ['The lab rounded the pay growth to 3.123% (up to 3 decimal places).', 'The lab rounded the discount rate to 5.679% (up to 3 decimal places).'], r.msgs)
r = L.run(E1 + [S(1), S(2), F(-1.23456, 4)] + OUT); C.ok('  and in the experts\' forms, too', r.G['DJEB'] == [-1.235, 4] and [mi(z) for z in r.msgs] == ['The lab rounded the pay growth to ' + MI + '1.235% (up to 3 decimal places).'], r.msgs)
r = L.run(E1 + CASE(1000, 1, -5, 0) + CASE(500000, 50, 10, 15) + END); C.ok('the smallest and the largest numbers of every field are taken', st(r) == (500000, 50, 10, 15) and not r.msgs)
r = L.run(E1 + [S(1), S(1), F(1, 2), S(2), F(3, 4), S(1), CANCEL, S(2), CANCEL] + OUT); C.ok('Cancel keeps an expert\'s rates', r.G['DJEA'] == [1, 2] and r.G['DJEB'] == [3, 4])
r = L.run(E1 + [S(1), K(42), F(2, 2), K(43), F(2, 2)] + OUT); t = one(txt(r, pages(r)[-2])); C.ok('two experts with the same rates: the page says so', 'The estimates agree.' in t and 'They chose the same rates. Tap Set B to change one.' in t and t.count('does not change.') == 2, t[:300])
r = L.run(E1 + [S(1), S(1), F(2, 2), S(2), F(6, 6)] + OUT); t = one(txt(r, pages(r)[-2])); C.ok('two experts with different rates and one answer: the page says so', 'The estimates agree.' in t and 'They chose different rates.' in t and t.count('$1,000,000') == 2)

# ---- the quiz ----
sys.path.insert(0, REPO + 'verify/damageslab_ver03'); from words import QUIZ, HELP; sys.path.insert(0, REPO + 'verify/round105/test'); import new_words; HELP = new_words.today('DamagesLab', HELP)
B0 = lump(50000, 20, 3, 5); new = [lump(50000, 25, 3, 5), lump(50000, 20, 3, infl(5, 2)), lump(50000, 20, 5, 5), lump(50000, 20, infl(3, 2), infl(5, 2)), lump(50000, 20, 3, 6), lump(50000, 20, 0, 5)]; old = [B0, B0, lump(50000, 20, 3, 3), B0, B0, B0]
C.ok('the quiz has six questions, two of each kind, and each answer is what the numbers do', [g for g, _, _ in QUIZ] == [1 if a - z > 1 else 3 if z - a > 1 else 2 for a, z in zip(new, old)] == [1, 1, 2, 2, 3, 3])
C.ok('  each number in a reason is right', [re.findall(r'\$[\d,]+', y) for _, _, y in QUIZ] == [[usd(B0), usd(new[0])], [], ['$50,000', usd(new[2])], [usd(B0)], [usd(new[4])], [usd(new[5])]], [[usd(z) for z in new], usd(B0)])
b = []; orders = set()
for sd in range(1, 25):
    right = sd % 7; L.p.ticks = sd; r0 = L.run(E1 + M(4) + OUT, seed=sd); od_ = [int(z) for z in r0.G['DJQO']]; orders.add(tuple(od_)); ev = []
    for i, n in enumerate(od_): g = QUIZ[n - 1][0]; ev += [S(g if i < right else g % 3 + 1)] + ([S(4)] if i < 5 else [])
    L.p.ticks = sd; r = L.run(E1 + M(4) + ev + OUT, seed=sd); t = [one(txt(r, i)) for i in pages(r)]; qs = [z for z in t if z.startswith('What Happens to the Lump Sum?')]
    if sorted(od_) != list(range(1, 7)) or r.err or r.left or 'quiz %d of 6 right' % min(right, 6) not in r.ret or r.G['DMG_VALS'][10:] != [min(right, 6), 6] or 'You got %d of 6 right.' % min(right, 6) not in qs[-1]: b.append((sd, od_, r.err, r.ret, qs[-1][-200:]))
    for i, n in enumerate(od_):
        g, q, why = QUIZ[n - 1]; a = qs[2 * i + 1]; name = ('It goes up.', 'It stays the same.', 'It goes down.')[g - 1]
        if (('Year-end pay. Compare two pairs of equal rates.' in a), ('Year-end pay. Default rates are 3% growth and 5% discount.' in a)) != (n == 3, n != 3): b.append((sd, n, 'header', a))
        if q not in a or why not in a or ('Right. ' if i < right else 'Not quite. ') + name not in a: b.append((sd, n, a))
C.ok('24 quizzes in %d different orders, with 0 to 6 right answers: each question, the rates above it (question 3 has its own line), its answer, its reason, the count, DMG_VALS and the returned line' % len(orders), not b and len(orders) > 15, b[:1] or '')
r = L.run(E1 + M(4) + [S(1), S(1), S(2), K(50)] + OUT); C.ok('a question takes one answer, and an empty key does nothing', r.G['DJQN'] == 1 and r.G['DJQI'] == 1)
r = L.run(E1 + M(4) + [K(42), K(30), K(43), K(8), K(44), S(4)] + OUT); C.ok('the keys 1, 2 and 3 answer, and Enter and Right go on', r.G['DJQN'] == 3 and r.G['DJQI'] == 4 and not r.err)
r = L.run(E1 + M(4) + [S(1), S(4), S(1), K(4), S(1), S(4)] + [K(4)] + OUT); C.ok('leaving the quiz and coming back, here from the experts, goes on where it was', r.G['DJQN'] == 2 and r.G['DJQI'] == 2)
o = set()
for tk in (1000, 1001, 5317, 98765): L.p.ticks = tk; o.add(tuple(L.run(E1 + END).G['DJQO']))
L.p.ticks = 0; C.ok('calculators whose RANDOM starts at the same place show the questions in different orders, because the clock is mixed in', len(o) > 1)
r = L.run(E1 + CASE(1000, 1, 0, 0) + M(4) + OUT); t = one(txt(r, pages(r)[-2])); C.ok('the quiz keeps its own worker, whatever the student has set', 'Pay today is $50,000 a year. The worker loses 20 years of pay. Year-end pay. Default rates are 3% growth and 5% discount.' in t)

# ---- the ways through ----
r = L.run(E1 + CASE(60000, 10, 1, 2) + [S(1), S(1), F(1, 1), K(4)] + TIM(2) + M(4) + [S(1), K(4)] + M(5) + END); C.ok('Start over brings back the first worker, year-end payments, both experts and a new quiz, and says so', st(r) == (50000, 20, 3, 5) and r.G['DJT'] == 0 and r.G['DJEA'] == [4, 4] and r.G['DJQN'] == 0 and find(r, 'Original case restored. Quiz reset.') != [])
r = L.run(E1 + M(7)); C.ok('Quit ends the program', r.ended and not r.left and r.ret == 'DamagesLab. The lump sum is $822,186. See DMG_VALS', r.ret)
r = L.run(E1 + [K(30), P(0), K(30), P(6), K(4)] + END); C.ok('Enter opens the menu, Cancel closes it, and Help is on it', not r.err and not r.left and any(txt(r, i)[0].startswith('DamagesLab help 1/') for i in pages(r)))
C.ok('Help opens at the page that belongs to the screen', [re.match(r'DamagesLab help (\d+)', txt(r_, pages(r_)[3])[0]).group(1) for r_ in (L.run(E1 + e + [S(5), K(4)] + OUT) for e in ([S(1)], [S(3)], [S(4)], M(2), M(4)))] == ['6', '3', '2', '4', '3'])
r = L.run(E1 + [S(5), K(8), K(8), K(7), K(8), TAP(100, 100), K(4)] + END); C.ok('in Help a tap or Right goes on, Left goes back, Esc leaves', [re.match(r'DamagesLab help (\d+)', txt(r, i)[0]).group(1) for i in pages(r)[2:-1]] == ['1', '2', '3', '2', '3', '4'])

# ---- point 3: what is chosen and not measured is said; the numbers of Help ----
r = L.run(E1 + [S(5)] + [K(8)] * 10 + END); H_ = [one(txt(r, i)) for i in pages(r)[2:-1]]; every = ' '.join(H_); print('      the help has %d pages, %d words' % (len(H_), len(every.split())))
C.ok('the help has 10 pages, each with its words', len(H_) == 10 and all('help %d/10: ' % (i + 1) + ti in h and all(p in h for _, p in ps) for i, (h, (ti, ps)) in enumerate(zip(H_, HELP))), len(H_))
drop = lambda N: tx(rd(100 * (1 - lump(50000, N, 3, 6) / lump(50000, N, 3, 5)), 1))
num = {2: [usd(total(50000, 20, 3)), usd(B0), '$100', '$105', '$105', '$100', '$0'], 3: ['$50,000', '$50,000', usd(pay(50000, 3, 1, 0)), usd(pay(50000, 3, 1, 0)), usd(now(50000, 3, 5, 1, 0)), usd(pay(50000, 3, 1, 0)), usd(pay(50000, 3, 2, 0)), usd(pay(50000, 3, 2, 0)), usd(now(50000, 3, 5, 2, 0)), usd(B0), '$50,000', usd(lump(50000, 20, 5, 5))], 5: [usd(B0), '$1,006,000']}
C.ok('every dollar in the help is right', all(re.findall(r'\$[\d,]*\d', H_[i - 1]) == v for i, v in num.items()) and not re.findall(r'\$\d', ' '.join(h for i, h in enumerate(H_, 1) if i not in num)), [(i, re.findall(r'\$[\d,]*\d', H_[i - 1])) for i in num])
C.ok('  and every percent: 1.94, 0.98, 2.94, 8.8 and 15.2, and the mistake of about $1,006,000', 'about %s%%' % tx(rd(net(3, 5), 2)) in H_[2] and all(H_[4].count(z) == 1 for z in ('real pay growth is 1.03 %s 1.02 %s 1, about %s%%.' % (DV, MI, tx(rd(infl(3, 2), 2))), 'The real discount rate is 1.05 %s 1.02 %s 1, about %s%%.' % (DV, MI, tx(rd(infl(5, 2), 2))), 'a real discount rate of about %s%%?' % tx(rd(infl(5, 2), 2)))) and rd(lump(50000, 20, infl(3, 2), infl(5, 2))) == rd(B0) and rd(lump(50000, 20, 3, infl(5, 2)), -3) == 1006000 and 'by %s%% over 20 years and %s%% over 40 years.' % (drop(20), drop(40)) in H_[5], (drop(20), drop(40)))
for z in ('Both rates here include inflation.', 'That mix overstates the lump sum.', 'The lab starts with year-end payments.', 'These examples illustrate court rules. They offer no legal advice.', 'the judge imposed a zero discount rate', 'the jury had to choose the rate', 'A 2002 Pennsylvania law requires present value for future lost earnings in medical malpractice cases.', '(Sec. 18.091(a))', 'the probability that a person will be alive and working each year', 'Look up the rule for your court.', 'Taxes. The lab uses the pay you enter. It does not deduct taxes.', 'Benefits. Health insurance and a pension can be worth a lot.', 'Work-life expectancy. We count every year you enter.', 'This lab holds both rates constant.', 'The workers, the pay, and the rates are made up.', 'Two experts can make reasonable assumptions about future rates and still disagree.'): C.ok('the help says "%s"' % z, z in every)
r = L.run(E1 + END); t = one(txt(r, 0)); C.ok('the opening page asks the question, gives the first step, carries both warnings, and its gap between the experts is right', all(z in t for z in ('How much money today replaces lost pay?', 'Use the up and down arrow keys for pay growth, left and right for the discount rate.', 'Tap Experts.', 'Their answers differ by %s.' % usd(rd(lump(50000, 20, 4, 4)) - rd(lump(50000, 20, 2.5, 5.5))), 'Teaching aid only. Not validated for clinical, forensic, or legal use. Not financial or legal advice.')))
t = one(txt(r, pages(r)[1])); C.ok('the first page says when each payment falls', 'Paid at the end of each year.' in t)
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
