"""fix_ConfoundLab.py: builds ConfoundLab beta ver03 from beta ver02 (round 117)"""
from pk import *
import hlp
S = Prg('ConfoundLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 117: THE FOUR-POINT STANDARD.  The page of the districts said that the districts' pattern is
//   not the people's pattern, beside "All 60 people: r = 0.76", which is the same pattern.  The five districts now
//   lie closer together and their people farther apart, so that all 60 people together have r = -0.16; the averages
//   still have r = 1.00, and inside a district r is still -0.80.  With Hold, the page says that town size makes
//   the r of all the towns only where that r is at least 0.10 above the r inside one size.  Help says what a
//   minus sign means.  A dragged slider follows the finger faster: the lines and the r's come from the
//   formulas of this header while the finger is down.  The opening page comes first, a box says that towns are being
//   made, and seed 0 starts the random numbers from the clock.  Help opens at the page about the screen in sight.
//   The form comes back after a refusal, and a key or a tap without a job draws nothing.
''')
r('''//     income x = 1.2 d + 0.7 u,  thefts y = 1.2 d + 0.7 (-0.8 u + 0.6 v).
''', '''//     income x = 0.5 d + u,  thefts y = 0.5 d - 0.8 u + 0.6 v.
'''); r('''averages are then exactly 1.2 d, on
//   one line, and their r is exactly 1.''', '''averages are then exactly 0.5 d, on
//   one line, and their r is exactly 1.  Over all 60 people the r is
//   (30 - 44) / (30 + 55) = -0.16 exactly.''')
r('    zfEX(emI) := 1.2 * emD + 0.7 * zfTU(emI);\n    zfEY(emI) := 1.2 * emD + 0.7 * (0.6 * zfTV(emI) - 0.8 * zfTU(emI));\n', '    // beta ver03: 0.5 and 1, where they were 1.2 and 0.7\n    zfEX(emI) := 0.5 * emD + zfTU(emI);\n    zfEY(emI) := 0.5 * emD + 0.6 * zfTV(emI) - 0.8 * zfTU(emI);\n')
# ---- a dragged slider
r('zfMake()\nBEGIN\n  LOCAL mkI, mkG, mkA, mkB, mkQ, mkM;\n  LOCAL mkXX, mkYY, mkXY;\n', '''// beta ver03: mkF 1 works every r and line out from the 60 towns; 0,
// while a finger drags a slider, takes them from the formulas of the
// header, which give the same numbers.
zfMake(mkF)
BEGIN
  LOCAL mkI, mkG, mkA, mkB, mkQ, mkM;
  LOCAL mkXX, mkYY, mkXY;
''')
r('  zfStat(zfPX, zfPY, 1, 60);\n  zfRall', '''  IF mkF == 0 THEN
    zfB1 := (40 * mkA * mkA + 57 * mkB) / (40 * mkA * mkA + 57); zfB0 := 0;
    zfRall := ROUND(100 * zfB1, 0); zfRin := zfB; zfRg := {zfB, zfB, zfB};
    zfG1 := {mkB, mkB, mkB};
    FOR mkI FROM 1 TO 3 DO
      mkG := mkA * (mkI - 2);
      zfG0(mkI) := mkG * (1 - mkB); zfGLo(mkI) := mkG - 1.9; zfGHi(mkI) := mkG + 1.9;
    END;
    RETURN 0;
  END;
  zfStat(zfPX, zfPY, 1, 60);
  zfRall''')
r('  zfU := zfTU; zfV := zfTV;\n  zfMake();\n', '  zfU := zfTU; zfV := zfTV;\n  zfMake(1);\n')
r('''  zfMake();
  zfDraw();
  slT := TICKS;
''', '''  zfMake(0);
  zfDraw();
  slT := TICKS;
'''); r('THEN zfMake(); zfDraw(); END;', 'THEN zfMake(0); zfDraw(); END;')
r('  UNTIL SIZE(slM1) == 0 OR TICKS - slT > 20000;\n', '  UNTIL SIZE(slM1) == 0 OR TICKS - slT > 20000;\n  zfMake(1);\n')
# ---- the sentence under Hold
S.cut('    IF zfA > 0 THEN\n      TEXTOUT_P("show r', '  ELSE\n    TEXTOUT_P("Tap Hold', '''    // beta ver03: "because" only where town size makes a difference
    IF zfRall - zfRin >= 10 THEN
      TEXTOUT_P("show r = " + zfHun(zfRall) + ", because town size moves both numbers.", G1, 6, 190, 1, zfBLK, 308);
    ELSE
      IF zfA > 0 THEN
        TEXTOUT_P("show r = " + zfHun(zfRall) + ", nearly the same: town size explains little.", G1, 6, 190, 1, zfBLK, 308);
      ELSE
        TEXTOUT_P("show r = " + zfHun(zfRall) + ": with no pull, town size changes nothing.", G1, 6, 190, 1, zfBLK, 308);
      END;
    END;
''')
r('  edL := {"People", "Distr."};', '  edL := {"People", "Groups"};')
r('"Inside each district, people with higher incomes suffer", G1, 6, 164', '"Inside each district, people with higher incomes suffer", G1, 6, 164')
# ---- loops, busy, help pages
r('  LOCAL ecY;\n  ecGo := 1;\n', '  LOCAL ecY, ecNew;\n  ecGo := 1; ecNew := 1;\n'); r('    zfEcoDraw();\n    zfNote := "";\n', '    IF ecNew == 1 THEN zfEcoDraw(); zfNote := ""; END;\n    ecNew := 0;\n')
r('    IF ecAct == 1 THEN zfView', '    // beta ver03: a key or a tap without a job draws nothing\n    IF ecAct == 1 OR ecAct == 2 OR ecAct == 5 THEN ecNew := 1; END;\n    IF ecAct == 1 THEN zfView'); r('    IF ecAct == 2 THEN zfEcoMake();', '    IF ecAct == 2 THEN zfBusy("Making 60 new people ..."); zfEcoMake();'); r('    IF ecAct == 5 THEN zfHelp(); END;', '    IF ecAct == 5 THEN zfHelp(4); END;')
r('  zfStart();\n  CF_VALS := {};\n', '  CF_VALS := {};\n'); r('  zfInit();\n  zfWelcome();\n  mnGo := 1;\n', '  zfInit();\n  // beta ver03: the opening page first, then the towns\n  zfWelcome();\n  zfBusy("Making 60 towns and 60 people ...");\n  zfStart();\n  mnGo := 1; mnNew := 1;\n'); r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n')
hlp.loop(S, 'zfSet', 'seOK', '  zfSeed := seS;', 'zfMsg')
r('  zfSeed := seS;\n  zfStart();\n  zfNote := "New towns and new people with the new seed.";\n', '''  // beta ver03: without this the numbers would go on from the last
  // seed, the same on every calculator that used it
  IF seS == 0 AND zfSeed > 0 THEN
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN zfSdOK := 1; END;
  END;
  zfSeed := seS;
  zfBusy("Making 60 towns and 60 people ...");
  zfStart();
  zfNote := "New towns and new people with the seed " + zfF(seS, 0) + ".";
  IF seS == 0 THEN zfNote := "New towns and new people, without a seed."; END;
''')
r('    zfVals();\n    zfDraw();\n    zfNote := "";                      // a note lasts one frame\n', '    // beta ver03: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN zfVals(); zfDraw(); zfNote := ""; END;\n    mnNew := 0;\n')
r('          zfSlide(1, mnX);\n', '          zfSlide(1, mnX); mnNew := 1;\n'); r('            zfSlide(2, mnX);\n', '            zfSlide(2, mnX); mnNew := 1;\n')
r('    IF mnAct == 1 THEN zfHold', '    IF mnAct >= 1 AND mnAct <> 4 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN zfHold'); r('    IF mnAct == 2 THEN zfNew();', '    IF mnAct == 2 THEN zfBusy("Making 60 new towns ..."); zfNew();'); r('  IF muI == 1 THEN zfNew();', '  IF muI == 1 THEN zfBusy("Making 60 new towns ..."); zfNew();')
r('    IF mnAct == 5 THEN zfHelp(); END;', '    IF mnAct == 5 THEN zfHelp(1 + zfHold); END;'); r('  IF muI == 5 THEN zfHelp(); END;', '  IF muI == 5 THEN zfHelp(1); END;')
# ---- help
i = S.t.index('// Five help pages; Esc'); j = S.t.index('// The page of districts and people, with its own soft keys'); pg = hlp.split(S.t[i:j], 'zfPgEnd'); assert len(pg) == 5
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
def down(k, y0, d): pg[k] = re.sub(r', (\d+), (zf[A-Z]+)\);', lambda m: ', %d, %s);' % (int(m[1]) + (d if int(m[1]) >= y0 else 0), m[2]), pg[k])
down(1, 118, 13); e(1, 'all, and 1 is a perfect line that goes uphill.", 100, zfBLK);\n', 'all, and 1 is a perfect line that goes uphill.  A minus sign", 100, zfBLK);\n  zfLn("means that the line goes downhill.", 113, zfBLK);\n')
down(5, 61, 13); e(5, 'towns and the same people every time.", 43, zfBLK);\n', 'towns and the same people every time.  The people are made so", 43, zfBLK);\n  zfLn("that the averages of the districts lie exactly on a line.", 56, zfBLK);\n')
e(5, 'A teaching aid; not validated for forensic or legal use.", 201', 'Not validated for forensic, clinical or legal use.", 201'); e(5, '351-357', '351" + zfMn + "357'); e(5, 'Settings, Home, and sources', 'Settings, limits, and sources')
S.t = S.t[:i] + hlp.join(pg, 'zf', 'zfPgEnd') + S.t[j:]
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('  TEXTOUT_P("more police officers.  Tap Hold to look inside towns of", G1, 14, 82, 1, zfBLK, 292);\n  TEXTOUT_P("one size, and see what is left of the tie.", G1, 14, 95, 1, zfBLK, 292);\n', '  TEXTOUT_P("more police officers.  Do the officers cause the crimes?", G1, 14, 82, 1, zfBLK, 292);\n')
r('  TEXTOUT_P("Two sliders set how strongly town size pulls, and how", G1, 14, 115, 1, zfGRN, 292);\n  TEXTOUT_P("strong the real tie is.", G1, 14, 128, 1, zfGRN, 292);\n', '''  TEXTOUT_P("What to do: tap Hold to look inside towns of one size, and", G1, 14, 102, 1, zfGRN, 292);
  TEXTOUT_P("see what is left of the tie.  Then drag the two sliders: how", G1, 14, 115, 1, zfGRN, 292);
  TEXTOUT_P("strongly town size pulls, and how strong the real tie is.", G1, 14, 128, 1, zfGRN, 292);
''')
r('that is not the pattern among their people.", G1, 14, 161, 1, zfBLUE, 292);', 'that is not the pattern among their people.", G1, 14, 161, 1, zfBLUE, 292);\n  TEXTOUT_P("A teaching aid: not validated for forensic use.", G1, 14, 181, 1, zfRED, 292);')
S.save()
META = dict(changed=[
 ('The people of the districts now show what the page says.', 'The page asks whether a person with a higher income suffers more thefts, and answers that the districts\' pattern is not the people\'s pattern. Beside it stood "All 60 people: r = 0.76": person by person, higher income did go with more thefts. The districts now lie closer together (0.5 d where it was 1.2 d) and their people farther apart (1 where it was 0.7), so all 60 people have r = −0.16. The averages still have r = 1.00, and inside a district r is still −0.80.'),
 ('"Because town size moves both numbers" stands only where that is so.', 'With a pull of 0.1 and a real tie of 0.90 the page said it of an r of 0.90, though the r inside one size was 0.90 too. Where the two differ by less than 0.10 it now says "nearly the same: town size explains little".'),
 ('Help page 1 says what a minus sign means.', 'The tie slider goes down to −0.90, and no page said that the line then goes downhill.'),
 ('A dragged slider follows the finger faster.', 'While the finger is down, the r\'s and the lines come from the formulas in the program\'s header, which give the same numbers; when it lifts they are worked out from the towns.'),
 ('The soft key "Distr." is "Groups",', 'the word that opened the page.'),
 ('The opening page comes at once,', 'and says what to do first. A box says "Making 60 towns and 60 people ..." while they are made (about 1.3 s), and also after New and Settings.'),
 ('Seed 0 starts the random numbers from the clock,', 'and its note no longer says "with the new seed".'),
 ('Help opens at the page about the screen in sight,', 'and the left key goes back. The form comes back with what was typed after a refusal. A key or a tap without a job draws nothing.')],
 fixed=[('The page of the ecological fallacy showed people with the same pattern as their districts (r = 0.76 and 1.00)', 'The districts were set so far apart that they decided the r of all the people'),
  ('Town size was named as the cause of an r that was as large inside one size', 'The sentence only asked whether the pull was above 0')],
 steps=['The opening page shows at once; after a key the box "Making 60 towns and 60 people ..." shows.', 'Groups, People: "Inside a district: r = −0.80" and "All 60 people: r = −0.16". The five lines go downhill.', 'Groups again: five large dots on one line that goes uphill, r = 1.00; they stand apart from each other.', 'Hold, pull 0.1, tie 0.90: "show r = 0.90, nearly the same: town size explains little."; the line is whole.', 'Drag each slider slowly: the knob follows the finger, and nothing jumps when it lifts.', 'Help on the districts page: page 4. Help with Hold on: page 2. Help 1 and 5: every line is whole.', 'Settings, -1: refused, and the form comes back with it.'],
 choices=[('The towns are made so that r inside one size is exactly the real tie', 'help page 3 says so'), ('The averages of the districts lie exactly on a line', 'help page 5 says so')],
 limits='Robinson\'s and Selvin\'s papers and the textbook were not opened again. The times were worked out from the number of steps, not measured.',
 book=['The page People shows "All 60 people: r = −0.16" where it showed 0.76. If the text quotes 0.76 or shows that page, it needs the new number and a new capture.', 'The soft key "Distr." is "Groups".', 'With a seed, the people of the districts stand elsewhere than in beta ver02; the towns are the same.', 'A picture of the opening page or of help needs a new capture.'],
 same='The towns, their r\'s and the lines of best fit are the same as before.')
