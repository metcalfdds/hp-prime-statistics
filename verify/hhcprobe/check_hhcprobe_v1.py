#!/usr/bin/env python3
"""check_hhcprobe_v1.py -- checks what HHCProbe beta 1 brought back, and facts 19 to 22 of tools/prime_facts_v1.py.
Roger Metcalf & Claude, 22 Dec 2026.

Part 1 sets the Virtual Calculator's answers (2.4.2, revision 15751, 22 Dec 2026, copied from Home) beside values worked
out in 40 digits with mpmath: the binomial by its own formula and by adding its terms, Student's t by the incomplete beta
function.  Part 2 runs small programs in the PC harness with prime_facts_v1 applied, and checks that it does what facts 19
to 22 say.  Needs mpmath and SciPy, and hp-prime-kit for part 2 (HPKIT).

    python3 verify/hhcprobe/check_hhcprobe_v1.py
"""
import os
import sys
from mpmath import mp, mpf, loggamma, log, exp, betainc

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(HERE, '..', '..', 'tools')
mp.dps = 40
n_ok = n_bad = 0


def check(name, good, detail=''):
    global n_ok, n_bad
    n_ok, n_bad = n_ok + bool(good), n_bad + (not good)
    print(('PASS  ' if good else 'FAIL  ') + name + ('   ' + detail if detail else ''))


def pmf(n, p, k):
    p = mpf(p)
    return exp(loggamma(n + 1) - loggamma(k + 1) - loggamma(n - k + 1) + k * log(p) + (n - k) * log(1 - p))


def cdf(n, p, k):
    """the terms from k downwards, each from the one before by its exact ratio, until they no longer count"""
    p = mpf(p); t = pmf(n, p, k); s = mpf(0); j = k
    while j >= 0:
        s += t
        if t < s * mpf(10) ** -30:
            break
        t = t * j / (n - j + 1) * (1 - p) / p; j -= 1
    return s


def tcdf(df, t):
    t = mpf(t); half = betainc(mpf(df) / 2, mpf(1) / 2, 0, df / (df + t * t), regularized=True) / 2
    return half if t < 0 else 1 - half


print('1. The calculator beside 40 digits (relative error)')
PMF = [(1000, '0.5', 500, '2.52250181784e-2', 1e-10), (1600, '0.5', 800, '1.99439975259e-2', 1e-9),
       (1700, '0.5', 850, '1.93486974591e-2', 1e-9), (1900, '0.37', 712, '1.72556587626e-2', 1e-9),
       (100000, '0.5', 50000, '2.52312618071e-3', 1e-7), (9999998, '0.001', 10000, '3.99138368415e-3', 1e-6),
       (9999998, '0.5', 5000000, '2.52313327423e-4', 1e-6)]
for n, p, k, v, tol in PMF:
    e = mpf(v) / pmf(n, p, k) - 1
    check('BINOMIAL(%d, %s, %d) = %s' % (n, p, k, v), abs(e) < tol, 'exact %s, error %s' % (mp.nstr(pmf(n, p, k), 12), mp.nstr(e, 2)))
# n at 200,000 or less, or p = 0.001: right to 5 digits or more.  The others: how wrong they are is the finding
CDF = [(1900, '0.37', 712, '0.674739311436'), (10000, '0.3', 2900, '1.47481038987e-2'), (10000, '0.3', 2800, '5.91549011670e-6'),
       (100000, '0.5', 50000, '0.50126156948'), (100000, '0.3', 29700, '1.93077305429e-2'), (200000, '0.5', 100000, '0.500892048023'),
       (500000, '0.5', 250000, '0.500564106265'), (1000000, '0.5', 500000, '0.500388553668'),
       (1000000, '0.5', 499000, '2.28041461698e-2'), (1000000, '0.3', 300000, '0.500492651855'),
       (2000000, '0.5', 1000000, '0.499981609382'), (3000000, '0.5', 1500000, '0.498897896871'),
       (5000000, '0.5', 2500000, '0.494222839012'), (5000000, '0.3', 1500000, '0.498464707411'),
       (9999999, '0.5', 5000000, '0.473181293467'), (9999999, '0.1', 1000000, '0.499841884725'),
       (9999999, '0.001', 10000, '0.502664285983'), (9999999, '0.001', 9500, '2.34887083011e-7')]
for n, p, k, v in CDF:
    x = cdf(n, p, k); e = mpf(v) / x - 1; txt = 'exact %s, error %s' % (mp.nstr(x, 12), mp.nstr(e, 2))
    if n <= 200000:
        check('BINOMIAL_CDF(%d, %s, %d) = %s' % (n, p, k, v), abs(e) < 1e-7, txt)
    elif p == '0.001':
        check('BINOMIAL_CDF(%d, %s, %d) = %s (p close to 0)' % (n, p, k, v), abs(e) < 2e-6, txt)
    else:
        print('      BINOMIAL_CDF(%d, %s, %d) = %s   %s' % (n, p, k, v, txt))
check('BINOMIAL_CDF(5000000, 0.5, 2500000) is wrong by more than 1 percent', abs(mpf('0.494222839012') / cdf(5000000, '0.5', 2500000) - 1) > 0.01)
for df, t, v in [(5, -50, '3.0238788133e-8'), (5, -1000, '9.490065566e-15'), (5, 1000, '1'), (5, -1000000, '9.49016724545e-30'),
                 (1, -1000000, '3.18309886184e-7')]:
    x = tcdf(df, t)
    check('STUDENT_CDF(%d, %d) = %s' % (df, t, v), abs(mpf(v) / x - 1) < 1e-11, 'exact %s' % mp.nstr(x, 12))
for df, t in [(200, -1000000), (5, '-1e100'), (1000000, -1000)]:
    check('STUDENT_CDF(%s, %s) = 0' % (df, t), tcdf(df, t) < mpf(10) ** -499, 'exact %s, below 1E-499' % mp.nstr(tcdf(df, t), 3))
c = loggamma(1701) - 2 * loggamma(851)
check('COMB(1700, 850) is past 9.99999999999E499', c / log(10) > 500, 'it is 10^%s' % mp.nstr(c / log(10), 7))
c = loggamma(1601) - 2 * loggamma(801)
check('COMB(1600, 800), the largest with n = 1,600, is not', c / log(10) < 499.9, 'it is 10^%s' % mp.nstr(c / log(10), 7))

print('2. The harness with prime_facts_v1 applied')
sys.path.insert(0, TOOLS)
import prime_facts_v1                                                       # noqa: E402
R = prime_facts_v1.apply()


def ask(expr, before=''):
    h = R.Harness(); h.load_text('EXPORT Ask()\nBEGIN\n  %s\n  RETURN %s;\nEND;\n' % (before, expr))
    try:
        return h.execute('Ask()')
    except R.Unsupported as e:
        return 'not covered: ' + str(e)


no = lambda v, n: isinstance(v, str) and v.startswith('not covered') and ('fact %d)' % n) in v
check('fact 19: n = 200,000 is answered', abs(ask('BINOMIAL_CDF(200000,0.5,100000)') - 0.500892060943) < 1e-11)
check('fact 19: n = 200,001 and p = 0.5 is refused', no(ask('BINOMIAL_CDF(200001,0.5,100000)'), 19))
check('fact 19: the form with four arguments is refused too', no(ask('BINOMIAL_CDF(5000000,0.5,2400000,2500000)'), 19))
check('fact 19: n = 1,105,839 and p = 0.999 (StatDist) is answered', isinstance(ask('BINOMIAL_CDF(1105839,0.999,1104839)'), float))
check('fact 20: COMB(1700, 850) is refused', no(ask('COMB(1700,850)'), 20))
check('fact 20: COMB(1000, 500) and COMB(5, 2) are answered', ask('COMB(1000,500)') > 2.7e299 and ask('COMB(5,2)') == 10)
a, b, c, d = (ask('RANDOM', 'RANDSEED(%s);' % s) for s in ('0.3', '0.7', '1', '2'))
check('fact 21: seeds 0.3 and 0.7 give one number, 1 and 2 give others', a == b and len({a, c, d}) == 3)
check('fact 22: TYPE(1/3, 1) is refused, TYPE({1}) is 6', no(ask('TYPE(1/3,1)'), 22) and ask('TYPE({1})') == 6)
check('fact 22: INSTRING with a third argument is refused', str(ask('INSTRING("abcabc","b",3)')).startswith('not covered'))
print('%d checks, %d failures' % (n_ok + n_bad, n_bad))
sys.exit(1 if n_bad else 0)
