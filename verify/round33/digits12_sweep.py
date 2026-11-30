# digits12_sweep.py -- round 33 (30 Nov 2026): how often a number that ProfileLab writes differs from the exact number's text when the
# calculator's 12 digits do the arithmetic, for each rule of how many digits are written out in full.  A model: Python's decimal module
# at 12 digits, each operation in ProfileLab's order (the verify script's A16 shows that the model gives the 9,405,207,084 that the
# Virtual Calculator showed for 9,405,207,088).  The exact text is worked from fractions, so that a tie stays a tie and is rounded half
# away from zero, as ROUND rounds it.
#   path 'log':  the first files that the Virtual Calculator ran: the loci's logarithms added up, then 10^ (and LOG(N) added for
#                1/(N p)); a typed X through LOG and 10^
#   path 'prod': the final file: the loci's chances multiplied, 1/(N x the product) and X / N worked directly, and each text rounded
#                from the number itself
#     python3 verify/round33/digits12_sweep.py [PROFILES]     (50,000 for digits12_sweep_output.txt, about two minutes)
import os, sys, json, random, math, time
from decimal import Decimal as D, localcontext, ROUND_HALF_UP, ROUND_FLOOR
import mpmath
mpmath.mp.dps = 40
from fractions import Fraction as F
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
REC = json.load(open(os.path.join(REPO, 'verify', 'round33', 'nist1036_codis20_counts.json')))
LOCI, GROUPS = REC['loci'], REC['groups']
TRIALS = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
rng = random.Random(33)
LADDER = [(1 + b + 2 * (b == 2)) * 10 ** (s // 3) for s in range(31) for b in [s % 3]]
RULES = [1e5, 1e6, 1e7, 1e8, 1e9, 1e10]

class C12:
    def __enter__(self):
        self.c = localcontext(); ctx = self.c.__enter__(); ctx.prec = 12; ctx.rounding = ROUND_HALF_UP; return ctx
    def __exit__(self, *a): return self.c.__exit__(*a)

def fmt_full(v, d):
    q = v.quantize(D(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return format(q, 'f')

def text_from_log12(L, T):
    """pfIn(L) with 'written out in full below T', in 12-digit arithmetic"""
    with C12():
        if L < D(str(math.log10(T))) - D('3E-11'):
            v = D(10) ** L
            k = int(L.to_integral_value(rounding=ROUND_FLOOR))
            if D(10) ** k > v: k -= 1
            if D(10) ** (k + 1) <= v: k += 1
            return fmt_full(v, max(0, 3 - k))
        k = int(L.to_integral_value(rounding=ROUND_FLOOR))
        m = (D(10) ** (L - k)).quantize(D('0.01'), rounding=ROUND_HALF_UP)
        if m >= 10: m = (m / 10).quantize(D('0.01'), rounding=ROUND_HALF_UP); k += 1
        return '%sE%d' % (m, k)

def text_from_value12(v, T):
    """the same rule, deciding and rounding from the value itself (12 digits)"""
    with C12():
        if v < D(str(T)) - D('0.5'):
            k = v.adjusted()
            return fmt_full(v, max(0, 3 - k))
        L = v.log10(); k = int(L.to_integral_value(rounding=ROUND_FLOOR))
        m = (v.scaleb(-k)).quantize(D('0.01'), rounding=ROUND_HALF_UP)
        if m >= 10: m = (m / 10).quantize(D('0.01'), rounding=ROUND_HALF_UP); k += 1
        return '%sE%d' % (m, k)

def fexact_text(v, T):
    """the text of an exact value v (a Fraction, 1 or more) under the rule, rounded half away from zero"""
    def rnd(x, d):   # x rounded to d decimals, half away from zero, as an integer count of 10^-d
        y = x * 10 ** d
        return (y.numerator * 2 + y.denominator) // (2 * y.denominator)
    if v < T:
        k = len(str(v.numerator // v.denominator)) - 1
        d = max(0, 3 - k)
        q = rnd(v, d)
        s = str(q)
        if d: s = s.rjust(d + 1, '0'); s = s[:-d] + '.' + s[-d:]
        return s
    k = len(str(v.numerator // v.denominator)) - 1
    m = rnd(v / F(10) ** k, 2)
    if m >= 1000: m = rnd(F(m, 1000), 2); k += 1
    return '%d.%02dE%d' % (m // 100, m % 100, k)

def text_exact(lg, T):
    if isinstance(lg, F): return fexact_text(lg, T)
    v = mpmath.power(10, lg)
    if v < T:
        k = int(mpmath.floor(lg))
        d = max(0, 3 - k)
        q = mpmath.floor(v * 10 ** d + mpmath.mpf('0.5'))
        s = str(int(q))
        if d: s = (s.rjust(d + 1, '0'))[:-d] + '.' + s.rjust(d + 1, '0')[-d:]
        return s
    k = int(mpmath.floor(lg)); m = mpmath.floor(mpmath.power(10, lg - k) * 100 + mpmath.mpf('0.5')) / 100
    if m >= 10: m = mpmath.floor(m / 10 * 100 + mpmath.mpf('0.5')) / 100; k += 1
    return '%sE%d' % (mpmath.nstr(m, 3, strip_zeros=False), k)

def draw_profile():
    g = rng.randrange(4)
    n = rng.choice([rng.randint(1, 20), 20, 13])
    loci = sorted(rng.sample(range(20), n))
    out = []
    for l in loci:
        c = REC['counts'][LOCI[l]]
        cnt = c[GROUPS[g]]; tot = sum(cnt)
        idx = [i for i, v in enumerate(cnt) if v > 0]
        w = [cnt[i] for i in idx]
        i1 = rng.choices(idx, w)[0]; i2 = rng.choices(idx, w)[0]
        out.append((cnt[i1], cnt[i2], tot, i1 == i2))
    return out

def exact_frac(th, prof):
    t = F(th); v = F(1)
    for cp, cq, tot, hom in prof:
        p = F(cp, tot); q = F(cq, tot); dd = (1 + t) * (1 + 2 * t)
        v *= ((2 * t + (1 - t) * p) * (3 * t + (1 - t) * p) / dd) if hom else (2 * (t + (1 - t) * p) * (t + (1 - t) * q) / dd)
    return v

def exact_log(th, prof):
    t = mpmath.mpf(th)
    s = mpmath.mpf(0)
    for cp, cq, tot, hom in prof:
        p = mpmath.mpf(cp) / tot; q = mpmath.mpf(cq) / tot
        dd = (1 + t) * (1 + 2 * t)
        if hom: x = (2 * t + (1 - t) * p) * (3 * t + (1 - t) * p) / dd
        else: x = 2 * (t + (1 - t) * p) * (t + (1 - t) * q) / dd
        s += mpmath.log10(x)
    return s

def loci12(th, prof):
    with C12():
        t = D(th); one, two, three = D(1), D(2), D(3)
        gtD = (one + t) * (one + two * t)
        xs = []
        for cp, cq, tot, hom in prof:
            p = D(cp) / D(tot); q = D(cq) / D(tot); v = one - t
            if hom: x = ((two * t + v * p) * (three * t + v * p)) / gtD
            else: x = ((two * (t + v * p)) * (t + v * q)) / gtD
            xs.append(x)
        return xs

stats = {}
def is_tie(text, v):
    """the exact Fraction v lies exactly half a unit of the text's last digit from the text"""
    m = text.replace(',', '')
    mant, _, ex = m.partition('E')
    dec = len(mant.split('.')[1]) if '.' in mant else 0
    val = F(mant) * F(10) ** int(ex or 0); ulp = F(10) ** (int(ex or 0) - dec)
    return abs(val - v) == ulp / 2


def tally(kind, how, t12, lgx):
    if (lgx < 1) if isinstance(lgx, F) else (lgx < 0): return
    for T in RULES:
        a = t12(T); b = text_exact(lgx, T)
        s = stats.setdefault((kind, how, T), [0, 0, 0, None, 0])
        s[0] += 1
        if 'E' not in b: s[2] += 1
        if a != b:
            s[1] += 1
            if isinstance(lgx, F) and is_tie(a, lgx): s[4] += 1
            if s[3] is None: s[3] = (a, b)

t0 = time.time()
for trial in range(TRIALS):
    th = str(D(rng.randrange(0, 101)) / D(1000))
    prof = draw_profile()
    lx = exact_log(th, prof)
    xs = loci12(th, prof)
    n = rng.choice(LADDER + [18000000])
    with C12():
        L = D(0)
        for x in xs: L = L + x.log10()
        LN = L + D(n).log10()
        P = D(1)
        for x in xs: P = P * x
        inv = D(1) / P
        invN = D(1) / (D(n) * P)
    fx = exact_frac(th, prof)
    tally('1 in (profile)', 'log', lambda T: text_from_log12(-L, T), 1 / fx)
    tally('1 in (profile)', 'prod', lambda T: text_from_value12(inv, T), 1 / fx)
    tally('1/(N p)', 'log', lambda T: text_from_log12(-LN, T), 1 / (fx * n))
    tally('1/(N p)', 'prod', lambda T: text_from_value12(invN, T), 1 / (fx * n))
    # a typed X (1 in X), as the form takes it: pfDL := -LOG(X), then 1/(N p) and 1/p from pfDL
    X = rng.choice([rng.randint(2, 10 ** rng.randint(1, 12)), 10 ** rng.randint(1, 12), rng.randint(2, 999) * 10 ** rng.randint(0, 9)])
    with C12():
        dl = -D(X).log10(); de = dl + D(n).log10()
    tally('typed 1/p', 'log', lambda T: text_from_log12(-dl, T), F(X))
    tally('typed 1/(N p)', 'log', lambda T: text_from_log12(-de, T), F(X, n))
    with C12(): xn = D(X) / D(n)
    tally('typed 1/(N p)', 'prod', lambda T: text_from_value12(xn, T), F(X, n))
print('%d profiles, %.0f s' % (TRIALS, time.time() - t0))
print('%-15s %-5s %-6s %7s %8s %7s %5s  first difference (12 digits, exact)' % ('number', 'path', 'full <', 'shown', 'in full', 'differ', 'ties'))
for (kind, how, T), (n, bad, full, ex, ties) in sorted(stats.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2])):
    print('%-15s %-5s %-6s %7d %8d %7d %5d  %s' % (kind, how, '%.0E' % T, n, full, bad, ties, ex or ''))
print('ties: of the texts that differ, those where the exact number lies exactly half a unit of the last digit from the text')
