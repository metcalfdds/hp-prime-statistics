"""fix_TrussLab.py: builds TrussLab beta ver02 from beta ver01 (round 120)"""
from pk import *
import hlp
S = Prg('TrussLab', 1, d='extras/showcase'); r = S.r
S.head('''// beta ver02 (22 Dec 2026): Round 120: THE FOUR-POINT STANDARD.  Help page 2 said that the Pratt's diagonals are stretched and its
//   uprights squeezed; with the load in the middle, as the page asks, that holds for the four inner diagonals and for
//   two uprights (its two leaning end bars are squeezed, and three uprights have no force).
//   The plot's scale showed the largest force with both signs, also for a bar that is never squeezed or never
//   stretched; it shows now only the side that occurs.  The two supports have two decimals: 28.75 and 31.25 for a load
//   of 60 stood as 28.8 and 31.3.  The line over the bridge says what to do.  "Meter" is spelled as in the rest.
//   Help opens at page 2 with the Pratt and the Howe, and a key or a tap without a job draws nothing.
''')
r('"Blue = tension (stretched).  Red = compression (squeezed)."', '"Drag the load, or tap a bar.  Blue = stretched, red = squeezed."')
r('// The name of bar nmB:', '''// beta ver02: a support's force with two decimals, so that the two add up
// to the load.
jwKN2(kpV)
BEGIN
  RETURN jwF(kpV + 0.0000001, 2);
END;

// The name of bar nmB:''')
r('TEXTOUT_P(jwKN(jwRA) + " kN up"', 'TEXTOUT_P(jwKN2(jwRA) + " kN up"'); r('jwRt(jwKN(jwRB) + " kN up"', 'jwRt(jwKN2(jwRB) + " kN up"')
# ---- the plot's scale
r('  LOCAL plY0, plY1, plXz, plNow, plF, plP;\n', '  LOCAL plY0, plY1, plXz, plNow, plP;\n  LOCAL plHi, plLo;\n')
r('  plS := 0;\n  FOR plK FROM 1 TO 5 DO plS := MAX(plS, ABS(jwI(jwSel, plK))); END;\n', '''  // beta ver02: plHi and plLo, the largest pull and the largest push
  plHi := 0; plLo := 0;
  FOR plK FROM 1 TO 5 DO plHi := MAX(plHi, jwI(jwSel, plK)); plLo := MAX(plLo, -jwI(jwSel, plK)); END;
  plS := MAX(plHi, plLo);
''')
r('    jwRt("+" + jwKN(plS), 37, 156, jwBLUE);\n', '    IF plHi * jwP >= 0.05 THEN jwRt("+" + jwKN(plS), 37, 156, jwBLUE); END;\n'); r('    jwRt(jwMn + jwKN(plS), 37, 198, jwRED);\n', '    IF plLo * jwP >= 0.05 THEN jwRt(jwMn + jwKN(plS), 37, 198, jwRED); END;\n')
# ---- help
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'jwPgEnd'); assert len(pg) == 4
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(2, '"diagonals the other way: now they are stretched, and the"', '"diagonals the other way: now the four inner ones are"'); e(2, '"uprights are squeezed."', '"stretched, and two of the uprights are squeezed."')
e(3, 'half a metre.', 'half a meter.')
e(3, '"picked bar\'s force for every place of the load.  Engineers"', '"picked bar\'s force for every place of the load, up when it"'); e(3, '"call this plot the bar\'s influence line."', '"is stretched and down when it is squeezed (influence line)."')
S.t = S.t[:i] + hlp.join(pg, 'jw', 'jwPgEnd') + '\n' + S.t[j:]
r('  IF muI == 6 THEN jwHelp(); END;', '  IF muI == 6 THEN jwHelp(1); END;'); r('    IF mnAct == 5 THEN jwHelp(); END;', '    IF mnAct == 5 THEN jwHelp(IFTE(jwType == 1, 1, 2)); END;')
# ---- the opening page and the main loop
r('"beta ver01", G1', '"beta ver02", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('worked out.", G1, 14, 128, 1, jwGRN, 292);', 'worked out.", G1, 14, 128, 1, jwGRN, 292);\n  TEXTOUT_P("What to do: drag the load to and fro, then tap Truss.", G1, 14, 148, 1, jwMAG, 292);\n  TEXTOUT_P("A teaching aid: not for the design of any structure.", G1, 14, 168, 1, jwRED, 292);')
r('  LOCAL mnX, mnY;\n', '  LOCAL mnX, mnY, mnNew;\n'); r('  jwWelcome();\n  mnGo := 1;\n', '  jwWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    jwForce();\n    jwVals();\n    jwDraw();\n    jwNote := "";                      // a note lasts one frame\n', '    // beta ver02: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN jwForce(); jwVals(); jwDraw(); jwNote := ""; END;\n    mnNew := 1;\n')
r('        mnAct := MIN(6, IP(mnX / 53.4) + 1);\n      ELSE\n        IF mnY >= 40 THEN jwPress(mnX, mnY); ELSE jwDrain(); END;', '        mnAct := MIN(6, IP(mnX / 53.4) + 1);\n      ELSE\n        IF mnY >= 40 THEN jwPress(mnX, mnY); ELSE jwDrain(); mnNew := 0; END;')
r('    ELSE\n      IF mnK == 4 THEN mnGo := 0; END;                     // Esc = quit\n', '    ELSE\n      IF POS({4, 30, 7, 8, 2, 12, 50, 45}, mnK) == 0 THEN mnNew := 0; END;\n      IF mnK == 4 THEN mnGo := 0; END;                     // Esc = quit\n')
S.save()
META = dict(changed=[
 ('Help page 2 says what the Pratt shows:', '"now the four inner ones are stretched, and two of the uprights are squeezed." It said that the diagonals are stretched and the uprights squeezed; with the load in the middle the two leaning end bars are red and three uprights have no force.'),
 ('The scale of the plot shows only what occurs.', 'A red "−72.2" stood beside a bar that is never squeezed.'),
 ('The two supports add up to the load:', '28.75 and 31.25 kN for 60 kN. They stood as 28.8 and 31.3.'),
 ('The line over the bridge says what to do:', '"Drag the load, or tap a bar.  Blue = stretched, red = squeezed." The words tension and compression stand in the line of the picked bar and on help page 1.'),
 ('"Half a meter",', 'spelled as the rest of the program.'),
 ('Help opens at page 2 with the Pratt and the Howe,', 'and the left key goes back. A key or a tap without a job draws nothing.'),
 ('The opening page says what to do first,', 'and that the program is not for the design of any structure.')],
 fixed=[('Help described the Pratt\'s forces, and the page showed others', 'The sentence held for the inner bars only'),
  ('A force of the wrong sign on the scale of the plot', 'The largest size was printed with both signs')],
 steps=['The opening page: every line is whole.', 'Drag the load to 11.5 m with 60 kN: "31.25 kN up" on the left and "28.75 kN up" on the right are whole.', 'Tap a bottom bar: the scale shows "+" and 0, no red number. Tap a top bar: a red number and 0, no blue one. Tap a diagonal near the middle: both.', 'Truss (Pratt), the load in the middle: four inner diagonals blue, two uprights red, the end bars red. Help opens at page 2 and says so.', 'The line "Drag the load, or tap a bar.  Blue = stretched, red = squeezed." is whole.'],
 choices=[('The bars weigh nothing, and the load stands on the bottom joints by the lever rule', 'help page 4 says how the forces are worked out')],
 limits='The history on help page 2 was not looked up again.',
 book=['Where the text quotes help page 2 on the Pratt, it reads otherwise now.', 'A picture of the page, of the opening page or of help pages 2 and 3 needs a new capture.', 'The version number stands in `extras/showcase/README.md`.'],
 same='Every force, the colors, the widths and the plot are worked out as before.')
