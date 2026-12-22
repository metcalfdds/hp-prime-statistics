"""fix_GraphLab.py: builds GraphLab beta ver02 from beta ver01 (round 119)"""
from pk import *
import hlp
S = Prg('GraphLab', 1); r = S.r
S.head('''// beta ver02 (22 Dec 2026): Round 119: THE FOUR-POINT STANDARD.  With two equal numbers and an axis above 0 the page said that
//   the bars exaggerate, where there is no change to exaggerate.  The size of the picture was worked out from its
//   whole pixels, so 2.01 times the area stood above 100.0% more; the exact size is printed now.  The lie factor
//   has two decimals, because 1.02 was shown as 1.0, an honest graph, over a line in red.
//   "The eye judges a picture by its area, not by its height" was too strong: people judge a big area as somewhat smaller
//   than it is.  Help opens at the page about the screen in sight, and a key or a tap without a job draws nothing.
''')
r('"The axis does not start at 0, so the bars exaggerate."', 'IFTE(vzV2 == 1000, "With no change between the numbers, no bar can exaggerate.", "The axis does not start at 0, so the bars exaggerate.")')
r('"Lie factor: " + vzF(vzLie(), 1) + " (the bars', '"Lie factor: " + vzF(vzLie(), 2) + " (the bars'); r('"Lie factor: " + vzF(vzLie2(), 1) + " (the area', '"Lie factor: " + vzF(vzLie2(), 2) + " (the area')
r('", lie factor " + vzF(vzLie(), 1) + "; pictures, lie factor " + vzF(vzLie2(), 1) + "; see GR_VALS"', '", lie factor " + vzLieT(vzLie()) + "; pictures, lie factor " + vzLieT(vzLie2()) + "; see GR_VALS"')
r('// The highest start of the axis: 20 below', '''// beta ver02: a lie factor in the words of the end; without a change
// there is none.
vzLieT(ltV)
BEGIN
  IF ltV == 0 THEN RETURN "none"; END;
  RETURN vzF(ltV, 2);
END;

// The highest start of the axis: 20 below''')
r('  RETURN ((vzV2 - 1000) / (1000 - vzAx)) / ((vzV2 - 1000) / 1000);', '  // beta ver02: the same, with this year\'s number canceled\n  RETURN 1000 / (1000 - vzAx);')
# ---- the pictures
r('  LOCAL pdS;\n', '  LOCAL pdS, pdE;\n'); r('  pdS := vzSide();\n', '  pdS := vzSide();\n  // beta ver02: the exact size, not that of the whole pixels\n  pdE := vzR / 10;\n  IF vzMode == 2 THEN pdE := pdE ^ 0.5; END;\n')
r('"Its picture is " + vzF(pdS / 24, 2) + " times"', '"Its picture is " + vzF(pdE, 2) + " times"'); r('vzF((pdS / 24) ^ 2, 2) + " times the area."', 'vzF(IFTE(vzMode == 1, (vzR / 10) ^ 2, vzR / 10), 2) + " times the area."')
r('"The eye judges a picture by its area, not by its height."', '"The eye takes in a picture\'s whole area, not only its height."')
# ---- help
i = S.t.index('// Three help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'vzPgEnd'); assert len(pg) == 3
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(2, '"4 times the area, and the eye sees 4 times as much."', '"4 times the area, and the eye takes in the whole area."'); e(2, '"1.41 times as tall, and it looks about twice as big, which"', '"1.41 times as tall, and its blue covers twice the gray area,"'); e(2, '"is the truth."', '"which is the truth.  (People see big areas as a bit too small.)"')
e(3, 'numbers.  An honest graph has a lie factor of 1.', 'numbers.  An honest graph has a lie factor of 1.00.')
S.t = S.t[:i] + hlp.join(pg, 'vz', 'vzPgEnd') + '\n' + S.t[j:]
r('  IF muI == 4 THEN vzHelp(); END;', '  IF muI == 4 THEN vzHelp(1); END;'); r('    IF mnAct == 5 THEN vzHelp(); END;', '    IF mnAct == 5 THEN vzHelp(vzPg); END;')
# ---- the opening page and the main loop
r('"beta ver01", G1', '"beta ver02", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('exaggerates.", G1, 14, 135, 1, vzMAG, 292);', 'exaggerates.", G1, 14, 135, 1, vzMAG, 292);\n  TEXTOUT_P("What to do: tap Worst, then Honest.  Then drag the sliders.", G1, 14, 155, 1, vzBLUE, 292);\n  TEXTOUT_P("Made-up numbers; not validated for forensic or legal use.", G1, 14, 175, 1, vzRED, 292);')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  vzWelcome();\n  mnGo := 1;\n', '  vzWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    vzVals();\n    IF vzPg == 1 THEN vzDraw(); ELSE vzPicDraw(); END;\n    vzNote := "";                      // a note lasts one frame\n', '''    // beta ver02: drawn when something changed; a note lasts one frame
    IF mnNew == 1 THEN
      vzVals();
      IF vzPg == 1 THEN vzDraw(); ELSE vzPicDraw(); END;
      vzNote := "";
    END;
    mnNew := 0;
''')
for k in '123': r('vzSlide(%s, mnX);\n' % k, 'vzSlide(%s, mnX); mnNew := 1;\n' % k)
r('IF vzPg == 2 THEN vzPg := 1; ELSE mnGo := 0; END;\n', 'IF vzPg == 2 THEN vzPg := 1; mnNew := 1; ELSE mnGo := 0; END;\n')
r('    IF vzPg == 1 THEN\n      IF mnAct == 1 THEN vzAx := 0', '    IF mnAct > 0 AND mnAct <> 4 THEN mnNew := 1; END;\n    IF vzPg == 1 THEN\n      IF mnAct == 1 THEN vzAx := 0')
S.save()
META = dict(changed=[
 ('With two equal numbers no page says that the bars exaggerate.', 'It said so in red under "The two numbers are equal, and so are the two bars." Now: "With no change between the numbers, no bar can exaggerate."'),
 ('The size of the picture is exact:', '1.41 times as tall and 2.00 times the area, beside "100.0% more". It was worked out from whole pixels: 1.42, 2.01, and at 3.0 times 3.06.'),
 ('The lie factor has two decimals.', 'With the axis at 20 it said 1.0, an honest graph, over "the bars exaggerate"; it is 1.02.'),
 ('"The eye takes in a picture\'s whole area, not only its height."', 'The page said that the eye judges a picture by its area, as a fact, and help page 2 that twice the area looks about twice as big. People see big areas as somewhat too small, and help says so.'),
 ('Help opens at the page about the screen in sight,', 'and the left key goes back. A key or a tap without a job draws nothing.'),
 ('The opening page says what to do first.', 'It also says that the numbers are made up and that the program is not validated for forensic or legal use.')],
 fixed=[('"The bars exaggerate" with two equal numbers', 'The line looked at the axis and not at the numbers'),
  ('2.01 times the area beside 100.0% more', 'The size was read from the whole pixels of the drawing')],
 steps=['The opening page: every line is whole.', 'Drag the first slider until this year is 1,000, then Worst: "With no change between the numbers, no bar can exaggerate." is whole.', 'Back to 1,050 (menu, Back to the start); drag the axis to 20: "Lie factor: 1.02 (the bars\' change / the numbers\' change)." is whole. Worst: 50.00.', 'Picture, Area: "Its picture is 1.41 times", "2.00 times the area."', 'Help on Picture opens at page 2; every line of page 2 is whole.'],
 choices=[('The axis starts at most 20 below the smaller number', 'help page 1 says so'), ('The lie factor of a picture goes by its area', 'the line itself and help page 3 say so')],
 limits='Tufte\'s and Huff\'s books were not opened. That people see big areas as somewhat too small is general knowledge of the literature on judging size, not looked up.',
 book=['Where the text gives 1.42 or 2.01 for the picture, it is 1.41 and 2.00 now.', 'A picture of either page, of the opening page or of help page 2 needs a new capture.'],
 same='The bars, the pictures and the two lie factors are worked out as before.')
