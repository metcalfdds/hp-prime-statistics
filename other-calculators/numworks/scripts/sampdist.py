# SampDist for the NumWorks, beta 1.
# A Statisticles program by Roger D. Metcalf. A teaching aid:
# not validated for forensic, clinical or legal use. Written
# with AI assistance (Claude, Anthropic). This copy has no
# comments, to save space. The file with comments: sampdist_nw_beta1.py
from math import sqrt, exp
from kandinsky import fill_rect, draw_string
from ion import keydown, KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE
from time import sleep
WH = (255, 255, 255)
BK = (0, 0, 0)
BL = (0, 60, 200)
LB = (150, 190, 255)
GY = (90, 90, 90)
LG = (225, 228, 235)
RD = (255, 0, 0)
MG = (200, 0, 200)
OR = (255, 69, 0)
DB = (30, 144, 255)
MU = 100
SD = 15
NL = (1, 4, 9, 16, 25, 36, 49, 64, 100)
KS = (KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE)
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
def nf(v):
  return ("%.2f" % v).rstrip("0").rstrip(".")
def col(v):
  return 10 + int((v - 52) * 300 / 96 + .5)
def work(n):
  r = int(sqrt(n) + .5)
  se = SD / r
  return r, se, MU - 1.96 * se, MU + 1.96 * se
def draw(n):
  r, se, lo, hi = work(n)
  Y = 146
  H = 100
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
    fill_rect(x, Y - max(h0, p0), 2, abs(h0 - p0) + 2, GY)
    fill_rect(x, Y - max(h1, p1), 2, abs(h1 - p1) + 2, BL)
    p0 = h0
    p1 = h1
  fill_rect(10, Y, 301, 1, BK)
  for v in (70, 100, 130):
    fill_rect(col(v), Y, 1, 4, BK)
    draw_string(str(v), col(v) - 5 * len(str(v)), 149, GY, WH)
  fill_rect(col(lo), Y - 8, 2, 12, RD)
  fill_rect(col(hi), Y - 8, 2, 12, RD)
  draw_string("SD of sample means = " + str(SD) + "/" + str(r) + " = "
              + nf(se), 0, 168, BL, WH)
  draw_string("95%% of means: %.1f to %.1f" % (lo, hi), 0, 186, MG, WH)
  draw_string("Left/Right = n, OK = notes", 0, 204, DB, WH)
def notes():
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
  i = 4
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
try:
  run()
except KeyboardInterrupt:
  pass
