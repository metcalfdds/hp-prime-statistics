#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_spatterlab.py -- writes extras/showcase/SpatterLab_beta_ver01.txt (round 74, 9 Dec 2026) from
verify/round74/SpatterLab_template.txt:

  @@NUMBERS@@, @@WAITS@@, @@PAGES@@   FieldLab's helpers (vxCm, vxF; vxDrain, vxAfter, vxWaitAny; vxPage, vxLn, vxPgEnd), each
                                      with the comment above it, word for word but the prefix (vx -> sx);
  @@HELP@@, @@WELCOME@@               the four help pages and the opening page, whose paragraphs are set here: each paragraph is
                                      broken into lines by the widths that GlyphProbe measured on the Virtual Calculator
                                      (verify/round11/glyph_widths_vc.json), never inside an expression (a "~" is a space that
                                      does not break), and the build stops when a page runs past its last line or a line is too wide.

It also measures the widest text that each band and each line of the side view's panel can show, and stops when one is too wide.

    python3 verify/round74/make_spatterlab.py            (writes the program)
    python3 verify/round74/make_spatterlab.py --check    (writes nothing: says whether the program's file is what this script writes)
"""
import io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FIELD = io.open(os.path.join('extras', 'showcase', 'FieldLab_beta_ver01.txt'), encoding='utf-8').read().split('\n')
TEMPLATE = io.open(os.path.join(HERE, 'SpatterLab_template.txt'), encoding='utf-8').read()
OUT = os.path.join('extras', 'showcase', 'SpatterLab_beta_ver01.txt')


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
    return re.sub(r'\bvx(?=[A-Z])', 'sx', '\n'.join(FIELD[a:b + 1]))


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
    ('What you see', 'sxLBLU', [
        ('sxBLK', "The dark red ovals are bloodstains on a floor, seen from above. A drop that hits the floor at a low angle "
                  "leaves a long stain, and the stain's tail points the way the drop was moving."),
        ('sxMAG', "So a line drawn back along a long stain points toward the place that the drop came from. The magenta lines "
                  "do that. The green ring is where the lines cross, which analysts call the area of convergence."),
        ('sxRED', "The red ring is the source of the blood, above the floor. Touch the floor, and the source follows your "
                  "finger while every stain changes its shape and its direction."),
        ('sxGRAY', "The stains are drawn much bigger than real stains."),
    ]),
    ('The angle of impact', 'sxWHT', [
        ('sxBLK', "A drop of blood in flight is nearly a ball. When it hits a surface at an angle, it leaves an oval stain, "
                  "W wide and L long, and W~/~L is the sine of the angle of impact."),
        ('sxBLUE', "A drop that falls straight down, at 90 degrees, leaves a round stain. At 30 degrees the stain is twice as "
                   "long as it is wide. Soft key Stain shows one stain, and a finger tilts the drop's path."),
        ('sxGRN', "Victor Balthazard and three colleagues in Paris published a long study of projected drops of blood in 1939. "
                  "The rule is an approximation, and a nearly round stain tells little, so this program draws no line for a "
                  "stain whose W~/~L is above 0.95."),
    ]),
    ('Strings and gravity', 'sxWHT', [
        ('sxBLK', "At a scene, an analyst can run a string from each long stain, back along its line and up at its angle of "
                  "impact. The place where the strings meet is called the area of origin. Soft key Side shows the strings "
                  "from the side."),
        ('sxMAG', "A string is straight, and the path of a real drop is not, because gravity bends the path downward. The "
                  "drop lands at a steeper angle, and its string passes above the source. Menu, Paths: add gravity shows "
                  "this. With no measuring error, each string is too high by the distance that gravity pulled its drop "
                  "down, 1/2~g~t^2 for a flight of t seconds."),
        ('sxGRN', "In one study, straight lines put a source that was 64 cm up at 91 cm (Laan and others, 2015). Air slows "
                  "a drop too, and this program leaves the air out."),
    ]),
    ('How it is drawn', 'sxWHT', [
        ('sxBLK', "Each stain is a FILLPOLY_P polygon of 12 corners: an oval 4 pixels half wide and 4~/~(W~/~L) pixels half "
                  "long, turned to the stain's direction with a table of 12 cosines and sines."),
        ('sxMAG', "The crossing is the point with the smallest sum of squared distances to the lines (least squares): two "
                  "equations with two unknowns, solved in a few lines of PPL."),
        ('sxBLUE', "Each frame is drawn in the graphic G1 and copied to the screen in one step, so the picture follows a "
                   "finger without flicker."),
        ('sxGRN', "SX_VALS in Home holds the stains, the source's place and height in cm, the crossing, and the strings' "
                  "mean height."),
        ('sxORNG', "Written new for the Prime. A teaching aid: not validated for forensic or legal use."),
    ]),
]
WELCOME = [
    ('sxBLK', "Bloodstains on a floor, and the question that an analyst asks: where did the blood come from?"),
    ('sxBLK', "The shape of each stain gives the angle at which its drop hit the floor, and a long stain points back toward "
              "the source. Touch the floor, and the source follows your finger."),
    ('sxGRN', "A showcase of the Prime's graphics, for programmers: Help page 4 tells how the picture is drawn."),
    ('sxORNG', "A teaching aid: not validated for forensic or legal use."),
]


def help_routine():
    o = ['// The four pages of help.  Esc on a page goes back to the picture.', 'sxHelp()', 'BEGIN', '  LOCAL hpK;']
    n = len(HELP)
    for k, (title, fill, paras) in enumerate(HELP, 1):
        t = 'SpatterLab help %d/%d: %s' % (k, n, title)
        if px(t, 2) > 296: sys.exit('title too wide: ' + t)
        o.append('  // ---- %d ----' % k)
        o.append('  sxPage(%s, sxBLUE, %s);' % (lit(t), fill))
        y = 30
        for j, (col, text) in enumerate(paras):
            if j: y += 5
            for line in wrap(text, 292):
                o.append('  sxLn(%s, %d, %s);' % (lit(line), y, col)); y += 13
        if y - 13 > 204: sys.exit('help page %d runs to y = %d' % (k, y - 13))
        print('help page %d: last line at y = %d' % (k, y - 13))
        if k < n:
            o.append('  hpK := sxPgEnd("%d/%d, tap or key = next page, Esc = back");' % (k, n))
            o.append('  IF hpK == 4 THEN RETURN 0; END;')
        else:
            o.append('  hpK := sxPgEnd("%d/%d, tap or key = back");' % (k, n))
            o.append('  RETURN 0;')
    o.append('END;')
    return '\n'.join(o)


def welcome_routine():
    o = ['// The opening page.', 'sxWelcome()', 'BEGIN', '  DIMGROB_P(G1, 320, 240, sxWHT);',
         '  RECT_P(G1, 4, 4, 315, 235, sxORNG, sxLORG);',
         '  TEXTOUT_P("SpatterLab", G1, 14, 10, 3, sxBLUE, 230);',
         '  TEXTOUT_P("beta ver01", G1, 244, 14, 1, sxGRAY, 64);']
    y = 38
    for j, (col, text) in enumerate(WELCOME):
        if j: y += 7
        for line in wrap(text, 288):
            o.append('  TEXTOUT_P(%s, G1, 14, %d, 1, %s, 292);' % (lit(line), y, col)); y += 13
    if y - 13 > 186: sys.exit('the opening page runs to y = %d' % (y - 13))
    print('opening page: last line at y = %d' % (y - 13))
    o += ['  TEXTOUT_P("Any key or tap to begin", G1, 14, 205, 2, sxFOOT, 292);', '  BLIT_P(G0, 0, 0, G1);', '  sxWaitAny();', 'END;']
    return '\n'.join(o)


# ---- the widest texts of the band (312 pixels) and of the panel (62 pixels) ----
W = '(159.5, 100.0)'
BAND = ["From the side.  Soft key Lines draws the strings.", "The source is hidden.  Soft key Lines draws the lines.",
        "Source at " + W + ", 120 cm up.  Touch the floor to move it.", "Fewer than two long stains, so no lines can cross.",
        "The lines of the long stains do not cross on this floor.", "Each string rises from its stain at the angle of impact.",
        "Slide a finger up or down to raise or lower the source.", "The lines cross at " + W + " cm.  Where is the source?",
        "Lines cross at " + W + "; the source is at " + W + ".", "One stain.  Slide a finger left or right to tilt the drop's path.",
        "The source is hidden, so it does not move.  Menu shows it.", "The source cannot go above 120 cm, so it was not moved.",
        "The source cannot go below 10 cm, so it was not moved.", "The height was not changed: it goes from 10 to 120 cm.",
        "The height was not changed: type a whole number of cm.", "New stains, and the hidden source is in a new place."]
PANEL = ["Strings, cm", "mean 578.0", "low 578.0", "high 578.0", "not drawn", "Source", "hidden", "120 cm up", "Too high",
         "Too low", "by 568.0 cm", "The same", "height"]
for t in BAND:
    w = px(t)
    if w > 312: sys.exit('band text %d px wide: %s' % (w, t))
print('widest band text: %d px' % max(px(t) for t in BAND))
for t in PANEL:
    w = px(t)
    if w > 62: sys.exit('panel text %d px wide: %s' % (w, t))
print('widest panel text: %d px' % max(px(t) for t in PANEL))
for t in BAND:
    if t not in TEMPLATE and W not in t: sys.exit('band text not in the template: ' + t)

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
