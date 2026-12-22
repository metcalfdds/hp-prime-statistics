"""fix_FieldLab.py: builds FieldLab beta ver02 from beta ver01 (round 117)"""
from pk import *
import hlp
S = Prg('FieldLab', 1, d='extras/showcase'); r = S.r
S.head('''// beta ver02 (22 Dec 2026): Round 117: THE FOUR-POINT STANDARD.  Between two + charges some field lines ran past the point
//   where the field is 0, up to 0.43 cm into the side of the other charge, and shook back and forth there; a line now
//   stops where its direction turns around.  A key or a tap without a job no longer stops the drawing, which then started
//   all over; the finished volt rings are kept in G3, so that hiding or showing the lines or the rings, or a tap during
//   the lines, does not work the rings out again.  The progress line counts, and says that a charge can be dragged at any
//   time.  The probe's numbers say "about" where they are rounded.  Help says that a line can also come in from far
//   away or stop where the field is 0, that rings above 750 volts are left out, and that FD_VALS holds how many
//   charges there are; it opens at the page about the screen in sight.
''')
r('LOCAL vxShL, vxShV, vxDirty;\n', 'LOCAL vxShL, vxShV, vxDirty;\n// ---- beta ver02: 1 when G3 holds the grid, the discs and the rings of\n//      these charges ----\nLOCAL vxRgOK;\n')
r('step in that second\n//   direction.  A line stops on a - charge\'s disc, far off the\n//   screen, where the field is 0, or after 400 steps.', 'step in that second\n//   direction.  A line stops on a - charge\'s disc, far off the\n//   screen, where the field is 0 (its direction turns around), or\n//   after 400 steps.')
# ---- a line stops where the field turns around
r('''  LOCAL trMX, trMY, trEnd;
''', '''  LOCAL trMX, trMY, trEnd, trOX, trOY;
''')
r('  trEnd := 0; trS := 0; trGo := 1;\n', '  trEnd := 0; trS := 0; trGo := 1; trOX := 0; trOY := 0;\n')
r('''      IF trE < 1E-12 THEN trEnd := -1; trGo := 0; END;
    END;
    IF trGo == 1 THEN
      // the step: a quarter''', '''      IF trE < 1E-12 THEN trEnd := -1; trGo := 0; END;
    END;
    IF trGo == 1 AND trOX * vxEx + trOY * vxEy < 0 THEN
      // beta ver02: the direction turned around, so the last step went
      // past the point where the field is 0: half of it is taken back
      trEnd := -1; trGo := 0;
      vxTrX(vxTrN) := (vxTrX(vxTrN) + vxTrX(vxTrN - 1)) / 2; vxTrY(vxTrN) := (vxTrY(vxTrN) + vxTrY(vxTrN - 1)) / 2;
    END;
    IF trGo == 1 THEN
      trOX := vxEx; trOY := vxEy;
      // the step: a quarter''')
r('''      IF trE < 1E-12 THEN trEnd := -1; trGo := 0; END;
    END;
    IF trGo == 1 THEN
      // ... and''', '''      IF trE < 1E-12 OR trOX * vxEx + trOY * vxEy < 0 THEN trEnd := -1; trGo := 0; END;
    END;
    IF trGo == 1 THEN
      trOX := vxEx; trOY := vxEy;
      // ... and''')
# ---- only a press with a job stops the drawing
r('''  IF plK > -1 THEN vxHK := plK; RETURN 1; END;
''', '''  // beta ver02: only the keys that have a job: Esc, Enter, + and -
  IF plK == 4 OR plK == 30 OR plK == 50 OR plK == 45 THEN vxHK := plK; RETURN 1; END;
''')
r('''  IF SIZE(plM1) > 0 THEN
    vxHK := -1;''', '''  IF SIZE(plM1) == 0 THEN RETURN 0; END;
  IF plM1(2) >= 16 THEN
    vxHK := -1;''')
r('// While the picture is drawn: a key or a finger stops the drawing,\n', '// While the picture is drawn: a key with a job, or a finger below\n// the band at the top, stops the drawing,\n')
r('      vxShow("Drawing the volt rings ...");\n', '      vxShow("Volt rings: " + vxF(IP(100 * rgJ / 26), 0) + "%.  You can drag a charge at any time.");\n')
r('  LOCAL lnA, lnI, lnNew;\n  vxAA := {}; vxAC := {};\n', '  LOCAL lnA, lnI, lnNew, lnDn, lnAll;\n  vxAA := {}; vxAC := {}; lnDn := 0; lnAll := 0;\n  FOR lnC FROM 1 TO vxN DO lnAll := lnAll + 12 * MAX(0, vxQ(lnC)); END;\n')
r('        vxPlotTr(1);\n        vxShow("Drawing the field lines ...");\n', '        vxPlotTr(1);\n        lnDn := lnDn + 1;\n        vxShow("Field lines: " + vxF(lnDn, 0) + " of " + vxF(lnAll, 0) + ".  You can drag a charge at any time.");\n')
r('        vxPlotTr(-1);\n        vxShow("Drawing the field lines ...");\n', '        vxPlotTr(-1);\n        vxShow("Lines that come in: " + vxF(lnI, 0) + " of " + vxF(SIZE(lnNew), 0) + " for charge " + vxLt(lnC) + ".");\n')
S.cut('  DIMGROB_P(G2, 320, 240, vxWHT);\n  vxGridCm(2);\n', '  IF vxShL == 1 THEN\n    IF vxLines()', '''  DIMGROB_P(G2, 320, 240, vxWHT);
  IF vxShV == 1 AND vxRgOK == 1 THEN
    // beta ver02: the rings of these charges are ready
    BLIT_P(G2, 0, 0, G3);
  ELSE
    vxGridCm(2);
    // the discs first, without their letters, so that the lines are seen
    // to leave them; the discs again on top at the end, with the letters
    vxChg(2, 0);
    IF vxShV == 1 THEN
      IF vxRings() == 0 THEN RETURN 0; END;
      DIMGROB_P(G3, 320, 240, vxWHT);
      BLIT_P(G3, 0, 0, G2);
      vxRgOK := 1;
    END;
  END;
''')
r('// a key or a finger stopped it (vxHK holds the press).\n', '// a key or a finger stopped it (vxHK holds the press).\n')
r('    vxSel := prI; vxDirty := 1;\n', '    vxSel := prI; vxDirty := 1; vxRgOK := 0;\n'); r('  vxSel := vxN; vxDirty := 1;\n', '  vxSel := vxN; vxDirty := 1; vxRgOK := 0;\n'); r('vxSel := 0; vxDirty := 1;\n  RETURN 1;', 'vxSel := 0; vxDirty := 1; vxRgOK := 0;\n  RETURN 1;'); r('THEN vxDirty := 1; END;\n  RETURN 1;', 'THEN vxDirty := 1; vxRgOK := 0; END;\n  RETURN 1;'); r('vxPX := -1; vxPY := -1; vxDirty := 1;\nEND;', 'vxPX := -1; vxPY := -1; vxDirty := 1; vxRgOK := 0;\nEND;')
# ---- the probe
r('// A charge as text: "+2 nC"', '''// beta ver02: a number of the probe with its sign: "= 0" when it is
// exact, and "about 12,300" when it is rounded.
vxAb(abV)
BEGIN
  LOCAL abR, abK;
  abK := 0;
  IF ABS(abV) >= 1 THEN abK := vxPw(ABS(abV)); END;
  abR := ROUND(abV * 10 ^ (2 - abK), 0) / 10 ^ (2 - abK);
  IF ABS(abR - abV) < 0.0000001 THEN RETURN "= " + vxSig(abV); END;
  RETURN "about " + vxSig(abV);
END;

// A charge as text: "+2 nC"''')
r('"Probe: E = " + vxSig(vxPE) + " N/C and V = " + vxSig(vxPV) + " volts"', '"Probe: E " + vxAb(vxPE) + " N/C, V " + vxAb(vxPV) + " volts"')
# ---- help
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'vxPgEnd'); assert len(pg) == 4
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
def down(k, y0, d): pg[k] = re.sub(r', (\d+), (vx[A-Z]+)\);', lambda m: ', %d, %s);' % (int(m[1]) + (d if int(m[1]) >= y0 else 0), m[2]), pg[k])
down(1, 144, 13); e(1, 'Each line starts on a +", 113, vxLINE);\n  vxLn("charge and ends on a " + vxMn + " charge or runs off the screen.", 126, vxLINE);\n', 'A line leaves a + charge", 113, vxLINE);\n  vxLn("or comes in from far away.  It ends on a " + vxMn + " charge, runs off", 126, vxLINE);\n  vxLn("the screen, or stops where the push is 0.", 139, vxLINE);\n')
e(2, 'So 1 nC gives", 113, vxBLUE);\n  vxLn("E = 89,900 N/C and V = 899 volts 1 cm away.  Each square', 'So 1 cm from", 113, vxBLUE);\n  vxLn("1 nC, E is about 89,900 N/C and V about 899.  Each square')
down(3, 162, 16); e(3, 'the rings crowd together, the push is strongest.", 144, vxGRN);\n', 'the rings crowd together, the push is strongest.  Rings above", 144, vxGRN);\n  vxLn("750 volts are left out, so there are none close to a charge.", 157, vxGRN);\n')
e(4, 'FD_VALS in Home holds the charges, the net charge in nC,', 'FD_VALS in Home holds how many charges, the net charge in nC,'); e(4, 'Written new for the Prime; a teaching aid.", 193', 'It shows charges at rest, in a flat picture, 6 at most.  A", 191, vxORNG);\n  vxLn("teaching aid, not validated for any other use.", 204')
S.t = S.t[:i] + hlp.join(pg, 'vx', 'vxPgEnd') + S.t[j:]
r('  IF muI == 6 THEN vxHelp(); END;', '  IF muI == 6 THEN vxHelp(1); END;'); r('    IF mnAct == 5 THEN vxHelp(); END;', '    IF mnAct == 5 THEN vxHelp(IFTE(vxSel > 0, 3, IFTE(vxPX >= 0, 2, 1))); END;')
# ---- the opening page and the main loop
r('"beta ver01", G1', '"beta ver02", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('Drag a charge with your finger, and the field is drawn"', 'What to do: drag a charge with your finger.  The field is drawn"')
r('Help page 4 tells how the picture is drawn.", G1, 14, 128, 1, vxGRN, 292);', 'Help page 4 tells how the picture is drawn.", G1, 14, 128, 1, vxGRN, 292);\n  TEXTOUT_P("The first picture takes about 20 seconds on a G1.  You can", G1, 14, 148, 1, vxMAG, 292);\n  TEXTOUT_P("drag a charge at any time; it need not be finished.", G1, 14, 161, 1, vxMAG, 292);')
r('  LOCAL mnM1;\n', '  LOCAL mnM1, mnNew;\n'); r('  vxWelcome();\n  mnGo := 1;\n', '  vxWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('THEN vxDirty := 0; vxProbe(); END;', 'THEN vxDirty := 0; vxProbe(); mnNew := 1; END;')
r('      vxVals();\n      vxDraw();\n      vxNote := "";                      // a note lasts one frame\n', '      // beta ver02: a key or a tap without a job draws nothing\n      IF mnNew == 1 THEN vxVals(); vxDraw(); vxNote := ""; END;   // a note lasts one frame\n      mnNew := 0;\n')
r('          vxPress(vxHX, vxHY);\n', '          vxPress(vxHX, vxHY); mnNew := 1;\n'); r('IF mnK == 50 THEN vxStep(1); END;', 'IF mnK == 50 THEN vxStep(1); mnNew := 1; END;'); r('IF mnK == 45 THEN vxStep(-1); END;', 'IF mnK == 45 THEN vxStep(-1); mnNew := 1; END;')
r('    IF mnAct == 1 THEN vxAdd(1); END;', '    IF mnAct > 0 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN vxAdd(1); END;')
S.save()
META = dict(changed=[
 ('A field line stops where the field is 0.', 'Between two + charges the lines along the middle ran past the point where the field is 0, up to 0.43 cm into the side of the other charge, and shook back and forth there for hundreds of steps. No field line does that. A line now ends where its direction turns around.'),
 ('A key or a tap without a job no longer stops the drawing.', 'Any key did, and the whole picture, about 20 s on a G1, started again.'),
 ('The volt rings are kept.', 'Hiding or showing the lines, or putting the probe down while the lines are drawn, no longer works the rings out again (about 11 s).'),
 ('The progress line counts:', '"Volt rings: 57%", "Field lines: 5 of 12", and says that a charge can be dragged at any time.'),
 ('The probe says "about" where its numbers are rounded.', 'They have three digits, so 12,258 N/C stood as "E = 12,300 N/C".'),
 ('Help 1 says that a line can come in from far away.', 'It said that each line starts on a + charge, which a lone − charge denies.'),
 ('Help 3 says that rings above 750 volts are left out,', 'so there are none in the space nearest a charge, where the push is strongest.'),
 ('Help 4 says that FD_VALS holds how many charges there are,', 'and what the program does not do. Help opens at page 3 when a charge is picked, at page 2 with the probe, and otherwise at page 1; the left key goes back.'),
 ('The opening page says what to do first, and how long the first picture takes.', 'A key or a tap without a job draws nothing.')],
 fixed=[('Field lines ran past the point where the field is 0 and shook there', 'The steps have a length of up to 6 pixels, so one of them jumped over the point, and the next one jumped back'),
  ('Any key during the drawing started it all over', 'Every press was kept for the main loop, also one without a job'),
  ('Help said that each line starts on a + charge', 'The sentence was written for the opening picture')],
 steps=['The opening page: every line is whole. Time the first picture.', 'While it is drawn, press a number key: the drawing goes on.', 'Menu, Other charges, Two + charges: the lines in the middle stop near the middle and do not cross it.', 'Menu, Hide the field lines: at once. Show them again: only the lines are drawn.', 'Tap empty space: "Probe: E about ... N/C, V about ... volts" is whole.', 'One charge of −1 nC alone (pick A, Delete): 12 lines come in from the edge.', 'Help 1 to 4: every line is whole. With a charge picked, Help opens page 3.'],
 choices=[('Rings only up to 750 volts', 'help page 3 says so'), ('The number of lines is 12 for each nC', 'a picture\'s choice: the header says so, and the lines are not counted on the screen')],
 limits='Whether an arrowhead points the right way in every case with 12 digits was seen in simulation only. The times were worked out from the number of steps, not measured. The sources were not opened again.',
 book=['The programmers\' section may show a picture of two + charges or quote "E = ... N/C" from the band: both read otherwise now.', 'The version number stands in `extras/showcase/README.md`; the checked zip there is still beta ver01\'s.'],
 same='No field, voltage or ring is worked out in another way.')
