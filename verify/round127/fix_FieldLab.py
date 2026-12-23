"""fix_FieldLab.py: FieldLab, the small faults (round 127)"""
from pk import *
S = Prg('FieldLab', 2, 'extras/showcase'); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: after Delete the note says that the
//   letters after the charge that went have moved up; a letter beside a disc stands on a white ground, so that it can be read
//   on field lines; and Help in the menu opens at the page about the screen, as the touch key does.
''')
r('''  vxNote := "Charge " + vxLt(vxSel) + " was taken out.";
''', '''  vxNote := "Charge " + vxLt(vxSel) + " was taken out" + IFTE(vxSel < vxN, "; the letters after it moved up.", ".");
''')
r('''      IF chL == 1 THEN TEXTOUT_P(vxLt(chI), G2, chT, chU, 1, vxBLK, 8); END;
''', '''      IF chL == 1 THEN RECT_P(G2, chT - 1, chU + 1, chT + 6, chU + 10, vxWHT, vxWHT); TEXTOUT_P(vxLt(chI), G2, chT, chU, 1, vxBLK, 8); END;
''')
r('''      IF chL == 1 THEN TEXTOUT_P(vxLt(chI), G1, chT, chU, 1, vxBLK, 8); END;
''', '''      IF chL == 1 THEN RECT_P(G1, chT - 1, chU + 1, chT + 6, chU + 10, vxWHT, vxWHT); TEXTOUT_P(vxLt(chI), G1, chT, chU, 1, vxBLK, 8); END;
''')
r('''  IF muI == 6 THEN vxHelp(1); END;
''', '''  IF muI == 6 THEN vxHelp(IFTE(vxSel > 0, 3, IFTE(vxPX >= 0, 2, 1))); END;
''')
S.save()
