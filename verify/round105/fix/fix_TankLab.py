"""fix_TankLab.py: builds programs/TankLab_beta_ver03.txt from beta ver02 (round 105)."""
from r105 import B
b = B('programs/TankLab_beta_ver02.txt', 'programs/TankLab_beta_ver03.txt')
b.r('// TANKLAB - beta ver02', '// TANKLAB - beta ver03')
b.r('''//   numbers of a few captured tanks, and try to beat the rule
//   that statisticians used in World War II.
''', '''//   numbers of a few captured tanks, and try to beat a rule
//   like the one that statisticians used in World War II.
''')
b.r('''// Firmware: written for the 2026-09-09 firmware (2.4.2).  This
//   version has run in the PC harness (ppl_run_v3e) and on the
//   HP Prime Virtual Calculator; not yet on a G1 or a G2.
''', '''// Firmware: written for the 2026-09-09 firmware (2.4.2).  Beta
//   ver01 and ver02 ran in the PC harness (ppl_run_v3e) and on the
//   HP Prime Virtual Calculator; beta ver03 has run in a runner on a
//   PC only (verify/round105/); none yet on a G1 or a G2.
''')
b.r('''//   programs".  The page Many says "the proportion below N" where it said "the share below N".  No number, no
//   formula and no key changed; only words on the screen did.
''', '''//   programs".  The page Many says "the proportion below N" where it said "the share below N".  No number, no
//   formula and no key changed; only words on the screen did.
// beta ver03 (22 Dec 2026): Round 105: WHAT HELP 5/7 SAYS OF THE THREE RULES, AND A SEED THAT HOLDS.  Help 5/7
//   said that the rule m + (m - k)/k "spreads the least"; the largest number, m, spreads less (for N = 300 and
//   k = 5 the SDs are 42.0 and 50.4, and 76.9 for twice the average), as the page of many rounds shows.  It also
//   said that an unbiased rule's estimates are "too high as much as too low"; for the same N and k, 39.9% of the
//   rule's estimates are below N.  The help now says that they average out to N.  With a seed, Again on the page
//   of many rounds gave the same picture every time, and opening that page changed the rounds that followed: now
//   Again plays new rounds, and each round of a seeded game has a seed of its own (a seed's first round is as
//   it was in beta ver02; the rounds after it are others).  The page of many rounds shows a box from the first
//   round on, and a key with no job no longer draws the page again (about 6 s).  New round in Menu says that the
//   open round was skipped, as the soft key New does.  The opening page says "a rule like the one that they used".
//   No estimate, no point and no formula changed.
''')
b.r('''LOCAL kqTX, kqTY, kqNote;
''', '''LOCAL kqTX, kqTY, kqNote;
// ---- in a game with a seed: the next round's own seed ----
LOCAL kqNSd;
''')
b.r('''// A new round: a secret N from the settings' range, and k tanks.
kqNew()
BEGIN
  kqN := RANDINT(kqLo, kqHi);
''', '''// A new round: a secret N from the settings' range, and k tanks.  In a
// game with a seed every round starts from a seed of its own, which the
// round before it drew, so that the page of many rounds, which uses
// random numbers too, does not change the rounds that follow.
kqNew()
BEGIN
  IF kqSeed > 0 THEN
    IFERR RANDSEED(kqNSd); THEN kqSdOK := 0; END;
  END;
  kqN := RANDINT(kqLo, kqHi);
''')
b.r('''  kqG := 0;
  kqSt := 1;
END;
''', '''  kqG := 0;
  kqSt := 1;
  IF kqSeed > 0 THEN kqNSd := RANDINT(1, 999999); END;
END;
''')
b.r('''// A new game: no rounds, no points, and a first round.  A seed sets
// the random numbers here, so that the same seed gives the same
// game; RANDSEED is tried inside IFERR, and kqSdOK says whether it
// worked.
''', '''// A new game: no rounds, no points, and a first round, which starts
// from the seed, so that the same seed gives the same game; RANDSEED
// is tried inside IFERR (in kqNew), and kqSdOK says whether it worked.
''')
b.r('''  kqSdOK := 1;
  IF kqSeed > 0 THEN
    IFERR RANDSEED(kqSeed); THEN kqSdOK := 0; END;
  END;
  kqNew();
''', '''  kqSdOK := 1;
  kqNSd := kqSeed;
  kqNew();
''')
b.r('''  kqLn("A rule whose estimates are centered on N is unbiased: its", 100, kqMAG);
  kqLn("estimates are too high as much as too low.  The largest is", 113, kqMAG);
  kqLn("biased: nearly all of its estimates are below N.  Twice the", 126, kqMAG);
  kqLn("average is centered on N + 1, but it spreads widely.  The", 139, kqMAG);
  kqLn("rule m + (m " + kqMn + " k)/k is unbiased and spreads the least.", 152, kqMAG);
  kqLn("SD, the standard deviation, measures the spread: how far", 170, kqGRAY);
  kqLn("the estimates usually fall from their own average.", 183, kqGRAY);
''', '''  kqLn("A rule is unbiased if its estimates average out to N.  The", 100, kqMAG);
  kqLn("largest is biased: it spreads the least, but nearly all of its", 113, kqMAG);
  kqLn("estimates are below N.  Twice the average averages N + 1,", 126, kqMAG);
  kqLn("but it spreads widely.  The rule m + (m " + kqMn + " k)/k is unbiased,", 139, kqMAG);
  kqLn("and it spreads less than twice the average does.", 152, kqMAG);
  kqLn("SD, the standard deviation, measures the spread: how far", 170, kqGRAY);
  kqLn("the estimates usually fall from their own average.", 183, kqGRAY);
''')
b.r('''  kqLn("page of many rounds, Enter plays them again and Esc goes", 157, kqGRAY);
''', '''  kqLn("page of many rounds, Enter plays new rounds and Esc goes", 157, kqGRAY);
''')
b.r('''  RECT_P(G0, 0, 0, 319, 239, kqWHT, kqWHT);
  IF kqSeed > 0 THEN
    IFERR RANDSEED(kqSeed); THEN kqSdOK := 0; END;
  END;
''', '''  RECT_P(G0, 0, 0, 319, 239, kqWHT, kqWHT);
  kqBusy("Playing " + kqF(kqMR, 0) + " rounds ...");
''')
b.r('''kqManyDraw()
BEGIN
''', '''// The page of many rounds.  It is kept in G2, so that kqManyShow can
// show it again without working out the charts and the SDs (about 6 s
// for 1,000 rounds on a G1).
kqManyDraw()
BEGIN
''')
b.r('''  LOCAL mdA, mdB, mdC, mdW, mdP;
''', '''  LOCAL mdA, mdB, mdC, mdW, mdP;
  kqBusy("Drawing the three charts ...");
''')
b.r('''    TEXTOUT_P("A good rule centers on N, with little spread.", G1, 6, 205, 1, kqGRAY, 308);
  END;
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"Again", "Set", "", "", "Help", "Back"});
END;
''', '''    TEXTOUT_P("A good rule centers on N, with little spread.", G1, 6, 205, 1, kqGRAY, 308);
  END;
  DIMGROB_P(G2, 320, 240, kqWHT);
  BLIT_P(G2, 0, 0, G1);
  kqManyShow();
END;
''')
b.r('''// The page of many rounds.  It is kept''', '''// The page of many rounds as it was last drawn, with its soft keys.
kqManyShow()
BEGIN
  BLIT_P(G0, 0, 0, G2);
  DRAWMENU({"Again", "Set", "", "", "Help", "Back"});
END;

// The page of many rounds.  It is kept''')
b.r('''  LOCAL mnY;
  kqManyRun();
  mnGo := 1;
''', '''  LOCAL mnY, mnDr;
  kqManyRun();
  // mnDr: 1 draw the page; 2 show it again (after a form or the help);
  // 0 it is still on the screen
  mnGo := 1; mnDr := 1;
''')
b.r('''    kqManyDraw();
    kqNote := "";
''', '''    IF mnDr == 1 THEN kqManyDraw(); END;
    IF mnDr == 2 THEN kqManyShow(); END;
    mnDr := 0;
    kqNote := "";
''')
b.r('''    IF mnAct == 1 THEN kqManyRun(); END;
    IF mnAct == 2 THEN
      IF kqManySet() == 1 THEN kqManyRun(); END;
    END;
    IF mnAct == 5 THEN kqHelp(); END;
''', '''    IF mnAct == 1 THEN kqManyRun(); mnDr := 1; END;
    IF mnAct == 2 THEN
      mnDr := 2;
      IF kqManySet() == 1 THEN kqManyRun(); mnDr := 1; END;
    END;
    IF mnAct == 5 THEN kqHelp(); mnDr := 2; END;
''')
b.r('''  IF muI == 1 THEN kqNew(); END;
''', '''  IF muI == 1 THEN
    IF kqSt == 1 THEN kqNote := "The last round was skipped and not scored."; END;
    kqNew();
  END;
''')
b.r('"Each round scores your guess and the rule that they used."', '"Each round scores you and a rule like the one that they used."')
b.r('TEXTOUT_P("beta ver02", G1', 'TEXTOUT_P("beta ver03", G1')
b.write()
