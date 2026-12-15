# POWERVIZ for the NumWorks, beta 1 (5 December 2026)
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
# The power of a test is the chance that the test catches a change
# that is really there. Power grows when the change is bigger, when
# the sample is bigger, and when more false alarms are allowed.
#
# THE TEST
# A claim says that the mean of a population is 100. (Statisticians
# call the claim being tested the null hypothesis, H0.) The standard
# deviation of the population is 10. A sample of n values is taken,
# and the test asks: is the sample mean so far above 100 that the
# claim should be rejected?
#
# THE PICTURE
#   gray curve    where sample means fall when the claim is true
#   blue curve    where sample means fall for the true mean you set
#   black line    the cut-off: a sample mean to the right of the
#                 line rejects the claim
#   red area      alpha: the chance of a false alarm (rejecting the
#                 claim when the claim is true)
#   green area    power: the chance of catching the real change
#   orange area   beta: the chance of missing the real change
# Power and beta always add up to 100%.
#
# KEYS
#   Up, Down       choose one of the three numbers
#   Left, Right    make the chosen number smaller or larger
#   OK or EXE      show the notes page
#   Back           stops the program

from math import sqrt, exp, erfc
from kandinsky import fill_rect, draw_string
from ion import keydown, KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT, \
    KEY_OK, KEY_EXE
from time import sleep

# ---- colours: (red, green, blue), each from 0 to 255 -------------------
WH = (255, 255, 255)   # white
BK = (0, 0, 0)         # black
BL = (0, 60, 200)      # blue: the curve for the true mean
GY = (90, 90, 90)      # gray: the curve for the claim
RD = (255, 0, 0)       # red: alpha
GR = (0, 140, 60)      # green: power
OR = (255, 69, 0)      # orange: the title bar
LO = (255, 190, 120)   # light orange: beta
DB = (30, 144, 255)    # dodger blue: the bottom line of the screen

M0 = 100.              # the mean that the claim gives
SD = 10.               # the standard deviation of the population
# the values that Left and Right step through
NL = (4, 9, 16, 25, 36, 49, 64, 100)     # the sample size n
AL = (10, 5, 1, .1)                      # alpha, in percent
# ZA = for each alpha, how many standard errors above 100 the cut-off
# stands (the value that a standard normal curve has that percent of
# its area above)
ZA = (1.2816, 1.6449, 2.3263, 3.0902)
LAB = ("True mean (claim: 100):", "Sample size n:",
       "Alpha (false alarms):")
# S = the three settings: the true mean, the place of n in NL, and
# the place of alpha in AL. The starting example: the true mean is
# 105, n is 25 and alpha is 5%.
S = [105, 3, 1]
KS = (KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE)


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


def power():
  # Returns the standard error, the cut-off, and the power (from 0
  # to 1). The standard error is the standard deviation of sample
  # means: the population's standard deviation over root n.
  se = SD / sqrt(NL[S[1]])
  c = M0 + ZA[S[2]] * se
  # the area of the blue curve to the right of the cut-off
  return se, c, erfc((c - S[0]) / se / 1.4142135623731) / 2


def pt(p):
  # A percent as text for the answer lines: " = 80.4%". A value that
  # would round to 100.0% or to 0.0% is given as " > 99.9%" or
  # " < 0.1%", because neither is ever exactly reached.
  if p >= 99.95:
    return " > 99.9%"
  if p < .05:
    return " < 0.1%"
  return " = %.1f%%" % p


def rows(s):
  # The three numbers at the top; s = the chosen one (0, 1 or 2)
  for i in range(3):
    y = 20 + 18 * i
    c, b = (WH, BL) if i == s else (BK, WH)
    t = (str(S[0]), str(NL[S[1]]), ("%g" % AL[S[2]]) + "%")[i]
    fill_rect(0, y, 320, 18, b)
    draw_string(LAB[i], 5, y, c, b)
    draw_string(t, 315 - 10 * len(t), y, c, b)


def col(v):
  # The screen column for the value v: 88 is at column 10, and each
  # unit is 300/36 dots wide
  return 10 + int((v - 88) * 300 / 36 + .5)


def draw():
  # The two curves, the three areas, and the two answer lines
  se, c, pw = power()
  Y = 165          # the screen row of the axis
  H = 68           # the height of the picture in dots
  fill_rect(0, 74, 320, 130, WH)
  # the two means, written above their curves: the claim's mean to
  # the left of its peak, the true mean to the right of its peak
  draw_string("100", col(M0) - 32, 76, GY, WH)
  draw_string(str(S[0]), col(S[0]) + 4, 76, BL, WH)
  p0 = p1 = 0
  for i in range(150):
    x = 10 + 2 * i
    v = 88 + (i + .5) * 36 / 150
    h0 = int(H * exp(-((v - M0) / se) ** 2 / 2))
    h1 = int(H * exp(-((v - S[0]) / se) ** 2 / 2))
    if v > c:
      # right of the cut-off: power (green) under the blue curve and
      # alpha (red) under the gray curve; the taller one goes first
      if h1 >= h0:
        fill_rect(x, Y - h1, 2, h1, GR)
        fill_rect(x, Y - h0, 2, h0, RD)
      else:
        fill_rect(x, Y - h0, 2, h0, RD)
        fill_rect(x, Y - h1, 2, h1, GR)
    elif S[0] > M0:
      # left of the cut-off: beta (orange) under the blue curve.
      # (When the true mean is 100, the claim is true, there is no
      # change to miss, and nothing is shaded here.)
      fill_rect(x, Y - h1, 2, h1, LO)
    # the outlines: join each column's top to the last column's top
    fill_rect(x, Y - max(h0, p0), 2, abs(h0 - p0) + 2, GY)
    fill_rect(x, Y - max(h1, p1), 2, abs(h1 - p1) + 2, BL)
    p0 = h0
    p1 = h1
  fill_rect(10, Y, 301, 1, BK)
  fill_rect(col(c), Y - H - 4, 2, H + 6, BK)
  if S[0] > M0:
    draw_string("Power" + pt(100 * pw) + " (green)", 0, 168, GR, WH)
    draw_string("Beta" + pt(100 - 100 * pw) + " (orange): a miss",
                0, 186, OR, WH)
  else:
    # the true mean is 100: every rejection is a false alarm
    draw_string("The claim is true: no change.", 0, 168, BK, WH)
    draw_string("False alarms (red)" + pt(100 * pw), 0, 186, RD, WH)


def notes():
  # A page of words: what the picture shows, and what the HP Prime's
  # PowerViz adds
  fill_rect(0, 18, 320, 204, WH)
  t = ("Gray curve: sample means if the",
       "claim (the mean is 100) is true.",
       "Blue curve: sample means for",
       "the true mean that you set.",
       "Right of the black line, the",
       "test rejects the claim.",
       "Red = alpha: a false alarm.",
       "Green = power: a real change is",
       "caught. Orange = beta: missed.",
       "HP Prime: drag the curve itself.")
  for i in range(10):
    c = (GY, GY, BL, BL, BK, BK, RD, GR, GR, GY)[i]
    draw_string(t[i], 0, 20 + 18 * i, c, WH)
  draw_string("Any key = back to the picture", 0, 204, DB, WH)
  key()
  fill_rect(0, 18, 320, 204, WH)


def run():
  s = 0            # the chosen number: 0, 1 or 2
  fill_rect(0, 0, 320, 222, WH)
  fill_rect(0, 0, 320, 18, OR)
  draw_string("PowerViz: the power of a test", 5, 0, WH, OR)
  while 1:
    rows(s)
    draw()
    draw_string("Arrows = change, OK = notes", 0, 204, DB, WH)
    k = key()
    if k == KEY_UP:
      s = (s - 1) % 3
    elif k == KEY_DOWN:
      s = (s + 1) % 3
    elif k == KEY_LEFT or k == KEY_RIGHT:
      d = 1 if k == KEY_RIGHT else -1
      if s == 0:
        # the true mean: from 100 to 112
        S[0] = min(max(S[0] + d, 100), 112)
      elif s == 1:
        S[1] = min(max(S[1] + d, 0), 7)
      else:
        # Right gives a larger alpha, and AL runs from large to small
        S[2] = min(max(S[2] - d, 0), 3)
    else:
      notes()


# Start the program. The Back key stops every NumWorks Python program
# by raising "KeyboardInterrupt". Catching it here lets the program
# end quietly, without a list of error lines on the screen.
try:
  run()
except KeyboardInterrupt:
  pass
