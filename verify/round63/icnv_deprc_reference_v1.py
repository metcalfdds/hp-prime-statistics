#!/usr/bin/env python3
"""icnv_deprc_reference_v1.py -- interest-rate conversion and depreciation, worked out exactly or at 50 digits, and checked
against every example of them that the books print.

INTEREST RATES (the ICNV menu of the HP 17BII and 19BII; 17BII owner's manual, Appendix B):
    EFF% = 100 [(1 + NOM%/100/P)^P - 1],  and at every instant (CONT) EFF% = 100 [e^(NOM%/100) - 1];
    NOM% = 100 P [(1 + EFF%/100)^(1/P) - 1],  and at every instant NOM% = 100 ln(1 + EFF%/100).
    Worked out with mpmath at 50 digits.

DEPRECIATION (the DEPRC menu; 17BII owner's manual, Appendix B; 12c platinum user's guide, Appendix E, page 255): the
remaining depreciable value (RDV) after year j of a life of L years, for BASIS B and SALV S:
    SL    (B - S) (L - j) / L
    SOYD  (B - S) (L - j)(L - j + 1) / (L (L + 1))
    DB    B (1 - FACT/100/L)^j - S, never below 0, and 0 after year L (the last year takes what is left)
each rounded to the cent, a half up, as the 17BII and 19BII round their values inside (19BII owner's manual, page 141, note),
and each year's depreciation the drop in RDV.  Worked out with Python's fractions, exactly: the cents are those of the exact
value, rounded.  This rounding gives SOYD 1,672.72 for year 3 of the 17BII's camera (page 109), as the manual prints, where
(B - S) 8/55 itself is 1,672.7272...; the closed form rounded would give 1,672.73.

    python3 icnv_deprc_reference_v1.py        (prints the checks against the books; about a second)
"""
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 50


def eff(nom, P=None):
    """EFF% from NOM%, compounded P times a year, or at every instant when P is None"""
    r = mp.mpf(str(nom)) / 100
    if P is None:
        return 100 * mp.expm1(r)
    return 100 * mp.expm1(P * mp.log1p(r / P))


def nom(effv, P=None):
    """NOM% from EFF%"""
    e = mp.mpf(str(effv)) / 100
    if P is None:
        return 100 * mp.log1p(e)
    return 100 * P * mp.expm1(mp.log1p(e) / P)


def half_up(x):
    """a Fraction rounded to a whole number, a half up (the values here are never below 0)"""
    return (x + F(1, 2)).numerator // (x + F(1, 2)).denominator


def rdv_cents(basis, salv, life, fact):
    """{'DB': [...], 'SOYD': [...], 'SL': [...]}: the RDV in cents after each year j from 0 to life"""
    Bc, Sc = round(F(str(basis)) * 100), round(F(str(salv)) * 100)
    Dc = Bc - Sc
    L = life
    sl = [half_up(F(Dc * (L - j), L)) for j in range(L + 1)]
    soyd = [half_up(F(Dc * (L - j) * (L - j + 1), L * (L + 1))) for j in range(L + 1)]
    q = F(100 * L - fact, 100 * L)
    db = []
    for j in range(L + 1):
        if j == 0: db.append(Dc)
        elif j == L: db.append(0)
        else: db.append(max(0, half_up(Bc * q ** j) - Sc))
    return {'DB': db, 'SOYD': soyd, 'SL': sl}


def year(rdv, j):
    """(depreciation in year j, RDV after it), in money, from a list of RDV in cents"""
    return F(rdv[j - 1] - rdv[j], 100), F(rdv[j], 100)


# ---- the books' examples: (source, what, worked out, printed) ----
def icnv_examples():
    c51 = nom(eff(5, 365), 12)
    return [
        ('17BII p. 73', '18% compounded monthly', eff(18, 12), '19.56'),
        ('17BII p. 76', 'bank 1: 6.7% quarterly', eff(6.7, 4), '6.87'),
        ('17BII p. 76', 'bank 2: 6.65% monthly', eff(6.65, 12), '6.86'),
        ('17BII p. 76', 'bank 3: 6.65% continuously', eff(6.65), '6.88'),
        ('17BII p. 78', '5% daily (365)', eff(5, 365), '5.13'),
        ('17BII p. 78', 'that EFF% as a monthly NOM%', c51, '5.01'),
        ('19BII p. 102', '12% twice a year', eff(12, 2), '12.36'),
        ('19BII p. 102', 'that EFF% as a monthly NOM% (the Canadian factor)', nom(eff(12, 2), 12), '11.71'),
        ('12C p. 213', '5.25% quarterly', eff(5.25, 4), '5.35'),
        ('12C p. 215', '5.25% monthly', eff(5.25, 12), '5.38'),
        ('12C p. 216', 'EFF% 5.35 as a quarterly NOM%', nom(5.35, 4), '5.25'),
        ('12C p. 216', '5.25% continuously', eff(5.25), '5.39'),
        ('10bII+ p. 80', 'first bank: 6.70% quarterly', eff(6.7, 4), '6.87'),
        ('10bII+ p. 80', 'second bank: 6.65% monthly', eff(6.65, 12), '6.86'),
        ('10bII+ p. 80', 'third bank: 6.63%, 360 times a year', eff(6.63, 360), '6.85'),
        ('10bII+ p. 81', '5% daily (365)', eff(5, 365), '5.13'),
        ('10bII+ p. 81', 'that EFF% as a monthly NOM%', c51, '5.01'),
    ]


def deprc_examples():
    m = rdv_cents(10000, 500, 5, 200)
    cam = rdv_cents(12000, 500, 10, 200)
    t4 = rdv_cents(4000, 1000, 4, 200)
    d7 = rdv_cents(5000, 0, 7, 200)
    out = []
    for src, rd, meth, j, dep, left in [
            ('12C p. 84', m, 'DB', 1, '4,000.00', '5,500.00'), ('12C pp. 84-85', m, 'DB', 2, '2,400.00', '3,100.00'),
            ('12C p. 85', m, 'DB', 3, '1,440.00', '1,660.00'), ('17BII p. 106', m, 'SL', 3, '1,900.00', None),
            ('19BII p. 142', m, 'SL', 3, '1,900.00', '3,800.00'), ('17BII p. 109', cam, 'SOYD', 3, '1,672.72', None),
            ('17BII p. 109', cam, 'SOYD', 4, '1,463.64', None), ('10bII+ p. 84', m, 'SL', 1, '1,900.00', '7,600.00'),
            ('10bII+ p. 84', m, 'SL', 2, '1,900.00', '5,700.00'), ('10bII+ p. 85', t4, 'SOYD', 1, '1,200.00', None),
            ('10bII+ p. 85', t4, 'SOYD', 3, '600.00', '300.00'), ('10bII+ p. 86', d7, 'DB', 1, '1,428.57', None),
            ('10bII+ p. 86', d7, 'DB', 2, '1,020.41', None), ('10bII+ p. 86', d7, 'DB', 3, '728.86', '1,822.16')]:
        out.append((src, meth, j, year(rd[meth], j), dep, left))
    return out


def money(x):
    return '{:,.2f}'.format(x)


if __name__ == '__main__':
    bad = 0
    for src, what, v, printed in icnv_examples():
        got = mp.nstr(v, 30)
        two = '{:.2f}'.format(float(mp.nstr(v, 20)))
        ok = two == printed
        bad += not ok
        print('%-5s %-13s %-52s %s (printed %s)' % ('ok' if ok else 'FAIL', src, what, mp.nstr(v, 12), printed))
    for src, meth, j, (dep, left), pdep, pleft in deprc_examples():
        ok = money(dep) == pdep and (pleft is None or money(left) == pleft)
        bad += not ok
        print('%-5s %-13s %-4s year %d: %s, RDV %s (printed %s%s)' % ('ok' if ok else 'FAIL', src, meth, j, money(dep), money(left), pdep,
                                                                       ', RDV ' + pleft if pleft else ''))
    # the closed form, rounded, would give 1,672.73 for the camera's year 3, where the manual prints 1,672.72
    closed = half_up(F(1150000 * 8, 55))
    print('%-5s the camera\'s year 3 by the closed form rounded: %s; the drop in rounded RDV: 1,672.72' % ('ok' if closed == 167273 else 'FAIL', money(F(closed, 100))))
    bad += closed != 167273
    print('%d checks, %d failed' % (len(icnv_examples()) + len(deprc_examples()) + 1, bad))
