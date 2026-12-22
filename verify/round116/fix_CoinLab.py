"""fix_CoinLab.py: builds CoinLab beta ver04 from beta ver03 (round 116)"""
from pk import *
import hlp
S = Prg('CoinLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 116: THE FOUR-POINT STANDARD.  Help said that a made-up list seldom has a run of six; at
//   the usual setting 71% of the program's made-up lists have one, so help pages 1 and 3 say what the made-up list
//   is and which clue is the better one: the switches.  After a pick the page says how often a real coin switches,
//   and Many also counts the pairs in which the list with fewer switches was the real one.
//   With a seed, each round has its own random numbers, so a look at Many no longer changes the next round, and Again
//   on Many makes new lists.  Seed 0 after a seed starts the random numbers from the clock.  Many works out the exact
//   probability once (it did so at every key, 0.9 s) and starts with 30 pairs (50 took about 15 s).  A box says that
//   new lists are being made.  Help opens at the page about the screen in sight and has a seventh page with the
//   limits.  Forms come back after a refusal, and a key or a tap without a job draws nothing.
''')
r('LOCAL xqMR6, xqMF6, xqMRS, xqMFS;\n', '''LOCAL xqMR6, xqMF6, xqMRS, xqMFS;
// ---- beta ver04: the pairs in which the list with fewer switches was
//      the real one, the exact probability of a run of 6 or more, the
//      lists shown and the times Many ran (for the seed) ----
LOCAL xqMSw, xqMEx, xqNo, xqMNo;
''')
# ---- the seed
r('''// A new round: a real list''', '''// beta ver04: the random numbers of one round, or of one page of many
// lists.  With a seed, round 1 starts from the seed itself, and every
// later round and every page of many lists from a number of its own,
// 10,000 apart, so that no page changes the next round.
xqSeedIt(siK)
BEGIN
  IF xqSeed == 0 THEN RETURN 0; END;
  IFERR RANDSEED(xqSeed + 10000 * siK); THEN xqSdOK := 0; END;
  RETURN 1;
END;

// A new round: a real list''')
r('''  LOCAL nwR, nwF, nwT;
''', '''  LOCAL nwR, nwF, nwT;
  xqSeedIt(xqNo MOD 500);
  xqNo := xqNo + 1;
''')
S.cut('''  xqSdOK := 1;
  IF xqSeed > 0''', '  xqNew();', '''  xqSdOK := 1; xqNo := 0; xqMNo := 0;
''')
r('// A new game: no rounds yet, and a first round.  A seed sets the\n// random numbers here, so that the same seed gives the same lists.\n', '// A new game: no rounds yet, and a first round.\n')
S.cut('''  IF xqSeed > 0 THEN
    IFERR''', '  FOR mrI FROM 1 TO xqMR DO', '''  xqSeedIt(500 + xqMNo MOD 400);
  xqMNo := xqMNo + 1;
''')
# ---- many
r('  xqMP := 0; xqMRu := 0; xqMR6', '  xqMP := 0; xqMRu := 0; xqMSw := 0; xqMR6')
r('    IF mrW == mrP THEN xqMRu := xqMRu + 1; END;\n    xqMP := mrI;\n  END;\n', '''    IF mrW == mrP THEN xqMRu := xqMRu + 1; END;
    IF mrR(2) < mrF(2) THEN xqMSw := xqMSw + 1; END;
    xqMP := mrI;
  END;
  xqMEx := 1 - xqExact(xqMK, 5);
''')
S.cut('  TEXTOUT_P("Real lists, a run of 6 or more: "', '  BLIT_P(G0, 0, 0, G1);\n  DRAWMENU({"Again"', '''  TEXTOUT_P("Real lists, a run of 6 or more: " + xqShare(xqMR6, xqMP) + "; exact " + xqPct(xqMEx), G1, 6, 151, 1, xqBLUE, 308);
  TEXTOUT_P("Made-up lists, a run of 6 or more: " + xqShare(xqMF6, xqMP), G1, 6, 164, 1, xqMAG, 308);
  TEXTOUT_P("The rule picked the real list: " + xqShare(xqMRu, xqMP), G1, 6, 177, 1, xqGRN, 308);
  TEXTOUT_P("The real list had fewer switches: " + xqShare(xqMSw, xqMP), G1, 6, 190, 1, xqGRN, 308);
  IF DIM(xqNote) > 0 THEN
    TEXTOUT_P(xqNote, G1, 6, 203, 1, xqORNG, 308);
  ELSE
    TEXTOUT_P("Switches, on average: real " + xqF(xqMRS / xqMP, 1) + ", made up " + xqF(xqMFS / xqMP, 1) + ".", G1, 6, 203, 1, xqGRAY, 308);
  END;
''')
r('from 20 to 400; 200 is usual", "From 20 to 100; 50 is usual"', 'from 20 to 400; 200 is usual", "From 20 to 100; 30 is usual"')
r('//      flips, 50 pairs ----', '//      flips, 30 pairs ----'); r('  xqMK := 200; xqMR := 50;\n  xqMP := 0; xqMRu := 0;', '  xqMK := 200; xqMR := 30;\n  xqMP := 0; xqMRu := 0; xqMSw := 0; xqMEx := 0;')
r('  xqManyRun();\n  mnGo := 1;\n', '  xqManyRun();\n  mnGo := 1; mnNew := 1;\n'); r('  LOCAL mnY;\n  xqManyRun', '  LOCAL mnY, mnNew;\n  xqManyRun')
r('    xqManyDraw();\n    xqNote := "";\n', '    IF mnNew == 1 THEN xqManyDraw(); xqNote := ""; END;\n    mnNew := 0;\n')
r('    IF mnAct == 1 THEN xqManyRun(); END;', '    // beta ver04: a key or a tap without a job draws nothing\n    IF mnAct == 1 OR mnAct == 2 OR mnAct == 5 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN xqManyRun(); END;')
r('    IF mnAct == 5 THEN xqHelp(); END;\n    IF mnAct == 6 THEN mnGo := 0; END;', '    IF mnAct == 5 THEN xqHelp(4); END;\n    IF mnAct == 6 THEN mnGo := 0; END;')
hlp.loop(S, 'xqManySet', 'msOK', '  xqMK := msN;', 'xqMsg'); hlp.loop(S, 'xqSet', 'seOK', '  xqS := (8 - seI) / 10;', 'xqMsg')
# ---- the settings
r('  xqS := (8 - seI) / 10;\n  xqSeed := seS;\n', '''  // beta ver04: without this the numbers would go on from the last
  // seed, the same on every calculator that used it
  IF seS == 0 AND xqSeed > 0 THEN
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN seI := seI; END;
  END;
  xqS := (8 - seI) / 10;
  xqSeed := seS;
  xqBusy("Making two new lists ...");
''')
# ---- the main page
r('  TEXTOUT_P("Real or fake?  Which list of 200 flips came from a coin?", G1, 6, 19, 1, xqGRAY, 308);\n  dwOn := IFTE(xqSt == 2, 1, 0);\n', '''  dwOn := IFTE(xqSt == 2, 1, 0);
  dwS := "Real or fake?  Which list of 200 flips came from a coin?";
  // beta ver04: after the pick, the better of the two clues
  IF dwOn == 1 THEN dwS := "In 200 flips a real coin switches sides about 100 times."; END;
  TEXTOUT_P(dwS, G1, 6, 19, 1, xqGRAY, 308);
''')
r('      IF mnAct == 1 THEN xqNew(); END;\n', '      IF mnAct == 1 THEN xqBusy("Making two new lists ..."); xqNew(); END;\n')
r('not decided and not scored."; END;\n    xqNew();', 'not decided and not scored."; END;\n    xqBusy("Making two new lists ...");\n    xqNew();')
r('  IF muI == 5 THEN xqGame(); xqNote', '  IF muI == 5 THEN xqBusy("Making two new lists ..."); xqGame(); xqNote'); r('  IF muI == 6 THEN xqHelp(); END;', '  IF muI == 6 THEN xqHelp(1); END;')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  xqWelcome();\n  mnGo := 1;\n', '  xqWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    xqVals();\n    xqDraw();\n    xqNote := "";                      // a note lasts one frame\n', '    xqVals();\n    // beta ver04: the page is drawn when something changed\n    IF mnNew == 1 THEN xqDraw(); xqNote := ""; END;   // a note lasts one frame\n    mnNew := 0;\n')
r('    // the soft keys while a round is open: A real', '''    IF mnAct >= 1 AND mnAct <= 6 THEN mnNew := 1; END;
    IF mnAct >= 7 AND xqSt == 1 THEN mnNew := 1; END;
    IF xqSt == 2 AND mnAct == 2 THEN mnNew := 0; END;    // the key without a name
    // the soft keys while a round is open: A real''')
r('    IF mnAct == 5 THEN xqHelp(); END;\n    IF mnAct == 6 THEN mnGo := xqMenu(); END;', '    IF mnAct == 5 THEN xqHelp(IFTE(xqSt == 2, 2, 1)); END;\n    IF mnAct == 6 THEN mnGo := xqMenu(); END;')
r('// A share as text', '// A proportion as text')
# ---- help
i = S.t.index('// Six help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// MANY LISTS AT ONCE'); pg = hlp.split(S.t[i:j], 'xqPgEnd'); assert len(pg) == 6
for k in pg: pg[k] = pg[k].replace('help %d/6' % k, 'help %d/7' % k)
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(1, '  xqLn("one the way people who fake coin flips tend to write them.", 87, xqBLK);\n', '  xqLn("one: it switches sides too often, as people who fake coin", 87, xqBLK);\n  xqLn("flips tend to do.", 100, xqBLK);\n')
for a, b in ((162, 175), (149, 162), (131, 144), (118, 131), (105, 118)): pg[1] = pg[1].replace(', %d, xq' % a, ', %d, xq' % b)
e(2, 'So a fake list tends"', 'So their lists tend"'); pg[1] = pg[1].replace('(page 3)', '(page 3)')
i3 = pg[3].index('  xqLn("Against the perfect fake'); pg[3] = pg[3][:i3] + '''  xqLn("At 6 times in 10 the fake is a careful one: 71 in 100 such", 118, xqMAG);
  xqLn("lists still have a run of 6 or more.  Then the switches are", 131, xqMAG);
  xqLn("the better clue.  The rule is right in about 84 of 100 pairs;", 144, xqMAG);
  xqLn("the real list has fewer switches in about 98 of 100.", 157, xqMAG);
  xqLn("Against the perfect fake nobody can do better than a guess,", 175, xqRED);
  xqLn("right half of the time: both lists then come from the same", 188, xqRED);
  xqLn("kind of coin.", 201, xqRED);
'''
e(4, 'rule picked the real list.', 'rule was right, and those where fewer switches were right.')
e(4, 'Under the bars stands the exact probability that a real list has', 'Under the bars, "exact" is the probability that a real list has')
e(4, 'to 400, and the number of pairs.  With fewer flips, long', 'to 400, and the pairs, from 20 to 100.  With fewer flips, long')
pg[4] = pg[4].replace('"exact"', "'exact'") + '  xqLn("Again makes new pairs.  Esc stops after 20 pairs or more.", 188, xqGRN);\n'
e(6, 'A seed gives the same lists every time, so that a class can', 'A seed gives the same rounds every time, so that a class can')
pg[7] = '''  xqPage("CoinLab help 7/7: What it does not do", xqRED, xqWHT);
  xqLn("The made-up list is the program's own simple fake: it only", 30, xqBLK);
  xqLn("switches too often.  A person who makes up flips can leave", 43, xqBLK);
  xqLn("other signs, or none at all.", 56, xqBLK);
  xqLn("So a list with no run of 6 is not proof that a person made", 74, xqMAG);
  xqLn("it up: 3 or 4 in 100 real lists of 200 flips have none.", 87, xqMAG);
  xqLn("The random numbers come from the calculator's RANDOM and", 105, xqBLUE);
  xqLn("RANDINT, which follow a rule and only look random.", 118, xqBLUE);
  xqLn("The game always has lists of 200 flips.  Many has 20 to 400.", 136, xqGRAY);
  xqLn("A teaching aid, not validated for forensic, clinical or legal", 154, xqRED);
  xqLn("use.  CoinLab beta ver04, December 2026.", 167, xqRED);
'''
S.t = S.t[:i] + hlp.join(pg, 'xq', 'xqPgEnd') + S.t[j:]
r('"beta ver03", G1', '"beta ver04", G1'); r('and six help pages, one on a famous homework of 200 flips.', 'and seven help pages, one on a famous homework.')
r('  TEXTOUT_P("Any key or tap to begin"', '  TEXTOUT_P("A teaching aid: not validated for forensic use.", G1, 14, 175, 1, xqRED, 292);\n  TEXTOUT_P("Any key or tap to begin"')
r('"Any key or tap to begin"', '"Any key or tap = start"')
r('  LOCAL stI, stB, stC, stW, stF;', '  LOCAL stI, stB, stC, stW;')
S.save()
META = dict(changed=[
 ('Help says what the made-up list is, and which clue is the better one.', 'Help told the student that a made-up list seldom has a run of six. That is so for lists that people write, but 71 in 100 of the program\'s own made-up lists have one at the usual setting (6 switches in 10), and Many showed it. Help 3 now says so, and that the real list has fewer switches in about 98 of 100 pairs, while the rule is right in about 84.'),
 ('After a pick the page says that a real coin switches about 100 times in 200 flips,', 'above the two lists with their own counts.'),
 ('Many also counts the pairs in which the real list had fewer switches.', 'The exact probability stands on the line of the real lists.'),
 ('With a seed every round has its own random numbers.', 'A look at Many set the numbers back, so a student who opened it got another round 2 than a classmate who did not, and Again drew the same picture. Round 1 of a seed gives the same lists as in beta ver03; later rounds give others.'),
 ('Seed 0 after a seed starts the random numbers from the clock.', 'They went on from the seed, the same on every calculator.'),
 ('Many is faster.', 'It starts with 30 pairs (about 9 s by the count of steps; 50 took about 15), and the exact probability is worked out once, not at every key (0.9 s at 200 flips, 1.7 s at 400).'),
 ('A box says "Making two new lists ..."', 'while a round is made (about 1.4 s).'),
 ('Help opens at the page about the screen in sight,', 'the left key goes back, and page 7 says what the program does not do.'),
 ('Forms come back with what was typed after a refusal.', 'A key or a tap without a job draws nothing.')],
 fixed=[('Help called a run of six the mark of a real list, and the program\'s own fakes mostly have one', 'The text described people\'s lists (Hill, 1999), not the program\'s'),
  ('Many changed the next rounds of a game with a seed', 'It set the random numbers back to the seed')],
 steps=['The opening page: every line is whole.', 'Settings, 6 times in 10, seed 5; pick A real. The line under the title says "In 200 flips a real coin switches sides about 100 times."', 'Next; note both lists\' runs and switches after a pick. Then Settings again with seed 5, pick, Many, Back, Next, pick: the same runs and switches.', 'Many: time the 30 pairs. The five lines under the chart are whole; "exact 96.5%". Again: other bars.', 'Many, Help: help 4 opens. Left goes to help 3. Help 3, 4 and 7: every line is whole.', 'Many, Set, 10 flips: the box refuses, and the form comes back with 10.', 'Settings, seed 0 after seed 5: the lists differ from those of seed 5.'],
 choices=[('The made-up list only switches too often; it does not copy a person', 'help pages 1, 3 and 7 say so'), ('The rule looks at runs first, though switches are the better clue here', 'help page 3 gives both results')],
 limits='Hill\'s article was not opened again. The times were worked out from the number of steps, not measured.',
 book=['With a seed, rounds after the first, and Many, give other lists than beta ver03 did.', 'Many starts with 30 pairs, not 50.', 'Help has seven pages, not six.', 'A picture of Many, of the opening page, of a decided round or of help needs a new capture.'],
 same='The real and the made-up lists, the rule, the longest runs, the switches and the exact probability are worked out as before.')
