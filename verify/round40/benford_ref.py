# -*- coding: utf-8 -*-
"""benford_ref.py -- round 40 (30 Nov 2026): the numbers of BenfordLab beta ver01 worked out again in Python, with no
code of the program's, for verify_BenfordLab_beta_ver01.py.

  digits_dec(s)      the first and second significant digits of a value written in decimal (a string or a Decimal),
                     read from its exact decimal form: 0.0523 -> (5, 2), 7 -> (7, 0)
  digits_frac(q)     the same for an exact fraction (the growth set's 100 x 1.07^k)
  shares(kind)       Benford's shares at 40 digits (mpmath): 1 the first digit (d = 1 to 9), 2 the second digit
                     (b = 0 to 9, the sum over a = 1 to 9 of log10(1 + 1/(10a + b))), 3 the first two digits (10 to 99)
  tests(counts, k)   chi-square, its df, its p-value (mpmath's regularized upper incomplete gamma function, and SciPy's
                     chi2.sf as a second reference), the MAD, Nigrini's words, z for each digit (the continuity
                     correction 1/(2N) used only when it is smaller than |AP - EP|), and how many expected counts are
                     below 5
  nelson()           the 23 amounts of State of Arizona v. Wayne James Nelson, read from FitCheck's source
  growth()           the 201 exact values 100 x (107/100)^k, k = 0 to 200
  made(n, seed)      the made-up amounts that the PC harness draws: Python's generator seeded as prime_facts_v1 seeds it
                     for RANDSEED (the calculator's own generator is HP's, so its amounts differ; the tour checks them)

Sources of the formulas: Benford (1938); Hill (1995), Statistical Science 10(4), equation for the second digit;
Nigrini (2012) as quoted by the R package benford.analysis (z.stat.bfd, MAD.conformity) and by a thesis that quotes
the rule for the continuity correction.
"""
import io, os, re, random
from decimal import Decimal
from fractions import Fraction
import mpmath
from scipy.stats import chi2

mpmath.mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
LIMITS = {1: (0.006, 0.012, 0.015), 3: (0.0012, 0.0018, 0.0022)}
WORDS = ('close conformity', 'acceptable conformity', 'marginally acceptable conformity', 'nonconformity')


def digits_dec(s):
    d = Decimal(str(s))
    assert d > 0
    m = d.scaleb(-d.adjusted())            # exact: 1 <= m < 10
    a = int(m)
    b = int((m - a) * 10)
    return a, b, m


def digits_frac(q):
    q = Fraction(q)
    assert q > 0
    e = 0
    while q >= Fraction(10) ** (e + 1): e += 1
    while q < Fraction(10) ** e: e -= 1
    m = q / Fraction(10) ** e
    a = int(m)
    b = int((m - a) * 10)
    return a, b, m


def shares(kind):
    if kind == 1:
        return [mpmath.log10(1 + mpmath.mpf(1) / d) for d in range(1, 10)]
    if kind == 3:
        return [mpmath.log10(1 + mpmath.mpf(1) / n) for n in range(10, 100)]
    return [mpmath.fsum(mpmath.log10(1 + mpmath.mpf(1) / (10 * a + b)) for a in range(1, 10)) for b in range(10)]


def bar(a, b, kind):
    """the bar (1, 2, ...) of a value with the digits a, b in the test kind"""
    return a if kind == 1 else (b + 1 if kind == 2 else 10 * a + b - 9)


def counts(pairs, kind):
    c = [0] * (9 if kind == 1 else (10 if kind == 2 else 90))
    for a, b in pairs:
        c[bar(a, b, kind) - 1] += 1
    return c


def words(kind, mad):
    if kind not in LIMITS: return ''
    for lim, w in zip(LIMITS[kind], WORDS):
        if mad < lim: return w
    return WORDS[3]


def tests(cnt, kind):
    P = shares(kind)
    N = sum(cnt)
    E = [N * p for p in P]
    chi = mpmath.fsum((o - e) ** 2 / e for o, e in zip(cnt, E))
    df = len(P) - 1
    p_mp = mpmath.gammainc(mpmath.mpf(df) / 2, chi / 2, mpmath.inf, regularized=True)
    p_sp = float(chi2.sf(float(chi), df))
    mad = mpmath.fsum(abs(mpmath.mpf(o) / N - p) for o, p in zip(cnt, P)) / len(P)
    z = []
    for o, p in zip(cnt, P):
        d = abs(mpmath.mpf(o) / N - p)
        c = mpmath.mpf(1) / (2 * N)
        if c < d: d = d - c
        z.append(d / mpmath.sqrt(p * (1 - p) / N))
    low = sum(1 for e in E if e < 5)
    return dict(N=N, P=P, E=E, chi=chi, df=df, p=p_mp, p_scipy=p_sp, mad=mad, words=words(kind, float(mad)), z=z, low=low,
                counts=list(cnt))


def nelson():
    # Nelson's data, read from the newest FitCheck in programs/ (round 44: round 41 made FitCheck beta ver03, whose list
    # is the same 23 values as beta ver02's, and this line had named beta ver02, which is no longer in programs/).
    import glob
    src = io.open(sorted(glob.glob(os.path.join(REPO, 'programs', 'FitCheck_beta_ver*.txt')))[-1], encoding='utf-8').read()
    m = re.search(r'\{(1927\.48,[^}]*)\}', src)
    return [s.strip() for s in m.group(1).split(',')]


def growth():
    return [Fraction(100) * Fraction(107, 100) ** k for k in range(201)]


def made(n, seed):
    """the harness's made-up amounts: RANDSEED(seed) seeds Python's generator with the float seed (prime_facts_v1),
    then each amount is RANDINT(1000, 9999) + RANDINT(0, 99) / 100, the two drawn in that order"""
    r = random.Random()
    r.seed(float(seed))
    out = []
    for _ in range(n):
        a = r.randint(1000, 9999)
        c = r.randint(0, 99)
        out.append(Decimal(a) + Decimal(c) / 100)
    return out


def boundary_gap(q):
    """how far the mantissa of q is, relative to itself, from the nearest boundary of the first two digits (a
    multiple of 1/10 between 1 and 10): every computation of q with a smaller relative error has the same first and
    second digits"""
    a, b, m = digits_frac(q)
    lo = Fraction(10 * a + b, 10)
    hi = lo + Fraction(1, 10)
    return min(m - lo, hi - m) / m
