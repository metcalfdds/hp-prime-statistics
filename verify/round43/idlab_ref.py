# -*- coding: utf-8 -*-
"""idlab_ref.py -- round 43: IDLab beta ver01's arithmetic in mpmath (40 digits), from the formulas of Steadman, Adams
and Konigsberg (2006) and the numbers that verify/round43/source_numbers.json holds.  The verify script compares the
program's numbers in the harness with these.
"""
import json
import os
import sys
import mpmath as mp
from decimal import Decimal, ROUND_HALF_UP

mp.mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = json.load(open(os.path.join(HERE, 'source_numbers.json'), encoding='utf-8'))
FRAC = SRC['steadman_2006']['fracture']['samples']


def lr_sex():
    m = mp.mpf(427) / 432
    f = mp.mpf(7) / 361
    return m / ((m + f) / 2)


def lr_age():
    return mp.mpf('0.0381') / mp.mpf('0.0237')


def npdf(x, mu, var):
    x, mu, var = mp.mpf(x), mp.mpf(mu), mp.mpf(var)
    return mp.exp(-(x - mu) ** 2 / (2 * var)) / mp.sqrt(2 * mp.pi * var)


def stat_d(fem):
    """{the density if him, the density if someone else} of a femur fem mm long."""
    b = mp.mpf(2092) / 7270
    m1 = 466 + b * (1829 - 1725)
    v1 = 798 - mp.mpf(2092) ** 2 / 7270
    a = npdf(fem, m1, v1)
    mm = 466 + b * (1743 - 1725)
    vm = mp.mpf(5225) / 7270 * 798
    mf = 466 + b * (1612 - 1725)
    vf = mp.mpf(4303) / 7270 * 798
    return a, (npdf(fem, mm, vm) + npdf(fem, mf, vf)) / 2


def lr_stat(fem=476):
    a, b = stat_d(fem)
    return a / b


def lr_teeth(x=0):
    return mp.mpf(29152 + 1) / (x + 1)


def lr_frac(k=1):
    s = FRAC[k - 1]
    return mp.mpf(s[2]) / s[3]


def case(fem=476, x=0, fr=1):
    return [lr_sex(), lr_age(), lr_stat(fem), lr_teeth(x), lr_frac(fr)]


def prod(lrs, use=None):
    p = mp.mpf(1)
    for i, v in enumerate(lrs):
        if use is None or use[i]:
            p *= v
    return p


def post(lr, n):
    if n <= 1:
        return mp.mpf(1)
    return lr / (lr + n - 1)


# ------------------------------------------------------------------ the program's ways of writing a number
# idF, idS, idDec, idE and idNum are MetaLab beta ver01's mqF, mqS, mqDec, mqE and mqNum with the prefix changed, so their
# replicas are round 42's (verify/round42/meta_ref.py: F, dec, e_form, num, fixed).
sys.path.insert(0, os.path.join(HERE, '..', 'round42'))
from meta_ref import F, dec, e_form, num, fixed, MINUS  # noqa: E402


def big(x):
    """idBig: an LR or odds as text"""
    x = mp.mpf(x)
    if mp.mpf('1e6') <= x < mp.mpf('999.5e6'):
        m = x / mp.mpf('1e6')
        return F(m, dec(m)) + ' million'
    if mp.mpf('999.5e6') <= x < mp.mpf('999.5e9'):
        m = x / mp.mpf('1e9')
        return F(m, dec(m)) + ' billion'
    if x >= mp.mpf('999.5e9'):
        return e_form(x, 2)
    return num(x)


def words(x):
    """idWords: the words of Evett and Weir (1998), as Steadman et al. (2006) quote them"""
    x = mp.mpf(x)
    if x < 1: return 'favors someone else'
    if x == 1: return 'inconclusive'
    if x < 10: return 'limited support'
    if x <= 100: return 'moderate support'
    if x <= 1000: return 'strong support'
    return 'very strong support'


def pct(p):
    """idPct: a chance as a percent with one decimal"""
    p = mp.mpf(p)
    if p >= mp.mpf('0.9995'): return 'over 99.9%'
    if p < mp.mpf('0.0005'): return 'under 0.1%'
    # 100 p in decimal, as the calculator works it out: 0.0015 gives 0.15 and then 0.2 (a half away from zero), where the
    # binary 0.0015 would give 0.1499... and 0.1
    q = (Decimal(mp.nstr(p, 30)) * 100).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    return format(q, 'f') + '%'


def ten(j):
    """idTen: a power of ten as a label of a scale"""
    if 0 <= j <= 4: return F(mp.mpf(10) ** j, 0)
    if -3 <= j < 0: return fixed(mp.mpf(10) ** j, -j)
    return '1E' + str(j).replace('-', MINUS)


if __name__ == '__main__':
    c = case()
    print('LRs', [mp.nstr(v, 10) for v in c])
    p = prod(c)
    print('product', mp.nstr(p, 12), 'log10', mp.nstr(mp.log10(p), 8))
    for n in (2, 40479, 105847):
        print('N', n, 'P', mp.nstr(post(p, n), 10), 'odds', mp.nstr(p / (n - 1), 8))
    best = max(range(380, 561), key=lambda f: lr_stat(f))
    print('stature LR largest at', best, mp.nstr(lr_stat(best), 6))
    ones = [f for f in range(380, 560) if (lr_stat(f) - 1) * (lr_stat(f + 1) - 1) <= 0]
    print('stature LR crosses 1 between', ones, [mp.nstr(lr_stat(f), 5) for f in ones])
    for f in (380, 420, 460, 476, 500, 520, 540, 560):
        print(f, mp.nstr(lr_stat(f), 6), [mp.nstr(v, 6) for v in stat_d(f)])
