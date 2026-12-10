#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_chaoslab.py -- writes extras/showcase/ChaosLab_beta_ver01.txt (round 77, 9 Dec 2026) from
verify/round77/ChaosLab_template.txt:

  @@NUMBERS@@, @@WAITS@@, @@PAGES@@   FieldLab's helpers (vxCm, vxF; vxDrain, vxAfter, vxWaitAny; vxPage, vxLn, vxPgEnd), each
                                      with the comment above it, word for word but the prefix (vx -> kg);
  @@HELP@@, @@WELCOME@@               the five help pages and the opening page, whose paragraphs are set here: each paragraph is
                                      broken into lines by the widths that GlyphProbe measured on the Virtual Calculator
                                      (verify/round11/glyph_widths_vc.json), never inside an expression (a "~" is a space that
                                      does not break), and the build stops when a page runs past its last line or a line is too wide.

It also measures the widest text that the band, the footers and the labels of the page of the shares can show, and stops
when one is too wide.

    python3 verify/round77/make_chaoslab.py            (writes the program)
    python3 verify/round77/make_chaoslab.py --check    (writes nothing: says whether the program's file is what this script writes)
"""
import io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FIELD = io.open(os.path.join('extras', 'showcase', 'FieldLab_beta_ver01.txt'), encoding='utf-8').read().split('\n')
TEMPLATE = io.open(os.path.join(HERE, 'ChaosLab_template.txt'), encoding='utf-8').read()
OUT = os.path.join('extras', 'showcase', 'ChaosLab_beta_ver01.txt')


def px(text, font=1):
    for c in text:
        if str(ord(c)) not in GW: sys.exit('no measured width for %r in %r' % (c, text))
    return sum(GW[str(ord(c))][font - 1] for c in text)


def routine(name):
    """FieldLab's routine `name` with the comment lines right above it, renamed"""
    i = next(k for k, l in enumerate(FIELD) if l.startswith(name + '('))
    a = i
    while a > 0 and FIELD[a - 1].startswith('//'): a -= 1
    b = i
    while FIELD[b] != 'END;': b += 1
    return re.sub(r'\bvx(?=[A-Z])', 'kg', '\n'.join(FIELD[a:b + 1]))


def wrap(text, limit):
    """the paragraph's lines, each at most `limit` pixels wide in font 1; a "~" is a space that does not break"""
    lines, cur = [], ''
    for w in text.split(' '):
        t = (cur + ' ' + w) if cur else w
        if px(t.replace('~', ' ')) <= limit: cur = t
        else:
            if not cur: sys.exit('a word wider than a line: ' + w)
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return [l.replace('~', ' ') for l in lines]


def lit(s):
    assert '"' not in s
    return '"' + s + '"'


HELP = [
    ('What you see', 'kgLBLU', [
        ('kgBLK', "A figure has corners, and one point jumps about inside it. One move of the game: a corner is drawn at random, "
                  "as with a die, and the point jumps part of the way toward that corner. Every place where the point lands is "
                  "marked."),
        ('kgMAG', "Soft key Step makes one move and shows it: the black dot is where the point was, the gray line leads toward "
                  "the corner that came up, and the red ring is where the point is now."),
        ('kgBLUE', "Soft key +1,000 makes 1,000 moves, and the + key makes 100. Chance alone chooses every corner, and still a "
                   "pattern appears."),
        ('kgGRAY', "The first 10 points are gray, because the point starts anywhere and needs a few moves to reach the pattern."),
    ]),
    ('Why a pattern appears', 'kgWHT', [
        ('kgBLK', "Take the triangle. A jump halfway toward corner A lands in the half-size triangle at corner A, wherever in "
                  "the big triangle the point was. So every point lies in one of three half-size triangles, and the middle "
                  "of the figure stays empty."),
        ('kgMAG', "The same is true inside each small triangle, and inside the smaller ones within it, without end. Each color "
                  "shows the points that went toward one corner, and each colored part is a small copy of the whole picture."),
        ('kgGRN', "Waclaw Sierpinski described this triangle in 1915. Michael Barnsley named the game the chaos game, and his "
                  "book Fractals Everywhere (1988) made it widely known."),
    ]),
    ('Chance and the long run', 'kgWHT', [
        ('kgBLK', "Each corner of the triangle has the chance 1/3. After a few moves the shares of the three corners are "
                  "uneven, and after thousands of moves each share is close to 1/3. Soft key Shares shows the shares as bars, "
                  "with a black line at each chance."),
        ('kgMAG', "Menu, Chances: load corner A gives corner A the chance 1/2. The pattern keeps its shape, and the part near A "
                  "gets more of the points. Chance decides how often a place is visited, and the rule decides which places can "
                  "be visited."),
        ('kgBLUE', "Rule, Square, halfway shows no pattern at all: the points fill the square evenly. When the corner that came "
                   "up last may not come up again at once, a pattern appears."),
    ]),
    ('The fern', 'kgWHT', [
        ('kgBLK', "The fern has no corners. It has four moves, and each move turns the point, shrinks its distance, and shifts "
                  "it. One move makes the stem, one makes the next smaller copy of the whole fern, and two make the two lowest "
                  "leaflets."),
        ('kgGRN', "The chances are 0.01, 0.85, 0.07 and 0.07. The move with the chance 0.85 covers most of the fern, so it gets "
                  "most of the points. With equal chances, a quarter of the points would land on the stem, and the rest of the "
                  "fern would be thin."),
        ('kgMAG', "The numbers are Michael Barnsley's. The fern is drawn lying on its side, with its root at the left."),
    ]),
    ('How it is drawn', 'kgWHT', [
        ('kgBLK', "The points are marked with PIXON_P in the graphic G2. A frame is G2 copied into G1, with the corners and the "
                  "text drawn on top, and G1 copied to the screen in one step."),
        ('kgMAG', "A corner is drawn with RANDINT when the chances are equal, and with RANDOM and the summed chances when they "
                  "are not."),
        ('kgBLUE', "A finger drags a corner: at each new place the points are cleared and 150 new ones are marked, so the "
                   "pattern follows the finger."),
        ('kgGRN', "KG_VALS in Home holds the rule, the corners, the number of points, and how many moves went toward each "
                  "corner."),
        ('kgORNG', "Written new for the Prime. HP's handout Programming in HP PPL has a chaos game for the triangle, and Wes "
                   "Loewer's IFS draws the fern; none of their code is here."),
    ]),
]
WELCOME = [
    ('kgBLK', "A point jumps toward a corner that chance picks, again and again, and every place where it lands is marked."),
    ('kgBLK', "Chance alone chooses each corner, and still a pattern appears. Touch a corner and drag it, and the pattern "
              "follows your finger."),
    ('kgGRN', "A showcase of the Prime's graphics, for programmers: Help page 5 tells how the picture is drawn."),
    ('kgORNG', "A teaching aid: not validated for forensic or legal use."),
]


def help_routine():
    n = len(HELP)
    o = ['// The %s pages of help.  Esc on a page goes back to the picture.' % {5: 'five'}[n], 'kgHelp()', 'BEGIN', '  LOCAL hpK;']
    for k, (title, fill, paras) in enumerate(HELP, 1):
        t = 'ChaosLab help %d/%d: %s' % (k, n, title)
        if px(t, 2) > 296: sys.exit('title too wide: ' + t)
        o.append('  // ---- %d ----' % k)
        o.append('  kgPage(%s, kgBLUE, %s);' % (lit(t), fill))
        y = 30
        for j, (col, text) in enumerate(paras):
            if j: y += 5
            for line in wrap(text, 292):
                o.append('  kgLn(%s, %d, %s);' % (lit(line), y, col)); y += 13
        if y - 13 > 204: sys.exit('help page %d runs to y = %d' % (k, y - 13))
        print('help page %d: last line at y = %d' % (k, y - 13))
        if k < n:
            o.append('  hpK := kgPgEnd("%d/%d, tap or key = next page, Esc = back");' % (k, n))
            o.append('  IF hpK == 4 THEN RETURN 0; END;')
        else:
            o.append('  hpK := kgPgEnd("%d/%d, tap or key = back");' % (k, n))
            o.append('  RETURN 0;')
    o.append('END;')
    return '\n'.join(o)


def welcome_routine():
    o = ['// The opening page.', 'kgWelcome()', 'BEGIN', '  DIMGROB_P(G1, 320, 240, kgWHT);',
         '  RECT_P(G1, 4, 4, 315, 235, kgORNG, kgLORG);',
         '  TEXTOUT_P("ChaosLab", G1, 14, 10, 3, kgBLUE, 230);',
         '  TEXTOUT_P("beta ver01", G1, 244, 14, 1, kgGRAY, 64);']
    y = 38
    for j, (col, text) in enumerate(WELCOME):
        if j: y += 7
        for line in wrap(text, 288):
            o.append('  TEXTOUT_P(%s, G1, 14, %d, 1, %s, 292);' % (lit(line), y, col)); y += 13
    if y - 13 > 186: sys.exit('the opening page runs to y = %d' % (y - 13))
    print('opening page: last line at y = %d' % (y - 13))
    o += ['  TEXTOUT_P("Any key or tap to begin", G1, 14, 205, 2, kgFOOT, 292);', '  BLIT_P(G0, 0, 0, G1);', '  kgWaitAny();', 'END;']
    return '\n'.join(o)


# ---- the widest texts of the band and of the footers (312 pixels), and of the labels of the page of the shares ----
NAMES = ["Triangle", "Square", "Square, no corner twice", "Pentagon", "Hexagon", "Carpet", "Fern", "Your own rule"]
WAYS = ["halfway to", "2/3 of the way to", "0.618 of the way to", "0.888 of the way to"]
BAND = ["The picture holds 20,000 points at most, so none were added.", "No points yet.  Each black line marks a chance.",
        "20,000 points.  Bars are shares, and black lines are chances.",
        "Move 20,000: rule 4 of the fern came up.  Its chance was 0.85.",
        "The point jumped from the black dot to the red ring.",
        "Fern: 20,000 points.  Each color is one of its four moves.",
        "The fern has no corners to drag.  Soft key Rule has the other rules.",
        "Put a finger on a corner, a disc with a letter, to drag it.",
        "The rule was not changed: corners are a whole number from 3 to 8.",
        "The rule was not changed: the fraction goes from 0.3 to 0.8.",
        "The rule was not changed: type the fraction with 3 decimals at most.",
        "The fern's four moves keep their own chances, so nothing changed.",
        "With no corner twice the chances stay equal, so nothing changed.",
        "+ = 100 points, - = clear, Ent = menu, Esc = quit",
        "+ = 100 points, - = clear, drag a corner, Ent = menu, Esc = quit"]
FIXED = len(BAND)
for nm in NAMES:
    BAND.append(nm + ".  Soft key Step makes one move.")
    BAND.append(nm + ": 20,000 points.  Corner A's chance is 1/2.")
    BAND.append(nm + ": 20,000 points.  A finger drags a corner.")
for lt in 'ABCDEFGH':
    for ch in ("1/2", "1/14", "1/8"):
        BAND.append("Move 20,000: corner %s came up.  Its chance was %s." % (lt, ch))
    for wy in WAYS:
        BAND.append("The point jumped %s %s, to the red ring." % (wy, lt))
for t in BAND:
    w = px(t)
    if w > 312: sys.exit('band text %d px wide: %s' % (w, t))
print('widest band text: %d px (%s)' % max((px(t), t) for t in BAND))
for t, lim in (("100.0%", 36), ("88.8%", 33), ("100%", 32), ("H", 10), ("4", 10)):
    if px(t) > lim: sys.exit('label %s is %d px wide, over %d' % (t, px(t), lim))
print('widest share label: %d px of 36 (and "88.8%%" is %d px, in a slot of 33.75 px for 8 corners); widest scale label: %d px of 32' % (px("100.0%"), px("88.8%"), px("100%")))
for t in BAND[:FIXED]:
    if '20,000 points' not in t and 'Move 20,000' not in t and t not in TEMPLATE:
        sys.exit('band text not in the template: ' + t)

src = TEMPLATE
for mark, text in (('@@NUMBERS@@', routine('vxCm') + '\n\n' + routine('vxF')),
                   ('@@WAITS@@', '\n\n'.join(routine(r) for r in ('vxDrain', 'vxAfter', 'vxWaitAny'))),
                   ('@@PAGES@@', '\n\n'.join(routine(r) for r in ('vxPage', 'vxLn', 'vxPgEnd'))),
                   ('@@HELP@@', help_routine()), ('@@WELCOME@@', welcome_routine())):
    if src.count(mark) != 1: sys.exit('marker %s: %d times' % (mark, src.count(mark)))
    src = src.replace(mark, text)
if '@@' in src: sys.exit('a marker is left')
bad = [(n, l) for n, l in enumerate(src.split('\n'), 1) if any(ord(c) > 126 for c in l)]
if bad: sys.exit('not ASCII: %r' % bad[:3])
if '--check' in sys.argv:
    same = os.path.exists(OUT) and io.open(OUT, encoding='utf-8', newline='').read() == src
    print('%s is %s' % (OUT, 'what this script writes, byte for byte' if same else 'NOT what this script writes'))
    sys.exit(0 if same else 1)
io.open(OUT, 'w', encoding='utf-8', newline='\n').write(src)
print('wrote %s: %d lines' % (OUT, src.count('\n')))
