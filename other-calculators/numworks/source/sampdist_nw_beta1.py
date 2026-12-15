# SAMPDIST for the NumWorks, beta 1 (5 December 2026)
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
# The mean of a sample varies less than single values do. The bigger
# the sample, the less its mean varies. The standard deviation of
# the sample means is called the standard error, and it is the
# standard deviation of the population divided by the square root of
# n, the number of values in each sample.
#
# THE PICTURE
# The population is normal, with a mean of 100 and a standard
# deviation (SD) of 15.
#   gray curve    single values from the population
#   blue curve    the means of samples of n values
#   light blue    the middle 95% of the sample means
#   red marks     the two ends of that middle 95%
# Each curve is drawn as tall as the picture, so that the widths are
# easy to compare. (Drawn to the same scale, the blue curve would be
# root n times as tall as the gray curve.)
#
# KEYS
#   Left, Right    a smaller or a larger sample size n
#   OK or EXE      show the notes page
#   Back           stops the program

from math import sqrt, exp
from kandinsky import fill_rect, draw_string
from ion import keydown, KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE
from time import sleep

# ---- colours: (red, green, blue), each from 0 to 255 -------------------
WH = (255, 255, 255)   # white
BK = (0, 0, 0)         # black
BL = (0, 60, 200)      # blue: the curve of the sample means
LB = (150, 190, 255)   # light blue: the middle 95% of the sample means
GY = (90, 90, 90)      # gray: the outline of the population's curve
LG = (225, 228, 235)   # light gray: the inside of that curve
RD = (255, 0, 0)       # red: the ends of the middle 95%
MG = (200, 0, 200)     # magenta: the second answer line
OR = (255, 69, 0)      # orange: the title bar
DB = (30, 144, 255)    # dodger blue: the bottom line of the screen

MU = 100               # the mean of the population
SD = 15                # the standard deviation of the population
# the sample sizes that Left and Right step through; each one has a
# whole-number square root, so the arithmetic on the screen is easy
NL = (1, 4, 9, 16, 25, 36, 49, 64, 100)
KS = (KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE)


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


def nf(v):
  # A number as text with up to 2 decimals and no zeros on the end:
  # 3.0 -> "3", 2.142857 -> "2.14"
  return ("%.2f" % v).rstrip("0").rstrip(".")


def col(v):
  # The screen column for the value v: 52 is at column 10, and each
  # unit is 300/96 dots wide (the picture runs from 52 to 148)
  return 10 + int((v - 52) * 300 / 96 + .5)


def work(n):
  # For samples of n values, returns: the square root of n (a whole
  # number), the standard error, and the two ends of the middle 95%
  # of the sample means (the mean plus and minus 1.96 standard errors)
  r = int(sqrt(n) + .5)
  se = SD / r
  return r, se, MU - 1.96 * se, MU + 1.96 * se


def draw(n):
  # The two curves and the two answer lines for samples of n values
  r, se, lo, hi = work(n)
  Y = 146          # the screen row of the axis
  H = 100          # the height of the picture in dots
  t = "< " + str(n) + " >"
  fill_rect(0, 20, 320, 18, BL)
  draw_string("Sample size n:", 5, 20, WH, BL)
  draw_string(t, 315 - 10 * len(t), 20, WH, BL)
  fill_rect(0, 40, 320, 182, WH)
  p0 = p1 = 0
  for i in range(150):
    x = 10 + 2 * i
    v = 52 + (i + .5) * 96 / 150
    h0 = int(H * exp(-((v - MU) / SD) ** 2 / 2))
    h1 = int(H * exp(-((v - MU) / se) ** 2 / 2))
    fill_rect(x, Y - h0, 2, h0, LG)
    if lo <= v <= hi:
      fill_rect(x, Y - h1, 2, h1, LB)
    # the outlines: join each column's top to the last column's top
    fill_rect(x, Y - max(h0, p0), 2, abs(h0 - p0) + 2, GY)
    fill_rect(x, Y - max(h1, p1), 2, abs(h1 - p1) + 2, BL)
    p0 = h0
    p1 = h1
  fill_rect(10, Y, 301, 1, BK)
  # the scale under the axis: a small tick and a number at 70, 100
  # and 130
  for v in (70, 100, 130):
    fill_rect(col(v), Y, 1, 4, BK)
    draw_string(str(v), col(v) - 5 * len(str(v)), 149, GY, WH)
  # red marks at the two ends of the middle 95%
  fill_rect(col(lo), Y - 8, 2, 12, RD)
  fill_rect(col(hi), Y - 8, 2, 12, RD)
  draw_string("SD of sample means = " + str(SD) + "/" + str(r) + " = "
              + nf(se), 0, 168, BL, WH)
  draw_string("95%% of means: %.1f to %.1f" % (lo, hi), 0, 186, MG, WH)
  draw_string("Left/Right = n, OK = notes", 0, 204, DB, WH)


def notes():
  # A page of words: what the picture shows, and what the HP Prime's
  # SampDist adds
  fill_rect(0, 18, 320, 204, WH)
  t = ("Gray: single values from the",
       "population (mean 100, SD 15).",
       "Blue: the means of samples of",
       "n values. The means vary less",
       "than single values do.",
       "The SD of the sample means is",
       "the standard error: the SD of",
       "the population over root n.",
       "HP Prime: watch 40 real sample",
       "means drop onto the axis.")
  for i in range(10):
    c = (GY, GY, BL, BL, BL, BK, BK, BK, GY, GY)[i]
    draw_string(t[i], 0, 20 + 18 * i, c, WH)
  draw_string("Any key = back to the picture", 0, 204, DB, WH)
  key()


def run():
  i = 4            # the place of n in NL (4 is n = 25)
  fill_rect(0, 0, 320, 222, WH)
  fill_rect(0, 0, 320, 18, OR)
  draw_string("SampDist: means of samples", 5, 0, WH, OR)
  while 1:
    draw(NL[i])
    k = key()
    if k == KEY_LEFT:
      i = max(i - 1, 0)
    elif k == KEY_RIGHT:
      i = min(i + 1, 8)
    else:
      notes()


# Start the program. The Back key stops every NumWorks Python program
# by raising "KeyboardInterrupt". Catching it here lets the program
# end quietly, without a list of error lines on the screen.
try:
  run()
except KeyboardInterrupt:
  pass
