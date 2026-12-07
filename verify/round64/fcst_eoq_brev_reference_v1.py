#!/usr/bin/env python3
"""fcst_eoq_brev_reference_v1.py -- the reference for FinanceLab beta ver06's three new pages (round 64), worked at 50 digits
(mpmath) from the formulas of the books, and checked against every answer that the books print for these pages.

FORECASTING (the curve fit of the HP 17BII and 19BII; 17BII owner's manual, Edition 1, 1988, Appendix B, page 240; 19BII owner's
  manual, Edition 2, 1991, Appendix B, page 302): the models LIN y = B + M x, LOG y = B + M ln x, EXP y = B e^(M x) and PWR
  y = B x^M, each fitted by least squares as a straight line through x or ln x and y or ln y; M = SXY / SX2, B = mean(Y) - M
  mean(X), or e to that for EXP and PWR, and CORR = SXY / (SX2 SY2)^0.5.  The HP 10bII+ user's guide (page 125) adds two
  models, b m^x (the same fit as EXP) and m / x + b, and a best fit; the 12c platinum user's guide (pages 97 and 98) estimates x
  from y by the linear fit.
ORDER SIZE (19BII owner's manual, page 261): EOQ = SQRT(2 x FIXCO x SALES / (CARY% / 100 x PRICE)).
BREAK-EVEN (HP 10bII+ user's guide, chapter 11, and page 135): PROFIT = (SP - VC) x UNITS - FC.

The pages are the printed page numbers: the scanned 17BII and 19BII manuals print theirs at the foot of the page (the 17BII's
answers for the radio ads are on page 126, the 19BII's on page 170, its EOQ on page 261); the 10bII+ guide's PDF page is its
printed page plus 8 (Table 11-2 is on page 110).

    python3 verify/round64/fcst_eoq_brev_reference_v1.py        (prints each check)
"""
import mpmath as mp
mp.mp.dps = 50
NAMES = {1: 'LIN', 2: 'LOG', 3: 'EXP', 4: 'PWR'}


def fit(xs, ys, m):
    """the 17BII's fit of model m (1 LIN, 2 LOG, 3 EXP, 4 PWR): {M, b, B, r}"""
    u = [mp.mpf(str(x)) for x in xs]; w = [mp.mpf(str(y)) for y in ys]
    if m in (2, 4): u = [mp.log(x) for x in u]
    if m >= 3: w = [mp.log(y) for y in w]
    n = len(u); ub = sum(u) / n; wb = sum(w) / n
    su = sum((a - ub) ** 2 for a in u); sw = sum((c - wb) ** 2 for c in w); suw = sum((a - ub) * (c - wb) for a, c in zip(u, w))
    M = suw / su; b = wb - M * ub
    return dict(m=m, M=M, b=b, B=mp.exp(b) if m >= 3 else b, r=suw / mp.sqrt(su * sw), ub=ub, wb=wb)


def y_of(F, x):
    x = mp.mpf(str(x)); u = mp.log(x) if F['m'] in (2, 4) else x
    w = F['b'] + F['M'] * u
    return mp.exp(w) if F['m'] >= 3 else w


def x_of(F, y):
    y = mp.mpf(str(y)); w = mp.log(y) if F['m'] >= 3 else y
    u = (w - F['b']) / F['M']
    return mp.exp(u) if F['m'] in (2, 4) else u


def r_inverse(xs, ys):
    """the 10bII+'s model 6, y = m / x + b: its correlation"""
    u = [1 / mp.mpf(str(x)) for x in xs]; w = [mp.mpf(str(y)) for y in ys]
    n = len(u); ub = sum(u) / n; wb = sum(w) / n
    return sum((a - ub) * (c - wb) for a, c in zip(u, w)) / mp.sqrt(sum((a - ub) ** 2 for a in u) * sum((c - wb) ** 2 for c in w))


def best(xs, ys):
    """the model of the four whose CORR is farthest from 0 (the first of equals)"""
    rs = [abs(fit(xs, ys, m)['r']) for m in (1, 2, 3, 4)]
    return 1 + rs.index(max(rs))


def eoq(fixco, sales, cary, price):
    return mp.sqrt(2 * mp.mpf(str(fixco)) * mp.mpf(str(sales)) / (mp.mpf(str(cary)) / 100 * mp.mpf(str(price))))


def costs(fixco, sales, cary, price, q):
    """a year's cost of ordering, of carrying the stock (half an order on the average), and both, for orders of q"""
    f, s, c, p, q = (mp.mpf(str(v)) for v in (fixco, sales, cary, price, q))
    return s / q * f, q / 2 * c / 100 * p, s / q * f + q / 2 * c / 100 * p


def breakeven(units, price, cost, fixed, profit, lit):
    U, P, C, F, R = (mp.mpf(str(v)) for v in (units, price, cost, fixed, profit))
    if lit == 1: return (R + F) / (P - C)
    if lit == 2: return C + (R + F) / U
    if lit == 3: return P - (R + F) / U
    if lit == 4: return U * (P - C) - R
    return U * (P - C) - F


def rnd(x, d):
    """x rounded to d decimals, a half away from zero (in decimal, from 40 digits), as text with commas"""
    from decimal import Decimal, ROUND_HALF_UP
    v = Decimal(mp.nstr(x, 40, strip_zeros=False)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return '{:,}'.format(v)


ADS = ([2, 1, 3, 5, 5, 4], [1400, 920, 1100, 2265, 2890, 2200])
HOURS = ([17000, 25000, 26000, 20000, 21000, 28000, 15000], [32, 40, 45, 40, 38, 50, 35])
DRINKS3 = ([32, 35, 38], [415, 515, 725])
DRINKS5 = ([32, 35, 38, 43, 37], [415, 515, 725, 1023, 685])
SALES5 = ([1, 2, 3, 4, 5], [10000, 11210, 13060, 16075, 20590])


def checks():
    """(source, what, ours, printed): every answer the books print for the three pages"""
    out = []
    A = fit(*ADS, 1)
    out += [('17BII p. 126', 'CORR of the radio ads (LIN)', rnd(A['r'], 2), '0.90'),
            ('17BII p. 126', 'SALES for 7 minutes', rnd(y_of(A, 7), 2), '3,357.38'),
            ('17BII p. 126', 'MINUTES for sales of 3,000', rnd(x_of(A, 3000), 2), '6.16'),
            ('19BII p. 170', 'CORR of the same pairs', rnd(A['r'], 2), '0.90'),
            ('19BII p. 170', 'YLIST for XLIST 7', rnd(y_of(A, 7), 2), '3,357.38'),
            ('10bII+ p. 123', 'y-intercept', rnd(A['B'], 2), '376.25'), ('10bII+ p. 123', 'slope', rnd(A['M'], 2), '425.88'),
            ('10bII+ p. 124', 'correlation', rnd(A['r'], 2), '0.90'),
            ('10bII+ p. 124', 'sales for 7 minutes', rnd(y_of(A, 7), 2), '3,357.38'),
            ('10bII+ p. 124', 'sales for 8 minutes', rnd(y_of(A, 8), 2), '3,783.25'),
            ('10bII+ p. 124', 'minutes for 3,000', rnd(x_of(A, 3000), 2), '6.16')]
    H = fit(*HOURS, 1)
    out += [('12C p. 97', 'sales for a 48-hour week (x from y)', rnd(x_of(H, 48), 2), '28,818.93'),
            ('12C p. 98', 'correlation coefficient', rnd(H['r'], 2), '0.90'),
            ('12C p. 98', 'y-intercept A', rnd(H['B'], 2), '15.55'), ('12C p. 98', 'slope B', rnd(H['M'], 3), '0.001')]
    P3 = fit(*DRINKS3, 4)
    out += [('10bII+ p. 117', 'temperature for 800 drinks (PWR)', rnd(x_of(P3, 800), 2), '39.49'),
            ('10bII+ p. 117', 'correlation (PWR)', rnd(P3['r'], 9), '0.988080878'),
            ('10bII+ p. 117', 'drinks at 43 degrees (PWR)', rnd(y_of(P3, 43), 2), '1,053.49')]
    P5 = fit(*DRINKS5, 4); bm = best(*DRINKS5)
    rs6 = [abs(fit(*DRINKS5, m)['r']) for m in (1, 2, 3, 4)] + [abs(r_inverse(*DRINKS5))]
    out += [('10bII+ p. 118', 'drinks at 45 degrees (PWR)', rnd(y_of(P5, 45), 2), '1,204.67'),
            ('10bII+ p. 118', 'the best fit (of the four, and of the 10bII+\'s six)', NAMES[bm] + (' of six' if max(rs6) == rs6[0] else ''),
             'LIN of six'),
            ('10bII+ p. 118', 'drinks at 45 degrees (best fit)', rnd(y_of(fit(*DRINKS5, bm), 45), 2), '1,128.12')]
    S = fit(*SALES5, 1)
    out += [('10bII+ p. 138', 'sales in year 6', rnd(y_of(S, 6), 2), '22,000.50'),
            ('10bII+ p. 138', 'sales in year 7', rnd(y_of(S, 7), 2), '24,605.00')]
    out += [('19BII p. 261', 'EOQ', rnd(eoq(35, 10000, 20, 4.73), 2), '860.21')]
    out += [('10bII+ p. 110', 'UNITS for a profit of 10,000', rnd(breakeven(0, 300, 250, 150000, 10000, 1), 2), '3,200.00'),
            ('10bII+ p. 111', 'FIXED for 10,000 filters', rnd(breakeven(10000, 45, 23, 0, 0, 4), 2), '220,000.00')]
    return out


if __name__ == '__main__':
    bad = 0
    for src, what, ours, printed in checks():
        ok = ours == printed
        bad += not ok
        print('%-4s %-14s %-52s %14s  (printed %s)' % ('ok' if ok else 'FAIL', src, what, ours, printed))
    print('%d checks, %d failed' % (len(checks()), bad))
