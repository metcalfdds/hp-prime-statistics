# CICatcher for the NumWorks, beta 1.
# A Statisticles program by Roger D. Metcalf. A teaching aid:
# not validated for forensic, clinical or legal use. Written
# with AI assistance (Claude, Anthropic). This copy has no
# comments, to save space. The file with comments: cicatcher_nw_beta1.py
from math import sqrt, log, cos, sin, pi
from random import random
from kandinsky import fill_rect, draw_string
from ion import keydown, KEY_DOWN, KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE
from time import sleep
WH = (255, 255, 255)
BK = (0, 0, 0)
BL = (0, 60, 200)
RD = (255, 0, 0)
GR = (0, 140, 60)
MG = (200, 0, 200)
GY = (90, 90, 90)
OR = (255, 69, 0)
DB = (30, 144, 255)
MU = 100.
SD = 10.
NS = 10
LV = (50, 60, 70, 80, 90, 95, 98, 99, 99.9)
TS = (.7027, .8834, 1.0997, 1.3830, 1.8331, 2.2622, 2.8214, 3.2498,
      4.7809)
M = []
E = []
KS = (KEY_DOWN, KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE)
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
def sample():
  s = q = 0.
  for i in range(NS // 2):
    r = sqrt(-2 * log(1 - random()))
    a = 2 * pi * random()
    for z in (r * cos(a), r * sin(a)):
      x = MU + SD * z
      s += x
      q += x * x
  m = s / NS
  v = max(q - NS * m * m, 0.) / (NS - 1)
  return m, sqrt(v / NS)
def new():
  draw_string("Drawing 50 samples...        ", 0, 204, DB, WH)
  del M[:]
  del E[:]
  for i in range(50):
    m, e = sample()
    M.append(m)
    E.append(e)
def caught(L):
  n = 0
  for i in range(50):
    if abs(M[i] - MU) <= TS[L] * E[i]:
      n += 1
  return n
def cm(n):
  s = str(n)
  r = ""
  while len(s) > 3:
    r = "," + s[-3:] + r
    s = s[:-3]
  return s + r
def row(y):
  return min(max(104 - int(2 * (y - MU) + .5), 42), 166)
def draw(L, c, ca, na):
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
  L = 5
  fill_rect(0, 0, 320, 222, WH)
  fill_rect(0, 0, 320, 18, OR)
  draw_string("CICatcher: 95% of what?", 5, 0, WH, OR)
  new()
  c = caught(L)
  ca = c
  na = 50
  while 1:
    draw(L, c, ca, na)
    k = key()
    if k == KEY_DOWN:
      new()
      c = caught(L)
      ca += c
      na += 50
    elif k == KEY_LEFT or k == KEY_RIGHT:
      L = min(max(L + (1 if k == KEY_RIGHT else -1), 0), 8)
      c = caught(L)
      ca = c
      na = 50
    else:
      notes()
try:
  run()
except KeyboardInterrupt:
  pass
