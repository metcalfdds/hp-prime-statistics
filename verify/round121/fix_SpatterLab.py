"""fix_SpatterLab.py: builds SpatterLab beta ver03 from beta ver02 (round 121)"""
from pk import *
import hlp
S = Prg('SpatterLab', 2, d='extras/showcase'); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 121: THE FOUR-POINT STANDARD.  A hidden source was given away: leaving the program printed its
//   height, and SX_VALS held its place.  While it is hidden the sentence says "source hidden" and SX_VALS holds -1 for it.
//   The line that compares the crossing with the source has its unit, cm.  The pages say when gravity or measuring error
//   is on.  Help page 4 says that a stain is drawn 48 pixels long at most.  The page of one stain has a Help key, help
//   opens at the page about the picture in sight, and the left key goes back.  A key or a tap without a job draws nothing.
''')
r('''//   gravity and 0 without, 1 with measuring error and 0 without}.
''', '''//   gravity and 0 without, 1 with measuring error and 0 without}.
//   While the source is hidden, its three numbers are -1.
''')
# ---- the hidden source
S.cut('  IF sxCN == 1 THEN\n    SX_VALS := {', 'END;\n\n\n// ----', '''  SX_VALS := {sxNs, sxSX / 2, (216 - sxSY) / 2, sxH, -1, -1, -1, sxGrav, sxErr};
  IF sxCN == 1 THEN SX_VALS(5) := sxCX / 2; SX_VALS(6) := (216 - sxCY) / 2; SX_VALS(7) := sxHM; END;
  // beta ver03: a hidden source is not given away
  IF sxHide == 1 THEN SX_VALS(2) := -1; SX_VALS(3) := -1; SX_VALS(4) := -1; END;
''')
r('" stains, source " + sxF(sxH, 0) + " cm up, " +', '" stains, source " + IFTE(sxHide == 1, "hidden", sxF(sxH, 0) + " cm up") + ", " +')
r('  IF muI == 4 THEN sxHide := 1 - sxHide; END;', '  IF muI == 4 THEN\n    sxHide := 1 - sxHide;\n    IF sxHide == 1 THEN sxNote := "The source is hidden.  Soft key New puts it in a new place."; END;\n  END;')
r('sxPos(sxSX, sxSY) + ".", sxMAG);', 'sxPos(sxSX, sxSY) + " cm.", sxMAG);'); r('"Lines cross at " + sxPos(sxCX, sxCY) + "; the source is at "', '"Lines cross at " + sxPos(sxCX, sxCY) + ", source at "')
# ---- gravity and measuring error, on the page
r('  TEXTOUT_P("1 square = 20 cm", G1, 236, 205, 1, sxGRAY, 82);\n', '''  TEXTOUT_P("1 square = 20 cm", G1, 236, 205, 1, sxGRAY, 82);
  // beta ver03: what the menu has turned on
  IF sxGrav == 1 THEN TEXTOUT_P("Gravity is on.", G1, 4, 205, 1, sxGRAY, 76); END;
  IF sxErr == 1 THEN TEXTOUT_P("Measuring error is on.", G1, 82, 205, 1, sxGRAY, 120); END;
''')
r('  // ---- the panel: the strings, the source, and how they compare ----\n', '  IF sxGrav == 1 THEN sxPan("Gravity", 148, sxGRAY); sxPan("is on.", 160, sxGRAY); END;\n  IF sxErr == 1 THEN sxPan("Error is on.", 176, sxGRAY); END;\n  // ---- the panel: the strings, the source, and how they compare ----\n')
# ---- the page of one stain
r('DRAWMENU({"", "", "", "", "", "Back"});', 'DRAWMENU({"", "", "", "", "Help", "Back"});')
r('''  LOCAL onX;
  onGo := 1;
  WHILE onGo == 1 DO
    sxOneDraw();
''', '''  LOCAL onX, onNew;
  onGo := 1; onNew := 1;
  WHILE onGo == 1 DO
    IF onNew == 1 THEN sxOneDraw(); END;
    onNew := 0;
''')
r('''        IF onM1(1) >= 267 THEN onGo := 0; END;
        sxDrain();
''', '''        onX := onM1(1);
        sxDrain();
        IF onX >= 267 THEN onGo := 0; END;
        IF onX >= 214 AND onX < 267 THEN sxHelp(2); onNew := 1; END;
''')
r('IF onK == 50 THEN sxAng := MIN(90, sxAng + 5); END;', 'IF onK == 50 THEN sxAng := MIN(90, sxAng + 5); onNew := 1; END;'); r('IF onK == 45 THEN sxAng := MAX(10, sxAng - 5); END;', 'IF onK == 45 THEN sxAng := MAX(10, sxAng - 5); onNew := 1; END;')
# ---- help: moved in front of the page of one stain by a forward declaration
i = S.t.index('// The five pages of help.  Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'sxPgEnd'); assert len(pg) == 5
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(2, '"key Stain shows one stain, and a finger tilts the drop\'s path."', '"key Stain shows one stain; a finger, or + and -, tilts the path."')
e(4, '"pixels half wide and 4 / (W / L) pixels half long, turned to the"', '"pixels half wide and 4 / (W / L) half long, but 24 at most: very"'); e(4, '"stain\'s direction with a table of 12 cosines and sines."', '"long stains are drawn too short. It is turned to its direction."')
e(4, '"height in cm, the crossing, and the strings\' mean height."', '"height in cm (-1 while hidden), the crossing, the strings\' mean."')
S.t = S.t[:i] + hlp.join(pg, 'sx', 'sxPgEnd') + '\n' + S.t[j:]
r('  IF muI == 6 THEN sxHelp(); END;', '  IF muI == 6 THEN sxHelp(IFTE(sxView == 2, 3, 1)); END;'); r('    IF mnAct == 5 THEN sxHelp(); END;', '    IF mnAct == 5 THEN sxHelp(IFTE(sxView == 2, 3, 1)); END;')
# ---- the opening page and the main loop
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('"Touch the floor, and the source follows your finger."', '"What to do: touch the floor, and the source follows your finger."')
r('  LOCAL mnX, mnY;\n', '  LOCAL mnX, mnY, mnNew;\n'); r('  mnGo := 1;\n', '  mnGo := 1; mnNew := 1;\n')
r('    sxCalc(); sxEst(); sxVals();\n    sxDraw();\n    sxNote := "";                        // a note lasts one frame\n', '    // beta ver03: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN sxCalc(); sxEst(); sxVals(); sxDraw(); sxNote := ""; END;\n    mnNew := 0;\n')
r('IF mnY >= 16 THEN sxPress(mnX, mnY); ELSE', 'IF mnY >= 16 THEN sxPress(mnX, mnY); mnNew := 1; ELSE'); r('IF mnK == 50 THEN sxStep(1); END;   ', 'IF mnK == 50 THEN sxStep(1); mnNew := 1; END;   '); r('IF mnK == 45 THEN sxStep(-1); END;   ', 'IF mnK == 45 THEN sxStep(-1); mnNew := 1; END;   ')
r('    IF mnAct == 1 THEN sxShL := 1 - sxShL; END;', '    IF mnAct > 0 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN sxShL := 1 - sxShL; END;')
k = S.t.index('// ------------------------------------------------------------\n// ONE STAIN'); S.t = S.t[:k] + '// Help is written after the page of one stain, which opens it.\nsxHelp();\n\n' + S.t[k:]
S.save()
META = dict(changed=[
 ('A hidden source stays hidden:', 'leaving the program printed "source 40 cm up", and SX_VALS held its place and height. While it is hidden the sentence says "source hidden" and SX_VALS holds \u22121 for its three numbers. A note says that soft key New puts it in a new place.'),
 ('"Lines cross at (80.0, 50.0), source at (80.0, 50.0) cm."', 'The line had no unit.'),
 ('The two pages say when gravity or measuring error is on.', 'Only the menu told it, by offering to turn it off.'),
 ('Help page 4 says that a stain is drawn 48 pixels long at most,', 'so very long stains are drawn too short.'),
 ('The page of one stain has a Help key,', 'and help page 2 names the + and - keys that tilt the path.'),
 ('Help opens at the page about the picture in sight,', 'page 3 from the side, page 2 from one stain, and the left key goes back.'),
 ('A key or a tap without a job draws nothing.', 'The page was worked out and drawn again.')],
 fixed=[('The hidden source was printed when the student left', 'The last sentence and SX_VALS did not look at whether it is hidden')],
 steps=['The opening page: every line is whole.', 'Menu, Hide the source: the note is whole. Esc: "SpatterLab: 10 stains, source hidden, ...", and SX_VALS begins 10, \u22121, \u22121, \u22121.', 'The line at the top with the lines drawn: "Lines cross at (80.0, 50.0), source at (80.0, 50.0) cm." is whole.', 'Menu, add gravity and add measuring error: "Gravity is on." and "Measuring error is on." at the bottom left; on the side page both stand under the panel, whole.', 'Stain, then Help: it opens at page 2; Esc goes back to the stain.', 'Help 2 and 4: every line is whole.', 'The painted stains still show at 10, 20, 30, 45, 60 and 90 degrees.'],
 choices=[('No line for a stain whose W / L is above 0.95', 'help page 2 says so'), ('The air is left out', 'help page 3 says so'), ('The stains are drawn much bigger than real stains', 'help page 1 says so')],
 limits='Balthazard and others (1939) was not read, and the study of 2015 was not opened again. The pictures inside the program are not drawn in the simulation.',
 book=['Where the text quotes "the source is at", the line reads otherwise now.', 'A picture of the floor or side page with gravity or error on, of the page of one stain, or of help pages 2 or 4 needs a new capture.'],
 same='The stains, the lines, the crossing, the strings and their heights are the same as before.')
