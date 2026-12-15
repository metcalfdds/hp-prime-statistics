# SDUI for the NumWorks, beta 1 (3 December 2026)
# The menus and the typing screen of the program STATDIST.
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
# STATDIST is in three files, and all three must be on the calculator:
#   statdist.py  the answer screen with the picture. START THIS ONE.
#   sdui.py      this file: the list of distributions, the menus and
#                the screen where the numbers are typed
#   sdmath.py    the formulas
# The file sdmath.py explains why there are three files.

from kandinsky import fill_rect, draw_string
from ion import keydown, KEY_UP, KEY_DOWN, KEY_OK, KEY_EXE, \
    KEY_BACKSPACE, KEY_MINUS, KEY_ZERO, KEY_ONE, KEY_TWO, KEY_THREE, \
    KEY_FOUR, KEY_FIVE, KEY_SIX, KEY_SEVEN, KEY_EIGHT, KEY_NINE, \
    KEY_DOT, KEY_EE
from time import sleep

# ---- colours: (red, green, blue), each from 0 to 255 -------------------
WH = (255, 255, 255)   # white
BK = (0, 0, 0)         # black
BL = (0, 60, 200)      # blue: the curve, and the highlighted line
LB = (150, 190, 255)   # light blue: the shaded area
MG = (200, 0, 200)     # magenta: the answer
RD = (255, 0, 0)       # red: the markers at x, a and b
GY = (90, 90, 90)      # gray: labels
LG = (225, 228, 235)   # light gray: bars that are not counted
DB = (30, 144, 255)    # dodger blue: the bottom line of each screen
OR = (255, 69, 0)      # orange: the title bar
LO = (255, 240, 220)   # light orange: the box being typed in

# ---- the table of distributions -----------------------------------------
# One line for each distribution. The parts of a line are separated
# by "|":
#   name | labels of the parameters | what each parameter may be |
#   starting parameters | starting x | starting a | starting b |
#   a typical use | a help line for each parameter
# "What each parameter may be" has one letter for each parameter:
#   r = any number      p = more than 0
#   n = a whole number, 1 or more      u = between 0 and 1
# The table is one long text because that takes the least of the
# calculator's memory. The function fam (below) cuts out one line.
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
  # The list of the 17 names, for the first menu
  return [l[:l.find("|")] for l in T.split("\n")]


def fam(f):
  # The table line of distribution number f (0 to 16), cut into its
  # parts: [name, [labels], letters, [starting parameters], x, a, b,
  # use, [help lines]]. The numbers stay as text, ready for the
  # typing screen.
  e = T.split("\n")[f].split("|")
  e[1] = e[1].split(",")
  e[3] = e[3].split(",")
  e[8] = e[8].split(";")
  return e


# ---- numbers as text -----------------------------------------------------

def nf(v):
  # A number as text: up to 4 decimals, no zeros on the end, commas
  # in big numbers ("12345.5" becomes "12,345.5"). Very big and very
  # small numbers use powers of 10.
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
  # A probability as text, with 4 decimals
  if 0 < p < 5e-5:
    return "< 0.0001"
  if 1 > p > .99995:
    return "> 0.9999"
  return "%.4f" % p


# ---- keys ----------------------------------------------------------------
# DK = the keys that type a character; DC = the character each types
DK = (KEY_ZERO, KEY_ONE, KEY_TWO, KEY_THREE, KEY_FOUR, KEY_FIVE,
      KEY_SIX, KEY_SEVEN, KEY_EIGHT, KEY_NINE, KEY_DOT, KEY_EE)
DC = "0123456789.e"
# KS = every key the program listens to
KS = (KEY_UP, KEY_DOWN, KEY_OK, KEY_EXE, KEY_BACKSPACE, KEY_MINUS) + DK


def key():
  # Wait until every key is up, then wait for one key and return it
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
  # Wait for the OK key or the EXE key
  while key() not in (KEY_OK, KEY_EXE):
    pass


# ---- screens -------------------------------------------------------------

def cls(t, f):
  # Clear the screen; t = the title at the top, f = the bottom line
  fill_rect(0, 0, 320, 222, WH)
  fill_rect(0, 0, 320, 18, OR)
  draw_string(t, 5, 0, WH, OR)
  draw_string(f, 0, 204, DB, WH)


def menu(t, it, s):
  # Show a list; the arrow keys move the highlight; OK chooses.
  # t = title, it = the list of lines, s = the line highlighted first.
  # Returns the place of the chosen line (0 for the first line).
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
      # a small arrow on the right when the list goes on past the
      # top or the bottom of the screen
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
  # Look at the numbers typed in. Returns "" when they are all right,
  # or a line that says what is wrong. f = the distribution's number,
  # e = its table line, tl = the question (0 to 3), v = the
  # parameters followed by the question's own numbers.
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
  # The screen where the numbers are typed. f = the distribution's
  # number, e = its table line, tl = the question (0 to 3), tx = the
  # list of numbers as text (changed in place). Returns the list of
  # numbers once they have passed the check.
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
  s = 0            # the box being typed in
  new = 1          # 1 = the next digit replaces what is in the box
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
      # a digit, the decimal point, or the "times 10 to the" key
      if new:
        t = ""
      if len(t) < 14:
        t += DC[DK.index(k)]
      new = 0
    elif k == KEY_MINUS:
      # the minus key: start a negative number, or change the sign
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
        # the last box: turn every text into a number and check them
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
