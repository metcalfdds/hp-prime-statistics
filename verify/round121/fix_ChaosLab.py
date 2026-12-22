"""fix_ChaosLab.py: builds ChaosLab beta ver04 from beta ver03 (round 121)"""
from pk import *
import hlp
S = Prg('ChaosLab', 3, d='extras/showcase'); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 121: THE FOUR-POINT STANDARD.  Menu, Colors, Menu, Probabilities and Menu, Corners clear up to
//   20,000 points, and a note now says so.  With all points blue the fern's page still said that each color is one of its
//   four moves.  Help page 4 said that each move of the fern turns, shrinks and shifts; the stem's move only shrinks.
//   Help opens at the page about the picture in sight, and the left key goes back.  A key or a tap without a job draws
//   nothing.  The opening page says what to do first.
''')
r('  kgLoad := 1 - kgLoad;\n  kgChances();\n  kgClear();\n', '  kgLoad := 1 - kgLoad;\n  kgChances();\n  kgClear();\n  kgNote := IFTE(kgLoad == 1, "Corner A now has the probability 1/2.  The points start again.", "The corners now have equal probabilities.  The points start again.");\n')
r('    kgByC := 1 - kgByC;\n    kgClear();\n', '    kgByC := 1 - kgByC;\n    kgClear();\n    kgNote := "The colors have changed.  The points start again.";\n')
r('  IF muI == 4 THEN kgSetRule(kgRule); END;', '  IF muI == 4 THEN\n    kgSetRule(kgRule);\n    kgNote := IFTE(kgFern == 1, "The fern has no corners.  The points start again.", "The corners are back in their places.  The points start again.");\n  END;')
r('"Colors: one for each corner")', '"Colors: one for each " + IFTE(kgFern == 1, "move", "corner"))')
r('    kgBand("Fern: " + btP + ".  Each color is one of its four moves.", kgGRAY);', '    kgBand("Fern: " + btP + IFTE(kgByC == 1, ".  Each color is one of its four moves.", ".  All points are blue."), kgGRAY);')
# ---- help
i = S.t.index('// The five pages of help.  Esc'); j = S.t.index('// Soft key Menu (and the Enter key).'); pg = hlp.split(S.t[i:j], 'kgPgEnd'); assert len(pg) == 5
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(4, '"The fern has no corners. It has four moves, and each move"', '"The fern has no corners. It has four moves. Each move shrinks"'); e(4, '"turns the point, shrinks its distance, and shifts it. One move"', '"the picture, and most of them also turn and shift it. One move"')
S.t = S.t[:i] + hlp.join(pg, 'kg', 'kgPgEnd') + S.t[j:]
r('  IF muI == 5 THEN kgHelp(); END;', '  IF muI == 5 THEN kgHelp(kgHlpAt()); END;'); r('    IF mnAct == 5 THEN kgHelp(); END;', '    IF mnAct == 5 THEN kgHelp(kgHlpAt()); END;')
r('// Soft key Menu (and the Enter key).', '''// The page of help about the picture in sight: 3 for the bars, 4 for
// the fern, 1 for the game.
kgHlpAt()
BEGIN
  IF kgView == 2 THEN RETURN 3; END;
  RETURN IFTE(kgFern == 1, 4, 1);
END;

// Soft key Menu (and the Enter key).''')
# ---- the opening page and the main loop
r('"beta ver03", G1', '"beta ver04", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('validated for forensic or legal use.", G1, 14, 137, 1, kgORNG, 292);', 'validated for forensic or legal use.", G1, 14, 137, 1, kgORNG, 292);\n  TEXTOUT_P("What to do: tap Step five times, and then +1,000.", G1, 14, 160, 1, kgMAG, 292);')
r('  LOCAL mnX, mnY;\n', '  LOCAL mnX, mnY, mnNew;\n'); r('  mnGo := 1;\n', '  mnGo := 1; mnNew := 1;\n')
r('    kgVals();\n    kgDraw();\n    kgNote := "";                        // a note lasts one frame\n', '    // beta ver04: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN kgVals(); kgDraw(); kgNote := ""; END;\n    mnNew := 0;\n')
r('IF mnY >= 16 THEN kgPress(mnX, mnY); ELSE kgDrain(); END;', 'IF mnY >= 16 AND kgView == 1 THEN kgPress(mnX, mnY); mnNew := 1; ELSE kgDrain(); END;')
r('IF mnK == 50 THEN kgAdd(100, 1); END;   ', 'IF mnK == 50 THEN kgAdd(100, 1); mnNew := 1; END;   '); r('IF mnK == 45 THEN kgClear(); END;   ', 'IF mnK == 45 THEN kgClear(); mnNew := 1; END;   ')
r('    IF mnAct == 1 THEN kgStep1(); END;', '    IF mnAct > 0 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN kgStep1(); END;')
S.save()
META = dict(changed=[
 ('Three menu items say that the points start again:', 'Colors, Probabilities and Corners. They cleared up to 20,000 points without a word.'),
 ('The page of the fern says "All points are blue" when they are.', 'It said that each color is one of its four moves, and the menu offered "one for each corner" for a fern that has none.'),
 ('Help page 4:', 'each move shrinks the picture, and most of them also turn and shift it. It said that each move does all three; the move of the stem does not.'),
 ('Help opens at the page about the picture in sight:', 'page 3 from the bars, page 4 from the fern. The left key goes back.'),
 ('A key or a tap without a job draws nothing.', 'The page was drawn again.'),
 ('The opening page says what to do first:', 'tap Step five times, and then +1,000.')],
 fixed=[('Three menu items cleared the picture without saying so', 'No note was written for them'),
  ('"Each color is one of its four moves" on a fern with all points blue', 'The sentence did not look at the setting of the colors')],
 steps=['The opening page: every line is whole.', '+1,000, then Menu, Colors: "The colors have changed.  The points start again."', 'Menu, Probabilities, twice: both notes are whole.', 'Rule, Fern: "... All points are blue." while Colors is at all blue. Help opens at page 4; its first three lines are whole.', 'Bars, then Help: it opens at page 3.', 'Drag a corner: the pattern follows the finger as before.'],
 choices=[('20,000 points at most', 'the note at the limit says so'), ('The rule with no corner twice and the fern keep their own probabilities', 'a note says so when Menu, Probabilities is tapped')],
 limits='Barnsley (1988) and Sierpinski (1915) were not read, as the notes at the top of the program say.',
 book=['A picture of the opening page or of help page 4 needs a new capture.'],
 same='The rules, the moves, the picture and KG_VALS are the same as before.')
