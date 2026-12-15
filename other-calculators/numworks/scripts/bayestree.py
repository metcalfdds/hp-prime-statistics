# BayesTree for the NumWorks, beta 1.
# A Statisticles program by Roger D. Metcalf. A teaching aid:
# not validated for forensic, clinical or legal use. Written
# with AI assistance (Claude, Anthropic). This copy has no
# comments, to save space. The file with comments: bayestree_nw_beta1.py
from kandinsky import fill_rect, draw_string
from ion import keydown, KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT, \
    KEY_OK, KEY_EXE, KEY_BACKSPACE, KEY_ZERO, KEY_ONE, KEY_TWO, \
    KEY_THREE, KEY_FOUR, KEY_FIVE, KEY_SIX, KEY_SEVEN, KEY_EIGHT, \
    KEY_NINE, KEY_DOT
from time import sleep
WH = (255, 255, 255)
BK = (0, 0, 0)
BL = (0, 60, 200)
MG = (200, 0, 200)
GY = (90, 90, 90)
LG = (225, 228, 235)
GR = (0, 140, 60)
OR = (255, 69, 0)
DB = (30, 144, 255)
LO = (255, 240, 220)
N = 10000
PL = (.1, .2, .5, 1, 2, 5, 10, 20, 30, 50)
SL = (50, 60, 70, 80, 90, 95, 98, 99, 99.9)
LAB = ("People who have it:", "Sensitivity (catches):",
       "Specificity (clears):")
V = [1., 95., 95.]
DK = (KEY_ZERO, KEY_ONE, KEY_TWO, KEY_THREE, KEY_FOUR, KEY_FIVE,
      KEY_SIX, KEY_SEVEN, KEY_EIGHT, KEY_NINE, KEY_DOT)
DC = "0123456789."
KS = (KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE,
      KEY_BACKSPACE) + DK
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
def pc(v):
  return ("%.2f" % v).rstrip("0").rstrip(".") + "%"
def cm(n):
  s = str(n)
  return s[:-3] + "," + s[-3:] if len(s) > 3 else s
def step(v, L, d):
  r = range(len(L)) if d > 0 else range(len(L) - 1, -1, -1)
  for i in r:
    if (L[i] - v) * d > 1e-9:
      return L[i]
  return v
def box(t, cx, y, w, bg, fg):
  fill_rect(cx - w // 2, y, w, 22, bg)
  draw_string(t, cx - 5 * len(t), y + 2, fg, bg)
def branch(x1, x2, y):
  for i in range(13):
    fill_rect(x1 + (x2 - x1) * i // 12, y + i, 2, 1, GY)
def rows(s, typing):
  for i in range(3):
    y = 20 + 18 * i
    c, b = (WH, BL) if i == s else (BK, WH)
    t = pc(V[i])
    if i == s and typing:
      c, b = BK, LO
      t = typing[1:] + "_"
    fill_rect(0, y, 320, 18, b)
    draw_string(LAB[i], 5, y, c, b)
    draw_string(t, 315 - 10 * len(t), y, c, b)
def counts():
  D = int(N * V[0] / 100 + .5)
  H = N - D
  TP = int(D * V[1] / 100 + .5)
  FN = D - TP
  TN = int(H * V[2] / 100 + .5)
  FP = H - TN
  return D, H, TP, FN, TN, FP
def tree():
  D, H, TP, FN, TN, FP = counts()
  fill_rect(0, 74, 320, 130, WH)
  box(cm(N) + " people", 160, 76, 140, LG, BK)
  branch(159, 79, 98)
  branch(160, 240, 98)
  box(cm(D) + " have it", 80, 110, 136, LG, BK)
  box(cm(H) + " do not", 240, 110, 136, LG, BK)
  branch(79, 39, 132)
  branch(80, 120, 132)
  branch(239, 199, 132)
  branch(240, 280, 132)
  box(cm(TP) + " +", 40, 144, 76, GR, WH)
  box(cm(FN) + " -", 120, 144, 76, LG, BK)
  box(cm(FP) + " +", 200, 144, 76, OR, WH)
  box(cm(TN) + " -", 280, 144, 76, LG, BK)
  p = TP + FP
  draw_string("Test positive (+): " + cm(p) + " people", 0, 168, BK, WH)
  if p:
    a = 100 * TP / p
    t = "%.0f" % a if 1 <= a <= 99 else "%.1f" % a
    draw_string(cm(TP) + " of them have it = " + t + "%", 0, 186, MG, WH)
  else:
    draw_string("Nobody tests positive.", 0, 186, MG, WH)
def notes():
  fill_rect(0, 18, 320, 204, WH)
  t = ("Sensitivity: of those who have",
       "the condition, the share that",
       "test positive (+).",
       "Specificity: of those who do",
       "not, the share that test",
       "negative (-).",
       "When few have the condition,",
       "most positives are false alarms.",
       "The HP Prime's BayesTree adds a",
       "second test and finger dragging.")
  for i in range(10):
    c = OR if i == 7 else (GY if i > 7 else BK)
    draw_string(t[i], 0, 20 + 18 * i, c, WH)
  draw_string("Any key = back to the picture", 0, 204, DB, WH)
  key()
  fill_rect(0, 18, 320, 204, WH)
def run():
  s = 0
  fill_rect(0, 0, 320, 222, WH)
  fill_rect(0, 0, 320, 18, OR)
  draw_string("BayesTree: is a positive right?", 5, 0, WH, OR)
  while 1:
    rows(s, "")
    tree()
    draw_string("Arrows = change, OK = notes", 0, 204, DB, WH)
    k = key()
    if k == KEY_UP:
      s = (s - 1) % 3
    elif k == KEY_DOWN:
      s = (s + 1) % 3
    elif k == KEY_LEFT or k == KEY_RIGHT:
      V[s] = step(V[s], SL if s else PL, 1 if k == KEY_RIGHT else -1)
    elif k == KEY_OK or k == KEY_EXE:
      notes()
    elif k in DK:
      t = " "
      draw_string("Type a percent, then OK      ", 0, 204, DB, WH)
      while k != KEY_OK and k != KEY_EXE:
        if k in DK and len(t) < 6:
          t += DC[DK.index(k)]
        elif k == KEY_BACKSPACE:
          t = t[:-1] if len(t) > 1 else t
        rows(s, t)
        k = key()
      try:
        v = float(t[1:])
        if 0 < v < 100:
          V[s] = v
      except:
        pass
try:
  run()
except KeyboardInterrupt:
  pass
