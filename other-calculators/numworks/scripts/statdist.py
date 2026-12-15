# StatDist for the NumWorks, beta 1. START THIS FILE. Needs sdui.py and sdmath.py.
# A Statisticles program by Roger D. Metcalf. A teaching aid:
# not validated for forensic, clinical or legal use. Written
# with AI assistance (Claude, Anthropic). This copy has no
# comments, to save space. The file with comments: statdist_nw_beta1.py
from math import floor, ceil
from kandinsky import fill_rect, draw_string
from sdmath import setp, cdf, pdf, mom, sup, quan
from sdui import WH, BK, BL, LB, MG, RD, GY, LG, nf, pf, cls, menu, \
    form, fam, names, wait
NB = 16
F = 0
def label(s, x, c, no):
  x = min(max(x - 5 * len(s), 0), 320 - 10 * len(s))
  for l, r in no:
    if x < r + 6 and l < x + 10 * len(s) + 6:
      return
  draw_string(s, x, 185, c, WH)
  no.append((x, x + 10 * len(s)))
def picture(sa, sb, marks):
  m, s = mom()
  L, U = sup()
  if m is None or s is None or s == 0:
    lo = quan(.05)
    hi = quan(.95)
  else:
    lo = max(L, m - 4 * s)
    hi = min(U, m + 4 * s)
  w = hi - lo
  for x in marks:
    if lo - 2 * w < x < lo:
      lo = max(L, x - w / 20)
    if hi < x < hi + 2 * w:
      hi = min(U, x + w / 20)
  Y = 182
  H = 86
  top = 0.
  if F == NB:
    lo = int(max(0, floor(lo)))
    hi = int(max(lo + 4, ceil(hi)))
    n = hi - lo + 1
    nb = min(n, 150)
    bw = 300 // nb
    st = (n - 1) / max(nb - 1, 1)
    for i in range(nb):
      top = max(top, pdf(lo + int(i * st + .5)))
    if top <= 0:
      top = 1.
    for i in range(nb):
      k = lo + int(i * st + .5)
      h = int(pdf(k) / top * H)
      fill_rect(10 + i * bw, Y - h, max(bw - 1, 1), h,
                BL if sa <= k <= sb else LG)
    col = lambda k: 10 + bw // 2 + bw * int((k - lo) / st + .5)
  else:
    dx = (hi - lo) / 150
    for i in range(150):
      top = max(top, pdf(lo + (i + .5) * dx))
    t = 4 * pdf(quan(.5))
    if 0 < t < top:
      top = t
    if top <= 0:
      top = 1.
    p = None
    for i in range(150):
      x = lo + (i + .5) * dx
      h = int(min(pdf(x) / top, 1) * H)
      if sa <= x <= sb and h > 0:
        fill_rect(10 + 2 * i, Y - h, 2, h, LB)
      if p is None:
        p = h
      fill_rect(10 + 2 * i, Y - max(h, p), 2, abs(h - p) + 2, BL)
      p = h
    col = lambda x: 10 + int(300 * (x - lo) / (hi - lo) + .5)
  fill_rect(10, Y, 301, 1, BK)
  for x in marks:
    if lo <= x <= hi:
      fill_rect(col(x), Y - H, 2, H + 4, RD)
  no = []
  x = min(max(marks[0], lo), hi)
  if len(marks) == 1:
    label(nf(marks[0]), col(x), RD, no)
  else:
    label(nf(marks[0]), col(x) - 5 * len(nf(marks[0])), RD, no)
    x = min(max(marks[1], lo), hi)
    label(nf(marks[1]), col(x) + 5 * len(nf(marks[1])) + 2, RD, no)
  label(nf(lo), col(lo), GY, no)
  label(nf(hi), col(hi), GY, no)
def answer(e, tl, v):
  n = len(e[1])
  setp(F, v[0], v[1] if n > 1 else 0., v[2] if n > 2 else 0.)
  cnt = F == NB
  X = "k" if cnt else "x"
  L, U = sup()
  if tl < 2:
    x = float(floor(v[n])) if cnt else v[n]
    p = cdf(x)
    s = nf(x)
    if tl == 0:
      l1 = "P(X <= " + s + ") = " + pf(p)
      l2 = "So P(X > " + s + ") = " + pf(1 - p)
      sa, sb = L, x
    else:
      l1 = "P(X > " + s + ") = " + pf(1 - p)
      l2 = "So P(X <= " + s + ") = " + pf(p)
      sa, sb = (x + 1 if cnt else x), U
    mk = [x]
  elif tl == 2:
    a = v[n]
    b = v[n + 1]
    if cnt:
      a = float(ceil(a))
      b = float(floor(b))
      p = cdf(b) - cdf(a - 1) if b >= a else 0.
    else:
      p = cdf(b) - cdf(a)
    l1 = "P(" + nf(a) + " <= X <= " + nf(b) + ") = " + pf(p)
    l2 = "Outside that range: " + pf(1 - p)
    sa, sb = a, b
    mk = [a, b]
  else:
    q = v[n]
    x = float(quan(q))
    l1 = X + " = " + nf(x)
    if cnt:
      l2 = "P(X <= " + nf(x) + ") = " + pf(cdf(x)) + " (>= " + nf(q) + ")"
    else:
      l2 = "because P(X <= " + X + ") = " + nf(q)
    sa, sb = L, x
    mk = [x]
  m, s = mom()
  l3 = "Mean = " + ("none" if m is None else nf(m))
  l3 += ", SD = " + ("none" if s is None else nf(s))
  t = e[0] + "("
  for i in range(n):
    t += ("," if i else "") + nf(v[i])
  cls(t + ")", "OK = menu, Back = stop")
  draw_string(l1, 0, 20, MG, WH)
  draw_string(l2, 0, 38, BK, WH)
  draw_string(l3, 0, 56, BK, WH)
  picture(sa, sb, mk)
  return l1
def run():
  global F
  QS = ("P(X <= x)", "P(X > x)", "P(a <= X <= b)",
        "x for a chosen probability")
  st = 0
  tl = 0
  res = ""
  while 1:
    if st == 0:
      F = menu("StatDist: choose a distribution", names(), F)
      e = fam(F)
      n = len(e[1])
      sv = e[3] + e[4:7] + ["0.95"]
      st = 1
    if st == 1:
      tl = menu(e[0] + ": what to find?", QS, tl)
    if tl == 2:
      tx = sv[:n] + sv[n + 1:n + 3]
    elif tl == 3:
      tx = sv[:n] + sv[n + 3:]
    else:
      tx = sv[:n + 1]
    v = form(F, e, tl, tx)
    sv[:n] = tx[:n]
    if tl == 2:
      sv[n + 1:n + 3] = tx[n:]
    elif tl == 3:
      sv[n + 3:] = tx[n:]
    else:
      sv[n] = tx[n]
    res = answer(e, tl, v)
    wait()
    k = menu("What next?", ("New numbers", "Another question",
                            "Another distribution", "Quit"), 0)
    if k == 3:
      break
    st = 2 - k
  fill_rect(0, 0, 320, 222, WH)
  draw_string("StatDist has ended.", 0, 0, BK, WH)
  draw_string(res, 0, 18, MG, WH)
try:
  run()
except KeyboardInterrupt:
  pass
