#!/usr/bin/env python3
"""bond_reference_v1.py -- the price and the yield of a bond, worked out in Python at 50 digits (mpmath), from the
formulas of the HP 12c platinum user's guide, Edition 4 (2005), Appendix E, page 253, which follow the Securities
Industry Association's Standard Securities Calculation Methods (Mayle, 1993); and checked against every bond example
that the 12C guide and the HP 10bII+ user's guide print.

A bond here: a settlement date, a maturity date, a coupon (% a year), coupons once or twice a year, a day count
(actual/actual, or the 12C's 30/360), a redemption value per 100 of face value (100, or a call price), and either a yield
(% a year) or a price (per 100). The coupon dates are the maturity date stepped back 12 / (coupons a year) months at a
time, on the maturity's day of the month, or on the last day of a shorter month; when the maturity falls on the last
day of its month, every coupon date falls on the last day of its month.

    python3 bond_reference_v1.py        (prints the checks; about a second)
"""
import datetime, calendar
import mpmath as mp
mp.mp.dps = 50

def days_actual(a, b): return (b - a).days

def days_360(a, b):
    """The 12C's 30/360 day count (guide, Appendix E, page 252)."""
    z1 = 30 if a.day == 31 else a.day
    if b.day == 31 and a.day in (30, 31): z2 = 30
    else: z2 = b.day
    return 360 * (b.year - a.year) + 30 * (b.month - a.month) + (z2 - z1)

def coupon_date(mat, k, per):
    """The k-th coupon date before maturity (k = 0 is the maturity itself)."""
    step = 12 // per
    t = mat.year * 12 + (mat.month - 1) - k * step
    y, mo = divmod(t, 12); mo += 1
    last = calendar.monthrange(y, mo)[1]
    eom = mat.day == calendar.monthrange(mat.year, mat.month)[1]
    return datetime.date(y, mo, last if eom else min(mat.day, last))

def schedule(settle, mat, per, basis):
    """N (coupons still to come), DCS, DSC, E and DSM, as Appendix E names them."""
    k = 0
    while coupon_date(mat, k, per) > settle: k += 1
    prev, nxt = coupon_date(mat, k, per), coupon_date(mat, k - 1, per)
    if basis == 'actual':
        E, DCS, DSM = days_actual(prev, nxt), days_actual(prev, settle), days_actual(settle, mat)
    else:
        E, DCS, DSM = 360 // per, days_360(prev, settle), days_360(settle, mat)
    return k, DCS, E - DCS, E, DSM, prev, nxt

def price(settle, mat, cpn, yld, rdv=100, per=2, basis='actual', sum_terms=True):
    """The clean price per 100 and the accrued interest (Appendix E, with 2 replaced by the coupons a year)."""
    N, DCS, DSC, E, DSM, prev, nxt = schedule(settle, mat, per, basis)
    cpn, yld, rdv = mp.mpf(cpn), mp.mpf(yld), mp.mpf(rdv)
    c = cpn / per                                        # one coupon, per 100
    ai = c * mp.mpf(DCS) / E                             # accrued interest
    if N == 1:                                           # in the last coupon period: simple interest
        p = 100 * (rdv + c) / (100 + mp.mpf(DSM) / E * yld / per) - ai
    else:
        v = 1 / (1 + yld / (100 * per)); f = mp.mpf(DSC) / E
        if sum_terms:
            s = sum(c * v ** (k - 1 + f) for k in range(1, N + 1))
        else:
            s = c * v ** f * (N if yld == 0 else (1 - v ** N) / (1 - v))
        p = rdv * v ** (N - 1 + f) + s - ai
    return p, ai

def yld_from(settle, mat, cpn, pr, rdv=100, per=2, basis='actual'):
    """The yield (% a year) that gives the price pr: the price falls as the yield rises, so there is one."""
    lo, hi = mp.mpf(-50), mp.mpf(200)
    for _ in range(200):
        mid = (lo + hi) / 2
        if price(settle, mat, cpn, mid, rdv, per, basis)[0] > pr: lo = mid
        else: hi = mid
    return (lo + hi) / 2

D = datetime.date
CASES = [
    # where printed, settlement, maturity, coupon, rdv, per, basis, given, printed answers
    ("12C guide p. 82: price", D(2004, 4, 28), D(2018, 6, 4), 6.75, 100, 2, 'actual', ('yield', 4.75), {'price': '120.38', 'total': '123.07'}),
    ("12C guide p. 83: yield", D(2004, 4, 28), D(2018, 6, 4), 6.75, 100, 2, 'actual', ('price', 122.125), {'yield': '4.60'}),
    ("12C guide p. 220: 30/360, yield 4.75", D(2004, 8, 28), D(2008, 6, 1), 5.5, 100, 2, '360', ('yield', 4.75), {'price': '102.55', 'ai': '1.33'}),
    ("12C guide p. 221: 30/360, yield 4.5", D(2004, 8, 28), D(2008, 6, 1), 5.5, 100, 2, '360', ('yield', 4.5), {'price': '103.41', 'ai': '1.33', 'total': '104.74'}),
    ("12C guide p. 221: 30/360, price 105", D(2004, 8, 28), D(2008, 6, 1), 5.5, 100, 2, '360', ('price', 105), {'yield': '4.05'}),
    ("12C guide p. 221: 30/360, price 104", D(2004, 8, 28), D(2008, 6, 1), 5.5, 100, 2, '360', ('price', 104), {'yield': '4.33'}),
    ("12C guide p. 224-225: annual Eurobond", D(2004, 8, 15), D(2023, 12, 1), 6.5, 100, 1, 'actual', ('yield', 7), {'price': '94.75', 'ai': '4.58'}),
    ("10bII+ guide p. 105-106: price", D(2010, 4, 28), D(2020, 6, 4), 6.75, 100, 2, 'actual', ('yield', 4.75), {'price': '115.89', 'ai': '2.69', 'total': '118.58'}),
    ("10bII+ guide p. 106-107: yield to call at 104", D(2012, 4, 15), D(2020, 10, 15), 5.5, 104, 2, 'actual', ('price', 101), {'yield': '5.72'}),
    ("10bII+ guide p. 107: yield to maturity", D(2012, 4, 15), D(2020, 10, 15), 5.5, 100, 2, 'actual', ('price', 101), {'yield': '5.35'}),
    ("19BII manual p. 137: price", D(1987, 8, 10), D(2002, 5, 1), 6.75, 100, 2, 'actual', ('yield', 8.25), {'price': '87.33', 'ai': '1.85', 'total': '89.18'}),
    ("19BII manual p. 137: yield at 88 3/8", D(1987, 8, 10), D(2002, 5, 1), 6.75, 100, 2, 'actual', ('price', 88.375), {'yield': '8.12'}),
    ("19BII manual p. 138: 30/360 price", D(1988, 5, 2), D(2007, 3, 3), 6, 100, 2, '360', ('yield', 5.7), {'price': '103.43'}),
    ("19BII manual p. 138: yield to call", D(1988, 5, 2), D(1991, 3, 3), 6, 102.75, 2, '360', ('price', 103.43), {'yield': '5.58'}),
    ("19BII manual p. 138-139: zero coupon", D(1986, 5, 19), D(2000, 6, 30), 0, 100, 2, '360', ('yield', 10), {'price': '25.23'}),
]

def run():
    ok = bad = 0
    for name, s, m, cpn, rdv, per, basis, given, want in CASES:
        if given[0] == 'yield':
            p, ai = price(s, m, cpn, given[1], rdv, per, basis)
            got = {'price': p, 'ai': ai, 'total': p + ai}
        else:
            y = yld_from(s, m, cpn, given[1], rdv, per, basis)
            got = {'yield': y}
        for k, w in want.items():
            g = '%.2f' % float(got[k])
            good = g == w
            ok += good; bad += not good
            print('%s  %-46s %-6s %s (printed %s)' % ('ok  ' if good else 'FAIL', name, k, g, w))
    # the closed form for the coupons' sum against the sum itself
    import random
    r = random.Random(1); worst = 0
    for _ in range(300):
        s = D(2000, 1, 1) + datetime.timedelta(days=r.randrange(0, 9000))
        m = s + datetime.timedelta(days=r.randrange(1, 30 * 365))
        args = (s, m, r.uniform(0, 12), r.choice((0, r.uniform(0, 30))), 100, r.choice((1, 2)), r.choice(('actual', '360')))
        worst = max(worst, abs(price(*args)[0] - price(*args, sum_terms=False)[0]))
    good = worst < mp.mpf('1e-40'); ok += good; bad += not good
    print('%s  the coupons\' sum in closed form against the sum itself, 300 random bonds: the largest difference %s' % ('ok  ' if good else 'FAIL', mp.nstr(worst, 3)))
    print('\n%d checks, %d failed' % (ok + bad, bad))
    return bad

if __name__ == '__main__':
    raise SystemExit(1 if run() else 0)
