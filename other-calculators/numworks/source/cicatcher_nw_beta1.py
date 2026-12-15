# CICATCHER for the NumWorks, beta 1 (5 December 2026)
# A Statisticles program by Roger D. Metcalf, DDS, JD, DFSc.
#
# DISCLAIMER: a teaching and demonstration aid. Not validated for
# forensic, clinical or legal use; do not rely on its results for
# legal purposes.
#
# Written with AI assistance. The concept, direction, decisions and all
# hardware testing are Roger D. Metcalf's; the code, drafting and
# source-checking were done with Claude Fable 5.2 (Anthropic),
# December 2026.
#
# THE ONE IDEA
# "95% confident" - 95% of what? A confidence interval is a range of
# values worked out from one sample. A 95% confidence level means
# that, of all the intervals made this way from sample after sample,
# 95 in 100 catch the true mean. Any one interval either catches the
# true mean or misses it.
#
# THE PICTURE
# The program draws 50 samples of 10 values each from a population
# whose true mean is 100 (the standard deviation is 10). Each sample
# gives one interval, drawn as an upright line. The green line
# across the screen is the true mean.
#   blue line   the interval catches the true mean
#   red line    the interval misses the true mean
# The small white mark on each line is the mean of that sample.
#
# KEYS
#   Left, Right    a lower or a higher confidence level. The same 50
#                  samples are kept, so the lines only get shorter
#                  or longer.
#   Down           50 new samples
#   OK or EXE      show the notes page
#   Back           stops the program

from math import sqrt, log, cos, sin, pi
from random import random
from kandinsky import fill_rect, draw_string
from ion import keydown, KEY_DOWN, KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE
from time import sleep

# ---- colours: (red, green, blue), each from 0 to 255 -------------------
WH = (255, 255, 255)   # white
BK = (0, 0, 0)         # black
BL = (0, 60, 200)      # blue: an interval that catches the true mean
RD = (255, 0, 0)       # red: an interval that misses the true mean
GR = (0, 140, 60)      # green: the true mean
MG = (200, 0, 200)     # magenta: the count over all the samples so far
GY = (90, 90, 90)      # gray: the lines about the HP Prime
OR = (255, 69, 0)      # orange: the title bar
DB = (30, 144, 255)    # dodger blue: the bottom line of the screen

MU = 100.              # the true mean of the population
SD = 10.               # the standard deviation of the population
NS = 10                # how many values are in each sample
# LV = the confidence levels that Left and Right step through, in
# percent. TS = for each level, the number of standard errors that
# the interval reaches on each side of the sample mean. (These are
# the critical values of Student's t for 9 degrees of freedom,
# because each sample has 10 values and 10 - 1 = 9.)
LV = (50, 60, 70, 80, 90, 95, 98, 99, 99.9)
TS = (.7027, .8834, 1.0997, 1.3830, 1.8331, 2.2622, 2.8214, 3.2498,
      4.7809)
M = []                 # the mean of each of the 50 samples
E = []                 # the standard error of each of the 50 samples
KS = (KEY_DOWN, KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE)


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


def sample():
  # Draw one sample of NS values from the normal population and
  # return its mean and its standard error. Two normal values come
  # from each pair of random numbers (the Box-Muller method).
  s = q = 0.
  for i in range(NS // 2):
    r = sqrt(-2 * log(1 - random()))
    a = 2 * pi * random()
    for z in (r * cos(a), r * sin(a)):
      x = MU + SD * z
      s += x
      q += x * x
  m = s / NS
  # the sample's own standard deviation, with (n - 1) underneath;
  # the standard error is that standard deviation over root n
  v = max(q - NS * m * m, 0.) / (NS - 1)
  return m, sqrt(v / NS)


def new():
  # 50 new samples
  draw_string("Drawing 50 samples...        ", 0, 204, DB, WH)
  del M[:]
  del E[:]
  for i in range(50):
    m, e = sample()
    M.append(m)
    E.append(e)


def caught(L):
  # How many of the 50 intervals catch the true mean at level L
  n = 0
  for i in range(50):
    if abs(M[i] - MU) <= TS[L] * E[i]:
      n += 1
  return n


def cm(n):
  # A count as text, with commas: 12500 -> "12,500"
  s = str(n)
  r = ""
  while len(s) > 3:
    r = "," + s[-3:] + r
    s = s[:-3]
  return s + r


def row(y):
  # The screen row for the value y: 2 dots for each unit, the true
  # mean at row 104, kept inside the picture (rows 42 to 166)
  return min(max(104 - int(2 * (y - MU) + .5), 42), 166)


def draw(L, c, ca, na):
  # L = the level (its place in LV), c = how many of these 50 caught
  # the true mean, ca of na = how many caught it over all the samples
  # so far at this level
  t = "< " + ("%g" % LV[L]) + "% >"
  fill_rect(0, 20, 320, 18, BL)
  draw_string("Confidence level:", 5, 20, WH, BL)
  draw_string(t, 315 - 10 * len(t), 20, WH, BL)
  fill_rect(0, 40, 320, 164, WH)
  fill_rect(0, 104, 320, 2, GR)
  for i in range(50):
    h = TS[L] * E[i]
    a = row(M[i] + h)
    b = row(M[i] - h)
    x = 10 + 6 * i
    fill_rect(x, a, 4, b - a + 1, BL if abs(M[i] - MU) <= h else RD)
    fill_rect(x, row(M[i]), 4, 2, WH)
  draw_string("These 50: " + str(c) + " caught the mean", 0, 168, BK, WH)
  draw_string("All so far: " + cm(ca) + " of " + cm(na) + " = "
              + ("%.1f" % (100 * ca / na)) + "%", 0, 186, MG, WH)
  draw_string("Down = new samples, OK = notes", 0, 204, DB, WH)


def notes():
  # A page of words: what the picture shows, and what the HP Prime's
  # CICatcher adds
  fill_rect(0, 18, 320, 204, WH)
  t = ("Each line is the confidence",
       "interval from one sample of 10",
       "values. The true mean is 100.",
       "Blue lines catch the true mean.",
       "Red lines miss the true mean.",
       "A 95% level means that, in the",
       "long run, 95 of 100 intervals",
       "catch the true mean.",
       "On the HP Prime's CICatcher, a",
       "finger drags the level.")
  for i in range(10):
    c = BL if i == 3 else (RD if i == 4 else (GY if i > 7 else BK))
    draw_string(t[i], 0, 20 + 18 * i, c, WH)
  draw_string("Any key = back to the picture", 0, 204, DB, WH)
  key()


def run():
  L = 5            # the level: its place in LV (5 is 95%)
  fill_rect(0, 0, 320, 222, WH)
  fill_rect(0, 0, 320, 18, OR)
  draw_string("CICatcher: 95% of what?", 5, 0, WH, OR)
  new()
  c = caught(L)
  ca = c           # caught over all the samples so far at this level
  na = 50          # the number of samples so far at this level
  while 1:
    draw(L, c, ca, na)
    k = key()
    if k == KEY_DOWN:
      new()
      c = caught(L)
      ca += c
      na += 50
    elif k == KEY_LEFT or k == KEY_RIGHT:
      # a new level: keep the samples, and start the count again
      L = min(max(L + (1 if k == KEY_RIGHT else -1), 0), 8)
      c = caught(L)
      ca = c
      na = 50
    else:
      notes()


# Start the program. The Back key stops every NumWorks Python program
# by raising "KeyboardInterrupt". Catching it here lets the program
# end quietly, without a list of error lines on the screen.
try:
  run()
except KeyboardInterrupt:
  pass
