# -*- coding: utf-8 -*-
"""finprobe_compare.py -- the answers of the Prime's own Finance functions and of LNP1 and EXPM1, as the Virtual
Calculator gave them to diagnostics/FinProbe_beta1.txt and FinProbe_beta2.txt (6 Dec 2026, round 56), beside the exact
answers worked out here with mpmath at 30 digits.

The answers were read by eye from the captures vc_financelab/probe/p01_x3.png, p02_x3.png (beta1) and q01_x3.png,
q02_x3.png (beta2), each the screen enlarged three times; they are typed below as the screen showed them.

What it shows: LNP1 and EXPM1 agree with the exact values to their 12 digits; the User Guide's names (CalcPMT and so on)
are refused on this firmware and the Tvm names answer; and the seventh argument of TvmPMT, TvmFV and TvmIPYR, which the
User Guide calls BEG (0 = payments at the end, its default), gave the Begin answer for 0 and the End answer for 1, while
with it left out the answer was End.

    python3 verify/round56/finprobe_compare.py
"""
from mpmath import mp, mpf, log1p, expm1, findroot

mp.dps = 30
N12 = lambda x: mp.nstr(x, 12)


def pmt(n, i, pv, fv, beg):
    """the payment, i in per cent a period; beg 1 = Begin, 0 = End"""
    i = mpf(i) / 100
    v = (1 + i) ** -n
    return -(pv + fv * v) / ((1 - v) / i * (1 + i * beg))


def fv_(n, i, pv, p, beg):
    i = mpf(i) / 100
    return -(pv * (1 + i) ** n + p * (1 + i * beg) * ((1 + i) ** n - 1) / i)


def pv_(n, i, p, fv, beg):
    i = mpf(i) / 100
    v = (1 + i) ** -n
    return -(p * (1 + i * beg) * (1 - v) / i + fv * v)


def rate(n, pv, p, fv, beg, guess):
    """the rate a period, in per cent, nearest the guess"""
    f = lambda i: pv + p * (1 + i * beg) * (1 - (1 + i) ** -n) / i + fv * (1 + i) ** -n
    # halving from a bracket around the guess where the sign changes (a root finder by tolerance on f fails when the
    # amounts are large)
    lo, hi = guess / 2, guess * 1.5
    if f(lo) * f(hi) > 0:
        return 100 * findroot(f, guess)
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 100 * (lo + hi) / 2


def nper(i, pv, p, fv, beg):
    i = mpf(i) / 100
    a = p * (1 + i * beg) / i
    return log1p(0) + mp.log((a - fv) / (a + pv)) / mp.log(1 + i)


# (label, the call, what the screen showed, the exact End answer, the exact Begin answer); None where there is none
ROWS = [
    ('LNP1(0.5)', 'LNP1(0.5)', '0.405465108108', log1p(mpf('0.5')), None),
    ('EXPM1(0.5)', 'EXPM1(0.5)', '0.6487212707', expm1(mpf('0.5')), None),
    ('LNP1(1E-10)', 'LNP1(1E-10)', '9.9999999995E-11', log1p(mpf('1e-10')), None),
    ('EXPM1(1E-10)', 'EXPM1(1E-10)', '1.00000000005E-10', expm1(mpf('1e-10')), None),
    ('LNP1(-0.999)', 'LNP1(-0.999)', '-6.90775527898', log1p(mpf('-0.999')), None),
    ('EXPM1(-30)', 'EXPM1(-30)', '-1', expm1(mpf(-30)), None),
    ('beta1: CalcPMT mortgage', 'CalcPMT(360,5.25,-250000,0)', 'error', None, None),
    ('beta1: TvmPMT mortgage', 'TvmPMT(360,5.25,-250000,0)', '1380.50925535',
     pmt(360, mpf('5.25') / 12, -250000, 0, 0), pmt(360, mpf('5.25') / 12, -250000, 0, 1)),
    ('beta2: PMT 1/yr, 7th 0', 'TvmPMT(360,0.4375,-250000,0,1,1,0)', '1374.49583607',
     pmt(360, mpf('0.4375'), -250000, 0, 0), pmt(360, mpf('0.4375'), -250000, 0, 1)),
    ('beta2: PMT 1/yr, 7th 1', 'TvmPMT(360,0.4375,-250000,0,1,1,1)', '1380.50925535',
     pmt(360, mpf('0.4375'), -250000, 0, 0), pmt(360, mpf('0.4375'), -250000, 0, 1)),
    ('beta2: PMT 12/yr, 7th 1', 'TvmPMT(360,5.25,-250000,0,12,12,1)', '1380.50925535',
     pmt(360, mpf('5.25') / 12, -250000, 0, 0), pmt(360, mpf('5.25') / 12, -250000, 0, 1)),
    ('beta2: NbPmt ex. 2', 'TvmNbPmt(10.5,35000,-325,0)', '327.439265283',
     nper(mpf('10.5') / 12, 35000, -325, 0, 0), None),
    ('beta2: IPYR ex. 3', 'TvmIPYR(32,-6000,0,10000,4,4,0)', '6.43655796891',
     4 * rate(32, -6000, 0, 10000, 0, mpf('0.016')), None),
    ('beta2: FV ex. 4, 7th 1', 'TvmFV(24,6.25,0,-50,12,12,1)', '1274.69688045',
     fv_(24, mpf('6.25') / 12, 0, -50, 0), fv_(24, mpf('6.25') / 12, 0, -50, 1)),
    ('beta2: PMT n = 36.5333', 'TvmPMT(36+16/30,5,4500,0)', '-133.043881457',
     pmt(36 + mpf(16) / 30, mpf(5) / 12, 4500, 0, 0), None),
    ('beta2: IPYR 1 period, 7th 0', 'TvmIPYR(1,-1000,1100,0,1,1,0)', 'error',
     rate(1, -1000, 1100, 0, 0, mpf('0.05')), None),
    ('beta2: IPYR ex. 6, defaults', 'TvmIPYR(2,-1000,2300,-3620)', 'error', None, None),
    ('beta2: IPYR ex. 6, 7th 0', 'TvmIPYR(2,-1000,2300,-3620,1,1,0)', '0.407722227268',
     rate(2, -1000, 2300, -3620, 0, mpf('0.12')), rate(2, -1000, 2300, -3620, 1, mpf('0.004'))),
    ('beta2: IPYR ex. 6, PPYR 1', 'TvmIPYR(2,-1000,2300,-3620,1)', 'error', None, None),
    ('beta2: IPYR 2 periods, 7th 0', 'TvmIPYR(2,-1000,100,1000,1,1,0)', '11.1111111111',
     rate(2, -1000, 100, 1000, 0, mpf('0.1')), rate(2, -1000, 100, 1000, 1, mpf('0.1'))),
    ('beta2: PV guide', 'TvmPV(60,5.5,-300,0)', '15705.8506337', pv_(60, mpf('5.5') / 12, -300, 0, 0), None),
    ('beta2: FV guide', 'TvmFV(360,6.5,150000,-948.10)', '-2.25133728',
     fv_(360, mpf('6.5') / 12, 150000, mpf('-948.10'), 0), None),
    ('beta2: IPYR guide', 'TvmIPYR(360,150000,-948.10,-2.25)', '6.49999998775',
     12 * rate(360, 150000, mpf('-948.10'), mpf('-2.25'), 0, mpf('0.005')), None),
    ('beta2: NbPmt guide', 'TvmNbPmt(6.5,150000,-948.10,-2.25)', '360.000001414',
     nper(mpf('6.5') / 12, 150000, mpf('-948.10'), mpf('-2.25'), 0), None),
    ('beta2: PMT mortgage again', 'TvmPMT(360,5.25,-250000,0)', '1380.50925535',
     pmt(360, mpf('5.25') / 12, -250000, 0, 0), None),
]


def agree(shown, exact):
    """the shown text agrees with an exact value when it is that value rounded to the digits shown, or within
    one unit of its last digit (the Prime keeps 12 digits and rounds each step)"""
    if exact is None or shown == 'error':
        return False
    s = shown.replace('E', 'e')
    mant = s.split('e')[0].lstrip('-')
    digits = len(mant.replace('.', '').lstrip('0')) or 1
    unit = abs(mpf(s)) * mpf(10) ** (1 - digits) if mpf(s) != 0 else mpf(10) ** -12
    return abs(mpf(s) - exact) <= unit


print('%-30s %-38s %-18s %-16s %s' % ('', 'the call', 'the screen', 'End, exact', 'Begin, exact'))
nfail = 0
for lab, call, shown, e_end, e_beg in ROWS:
    verdict = ''
    if shown == 'error':
        verdict = 'refused' + ('' if e_end is None else ' (End has the answer %s; Begin has none: -1,000 + 1,100 at the start, nothing after)' % N12(e_end))
    elif agree(shown, e_end):
        verdict = 'agrees with End' if e_beg is not None else 'agrees'
    elif agree(shown, e_beg):
        verdict = 'agrees with BEGIN'
    else:
        verdict = 'AGREES WITH NEITHER'
        nfail += 1
    print('%-30s %-38s %-18s %-16s %-16s %s' % (lab, call, shown, '' if e_end is None else N12(e_end),
                                                 '' if e_beg is None else N12(e_beg), verdict))
print()
print('two rates balance example 6 at End: %s %% and %s %% a period' % (
    N12(rate(2, -1000, 2300, -3620, 0, mpf('0.12'))), N12(rate(2, -1000, 2300, -3620, 0, mpf('0.18')))))
print('%d answers agree with neither the End nor the Begin answer' % nfail)
