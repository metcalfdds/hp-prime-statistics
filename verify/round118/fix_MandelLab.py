"""fix_MandelLab.py: builds MandelLab beta ver02 from beta ver01 (round 118)"""
from pk import *
import hlp
S = Prg('MandelLab', 1, d='extras/showcase'); r = S.r
S.head('''// beta ver02 (22 Dec 2026): Round 118: THE FOUR-POINT STANDARD.  Back brought back the place and not its number of steps:
//   after Seahorse Valley the whole set came back with 256 steps, 312 pixels different and 1.7 times the work.
//   Help, the menu or a refusal during the drawing left the picture unfinished for good; it is now drawn again, and a tap on
//   the line at the top finishes a picture that was stopped.  The magnification says "about" where it is rounded.
//   Under the first picture and the places a sentence says what is seen and what to do, and the line that says
//   "Drawing" warns when it takes longer.  The numbers that MicroPython reads are rounded, not cut (the Virtual Calculator
//   gave 1,999 for 2,000 elsewhere).  Help opens at the page about what was done, and a key without a job draws nothing.
''')
# ---- the steps go with the view
r('// The view now put on the list of views, for Back (the last 30).', '// The view now, with its steps, put on the list of views, for Back (the\n// last 30).')
r('{{zkCX, zkCY, zkW}}', '{{zkCX, zkCY, zkW, zkIt}}'); r('  zkCX := bkV(1); zkCY := bkV(2); zkW := bkV(3);\n', '  zkCX := bkV(1); zkCY := bkV(2); zkW := bkV(3); zkIt := bkV(4);\n')
# ---- about
r('// (3.84 wide): three significant digits, with commas.', '// (3.84 wide): three significant digits, with commas, and "about" where\n// they are rounded (beta ver02).')
r('  LOCAL zmV, zmK;\n  zmV := 3.84 / zkW;\n  IF zmV < 99.95 THEN RETURN zkF(zmV, 1); END;\n', '''  LOCAL zmV, zmK, zmR;
  zmV := 3.84 / zkW;
  IF zmV < 99.95 THEN
    zmR := ROUND(zmV, 2);
    RETURN IFTE(ABS(zmV - zmR) < 0.000001, "", "about ") + zkF(zmR, IFTE(zmR == ROUND(zmR, 0), 0, 2));
  END;
''')
r('  RETURN zkF(ROUND(zmV / 10 ^ (zmK - 2), 0) * 10 ^ (zmK - 2), 0);', '  zmR := ROUND(zmV / 10 ^ (zmK - 2), 0) * 10 ^ (zmK - 2);\n  RETURN IFTE(ABS(zmV - zmR) < 0.000001 * zmV, "", "about ") + zkF(zmR, 0);')
# ---- MicroPython: whole numbers rounded
r('def touched():\n', '''def whole(s):
    # beta ver02: a whole number that PPL sends can arrive a hair below
    # itself, and int() cuts
    return int(float(ppl(s)) + 0.5)

def touched():
''')
r('    return int(float(ppl("IFTE(TYPE(MOUSE(1))==0,0,1)")))', '    return whole("IFTE(TYPE(MOUSE(1))==0,0,1)")')
r('    it = int(float(ppl("MB_IT")))\n    pal = palette(int(float(ppl("MB_PAL"))))', '    it = whole("MB_IT")\n    pal = palette(whole("MB_PAL"))')
r('    t0 = int(float(ppl("TICKS")))', '    t0 = whole("TICKS")'); r('int(float(ppl("TICKS"))) - t0', 'whole("TICKS") - t0')
# ---- while it draws
r('  zkBandTo(0, zkLine1(), "Drawing ... a key or a tap stops it.", zkGRAY);\n', '''  // beta ver02: said when it takes longer
  rnS := "Drawing ... a key or a tap stops it.";
  IF zkIt >= 256 THEN rnS := "Drawing, and this many steps take longer.  A key stops it."; END;
  IF zkUsePy == 0 OR zkEng == 2 THEN rnS := "PPL is drawing, which takes minutes.  A key stops it."; END;
  zkBandTo(0, zkLine1(), rnS, zkGRAY);
''')
r('  LOCAL rnT, rnOK, rnO;\n', '  LOCAL rnT, rnOK, rnO, rnS;\n')
r('" s.";\n    ELSE\n      dwS := dwS + "Stopped after " + zkF(zkMs / 1000, 1) + " s.";', '" s.";\n    ELSE\n      dwS := "Stopped after " + zkF(zkMs / 1000, 1) + " s.  Tap this line to finish it.";')
# ---- the places say their names
r('  zkCX := goV(1); zkCY := goV(2); zkW := goV(3); zkIt := goV(4);\n', '''  zkCX := goV(1); zkCY := goV(2); zkW := goV(3); zkIt := goV(4);
  // beta ver02: what is seen, and what to do
  goL := {"Black points never run away.  Tap a place to look closer.", "Seahorse Valley: tap a spiral to look closer.", "Elephant Valley: tap a trunk to look closer.",
    "A small copy of the whole set, far out on its left.", "A spiral: tap its middle to look closer.", "Branches: tap where they meet to look closer."};
  zkNote := goL(goI);
''')
r('  zkNote := "";\n  zkHK := 0;', '  zkNote := "Black points never run away.  Tap a place to look closer.";\n  zkHK := 0;')
# ---- help
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'zkPgEnd'); assert len(pg) == 4
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(3, 'sets of colors.", 100, zkBLUE', 'sets of colors, and the picture is drawn again.", 100, zkBLUE')
e(3, 'the picture then zooms in there.", 175, zkMAG', 'the picture then zooms in there.  A tap on the line at the", 175, zkMAG);\n  zkLn("top finishes a picture that was stopped.", 188, zkMAG')
e(4, 'Written new for the Prime; a teaching aid.", 205', 'A teaching aid: a point near the edge can get a wrong color.", 205')
S.t = S.t[:i] + hlp.join(pg, 'zk', 'zkPgEnd') + '\n' + S.t[j:]
r('  IF muI == 4 THEN zkHelp(); END;', '  IF muI == 4 THEN zkHelp(1); END;'); r('    IF mnAct == 5 THEN zkHelp(); END;', '    IF mnAct == 5 THEN zkHelp(IFTE(SIZE(zkHist) > 0, 3, 1)); END;')
# ---- the opening page and the main loop
r('"beta ver01", G1', '"beta ver02", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('"The Mandelbrot set, in color.  Tap the picture to zoom"', '"The Mandelbrot set, in color.  What to do: tap the picture"'); r('"in 4 times there, and keep going: its edge has no end of"', '"to zoom in 4 times there, and keep going: its edge has no"'); r('"detail.  Menu, Places to visit, has six famous spots."', '"end of detail.  Menu, Places to visit, has six famous spots."')
r('  LOCAL mnK, mnGo, mnAct, mnS, mnM, mnM1;\n', '  LOCAL mnK, mnGo, mnAct, mnS, mnM, mnM1;\n  LOCAL mnNew, mnD, mnO;\n'); r('  zkWelcome();\n  mnGo := 1;\n', '  zkWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    IF zkHK == 0 AND zkDirty == 1 THEN zkRender(); zkDirty := 0; END;\n', '    // beta ver02: mnD is 1 when the press below stopped the drawing\n    mnD := 0;\n    IF zkHK == 0 AND zkDirty == 1 THEN zkRender(); zkDirty := 0; mnNew := 1; mnD := 1; END;\n')
r('      zkVals();\n      zkDraw();\n      zkNote := "";                      // a note lasts one frame\n', '      mnD := 0;\n      // drawn when something changed; a note lasts one frame\n      IF mnNew == 1 THEN zkVals(); zkDraw(); zkNote := ""; END;\n      mnNew := 0;\n')
r('        IF zkHY >= 26 THEN zkIn(zkHX, zkHY); END;\n', '        IF zkHY >= 26 THEN\n          zkIn(zkHX, zkHY);\n        ELSE\n          // beta ver02: a tap on the line at the top finishes the picture\n          IF zkDone == 0 AND mnD == 0 THEN zkDirty := 1; END;\n        END;\n')
r('    mnK := zkHK; zkHK := 0;\n', '    mnK := zkHK; zkHK := 0;\n    IF mnD == 1 THEN mnO := zkNote; zkNote := ""; END;\n')
r('    IF mnAct == 6 THEN mnGo := zkMenu(); END;\n', '''    IF mnAct == 6 THEN mnGo := zkMenu(); END;
    IF mnAct > 0 OR DIM(zkNote) > 0 THEN mnNew := 1; END;
    // beta ver02: help, the menu or a refusal does not leave the picture
    // unfinished, and the sentence of the picture waits for it
    IF mnD == 1 THEN
      mnNew := 1;
      IF zkDone == 0 AND zkDirty == 0 AND (mnAct > 0 OR DIM(zkNote) > 0) THEN
        zkDirty := 1;
        IF DIM(zkNote) == 0 THEN zkNote := mnO; END;
      END;
    END;
''')
S.save()
META = dict(changed=[
 ('Back brings back the steps with the place.', 'After Seahorse Valley (256 steps) Back showed the whole set with 256 steps where it had 64: 312 pixels different, and 1.7 times the work.'),
 ('A picture that was stopped can be finished.', 'Help, the menu or a refusal during the drawing left it unfinished for good. After these it is drawn again, and after another key a tap on the line at the top finishes it; the line says so.'),
 ('The magnification says "about" where it is rounded:', '"about 1,540 times" for 1,536.'),
 ('A sentence says what is seen:', '"Black points never run away.  Tap a place to look closer." under the first picture, and the name of each of the six places.'),
 ('"Drawing" warns when it takes longer,', 'from 256 steps on, and when PPL draws, which takes minutes.'),
 ('MicroPython rounds the whole numbers that it reads.', 'int() cuts, and the Virtual Calculator had given it 1,999 for 2,000 in another program.'),
 ('Help opens at page 1, and at page 3 (Try it) once you have moved;', 'the left key goes back. The opening page says what to do first, and a key without a job draws nothing.')],
 fixed=[('Back returned to a place with the steps of another one', 'The list of views held the middle and the width only'),
  ('Help during the drawing left the picture unfinished, and nothing finished it', 'Any press ended the drawing, and only a new view started another'),
  ('A whole number could lose 1 on its way to MicroPython', 'int() cuts a number that arrives a hair below itself')],
 steps=['The opening page; then the first picture. The line under the middle: "Black points never run away.  Tap a place to look closer." Note the time from help or from MB_VALS.', 'Menu, Places, Seahorse Valley: "Drawing, and this many steps take longer." shows, then the name of the place. Back: the first line says 64 steps again.', 'While a picture is drawn, press Help, then Esc: it is drawn again to the end.', 'While a picture is drawn, press a number key: "Stopped after ... s.  Tap this line to finish it." Tap the line: it is drawn.', 'Zoom in 5 times: "about 1,020 times" is whole on the second line.', 'Help 3 and 4: every line is whole.'],
 choices=[('Colors draws the whole picture again', 'help page 3 says so'), ('PPL draws no picture narrower than 3E-7, MicroPython none narrower than 1E-10', 'the note "This is as far in as the calculator\'s numbers can go."')],
 limits='The MicroPython part ran in Python on a PC, not in the calculator\'s MicroPython. The speed on a calculator was not measured.',
 book=['The programmers\' section may show the first picture with its second line: it reads otherwise now.', 'The version number stands in `extras/showcase/README.md`.'],
 same='No point of a picture is worked out in another way, and the colors are the same.')
