#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_lorenzlab.py -- writes extras/showcase/LorenzLab_beta_ver01.txt (round 78, 9 Dec 2026) from
verify/round78/LorenzLab_template.txt:

  @@NUMBERS@@, @@WAITS@@, @@PAGES@@   FieldLab's helpers (vxCm, vxF; vxDrain, vxAfter, vxWaitAny; vxPage, vxLn, vxPgEnd), each
                                      with the comment above it, word for word but the prefix (vx -> zx);
  @@HELP@@, @@WELCOME@@               the five help pages and the opening page, whose paragraphs are set here: each paragraph is
                                      broken into lines by the widths that GlyphProbe measured on the Virtual Calculator
                                      (verify/round11/glyph_widths_vc.json), never inside an expression (a "~" is a space that
                                      does not break), and the build stops when a page runs past its last line or a line is too wide.

It also measures the widest text that the band and the footers, and the texts of the page of the gap can show, and stops
when one is too wide.

    python3 verify/round78/make_lorenzlab.py            (writes the program)
    python3 verify/round78/make_lorenzlab.py --check    (writes nothing: says whether the program's file is what this script writes)
"""
import io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FIELD = io.open(os.path.join('extras', 'showcase', 'FieldLab_beta_ver01.txt'), encoding='utf-8').read().split('\n')
TEMPLATE = io.open(os.path.join(HERE, 'LorenzLab_template.txt'), encoding='utf-8').read()
OUT = os.path.join('extras', 'showcase', 'LorenzLab_beta_ver01.txt')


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
    return re.sub(r'\bvx(?=[A-Z])', 'zx', '\n'.join(FIELD[a:b + 1]))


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
    ('What you see', 'zxLBLU', [
        ('zxBLK', "A point moves by three short rules. Its three numbers are x, y and z, and at every moment the rules say how fast "
                  "each one changes. There is no chance anywhere in the rules."),
        ('zxMAG', "The picture shows x across and z up. The point circles one of two places, marked with gray crosses, and now "
                  "and then it crosses over to the other one. Those are the two wings."),
        ('zxBLUE', "Soft key Go lets the paths run, and any key or tap stops them. Soft key +10 moves them 10 units of time at "
                   "once. A tap on the picture starts them at the place that you touch."),
        ('zxGRAY', "Edward Lorenz took the three rules in 1963 from a model of air that is heated from below."),
    ]),
    ('The butterfly effect', 'zxWHT', [
        ('zxBLK', "Two paths start as twins, 0.001 apart: the blue one, and a magenta one that you cannot see at first, because "
                  "the blue line covers it."),
        ('zxMAG', "The gap between the twins grows about 10 times in every 2.5 units of time. After about 10 units the twins fly "
                  "to different wings, and from then on one says nothing about the other. Soft key Gap plots the gap."),
        ('zxGRN', "In 1961 Lorenz typed a number into his weather program as 0.506 in place of 0.506127, and the forecast "
                  "changed completely. A weather forecast can never start from the exact state of the air, so its error grows "
                  "in the same way."),
    ]),
    ('A forecast is a chance', 'zxWHT', [
        ('zxBLK', "Menu, A cloud of 20 paths starts 20 points within 0.001 of one another. For a while the cloud stays one dot, "
                  "and a forecast is sure. Then the cloud stretches, and at last it lies over both wings."),
        ('zxMAG', "From then on the only honest forecast is a chance: the share of the 20 points on each wing. Weather services "
                  "run many forecasts from starts that differ a little, and when 7 in 10 of the runs have rain, the forecast "
                  "is a 70 percent chance of rain."),
        ('zxBLUE', "So chance can come from rules with no chance in them, when a small error at the start grows."),
    ]),
    ('When the gap shrinks', 'zxWHT', [
        ('zxBLK', "Menu, rho = 14 makes the heating weaker. Now each path winds in to one of the two gray crosses and stays "
                  "there. Twins that start together stay together, the gap shrinks, and a forecast holds for all time."),
        ('zxMAG', "With rho = 28 a forecast fails after a while, however good the start. That is chaos: the rules are exact, "
                  "and the far future is still unknown."),
        ('zxGRN', "The calculator keeps 12 digits, and its own rounding is a small error too. After about 20 units of time, "
                  "its path is not the path that more digits would give."),
    ]),
    ('How it is drawn', 'zxWHT', [
        ('zxBLK', "x, y and z are lists with one number for each path, and the Prime does arithmetic on lists element by "
                  "element. So one statement moves all 20 paths."),
        ('zxMAG', "Each step is the classical Runge-Kutta rule of four stages, with a step of 0.01 of time: 24 statements "
                  "for 1 path or for 20."),
        ('zxBLUE', "The lines are drawn with LINE_P in the graphic G2. A frame is G2 copied into G1, with the rings and the "
                   "text on top."),
        ('zxGRN', "ZX_VALS in Home holds the number of paths, rho, the time, the start, and the gap."),
        ('zxORNG', "Written new for the Prime. Nikos Koskinas's app Chaos Explorer draws this attractor and seven others in "
                   "3D; none of its code is here."),
    ]),
]
WELCOME = [
    ('zxBLK', "Three short rules move a point, with no chance in them, and the point draws two wings."),
    ('zxBLK', "A twin that starts 0.001 away soon flies to the other wing. That is the butterfly effect, and it is why a "
              "forecast is given as a chance. Tap the picture to start the paths where you touch."),
    ('zxGRN', "A showcase of the Prime's graphics, for programmers: Help page 5 tells how the picture is drawn."),
    ('zxORNG', "A teaching aid: not validated for forensic or legal use."),
]


def help_routine():
    n = len(HELP)
    o = ['// The %s pages of help.  Esc on a page goes back to the picture.' % {5: 'five'}[n], 'zxHelp()', 'BEGIN', '  LOCAL hpK;']
    for k, (title, fill, paras) in enumerate(HELP, 1):
        t = 'LorenzLab help %d/%d: %s' % (k, n, title)
        if px(t, 2) > 296: sys.exit('title too wide: ' + t)
        o.append('  // ---- %d ----' % k)
        o.append('  zxPage(%s, zxBLUE, %s);' % (lit(t), fill))
        y = 30
        for j, (col, text) in enumerate(paras):
            if j: y += 5
            for line in wrap(text, 292):
                o.append('  zxLn(%s, %d, %s);' % (lit(line), y, col)); y += 13
        if y - 13 > 204: sys.exit('help page %d runs to y = %d' % (k, y - 13))
        print('help page %d: last line at y = %d' % (k, y - 13))
        if k < n:
            o.append('  hpK := zxPgEnd("%d/%d, tap or key = next page, Esc = back");' % (k, n))
            o.append('  IF hpK == 4 THEN RETURN 0; END;')
        else:
            o.append('  hpK := zxPgEnd("%d/%d, tap or key = back");' % (k, n))
            o.append('  RETURN 0;')
    o.append('END;')
    return '\n'.join(o)


def welcome_routine():
    o = ['// The opening page.', 'zxWelcome()', 'BEGIN', '  DIMGROB_P(G1, 320, 240, zxWHT);',
         '  RECT_P(G1, 4, 4, 315, 235, zxORNG, zxLORG);',
         '  TEXTOUT_P("LorenzLab", G1, 14, 10, 3, zxBLUE, 230);',
         '  TEXTOUT_P("beta ver01", G1, 244, 14, 1, zxGRAY, 64);']
    y = 38
    for j, (col, text) in enumerate(WELCOME):
        if j: y += 7
        for line in wrap(text, 288):
            o.append('  TEXTOUT_P(%s, G1, 14, %d, 1, %s, 292);' % (lit(line), y, col)); y += 13
    if y - 13 > 186: sys.exit('the opening page runs to y = %d' % (y - 13))
    print('opening page: last line at y = %d' % (y - 13))
    o += ['  TEXTOUT_P("Any key or tap to begin", G1, 14, 205, 2, zxFOOT, 292);', '  BLIT_P(G0, 0, 0, G1);', '  zxWaitAny();', 'END;']
    return '\n'.join(o)


# ---- the widest texts of the band and of the footers (312 pixels), and of the page of the gap ----
GAPS = ["below 0.0001", "0.0099", "0.999", "88.8"]
BAND = ["t = 60.0.  One path.  Menu has twins and a cloud of 20 paths.",
        "A run ends at t = 60, so +10 was not done.  New starts another.",
        "The run has ended at t = 60.  Soft key New starts another.",
        "The paths are running: any key or tap stops them",
        "Tap the picture = start there, Ent = menu, Esc = quit",
        "Magenta line: 10 times wider every 2.5 of time.  Esc = quit"]
FIXED = len(BAND)
for gp in GAPS:
    BAND.append("t = 60.0.  The twins began 0.0010 apart; now %s apart." % gp)
    BAND.append("t = 60.0.  20 paths began together; widest gap now %s." % gp)
for t in BAND:
    w = px(t)
    if w > 312: sys.exit('band text %d px wide: %s' % (w, t))
print('widest band text: %d px (%s)' % max((px(t), t) for t in BAND))
for t, lim in (("Up one line = 10 times wider.  Across: time.", 262), ("One path has no gap.  Menu has twins and a cloud.", 262), ("0.0001", 35), ("100", 35), ("60", 14)):
    if px(t) > lim: sys.exit('text %s is %d px wide, over %d' % (t, px(t), lim))
    if t not in TEMPLATE and t != "60": sys.exit('text not in the template: ' + t)
print('the page of the gap: its two sentences are %d and %d px of 262; "0.0001" is %d px of 35' % (px("Up one line = 10 times wider.  Across: time."), px("One path has no gap.  Menu has twins and a cloud."), px("0.0001")))
for t in BAND[:FIXED]:
    if 't = 60.0.' not in t and t not in TEMPLATE: sys.exit('band text not in the template: ' + t)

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
