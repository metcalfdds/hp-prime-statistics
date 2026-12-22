"""fix_MeasureLab.py: builds MeasureLab beta ver03 from beta ver02 (round 116)"""
from pk import *
import hlp
S = Prg('MeasureLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 116: THE FOUR-POINT STANDARD.  Help page 3 called reliability the proportion of the
//   "spread" of a measured score that is true score; it is the proportion of the variance (at 0.60 the true part of
//   the standard deviation is 0.77).  Scattered shots around the bullseye are "Valid: only on average", as help page 2
//   says, and no longer "Valid: yes".  The page of noise has other sentences when there is no noise, and when there is
//   no tie to hide; it says "about" where the product is rounded, and that r is a correlation.  The aim and the
//   spread are in rings.  Seed 0 starts the random numbers from the clock, and its note no longer speaks of a new
//   seed.  The opening page comes first and the numbers after it, with a box that says so.  Help opens at the page about
//   the screen in sight.  The form comes back after a refusal, and a key or a tap without a job draws nothing.
''')
r(''': the share
//   of the spread of a measured score that is true score.''', ''': the proportion
//   of the variance of the measured scores that comes from the true
//   scores.''')
# ---- the target
r('zqDraw()\nBEGIN\n', '''// beta ver03: scattered shots around the bullseye are right only on
// average, so a plain "yes" would say too much.
zqVaW()
BEGIN
  IF zqVal == 1 AND zqRel == 0 THEN RETURN "only on average"; END;
  RETURN zqYN(zqVal);
END;

zqDraw()
BEGIN
''')
r('"Aim off the bullseye: " + zqF(zqD / 10, 1),', '"Aim off the bullseye: " + zqF(zqD / 10, 1) + " rings",'); r('"Spread of the shots: " + zqF(zqS / 10, 1),', '"Spread of the shots: " + zqF(zqS / 10, 1) + " rings",')
r('"Valid: " + zqYN(zqVal), G1, 142, 103, 1, dwC(zqVal + 1), 172);', '"Valid: " + zqVaW(), G1, 142, 103, 1, dwC(MIN(zqVal, zqRel) + 1), 172);') if False else r('TEXTOUT_P("Valid: " + zqYN(zqVal), G1, 142, 103, 1, dwC(zqVal + 1), 172);', 'IF zqVal == 1 AND zqRel == 0 THEN dwC := {zqORNG, zqORNG}; END;\n  TEXTOUT_P("Valid: " + zqVaW(), G1, 142, 103, 1, dwC(zqVal + 1), 172);')
r('", valid " + zqYN(zqVal) + "; true r "', '", valid " + zqVaW() + "; true r "')
# ---- the page of noise
r('  TEXTOUT_P(ndV(zqView + 1), G1, 142, 121, 1, zqGRAY, 172);\n', '''  TEXTOUT_P(ndV(zqView + 1), G1, 142, 121, 1, zqGRAY, 172);
  TEXTOUT_P("r is a correlation: 0 is no tie,", G1, 142, 134, 1, zqGRAY, 172);
  TEXTOUT_P("and 1 is a perfect tie.", G1, 142, 147, 1, zqGRAY, 172);
''')
S.cut('  TEXTOUT_P("A measure that is not reliable adds noise', '  IF DIM(zqNote) > 0 THEN\n    TEXTOUT_P(zqNote, G1, 6, 203, 1, zqORNG, 308);\n  ELSE\n    TEXTOUT_P("Tap Seen', '''  // beta ver03: three cases, and "about" where the product is rounded
  ndE := " = ";
  IF (zqRho * zqRy) MOD 100 <> 0 THEN ndE := ", about "; END;
  IF zqRho == 0 THEN
    TEXTOUT_P("With a true r of 0 the two traits do not go together, so there", G1, 6, 164, 1, zqBLK, 308);
    TEXTOUT_P("is no tie to hide.  The r as measured is 0 too, however much", G1, 6, 177, 1, zqBLK, 308);
    TEXTOUT_P("noise there is.", G1, 6, 190, 1, zqBLK, 308);
  ELSE
    IF zqRy == 100 THEN
      TEXTOUT_P("A reliability of 1.00 means no noise at all: every score is", G1, 6, 164, 1, zqBLK, 308);
      TEXTOUT_P("the true score, and the r as measured is the true r.", G1, 6, 177, 1, zqBLK, 308);
      TEXTOUT_P("No real measure is this good.", G1, 6, 190, 1, zqBLK, 308);
    ELSE
      TEXTOUT_P("A measure that is not reliable adds noise to every score,", G1, 6, 164, 1, zqBLK, 308);
      TEXTOUT_P("and the noise hides part of the tie.  The r as measured is", G1, 6, 177, 1, zqBLK, 308);
      TEXTOUT_P("the true r times the reliability: " + zqHun(zqRho) + " " + CHAR(215) + " " + zqHun(zqRy) + ndE + zqHun(zqRo) + ".", G1, 6, 190, 1, zqBLK, 308);
    END;
  END;
''')
r('  LOCAL ndI, ndL, ndV;\n', '  LOCAL ndI, ndL, ndV, ndE;\n')
r('  LOCAL npY;\n  npGo := 1;\n', '  LOCAL npY, npNew;\n  npGo := 1; npNew := 1;\n')
r('    zqNoiseDraw();\n    zqNote := "";\n', '    IF npNew == 1 THEN zqNoiseDraw(); zqNote := ""; END;\n    npNew := 0;\n')
r('    IF npAct == 1 THEN zqView', '    // beta ver03: a key or a tap without a job draws nothing\n    IF npAct == 1 OR npAct == 2 OR npAct == 5 THEN npNew := 1; END;\n    IF npAct == 1 THEN zqView')
r('    IF npAct == 2 THEN zqNewPeople();', '    IF npAct == 2 THEN zqBusy("Drawing 60 new people ..."); zqNewPeople();'); r('    IF npAct == 5 THEN zqHelp(); END;', '    IF npAct == 5 THEN zqHelp(3); END;')
# ---- the start and the seed
r('  zqStart();\n  MS_VALS := {};\n', '  MS_VALS := {};\n'); r('  zqInit();\n  zqWelcome();\n  mnGo := 1;\n', '  zqInit();\n  // beta ver03: the opening page first, then the 1.5 seconds of numbers\n  zqWelcome();\n  zqBusy("Drawing 20 shots and 60 people ...");\n  zqStart();\n  mnGo := 1; mnNew := 1;\n')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n')
hlp.loop(S, 'zqSet', 'seOK', '  zqSeed := seS;', 'zqMsg')
r('  zqSeed := seS;\n  zqStart();\n  zqNote := "New shots and new people with the new seed.";\n', '''  // beta ver03: without this the numbers would go on from the last
  // seed, the same on every calculator that used it
  IF seS == 0 AND zqSeed > 0 THEN
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN zqSdOK := 1; END;
  END;
  zqSeed := seS;
  zqBusy("Drawing 20 shots and 60 people ...");
  zqStart();
  zqNote := "New shots and new people with the seed " + zqF(seS, 0) + ".";
  IF seS == 0 THEN zqNote := "New shots and new people, without a seed."; END;
''')
r('    zqVals();\n    zqDraw();\n    zqNote := "";                      // a note lasts one frame\n', '    // beta ver03: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN zqVals(); zqDraw(); zqNote := ""; END;\n    mnNew := 0;\n')
r('          zqSlide(1, mnX);\n', '          zqSlide(1, mnX); mnNew := 1;\n'); r('            zqSlide(2, mnX);\n', '            zqSlide(2, mnX); mnNew := 1;\n'); r('          zqSlide(3, npX);\n', '          zqSlide(3, npX); npNew := 1;\n'); r('            zqSlide(4, npX);\n', '            zqSlide(4, npX); npNew := 1;\n')
r('    IF mnAct == 1 THEN zqNewShots(); zqNote', '    IF mnAct == 1 OR mnAct == 2 OR mnAct >= 5 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN zqNewShots(); zqNote'); r('    IF mnAct == 5 THEN zqHelp(); END;', '    IF mnAct == 5 THEN zqHelp(IFTE(zqRel == 0 OR zqVal == 0, 2, 1)); END;') if False else r('    IF mnAct == 1 THEN zqNewShots(); zqNote', '    IF mnAct == 1 OR mnAct == 2 OR mnAct >= 5 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN zqNewShots(); zqNote')
r('    IF mnAct == 5 THEN zqHelp(); END;', '    IF mnAct == 5 THEN zqHelp(1); END;'); r('  IF muI == 4 THEN zqHelp(); END;', '  IF muI == 4 THEN zqHelp(1); END;')
# ---- help
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// The page of noise, with its own soft keys'); pg = hlp.split(S.t[i:j], 'zqPgEnd'); assert len(pg) == 4
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(1, 'the second slider to spread the shots or pull them together.", 167, zqMAG);\n', 'the second slider to spread the shots or pull them together.", 167, zqMAG);\n  zqLn("The circles are 1, 2, and 3 rings from the bullseye.", 185, zqGRAY);\n')
e(2, '  zqLn("Scattered and off the bullseye: neither.", 123, zqORNG);\n', '  zqLn("So the page says: Valid: only on average.", 118, zqBLK);\n  zqLn("Scattered and off the bullseye: neither.", 136, zqORNG);\n')
for a, b in ((180, 193), (167, 180), (154, 167), (141, 154)): e(2, ', %d, zqGRAY' % a, ', %d, zqGRAY' % b)
a = pg[3].index('  zqLn("Reliability, here'); z = pg[3].index('  zqLn("The noise hides part'); pg[3] = pg[3][:a] + '''  zqLn("Reliability, here, is the proportion of the variance of the", 90, zqGRN);
  zqLn("measured scores that comes from the true scores.  (Variance", 103, zqGRN);
  zqLn("is the standard deviation squared.)  At 1.00 there is no noise.", 116, zqGRN);
''' + pg[3][z:]
for a, b in ((193, 201), (180, 188), (162, 172), (149, 159), (136, 146)): e(3, ', %d, zq' % a, ', %d, zq' % b)
e(3, 'With a true r of 0.60 and", 123', 'With a true r of 0.60 and", 133')
e(3, 'is 0.36.  So a weak r in a study may be a strong tie that', 'is 0.36.  So a weak r in a study may be a stronger tie that')
e(4, 'A teaching aid; not validated for forensic or legal use.", 193, zqORNG', 'It shows ideas with made-up numbers; it does not test a real", 190, zqORNG);\n  zqLn("measure.  Not validated for forensic, clinical or legal use.", 203, zqORNG')
e(4, 'Settings, Home, and sources', 'Settings, limits, and sources')
S.t = S.t[:i] + hlp.join(pg, 'zq', 'zqPgEnd') + S.t[j:]
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('  TEXTOUT_P("Two sliders move the aim and spread the shots.", G1, 14, 115, 1, zqGRN, 292);\n', '  TEXTOUT_P("What to do: drag the two sliders, which move the aim and", G1, 14, 113, 1, zqGRN, 292);\n  TEXTOUT_P("spread the shots, and read the two lines beside the target.", G1, 14, 126, 1, zqGRN, 292);\n')
r('page: how a measure that is not", G1, 14, 135,', 'page: how a measure that is not", G1, 14, 144,'); r('tie between two things.", G1, 14, 148, 1, zqBLUE, 292);', 'tie between two things.", G1, 14, 157, 1, zqBLUE, 292);\n  TEXTOUT_P("A teaching aid: not validated for forensic use.", G1, 14, 177, 1, zqRED, 292);')
S.save()
META = dict(changed=[
 ('Help says what reliability is a proportion of: the variance.', 'It said "the proportion of the spread of a measured score that is true score". On the first page the spread is the standard deviation, and with that meaning the proportion at a reliability of 0.60 is 0.77.'),
 ('Scattered shots around the bullseye are "Valid: only on average".', 'The page said "Reliable: no" and "Valid: yes", while help page 2 said that a measure that is not reliable cannot be trusted as valid. MS_VALS still holds 1 for valid: its middle is within 0.3 rings.'),
 ('The page of noise says other things at the ends of its sliders.', 'At a reliability of 1.00 it still said that noise hides part of the tie, and at a true r of 0 that there was a tie to hide.'),
 ('"About" stands where the product is rounded:', '"0.55 × 0.55, about 0.30".'),
 ('The page of noise says that r is a correlation, 0 no tie and 1 a perfect tie.', 'No screen said so.'),
 ('The aim and the spread are in rings,', 'on the page too, not only in help.'),
 ('Seed 0 starts the random numbers from the clock,', 'and its note no longer says "with the new seed".'),
 ('The opening page comes at once.', 'About 1.5 s of numbers are made after it, with a box that says so; the same box shows after Settings and New.'),
 ('Help opens at the page about the screen in sight,', 'and the left key goes back. The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.')],
 fixed=[('Reliability was called a proportion of the spread', 'The word stands for the standard deviation elsewhere in the program'),
  ('"Valid: yes" for a measure that help calls not valid', 'The verdict looked only at the middle of the shots'),
  ('The sentences on noise were wrong at 1.00 and at 0', 'They did not depend on the sliders')],
 steps=['The opening page shows at once; after a key the box "Drawing 20 shots and 60 people ..." shows.', 'Aim to 0.0, spread to 1.5: "Reliable: no" and "Valid: only on average", both orange, inside the screen.', 'Noise: "r is a correlation: 0 is no tie, and 1 is a perfect tie." stands under the picture\'s legend and clear of the text below.', 'Reliability to 1.00, then true r to 0: other sentences each time, every line whole.', 'True r 0.55 and reliability 0.55: ", about 0.30.".', 'Help on Noise: page 3; Left: page 2. Help 2, 3 and 4: every line is whole.', 'Settings, -1: refused, and the form comes back with it. Seed 5, then seed 0: other shots.'],
 choices=[('The limits 0.5 and 0.3 rings for reliable and valid', 'help page 2 says that they are only the program\'s choice'), ('The shots and the people are drawn so that the numbers on the page are exact', 'help page 4 says so'), ('Both traits are measured with the same reliability', 'help page 3 says "for both measures"')],
 limits='Spearman\'s paper of 1904 was not read. The times were worked out from the number of steps, not measured.',
 book=['If the text calls reliability a proportion of the spread, it should say variance.', 'Where the text says that scattered shots around the bullseye are "Valid: yes", the page now says "only on average".', 'A picture of the target, of the page of noise or of help needs a new capture.'],
 same='No shot, score or r is worked out in another way.')
