# StatDist for the NumWorks, beta 1: the formulas (used by statdist.py).
# A Statisticles program by Roger D. Metcalf. A teaching aid:
# not validated for forensic, clinical or legal use. Written
# with AI assistance (Claude, Anthropic). This copy has no
# comments, to save space. The file with comments: sdmath_nw_beta1.py
from math import *
INF = 1e99
F = 0
A = B = C = G = 0.
def setp(f, a, b, c):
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
  return exp(t) if t < 700 else 1e304
def gP(a, x):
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
  f = F
  if f == 0:
    return -expm1(-ex(A * log(x / B))) if x > 0 else 0.
  if f == 1:
    return erfc((A - log(x)) / (B * 1.4142135623731)) / 2 if x > 0 else 0.
  if f == 2:
    z = (x - A) / B
    return ex(z) / 2 if z < 0 else 1 - ex(-z) / 2
  if f == 3:
    return 1 - ex(-B * log(1 + ex(A * log(x / C)))) if x > 0 else 0.
  if f == 4:
    z = (x - A) / B
    return ex(-ex(-z)) if z > -30 else 0.
  if f == 5:
    return 1 - (A / x) ** B if x > A else 0.
  if f == 6:
    return -expm1(-x * x / (2 * A * A)) if x > 0 else 0.
  if f == 7:
    z = (x - A) / B
    return 1 / (1 + ex(-z)) if z > 0 else ex(z) / (1 + ex(z))
  if f == 8:
    if x <= A:
      return 0.
    if x >= C:
      return 1.
    if x <= B:
      return (x - A) ** 2 / ((C - A) * (B - A))
    return 1 - (C - x) ** 2 / ((C - A) * (C - B))
  if f == 9:
    return .5 + atan((x - A) / B) / pi
  if f == 10:
    z = (x - C) / B
    return ex(-ex(-A * log(z))) if z > 0 else 0.
  if f == 11:
    return -expm1(-A * expm1(min(B * x, 700))) if x > 0 else 0.
  if f == 12:
    z = x / A
    if z <= 0:
      return 0.
    return erf(z / 1.4142135623731) - .79788456080287 * z * ex(-z * z / 2)
  if f == 13:
    return gP(A, B * x)
  if f == 14:
    return gP(A, x / B)
  if f == 15:
    return bI(x, A, B)
  return bI(B, A, floor(x) + 1.) if x >= 0 else 0.
def pdf(x):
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
  lo, hi = sup()
  two = lo < -1e98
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
