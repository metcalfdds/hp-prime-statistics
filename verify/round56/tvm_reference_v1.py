#!/usr/bin/env python3
"""tvm_reference_v1.py -- independent checks for the Classic 12C solver review.

Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions,
the direction and the decisions are the author's; the reading of the sources, the
drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.

What it checks, with no calculator:
  H   the worked examples of the HP 12c platinum user's guide, Edition 4 (2005), the
      copy in D:\\Library\\Books\\Computing & Calculators\\HP12C_bpia5184.pdf,
      section 3 (pages 50 to 66), each to the cent shown in the guide;
  P   the Finance app examples of the HP Prime User Guide (D:\\Library\\...\\
      HP_Prime_User_Guide_EN.pdf, pages 287-288 and 372) and the one Finance
      command that hp-prime-kit read on the Virtual Calculator (TvmPMT);
  M   the approved mockup's payment (CLASSIC_12C_UI_MOCKUP.md);
  E   the 12C's "Error 5" conditions for n and i, and the 12C's rule for rounding n;
  R   a problem with two interest rates and one with none;
  D   a model of the Prime's 12-digit arithmetic: the formulas a PPL program would use,
      with and without the Prime's LNP1 and EXPM1, at ordinary and at tiny rates.

The reference arithmetic is mpmath at 50 digits. Output: one line a check, then a count.
"""
import sys
from decimal import Decimal, getcontext, ROUND_HALF_EVEN, localcontext
import mpmath as mp

mp.mp.dps = 50
FAILS = []
N_CHECKS = [0]


def check(tag, ok, msg):
    N_CHECKS[0] += 1
    print(('PASS ' if ok else 'FAIL ') + tag + '  ' + msg)
    if not ok:
        FAILS.append(tag)


# ---------------------------------------------------------------- reference TVM
def odd_factor(i, frac, compound):
    """The 12C's factor on PV for an odd first period (Appendix E, page 251)."""
    if frac == 0:
        return mp.mpf(1)
    return (1 + i) ** frac if compound else 1 + i * frac


def tvm_f(i, n, pv, pmt, fv, s, compound=False):
    """0 = PV*A + (1 + i S) PMT [1 - (1+i)^-N]/i + FV (1+i)^-N  (i a decimal)."""
    i, pv, pmt, fv = mp.mpf(i), mp.mpf(pv), mp.mpf(pmt), mp.mpf(fv)
    N = int(mp.floor(n))
    frac = mp.mpf(n) - N
    a = odd_factor(i, frac, compound)
    if i == 0:
        return pv * a + pmt * N + fv
    v = (1 + i) ** (-N)
    return pv * a + (1 + i * s) * pmt * (1 - v) / i + fv * v


def solve_fv(n, ipct, pv, pmt, s, compound=False):
    i = mp.mpf(ipct) / 100
    N = int(mp.floor(n))
    if i == 0:
        return -(mp.mpf(pv) + mp.mpf(pmt) * N)
    a = odd_factor(i, mp.mpf(n) - N, compound)
    return -(pv * a + (1 + i * s) * pmt * (1 - (1 + i) ** (-N)) / i) * (1 + i) ** N


def solve_pv(n, ipct, pmt, fv, s, compound=False):
    i = mp.mpf(ipct) / 100
    N = int(mp.floor(n))
    if i == 0:
        return -(mp.mpf(pmt) * N + fv)
    a = odd_factor(i, mp.mpf(n) - N, compound)
    return -((1 + i * s) * pmt * (1 - (1 + i) ** (-N)) / i + fv * (1 + i) ** (-N)) / a


def solve_pmt(n, ipct, pv, fv, s, compound=False):
    i = mp.mpf(ipct) / 100
    N = int(mp.floor(n))
    if i == 0:
        return -(mp.mpf(pv) + fv) / N
    a = odd_factor(i, mp.mpf(n) - N, compound)
    return -(pv * a + fv * (1 + i) ** (-N)) / ((1 + i * s) * (1 - (1 + i) ** (-N)) / i)


def solve_n_raw(ipct, pv, pmt, fv, s):
    """The exact n, before the 12C rounds it; None where the 12C shows Error 5."""
    i = mp.mpf(ipct) / 100
    pv, pmt, fv = mp.mpf(pv), mp.mpf(pmt), mp.mpf(fv)
    if i <= -1:
        return None
    if i == 0:
        return None if pmt == 0 else -(pv + fv) / pmt
    c = 1 + i * s
    num, den = c * pmt - fv * i, c * pmt + pv * i
    if den == 0 or num / den <= 0:
        return None
    return mp.log(num / den) / mp.log(1 + i)


def round_n_12c(n):
    """Page 50, and the footnote on page 50: up to the next whole number, but down when
    the fraction is less than 0.005."""
    whole = mp.floor(n)
    return int(whole) if n - whole < mp.mpf('0.005') else int(whole) + 1


def error5_n(ipct, pv, pmt, fv, s):
    """Appendix D, page 247, for n: i = 0 and PMT = 0; or PMT between FV d and -PV d,
    inclusive, d = (i/100) / (1 + i S / 100); or i <= -100."""
    i = mp.mpf(ipct) / 100
    if ipct <= -100:
        return True
    if ipct == 0:
        return pmt == 0
    d = i / (1 + i * s)
    lo, hi = sorted([mp.mpf(fv) * d, -mp.mpf(pv) * d])
    return lo <= pmt <= hi


def all_rates(n, pv, pmt, fv, s, compound=False, lo=-0.99, hi=100.0, steps=40000):
    """Every periodic rate (in per cent) at which the equation balances, found by sign
    changes on a fine grid of log(1 + i) and polished with mpmath."""
    roots = []
    xs = [mp.log(1 + lo) + (mp.log(1 + hi) - mp.log(1 + lo)) * k / steps for k in range(steps + 1)]
    prev = None
    for x in xs:
        i = mp.exp(x) - 1
        if abs(i) < mp.mpf('1e-30'):
            i = mp.mpf('1e-30')
        f = tvm_f(i, n, pv, pmt, fv, s, compound)
        if prev is not None and (f == 0 or (prev[1] < 0) != (f < 0)):
            a, b, fa = prev[0], i, prev[1]
            for _ in range(200):                     # bisection: slow, sure, 50 digits
                m = (a + b) / 2
                fm = tvm_f(m, n, pv, pmt, fv, s, compound)
                if (fm < 0) == (fa < 0):
                    a, fa = m, fm
                else:
                    b = m
            r = (a + b) / 2
            roots.append(100 * r)
        prev = (i, f)
    return roots


def cents(x):
    return Decimal(str(mp.nstr(x, 40))).quantize(Decimal('0.01'))


def same_cents(tag, got, want, what):
    g = cents(got)
    check(tag, g == Decimal(want), '%s = %s (the guide shows %s)' % (what, g, want))


END, BEG = 0, 1

# ---------------------------------------------------------------- H: the 12C guide
print('== H: HP 12c platinum user\'s guide, Edition 4, section 3')
# H1, page 50-51: 10.5 % a year, monthly; 35,000 loan; 325 a month; End -> n = 328.
raw = solve_n_raw(mp.mpf('10.5') / 12, 35000, -325, 0, END)
check('H1', round_n_12c(raw) == 328, 'n = %s, rounded by the 12C\'s rule to %d (guide 328.00)'
      % (mp.nstr(raw, 10), round_n_12c(raw)))
check('H1b', mp.nstr(mp.mpf(328) / 12, 4) == '27.33', '328 / 12 = %s years (guide 27.33)'
      % mp.nstr(mp.mpf(328) / 12, 4))
fv328 = solve_fv(328, mp.mpf('10.5') / 12, 35000, -325, END)
same_cents('H1c', fv328, '181.89', 'FV at n = 328')
same_cents('H1d', fv328 - 325, '-143.11', 'final, smaller payment (FV + PMT)')
# H2, pages 53-54: 6.25 % a year, semimonthly; deposits of 775 then 50; FV 4,000; End.
i2 = mp.mpf('6.25') / 24
raw = solve_n_raw(i2, -775, -50, 4000, END)
check('H2', round_n_12c(raw) == 58, 'n = %s, rounded to %d (guide 58.00)' % (mp.nstr(raw, 10),
      round_n_12c(raw)))
fv58 = solve_fv(58, i2, -775, -50, END)
same_cents('H2b', fv58, '4027.27', 'FV at n = 58')
same_cents('H2c', fv58 - 50 - 4000, '-22.73', 'final deposit less the 4,000 already counted')
# H3, pages 55-56: 8 years quarterly; 6,000 in, 10,000 out -> i = 1.61, 6.44 a year.
r = all_rates(32, -6000, 0, 10000, END)
check('H3', len(r) == 1 and mp.nstr(r[0], 3) == '1.61', 'i = %s %% a quarter (guide 1.61)'
      % mp.nstr(r[0], 8))
check('H3b', mp.nstr(4 * r[0], 3) == '6.44', 'annual = %s (guide 6.44)' % mp.nstr(4 * r[0], 8))
# H4, page 57: 48 months at 5.9 %, 450 a month, End -> PV 19,198.60; plus 1,500 down.
pv4 = solve_pv(48, mp.mpf('5.9') / 12, -450, 0, END)
same_cents('H4', pv4, '19198.60', 'PV')
same_cents('H4b', pv4 + 1500, '20698.60', 'price')
# H5, page 58: 5 years, 12 %, 17,500 a year received, 540,000 at the end, End.
same_cents('H5', solve_pv(5, 12, 17500, 540000, END), '-369494.09', 'PV')
# H6, page 59: 29 years, 5.25 %, 243,400, End -> PMT.
same_cents('H6', solve_pmt(348, mp.mpf('5.25') / 12, 243400, 0, END), '-1363.29', 'PMT')
# H7, page 60: 15 years semiannual at 9.75 %, 3,200 down, 60,000 goal, End.
same_cents('H7', solve_pmt(30, mp.mpf('9.75') / 2, -3200, 60000, END), '-717.44', 'PMT')
# H8, page 61: balloon after 5 years of H6's mortgage.
same_cents('H8', solve_fv(60, mp.mpf('5.25') / 12, 243400, mp.mpf('-1363.29'), END),
           '-222975.98', 'FV (balloon)')
# H9, page 62: 50 a month at the BEGINNING of each month, 6.25 %, 2 years.
same_cents('H9', solve_fv(24, mp.mpf('6.25') / 12, 0, -50, BEG), '1281.34', 'FV, Begin')
# H10, page 62: property bought for 32,000 loses 2 % a year for 6 years.
same_cents('H10', solve_fv(6, -2, -32000, 0, END), '28346.96', 'FV at i = -2 %')
# H11, page 65: odd period, 36 + 16/30 months, 5 %, 4,500, compound interest (C on).
n11 = 36 + mp.mpf(16) / 30
check('H11a', mp.nstr(n11, 4) == '36.53', 'n = %s (guide 36.53)' % mp.nstr(n11, 6))
same_cents('H11', solve_pmt(n11, mp.mpf(5) / 12, 4500, 0, END, compound=True), '-135.17',
           'PMT, odd period, compound')
p_simple = solve_pmt(n11, mp.mpf(5) / 12, 4500, 0, END, compound=False)
p_comp = solve_pmt(n11, mp.mpf(5) / 12, 4500, 0, END, compound=True)
check('H11b', p_simple != p_comp, 'simple interest for the odd period gives %s, compound %s: the '
      'same to the cent here, but not the same number' % (mp.nstr(p_simple, 10), mp.nstr(p_comp, 10)))
# H12, page 66-67: 42 + 13/30 months, 3,950, 120 a month, simple interest -> i 1.16, APR 13.95.
r = all_rates(42 + mp.mpf(13) / 30, 3950, -120, 0, END, compound=False)
check('H12', len(r) == 1 and mp.nstr(r[0], 3) == '1.16', 'i = %s %% a month (guide 1.16)'
      % mp.nstr(r[0], 8))
check('H12b', mp.nstr(12 * r[0], 4) == '13.95', 'APR = %s (guide 13.95)' % mp.nstr(12 * r[0], 8))

# ---------------------------------------------------------------- P: the Prime's Finance app
print('== P: HP Prime User Guide (Finance app) and hp-prime-kit (TvmPMT on the emulator)')
same_cents('P1', solve_pmt(60, mp.mpf('5.5') / 12, 16500, 0, END), '-315.17', 'PMT, car loan')
same_cents('P2', solve_pv(60, mp.mpf('5.5') / 12, -300, 0, END), '15705.85', 'PV at 300 a month')
same_cents('P3', solve_pmt(360, mp.mpf('6.5') / 12, 150000, mp.mpf('-2.25'), END), '-948.10',
           'CalcPMT(360, 6.5, 150000, -2.25)')
same_cents('P4', solve_fv(360, mp.mpf('6.5') / 12, 150000, mp.mpf('-948.10'), END), '-2.25',
           'CalcFV(360, 6.5, 150000, -948.10)')
p5 = solve_pmt(12, mp.mpf(5) / 12, -1000, 0, END)
check('P5', mp.nstr(p5, 12) == '85.6074817885',
      'TvmPMT(12,5,-1000,0) = %s; the emulator showed 85.6074817885' % mp.nstr(p5, 15))
fv_kit = solve_fv(12, mp.mpf(5) / 12, -1000, 0, END)
check('P6', mp.nstr(fv_kit, 12) == '1051.16189788',
      'TvmFV(12,5,-1000,0) = %s; the emulator showed 1051.16189788' % mp.nstr(fv_kit, 15))
r = all_rates(12, -1000, 0, mp.mpf('1051.16'), END)
check('P7', mp.nstr(12 * r[0], 11) == '4.9998186967',
      'TvmIPYR(12,-1000,0,1051.16) = %s; the emulator showed 4.9998186967' % mp.nstr(12 * r[0], 14))
raw = solve_n_raw(mp.mpf(5) / 12, -1000, 0, mp.mpf('1051.16'), END)
check('P8', mp.nstr(raw, 12) == '11.9995657754',
      'TvmNbPmt(5,-1000,0,1051.16) = %s; the emulator showed 11.9995657754, a fraction, '
      'where the 12C would show 12' % mp.nstr(raw, 15))

# ---------------------------------------------------------------- M: the mockup
print('== M: the approved mockup')
pm = solve_pmt(360, mp.mpf('5.25') / 12, -250000, 0, END)
same_cents('M1', pm, '1380.51', 'PMT for PV -250,000, 360 months, 5.25 % a year, End')
check('M2', cents(pm) != Decimal('1380.87'), 'the picture\'s 1380.87 is not the answer (off by %s)'
      % (Decimal('1380.87') - cents(pm)))
same_cents('M3', solve_pmt(360, mp.mpf('5.25') / 12, -250000, 0, BEG), '1374.50',
           'the same loan in Begin mode, for the screen that shows the switch')

# ---------------------------------------------------------------- E: the 12C's refusals
print('== E: the 12C\'s Error 5 for n and its rounding of n')
# E1: the guide's condition and "no solution for n" are the same set.
import random
random.seed(5)
agree = 0
total = 0
for _ in range(20000):
    ip = random.choice([0, random.uniform(-50, 50)])
    pv = random.choice([0, random.uniform(-1e5, 1e5)])
    pmt = random.choice([0, random.uniform(-5e3, 5e3)])
    fv = random.choice([0, random.uniform(-1e5, 1e5)])
    s = random.choice([0, 1])
    e5 = error5_n(ip, pv, pmt, fv, s)
    raw = solve_n_raw(ip, pv, pmt, fv, s)
    bad = raw is None or raw < 0
    total += 1
    agree += (e5 == (raw is None)) or (raw is not None and raw < 0 and not e5)
check('E1', agree == total, 'Error 5 (page 247) is exactly "no n exists" in %d of %d random problems'
      % (agree, total))
neg = 0
for _ in range(20000):
    ip = random.uniform(0.1, 30)
    pv = random.uniform(-1e5, 1e5)
    pmt = random.uniform(-5e3, 5e3)
    fv = random.uniform(-1e5, 1e5)
    raw = solve_n_raw(ip, pv, pmt, fv, 0)
    if raw is not None and raw < 0:
        neg += 1
print('     note: %d of 20,000 random problems with no Error 5 give a NEGATIVE n; the guide '
      'does not say what the 12C shows then, so the program refuses them in a sentence' % neg)
check('E2', round_n_12c(mp.mpf('318.15')) == 319, 'n = 318.15 is shown as 319 (page 50)')
check('E3', round_n_12c(mp.mpf('360.004')) == 360, 'n = 360.004 is shown as 360 (footnote)')
check('E4', round_n_12c(mp.mpf('360.005')) == 361, 'n = 360.005 is shown as 361')
check('E5', error5_n(0, 1000, 0, -1000, END), 'i = 0 and PMT = 0 is Error 5 for n')
check('E6', error5_n(1, 1000, -10, 0, END), 'PMT = -10 cannot pay off 1,000 at 1 %: Error 5')

# ---------------------------------------------------------------- R: rates with 2 answers or none
print('== R: interest rates with two answers, or none')
r = all_rates(2, -1000, 2300, -3620, END)
check('R1', len(r) == 2 and [mp.nstr(x, 6) for x in r] == ['10.0', '20.0'],
      'n 2, PV -1,000, PMT 2,300, FV -3,620: rates %s %% (two answers)' % [mp.nstr(x, 8) for x in r])
r = all_rates(5, 1000, 100, 100, END)
check('R2', r == [], 'PV, PMT and FV all positive: no rate (%s); the 12C: "Cash flows all have '
      'same sign"' % r)
r = all_rates(360, -250000, mp.mpf('1380.51'), 0, END)
check('R3', len(r) == 1 and mp.nstr(12 * r[0], 5) == '5.25', 'the mockup\'s loan gives back '
      '%s %% a year' % mp.nstr(12 * r[0], 8))
r = all_rates(10, -1000, 100, 0, END)
check('R4', len(r) == 1 and abs(r[0]) < mp.mpf('1e-20'), 'payments that only repay the loan: '
      'the rate is 0 (%s), where the formula divides by i' % mp.nstr(r[0], 5))

# ---------------------------------------------------------------- A and C: for the next pages
print('== A: amortization with the 12C\'s rounding (page 70); C: NPV and IRR (pages 75-78)')


def rnd2(x):
    return mp.mpf(str(Decimal(mp.nstr(x, 40)).quantize(Decimal('0.01'), rounding='ROUND_HALF_UP')))


def amort(pv, ipct, pmt, k, s=END):
    """Appendix E, page 251: each period's interest is |PV x i| ROUNDED to the display's
    decimals (2), with the sign of PMT; the principal is what is left of the payment."""
    i = mp.mpf(ipct) / 100
    tot_int = tot_prn = mp.mpf(0)
    for j in range(k):
        it = rnd2(abs(pv * i)) * (1 if pmt > 0 else -1)
        prn = pmt - it
        pv = pv + prn
        tot_int += it
        tot_prn += prn
    return tot_int, tot_prn, pv


ti, tp, bal = amort(mp.mpf(250000), mp.mpf('5.25') / 12, mp.mpf('-1498.12'), 12)
same_cents('A1', ti, '-13006.53', 'interest in the first 12 payments')
same_cents('A2', tp, '-4970.91', 'principal in the first 12 payments')
same_cents('A3', bal, '245029.09', 'balance after 12 payments')
ti2, tp2, bal2 = amort(bal, mp.mpf('5.25') / 12, mp.mpf('-1498.12'), 12)
same_cents('A4', ti2, '-12739.18', 'interest in payments 13 to 24')
same_cents('A5', tp2, '-5238.26', 'principal in payments 13 to 24')
same_cents('A6', bal2, '239790.83', 'balance after 24 payments')
pv_u, ti_u = mp.mpf(250000), mp.mpf(0)
for _ in range(12):
    it = -pv_u * mp.mpf('5.25') / 1200
    ti_u += it
    pv_u = pv_u - mp.mpf('1498.12') - it
check('A8', cents(ti_u) != Decimal('-13006.53') and cents(pv_u) != Decimal('245029.09'),
      'without rounding each month\'s interest the year comes to %s and %s: the 12C\'s rounding '
      'is needed to match its page 70' % (cents(ti_u), cents(pv_u)))
same_cents('A7', solve_pmt(300, mp.mpf('5.25') / 12, 250000, 0, END), '-1498.12',
           'the payment the example states for 25 years')


def npv(rate_pct, flows):
    r = mp.mpf(rate_pct) / 100
    return sum(mp.mpf(c) / (1 + r) ** t for t, c in enumerate(flows))


f1 = [-80000, -500, 4500, 5500, 4500, 130000]
same_cents('C1', npv(13, f1), '212.18', 'NPV at 13 %, page 75')
f2 = [-79000, 14000, 11000, 10000, 10000, 10000, 9100, 9000, 9000, 4500, 100000]
same_cents('C2', npv(mp.mpf('13.5'), f2), '907.77', 'NPV at 13.5 %, grouped cash flows, page 77')
irr = mp.findroot(lambda r: npv(r, f2), 13.5)
check('C3', mp.nstr(irr, 4) == '13.72', 'IRR = %s %% (page 78: 13.72)' % mp.nstr(irr, 8))

# ---------------------------------------------------------------- D: 12 digits
print('== D: a model of the Prime\'s 12-digit arithmetic')


def d12(x):
    with localcontext() as c:
        c.prec = 12
        c.rounding = ROUND_HALF_EVEN
        return +Decimal(x)


def lnp1_12(x):
    return d12(mp.nstr(mp.log1p(mp.mpf(str(x))), 30))


def expm1_12(x):
    return d12(mp.nstr(mp.expm1(mp.mpf(str(x))), 30))


def pmt12(n, ipct, pv, fv, s, careful):
    """The payment in 12 digits, each step rounded, as a PPL routine would compute it.
    careful: (1+i)^-n from EXPM1(-n LNP1(i)) and the annuity factor from it; else from ^."""
    getcontext().prec = 12
    i = d12(Decimal(str(ipct)) / 100)
    n = Decimal(n)
    if careful:
        em = expm1_12(d12(-n * lnp1_12(i)))         # (1+i)^-n - 1, with its digits
        vn = d12(em + 1)
        ann = d12(-em / i)                           # [1 - (1+i)^-n] / i
    else:
        vn = d12(d12(1 + i) ** -n)
        ann = d12(d12(1 - vn) / i)
    c = d12(1 + i * s)
    return d12(-(Decimal(pv) + Decimal(fv) * vn) / d12(c * ann))


for tag, (n, ip, pv, fv, s) in {'D1': (360, Decimal('5.25') / 12, -250000, 0, END),
                                'D2': (348, Decimal('5.25') / 12, 243400, 0, END),
                                'D3': (24, Decimal('6.25') / 12, 0, 1281.34, BEG)}.items():
    exact = solve_pmt(n, mp.mpf(str(ip)), pv, fv, s)
    for careful in (False, True):
        got = pmt12(n, ip, pv, fv, s, careful)
        relerr = abs((mp.mpf(str(got)) - exact) / exact)
        check(tag + ('c' if careful else 'p'), cents(mp.mpf(str(got))) == cents(exact),
              '%s, %s formula: %s against %s (relative error %s)'
              % ('ordinary rate', 'LNP1/EXPM1' if careful else 'plain ^', got,
                 mp.nstr(exact, 14), mp.nstr(relerr, 3)))

# Tiny rates: the plain formula loses its digits, the careful one keeps them.
for tag, ip in (('D4', Decimal('1E-6')), ('D5', Decimal('1E-9'))):
    exact = solve_pmt(360, mp.mpf(str(ip)), -250000, 0, END)
    plain = pmt12(360, ip, -250000, 0, END, False)
    care = pmt12(360, ip, -250000, 0, END, True)
    ep = abs((mp.mpf(str(plain)) - exact) / exact)
    ec = abs((mp.mpf(str(care)) - exact) / exact)
    check(tag, ec < mp.mpf('1e-9') and ec < ep,
          'i = %s %% a period: exact %s; plain ^ %s (error %s); LNP1/EXPM1 %s (error %s)'
          % (ip, mp.nstr(exact, 14), plain, mp.nstr(ep, 3), care, mp.nstr(ec, 3)))

print()
print('%d checks, %d failed%s' % (N_CHECKS[0], len(FAILS), (': ' + ', '.join(FAILS)) if FAILS else ''))
sys.exit(1 if FAILS else 0)
