"""fix_HotSpotLab.py: HotSpotLab, the small faults (round 127)"""
from pk import *
S = Prg('HotSpotLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, a small fault of the Virtual Calculator check: "The red square is the busiest one" was
//   not true when several squares shared the highest count, which happens in two random maps of five.  All of them now have
//   the red edge, and the line says how many.  With seed 0 the note no longer speaks of a new seed.
''')
r('''  dwR := IP((jzMxI - 1) / 6); dwC := jzMxI - 1 - 6 * dwR;
  RECT_P(G1, 4 + 24 * dwC, 34 + 24 * dwR, 28 + 24 * dwC, 58 + 24 * dwR, jzRED, jzShade(jzMxC));
  RECT_P(G1, 5 + 24 * dwC, 35 + 24 * dwR, 27 + 24 * dwC, 57 + 24 * dwR, jzRED, jzShade(jzMxC));
''', '''  // beta ver04: every square with the highest count, not the first alone
  dwN := 0;
  FOR dwI FROM 1 TO 36 DO
    IF jzCt(dwI) == jzMxC THEN
      dwN := dwN + 1;
      dwR := IP((dwI - 1) / 6); dwC := dwI - 1 - 6 * dwR;
      RECT_P(G1, 4 + 24 * dwC, 34 + 24 * dwR, 28 + 24 * dwC, 58 + 24 * dwR, jzRED, jzShade(jzMxC));
      RECT_P(G1, 5 + 24 * dwC, 35 + 24 * dwR, 27 + 24 * dwC, 57 + 24 * dwR, jzRED, jzShade(jzMxC));
    END;
  END;
''')
r('  LOCAL dwI, dwX, dwY, dwR, dwC;\n  DIMGROB_P(G1, 320, 240, jzWHT);\n  TEXTOUT_P("HotSpotLab: 72', '  LOCAL dwI, dwX, dwY, dwR, dwC, dwN;\n  DIMGROB_P(G1, 320, 240, jzWHT);\n  TEXTOUT_P("HotSpotLab: 72')
r('''    TEXTOUT_P("The red square is the busiest one.", G1''', '''    TEXTOUT_P(IFTE(dwN == 1, "The red square is the busiest one.", "The " + jzF(dwN, 0) + " red squares share the highest count."), G1''')
r('''  jzNote := "New dots with the new seed.";
''', '''  jzNote := IFTE(seS == 0, "New dots, without a seed.", "New dots with the new seed.");
''')
S.save()
