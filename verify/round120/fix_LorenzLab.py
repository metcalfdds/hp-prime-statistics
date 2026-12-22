"""fix_LorenzLab.py: builds LorenzLab beta ver03 from beta ver02 (round 120)"""
from pk import *
import hlp
S = Prg('LorenzLab', 2, d='extras/showcase'); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 120: THE FOUR-POINT STANDARD.  Help page 3 said that the 20 points start within 0.001 of one another,
//   and the page showed a widest gap of 0.0016: each of x, y and z is within 0.001 of path 1's, so a point is up to
//   0.0017 from it.  The page of the gap explained its magenta line also when there is none (one path, or rho = 14);
//   for rho = 14 it now says what the picture shows.  Help opens at the page about the screen in sight, the opening page
//   says what to do first, and a key without a job draws nothing.
''')
r('    TEXTOUT_P("Magenta line: 10 times wider every 2.5 of time.  Esc = quit", G1, 4, 205, 1, zxFOOT, 312);\n', '''    // beta ver03: the magenta line is named only where it is drawn
    IF zxNP > 1 AND zxR == 28 THEN
      TEXTOUT_P("Magenta line: 10 times wider every 2.5 of time.  Esc = quit", G1, 4, 205, 1, zxFOOT, 312);
    ELSE
      TEXTOUT_P(IFTE(zxNP > 1, "The gap shrinks.  Below 0.0001 the line stays at the bottom.", "Ent = menu, Esc = quit"), G1, 4, 205, 1, zxFOOT, 312);
    END;
''')
# ---- help
i = S.t.index('// The five pages of help.'); j = S.t.index('// Soft key Menu (and the Enter key)'); pg = hlp.split(S.t[i:j], 'zxPgEnd'); assert len(pg) == 5
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(3, '"Menu, A cloud of 20 paths starts 20 points within 0.001 of one"', '"Menu, A cloud of 20 paths starts 20 points, each less than 0.002"'); e(3, '"another. For a while the cloud stays one dot, and a forecast is"', '"from the first. For a while the cloud stays one dot; a forecast is"')
S.t = S.t[:i] + hlp.join(pg, 'zx', 'zxPgEnd') + S.t[j:]
r('  IF muI == 5 THEN zxHelp(); END;', '  IF muI == 5 THEN zxHelp(1); END;'); r('      IF mnAct == 5 THEN zxHelp(); END;', '      IF mnAct == 5 THEN zxHelp(IFTE(zxR == 14, 4, IFTE(zxNP == 20, 3, IFTE(zxView == 2, 2, 1)))); END;')
# ---- the opening page and the main loop
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('forensic or legal use.", G1, 14, 150, 1, zxORNG, 292);', 'forensic or legal use.", G1, 14, 150, 1, zxORNG, 292);\n  TEXTOUT_P("What to do: tap Go, and watch the magenta twin leave the blue.", G1, 14, 170, 1, zxMAG, 292);')
r('  LOCAL mnX, mnY;\n', '  LOCAL mnX, mnY, mnNew;\n'); r('  zxWelcome();\n  mnGo := 1;\n', '  zxWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    zxVals();\n    zxDraw();\n    zxNote := "";                        // a note lasts one frame\n', '    // beta ver03: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN zxVals(); zxDraw(); zxNote := ""; END;\n    mnNew := 1;\n')
r('        IF mnK == 4 THEN mnGo := 0; END;                     // Esc = quit\n', '        IF mnK <> 4 AND mnK <> 30 THEN mnNew := 0; END;\n        IF mnK == 4 THEN mnGo := 0; END;                     // Esc = quit\n')
S.save()
META = dict(changed=[
 ('Help page 3 gives the size of the cloud at the start:', '"20 points, each less than 0.002 from the first." It said within 0.001 of one another, and the page showed "widest gap now 0.0016".'),
 ('The page of the gap names its magenta line only where it is drawn.', 'With one path, and with rho = 14, it explained a line that was not there. For rho = 14 it says "The gap shrinks.  Below 0.0001 the line stays at the bottom."'),
 ('Help opens at the page about the screen in sight:', 'page 2 from the gap, page 3 with the cloud, page 4 with rho = 14; the left key goes back.'),
 ('The opening page says what to do first,', 'and a key without a job draws nothing.')],
 fixed=[('Help gave the cloud half its size', '0.001 is the most for each of x, y and z, not for the distance'),
  ('A line of text about a magenta line that was not drawn', 'The text did not ask whether the line is drawn')],
 steps=['The opening page: every line is whole.', 'Menu, A cloud of 20 paths: "20 paths began together; widest gap now 0.001..." or less. Help opens at page 3; its first two lines are whole.', 'Gap with twins and rho = 28: the line about the magenta line. Menu, rho = 14, +10, Gap: "The gap shrinks.  Below 0.0001 the line stays at the bottom." is whole.', 'Menu, One path, Gap: "Ent = menu, Esc = quit".'],
 choices=[('Steps of 0.01 by the Runge-Kutta rule, and 12 digits', 'help pages 4 and 5 say so, and that the path after about 20 units of time is not the one that more digits would give')],
 limits='Lorenz\'s paper and book were not read.',
 book=['Where the text says that the 20 points start within 0.001 of one another, it is less than 0.002 from the first.', 'A picture of the opening page, of the page of the gap or of help page 3 needs a new capture.', 'The version number stands in `extras/showcase/README.md`.'],
 same='The three rules, the steps, the paths and the gap are worked out as before.')
