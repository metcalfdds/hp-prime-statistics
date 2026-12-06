#!/usr/bin/env python3
"""cflo_amrt_reference_v1.py -- cash flows (net present value, internal rates of return, the net uniform series and the
net future value) and amortization with the calculators' rounding, worked out in Python at 50 digits (mpmath), from the
equations of the HP-19B II owner's manual (Appendix B, page 299) and the HP 12c platinum user's guide (Appendix E,
page 251); and checked against every number that the 19B II manual's cash-flow examples (pages 119 to 125) and its
amortization example (pages 87 and 88) print, and the 12c guide's amortization examples (pages 69 to 71).  Amounts are
rounded to the cent a half away from zero, as the Prime's ROUND does (tools/prime_facts_v1.py, fact 8).

    python3 cflo_amrt_reference_v1.py
"""
import mpmath as mp
mp.mp.dps = 50


def npv(ipct, flows):
    """flows: [(amount, times), ...], the first being the initial flow (times 1, at time 0)."""
    i = mp.mpf(ipct) / 100
    v = 1 / (1 + i)
    tot = mp.mpf(flows[0][0]); t = 0
    for a, n in flows[1:]:
        uspv = n if i == 0 else (1 - v ** n) / i
        tot += mp.mpf(a) * uspv * v ** t
        t += n
    return tot


def periods(flows): return sum(n for a, n in flows[1:])


def nus(ipct, flows):
    i = mp.mpf(ipct) / 100; N = periods(flows)
    uspv = N if i == 0 else (1 - (1 + i) ** -N) / i
    return npv(ipct, flows) / uspv


def nfv(ipct, flows): return npv(ipct, flows) * (1 + mp.mpf(ipct) / 100) ** periods(flows)


def total(flows): return sum(mp.mpf(a) * n for a, n in flows)


def irrs(flows, lo=-10, hi=100, steps=4000):
    """Every rate (% a period) from lo to hi at which the NPV is 0, found by a fine grid and bisection."""
    out = []
    xs = [lo + (hi - lo) * k / mp.mpf(steps) for k in range(steps + 1)]
    fs = [npv(x, flows) for x in xs]
    for k in range(steps):
        if fs[k] == 0: out.append(xs[k])
        elif fs[k] * fs[k + 1] < 0:
            a, b, fa = xs[k], xs[k + 1], fs[k]
            for _ in range(120):
                m = (a + b) / 2; fm = npv(m, flows)
                if (fm < 0) == (fa < 0): a, fa = m, fm
                else: b = m
            out.append((a + b) / 2)
    return out


def rnd(x, d=2):
    """to d decimals, a half away from zero, as the Prime's ROUND (tools/prime_facts_v1.py, fact 8) and the 12C's display"""
    return mp.floor(abs(x) * 10 ** d + mp.mpf('0.5')) / 10 ** d * (1 if x >= 0 else -1)


def amort(pv, ipct, pmt, first, last, begin=False):
    """Payments first..last of a loan (1-based), with the 12C's rule (Appendix E, page 251): each period's interest is
    |balance x i| rounded to the cent, with the sign of PMT, which for every ordinary loan is -(balance x i) to the cent;
    that form also credits the interest at a rate below 0 (Codex's review of pull request #84).  PV and PMT are taken
    rounded to the cent (the 19B II manual, page 87).  Returns the interest and the principal of those payments, and the
    balance after them."""
    i = mp.mpf(ipct) / 100; bal = rnd(mp.mpf(pv)); pmt = rnd(mp.mpf(pmt))
    ti = tp = mp.mpf(0)
    for j in range(1, last + 1):
        # the interest with the sign the five registers' equation gives it, -(balance x i) to the cent: the guide's
        # |balance x i| with the sign of PMT for every ordinary loan, and a credit at a rate below 0
        it = mp.mpf(0) if (begin and j == 1) else -rnd(bal * i)
        pr = pmt - it
        bal = bal + pr
        if j >= first: ti += it; tp += pr
    return ti, tp, bal


CF1 = [(-80000, 1), (5000, 1), (4500, 1), (5500, 1), (4000, 1), (115000, 1)]
CF1b = [(-80000, 1), (5000, 1), (4500, 1), (5500, 1), (1000, 1), (115000, 1)]
CF2 = [(-50000, 1), (5000, 3), (10000, 4), (0, 1), (15000, 3)]
CF3 = [(-20000, 1), (500, 4), (1000, 4), (2000, 4), (3000, 4)]
CHECKS = [
    ('19B II p. 120: TOTAL', lambda: total(CF1), '54,000.00'),
    ('19B II p. 120: IRR%', lambda: irrs(CF1)[0], '11.93'),
    ('19B II p. 120: NPV at 10.5%', lambda: npv(10.5, CF1), '4,774.63'),
    ('19B II p. 120: NUS at 10.5%', lambda: nus(10.5, CF1), '1,275.66'),
    ('19B II p. 120: NFV at 10.5%', lambda: nfv(10.5, CF1), '7,865.95'),
    ('19B II p. 121: NPV, flow 4 made 1,000', lambda: npv(10.5, CF1b), '2,762.43'),
    ('19B II p. 123: IRR%, grouped flows', lambda: irrs(CF2)[0], '11.30'),
    ('19B II p. 123: NPV at 9%, grouped flows', lambda: npv(9, CF2), '6,728.63'),
    ('19B II p. 125: IRR%, quarterly returns', lambda: irrs(CF3)[0], '2.43'),
    ('19B II p. 125: nominal yearly rate (IRR x 4)', lambda: irrs(CF3)[0] * 4, '9.72'),
    ('19B II p. 87: interest, payments 1-12', lambda: amort(65000, mp.mpf('12.5') / 12, -693.72, 1, 12)[0], '-8,113.16'),
    ('19B II p. 87: principal, payments 1-12', lambda: amort(65000, mp.mpf('12.5') / 12, -693.72, 1, 12)[1], '-211.48'),
    ('19B II p. 87: balance after 12', lambda: amort(65000, mp.mpf('12.5') / 12, -693.72, 1, 12)[2], '64,788.52'),
    ('19B II p. 88: interest, payments 13-24', lambda: amort(65000, mp.mpf('12.5') / 12, -693.72, 13, 24)[0], '-8,085.15'),
    ('19B II p. 88: principal, payments 13-24', lambda: amort(65000, mp.mpf('12.5') / 12, -693.72, 13, 24)[1], '-239.49'),
    ('19B II p. 88: balance after 24', lambda: amort(65000, mp.mpf('12.5') / 12, -693.72, 13, 24)[2], '64,549.03'),
    ('19B II p. 88: interest, payments 25-42', lambda: amort(65000, mp.mpf('12.5') / 12, -693.72, 25, 42)[0], '-12,066.98'),
    ('19B II p. 88: balance after 42', lambda: amort(65000, mp.mpf('12.5') / 12, -693.72, 25, 42)[2], '64,129.05'),
    ('12C guide p. 70: interest, payments 1-12', lambda: amort(250000, mp.mpf('5.25') / 12, -1498.12, 1, 12)[0], '-13,006.53'),
    ('12C guide p. 70: principal, payments 1-12', lambda: amort(250000, mp.mpf('5.25') / 12, -1498.12, 1, 12)[1], '-4,970.91'),
    ('12C guide p. 70: balance after 12', lambda: amort(250000, mp.mpf('5.25') / 12, -1498.12, 1, 12)[2], '245,029.09'),
    ('12C guide p. 70: interest, payments 13-24', lambda: amort(250000, mp.mpf('5.25') / 12, -1498.12, 13, 24)[0], '-12,739.18'),
    ('12C guide p. 70: balance after 24', lambda: amort(250000, mp.mpf('5.25') / 12, -1498.12, 13, 24)[2], '239,790.83'),
    ('12C guide p. 70: principal, payments 13-24', lambda: amort(250000, mp.mpf('5.25') / 12, -1498.12, 13, 24)[1], '-5,238.26'),
    ('12C guide p. 71: interest, payment 1', lambda: amort(250000, mp.mpf('5.25') / 12, -1498.12, 1, 1)[0], '-1,093.75'),
    ('12C guide p. 71: principal, payment 1', lambda: amort(250000, mp.mpf('5.25') / 12, -1498.12, 1, 1)[1], '-404.37'),
    ('12C guide p. 71: interest, payment 2', lambda: amort(250000, mp.mpf('5.25') / 12, -1498.12, 2, 2)[0], '-1,091.98'),
    ('12C guide p. 71: principal, payment 2', lambda: amort(250000, mp.mpf('5.25') / 12, -1498.12, 2, 2)[1], '-406.14'),
]


def money(x): return '{:,.2f}'.format(float(rnd(x)))


def run():
    bad = 0
    for name, f, want in CHECKS:
        got = money(f())
        ok = got == want; bad += not ok
        print('%s  %-46s %s (printed %s)' % ('ok  ' if ok else 'FAIL', name, got, want))
    # one IRR for each of the three conventional investments, and the NPV's sign changes three times in the 19B II's
    # MIRR example (page 130): monthly, -180,000; 100,000 five times; -100,000 five times; 0 nine times; 200,000
    mirr = [(-180000, 1), (100000, 5), (-100000, 5), (0, 9), (200000, 1)]
    r = irrs(mirr, -10, 100)
    print('      the 19B II\'s MIRR example (p. 130) has %d IRRs from -10%% to 100%% a month: %s' % (len(r), [mp.nstr(x, 6) for x in r]))
    print('\n%d checks, %d failed' % (len(CHECKS), bad))
    return bad


if __name__ == '__main__':
    raise SystemExit(1 if run() else 0)
