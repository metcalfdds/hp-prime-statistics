"""test_FinanceLab.py -- the four-point standard (verify/standard/README.md) for FinanceLab.

    python3 verify/standard/tests/test_FinanceLab.py            the version in the working tree
    python3 verify/standard/tests/test_FinanceLab.py FILE       another version

Each of the ten pages is run on the screens of the runner in verify/round105/test: numbers go in through the program's own forms,
and what the page shows is read back. The right answers are worked out here in another way: 50-digit decimals that add up every
payment, coupon and flow one by one (the program uses closed forms), exact fractions for depreciation and linear programming, and
Python's calendar for the days. No R is needed. Half of the sessions round every step to 12 digits, as the calculator does."""
import os, sys, re, math, random, datetime, copy
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
from fractions import Fraction as Fr
from itertools import combinations
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'round105', 'test'))
from fin5 import *
getcontext().prec = 50
FILE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else new('programs/FinanceLab_beta_ver14.txt')
E, X, UP, DN, LEFT, RIGHT = K(30), K(4), K(2), K(12), K(7), K(8); MI = chr(8722)
TRIED = [0]; RUN = {}; WIDE = set(); ERR = []
class S(S):
    "a tap on a plot is one MOUSE reading; the next readings give the places of a drag (dr, one list for each tap), then the finger is up"
    dr = (); inh = None; arm = False
    def enter(s, n):
        if n == 'fyPlotWait': s.arm = True
        if n == 'fyDrain': s.inh = None; s.arm = False
        super().enter(n)
    def poll(s, k):
        if s.inh is not None:
            if k == 'key': return None
            return ('tap',) + tuple(s.inh.pop(0)) if s.inh else None
        e = super().poll(k)
        if e and e[0] == 'tap' and s.arm:
            s.arm = False
            if e[2] < 218: s.inh = list(s.dr.pop(0)) if s.dr else [e[1:]]
        return e
def go(call, ev, pre=None, prec=None, stay=False, drag=None):
    "one page, from FinanceLab's start values, with these events; stay: no Esc at the end"
    TRIED[0] += 1; prec = bool(TRIED[0] % 2) if prec is None else prec
    p = RUN.get(prec)
    if p is None: p = RUN[prec] = S(FILE, [], maxst=10**12); p.prec = prec
    p.q2 = list(ev) + ([] if stay else [X]); p.pages = []; p.said = []; p.menus2 = []; p.forms2 = []; p.scr = []; p.busy = []; p.ret = None; p.mark = p.nst; p.cur = {}; p.ln = 0; p.dr = list(drag or []); p.inh = None; p.arm = False
    p.ns['f_FYINIT']()
    if pre: pre(p)
    p.call = call; p.go(); WIDE.update(widths(p))
    if p.err: ERR.append((call, ev, p.err))
    return copy.copy(p)
def txt(p, a, k=-1):
    "the first text of screen k that holds a"
    return next((t for t in p.pages[k][1] if a in t), '')
def num(t):
    t = t.replace(',', '').replace(MI, '-').rstrip('.%;'); return D(t)
def after(t, a):
    m = re.search(re.escape(a) + r'\s*([' + MI + r'-]?[\d,]*\.?\d+(?:E[' + MI + r'-]?\d+)?)', t); return m.group(1) if m else None
def shows(s, x, d):
    "the text s is x rounded: to d decimals, or, when the page keeps fewer digits, to those it shows"
    if s is None: return False
    x = D(x) if not isinstance(x, Fr) else D(x.numerator) / D(x.denominator); v = num(s); z = s.replace(',', '').replace(MI, '-')
    if 'E' in z: m, e = z.split('E'); u = D(10) ** (int(e) - (len(m.split('.')[1]) if '.' in m else 0)); return abs(v - x) <= u / 2 * D('1.0001')
    if abs(v - x) <= D(10) ** -d / 2 * D('1.000001'): return abs(v) > 0 or abs(x) < D('1E-6') or d <= 2
    k = len(z.split('.')[1]) if '.' in z else 0
    if d == 2 and k == 3: return abs(v - x) <= D('0.0005') and abs(x * 100 % 1) == D('0.5')      # exactly half a cent: three decimals
    return (abs(x) > 1000 or (d == 4 and k >= 2)) and k < d and abs(v - x) <= D(10) ** -k / 2 * D('1.000001')
def reg(v, b=0, py=12, oc=0, lit=4): return lambda p: p.ns['f_FYEXSET'](list(v), b, py, oc, lit)
def refused(name, call, open_, bad, good, words, lits=()):
    "every value of bad is refused with the words and changes nothing; every value of good is taken"
    f = []
    for v in bad:
        a = go(call, open_ + [F(None)]); b = go(call, open_ + [F(*(v if isinstance(v, tuple) else (v,)))])
        if not b.said or not all(w in b.said[-1] for w in words) or 'nothing was changed' not in b.said[-1].lower(): f.append((v, b.said))
        elif a.lastp() != b.lastp(): f.append((v, 'the page changed'))
    for v in good:
        b = go(call, open_ + [F(*(v if isinstance(v, tuple) else (v,)))])
        if b.said or b.err: f.append((v, b.said, b.err))
    T('%s: %d values past the ends refused in words, %d at the ends taken' % (name, len(bad), len(good)), not f, f[:2] if f else '')
SO = T_(6)
# ================================================================ Classic 12C
def tvm(n, i, pv, pmt, fv, beg=0, comp=0):
    "what is left when every payment is carried forward one by one (whole periods), an odd first period before"
    N = int(n); f = D(str(n)) - N; i = D(i) / 100; b = D(pv) * ((1 + i) ** f if comp else 1 + i * f)
    if N > 400:
        g = (1 + i) ** N; return b * g + D(pmt) * (1 + i * beg) * ((g - 1) / i if i else N) + D(fv)
    for _ in range(N): b = (b + D(pmt) * beg) * (1 + i) + D(pmt) * (1 - beg)
    return b + D(fv)
def tsolve(k, v, beg=0, comp=0):
    a = list(map(D, v)); a[k] = D(0); r0 = tvm(*a, beg=beg, comp=comp); a[k] = D(1); r1 = tvm(*a, beg=beg, comp=comp); return -r0 / (r1 - r0)
print('Classic 12C')
q = random.Random(12); bad = []; n_ = 0
sets = [[360, 0.4375, -250000, 0, 0], [1, 0, 100, 0, 0], [1, 100, 0.01, 0, 0], [36500, 0.01, 1000, 0, 0], [12, 0, 1200, -100, 0], [12, -10, 1000, 0, 5], [36.5333, 1, 4500, 0, 0], [1, 0.0001, 999999999.99, 0, -999999999.99], [360, 1e-7, -250000, 0, 0]]
for _ in range(60): sets.append([q.choice([1, 2, 12, 60, 360, 24.5]), q.choice([0, 0.5, 1.25, -1, 7.5, 0.041667, 25]), q.choice([0, 0.01, 1000, -52000.75, 123456.78]), q.choice([0, 50, -325.4, 0.01]), q.choice([0, 1000, -20000, 0.01])])
for v in sets:
    for k in (2, 3, 4):
        for beg in (0, 1):
            oc = q.randint(0, 1); a = list(v); a[k] = 0
            x = tsolve(k, a, beg, oc); p = go('fyClassic', [SO], reg(a, beg, 12, oc, k + 1)); n_ += 1
            if abs(x) >= 10**9:
                if not any('billion' in t for t in p.said): bad.append((a, k, 'no refusal', float(x)))
                continue
            t = txt(p, 'Solved'); s = after(t, '= ')
            if not shows(s, x, 2): bad.append((a, k, beg, t, p.said, float(x))); continue
            m = p.lastp()
            w = 'Less than half a cent' if x and abs(x) < D('0.005') else 'Zero' if num(s) == 0 and x == 0 else 'Positive' if x > 0 else 'Negative'
            if not any(z.startswith(w) or (x == 0 and z.startswith('Less')) for z in m): bad.append((a, k, 'words', m[-4:]))
T('PV, PMT and FV: %d solved against payments carried forward one by one (rate 0, -10%% and 100%%, 1 and 36,500 periods, odd periods, 0.01 and 999,999,999.99)' % n_, not bad, bad[:3] if bad else '')
bad = []; n_ = 0
def nex(i, pv, pm, fv, beg):
    i = D(str(i)) / 100; pv, pm, fv = D(str(pv)), D(str(pm)) * (1 + i * beg), D(str(fv))
    if i == 0: return -(pv + fv) / pm if pm else None
    if pm + pv * i == 0: return None
    r = (pm - fv * i) / (pm + pv * i); return r.ln() / (1 + i).ln() if r > 0 else None
for i, pv, pm, fv in [(0.875, 35000, -325, 0), (1.5, -6000, 0, 10000), (5, 0, -100, 1720), (5, 0, -100, 1600), (0, 1200, -100, 0), (0, 1000, -300, 0), (0, 1000, 0, -1000), (1, 1000, -10, 0), (1, 1000, -5, 0), (1, 1000, 50, 0), (5, 100, 0, -100), (1, 100, -101, 0), (1, 100, -100.996, 0), (0.0001, 1000, -0.01, 0), (100, 0.01, 0, -999999999.99), (-10, -1000, 0, 500), (-10, 100, -5, 0), (5, 100, 5, -100)]:
    for beg in (0, 1):
        x = nex(i, pv, pm, fv, beg); p = go('fyClassic', [SO], reg([0, i, pv, pm, fv], beg, 12, 0, 1)); n_ += 1; L = p.lastp()
        if x is None or x < 0 or x > 36500:
            if not p.said or 'othing was changed' not in p.said[-1]: bad.append((i, pv, pm, fv, beg, x, p.said, L[-4:]))
            continue
        R = int(x) + (1 if x - int(x) >= D('0.005') else 0); s = after(txt(p, 'Solved'), 'n = '); j = ' '.join(L[-5:])
        if s is None or num(s) != R: bad.append((i, pv, pm, fv, beg, float(x), L[-5:])); continue
        if (pm == 0 or R == 0) and re.search('full one|last payment', j): bad.append(('words', i, pv, pm, fv, L[-5:]))
        if abs(x - R) >= D('0.00005') and not shows(after(j, 'n was '), x, 4): bad.append(('n was', i, pv, float(x), j))
        # the last payment: the balance carried forward, one payment at a time
        p = go('fyClassic', [SO, E, P('last')], reg([0, i, pv, pm, fv], beg, 12, 0, 1)); L = p.lastp(); n_ += 1
        if pm == 0 or R == 0 or abs(x - R) < D('0.00005'):
            if not p.said: bad.append(('last payment not refused', i, pv, pm, fv, L[-5:]))
        else:
            b = tvm(R, str(i), str(pv), str(pm), str(fv), beg); ip = D(str(i)) / 100; y = D(str(pm)) - b / ((1 + ip) if beg else 1)
            if not shows(after(txt(p, 'The last payment'), 'payment:'), y, 2): bad.append(('last', i, pv, pm, fv, beg, float(y), L[-5:]))
            if (y * D(str(pm)) < 0) != any("not PMT's" in t for t in L): bad.append(('sign words', i, pv, pm, fv, beg, float(y), L[-5:]))
T('n and the last payment: %d entries (PMT 0, i 0, n 0, 1, a payment below the interest, money that never changes)' % n_, not bad, bad[:3] if bad else '')
bad = []; n_ = 0
for n, pv, pm, fv, beg, want in [(12, -1000, 100, 0, 0, None), (10, -100, 10, 0, 0, '0.00'), (1, -100, 0, 200, 0, '100.00'), (1, -100, 0, 201, 0, None), (1, -100, 0, 90, 0, MI + '10.00'), (1, -100, 0, 89.9, 0, None), (360, -250000, 1380.51, 0, 0, None), (48, -6000, 0, 10000, 0, None), (36500, -1000, 0.5, 0, 0, None), (2, 1000, -2300, 1320, 0, '10 or 20'), (12, 100, 100, 100, 0, None), (12, 0, 0, 0, 0, None), (1, 100, -100, 0, 1, None), (0, 100, -100, 0, 0, None), (60, 0, -200, 15000, 1, None)]:
    p = go('fyClassic', [SO], reg([n, 0, pv, pm, fv], beg, 12, 0, 2)); n_ += 1; j = ' '.join(p.lastp()[-5:])
    if p.said:
        if n and tvm(n, '-10', str(pv), str(pm), str(fv), beg) * tvm(n, '100', str(pv), str(pm), str(fv), beg) < 0: bad.append((n, pv, pm, fv, p.said))
        if 'othing was changed' not in p.said[-1]: bad.append((n, pv, 'words', p.said))
        continue
    i = after(j, 'i = ')
    if want == '10 or 20':
        if '10.00% a period (kept), or 20.00%' not in j: bad.append((n, pv, j))
        continue
    v = num(i); h = D('0.0000006'); a = tvm(n, v - h, str(pv), str(pm), str(fv), beg); b = tvm(n, v + h, str(pv), str(pm), str(fv), beg)
    if a * b > 0 or (want and num(i) != num(want)): bad.append((n, pv, pm, fv, j))
T('i: %d entries; the rate shown balances the amounts within its last decimal, two rates both named, no rate said in words' % n_, not bad, bad[:3] if bad else '')
for nm, k, b, g, w in [('n', 1, [-1, 36500.1, 1e9], [0, 36500, 0.5], ['0 to 36,500']), ('i', 2, [-10.01, 100.01], [-10, 0, 100, 1e-7], ['10 to 100'])] + [(z, j, [0.001, 100.005, 1e9, -1e9, 33.333], [0, 0.01, -0.01, 999999999.99, -999999999.99], [z]) for j, z in ((3, 'PV'), (4, 'PMT'), (5, 'FV'))]:
    refused('Classic ' + nm, 'fyClassic', [T_(k)] + ([T_(k)] if k != 4 else []), b, g, w)
refused('Classic yearly rate', 'fyClassic', [E, P('yearly rate')], [-121, 1201], [-120, 0, 1200], ['i'])
refused('Classic years', 'fyClassic', [E, P('number of years')], [-1, 3042], [0, 3041, 2.5], ['36,500'])
refused('Classic periods a year', 'fyClassic', [E, P('Settings'), P(3)], [0, 366, 12.5, -4], [1, 365], ['1 to 365'])
p = go('fyClassic', [SO, T_(4), F(1380.51)]); T('a payment solved for, then OK on its form: it is taken to the cent and said', 'Typed: PMT = 1,380.51' in p.lastp() and not p.said, p.lastp()[-5:-1])
f = go('fyClassic', [SO, T_(4)], stay=True); T('the form of a solved payment is filled to the cent', f.forms2 and f.forms2[-1][2] == [1380.51], f.forms2[-1:])
p = go('fyClassic', [T_(2), T_(2), F(1e-7)]); T('a rate of 0.0000001 shows as 1.00E-7, not as 0.00', 'Typed: i = 1.00E' in ' '.join(p.lastp()).replace(MI, '-'), txt(p, 'Typed'))
b = go('fyClassic', [SO, E, P('Settings'), P('(Begin)')]).lastp(); p = go('fyClassic', [SO, T_(3), T_(3), F(-1000)])
T('after a change to Begin the old PMT is "?"; after a new PV the page says to choose what to work out and Solve', 'Begin mode' in b and '?' in b and not any('1,380.51' in z for z in b) and 'Tap the register to work out, then Solve.' in p.lastp() and not any('Solved' in z for z in p.lastp()), p.lastp()[-4:-1])
# ================================================================ Bonds
print('Bonds')
def addm(y, m, d, k, eom):
    t = y * 12 + m - 1 - k; y2, m2 = divmod(t, 12); m2 += 1; L = (datetime.date(y2 + (m2 == 12), m2 % 12 + 1, 1) - datetime.timedelta(1)).day; return (y2, m2, L if eom else min(d, L))
def d360(a, b):
    d1, d2 = a[2], b[2]
    if d1 == 31: d1 = 30
    if d2 == 31 and d1 >= 30: d2 = 30
    return (b[0] - a[0]) * 360 + (b[1] - a[1]) * 30 + d2 - d1
def bond(s, m, c, rv, per, act):
    od = lambda z: datetime.date(*z).toordinal(); L = (datetime.date(m[0] + (m[1] == 12), m[1] % 12 + 1, 1) - datetime.timedelta(1)).day; eom = m[2] == L; k = 0; ds = [m]
    while od(ds[-1]) > od(s): k += 1; ds.append(addm(*m, k * 12 // per, eom))
    N = k; pc, nc = ds[-1], ds[-2]
    if act: E_, A, DSM = od(nc) - od(pc), od(s) - od(pc), od(m) - od(s)
    else: E_, A, DSM = 360 // per, d360(pc, s), d360(s, m)
    c, rv = D(str(c)) / per, D(str(rv)); ai = c * A / E_
    def pr(y):
        y = D(str(y))
        if N == 1: return 100 * (rv + c) / (100 + D(DSM) / E_ * y / per) - ai
        v = 1 / (1 + y / (100 * per)); f = D(E_ - A) / E_; return sum(c * v ** (j + f) for j in range(N)) + rv * v ** (N - 1 + f) - ai
    return N, A, E_, ai, pr
B0 = [((2004, 4, 28), (2018, 6, 4), 6.75, 100, 2, 1), ((2004, 8, 28), (2008, 6, 1), 5.5, 100, 2, 0), ((2012, 4, 15), (2020, 10, 15), 5.5, 104, 2, 1), ((2024, 1, 1), (2024, 1, 2), 5, 100, 2, 1), ((2024, 2, 29), (2124, 2, 28), 0, 100, 1, 1),
      ((2004, 8, 31), (2008, 8, 31), 8, 100, 2, 0), ((2007, 8, 31), (2008, 8, 31), 8, 100, 2, 0), ((2100, 2, 28), (2110, 8, 31), 30, 200, 2, 0), ((1999, 12, 31), (2000, 2, 29), 3, 50, 2, 1), ((2023, 7, 15), (2024, 1, 15), 4, 100, 2, 1), ((2023, 1, 30), (2033, 7, 31), 0.001, 100, 2, 0), ((2004, 8, 30), (2008, 8, 31), 6.75, 100, 2, 0), ((2007, 8, 30), (2008, 8, 31), 6.75, 104, 2, 0)]
for _ in range(20):
    a = datetime.date(1901, 1, 1) + datetime.timedelta(q.randint(0, 80000)); m = a + datetime.timedelta(q.choice([1, 30, 180, 366, 5000, 20000])); B0.append(((a.year, a.month, a.day), (m.year, m.month, m.day), q.choice([0, 0.25, 4.125, 30]), q.choice([100, 100, 50, 105.5]), q.choice([1, 2]), q.randint(0, 1)))
def bset(b, lit, v):
    def f(p):
        p.ns['f_FYBDEXSET'](list(b[0]), list(b[1]), *b[2:]); p.G['FYBDLIT'] = lit; p.G['FYBDY' if lit == 4 else 'FYBDP'] = v; p.ns['f_FYBDCALC']()
    return f
bad = []; n_ = 0
for b in B0:
    N, A, E_, ai, pr = bond(*b)
    for y in (0, 0.01, 4.75, 50):
        p = go('fyBond', [], bset(b, 4, y)); L = p.lastp(); n_ += 1; x = pr(y); s = after(txt(p, 'Solved'), 'PRICE = '); t = txt(p, 'Solved')
        if not shows(s, x, 4): bad.append((b, y, float(x), t)); continue
        eq = num(s) == D(str(b[3])); w = '' if eq else (('premium' if x > b[3] else 'discount') if b[3] == 100 else ('above' if x > b[3] else 'below'))
        if (w and w not in t) or (not w and '(' in t): bad.append((b, y, 'words', t))
        if 'Accrued: %d of %d days' % (A, E_) not in ' '.join(L) or (A > E_) != ('(12C count)' in ' '.join(L)): bad.append((b, 'days', A, E_, txt(p, 'Accrued:')))
        if not shows(after(txt(p, 'you pay'), 'interest '), ai, 4) or not shows(after(txt(p, 'you pay'), 'you pay '), x + ai, 4): bad.append((b, y, txt(p, 'you pay'), float(ai), float(x + ai)))
        if b[2] and not any(t_.startswith('%d coupon' % N) for t_ in L): bad.append((b, N, L[-2]))
        pc = float(s.replace(',', '')) if 'E' not in s else 0
        if y and 1 <= pc <= 1000:
            p = go('fyBond', [], bset(b, 5, pc)); n_ += 1; t = txt(p, 'Solved'); r = after(t, 'YLD% = ')
            if not (pr(50) <= D(str(pc)) <= pr(0)):
                if 'No YLD%' not in ' '.join(p.lastp()): bad.append((b, pc, 'yield not refused', t))
                continue
            lo, hi = D(0), D(50)
            for _ in range(90):
                mm = (lo + hi) / 2
                if pr(mm) > D(str(pc)): lo = mm
                else: hi = mm
            if not shows(r, lo, 4): bad.append((b, pc, float(lo), t))
T('two of the bonds stand 181 and 182 days into 180 by the 30/360 count', {bond(*b)[1] for b in B0 if bond(*b)[1] > bond(*b)[2]} == {181, 182})
T('%d prices and yields against coupons added one by one: yields 0 and 50, one day to go, 100 years, no coupon, 29 February, 30/360, redeemed at 50 and 200' % n_, not bad, bad[:3] if bad else '')
refused('Bond CPN%', 'fyBond', [T_(3)], [-0.01, 30.01], [0, 30], ['0 to 30']); refused('Bond YLD%', 'fyBond', [T_(4)], [-0.01, 50.01], [0, 50], ['0 to 50'])
refused('Bond PRICE', 'fyBond', [T_(5)], [0.99, 1000.01], [1, 1000], ['1 to 1,000']); refused('Bond redemption value', 'fyBond', [E, P('Call')], [49.99, 200.01], [50, 200], ['50 to 200'])
refused('Bond date, not a date', 'fyBond', [T_(1)], [0, 13.012004, 2.302004, 2.29210, 4.31200, 1.0120045, -4.282004, 100], [2.292004, 4.302004, 1.011901], ['']); refused('Bond year', 'fyBond', [T_(2)], [12.311900, 1.012200], [], ['1901 to 2199'])
p = go('fyBond', [T_(1), F(6.042018)]); p2 = go('fyBond', [T_(2), F(4.282104), T_(2), F(4.302104)]); T('settlement on the maturity day, and more than 100 years: said on the page, no number left', any('settlement must come before' in t for t in p.lastp()) and '?' in p.lastp() and any('more than 100 years' in t for t in p2.lastp()) and not any('Solved' in t for t in p.lastp() + p2.lastp()), p.lastp()[-4:-1])
p = go('fyBond', [T_(5), F(1000), SO, X]); T('the curve after a price with no yield: the page says that the typed price goes', any('No yield from 0% to 50% gives the price 1,000.00' in t for t in p.said), p.said)
p = go('fyBond', [E, P(7), T_(1), F(28.042004)]); T('dates typed as day and month', '28 Apr 2004' in p.lastp() and not p.said)
# ================================================================ Cash flows
print('Cash flows')
def cset(a, t, i, py=1): return lambda p: p.ns['f_FYCFEXSET'](list(a), list(t), i, py)
def flows(a, t): return [D(str(a[0]))] + [D(str(x)) for x, k in zip(a[1:], t[1:]) for _ in range(k)]
def npv(f, i): v = 1 / (1 + D(str(i)) / 100); r = D(0); z = D(1); return sum((x * v ** k for k, x in enumerate(f)), D(0))
CF = [([-80000, 5000, 4500, 5500, 4000, 115000], [1] * 6, 10.5), ([0], [1], 5), ([100], [1], 0), ([-100, 110], [1, 1], 10), ([-100, 110], [1, 1], 0), ([100, 50], [1, 1], 5), ([-100, 0], [1, 1], 5), ([0, 0, 0], [1, 3, 2], 5), ([-1, 5, -8, 4], [1, 1, 1, 1], 5), ([1000, -2300, 1320], [1, 1, 1], 0),
      ([-999999999.99, 999999999.99], [1, 599], 0), ([999999999.99, -999999999.98], [1, 1], 100), ([-0.01, 0.02], [1, 1], -10), ([-1000, 10], [1, 999], -10), ([-1000, 100], [1, 12], 0.0001), ([-180000, 100000, -100000, 100000, 0, 100000], [1, 5, 5, 9, 1, 1], 2), ([500, -100, -100], [1, 2, 3], 1.5), ([-100, 201], [1, 1], 3), ([-100, 89], [1, 1], 3), ([-1234567.89, 0.01], [1, 1], 4)]
for _ in range(12): k = q.randint(2, 8); CF.append(([round(q.uniform(-2e5, 5e4), 2)] + [round(q.uniform(-2e4, 9e4), 2) for _ in range(k)], [1] + [q.choice([1, 1, 3, 12]) for _ in range(k)], q.choice([0, 3, 12.25, -5])))
bad = []; n_ = 0; roots = 0
for a, t, i in CF:
    f = flows(a, t); N = len(f) - 1; p = go('fyCflo', [T_(4)], cset(a, t, i)); L = p.lastp(); j = ' '.join(L); n_ += 1; x = npv(f, i)
    if not shows(after(j, 'NPV = '), x, 2): bad.append((a, t, i, float(x), txt(p, 'NPV')))
    if not shows(after(j, 'TOTAL = '), sum(f), 2): bad.append((a, t, 'TOTAL', float(sum(f)), L[-6:]))
    if N:
        r = D(str(i)) / 100; g = (1 + r) ** N; u = N if r == 0 else (1 - 1 / g) / r
        if not shows(after(j, 'NUS = '), x / u, 2) or not shows(after(j, 'NFV = '), x * g, 2): bad.append((a, t, i, 'NUS NFV', float(x / u), float(x * g), txt(p, 'NUS')))
    s = txt(p, 'IRR%'); lo, hi = npv(f, '-9.99999'), npv(f, '99.99999')
    if 'IRR% = ' in s:
        rs = [num(z) for z in re.split(' or |, ', s.split('= ')[1].split(' a period')[0].replace(' and more', ''))]; roots += len(rs)
        for z in rs:
            h = D('0.0000008') * (1 + abs(z)); b1, b2 = npv(f, z - h), npv(f, z + h); sz = sum(abs(y) for y in f)
            if b1 * b2 > 0 and abs(npv(f, z)) > sz * D('1E-9'): bad.append((a, t, 'IRR', str(z)))
        if len(rs) == 1 and lo * hi > 0 and max(abs(lo), abs(hi)) > 0 and abs(num(after(s, '= '))) not in (10, 100): bad.append((a, t, 'one rate, no change of sign', s))
    elif lo * hi < 0: bad.append((a, t, 'a rate exists', s))
T('%d lists of flows against each flow moved back one by one, and %d rates at which the NPV changes sign (rate 0, -10%% and 100%%, all flows 0, one sign, one flow, 999 times, two and three rates)' % (n_, roots), not bad, bad[:3] if bad else '')
refused('Cash flow amount', 'fyCflo', [T_(1)], [(0.001, 1), (1e9, 1), (-1e9, 1), (10.005, 1)], [(0, 1), (0.01, 1), (-999999999.99, 1)], ['flow'])
refused('Cash flow times', 'fyCflo', [T_(1)], [(5, 0), (5, 1000), (5, 1.5), (5, -1)], [(5, 1), (5, 999)], ['1 to 999']); refused('Cash flow I%', 'fyCflo', [T_(3)], [-10.1, 100.1], [-10, 0, 100], ['10 to 100']); refused('Cash flow periods a year', 'fyCflo', [E, P(3)], [0, 366, 1.5], [1, 365], ['1 to 365'])
p = go('fyCflo', [T_(1), F(1, 999), T_(1), F(1, 197)]); p2 = go('fyCflo', [T_(1)], cset([1] + [2] * 50, [1] * 51, 5)); p3 = go('fyCflo', [T_(2)]); T('1,201 periods, a 52nd flow and deleting FLOW(0) are refused in words', any('1,200' in t for t in p.said) and any('50 flows' in t for t in p2.said) and any('FLOW(0) stays' in t for t in p3.said), (p.said, p2.said))
p = go('fyCflo', [T_(4), T_(1), F(77, 1)]); T('after a new flow the old IRR% is gone', any('tap the IRR% key' in t for t in p.lastp()))
# ================================================================ Amortization
print('Amortization')
C = D('0.01'); r2 = lambda v: v.quantize(C, ROUND_HALF_UP)
bad = []; n_ = 0; sayd = 0
for n, i, pv, pm, fv, beg, P_ in [(360, 1.0416666666667, 65000, -693.72, 0, 0, 12), (1200, 0.5, 100000, -501.26, 0, 0, 12), (1, 1, 100, -101, 0, 0, 12), (6, 1, 1000, -172.55, 0, 0, 12), (12, 0, 1200, -100, 0, 0, 12), (12, -1, 1000, -90, 0, 0, 1), (12, 1, 1000, -5, 0, 0, 4), (60, 0.5, -20000, 300, 5000, 0, 12), (24, 1, 1000, -100, 0, 0, 5), (300, 0.4375, 250000, -1498.12, 0, 1, 12), (3, 2, 0.05, -0.02, 0, 0, 1), (261, 1, 5000, -54, 0, 0, 1), (12, 1, 1000, -50, -500, 0, 3), (12, 1, 1000, -100, 141.43, 0, 12)]:
    def pre(p, z=(n, i, pv, pm, fv), b=beg, P_=P_): p.ns['f_FYEXSET'](list(z), b, 12, 0, 4 if z[4] else 5); p.G['FYST'] = 2; p.G['FYAMP'] = P_
    q_ = max(P_, -(-n // 260)); q_ = min(q_, n); bal = r2(D(str(pv))); rows = []; I = Q = D(0)
    for k in range(1, n + 1):
        z = bal * D(str(i)) / 100; it = D(0) if beg and k == 1 else -r2(abs(z)) * (1 if z > 0 else -1); I += it; Q += D(str(pm)) - it; bal += D(str(pm)) - it
        if k % q_ == 0 or k == n: rows.append((k, I, Q, bal)); I = Q = D(0)
    for ev, w in (([], rows[0]), ([T_(5)], rows[-1]), ([T_(5), T_(2)], rows[-1]), ([LEFT], rows[0])):
        p = go('fyAmrt', ev, pre, True); n_ += 1; j = ' '.join(p.lastp()); b = after(j, 'payment %s is' % format(w[0], ',')) or after(j, 'ayment %s:' % format(w[0], ','))
        if b is None: m = re.search(r'alance after[^:]*: (\S+);', j); b = m.group(1) if m else (re.search(r'payment %s: (\S+)' % format(w[0], ','), j) or [None, None])[1]
        if [num(z) if z else None for z in (after(j, 'Interest '), after(j, 'principal '), b)] != [w[1], w[2], w[3]]: bad.append((n, i, pv, pm, [str(z) for z in w], txt(p, 'Interest'), b, j[-160:])); break
        if any('#P (payments' in t for t in p.said) != (q_ != P_): bad.append(('#P changed and not said', n, P_, q_, p.said))
        if ('loan ends sooner' in j or 'last one is smaller' in j) != (w[3] * D(str(pv)) < 0 and not fv): bad.append(('words', n, pv, pm, str(w[3]), j[-120:]))
T('%d bars against a schedule to the cent, payment by payment (1 and 1,200 payments, rate 0 and below 0, a payment below the interest, an FV, a loan of 0.05); a changed #P is said' % n_, not bad, bad[:2] if bad else '')
f = []
for z, w in (((0, 1, 100, -5, 0), '1,200'), ((1201, 1, 100, -5, 0), '1,200'), ((12.5, 1, 100, -5, 0), '1,200'), ((12, 1, 0, -5, 0), 'no loan'), ((12, 1, 100, 0, 0), 'no payment'), ((1200, 100, 900000000, -1, 0), '999,999,999.99')):
    p = go('fyAmrt', [T_(3)] if 'x' in w else [], lambda p, z=z: (p.ns['f_FYEXSET'](list(z), 0, 12, 0, 5), p.G.__setitem__('FYST', 2)))
    if not any(w in t for t in p.lastp()) or any('Interest' in t for t in p.lastp()): f.append((z, p.lastp()))
T('no schedule for n 0, 1,201 and 12.5, PV 0, PMT 0 or a balance past a billion: said, with no old numbers', not f, f[:1] if f else '')
# ================================================================ Interest rates
print('Interest rates'); bad = []; n_ = 0
def iset(P_, lit, v, co=0): return lambda p: (p.G.__setitem__('FYICP', P_), p.G.__setitem__('FYICCO', co), p.G.__setitem__('FYICLIT', lit), p.G.__setitem__('FYICN' if lit == 2 else 'FYICE', v), p.ns['f_FYICCALC']())
for P_ in (1, 2, 12, 365, 10000, 0):
    for v in (0, 0.00001, 0.001, 5, 6.7, 100):
        x = D(str(v)) / 100; e = 100 * ((x.exp() if not P_ else (1 + x / P_) ** P_) - 1); m = 100 * ((1 + x).ln() if not P_ else P_ * ((1 + x) ** (D(1) / P_) - 1))
        for lit, y, nm in ((2, e, 'EFF% = '), (3, m, 'NOM% = ')):
            p = go('fyIcnv', [], iset(P_ or 12, lit, v, int(not P_))); n_ += 1; s = after(txt(p, 'Solved'), nm); g = after(txt(p, 'grows to'), '100 grows to 100 e^(NOM%/100) = ' if not P_ else '100 grows to ')
            if not shows(s, y, 4) or not shows(g, 100 + (e if lit == 2 else D(str(v))), 4): bad.append((P_, v, nm, str(y)[:14], txt(p, 'Solved'), txt(p, 'grows')))
T('%d rates against 50-digit powers and e^x (0, 0.00001 and 100%%, once a year, 10,000 times, every instant); a tiny rate is not shown as 0' % n_, not bad, bad[:3] if bad else '')
refused('Interest P', 'fyIcnv', [T_(1)], [0, 10001, 2.5, -1], [1, 10000], ['1 to 10,000']); refused('Interest NOM%', 'fyIcnv', [T_(2)], [-0.1, 100.1], [0, 100], ['0 to 100']); refused('Interest EFF%', 'fyIcnv', [T_(3)], [-0.1, 100.1], [0, 100], ['0 to 100'])
# ================================================================ Depreciation
print('Depreciation'); bad = []; n_ = 0
hu = lambda x: (2 * x.numerator + x.denominator) // (2 * x.denominator)
for B, SV, Lf, FA in [(10000, 500, 5, 200), (0.01, 0, 1, 200), (999999999.99, 0, 50, 1), (100, 100, 3, 150), (999951950, 0, 19, 3), (1000, 999.99, 50, 200), (5000, 0, 7, 125), (0.05, 0.01, 4, 200), (12000, 500, 10, 200), (1, 0, 2, 200)] + [(round(q.uniform(1, 9e6), 2), 0, q.randint(1, 50), q.randint(1, 200)) for _ in range(6)]:
    b, s = Fr(str(B)) * 100, Fr(str(SV)) * 100
    rv = lambda k, j: 0 if j == Lf and k == 1 else max(0, hu(b * (1 - Fr(FA, 100 * Lf)) ** j) - int(s)) if k == 1 else hu((b - s) * Fr((Lf - j) * (Lf - j + 1), Lf * (Lf + 1))) if k == 2 else hu((b - s) * Fr(Lf - j, Lf))
    for yr in sorted({1, (Lf + 1) // 2, Lf}):
        p = go('fyDeprc', [], lambda p: p.ns['f_FYDPEXSET'](B, SV, Lf, FA, yr)); n_ += 1; L = p.lastp(); k0 = next(i for i, t in enumerate(L) if t.startswith('DB,'))
        got = [num(L[k0 + 3 * k + c]) for k in range(3) for c in (1, 2)]; w = [z for k in (1, 2, 3) for z in (D(rv(k, yr - 1) - rv(k, yr)) / 100, D(rv(k, yr)) / 100)]
        if got != w: bad.append((B, SV, Lf, FA, yr, got, w))
T('%d years against exact fractions (0.01 and 999,999,999.99, a life of 1 and of 50 years, SALV equal to BASIS, half cents)' % n_, not bad, bad[:2] if bad else '')
for nm, k, b, g in [('BASIS', 1, [0, 1e9, 499, 10.005, -5], [500, 999999999.99]), ('SALV', 2, [-1, 10000.01, 1.005], [0, 10000]), ('LIFE', 3, [0, 51, 2.5], [1, 50]), ('FACT%', 4, [0, 201, 1.5], [1, 200]), ('YR#', 5, [0, 6, 1.5], [1, 5])]: refused('Depreciation ' + nm, 'fyDeprc', [T_(k)], b, g, [nm])
p = go('fyDeprc', [T_(5), F(4), T_(3), F(2)]); T('a LIFE shorter than the year shown: the page says that YR# moved', any('YR# goes from 4 to 2' in t for t in p.said) and 'Year 2 of 2' in p.lastp(), p.said)
# ================================================================ Forecasting
print('Forecasting'); bad = []; n_ = 0
def fset(x, y, m=1, lit=1, v=9): return lambda p: p.ns['f_FYFCEXSET'](list(x), list(y), m, lit, v)
def fit(x, y, m):
    x = [D(str(v)) for v in x]; y = [D(str(v)) for v in y]
    if len(set(x)) < 2 or (m in (2, 4) and min(x) <= 0) or (m > 2 and min(y) <= 0): return None
    u = [v.ln() for v in x] if m in (2, 4) else x; w = [v.ln() for v in y] if m > 2 else y; n = len(u); a = sum(u) / n; b = sum(w) / n
    su = sum((v - a) ** 2 for v in u); sw = sum((v - b) ** 2 for v in w); s = sum((v - a) * (z - b) for v, z in zip(u, w)); M = s / su
    if len(set(y)) == 1: M = D(0); sw = D(0)
    return M, b - M * a, (s / (su * sw).sqrt() if sw else None)
DS = [([2, 1, 3, 5, 5, 4], [1400, 920, 1100, 2265, 2890, 2200]), ([1, 2], [3, 7]), ([2, 5], [3.3, 7.1]), ([1, 1, 1], [1, 2, 3]), ([1, 2, 3], [5, 5, 5]), ([1, 2, 3, 4, 5], [2, 1, 3, 1, 2]), ([1, 2, 3, 4, 5, 6], [1, 2, 4, 4, 2, 1]), ([0, 1, 2], [1, 2, 9]), ([1, 2, 3], [0, 4, 5]),
      ([-3, -1, 2], [-4, 5, 6]), ([1, 2, 3, 4], [1, 2, 3.01, 4]), ([1000000, 1000001, 1000003], [999999, 1000002, 1000001]), ([0.0001, 0.0002, 0.0005], [0.0003, 0.0001, 0.0009]), ([1, 2, 3, 4, 100], [1, 2, 3, 4, -500]), (list(range(1, 51)), [round(3 + 0.7 * i + (i * 7 % 11) / 10, 4) for i in range(1, 51)]), ([5], [7]), ([1, 2, 3], [10, 20, 30.0001]), ([999999999, -999999999], [-999999999, 999999999])]
for x, y in DS:
    for m in (1, 2, 3, 4):
        r = fit(x, y, m)
        for lit, v in ((1, 3), (2, 2.5)):
            p = go('fyFcst', [], fset(x, y, m, lit, v)); L = p.lastp(); j = ' '.join(L); n_ += 1
            if r is None:
                if 'fit: no M, B or CORR' not in j or 'Forecast:' in j: bad.append((x[:6], y[:6], m, 'not refused', L[-6:]))
                continue
            if m != 1 and 'too close together for 12 digits' in j: continue        # ln x near 1,000,000 keeps too few digits: refused in words
            big = max(map(abs, x + y)) >= 999999                              # there a value near 0 can show ?, which help explains
            M, b, c = r; mm = after(j, 'M = '); cc = 'none' if 'CORR = none' in j else after(j, 'CORR = ')
            if not (shows(mm, M, 4) or (mm and num(mm) == 0 and abs(M) < D('1E-9'))): bad.append((x[:6], y[:6], m, 'M', float(M), txt(p, 'M = ')))
            if (c is None) != (cc == 'none') or (c is not None and not shows(cc, c, 4) and not abs(c) < D('1E-9') and not (big and 'CORR = ?' in j)): bad.append((x[:6], y[:6], m, 'CORR', c and str(c)[:14], txt(p, 'M = ')))
            if c is not None and abs(c) < 1 - D('1E-7') and cc and abs(num(cc)) == 1: bad.append((x[:6], y[:6], m, 'CORR 1.00 and is not', str(c)[:14]))
            if 'e^(' not in txt(p, 'M = '):
                B_ = b.exp() if m > 2 else b; s = after(txt(p, 'M = '), 'B = ')
                if not (shows(s, B_, 4) or (s and num(s) == 0 and abs(B_) < D('1E-6'))): bad.append((x[:6], y[:6], m, 'B', float(B_), txt(p, 'M = ')))
            if lit == 1: u = D(v).ln() if m in (2, 4) else D(v); f_ = b + M * u; f_ = f_.exp() if m > 2 and f_ < 1100 else f_
            elif abs(M) < D('1E-15'): f_ = None
            else: w = D(str(v)).ln() if m > 2 else D(str(v)); f_ = (w - b) / M; f_ = f_.exp() if m in (2, 4) and abs(f_) < 1100 else f_
            t = txt(p, 'Forecast:'); s = after(t, 'y = ' if lit == 1 else 'x = ')
            if f_ is None:
                if t or 'M is 0' not in j: bad.append((x[:6], y[:6], m, 'M 0 forecasts x', L[-6:]))
            elif t and not (shows(s, f_, 4) or (s and num(s) == 0 and abs(f_) < D('1E-9')) or (big and t.endswith('= ?'))): bad.append((x[:6], y[:6], m, lit, 'forecast', float(f_), t))
            elif not t and 'too ' not in j: bad.append((x[:6], y[:6], m, lit, 'no forecast', L[-6:]))
T('%d fits and forecasts against 50-digit least squares (two pairs, slope exactly 0, every x or every y the same, x or y not above 0, one far point, around 1,000,000, 0.0001, 50 pairs)' % n_, not bad, bad[:4] if bad else '')
bad = []
for x, y in DS:
    c = [fit(x, y, m) for m in (1, 2, 3, 4)]; c = [abs(r[2]) if r and r[2] is not None else None for r in c]
    if x[0] == 1000000: c[1] = c[2] = c[3] = None                              # 12 digits refuse two of them, and the third's CORR shows ?
    p = go('fyFcst', [T_(5), P('Best fit')], fset(x, y))
    if all(z is None for z in c):
        if not any('no best fit' in t for t in p.said): bad.append((x[:5], y[:5], p.said))
    else:
        mx = max(z for z in c if z is not None); w = next(i for i, z in enumerate(c) if z is not None and mx - z < D('3E-9')); g = ['LIN', 'LOG', 'EXP', 'PWR'][w]
        if '; %s:' % g not in p.lastp()[1]: bad.append((x[:5], y[:5], g, p.lastp()[1], [str(z)[:14] for z in c]))
T('best fit: the CORR farthest from 0, the first of equals (two pairs: LIN), and no best fit when there is no CORR', not bad, bad[:3] if bad else '')
refused('Forecast pair', 'fyFcst', [T_(1)], [(1e9, 1), (1, -1e9), (1.00001, 1), (1, 0.00001)], [(0, 0), (999999999, -999999999), (0.0001, 1)], ['']); refused('Forecast x', 'fyFcst', [T_(3)], [1e9, 0.00001], [-999999999, 0, 0.0001], ['x']); refused('Forecast y', 'fyFcst', [T_(4)], [1e9, 0.00001], [0, 999999999], ['y'])
p = go('fyFcst', [T_(2)], fset([5], [7])); p2 = go('fyFcst', [T_(1)], fset(range(50), range(50))); T('the last pair stays, and a 51st is refused, in words', any('last pair stays' in t for t in p.said) and any('50 pairs' in t for t in p2.said))
# ================================================================ Order size
print('Order size, break-even'); bad = []; n_ = 0
for v in [(35, 10000, 20, 4.73, 860.21), (0.01, 0.01, 0.01, 0.01, 0.01), (999999999, 999999999, 1000, 999999999, 999999999), (0.01, 999999999, 0.01, 0.01, 1), (999999999, 1, 0.01, 0.01, 50), (12.5, 730, 25, 3, 7), (1, 365, 100, 1, 1)]:
    F_, S_, C_, P_, Q_ = map(lambda z: D(str(z)), v)
    for k in range(5):
        x = [Q_ * Q_ * C_ / 100 * P_ / 2 / S_, Q_ * Q_ * C_ / 100 * P_ / 2 / F_, 200 * F_ * S_ / Q_ / Q_ / P_, 200 * F_ * S_ / Q_ / Q_ / C_, (200 * F_ * S_ / C_ / P_).sqrt()][k]
        p = go('fyEoq', [], lambda p: (p.G.__setitem__('FYEQV', list(v)), p.G.__setitem__('FYEQLIT', k + 1), p.ns['f_FYEQCALC']())); n_ += 1; j = ' '.join(p.lastp()); w = [F_, S_, C_, P_, Q_]; w[k] = x; od = w[1] / w[4]; a = od * w[0]; b = w[4] / 2 * w[2] / 100 * w[3]
        if not shows(after(txt(p, 'Solved'), '= '), x, 4): bad.append((v, k, float(x), txt(p, 'Solved')))
        t = txt(p, 'orders a year'); u = txt(p, "A year")
        if not shows(re.match(r'\S+', t).group(0), od, 4) or not shows(after(t, 'every '), 365 / od, 4): bad.append((v, k, 'orders', float(od), t))
        if not shows(after(u, '= ') or after(u, 'carrying: '), a + b, 4): bad.append((v, k, 'cost', float(a + b), u))
T('EOQ: %d entries solved each of the five ways, with the orders and the cost of a year (0.01 and 999,999,999)' % n_, not bad, bad[:3] if bad else '')
for nm, k, hi in (('FIXCO', 1, 999999999), ('SALES', 2, 999999999), ('CARY%', 3, 1000), ('PRICE', 4, 999999999)): refused('EOQ ' + nm, 'fyEoq', [XY(100, 26 + 23 * (k - 1) + 8)], [0, 0.009, -1, hi + 1, 1.00001], [0.01, hi], [nm])
bad = []; n_ = 0
for v in [(3200, 300, 250, 150000, 10000), (0, 300, 250, 150000, 10000), (10, 5, 5, 100, 0), (10, 3, 5, 100, 0), (0, 0, 0, 0, 0), (100, 3, 0, 100, 0), (999999999, 999999999, 0, 999999999, -999999999), (7, 0.0001, 0, 0.0001, 0), (33, 4.1, 1.1, 99, 0), (10, 5, 3, 0, 50), (10, 5, 3, 0, -50)]:
    U, P_, C_, F_, R = map(lambda z: D(str(z)), v)
    for k in range(5):
        d = P_ - C_; x = [None if d == 0 else (R + F_) / d, None if U == 0 else C_ + (R + F_) / U, None if U == 0 else P_ - (R + F_) / U, U * d - R, U * d - F_][k]
        def pre(p, v=v, k=k): p.G['FYBEV'] = list(v); p.G['FYBELIT'] = k + 1; p.ns['f_FYBECALC']()
        p = go('fyBrkev', [], pre); L = p.lastp(); j = ' '.join(L); n_ += 1; t = txt(p, 'Solved')
        if x is None:
            if '?' not in L or t or 'Revenue' in j: bad.append((v, k, 'no refusal', L[-6:]))
            continue
        w = [U, P_, C_, F_, R]; w[k] = x; d = w[1] - w[2]; s = after(t, '= ')
        if not shows(s, x, 4) and not (s and num(s) == 0 and abs(x) < D('1E-15')): bad.append((v, k, float(x), t)); continue
        if (x < 0 and k < 4) != ('is below 0, which cannot be' in j): bad.append((v, k, 'below 0', L[-6:]))
        if (d > 0 and w[3] >= 0) != ('Break-even: ' in j) or (d > 0 and w[3] >= 0 and not shows(after(j, 'COST) = '), w[3] / d, 4)): bad.append((v, k, 'break-even', txt(p, 'reak-even')))
        if k == 0 and x >= 0 and d > 0 and 'round up' in t and num(after(t, 'sell ')) != math.ceil(x): bad.append((v, k, 'round up', t))
        if d < 0 and 'earns' in j: bad.append((v, k, 'earns', L[-6:]))
        if not shows(after(txt(p, 'Revenue'), 'is '), w[0] * w[1], 4): bad.append((v, k, 'revenue', float(w[0] * w[1]), txt(p, 'Revenue')))
T('break-even: %d entries solved each of the five ways (PRICE = COST, PRICE below COST, no units, all 0, FIXED 0, a loss)' % n_, not bad, bad[:3] if bad else '')
be = lambda p: (p.G.__setitem__('FYBEV', [0, 3, 0, 100, 0]), p.G.__setitem__('FYBELIT', 1), p.ns['f_FYBECALC']())
f = []
for pc in (False, True):
    a = go('fyBrkev', [T_(6), X], be, pc); b = go('fyBrkev', [T_(5)], be, pc)
    if not any('no profit and no loss' in t for z in a.pages for t in z[1]) or 'Solved: PROFIT = 0.00' not in b.lastp(): f.append((pc, [t for z in a.pages for t in z[1] if '(red)' in t], txt(b, 'Solved')))
T('at the break-even point of 33.3333 units the profit is 0.00 and the chart says no profit and no loss', not f, f)
f = []
for v, lit in (([0, 5, 9, 100, 0], 1), ([-25, 5, 9, 100, 0], 5), ([-25, 5, 9, 100, 0], 1), ([10, -3, 2, 0, 0], 5), ([10, 3, -2, 0, 0], 5), ([10, 3, 2, -5, 0], 5)):
    a = go('fyBrkev', [T_(6)], lambda p: (p.G.__setitem__('FYBEV', list(v)), p.G.__setitem__('FYBELIT', lit), p.ns['f_FYBECALC']()), True)
    if not any('below 0' in str(z) and 'no chart was drawn' in str(z) for z in a.said): f.append((v, lit, a.said, a.err))
T('the break-even chart refuses a value below 0, also when it is not the one worked out now (since beta ver14)', not f, f[:2])
for nm, k, lo in (('PRICE', 2, 0), ('COST', 3, 0), ('FIXED', 4, 0), ('PROFIT', 5, -999999999)): refused('Break-even ' + nm, 'fyBrkev', [XY(100, 26 + 23 * (k - 1) + 8)], [lo - 1, 1e9, 1.00001], [lo, 999999999, 0.0001], [nm])
# ================================================================ Linear programming
print('Linear programming'); bad = []; n_ = 0
def lp(mx, g, c, s):
    L = [(Fr(1), Fr(0), Fr(0)), (Fr(0), Fr(1), Fr(0))] + [tuple(Fr(str(z)) for z in c[3 * k:3 * k + 3]) for k in range(3) if s[k]]; sg = [2, 2] + [z for z in s if z]; pts = set(); g = [Fr(str(z)) for z in g]
    ok = lambda x, y: all((a * x + b * y <= d) if t == 1 else (a * x + b * y >= d) for (a, b, d), t in zip(L, sg))
    for (a, b, d), (e, f, h) in combinations(L, 2):
        dt = a * f - e * b
        if dt: x, y = (d * f - h * b) / dt, (a * h - e * d) / dt; pts.add((x, y)) if ok(x, y) else None
    if not pts: return 'none', None, None
    rec = lambda u, v: all((a * u + b * v <= 0) if t == 1 else (a * u + b * v >= 0) for (a, b, d), t in zip(L, sg)); dirs = [(z * b, -z * a) for a, b, d in L for z in (1, -1) if rec(z * b, -z * a)]
    val = [(g[0] * u + g[1] * v) * (1 if mx else -1) for u, v in dirs]
    if any(z > 0 for z in val): return 'ray', None, None
    P_ = {z: g[0] * z[0] + g[1] * z[1] for z in pts}; best = (max if mx else min)(P_.values()); return best, [z for z in pts if P_[z] == best], any(z == 0 for z in val)
LP = [(1, [700, 600], [6, 4, 240, 2, 4, 160, 1, 0, 30], [1, 1, 1]), (1, [600, 400], [6, 4, 240, 2, 4, 160, 1, 0, 30], [1, 1, 1]), (0, [1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1], [0, 0, 0]), (1, [1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1], [0, 0, 0]), (1, [1, 0], [1, 0, 5, 0, 1, 7, 1, 1, 100], [1, 0, 0]), (1, [1, 1], [1, 1, -1, 1, 0, 1, 1, 0, 1], [1, 0, 0]), (1, [1, 1], [1, 1, 0, 1, 0, 1, 1, 0, 1], [1, 0, 0]), (1, [-1, -1], [1, 1, 10, 1, 0, 1, 1, 0, 1], [1, 0, 0]),
      (1, [999999, 999999], [0.0001, 0.0001, 999999, 1, 0, 1, 1, 0, 1], [1, 0, 0]), (1, [1, 1], [1, 1, 3, 1, 1, 3, 2, 2, 6], [1, 1, 1]), (1, [1, 1], [1, 1, 3, 1, 1, 3, 2, 2, 6], [1, 2, 0]), (1, [7, 6], [3, 0, 1, 0, 3, 1, 7, 6, 100], [1, 1, 1]), (0, [7, -6], [3, 0, 1, 0, 7, 1, 7, 6, 100], [1, 1, 1])]
for _ in range(70): LP.append((q.randint(0, 1), q.choice([[1, 1], [2, 3], [-1, 2], [3, 0], [0.5, 0.25]]), [q.randint(-4, 9) or 1 for _ in range(9)], [q.randint(0, 2) for _ in range(3)]))
for mx, g, c, s in LP:
    r, z, ray = lp(mx, g, c, s); p = go('fyOpPage', [], lambda p: p.ns['f_FYOPEXSET'](mx, list(g), list(c), list(s), ['', '', '', ''])); L = p.lastp(); j = ' '.join(L); n_ += 1; t = txt(p, 'Best: ')
    if r == 'none': ok = 'No mix meets every limit' in j and not t
    elif r == 'ray': ok = 'P has no %s value' % ('largest' if mx else 'smallest') in j and not t
    else:
        ok = shows(after(t, 'P = '), r, 4) and (len(z) > 1) == ('a tie' in t) and ray == ('goes on forever' in j)
        if ok and len(z) == 1: ok = shows(after(t, 'x = '), z[0][0], 4) and shows(after(t, 'y = '), z[0][1], 4)
    if not ok: bad.append((mx, g, c, s, str(r), z and [(str(a), str(b)) for a, b in z], ray, L[-7:]))
T('%d linear programs against every corner in exact fractions (every limit off, no region, one point, ties, an edge or a P without end)' % n_, not bad, bad[:2] if bad else '')
refused('LP goal', 'fyOpPage', [XY(100, 30)], [(0, 0), (1e6, 1), (1, -1e6), (1.00001, 1)], [(999999, -999999), (0, 1)], ['']); refused('LP limit', 'fyOpPage', [XY(100, 55)], [(0, 0, 5), (1e6, 1, 1), (1, 1, 1e6), (1, 1, 1.00001)], [(0, 1, 0), (1, 1, -999999)], [''])
# ================================================================ Cancel, the choices on the screen, the pages
print('Cancel, sentences, pages'); bad = []; n_ = 0
R4 = [XY(100, 34 + 23 * k) for k in range(5)]
for call, forms, menus in [('fyClassic', [[T_(4)], [E, P(2)], [E, P(3)], [E, P(4), P(3)]], [[E], [E, P(4)], [E, P(5)]]), ('fyBond', [[T_(k)] for k in range(1, 6)] + [[E, P(3)]], [[E], [E, P(4)]]), ('fyCflo', [[T_(1)], [T_(3)], [E, P(1)], [E, P(3)]], [[E], [E, P(4)]]), ('fyAmrt', [[T_(3)]], [[E], [E, P(2)]]),
                           ('fyIcnv', [[T_(1)], [T_(2)], [T_(3)]], [[E]]), ('fyDeprc', [[T_(k)] for k in range(1, 6)], [[E]]), ('fyFcst', [[T_(1)], [T_(3)], [T_(4)]], [[E], [T_(5)]]), ('fyEoq', [[z] for z in R4[:4]], [[E]]), ('fyBrkev', [[z] for z in R4[1:]], [[E], [E, P(1)]]), ('fyOpPage', [[z] for z in R4[:4]], [[E], [E, P(1)]])]:
    pre = (lambda p: (p.ns['f_FYEXSET']([360, 1, 1000, -20, 0], 0, 12, 0, 4), p.G.__setitem__('FYST', 2))) if call == 'fyAmrt' else None
    base = [(s_, go(call, s_, pre).lastp()) for s_ in ([],) + (([SO],) if call == 'fyClassic' else ())]
    for s_, b0 in base:
        for ev in forms: n_ += 1; p = go(call, s_ + ev + [F(None)], pre); bad += [(call, ev, p.said)] if p.said or p.lastp() != b0 else []
        for ev in menus: n_ += 1; p = go(call, s_ + ev + [P(0)], pre); bad += [(call, ev, p.said)] if p.said or p.lastp() != b0 else []
T('Cancel at %d forms and menus: the page and its numbers stay as they were' % n_, not bad, bad[:3] if bad else '')
H = {}
for h, call in (('fyHelp', 6), ('fyBdHelp', 3), ('fyCfHelp', 3), ('fyAmHelp', 2), ('fyIcHelp', 2), ('fyDpHelp', 2), ('fyFcHelp', 2), ('fyEqHelp', 2), ('fyBeHelp', 2), ('fyOpHelp', 3)): p = go(h, [K(20)] * call, stay=True); H[h] = re.sub(r'\s+', ' ', ' '.join(p.all()))
for h, w in [('fyHelp', ['down only when the fraction is below 0.005', 'from ' + MI + '10% to 100% a period', 'uses all the digits', 'keeps the lower one']), ('fyBdHelp', ['simple interest', '0% to 50%', '181 or 182 days', 'Treasury bonds']), ('fyCfHelp', ['lowest three', MI + '10% to 100%']), ('fyAmHelp', ['rounded to the cent', 'FV is not used', '1,200 payments', '260 bars']),
             ('fyIcHelp', ['1 to 10,000']), ('fyDpHelp', ['last year takes what is left', 'rounded to the cent']), ('fyFcHelp', ['first of LIN, LOG, EXP, PWR', 'farthest from 0', 'says nothing', '12 digits keep none']), ('fyEqHelp', ['365 days', 'half an order', 'whole number of units']), ('fyBeHelp', ['FIXED / (PRICE - COST)']), ('fyOpHelp', ['too near a limit'])]:
    m = [z for z in w if z not in H[h]]; T('help states the rules that can change an answer: ' + h[2:], not m, m if m else '')
# ---- the plots: every number in words after arrows, taps and drags
def dg(): x, y = q.randint(20, 310), q.randint(34, 174); return [(x + 4 * k, y - 3 * k) for k in range(q.randint(1, 4))]
def ev_(ks, n=7):
    e = [SO]; d = []
    for _ in range(n):
        if q.random() < .5: e.append(q.choice(ks))
        else: w = dg(); e.append(XY(*w[0])); d.append(w)
    return e + [X], d
bad = []; n_ = 0; moved = 0
def say(c): bad.append(c)
for t_ in range(6):
    b = B0[[0, 1, 2, 5, 9, 11, 12, 6][t_]]; e, d = ev_([LEFT, RIGHT]); p = go('fyBond', e, bset(b, 4, 4.75), drag=d); pr = bond(*b)[4]; ys = set()
    for k in range(len(p.pages)):
        t = txt(p, 'At YLD%', k)
        if t:
            n_ += 1; y = num(after(t, 'YLD% ')); ys.add(y); sl = (pr(y - D('0.001')) - pr(y + D('0.001'))) / D('0.002') if y > 0 else None
            if not shows(after(t, 'PRICE is '), pr(y), 4) or (sl and not shows(after(txt(p, 'the price falls', k), 'about '), sl, 2)): say(('bond', b, t, float(pr(y)), txt(p, 'the price falls', k)))
    moved += len(ys) > 1
    a, t, i = CF[[0, 4, 8, 9, 15, 13, 21, 25][t_]]; f = flows(a, t); e, d = ev_([LEFT, RIGHT]); p = go('fyCflo', e, cset(a, t, i), drag=d); ys = set()
    for k in range(len(p.pages)):
        t = txt(p, 'At I% = ', k)
        if t: n_ += 1; y = num(after(t, 'I% = ')); ys.add(y); shows(after(t, 'NPV = '), npv(f, y), 2) or say(('NPV', a, t, float(npv(f, y))))
    moved += len(ys) > 1
    v = q.choice([0.01, 5, 6.7, 100]); e, d = ev_([LEFT, RIGHT]); p = go('fyIcnv', e, iset(4, 2, v), drag=d); ys = set()
    for k in range(len(p.pages)):
        t = txt(p, 'At P = ', k)
        if t: n_ += 1; y = int(num(after(t, 'At P = '))); ys.add(y); shows(after(t, 'EFF% is '), 100 * ((1 + D(str(v)) / 100 / y) ** y - 1), 4) or say(('EFF', v, t))
    moved += len(ys) > 1
    Bs, Sv, Lf, FA = [(10000, 500, 5, 200), (12000, 500, 10, 200), (1000, 0, 50, 150), (100, 100, 3, 200)][t_ % 4]; e, d = ev_([LEFT, RIGHT, T_(1)]); p = go('fyDeprc', e, lambda p: p.ns['f_FYDPEXSET'](Bs, Sv, Lf, FA, 1), drag=d); ys = set()
    b, s_ = Fr(Bs) * 100, Fr(Sv) * 100
    rv = lambda k, j: 0 if j == Lf and k == 1 else max(0, hu(b * (1 - Fr(FA, 100 * Lf)) ** j) - int(s_)) if k == 1 else hu((b - s_) * Fr((Lf - j) * (Lf - j + 1), Lf * (Lf + 1))) if k == 2 else hu((b - s_) * Fr(Lf - j, Lf))
    for k in range(len(p.pages)):
        t = txt(p, ' of %d:' % Lf, k)
        if t:
            n_ += 1; y = int(re.search(r'year (\d+)', t).group(1)); ys.add(y); L = p.pages[k][1]; got = [num(z.split(' ', 1)[1]) for z in L if re.match(r'(DB|SOYD|SL) [\d,.]+$', z)]
            w = [D(rv(j, y - 1) - rv(j, y)) / 100 if 'Depreciation' in t else D(rv(j, y)) / 100 + Sv for j in (1, 2, 3)]
            if got != w: say(('depreciation plot', Bs, Sv, Lf, t, got, w))
    moved += len(ys) > 1
    x, y = DS[[0, 1, 7, 9, 10, 14, 4, 5][t_]]; m = [1, 1, 1, 1, 4, 2, 1, 3][t_]; z = fit(x, y, m); e, d = ev_([LEFT, RIGHT, T_(1)]); p = go('fyFcst', e, fset(x, y, m, 1, 3), drag=d); ys = set()
    for k in range(len(p.pages)):
        t = txt(p, ' gives y = ', k)
        if t:
            n_ += 1; u = num(after(t, 'x = ')); ys.add(u); m = ['LIN', 'LOG', 'EXP', 'PWR'].index(t[:3]) + 1; z = fit(x, y, m); f_ = z[1] + z[0] * (u.ln() if m in (2, 4) else u); f_ = f_.exp() if m > 2 else f_; g = after(t, 'y = ')
            if not shows(g, f_, 4) and not (num(g) == 0 and abs(f_) < D('1E-9')): say(('forecast plot', x, y, m, t, float(f_)))
    moved += len(ys) > 1
    v = [(35, 10000, 20, 4.73), (12.5, 730, 25, 3), (1, 365, 100, 1), (0.01, 0.05, 0.5, 3)][t_ % 4]; F_, S_, C_, P_ = map(lambda z: D(str(z)), v); e, d = ev_([LEFT, RIGHT]); p = go('fyEoq', e, lambda p: (p.G.__setitem__('FYEQV', list(v) + [0]), p.G.__setitem__('FYEQLIT', 5), p.ns['f_FYEQCALC']()), drag=d); ys = set(); Q0 = (200 * F_ * S_ / C_ / P_).sqrt(); c0 = 2 * F_ * S_ / Q0
    for k in range(len(p.pages)):
        t = txt(p, 'Order ', k)
        if t.startswith('Order ') and '(green)' in ' '.join(p.pages[k][1]):
            n_ += 1; o = num(after(t, 'Order ')); ys.add(o); o = Q0 if abs(o - Q0) <= D('0.00005') else o; c = [F_ * S_ / o, o / 2 * C_ / 100 * P_]; g = after(t, '= ') or after(t, ': '); u = txt(p, 'EOQ ', k)
            if not shows(g, sum(c), 4) or not shows(after(u, '(green): '), c0, 4) or (' more' in t and not shows(after(t, ', '), sum(c) - c0, 4)): say(('EOQ plot', v, t, float(sum(c)), u))
    moved += len(ys) > 1
    v = [(3200, 300, 250, 150000, 10000), (100, 3, 0, 100, 0), (10, 5, 3, 0, 50), (10, 3, 5, 100, 0)][t_ % 4]; e, d = ev_([LEFT, RIGHT, UP, DN, T_(1), T_(2)], 10); p = go('fyBrkev', e, lambda p: (p.G.__setitem__('FYBEV', list(v)), p.G.__setitem__('FYBELIT', 5), p.ns['f_FYBECALC']()), drag=d); ys = set()
    for k in range(len(p.pages)):
        t = txt(p, 'units (red)', k)
        if t:
            n_ += 1; u = num(t.split()[0]); pp = num(after(txt(p, 'at a PRICE of', k), 'PRICE of ')); ys.add((u, pp)); g = u * (pp - v[2]) - v[3]; w = txt(p, 'reak-even', k); dd = pp - v[2]
            good = 'no profit and no loss' in t if g == 0 else shows(after(t, 'a profit of ' if g > 0 else 'a loss of '), abs(g), 4)
            if not good or (dd > 0) != ('Break-even at' in w) or (dd > 0 and not shows(after(w, 'Break-even at '), D(v[3]) / dd, 4)): say(('break-even plot', v, t, w, float(g)))
    moved += len(ys) > 1
    mx, g, c, s = LP[[0, 1, 4, 9, 11, 7, 6, 5][t_]]; R, z, ray = lp(mx, g, c, s); e, d = ev_([UP, DN, T_(5)]); p = go('fyOpPage', e, lambda p: p.ns['f_FYOPEXSET'](mx, list(g), list(c), list(s), ['', '', '', '']), drag=d); ys = set()
    for k in range(len(p.pages)):
        t = txt(p, 'the red line', k) or txt(p, 'touches the region', k) or txt(p, 'crosses the green', k) or txt(p, 'past the best', k); w = p.pages[k][1]
        if any('No green region' in x_ for x_ in w): n_ += 1; ok = R == 'none'
        elif t and 'P = ' in t:
            n_ += 1; o = num(after(t, 'P = ')); ys.add(o); best = D(R.numerator) / D(R.denominator); past = (o > best) if mx else (o < best)
            ok = shows(after(t, 'P = '), best, 4) and ('along its best edge' in t) == (len(z) > 1 or ray) if 'touches' in t else ('past the best' in t) == (past and 'crosses' not in t) and not ('crosses' in t and past and abs(o - best) > D('0.0001'))
        else: ok = True
        if not ok: say(('LP plot', mx, g, c, s, t, str(R)))
    moved += len(ys) > 1
T('the plots: %d sentences after arrows, taps and drags, each number worked out again from the number at the point (%d of 48 sessions moved it)' % (n_, moved), not bad and moved > 36, bad[:3] if bad else '')
for call, ev in [('fyBond', [SO, RIGHT, LEFT, XY(150, 100), X]), ('fyCflo', [SO, RIGHT, X]), ('fyIcnv', [SO, RIGHT, T_(5), LEFT, X, X]), ('fyDeprc', [SO, T_(1), RIGHT, X]), ('fyFcst', [SO, RIGHT, XY(200, 90), X]), ('fyEoq', [SO, RIGHT, T_(5), LEFT, X, X]), ('fyBrkev', [SO, RIGHT, UP, X]), ('fyOpPage', [SO, UP, T_(5), X])]: go(call, ev)
p = S(FILE, [K(20), P(1), SO, X, P(2), X, P(3), T_(4), X, P(0)]).go(); T('the whole program from its opening page: menu, three pages, quit, and the last answer handed back', p.err is None and 'IRR%' in str(p.ret) and 'see the ten FIN_ lists' in str(p.ret), p.ret)
from kit_lab import Lab as KLab
KL = KLab(FILE, 'FINANCELAB'); KL.fresh(); KL.p.G['FYFCX'] = [1, 2, 4]; KL.p.G['FYFCY'] = [3, 5, 4]
try: w4 = [KL.f('fyFcShort', m) for m in (1, 2, 3, 4)]
except Exception as x: w4 = str(x)
T('the menu of models: a model with x values too close for 12 digits says so (up to beta ver13 INSTRING got an empty text there, and the calculator stops; found on the Virtual Calculator)', w4 == ['x too close for 12 digits'] * 4, w4)
T('no session stopped with an error', not ERR, ERR[:2] if ERR else ''); T('no text passes the right edge', not WIDE, sorted(WIDE)[:4] if WIDE else '')
print('entries tried: %d sessions on the screens' % TRIED[0]); end()
