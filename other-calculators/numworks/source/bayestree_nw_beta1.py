# BAYESTREE for the NumWorks, beta 1 (5 December 2026)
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
# A person tests positive. How likely is it that the person really
# has the condition? The answer depends on how common the condition
# is. When few people have it, most of the positive tests are false
# alarms, even with a good test.
#
# THE PICTURE
# 10,000 people take a test. The picture is a tree. The first split
# is into the people who have the condition and the people who do
# not. The second split is into the people who test positive (+) and
# the people who test negative (-).
#   green box   people who have it and test positive
#   orange box  people who do not have it and test positive anyway
#               (the false alarms)
#
# THE THREE NUMBERS (each is a percent)
#   People who have it   how common the condition is
#   Sensitivity          of the people who have it, the share that
#                        the test catches (they test positive)
#   Specificity          of the people who do not have it, the share
#                        that the test clears (they test negative)
#
# KEYS
#   Up, Down       choose one of the three numbers
#   Left, Right    make the chosen number smaller or larger
#   number keys    type a new value for the chosen number, then OK
#   OK or EXE      (when not typing) show the notes page
#   Back           stops the program

from kandinsky import fill_rect, draw_string
from ion import keydown, KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT, \
    KEY_OK, KEY_EXE, KEY_BACKSPACE, KEY_ZERO, KEY_ONE, KEY_TWO, \
    KEY_THREE, KEY_FOUR, KEY_FIVE, KEY_SIX, KEY_SEVEN, KEY_EIGHT, \
    KEY_NINE, KEY_DOT
from time import sleep

# ---- colours: (red, green, blue), each from 0 to 255 -------------------
WH = (255, 255, 255)   # white
BK = (0, 0, 0)         # black
BL = (0, 60, 200)      # blue: the highlighted line
MG = (200, 0, 200)     # magenta: the answer
GY = (90, 90, 90)      # gray: the branches of the tree
LG = (225, 228, 235)   # light gray: the plain boxes
GR = (0, 140, 60)      # green: have it and test positive
OR = (255, 69, 0)      # orange: the title bar and the false alarms
DB = (30, 144, 255)    # dodger blue: the bottom line of the screen
LO = (255, 240, 220)   # light orange: the number being typed

N = 10000              # the number of people in the picture
# the values that the Left and Right keys step through
PL = (.1, .2, .5, 1, 2, 5, 10, 20, 30, 50)        # people who have it
SL = (50, 60, 70, 80, 90, 95, 98, 99, 99.9)       # the two test numbers
LAB = ("People who have it:", "Sensitivity (catches):",
       "Specificity (clears):")
# V = the three numbers, in percent. The starting example: 1 person
# in 100 has the condition, and the test is right 95 times in 100.
V = [1., 95., 95.]

# DK = the keys that type a character; DC = the character each types
DK = (KEY_ZERO, KEY_ONE, KEY_TWO, KEY_THREE, KEY_FOUR, KEY_FIVE,
      KEY_SIX, KEY_SEVEN, KEY_EIGHT, KEY_NINE, KEY_DOT)
DC = "0123456789."
# KS = every key the program listens to
KS = (KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT, KEY_OK, KEY_EXE,
      KEY_BACKSPACE) + DK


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


def pc(v):
  # A percent as text: 95 -> "95%", 99.9 -> "99.9%"
  return ("%.2f" % v).rstrip("0").rstrip(".") + "%"


def cm(n):
  # A count as text, with a comma in the thousands: 9405 -> "9,405"
  s = str(n)
  return s[:-3] + "," + s[-3:] if len(s) > 3 else s


def step(v, L, d):
  # The next value in the list L above v (d = 1) or below v (d = -1).
  # When there is none, v stays as it is.
  r = range(len(L)) if d > 0 else range(len(L) - 1, -1, -1)
  for i in r:
    if (L[i] - v) * d > 1e-9:
      return L[i]
  return v


def box(t, cx, y, w, bg, fg):
  # A filled box w dots wide, centered on column cx, with the text t
  fill_rect(cx - w // 2, y, w, 22, bg)
  draw_string(t, cx - 5 * len(t), y + 2, fg, bg)


def branch(x1, x2, y):
  # A branch of the tree: a sloping line, 12 dots high, from column
  # x1 at row y down to column x2
  for i in range(13):
    fill_rect(x1 + (x2 - x1) * i // 12, y + i, 2, 1, GY)


def rows(s, typing):
  # The three numbers at the top. s = the chosen one (0, 1 or 2).
  # typing = "" for the usual look, or the text being typed.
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
  # The six counts of the tree, each rounded to whole people
  D = int(N * V[0] / 100 + .5)       # people who have the condition
  H = N - D                          # people who do not have it
  TP = int(D * V[1] / 100 + .5)      # have it, test positive
  FN = D - TP                        # have it, test negative
  TN = int(H * V[2] / 100 + .5)      # do not have it, test negative
  FP = H - TN                        # do not have it, test positive
  return D, H, TP, FN, TN, FP


def tree():
  # Draw the tree and the answer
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
  # the answer: of the people who test positive, how many have it
  p = TP + FP
  draw_string("Test positive (+): " + cm(p) + " people", 0, 168, BK, WH)
  if p:
    a = 100 * TP / p
    t = "%.0f" % a if 1 <= a <= 99 else "%.1f" % a
    draw_string(cm(TP) + " of them have it = " + t + "%", 0, 186, MG, WH)
  else:
    draw_string("Nobody tests positive.", 0, 186, MG, WH)


def notes():
  # A page of words: what the picture shows, and what the HP Prime's
  # BayesTree adds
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
    # line 7 is in orange, the colour of the false-alarm box, and the
    # last two lines, about the HP Prime, are in gray
    c = OR if i == 7 else (GY if i > 7 else BK)
    draw_string(t[i], 0, 20 + 18 * i, c, WH)
  draw_string("Any key = back to the picture", 0, 204, DB, WH)
  key()
  fill_rect(0, 18, 320, 204, WH)


def run():
  s = 0            # the chosen number: 0, 1 or 2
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
      # Typing a value. t starts with a space so that it is never
      # empty; rows() leaves the space out.
      t = " "
      draw_string("Type a percent, then OK      ", 0, 204, DB, WH)
      while k != KEY_OK and k != KEY_EXE:
        if k in DK and len(t) < 6:
          t += DC[DK.index(k)]
        elif k == KEY_BACKSPACE:
          t = t[:-1] if len(t) > 1 else t
        rows(s, t)
        k = key()
      # keep the typed value only when it is a number between 0 and
      # 100 (not 0 and not 100 themselves)
      try:
        v = float(t[1:])
        if 0 < v < 100:
          V[s] = v
      except:
        pass


# Start the program. The Back key stops every NumWorks Python program
# by raising "KeyboardInterrupt". Catching it here lets the program
# end quietly, without a list of error lines on the screen.
try:
  run()
except KeyboardInterrupt:
  pass
