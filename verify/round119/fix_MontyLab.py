"""fix_MontyLab.py: builds MontyLab beta ver03 from beta ver02 (round 119)"""
from pk import *
import hlp
S = Prg('MontyLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 119: THE FOUR-POINT STANDARD.  Help page 6 says that a seed gives a class the same games, and it
//   did so only while every student picked the same door: the host's pick took a random number in some games and
//   not in others.  Each game now has its own random numbers, so its car is behind the same door whatever was picked
//   before, and also after a look at Many; Again on Many plays new games.  Seed 0 after a seed starts from the clock.
//   "Start a new game" in the menu emptied the whole record at once, under "Next game"; it is "Clear the record" now, and it
//   asks first.  "Staying wins this game if and only if switching loses it." is said in plain words, and "1 games" is gone.
//   Help page 5 adds what the header's record of Tierney (1991) has: Gardner and Diaconis said that the answer
//   depends on what the host must do.  Help opens at the page about the screen in sight, the forms come back after
//   a refusal, and a key or a tap without a job draws nothing.
''')
# ---- the seed
r('LOCAL mhTX, mhTY, mhNote;\n', '''LOCAL mhTX, mhTY, mhNote;
// ---- beta ver03: the games made and the times Many ran (for the seed) ----
LOCAL mhMade, mhRuns;
''')
r('// A new game: the car behind one of the doors', '''// beta ver03: the random numbers of one game, or of one page of many
// games.  With a seed, game 1 starts from the seed itself, and every
// later game and every page of many games from a number of its own,
// 10,000 apart, so that no pick and no page changes the next game.
mhSeedIt(siK)
BEGIN
  IF mhSeed == 0 THEN RETURN 0; END;
  IFERR RANDSEED(mhSeed + 10000 * siK); THEN mhSdOK := 0; END;
  RETURN 1;
END;

// A new game: the car behind one of the doors''')
r('mhNew()\nBEGIN\n', 'mhNew()\nBEGIN\n  mhSeedIt(mhMade MOD 500);\n  mhMade := mhMade + 1;\n')
r('// A new game, with the record emptied.  A seed sets the random numbers\n// here, so that the same seed gives the same games.\n', '// A new game, with the record emptied.\n')
r('  mhSdOK := 1;\n  IF mhSeed > 0 THEN\n    IFERR RANDSEED(mhSeed); THEN mhSdOK := 0; END;\n  END;\n  mhNew();', '  mhSdOK := 1; mhMade := 0; mhRuns := 0;\n  mhNew();')
r('  IF mhSeed > 0 THEN\n    IFERR RANDSEED(mhSeed); THEN mhSdOK := 0; END;\n  END;\n  FOR mrI', '  mhSeedIt(500 + mhRuns MOD 400);\n  mhRuns := mhRuns + 1;\n  FOR mrI')
# ---- words
r('TEXTOUT_P("Staying wins this game if and only if switching loses it."', 'TEXTOUT_P("When staying wins a game, switching loses it, and the reverse."')
r('"The host showed the car in " + mhF(mhMV, 0) + " games, which did not count."', '"The host showed the car in " + mhPl(mhMV, "game") + IFTE(mhMV == 1, ", which did not count.", ", and those did not count.")')
# ---- many games
hlp.loop(S, 'mhManySet', 'msOK', '  mhMK := msN;', 'mhMsg')
r('  LOCAL mnY;\n  mhManyRun();\n  mnGo := 1;\n', '  LOCAL mnY, mnNew;\n  mhManyRun();\n  mnGo := 1; mnNew := 1;\n')
r('    mhManyDraw();\n    mhNote := "";\n', '    // beta ver03: a key or a tap without a job draws nothing\n    IF mnNew == 1 THEN mhManyDraw(); mhNote := ""; END;\n    mnNew := 0;\n')
r('    IF mnAct == 1 THEN mhManyRun(); END;\n', '    IF mnAct == 1 OR mnAct == 2 OR mnAct == 5 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN mhManyRun(); END;\n')
r('    IF mnAct == 5 THEN mhHelp(); END;\n    IF mnAct == 6 THEN mnGo := 0; END;', '    IF mnAct == 5 THEN mhHelp(4); END;\n    IF mnAct == 6 THEN mnGo := 0; END;')
# ---- the settings
hlp.loop(S, 'mhSet', 'seOK', '  mhKnow := 2 - seI;', 'mhMsg')
r('  mhSeed := seS;\n', '''  // beta ver03: without this the numbers would go on from the last
  // seed, the same on every calculator that used it
  IF seS == 0 AND mhSeed > 0 THEN
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN seS := 0; END;
  END;
  mhSeed := seS;
''')
# ---- the menu
r('mhMenu()\nBEGIN\n', '''mhMenu()
BEGIN
  LOCAL muY;
''')
r('"Settings", "Start a new game", "Help", "Quit"', '"Settings", "Clear the record", "Help", "Quit"')
r('  IF muI == 5 THEN mhGame(); mhNote := "A new game: no games played yet."; END;\n', '''  IF muI == 5 THEN
    // beta ver03: a record is emptied only after a yes
    muY := 1;
    IF mhRg + mhRv > 0 THEN
      muY := 0;
      CHOOSE(muY, "Clear the record?", {"Yes, clear " + mhPl(mhRg + mhRv, "game"), "No, keep it"});
      mhAfter();
    END;
    IF muY == 1 THEN mhGame(); mhNote := "The record is empty, and this is a new game."; ELSE mhNote := "The record was kept."; END;
  END;
''')
# ---- help
i = S.t.index('// Six help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// MANY GAMES AT ONCE'); pg = hlp.split(S.t[i:j], 'mhPgEnd'); assert len(pg) == 6
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
pg[5] = pg[5][:pg[5].index('  mhLn("switching (8 cars), and agreed')] + '''  mhLn("switching (8 cars).  Martin Gardner and Persi Diaconis added", 165, mhBLUE);
  mhLn("that the answer depends on what the host must do.  Here he", 178, mhRED);
  mhLn("always opens doors and always offers the switch.", 191, mhRED);
  mhLn("(Tierney, 1991, The New York Times.)", 204, mhGRAY);
'''
e(6, '"A seed gives the same games every time, so that a class can"', '"A seed puts the car behind the same doors every time, so a"'); e(6, '"play the same games; 0 gives new ones.  New settings start"', '"class can play the same games; 0 gives new ones.  New"'); e(6, '"a new game."', '"settings start a new record."')
S.t = S.t[:i] + hlp.join(pg, 'mh', 'mhPgEnd') + '\n' + S.t[j:]
r('  IF muI == 6 THEN mhHelp(); END;', '  IF muI == 6 THEN mhHelp(1); END;'); r('    IF mnAct == 5 THEN mhHelp(); END;', '    IF mnAct == 5 THEN mhHelp(IFTE(mhKnow == 0, 3, IFTE(mhSt == 4, 2, 1))); END;')
# ---- the opening page and the main loop
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('history.", G1, 14, 148, 1, mhBLUE, 292);', 'history.", G1, 14, 148, 1, mhBLUE, 292);\n  TEXTOUT_P("What to do: tap a door, then Stay or Switch.  Play twenty.", G1, 14, 166, 1, mhMAG, 292);\n  TEXTOUT_P("A teaching aid: not validated for forensic or legal use.", G1, 14, 183, 1, mhRED, 292);')
r('  LOCAL mnY, mnS, mnD, mnS0;\n', '  LOCAL mnY, mnS, mnD, mnS0, mnNew;\n'); r('  mhWelcome();\n  mnGo := 1;\n', '  mhWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    mhVals();\n    mhDraw();\n    mhNote := "";                      // a note lasts one frame\n', '    // beta ver03: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN mhVals(); mhDraw(); mhNote := ""; END;\n    mnNew := 0;\n')
r('    mnS0 := mhSt;\n    IF mnS0 == 1', '    mnS0 := mhSt;\n    IF mnAct >= 3 OR (mnAct > 0 AND mnS0 >= 2) THEN mnNew := 1; END;\n    IF mnS0 == 1')
S.save()
META = dict(changed=[
 ('A seed gives a class the same games, whatever door each student picks.', 'With seed 42, students who always picked door 1 met the car behind 3, 1, 3, 2, and those who always picked door 2 behind 3, 1, 1, 2. The car is now behind the same door in the same game for all of them, and also after a look at Many. Game 1 of a seed is the same as in beta ver02; the later games are others.'),
 ('Again on Many plays new games with a seed too.', 'It played the same ones, so the key looked dead.'),
 ('"Clear the record" asks first.', 'It was named "Start a new game", stood near "Next game", and emptied the whole record at once.'),
 ('"When staying wins a game, switching loses it, and the reverse."', 'The page said "Staying wins this game if and only if switching loses it."'),
 ('Help page 5 says that the answer depends on what the host must do', '(Gardner and Diaconis, in Tierney, 1991, as the header had it). It said that Monty Hall agreed that vos Savant was right, for which the header has no record.'),
 ('"1 game", not "1 games",', 'when a host who guesses showed the car once.'),
 ('Seed 0 after a seed starts from the clock.', 'The numbers went on from the last seed, the same on every calculator that had used it.'),
 ('Help opens at the page about the screen in sight,', 'page 4 from Many, page 2 after a game and page 3 with a host who guesses; the left key goes back. Forms come back with what was typed after a refusal, and a key or a tap without a job draws nothing.'),
 ('The opening page says what to do first,', 'and that the program is not validated for forensic or legal use.')],
 fixed=[('One seed gave students different games when they picked different doors', 'The host\'s pick took a random number only in some games, and all games shared one stream'),
  ('A tap on "Start a new game" emptied the record', 'Its name did not say so, and nothing asked')],
 steps=['The opening page: every line is whole.', 'Settings, the host knows, 3 doors, seed 42; play four games with door 1 and note where the car was; the same with door 2: the same doors.', 'After a game: "When staying wins a game, switching loses it, and the reverse." is whole.', 'Menu, Clear the record: the question "Clear the record?" with "Yes, clear 4 games"; Esc: "The record was kept."', 'Many, Again with a seed: another picture. Help there: page 4.', 'Help 5 and 6: every line is whole, and the last line of page 5 is clear of the bottom line.'],
 choices=[('The host always opens doors and always offers the switch', 'help page 5 says that the answer depends on it'), ('A game in which the guessing host shows the car does not count', 'the page and help page 3 say so')],
 limits='Selvin\'s letters and Tierney\'s article were not opened again; the sentence about Gardner and Diaconis is from the header\'s record of the article.',
 book=['Where the text says "Start a new game" in the menu, it is "Clear the record" now.', 'Where the text gives the second or a later game of a seed, or its many games, they are others now.', 'Where the text says that Monty Hall agreed, help page 5 no longer does.', 'A picture of a decided game, of the opening page, of the menu or of help pages 5 and 6 needs a new capture.'],
 same='The doors, the host who knows, the host who guesses, the exact probabilities and the chart are the same as before.')
