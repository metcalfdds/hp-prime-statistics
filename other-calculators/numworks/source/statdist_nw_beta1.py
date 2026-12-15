# STATDIST for the NumWorks, beta 1 (3 December 2026)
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
# WHAT THIS PROGRAM DOES
# The NumWorks calculator has a Distributions app with 10 probability
# distributions (a "probability distribution" is a rule that says how
# likely each value is). This program adds 17 more distributions that
# the app does not have. For each one it can find:
#   P(X <= x)       the chance that X is x or less
#   P(X > x)        the chance that X is more than x
#   P(a <= X <= b)  the chance that X is between a and b
#   the x for a chosen probability (a percentile)
# It draws the curve with the area shaded, and gives the mean (the
# average) and the SD (standard deviation, a measure of spread).
#
# THE THREE FILES
# STATDIST is in three files, and all three must be on the calculator:
#   statdist.py  this file: the answer screen with the picture.
#                START THIS ONE.
#   sdui.py      the list of distributions, the menus and the screen
#                where the numbers are typed
#   sdmath.py    the formulas
# The file sdmath.py explains why there are three files.
#
# KEYS
#   Arrow keys   move the highlight
#   OK or EXE    choose, or go to the next box
#   Backspace    rub out the last character typed
#   Back         stops the program (this is how the NumWorks stops
#                every Python program)
#
# WORDS USED IN THE COMMENTS
#   cdf = cumulative distribution function: P(X <= x).
#   pdf = probability density function: the height of the curve.
#         Areas under the curve are probabilities.
#   parameter = a number that sets the shape of a distribution,
#         such as its center or its spread.
#   count = a distribution of whole numbers 0, 1, 2, ... It is drawn
#         as bars. The Negative binomial is the only count here.

from math import floor, ceil
from kandinsky import fill_rect, draw_string
# The formulas come first, while the calculator's memory is still
# empty (the formulas are the biggest of the three files).
# setp chooses the distribution; cdf, pdf, mom, sup and quan are
# explained in sdmath.py.
from sdmath import setp, cdf, pdf, mom, sup, quan
# The colours, the table, the menus and the typing screen
from sdui import WH, BK, BL, LB, MG, RD, GY, LG, nf, pf, cls, menu, \
    form, fam, names, wait

NB = 16        # the place of the Negative binomial in the table
F = 0          # the place in the table of the distribution in use


def label(s, x, c, no):
  # Write s under the axis, centered on column x and kept on the
  # screen. no = a list of the stretches of the line already written
  # on; the label is left out when it would land on one of them.
  x = min(max(x - 5 * len(s), 0), 320 - 10 * len(s))
  for l, r in no:
    if x < r + 6 and l < x + 10 * len(s) + 6:
      return
  draw_string(s, x, 185, c, WH)
  no.append((x, x + 10 * len(s)))


def picture(sa, sb, marks):
  # Draw the curve (or the bars) and shade the part from sa to sb.
  # marks = the values to mark in red (x, or a and b).
  m, s = mom()
  L, U = sup()
  if m is None or s is None or s == 0:
    # no mean or no SD: show the middle 90% of the distribution
    lo = quan(.05)
    hi = quan(.95)
  else:
    lo = max(L, m - 4 * s)
    hi = min(U, m + 4 * s)
  # widen the picture when a marked value is a little way outside it
  w = hi - lo
  for x in marks:
    if lo - 2 * w < x < lo:
      lo = max(L, x - w / 20)
    if hi < x < hi + 2 * w:
      hi = min(U, x + w / 20)
  Y = 182          # the screen row of the axis
  H = 86           # the height of the picture in dots
  top = 0.         # the greatest height, found before anything is drawn
  if F == NB:
    # a count: one bar for each whole number (at most 150 bars)
    lo = int(max(0, floor(lo)))
    hi = int(max(lo + 4, ceil(hi)))
    n = hi - lo + 1
    nb = min(n, 150)
    bw = 300 // nb
    st = (n - 1) / max(nb - 1, 1)     # whole numbers from bar to bar
    for i in range(nb):
      top = max(top, pdf(lo + int(i * st + .5)))
    if top <= 0:
      top = 1.
    for i in range(nb):
      k = lo + int(i * st + .5)
      h = int(pdf(k) / top * H)
      fill_rect(10 + i * bw, Y - h, max(bw - 1, 1), h,
                BL if sa <= k <= sb else LG)
    # col(k) = the screen column of the middle of the bar for k
    col = lambda k: 10 + bw // 2 + bw * int((k - lo) / st + .5)
  else:
    # a curve: 150 columns, each 2 dots wide
    dx = (hi - lo) / 150
    for i in range(150):
      top = max(top, pdf(lo + (i + .5) * dx))
    # Some curves shoot up without limit at one end. So the top of
    # the picture is never more than 4 times the height of the curve
    # at the median (the value with half the probability below it).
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
      # the outline: join this column's top to the last column's top
      if p is None:
        p = h
      fill_rect(10 + 2 * i, Y - max(h, p), 2, abs(h - p) + 2, BL)
      p = h
    # col(x) = the screen column (10 to 310) for the value x
    col = lambda x: 10 + int(300 * (x - lo) / (hi - lo) + .5)
  fill_rect(10, Y, 301, 1, BK)
  for x in marks:
    if lo <= x <= hi:
      fill_rect(col(x), Y - H, 2, H + 4, RD)
  # The labels under the axis. First the red ones for the marked
  # values: one label is centered under its marker; with two, a goes
  # to the left of its marker and b to the right. Then the gray ones
  # for the two ends of the picture, where there is room.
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
  # Work out the answer, then show the words and the picture.
  # e = the distribution's table line; tl = the question (0 to 3);
  # v = the checked numbers. Returns the answer line.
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


# ---- the program itself --------------------------------------------------

def run():
  global F
  QS = ("P(X <= x)", "P(X > x)", "P(a <= X <= b)",
        "x for a chosen probability")
  st = 0           # what to do next: 0 distribution, 1 question, 2 numbers
  tl = 0           # the question (0 to 3, in the order of QS)
  res = ""         # the last answer line
  while 1:
    if st == 0:
      F = menu("StatDist: choose a distribution", names(), F)
      e = fam(F)
      n = len(e[1])        # how many parameters this distribution has
      # sv = the texts for the typing screen: the parameters, then
      # x, a, b and P
      sv = e[3] + e[4:7] + ["0.95"]
      st = 1
    if st == 1:
      tl = menu(e[0] + ": what to find?", QS, tl)
    # the boxes this question needs: the parameters, then x, or a
    # and b, or P
    if tl == 2:
      tx = sv[:n] + sv[n + 1:n + 3]
    elif tl == 3:
      tx = sv[:n] + sv[n + 3:]
    else:
      tx = sv[:n + 1]
    v = form(F, e, tl, tx)
    # remember what was typed, for the next time round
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


# Start the program. The Back key stops every NumWorks Python program
# by raising "KeyboardInterrupt". Catching it here lets the program
# end quietly, without a list of error lines on the screen.
try:
  run()
except KeyboardInterrupt:
  pass
