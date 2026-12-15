# StatDist for the NumWorks, beta 1: the menus (used by statdist.py).
# A Statisticles program by Roger D. Metcalf. A teaching aid:
# not validated for forensic, clinical or legal use. Written
# with AI assistance (Claude, Anthropic). This copy has no
# comments, to save space. The file with comments: sdui_nw_beta1.py
from kandinsky import fill_rect, draw_string
from ion import keydown, KEY_UP, KEY_DOWN, KEY_OK, KEY_EXE, \
    KEY_BACKSPACE, KEY_MINUS, KEY_ZERO, KEY_ONE, KEY_TWO, KEY_THREE, \
    KEY_FOUR, KEY_FIVE, KEY_SIX, KEY_SEVEN, KEY_EIGHT, KEY_NINE, \
    KEY_DOT, KEY_EE
from time import sleep
WH = (255, 255, 255)
BK = (0, 0, 0)
BL = (0, 60, 200)
LB = (150, 190, 255)
MG = (200, 0, 200)
RD = (255, 0, 0)
GY = (90, 90, 90)
LG = (225, 228, 235)
DB = (30, 144, 255)
OR = (255, 69, 0)
LO = (255, 240, 220)
T = """Weibull|shape k,scale|pp|2,1|1|0|1|time to re-offence|Shape k, more than 0;Scale, more than 0
Lognormal|mean ln,SD ln|rp|0,1|1|0.5|2|sentence lengths|Mean of ln X;SD of ln X, more than 0
Laplace|center,scale|rp|0,1|0|-1|1|errors of age estimates|Center (the peak);Scale b, more than 0
Burr XII|C,K,S|ppp|2,2,1|1|0.5|2|time to re-arrest|Shape C, more than 0;Shape K, more than 0;Scale S, more than 0
Gumbel (max)|center,scale|rp|0,1|0|-1|2|the worst day of the year|Center (the peak);Scale, more than 0
Pareto|x min,alpha|pp|1,3|2|1|2|few offenders, most of the crime|Smallest value, more than 0;Shape alpha, more than 0
Rayleigh|sigma|p|1.5|2|0|2|distance of a shot from the aim|Scale sigma, more than 0
Logistic|center,scale|rp|0,1|0|-1|1|risk-assessment scores|Center (the peak);Scale s, more than 0
Triangular|min,mode,max|rrr|2,5,12|5|2|5|a guess: min, likeliest, max|Smallest value;Likeliest value;Largest value
Cauchy|center,scale|rp|0,1|1|-1|1|a ratio of errors (no mean!)|Center (the peak);Scale, more than 0
Frechet|alpha,scale s,min m|ppr|3,1,0|1|0|2|the largest losses (extremes)|Shape alpha, more than 0;Scale s, more than 0;Lowest value m
Gompertz|eta,b|pp|0.01,0.085|50|40|60|years lived past age 20|Shape eta, more than 0;Rate b, more than 0
Maxwell|a|p|1|1.5|0|2|3-D miss distance|Scale a, more than 0
Erlang|k,rate|np|3,1|2|0|3|time to the k-th call|Events k: whole, 1 or more;Events per unit of time, > 0
Gamma|shape k,scale|pp|2.5,2|4|0|5|case processing time|Shape k, more than 0;Scale theta, more than 0
Beta|alpha,beta|pp|2,5|0.3|0.1|0.4|clearance rates (from 0 to 1)|alpha, more than 0;beta, more than 0
Neg. binomial|r,p|nu|3,0.4|4|0|4|stops before the r-th arrest|Successes wanted: whole, >= 1;Chance of success, 0 to 1"""
def names():
  return [l[:l.find("|")] for l in T.split("\n")]
def fam(f):
  e = T.split("\n")[f].split("|")
  e[1] = e[1].split(",")
  e[3] = e[3].split(",")
  e[8] = e[8].split(";")
  return e
def nf(v):
  if v == 0:
    return "0"
  a = abs(v)
  if a >= 1e9 or a < 1e-4:
    return "%.3e" % v
  s = ("%.4f" % a).rstrip("0").rstrip(".")
  d = s.find(".")
  if d < 0:
    d = len(s)
  w = s[:d]
  s = s[d:]
  while len(w) > 3:
    s = "," + w[-3:] + s
    w = w[:-3]
  return ("-" if v < 0 else "") + w + s
def pf(p):
  if 0 < p < 5e-5:
    return "< 0.0001"
  if 1 > p > .99995:
    return "> 0.9999"
  return "%.4f" % p
DK = (KEY_ZERO, KEY_ONE, KEY_TWO, KEY_THREE, KEY_FOUR, KEY_FIVE,
      KEY_SIX, KEY_SEVEN, KEY_EIGHT, KEY_NINE, KEY_DOT, KEY_EE)
DC = "0123456789.e"
KS = (KEY_UP, KEY_DOWN, KEY_OK, KEY_EXE, KEY_BACKSPACE, KEY_MINUS) + DK
def key():
  d = 1
  while d:
    d = 0
    for k in KS:
      if keydown(k):
        d = 1
  while 1:
    for k in KS:
      if keydown(k):
        return k
    sleep(.02)
def wait():
  while key() not in (KEY_OK, KEY_EXE):
    pass
def cls(t, f):
  fill_rect(0, 0, 320, 222, WH)
  fill_rect(0, 0, 320, 18, OR)
  draw_string(t, 5, 0, WH, OR)
  draw_string(f, 0, 204, DB, WH)
def menu(t, it, s):
  n = len(it)
  top = 0
  cls(t, "Arrows = move, OK = choose")
  while 1:
    if s < top:
      top = s
    if s > top + 9:
      top = s - 9
    for r in range(min(n, 10)):
      i = top + r
      y = 21 + 18 * r
      c, b = (WH, BL) if i == s else (BK, WH)
      fill_rect(0, y, 320, 18, b)
      draw_string(it[i], 10, y, c, b)
      if r == 0 and top > 0:
        draw_string("^", 305, y, c, b)
      if r == 9 and i < n - 1:
        draw_string("v", 305, y, c, b)
    k = key()
    if k == KEY_UP:
      s = (s - 1) % n
    elif k == KEY_DOWN:
      s = (s + 1) % n
    elif k == KEY_OK or k == KEY_EXE:
      return s
def check(f, e, tl, v):
  n = len(e[1])
  for i in range(n):
    c = e[2][i]
    x = v[i]
    if c != "r" and x <= 0:
      return e[1][i] + " must be more than 0"
    if c == "n" and x != int(x):
      return e[1][i] + " must be a whole number"
    if c == "u" and x >= 1:
      return e[1][i] + " must be less than 1"
  if f == 8 and not (v[0] <= v[1] <= v[2] and v[0] < v[2]):
    return "Need min <= mode <= max"
  if tl == 2 and v[n] > v[n + 1]:
    return "a must not be more than b"
  if tl == 3 and not 0 < v[n] < 1:
    return "P must be between 0 and 1"
  return ""
def form(f, e, tl, tx):
  lab = e[1]
  hlp = e[8]
  if tl == 2:
    lab = lab + ["a", "b"]
    hlp = hlp + ["Lower end of the range", "Upper end of the range"]
  elif tl == 3:
    lab = lab + ["P"]
    hlp = hlp + ["A probability between 0 and 1"]
  else:
    lab = lab + ["k" if f == 16 else "x"]
    hlp = hlp + ["The value asked about"]
  n = len(lab)
  cls(e[0], "Type a number, OK = next")
  draw_string("Used for:", 5, 22, GY, WH)
  draw_string(e[7], 0, 40, GY, WH)
  s = 0
  new = 1
  msg = ""
  while 1:
    for i in range(n):
      y = 66 + 20 * i
      fill_rect(0, y, 320, 18, WH)
      draw_string(lab[i] + " =", 5, y, BK, WH)
      if i == s:
        draw_string(" " + tx[i] + "_", 110, y, BK, LO)
      else:
        draw_string(" " + tx[i], 110, y, BK, WH)
    fill_rect(0, 168, 320, 36, WH)
    draw_string(msg, 0, 168, RD, WH)
    draw_string(hlp[s], 0, 186, GY, WH)
    k = key()
    msg = ""
    t = tx[s]
    if k in DK:
      if new:
        t = ""
      if len(t) < 14:
        t += DC[DK.index(k)]
      new = 0
    elif k == KEY_MINUS:
      if new or t == "":
        t = "-"
      elif t[-1] == "e":
        t += "-"
      elif t[0] == "-":
        t = t[1:]
      else:
        t = "-" + t
      new = 0
    elif k == KEY_BACKSPACE:
      t = "" if new else t[:-1]
      new = 0
    tx[s] = t
    if k == KEY_UP and s > 0:
      s -= 1
      new = 1
    elif k == KEY_DOWN and s < n - 1:
      s += 1
      new = 1
    elif k == KEY_OK or k == KEY_EXE:
      if s < n - 1:
        s += 1
        new = 1
      else:
        v = []
        for i in range(n):
          try:
            v.append(float(tx[i]))
          except:
            msg = lab[i] + " is not a number"
            s = i
            break
        if not msg:
          msg = check(f, e, tl, v)
        if not msg:
          draw_string("Working it out...", 0, 168, MG, WH)
          return v
