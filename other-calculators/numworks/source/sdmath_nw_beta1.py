# SDMATH for the NumWorks, beta 1 (3 December 2026)
# The formulas of the program STATDIST.
# A Statisticles program by Roger D. Metcalf, DDS, JD, DFSc.
#
# DISCLAIMER: a teaching and demonstration aid. Not validated for
# forensic, clinical or legal use; do not rely on its results for
# legal purposes.
#
# Written with AI assistance. The concept, direction, decisions and all
# hardware testing are Roger D. Metcalf's; the code, drafting and
# source-checking were done with Claude Opus 5.5 and Claude Fable 5.2
# (Anthropic), December 2026.
#
# WHY THERE ARE THREE FILES
# The NumWorks gives a Python program only a small working memory
# (64 KB). Before the calculator can run a file, it must read the
# whole file, and that reading takes about four times as much memory
# as the file is long. STATDIST in one file was too big: the
# calculator stopped with "MemoryError". In three files it fits,
# because the calculator reads one file at a time:
#   statdist.py  the answer screen with the picture. START THAT ONE.
#   sdui.py      the list of distributions, the menus and the screen
#                where the numbers are typed
#   sdmath.py    this file: the formulas
# All three files must be on the calculator.
#
# WORDS USED IN THE COMMENTS
#   cdf = cumulative distribution function: P(X <= x).
#   pdf = probability density function: the height of the curve.
#         Areas under the curve are probabilities.
#   parameter = a number that sets the shape of a distribution,
#         such as its center or its spread.
#   count = a distribution of whole numbers 0, 1, 2, ... The Negative
#         binomial (number 16) is the only count here.

from math import *

INF = 1e99     # stands for "no limit"

# The distribution in use and its parameters. F is its place in the
# list (0 to 16; the list is in sdui.py and in cdf below). A, B
# and C are its first, second and third parameters. G is a constant
# that the curve's formula needs, worked out once by setp.
F = 0
A = B = C = G = 0.


def setp(f, a, b, c):
  # Choose distribution number f and give it the parameters a, b, c.
  # Then work out once the constant that the pdf of Erlang, Gamma,
  # Beta and the Negative binomial needs. lgamma is the natural
  # logarithm of the gamma function; it is slow, so it is not
  # repeated at every dot of the picture.
  global F, A, B, C, G
  F = f
  A = a
  B = b
  C = c
  if f == 15:
    G = lgamma(a) + lgamma(b) - lgamma(a + b)
  elif f > 12:
    G = lgamma(a)


def ex(t):
  # e to the power t, without stopping the program when t is too big
  return exp(t) if t < 700 else 1e304


def gP(a, x):
  # The incomplete gamma function, as a probability: the chance that
  # a Gamma(shape a, scale 1) value is x or less. A sum (series) for
  # small x, a continued fraction for large x (Numerical Recipes).
  if x <= 0:
    return 0.
  g = ex(a * log(x) - x - lgamma(a))
  if x < a + 1:
    s = t = 1. / a
    n = a
    while t > s * 1e-15:
      n += 1
      t *= x / n
      s += t
    return min(1., s * g)
  b = x + 1 - a
  c = 1e300
  d = 1 / b
  h = d
  for i in range(1, 400):
    an = -i * (i - a)
    b += 2
    d = an * d + b
    if abs(d) < 1e-300:
      d = 1e-300
    c = b + an / c
    if abs(c) < 1e-300:
      c = 1e-300
    d = 1 / d
    t = d * c
    h *= t
    if abs(t - 1) < 1e-15:
      break
  return max(0., 1 - g * h)


def bI(x, a, b):
  # The incomplete beta function, as a probability: the chance that a
  # Beta(a, b) value is x or less. A continued fraction (Numerical
  # Recipes). When x is past the middle, the mirror image is used,
  # because the fraction settles faster there.
  if x <= 0:
    return 0.
  if x >= 1:
    return 1.
  if x > (a + 1) / (a + b + 2):
    return 1 - bI(1 - x, b, a)
  g = ex(lgamma(a + b) - lgamma(a) - lgamma(b)
         + a * log(x) + b * log(1 - x)) / a
  c = 1.
  d = 1 - (a + b) * x / (a + 1)
  if abs(d) < 1e-300:
    d = 1e-300
  d = 1 / d
  h = d
  for m in range(1, 400):
    for k in (0, 1):
      if k == 0:
        t = m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m))
      else:
        t = -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))
      d = 1 + t * d
      if abs(d) < 1e-300:
        d = 1e-300
      c = 1 + t / c
      if abs(c) < 1e-300:
        c = 1e-300
      d = 1 / d
      h *= d * c
    if abs(d * c - 1) < 1e-15:
      break
  return g * h


def cdf(x):
  # P(X <= x) for the distribution in use
  f = F
  if f == 0:      # Weibull(shape k, scale): 1 - e^(-(x/scale)^k)
    return -expm1(-ex(A * log(x / B))) if x > 0 else 0.
  if f == 1:      # Lognormal: ln X is Normal(mean ln, SD ln)
    return erfc((A - log(x)) / (B * 1.4142135623731)) / 2 if x > 0 else 0.
  if f == 2:      # Laplace(center, scale)
    z = (x - A) / B
    return ex(z) / 2 if z < 0 else 1 - ex(-z) / 2
  if f == 3:      # Burr XII(C, K, S): 1 - (1 + (x/S)^C)^(-K)
    return 1 - ex(-B * log(1 + ex(A * log(x / C)))) if x > 0 else 0.
  if f == 4:      # Gumbel(center, scale): e^(-e^(-z))
    z = (x - A) / B
    return ex(-ex(-z)) if z > -30 else 0.
  if f == 5:      # Pareto(x min, alpha): 1 - (x min / x)^alpha
    return 1 - (A / x) ** B if x > A else 0.
  if f == 6:      # Rayleigh(sigma): 1 - e^(-x^2/(2 sigma^2))
    return -expm1(-x * x / (2 * A * A)) if x > 0 else 0.
  if f == 7:      # Logistic(center, scale): 1/(1 + e^(-z))
    z = (x - A) / B
    return 1 / (1 + ex(-z)) if z > 0 else ex(z) / (1 + ex(z))
  if f == 8:      # Triangular(min, mode, max)
    if x <= A:
      return 0.
    if x >= C:
      return 1.
    if x <= B:
      return (x - A) ** 2 / ((C - A) * (B - A))
    return 1 - (C - x) ** 2 / ((C - A) * (C - B))
  if f == 9:      # Cauchy(center, scale): 1/2 + arctan(z)/pi
    return .5 + atan((x - A) / B) / pi
  if f == 10:     # Frechet(alpha, scale s, min m): e^(-z^(-alpha))
    z = (x - C) / B
    return ex(-ex(-A * log(z))) if z > 0 else 0.
  if f == 11:     # Gompertz(eta, b): 1 - e^(-eta (e^(b x) - 1))
    return -expm1(-A * expm1(min(B * x, 700))) if x > 0 else 0.
  if f == 12:     # Maxwell(a), with z = x/a
    z = x / A
    if z <= 0:
      return 0.
    return erf(z / 1.4142135623731) - .79788456080287 * z * ex(-z * z / 2)
  if f == 13:     # Erlang(k, rate): a Gamma with a whole-number shape
    return gP(A, B * x)
  if f == 14:     # Gamma(shape k, scale)
    return gP(A, x / B)
  if f == 15:     # Beta(alpha, beta)
    return bI(x, A, B)
  # Negative binomial(r, p): X = failures before the r-th success
  return bI(B, A, floor(x) + 1.) if x >= 0 else 0.


def pdf(x):
  # The height of the curve at x (for the Negative binomial: P(X = x))
  f = F
  if f == 0:
    if x <= 0:
      return 0.
    z = log(x / B)
    return A / B * ex((A - 1) * z - ex(A * z))
  if f == 1:
    if x <= 0:
      return 0.
    z = (log(x) - A) / B
    return ex(-z * z / 2) / (x * B * 2.506628274631)
  if f == 2:
    return ex(-abs(x - A) / B) / (2 * B)
  if f == 3:
    if x <= 0:
      return 0.
    z = log(x / C)
    return A * B / C * ex((A - 1) * z - (B + 1) * log(1 + ex(A * z)))
  if f == 4:
    z = (x - A) / B
    return ex(-z - ex(-z)) / B if z > -30 else 0.
  if f == 5:
    return B / x * (A / x) ** B if x >= A else 0.
  if f == 6:
    return x / (A * A) * ex(-x * x / (2 * A * A)) if x > 0 else 0.
  if f == 7:
    z = ex(-abs(x - A) / B)
    return z / (B * (1 + z) ** 2)
  if f == 8:
    if x < A or x > C:
      return 0.
    if x < B:
      return 2 * (x - A) / ((C - A) * (B - A))
    if x > B:
      return 2 * (C - x) / ((C - A) * (C - B))
    return 2 / (C - A)
  if f == 9:
    z = (x - A) / B
    return 1 / (pi * B * (1 + z * z))
  if f == 10:
    z = (x - C) / B
    if z <= 0:
      return 0.
    t = -A * log(z)
    return A / B * ex(t - log(z) - ex(t)) if t < 700 else 0.
  if f == 11:
    if x < 0 or B * x > 700:
      return 0.
    return A * B * ex(B * x - A * expm1(B * x))
  if f == 12:
    z = x / A
    return .79788456080287 * z * z * ex(-z * z / 2) / A if z > 0 else 0.
  if f == 13:
    return B * ex((A - 1) * log(B * x) - B * x - G) if x > 0 else 0.
  if f == 14:
    return ex((A - 1) * log(x / B) - x / B - G) / B if x > 0 else 0.
  if f == 15:
    if x <= 0 or x >= 1:
      return 0.
    return ex((A - 1) * log(x) + (B - 1) * log(1 - x) - G)
  if x < 0:
    return 0.
  return ex(lgamma(x + A) - lgamma(x + 1) - G + A * log(B) + x * log(1 - B))


def mom():
  # The mean and the SD. Either one is None when it does not exist:
  # a Cauchy has no mean at all, for example.
  f = F
  m = v = None
  if f == 0:
    m = B * ex(lgamma(1 + 1 / A))
    v = B * B * ex(lgamma(1 + 2 / A)) - m * m
  elif f == 1:
    m = ex(A + B * B / 2)
    v = expm1(B * B) * ex(2 * A + B * B)
  elif f == 2:
    m = A
    v = 2 * B * B
  elif f == 3:
    if A * B > 1:
      m = C * ex(lgamma(1 + 1 / A) + lgamma(B - 1 / A) - lgamma(B))
    if A * B > 2:
      v = C * C * ex(lgamma(1 + 2 / A) + lgamma(B - 2 / A)
                     - lgamma(B)) - m * m
  elif f == 4:
    m = A + .5772156649015 * B
    v = 1.644934066848 * B * B
  elif f == 5:
    if B > 1:
      m = A * B / (B - 1)
    if B > 2:
      v = A * A * B / ((B - 1) ** 2 * (B - 2))
  elif f == 6:
    m = 1.2533141373155 * A
    v = .42920367320510 * A * A
  elif f == 7:
    m = A
    v = 3.289868133696 * B * B
  elif f == 8:
    m = (A + B + C) / 3
    v = (A * A + B * B + C * C - A * B - A * C - B * C) / 18
  elif f == 10:
    if A > 1:
      m = C + B * ex(lgamma(1 - 1 / A))
    if A > 2:
      v = B * B * (ex(lgamma(1 - 2 / A)) - ex(2 * lgamma(1 - 1 / A)))
  elif f == 11:
    # Gompertz has no simple formula. Simpson's rule (a way to add
    # up an area in 200 strips) on the chance of lasting past x.
    h = log(1 + 40 / A) / B / 200
    m = v = 0.
    for i in range(201):
      x = i * h
      w = 1 if i == 0 or i == 200 else (4 if i % 2 else 2)
      s = w * ex(-A * expm1(B * x))
      m += s
      v += 2 * x * s
    m *= h / 3
    v = v * h / 3 - m * m
  elif f == 12:
    m = 1.5957691216057 * A
    v = .45352091052967 * A * A
  elif f == 13:
    m = A / B
    v = A / (B * B)
  elif f == 14:
    m = A * B
    v = A * B * B
  elif f == 15:
    m = A / (A + B)
    v = A * B / ((A + B) ** 2 * (A + B + 1))
  elif f == 16:
    m = A * (1 - B) / B
    v = m / B
  return m, (sqrt(max(v, 0.)) if v is not None else None)


def sup():
  # The lowest and highest values X can take (INF = no limit)
  f = F
  if f in (2, 4, 7, 9):
    return -INF, INF
  if f == 5:
    return A, INF
  if f == 8:
    return A, C
  if f == 10:
    return C, INF
  if f == 15:
    return 0., 1.
  return 0., INF


def quan(q):
  # The x with P(X <= x) = q. For a count: the smallest whole number
  # k with P(X <= k) >= q. The answer is first trapped between a low
  # and a high value. Then the gap is halved again and again
  # (bisection) until it is too small to matter.
  lo, hi = sup()
  two = lo < -1e98          # no lower limit: the center is A, the scale B
  if two:
    w = B
    lo = A - w
    while cdf(lo) > q and w < 1e90:
      w *= 2
      lo = A - w
  if hi > 1e98:
    w = B if two else 1.
    c = A if two else lo
    hi = c + w
    while cdf(hi) < q and w < 1e90:
      w *= 2
      hi = c + w
  if F == 16:
    lo = int(lo)
    hi = int(hi)
    while hi > lo:
      m = (lo + hi) // 2
      # (the tiny allowance is for rounding in the last digit, when
      # P(X <= k) equals q exactly)
      if cdf(m) >= q * (1 - 1e-12):
        hi = m
      else:
        lo = m + 1
    return lo
  for i in range(70):
    m = (lo + hi) / 2
    if cdf(m) < q:
      lo = m
    else:
      hi = m
  return (lo + hi) / 2
