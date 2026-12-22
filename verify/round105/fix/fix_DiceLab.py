"""fix_DiceLab.py: builds programs/DiceLab_beta_ver04.txt from beta ver03 (round 105)."""
from r105 import B
b = B('programs/DiceLab_beta_ver03.txt', 'programs/DiceLab_beta_ver04.txt')
b.r('// DICELAB - beta ver03', '// DICELAB - beta ver04')
b.r('''// Firmware: written for the 2026-09-09 firmware (2.4.2).  This
//   version has run in the PC harness (ppl_run_v3e) and on the
//   HP Prime Virtual Calculator; not yet on a G1 or a G2.
''', '''// Firmware: written for the 2026-09-09 firmware (2.4.2).  Beta
//   ver01 to ver03 ran in the PC harness (ppl_run_v3e) and on the
//   HP Prime Virtual Calculator; beta ver04 has run in a runner on a
//   PC only (verify/round105/); none yet on a G1 or a G2.
''')
b.r('''//   its name.)  No number, no formula and no key changed; only words on the
//   screen did.
''', '''//   its name.)  No number, no formula and no key changed; only words on the
//   screen did.
// beta ver04 (22 Dec 2026): Round 105: WHAT ROLLING IS WORTH, AND A SEED
//   THAT HOLDS.  Help 1/6 said "So roll enough to be sure, but not more",
//   as if rolling paid.  With these points it does not: for a die loaded
//   1 time in 4, 30 rolls cost 30 points and win back 7.8 at the most
//   (worked out over every outcome of 30 rolls).  The page now says so;
//   the points are as they were.  Help 3/6 said that more rolls lower both
//   mistakes, and help 4/6 that they do not lower the false accusations;
//   both now say that the rule sets the false accusations and more rolls
//   lower the misses.  "About alpha of the fair dice are accused, whatever
//   n is" is true from about 20 rolls (at 7 rolls and alpha 0.05 it is
//   1.6%), and the page and help 4/6 now say so.  With a seed, Again on the
//   page of many dice gave the same numbers every time, and opening that
//   page changed the student's next dice: now Again rolls new dice, and
//   each case of a seeded game has a seed of its own, so that every
//   student meets the same dice, whatever they open and however often they
//   roll (a seed gives other dice than it gave in beta ver03).  A wrong
//   call names the cost of the rolls, as a right call does.  An alpha of
//   0.0125 shows as 0.0125 (it was 0.013).
''')
b.r('''//      chi-square's name ----
LOCAL dzTX, dzTY, dzNote, dzChiS;
''', '''//      chi-square's name ----
LOCAL dzTX, dzTY, dzNote, dzChiS;
// ---- in a game with a seed: this case's own seed, and the next one's ----
LOCAL dzCSd, dzNSd;
''')
b.r('''// A new case: a die that is loaded with a chance of 1/2, its face, and
// no rolls yet.
dzNew()
BEGIN
  dzLd := 0;
  IF RANDOM < 0.5 THEN dzLd := 1; END;
  dzFace := RANDINT(1, 6);
''', '''// The first random numbers of a case: whether its die is loaded (with a
// chance of 1/2) and its face.  In a game with a seed every case starts
// from a seed of its own, and draws the next case's seed, so that the
// next die does not depend on how often this one was rolled.
dzDeal()
BEGIN
  IF dzSeed > 0 THEN
    IFERR RANDSEED(dzCSd); THEN dzSdOK := 0; END;
    dzNSd := RANDINT(1, 999999);
  END;
  dzLd := 0;
  IF RANDOM < 0.5 THEN dzLd := 1; END;
  dzFace := RANDINT(1, 6);
END;

// After the page of many dice, which uses random numbers too: in a game
// with a seed the open case's numbers are drawn again up to its last
// roll, so that its next roll is the one that it would have been.
dzRedo()
BEGIN
  LOCAL rdI, rdF;
  IF dzSeed > 0 AND dzSt == 1 THEN
    dzDeal();
    FOR rdI FROM 1 TO dzN DO rdF := dzRoll(dzLd, dzFace, dzQ); END;
  END;
END;

// A new case: a die, and no rolls yet.
dzNew()
BEGIN
  dzCSd := dzNSd;
  dzDeal();
''')
b.r('''// A new game: no cases and no points, and a first case.  A seed sets
// the random numbers here, so that the same seed gives the same game.
''', '''// A new game: no cases and no points, and a first case, which starts
// from the seed, so that the same seed gives the same game.
''')
b.r('''  dzSdOK := 1;
  IF dzSeed > 0 THEN
    IFERR RANDSEED(dzSeed); THEN dzSdOK := 0; END;
  END;
  dzNew();
''', '''  dzSdOK := 1;
  dzNSd := dzSeed;
  dzNew();
''')
b.r('''      IF dzV == 2 THEN drS := drS + "a false accusation, " + dzMn + "50 points."; ELSE drS := drS + "a miss, " + dzMn + "50 points."; END;
''', '''      IF dzV == 2 THEN drS := drS + "a false accusation, "; ELSE drS := drS + "a miss, "; END;
      drS := drS + dzMn + "50 points, less " + dzPl(dzN, "roll") + ".";
''')
b.r('''  dzLn("call costs 50.  So roll enough to be sure, but not more:", 100, dzGRN);
  dzLn("evidence costs something, and so does a wrong decision.", 113, dzGRN);
  dzLn("The dashed magenta line is what a fair die would give each", 131, dzMAG);
  dzLn("face: n/6, where n is the number of rolls.  Even a fair die's", 144, dzMAG);
  dzLn("bars wander above and below it, more so with few rolls.", 157, dzMAG);
''', '''  dzLn("call costs 50.  Evidence costs something, and so does a wrong", 100, dzGRN);
  dzLn("decision.  A lightly loaded die is hard to catch: for 1 time in", 113, dzGRN);
  dzLn("4, 30 rolls cost 30 points and win back at most about 8 on", 126, dzGRN);
  dzLn("average: you are right more often, but you score less.", 139, dzGRN);
  dzLn("The dashed magenta line is what a fair die would give each", 157, dzMAG);
  dzLn("face: n/6, where n is the number of rolls.  Even a fair die's", 170, dzMAG);
  dzLn("bars wander above and below it, more so with few rolls.", 183, dzMAG);
''')
b.r('''  dzLn("and more misses.  More rolls lower both, at a cost.", 126, dzRED);
  dzLn("A court faces the same choice.  Convicting an innocent", 144, dzBLUE);
  dzLn("person is a false accusation, and freeing a guilty one is a", 157, dzBLUE);
  dzLn("miss; the law asks for proof beyond a reasonable doubt", 170, dzBLUE);
  dzLn("because it counts the first mistake as the worse one.", 183, dzBLUE);
''', '''  dzLn("and more misses.  With one rule for every die, more rolls", 126, dzRED);
  dzLn("lower the misses; the rule sets the false accusations.", 139, dzRED);
  dzLn("A court faces the same choice.  Convicting an innocent", 157, dzBLUE);
  dzLn("person is a false accusation, and freeing a guilty one is a", 170, dzBLUE);
  dzLn("miss; the law asks for proof beyond a reasonable doubt", 183, dzBLUE);
  dzLn("because it counts the first mistake as the worse one.", 196, dzBLUE);
''')
b.r('''  dzLn("About " + CHAR(945) + " of the fair dice are accused, however many rolls:", 87, dzRED);
''', '''  dzLn("With 20 rolls or more, about " + CHAR(945) + " of the fair dice are accused:", 87, dzRED);
''')
b.r('''  RECT_P(G0, 0, 0, 319, 239, dzWHT, dzWHT);
  IF dzSeed > 0 THEN
    IFERR RANDSEED(dzSeed); THEN dzSdOK := 0; END;
  END;
''', '''  RECT_P(G0, 0, 0, 319, 239, dzWHT, dzWHT);
''')
b.r('''  LOCAL mdS, mdX;
  DIMGROB_P(G1, 320, 240, dzWHT);
  TEXTOUT_P("Many dice: n = " + dzF(dzMK, 0) + " rolls, " + CHAR(945) + " = " + STRING(dzMa, 2, 3), G1, 6, 2, 2, dzBLUE, 308);
''', '''  LOCAL mdS, mdX, mdD;
  DIMGROB_P(G1, 320, 240, dzWHT);
  // alpha with 3 decimals, or as many more, up to 8, as it was typed with
  mdD := 3;
  WHILE mdD < 8 AND ROUND(dzMa, mdD) <> dzMa DO mdD := mdD + 1; END;
  TEXTOUT_P("Many dice: n = " + dzF(dzMK, 0) + " rolls, " + CHAR(945) + " = " + STRING(ROUND(dzMa, mdD), 2, mdD), G1, 6, 2, 2, dzBLUE, 308);
''')
b.r('''  TEXTOUT_P("About " + CHAR(945) + " of the fair dice are accused, whatever n is.", G1''', '''  TEXTOUT_P("With 20 rolls or more, about " + CHAR(945) + " of the fair dice are accused.", G1''')
b.r('''    IF mnAct == 6 THEN mnGo := 0; END;
  END;
  RETURN 0;
END;


// ------------------------------------------------------------
// THE SETTINGS''', '''    IF mnAct == 6 THEN mnGo := 0; END;
  END;
  dzRedo();
  RETURN 0;
END;


// ------------------------------------------------------------
// THE SETTINGS''')
b.r('TEXTOUT_P("beta ver03", G1', 'TEXTOUT_P("beta ver04", G1')
b.write()
