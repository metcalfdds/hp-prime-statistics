"""fix_RTMLab.py: builds RTMLab beta ver03 from beta ver02 (round 120)"""
from pk import *
import hlp
S = Prg('RTMLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 120: THE FOUR-POINT STANDARD.  Help page 3 said that a program worked if its half of the places
//   came back more than the other half; by luck alone one half always does.  It now says "more than luck alone would
//   explain".  Help page 1 spoke of the 10 places with the most crimes whatever the sliders and Best had made of them.
//   The page said that part of every high count was bad luck; some places are high in spite of good luck, so it now says
//   what holds for the group.  The proportion that is luck is one of the variance, and help page 2 says so.
//   The picked places are found with one SORT: with 30 places New, Best and every step of a slider took about 2 s.
//   The plot has the number 100 at its two middle lines.  Seed 0 after a seed starts the random numbers from the clock,
//   the form comes back after a refusal, and a key or a tap without a job draws nothing.
''')
# ---- the picked places, with one SORT
S.cut('  // the picked places: qkK times', '  qkP1 := ROUND(mkS1 / qkK, 1);', '''  // the picked places: the qkK places with the most crimes in year 1
  // (or the fewest), the first of equals.  beta ver03: one SORT of
  // 1000 (1000 - count) + place, or of 1000 (1000 + count) + place
  mkB := MAKELIST(1000 * (1000 + IFTE(qkMode == 1, 1, -1) * qkY1(mkI)) + mkI, mkI, 1, 60);
  mkB := SORT(mkB);
  mkS1 := 0; mkS2 := 0;
  FOR mkJ FROM 1 TO qkK DO
    mkV := mkB(mkJ) MOD 1000;
    qkPk(mkV) := 1;
    mkS1 := mkS1 + qkY1(mkV); mkS2 := mkS2 + qkY2(mkV);
  END;
''')
r('"average, because part of every high count was bad luck."', '"average, because bad luck helped to put them at the top."'); r('"average, because part of every low count was good luck."', '"average, because good luck helped to put them at the bottom."')
r('  qkSeg(1, 0, -99, 99, qkSc, qkGRAY);\n', '  qkSeg(1, 0, -99, 99, qkSc, qkGRAY);\n  // beta ver03: the number of crimes at the two middle lines\n  TEXTOUT_P("100", G1, 73, 148, 1, qkGRAY, 24);\n  TEXTOUT_P("100", G1, 10, 98, 1, qkGRAY, 24);\n')
# ---- the seed
r('  qkSeed := seS;\n', '''  // beta ver03: without this the numbers would go on from the last
  // seed, the same on every calculator that used it
  IF seS == 0 AND qkSeed > 0 THEN
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN seS := 0; END;
  END;
  qkSeed := seS;
''')
hlp.loop(S, 'qkSet', 'seOK', '  // beta ver03: without this', 'qkMsg')
# ---- help
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE SETTINGS, THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'qkPgEnd'); assert len(pg) == 4
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(1, '"The magenta dots are the 10 places with the most crimes in"', '"At the start the magenta dots are the 10 places with the most"'); e(1, '"year 1.  Suppose the police chose those 10 for a crackdown."', '"crimes in year 1.  Say that the police pick them for a crackdown."'); e(1, '"In year 2 their average is lower.  But nothing was done:"', '"In year 2 their average is nearly always lower.  But nothing"'); e(1, '"this program has no crackdown in it.  They fell anyway."', '"was done: this program has no crackdown in it."')
e(2, '"Proportion that is luck sets how much of the spread among the"', '"Proportion that is luck sets how much of the variance of the"'); e(2, '"picked places come all the way back to the average."', '"picked places come back to the average, give or take luck."')
e(3, '"worked only if its half came back more."', '"worked only if its half came back more than luck would explain."'); e(3, '"Tap Best: the 10 places with the fewest crimes get worse"', '"Tap Best: the places with the fewest crimes tend to get worse"')
S.t = S.t[:i] + hlp.join(pg, 'qk', 'qkPgEnd') + '\n' + S.t[j:]
r('  IF muI == 4 THEN qkHelp(); END;', '  IF muI == 4 THEN qkHelp(1); END;'); r('    IF mnAct == 5 THEN qkHelp(); END;', '    IF mnAct == 5 THEN qkHelp(IFTE(qkMode == 1, 3, 1)); END;')
# ---- the opening page and the main loop
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('"Regression to the mean: why the worst get better by"', '"Regression to the mean: why the worst tend to get better by"')
r('crimes instead.", G1, 14, 161, 1, qkBLUE, 292);', 'crimes instead.", G1, 14, 161, 1, qkBLUE, 292);\n  TEXTOUT_P("What to do: tap New ten times, and watch the orange dot.", G1, 14, 174, 1, qkMAG, 292);\n  TEXTOUT_P("Made-up places; not validated for forensic or legal use.", G1, 14, 190, 1, qkRED, 292);')
r('"Any key or tap = start", G1, 14, 205', '"Any key or tap = start", G1, 14, 210')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  qkWelcome();\n  mnGo := 1;\n', '  qkWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    qkVals();\n    qkDraw();\n    qkNote := "";                      // a note lasts one frame\n', '    // beta ver03: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN qkVals(); qkDraw(); qkNote := ""; END;\n    mnNew := 0;\n')
for k in '12': r('qkSlide(%s, mnX);\n' % k, 'qkSlide(%s, mnX); mnNew := 1;\n' % k)
r('    IF mnAct == 1 THEN qkNew();', '    IF mnAct > 0 AND mnAct <> 3 AND mnAct <> 4 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN qkNew();')
S.save()
META = dict(changed=[
 ('Help page 3 says when a program worked:', 'when its half of the places came back "more than luck would explain". It said "more", and by luck alone one half always comes back more than the other.'),
 ('The sentence under the plot speaks of the group:', '"... because bad luck helped to put them at the top." It said that part of every high count was bad luck; some of the picked places are high in spite of good luck, and the dots show it.'),
 ('Help page 1 says "At the start the magenta dots are the 10 places ...".', 'After Best, or with another number of places, it was wrong.'),
 ('The proportion that is luck is one of the variance.', 'Help page 2 said "of the spread".'),
 ('The page follows the finger.', 'The picked places are found with one SORT; with 30 places New, Best and every step of a slider took about 2 s by the count of steps.'),
 ('The plot has the number 100 at its two middle lines.', 'It had no numbers.'),
 ('Seed 0 after a seed starts from the clock.', 'The numbers went on from the last seed, the same on every calculator that had used it.'),
 ('Help opens at page 3 after Best, and the left key goes back.', 'The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.'),
 ('The opening page says what to do first,', 'and that the program is not validated for forensic or legal use.')],
 fixed=[('Help told students to judge a program by which half came back more', 'The sentence left out luck, the subject of the program'),
  ('"part of every high count was bad luck"', 'What holds for the group was written of every place')],
 steps=['The opening page: every line is whole, and the last one clear of the line above it.', 'The plot: "100" at the bottom of the middle line and at the left of it, clear of the frame.', 'Drag the second slider to 30 and move it to and fro: the page follows the finger.', 'Best: "average, because good luck helped to put them at the bottom." is whole. Help now opens at page 3.', 'Settings, seed 7, twice: the same places as in beta ver02 with seed 7 (compare "Picked, year 1").', 'Help 1, 2 and 3: every line is whole.'],
 choices=[('Best means the fewest crimes', 'the opening page and the magenta line say so'), ('60 places, normal numbers around 100', 'help page 4 says that every place is made up')],
 limits='Galton\'s paper was not read. The time was worked out from the number of steps, not measured.',
 book=['Where the text quotes "part of every high count was bad luck", the page reads otherwise now.', 'A picture of the page, of the opening page or of help pages 1 to 3 needs a new capture.'],
 same='The places, the picked places, the averages and the change are the same as before, also with a seed.')
