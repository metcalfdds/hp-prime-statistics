#!/usr/bin/env python3
"""The arithmetic of GlassLab, worked again in Python, for the verify script.

Written for round 35 (30 Nov 2026), from the sources, not from the program:

- The match interval of ASTM E2330-19 and E2927-16e1 as the Handbook of
  Forensic Statistics quotes it (Banks, Kafadar, Kaye and Tackett, eds.,
  2020, Ch. 18, pp. 422-424): the mean of the Known fragments' measurements
  plus and minus 4 times the larger of their SD and 3% of the mean; and
  E2926-17 (micro-XRF), the mean plus and minus 3 SD.  Table 18.1 is the
  Handbook's hypothetical example.
- The refractive indices of 2,269 fragments of float glass from buildings
  (Lambert and Evett 1984), as Aitken and Taroni give them (2004, Table
  10.5), read from lambert_evett_1984.json.
- The likelihood ratio of Aitken and Taroni (2004), eq. (10.13), with a
  kernel density estimate of the windows' values: each value's bump is a
  normal curve whose SD is lambda times the SD s of all the values (eq.
  10.11), and the within-window SD sigma is taken as known.
- The same LR with a normal curve for the windows (mean mu, SD tau), the
  exact two-level form, whose approximation for sigma much smaller than tau
  is Lindley's (eq. 10.9).
- Evett's coincidence probability (Aitken and Taroni, Section 4.7): the
  chance that n fragments from a window chosen at random would pass the
  comparison |Z| < 1.96 against the scene's mean x_bar of m measurements.
  `coincidence` follows the book's definitions (the n fragments' mean has
  variance sigma^2 / n); `coincidence_printed` follows eq. (4.8) as it is
  printed, with m and n the other way round, which is what the book's
  Table 10.6 was worked out with.
- How often the 4-SD rule calls two windows "not distinguishable" when
  their true concentrations differ by delta on the log scale (the
  Handbook, Section 18.4.1): r measurements of each window, a within-window
  SD sig on the log scale, the SD of the Known measurements s, and the
  interval's half-width k * max(s, c0).  The chance for one element is an
  integral over s, whose distribution is sig * sqrt(chi2(r-1) / (r-1)).
"""
import json, math, os
from fractions import Fraction
from scipy.stats import norm, chi2
from numpy.polynomial.legendre import leggauss

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------
# Table 18.1 of the Handbook (p. 424), read from the page image on
# 30 Nov 2026.  Three measurements of a Known (K) window, and the mean of
# a Recovered (R) fragment, for ten elements, in the Handbook's units.
# ---------------------------------------------------------------------
T181_NAMES = ["Mg", "Al", "Fe", "Ti", "Mn", "La", "Ce", "Nd", "Sm", "Pb"]
T181_K = [
    ["30500", "2217", "4169", "206", "112", "2.994", "5.728", "2.54", "0.542", "1.086"],
    ["30110", "2150", "4213", "194", "111", "3.034", "5.648", "2.81", "0.68", "1.056"],
    ["30580", "2226", "4155", "208", "115", "2.954", "5.69", "2.58", "0.89", "1.13"],
]
T181_R = ["30400", "2321", "4590", "240", "112", "2.4", "5.8", "3", "0.7", "1.3"]
# what the Handbook prints for the bounds (rounded as printed)
T181_LO = ["26749.07", "1933.95", "3677.52", "172.39", "99.15", "2.63", "5.01", "2.04", "-0.02", "0.93"]
T181_HI = ["34044.27", "2461.39", "4680.48", "232.95", "126.19", "3.35", "6.37", "3.24", "1.42", "1.25"]


def interval(K, R, k=4.0, use_min=True, pct=0.03):
    """K: rows of measurements (floats or Fractions), R: one mean per element.
    Returns a list of dicts, one per element, and the verdict."""
    p = len(R)
    out = []
    for j in range(p):
        col = [row[j] for row in K]
        n = len(col)
        mean = sum(col) / n
        ss = sum((v - mean) ** 2 for v in col)
        sd = math.sqrt(float(ss) / (n - 1))
        used = max(sd, pct * float(mean)) if use_min else sd
        lo = float(mean) - k * used
        hi = float(mean) + k * used
        t = (float(R[j]) - float(mean)) / used if used > 0 else (0.0 if R[j] == mean else math.inf)
        out.append(dict(mean=float(mean), sd=sd, used=used, lo=lo, hi=hi,
                        inside=(lo <= float(R[j]) <= hi), t=t))
    kmin = max(abs(e['t']) for e in out)
    return out, kmin


def table181():
    K = [[Fraction(v) for v in row] for row in T181_K]
    R = [Fraction(v) for v in T181_R]
    return K, R


# ---------------------------------------------------------------------
# The windows' refractive indices
# ---------------------------------------------------------------------
def lambert_evett():
    rec = json.load(open(os.path.join(HERE, 'lambert_evett_1984.json')))
    z = [float(r) for r, c in rec['pairs']]
    c = [int(cnt) for r, cnt in rec['pairs']]
    return z, c


def mean_sd(z, c):
    N = sum(c)
    mu = sum(zi * ci for zi, ci in zip(z, c)) / N
    s = math.sqrt(sum(ci * (zi - mu) ** 2 for zi, ci in zip(z, c)) / (N - 1))
    return mu, s, N


def _log10_sum_norm(x, z, c, var):
    """log10 of (1/N) sum_i c_i N(x; z_i, var), by log-sum-exp."""
    N = sum(c)
    terms = [math.log(ci) - (x - zi) ** 2 / (2 * var) for zi, ci in zip(z, c)]
    m = max(terms)
    tot = sum(math.exp(t - m) for t in terms)
    ln = m + math.log(tot) - math.log(N) - 0.5 * math.log(2 * math.pi * var)
    return ln / math.log(10)


def kde_height(x, z, c, h):
    """The kernel density estimate at x, bumps of SD h (a density per unit x)."""
    return 10 ** _log10_sum_norm(x, z, c, h * h)


def log10_lr_kernel(xb, yb, m, n, sig, z, c, lam, s=None):
    """Aitken and Taroni (2004), eq. (10.13), as a log10."""
    if s is None:
        s = mean_sd(z, c)[1]
    h2 = (lam * s) ** 2
    a2 = 1.0 / m + 1.0 / n
    w = (m * xb + n * yb) / (m + n)
    d = xb - yb
    lnum = (-d * d / (2 * a2 * sig * sig) - 0.5 * math.log(2 * math.pi * a2 * sig * sig)) / math.log(10)
    lnum += _log10_sum_norm(w, z, c, sig * sig / (m + n) + h2)
    lden = _log10_sum_norm(xb, z, c, sig * sig / m + h2) + _log10_sum_norm(yb, z, c, sig * sig / n + h2)
    return lnum - lden


def log10_lr_normal(xb, yb, m, n, sig, mu, tau):
    """The exact two-level LR with a normal curve for the windows."""
    a2 = 1.0 / m + 1.0 / n
    w = (m * xb + n * yb) / (m + n)
    def lnpdf(x, mean, var):
        return -(x - mean) ** 2 / (2 * var) - 0.5 * math.log(2 * math.pi * var)
    ln = lnpdf(xb - yb, 0.0, a2 * sig * sig) + lnpdf(w, mu, sig * sig / (m + n) + tau * tau)
    ln -= lnpdf(xb, mu, sig * sig / m + tau * tau) + lnpdf(yb, mu, sig * sig / n + tau * tau)
    return ln / math.log(10)


def lr_lindley(xb, yb, m, n, sig, mu, tau):
    """Aitken and Taroni's eq. (10.9), Lindley's approximation."""
    a = math.sqrt(1.0 / m + 1.0 / n)
    w = (m * xb + n * yb) / (m + n)
    zz = (xb + yb) / 2
    return tau / (a * sig) * math.exp(-(xb - yb) ** 2 / (2 * a * a * sig * sig)) * \
        math.exp(-(w - mu) ** 2 / (2 * tau * tau) + (zz - mu) ** 2 / (tau * tau))


def zstat(xb, yb, m, n, sig):
    return (xb - yb) / (sig * math.sqrt(1.0 / m + 1.0 / n))


def _between(lo, hi):
    """Phi(hi) - Phi(lo), worked out without a difference of two numbers near 1."""
    if lo >= 0:
        return norm.sf(lo) - norm.sf(hi)
    return norm.cdf(hi) - norm.cdf(lo)


def coincidence(xb, m, n, sig, z, c, crit=1.96):
    """Evett's coincidence probability with Aitken and Taroni's definitions:
    n fragments from a window of mean u have a mean of variance sig^2 / n."""
    N = sum(c)
    half = crit * math.sqrt(1 + n / m)
    tot = 0.0
    for zi, ci in zip(z, c):
        g = (xb - zi) * math.sqrt(n) / sig
        tot += ci / N * _between(g - half, g + half)
    return tot


def coincidence_printed(xb, m, n, sig, z, c, crit=1.96):
    """Eq. (4.8) as printed: sqrt(m) and (1 + m/n)."""
    return coincidence(xb, n, m, sig, z, c, crit)


# ---------------------------------------------------------------------
# How often the 4-SD rule says "not distinguishable"
# ---------------------------------------------------------------------
def match_one(delta, sig, r, k=4.0, c0=0.03, use_min=True, nodes=32):
    """The chance that one element's Recovered mean falls inside the Known
    interval, when the windows' true log values differ by delta."""
    tau = sig * math.sqrt(2.0 / r)
    def g(s):
        mm = max(s, c0) if use_min else s
        return _between((-k * mm - delta) / tau, (k * mm - delta) / tau)
    q0 = chi2.cdf((r - 1) * c0 ** 2 / sig ** 2, r - 1) if use_min else 0.0
    tot = q0 * g(c0) if use_min else 0.0
    x, w = leggauss(nodes)
    for xi, wi in zip(x, w):
        q = q0 + (1 - q0) * (xi + 1) / 2
        s = sig * math.sqrt(chi2.ppf(q, r - 1) / (r - 1))
        tot += wi * (1 - q0) / 2 * g(s)
    return tot


def match_one_adaptive(delta, sig, r, k=4.0, c0=0.03, use_min=True):
    """The same chance, as an adaptive integral over the density of s (scipy's quad, split where the
    integrand turns), for checking the 32-node rule."""
    from scipy.integrate import quad
    tau = sig * math.sqrt(2.0 / r); df = r - 1
    def g(s):
        mm = max(s, c0) if use_min else s
        return _between((-k * mm - delta) / tau, (k * mm - delta) / tau)
    def f(s):
        u = df * s * s / (sig * sig)
        return chi2.pdf(u, df) * 2 * df * s / (sig * sig)
    lo = c0 if use_min else 0.0
    tot = chi2.cdf(df * c0 * c0 / sig / sig, df) * g(c0) if use_min else 0.0
    pts = sorted(set(v for v in (lo, max(lo, delta / k), sig, 3 * sig) if v >= lo))
    hi = sig * math.sqrt(chi2.ppf(1 - 1e-15, df) / df) + 1
    edges = pts + [hi]
    for a, b in zip(edges[:-1], edges[1:]):
        if b > a:
            tot += quad(lambda s: g(s) * f(s), a, b, limit=200, epsabs=1e-13, epsrel=1e-12)[0]
    return tot


def match_one_smooth(delta, sig, r, k=4.0, c0=0.03, use_min=True, nodes=32):
    """GlassLab's own rule: 32 Gauss-Legendre nodes in the chance, spaced by 3t^2 - 2t^3."""
    tau = sig * math.sqrt(2.0 / r); df = r - 1
    def g(s):
        mm = max(s, c0) if use_min else s
        return _between((-k * mm - delta) / tau, (k * mm - delta) / tau)
    q0 = chi2.cdf(df * c0 * c0 / sig / sig, df) if use_min else 0.0
    tot = q0 * g(c0) if use_min else 0.0
    x, w = leggauss(nodes)
    for xi, wi in zip(x, w):
        t = (xi + 1) / 2
        wt = wi / 2 * 6 * t * (1 - t)
        q = q0 + (1 - q0) * t * t * (3 - 2 * t)
        if 0 < q < 1:
            tot += wt * (1 - q0) * g(sig * math.sqrt(chi2.ppf(q, df) / df))
    return min(1.0, max(0.0, tot))


def match_all(delta, sig, r, p, **kw):
    return match_one(delta, sig, r, **kw) ** p


# ---------------------------------------------------------------------
# The Johnston example (Walsh et al. 1996), Aitken and Taroni Table 10.11
# ---------------------------------------------------------------------
JOHNSTON_REC = ["1.51940", "1.51946", "1.51947", "1.51948", "1.51950", "1.51952",
                "1.51952", "1.51953", "1.51956", "1.51957", "1.51957"]
JOHNSTON_CTL = ["1.51950", "1.51952", "1.51953", "1.51956", "1.51957", "1.51959",
                "1.51960", "1.51960", "1.51962", "1.51964"]


def pooled(a, b):
    a = [Fraction(v) for v in a]; b = [Fraction(v) for v in b]
    ma = sum(a) / len(a); mb = sum(b) / len(b)
    ss = sum((v - ma) ** 2 for v in a) + sum((v - mb) ** 2 for v in b)
    return float(ma), float(mb), math.sqrt(float(ss) / (len(a) + len(b) - 2))


if __name__ == '__main__':
    z, c = lambert_evett()
    mu, s, N = mean_sd(z, c)
    print("Lambert and Evett: N = %d, mean %.7f, SD %.7f" % (N, mu, s))
    K, R = table181()
    rows, kmin = interval(K, R)
    for nm, e in zip(T181_NAMES, rows):
        print("%-3s mean %.6g sd %.6g used %.6g [%.6g, %.6g] t %+.3f %s" % (
            nm, e['mean'], e['sd'], e['used'], e['lo'], e['hi'], e['t'], 'in' if e['inside'] else 'OUT'))
    print("kmin %.4f" % kmin)
    for lam in (0.025, 0.05, 0.25):
        print(lam, ["%.4g" % 10 ** log10_lr_kernel(xb, xb + 0.00001, 10, 5, 4e-5, z, c, lam)
                    for xb in (1.515, 1.516, 1.517, 1.518, 1.519, 1.520, 1.521, 1.522)])
