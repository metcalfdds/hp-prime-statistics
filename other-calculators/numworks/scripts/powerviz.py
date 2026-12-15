# PowerViz for the NumWorks, beta 1.
# A Statisticles program by Roger D. Metcalf. A teaching aid:
# not validated for forensic, clinical or legal use. Written
# with AI assistance (Claude, Anthropic). This copy has no
# comments, to save space. The file with comments: powerviz_nw_beta1.py
from math import sqrt, exp, erfc
from kandinsky import fill_rect, draw_string
from ion import keydown, KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT, \
    KEY_OK, KEY_EXE
from time import sleep
WH = (255, 255, 255)
BK = (0, 0, 0)
BL = (0, 60, 200)
GY = (90, 90, 90)
RD = (255, 0, 0)
GR = (0, 140, 60)
OR = (255, 69, 0)
LO = (255, 190, 120)
DB = (30, 144, 255)
M0 = 100.
SD = 10.
NL = (4, 9, 16, 25, 36, 49, 64, 100)
AL = (10, 5, 1, .1)
ZA = (1.2816, 1.6449, 2.3263, 3.0902)
LAB = ("True mean (claim: 100):", "Sample size n:",
       "Alpha (false alarms):")
S = [105, 3, 1]
KS = (KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE)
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
def power():
  se = SD / sqrt(NL[S[1]])
  c = M0 + ZA[S[2]] * se
  return se, c, erfc((c - S[0]) / se / 1.4142135623731) / 2
def pt(p):
  if p >= 99.95:
    return " > 99.9%"
  if p < .05:
    return " < 0.1%"
  return " = %.1f%%" % p
def rows(s):
  for i in range(3):
    y = 20 + 18 * i
    c, b = (WH, BL) if i == s else (BK, WH)
    t = (str(S[0]), str(NL[S[1]]), ("%g" % AL[S[2]]) + "%")[i]
    fill_rect(0, y, 320, 18, b)
    draw_string(LAB[i], 5, y, c, b)
    draw_string(t, 315 - 10 * len(t), y, c, b)
def col(v):
  return 10 + int((v - 88) * 300 / 36 + .5)
def draw():
  se, c, pw = power()
  Y = 165
  H = 68
  fill_rect(0, 74, 320, 130, WH)
  draw_string("100", col(M0) - 32, 76, GY, WH)
  draw_string(str(S[0]), col(S[0]) + 4, 76, BL, WH)
  p0 = p1 = 0
  for i in range(150):
    x = 10 + 2 * i
    v = 88 + (i + .5) * 36 / 150
    h0 = int(H * exp(-((v - M0) / se) ** 2 / 2))
    h1 = int(H * exp(-((v - S[0]) / se) ** 2 / 2))
    if v > c:
      if h1 >= h0:
        fill_rect(x, Y - h1, 2, h1, GR)
        fill_rect(x, Y - h0, 2, h0, RD)
      else:
        fill_rect(x, Y - h0, 2, h0, RD)
        fill_rect(x, Y - h1, 2, h1, GR)
    elif S[0] > M0:
      fill_rect(x, Y - h1, 2, h1, LO)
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
    draw_string("The claim is true: no change.", 0, 168, BK, WH)
    draw_string("False alarms (red)" + pt(100 * pw), 0, 186, RD, WH)
def notes():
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
  s = 0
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
        S[0] = min(max(S[0] + d, 100), 112)
      elif s == 1:
        S[1] = min(max(S[1] + d, 0), 7)
      else:
        S[2] = min(max(S[2] - d, 0), 3)
    else:
      notes()
try:
  run()
except KeyboardInterrupt:
  pass
