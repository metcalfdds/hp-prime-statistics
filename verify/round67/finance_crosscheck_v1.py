"""finance_crosscheck_v1.py -- round 67 (7 Dec 2026): FinanceLab beta ver08's money routines beside standard results of a
finite mathematics course, each worked out here in mpmath at 50 digits.

Roger asked for a look through Larry Schroeder's HP Prime Guide: Finite Mathematics (2022) for what we could use.  Its
finance chapter works the standard formulas (a loan's present value and payment, an annuity due, a sinking fund, a
retirement account, compound interest, effective rates).  This script takes the same kinds of problem, with values
recomputed here and not taken on the book's word (two of its printed answers are wrong: a $30,000 loan at 5% for five
years is paid by $566.14 a month, not $500), and asks FinanceLab's own routines through the PC harness: fyExSet and
fySolve for the five registers (n, i, PV, PMT, FV), and fyIcEff for the effective rate.  The harness counts in 16
digits; FinanceLab's 12-digit behaviour was checked in rounds 56 to 65.

    python3 verify/round67/finance_crosscheck_v1.py
"""
import os, sys, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
from ppl_run_v3e import Harness  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
import mpmath as mp  # noqa: E402
mp.mp.dps = 50
PROG = os.path.join('candidates', 'FinanceLab_beta_ver08.txt')
FAIL = []


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]


def tvm(vals, beg, py, lit):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1)
    h.execute('fyInit()')
    h.execute('fyExSet({%s}, %d, %d, 0, %d)' % (', '.join(repr(float(v)) for v in vals), beg, py, lit))
    n0 = len(h.msgboxes)
    h.execute('fySolve()')
    return G(h, 'fyR')[lit - 1], [m.text for m in h.msgboxes[n0:]]


def ann(i, n):            # (1 - (1 + i)^-n) / i, i a fraction a period
    return (1 - (1 + i) ** -n) / i


def acc(i, n):            # ((1 + i)^n - 1) / i
    return ((1 + i) ** n - 1) / i


def row(what, got, exact, cents=True, msgs=()):
    tol = mp.mpf('0.005') if cents else mp.mpf('5e-7')
    ok = got is not None and abs(mp.mpf(repr(float(got))) - exact) <= tol and not msgs
    if not ok: FAIL.append(what)
    print('%-4s %-78s FinanceLab %-18s exact %s' % ('PASS' if ok else 'FAIL', what, repr(got), mp.nstr(exact, 12)))


m5 = mp.mpf(5) / 1200; q5 = mp.mpf('0.0125'); m625 = mp.mpf('6.25') / 1200
g, ms = tvm([60, 5 / 12, 0, -400, 0], 0, 12, 3)
row('a loan paid by $400 a month for 60 months at 5%: PV', g, 400 * ann(m5, 60), msgs=ms)
g, ms = tvm([60, 5 / 12, 30000, 0, 0], 0, 12, 4)
row('a $30,000 loan at 5% for 60 months: PMT (not the $500 that the guide prints)', g, -30000 / ann(m5, 60), msgs=ms)
g, ms = tvm([8, 1.25, 0, 0, 3400], 1, 4, 4)
row('$3,400 in 2 years at 5% compounded quarterly, paid at the start of each quarter: PMT', g, -3400 / ((1 + q5) * acc(q5, 8)), msgs=ms)
g, ms = tvm([8, 1.25, 0, 0, 3400], 0, 4, 4)
row('the same sum paid at the end of each quarter (a sinking fund): PMT', g, -3400 / acc(q5, 8), msgs=ms)
g, ms = tvm([444, 6.25 / 12, 0, -500, 0], 0, 12, 5)
row('$500 a month for 37 years at 6.25%: FV', g, 500 * acc(m625, 444), msgs=ms)
g, ms = tvm([120, 6.25 / 12, 0, -500, 0], 0, 12, 5)
row('$500 a month for 10 years at 6.25%: FV', g, 500 * acc(m625, 120), msgs=ms)
g, ms = tvm([36, 5 / 12, -1000, 0, 0], 0, 12, 5)
row('$1,000 for 3 years at 5% compounded monthly: FV', g, 1000 * (1 + m5) ** 36, msgs=ms)
g, ms = tvm([36, 5 / 12, 0, 0, 3000], 0, 12, 3)
row('the present value of $3,000 three years away at 5% compounded monthly: PV', g, -3000 / (1 + m5) ** 36, msgs=ms)
g, ms = tvm([20, 2, -1000, 0, 0], 0, 2, 5)
row('$1,000 for 10 years at 4% compounded twice a year: FV', g, 1000 * mp.mpf('1.02') ** 20, msgs=ms)
g, ms = tvm([3650, 4 / 365, -1000, 0, 0], 0, 365, 5)
row('$1,000 for 10 years at 4% compounded daily: FV', g, 1000 * (1 + mp.mpf('0.04') / 365) ** 3650, msgs=ms)
h = Harness(PROG, idle_key=4, home_minus=True, seed=1); h.execute('fyInit()')
for P, name in ((2, 'twice a year'), (4, 'quarterly'), (12, 'monthly'), (365, 'daily')):
    row('the effective rate of 4%% compounded %s (fyIcEff, in per cent)' % name, h.execute('fyIcEff(4, %d, 0)' % P),
        100 * ((1 + mp.mpf('0.04') / P) ** P - 1), cents=False)
row('the effective rate of 4% compounded continuously (fyIcEff, in per cent)', h.execute('fyIcEff(4, 1, 1)'),
    100 * mp.expm1(mp.mpf('0.04')), cents=False)
print('\n%d failed' % len(FAIL))
