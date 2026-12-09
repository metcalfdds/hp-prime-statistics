#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_spatterlab_ver02.py -- writes extras/showcase/SpatterLab_beta_ver02.txt (round 75, 9 Dec 2026) from round 74's
template, verify/round74/SpatterLab_template.txt, by exact, counted replacements, and then as round 74's script did:

  the replacements    the header (beta ver02, the pictures, the worksheet in the credits), and the page of one stain: its drawn
                      oval moved to the left, and at the right the painted stain whose angle is nearest, in a frame;
  @@ICONS@@           six ICON lines, the PNG files that verify/round75/make_pictures.py paints (every alpha 0);
  @@NUMBERS@@ ...     FieldLab's helpers, word for word but the prefix, as before;
  @@HELP@@            five help pages now: the fifth tells how a picture gets into a program, with the pictures' size in
                      characters counted here; each page is set by the measured glyph widths, as before;
  @@WELCOME@@         the opening page, with "beta ver02".

Roger, 9 Dec 2026, 12:29: "well, let's do version 2 so we can demo how to do that".

    python3 verify/round75/make_spatterlab_ver02.py            (writes the program)
    python3 verify/round75/make_spatterlab_ver02.py --check    (writes nothing: says whether the program's file is what this script writes)
"""
import binascii, io, json, os, re, sys, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
sys.path.insert(0, HERE)
import make_pictures  # noqa: E402
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FIELD = io.open(os.path.join('extras', 'showcase', 'FieldLab_beta_ver01.txt'), encoding='utf-8').read().split('\n')
T = io.open(os.path.join('verify', 'round74', 'SpatterLab_template.txt'), encoding='utf-8').read()
OUT = os.path.join('extras', 'showcase', 'SpatterLab_beta_ver02.txt')
NL = chr(10)


def px(text, font=1):
    for c in text:
        if str(ord(c)) not in GW: sys.exit('no measured width for %r in %r' % (c, text))
    return sum(GW[str(ord(c))][font - 1] for c in text)


def routine(name):
    i = next(k for k, l in enumerate(FIELD) if l.startswith(name + '('))
    a = i
    while a > 0 and FIELD[a - 1].startswith('//'): a -= 1
    b = i
    while FIELD[b] != 'END;': b += 1
    return re.sub(r'\bvx(?=[A-Z])', 'sx', NL.join(FIELD[a:b + 1]))


def wrap(text, limit):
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


def rep(old, new, n=1):
    global T
    if T.count(old) != n: sys.exit('STOP: found %d, expected %d: %s' % (T.count(old), n, old[:70]))
    T = T.replace(old, new)


# ---- the pictures ----
PICS = make_pictures.pictures()
CHARS = [2 * len(PICS[a]) for a in make_pictures.ANGLES]
ABOUT = format(int(round(sum(CHARS) / len(CHARS) / 500.0)) * 500, ',')
icons = ['// ---- the six painted stains of the page of one stain: PNG files of',
         '//      120 by 54 pixels with 32 colours, every alpha 0, written as',
         '//      hexadecimal digits (verify/round75/make_pictures.py paints',
         '//      them; they are not photographs) ----']
icons += ['ICON sxP%d %s;' % (a, binascii.hexlify(PICS[a]).decode().upper()) for a in make_pictures.ANGLES]

# ---- the replacements: round 74's template becomes beta ver02's ----
rep('// SPATTERLAB - beta ver01', '// SPATTERLAB - beta ver02')
rep('//   stains show how high the source was, and how gravity fools the\n//   strings.\n',
    '//   stains show how high the source was, and how gravity fools the\n//   strings.  The page of one stain also shows a painted stain: a\n'
    '//   picture that travels inside the program, in an ICON line.\n')
rep('//   verify_SpatterLab_beta_ver01.py checks every number against', '//   verify_SpatterLab_beta_ver02.py checks every number against')
rep('//   is 1 for radians), so the program draws the same in degrees.\n//\n// THE SOURCES',
    '//   is 1 for radians), so the program draws the same in degrees.\n'
    '//   The six painted stains (10, 20, 30, 45, 60 and 90 degrees) are\n'
    '//   pictures inside the program.  Each is a PNG file of 120 by 54\n'
    '//   pixels, written as hexadecimal digits in a line that begins with\n'
    '//   ICON, and BLIT_P with the picture\'s name in quotation marks draws\n'
    '//   it.  The Prime draws a pixel of a picture only where the PNG\'s\n'
    '//   alpha is 0 (IconProbe, round 74): a PNG file says 0 for\n'
    '//   see-through and 255 for solid, and the Prime reads the number the\n'
    '//   other way round.  So each file has a tRNS chunk of zeros; an\n'
    '//   ordinary PNG file passes Check and is not drawn.  The pictures\n'
    '//   were painted by verify/round75/make_pictures.py with numpy: they\n'
    '//   are not photographs.\n//\n// THE SOURCES')
rep('//   or in the Project\'s program library (9 Dec 2026).  The helpers\n//   for numbers, waits and pages are FieldLab\'s, with this program\'s\n//   prefix.\n',
    '//   or in the Project\'s program library (9 Dec 2026).  One worksheet\n//   was found there afterwards: "Blood Spots" (MORAVIA Education,\n'
    '//   2014), which fits the diameter of a stain to the height of its\n//   fall with the Statistics 2Var app; it has no program.  The helpers\n'
    '//   for numbers, waits and pages are FieldLab\'s, with this program\'s\n//   prefix.\n')
rep('// beta ver01 (9 Dec 2026): first version.',
    '// beta ver02 (9 Dec 2026): six painted stains on the page of one\n//   stain, as pictures inside the program, and help page 5, which\n'
    '//   tells how a picture gets into a program.  The drawn oval of that\n//   page moved to the left to make room.  Roger, 9 Dec 2026, 12:29:\n'
    '//   "well, let\'s do version 2 so we can demo how to do that".  Nothing\n//   else changed.\n// beta ver01 (9 Dec 2026): first version.')
rep('EXPORT SX_VALS;\n', '@@ICONS@@\n\nEXPORT SX_VALS;\n')
rep('// apart, where the stain lies.  Below, from above: the stain, 24\n// pixels wide and 24 / sin A long, an oval of 24 corners.\n',
    '// apart, where the stain lies.  Below, from above: the stain, 24\n// pixels wide and 24 / sin A long, an oval of 24 corners, and at the\n'
    '// right, in a frame, the painted stain whose angle is nearest (a\n// picture of 120 by 54 pixels from one of the ICON lines).\n')
rep('  LOCAL odY, odH, odT, odW;\n', '  LOCAL odY, odH, odT, odW, odN;\n')
rep('  odP := MAKELIST({160 + odT * COS(0.261799387799 * odK * sxUn), 149 - 12 * SIN(0.261799387799 * odK * sxUn)}, odK, 1, 24);',
    '  odP := MAKELIST({100 + odT * COS(0.261799387799 * odK * sxUn), 149 - 12 * SIN(0.261799387799 * odK * sxUn)}, odK, 1, 24);')
rep('  odW := ROUND(160 + odT, 0);', '  odW := ROUND(100 + odT, 0);')
rep('  LINE_P(G1, 160 - odT, 166, 160 + odT, 166, sxMAG);\n  TEXTOUT_P("L", G1, 157, 168, 1, sxMAG, 10);\n',
    '  LINE_P(G1, 100 - odT, 166, 100 + odT, 166, sxMAG);\n  TEXTOUT_P("L", G1, 97, 168, 1, sxMAG, 10);\n'
    '  // the painted stain whose angle is nearest: 10, 20, 30, 45, 60 or 90 degrees\n'
    '  odN := 90;\n  IF sxAng <= 75 THEN odN := 60; END;\n  IF sxAng <= 52 THEN odN := 45; END;\n  IF sxAng <= 37 THEN odN := 30; END;\n'
    '  IF sxAng <= 25 THEN odN := 20; END;\n  IF sxAng <= 15 THEN odN := 10; END;\n'
    '  TEXTOUT_P("Painted by computer: " + sxF(odN, 0) + sxDg, G1, 194, 109, 1, sxGRAY, 124);\n'
    '  RECT_P(G1, 193, 123, 314, 178, sxGRID, sxWHT);\n'
    + ''.join('  IF odN == %d THEN BLIT_P(G1, 194, 124, "sxP%d"); END;\n' % (a, a) for a in make_pictures.ANGLES))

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
    ('A picture in a program', 'sxWHT', [
        ('sxBLK', "The painted stain on the page of one stain is a picture that travels inside the program. A computer "
                  "painted it, and it is not a photograph."),
        ('sxBLUE', "Each of the six pictures is a PNG file, written as hexadecimal digits in a line that begins with ICON, "
                   "before the first routine. BLIT_P draws it, with the picture's name in quotation marks."),
        ('sxMAG', "One thing took a test to find: the Prime draws a pixel of a picture only where its alpha is 0. A PNG file "
                  "says 0 for see-through and 255 for solid, so an ordinary PNG file passes Check and is not drawn. These "
                  "pictures were saved with every alpha at 0."),
        ('sxGRN', "Each picture is 120 by 54 pixels with 32 colors, about %s characters of program." % ABOUT),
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
    n = len(HELP)
    o = ['// The %s pages of help.  Esc on a page goes back to the picture.' % {4: 'four', 5: 'five'}[n], 'sxHelp()', 'BEGIN', '  LOCAL hpK;']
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
    return NL.join(o)


def welcome_routine():
    o = ['// The opening page.', 'sxWelcome()', 'BEGIN', '  DIMGROB_P(G1, 320, 240, sxWHT);',
         '  RECT_P(G1, 4, 4, 315, 235, sxORNG, sxLORG);',
         '  TEXTOUT_P("SpatterLab", G1, 14, 10, 3, sxBLUE, 230);',
         '  TEXTOUT_P("beta ver02", G1, 244, 14, 1, sxGRAY, 64);']
    y = 38
    for j, (col, text) in enumerate(WELCOME):
        if j: y += 7
        for line in wrap(text, 288):
            o.append('  TEXTOUT_P(%s, G1, 14, %d, 1, %s, 292);' % (lit(line), y, col)); y += 13
    if y - 13 > 186: sys.exit('the opening page runs to y = %d' % (y - 13))
    o += ['  TEXTOUT_P("Any key or tap to begin", G1, 14, 205, 2, sxFOOT, 292);', '  BLIT_P(G0, 0, 0, G1);', '  sxWaitAny();', 'END;']
    return NL.join(o)


cap = max(px('Painted by computer: %d' % a + chr(176)) for a in make_pictures.ANGLES)
if cap > 124: sys.exit('the picture\'s caption is %d px wide' % cap)
print('the pictures: %s characters (%s); help page 5 says "about %s"; the widest caption %d px' % (format(sum(CHARS), ','), ', '.join(format(c, ',') for c in CHARS), ABOUT, cap))

src = T
for mark, text in (('@@ICONS@@', NL.join(icons)), ('@@NUMBERS@@', routine('vxCm') + NL + NL + routine('vxF')),
                   ('@@WAITS@@', (NL + NL).join(routine(r) for r in ('vxDrain', 'vxAfter', 'vxWaitAny'))),
                   ('@@PAGES@@', (NL + NL).join(routine(r) for r in ('vxPage', 'vxLn', 'vxPgEnd'))),
                   ('@@HELP@@', help_routine()), ('@@WELCOME@@', welcome_routine())):
    if src.count(mark) != 1: sys.exit('marker %s: %d times' % (mark, src.count(mark)))
    src = src.replace(mark, text)
if '@@' in src: sys.exit('a marker is left')
bad = [(n, l[:60]) for n, l in enumerate(src.split(NL), 1) if any(ord(c) > 126 for c in l)]
if bad: sys.exit('not ASCII: %r' % bad[:3])
if '--check' in sys.argv:
    same = os.path.exists(OUT) and io.open(OUT, encoding='utf-8', newline='').read() == src
    print('%s is %s' % (OUT, 'what this script writes, byte for byte' if same else 'NOT what this script writes'))
    sys.exit(0 if same else 1)
io.open(OUT, 'w', encoding='utf-8', newline=NL).write(src)
print('wrote %s: %d lines, %s characters' % (OUT, src.count(NL), format(len(src), ',')))
