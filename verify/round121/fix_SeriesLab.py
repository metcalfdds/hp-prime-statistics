"""fix_SeriesLab.py: builds SeriesLab beta ver03 from beta ver02 (round 121)"""
from pk import *
import hlp
S = Prg('SeriesLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 121: THE FOUR-POINT STANDARD.  Help page 2 asked students to compare the jump with the truth on
//   the last line and to tap New; but New put a note there, and the truth was gone.  The note now stands under the title,
//   and the truth stays.  Help page 1 said that the real effect is 0 whatever the slider held; it now says "At the start".
//   With a trend of 0 the page said "The trend that was already under way: +1.9 of that change"; the trend's part and the
//   jump are estimates of the orange line, and the page and help page 2 say so, with how far they stray.
//   Help page 3 says that the sliders need a finger.  Help goes back with the left key.  Seed 0 after a seed starts the
//   random numbers from the clock, the form comes back after a refusal, and a key or a tap without a job draws nothing.
''')
# ---- the note under the title, and the truth always on the last line
r('  TEXTOUT_P("The red line is the month a program began.  Drag it.", G1, 6, 19, 1, jqGRAY, 308);\n', '''  // beta ver03: a note stands here, and the truth stays on the last line
  IF DIM(jqNote) > 0 THEN
    TEXTOUT_P(jqNote, G1, 6, 19, 1, jqMAG, 308);
  ELSE
    TEXTOUT_P("The red line is the month a program began.  Drag it.", G1, 6, 19, 1, jqGRAY, 308);
  END;
''')
r('''  IF DIM(jqNote) > 0 THEN
    TEXTOUT_P(jqNote, G1, 6, 203, 1, jqMAG, 308);
  ELSE
    TEXTOUT_P("The truth, set by the second slider: a real effect of " + jqSg(jqE, 0) + ".", G1, 6, 203, 1, jqMAG, 308);
  END;
''', '''  TEXTOUT_P("The truth, set by the second slider: a real effect of " + jqSg(jqE, 0) + ".", G1, 6, 203, 1, jqMAG, 308);
''')
r('"The trend that was already under way: " + jqSg(jqTr, 1) + " of that change."', '"By the orange line, the trend made " + jqSg(jqTr, 1) + " of that change,"'); r('"What is left is the jump at the red line: " + jqSg(jqJp, 1) + "."', '"and the jump at the red line made the other " + jqSg(jqJp, 1) + "."')
# ---- the seed
r('''    IFERR RANDSEED(jqSeed); THEN jqSdOK := 0; END;
''', '''    IFERR RANDSEED(jqSeed); THEN jqSdOK := 0; END;
  ELSE
    // beta ver03: without this the numbers would go on from the last
    // seed, the same on every calculator that used it
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN jqSdOK := 1; END;
''')
hlp.loop(S, 'jqSet', 'seOK', '  jqSeed := seS;', 'jqMsg')
# ---- help
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE SETTINGS, THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'jqPgEnd'); assert len(pg) == 4
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(1, '"No.  Look at the second slider: the real effect is 0.  The"', '"No.  At the start the second slider is at 0: the program did"'); e(1, '"counts were falling by half a crime a month the whole time,"', '"nothing.  The counts were falling by half a crime a month the"'); e(1, '"before the program and after it.  A trend that was already"', '"whole time, before the program and after it.  A trend that"'); e(1, '"under way makes any program that starts in the middle look"', '"was already under way makes any program that starts in the"'); e(1, '"like a success."', '"middle look like a success."')
pg[2] = pg[2].split('  jqLn("The jump is what is left.')[0] + '''  jqLn("The jump is what is left.  Both parts are estimates, because", 147, jqMAG);
  jqLn("every month's count is partly random.  Compare the jump with", 160, jqMAG);
  jqLn("the truth on the last line: it is usually within 4 of it.", 173, jqMAG);
  jqLn("Tap New a few times to see how far the jump strays.", 186, jqMAG);
'''
e(3, '"to +30.  Drag the red line to any month from 7 to 42."', '"to +30.  Red line: month 7 to 42.  All three need a finger."')
pg[3] = pg[3].replace('''  jqLn("Set a trend of 0 and a real effect of " + jqMn + "15: the change and", 61, jqGRN);
  jqLn("the jump nearly agree.  Set a trend of +0.5 and a real", 74, jqGRN);
  jqLn("effect of " + jqMn + "12: the change is near 0, and a program that", 87, jqGRN);
  jqLn("works looks as if it did nothing.", 100, jqGRN);
''', '''  jqLn("Set a trend of 0 and a real effect of " + jqMn + "15: the change and", 61, jqGRN);
  jqLn("the jump are usually within 4 of each other.  Set a trend of", 74, jqGRN);
  jqLn("+0.5 and a real effect of " + jqMn + "12: the change is near 0, and a", 87, jqGRN);
  jqLn("program that works looks as if it did nothing.", 100, jqGRN);
'''); assert 'usually within 4 of each' in pg[3]
S.t = S.t[:i] + hlp.join(pg, 'jq', 'jqPgEnd') + '\n' + S.t[j:]
r('  IF muI == 4 THEN jqHelp(); END;', '  IF muI == 4 THEN jqHelp(1); END;'); r('    IF mnAct == 5 THEN jqHelp(); END;', '    IF mnAct == 5 THEN jqHelp(1); END;')
# ---- the opening page and the main loop
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin", G1, 14, 205', '"Any key or tap = start", G1, 14, 210')
r('"and a finger drags the month the program began.", G1, 14, 154, 1, jqGRN, 292);', '"and a finger drags the month the program began.", G1, 14, 154, 1, jqGRN, 292);\n  TEXTOUT_P("What to do: tap New ten times, and watch the jump.", G1, 14, 172, 1, jqMAG, 292);\n  TEXTOUT_P("Made-up counts; not validated for forensic or legal use.", G1, 14, 189, 1, jqRED, 292);')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  jqWelcome();\n  mnGo := 1;\n', '  jqWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    jqVals();\n    jqDraw();\n    jqNote := "";                      // a note lasts one frame\n', '    // beta ver03: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN jqVals(); jqDraw(); jqNote := ""; END;\n    mnNew := 0;\n')
for k in '123': r('jqSlide(%s, mnX);\n' % k, 'jqSlide(%s, mnX); mnNew := 1;\n' % k)
r('    IF mnAct == 1 THEN jqNew();', '    IF mnAct == 1 OR mnAct > 4 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN jqNew();')
S.save()
META = dict(changed=[
 ('The truth stays on the last line after New.', 'Help page 2 asks students to compare the jump with it and to tap New; New put "Forty-eight new counts." there, and so did a new seed and Back to the start. The note now stands under the title.'),
 ('The page says that the orange line gives the two parts:', '"By the orange line, the trend made ... of that change, and the jump at the red line made the other ...". It gave the trend\'s part as a fact, about 2 either way with a trend of 0.'),
 ('Help page 2 says how far the jump strays:', 'usually within 4 of the truth. It said "near the truth".'),
 ('Help page 1 speaks of the start.', 'It said "the real effect is 0" with any real effect on the slider.'),
 ('Help page 3:', 'with a trend of 0 the change and the jump are "usually within 4 of each other"; it said that they nearly agree. It says that the two sliders and the red line need a finger.'),
 ('Seed 0 after a seed starts from the clock.', 'The numbers went on from the last seed, the same on every calculator that had used it.'),
 ('The left key goes back in help.', 'The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.'),
 ('The opening page says what to do first,', 'and that the program is not validated for forensic or legal use.')],
 fixed=[('Students were told to compare a number with one that had gone', 'A note took the place of the truth after each tap on New'),
  ('Help said that the real effect is 0, whatever the slider held', 'The sentence was written for the start alone')],
 steps=['The opening page: every line is whole, and the red line clear of the line above it.', 'New, three times: "Forty-eight new counts." under the title, and "The truth, set by the second slider: a real effect of 0." on the last line each time.', 'The two lines about the orange line are whole with a trend of \u22121.0 and a real effect of \u221230.', 'Settings, seed 7, twice: the same counts.', 'Help 1, 2 and 3: every line is whole.'],
 choices=[('The counts have a trend and no season', 'the notes at the top of the program say so'), ('Month 7 to 42 for the red line, so that each side has at least six months', 'help page 3 gives the limits')],
 limits='Bachman and Schutt (2024) was not opened. How far the jump strays was found with 40,000 series in Python.',
 book=['Where the text quotes "The trend that was already under way" or "What is left is the jump", the page reads otherwise now.', 'A picture of the page, of the opening page or of help pages 1 to 3 needs a new capture.'],
 same='The counts, the averages, the change, the trend\'s part, the jump and IT_VALS are the same as before, also with a seed.')
