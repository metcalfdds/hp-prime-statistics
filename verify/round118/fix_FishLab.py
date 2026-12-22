"""fix_FishLab.py: builds FishLab beta ver05 from beta ver04 (round 118)"""
from pk import *
import hlp
S = Prg('FishLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 118: THE FOUR-POINT STANDARD.  Help said that with nets of 40 and 40 the rule's average is
//   close to the truth, and Many takes ponds of up to 2,000 fish, where those nets are far too small; help pages
//   3 and 4 now say up to how many fish it holds, and the page of many ponds names its two lines also when the nets
//   are small.  Help page 1 gives the nets and the largest pond that are set.
//   With a seed, each pond has its own random numbers, so a look at Many no longer changes the next pond, and Again
//   on Many fills new ponds.  Seed 0 after a seed starts the random numbers from the clock.  The form of the guess
//   says its limit.  Help opens at the page about the screen in sight.  Forms come back after a refusal, and
//   a key or a tap without a job draws nothing.
''')
# ---- the seed
r('LOCAL fjKZ;\n', '''LOCAL fjKZ;
// ---- beta ver05: the ponds made and the times Many ran (for the seed) ----
LOCAL fjPn, fjKn2;
''')
r('// A new pond: its fish picked', '''// beta ver05: the random numbers of one pond, or of one page of many
// ponds.  With a seed, pond 1 starts from the seed itself, and every
// later pond and every page of many ponds from a number of its own,
// 10,000 apart, so that no page changes the next pond.
fjSeedIt(siK)
BEGIN
  IF fjSeed == 0 THEN RETURN 0; END;
  IFERR RANDSEED(fjSeed + 10000 * siK); THEN fjSdOK := 0; END;
  RETURN 1;
END;

// A new pond: its fish picked''')
r('// and its nets empty.\n', '// and its nets empty.  The second net is drawn here too, unseen, so\n// that nothing between the two nets can change it.\n')
r('  fjN := RANDINT(100, fjMax);\n  fjR := 0; fjG := 0; fjEst := 0; fjNet := {};\n', '  fjSeedIt(fjPn MOD 500);\n  fjPn := fjPn + 1;\n  fjN := RANDINT(100, fjMax);\n  fjNet := fjCatch(fjN, fjM, fjC);\n  fjR := 0; fjG := 0; fjEst := 0;\n')
r('    fjNet := fjCatch(fjN, fjM, fjC);\n    fjR := 0;\n', '    fjR := 0;\n')
r('// A new game: the record emptied, and a new pond.  A seed sets the\n// random numbers here, so that the same seed gives the same ponds.\n', '// A new game: the record emptied, and a new pond.\n')
S.cut('  fjSdOK := 1;\n  IF fjSeed > 0 THEN', '  fjNew();\nEND;\n', '  fjSdOK := 1; fjPn := 0; fjKn2 := 0;\n')
S.cut('  IF fjSeed > 0 THEN\n    IFERR', '  FOR mrI FROM 1 TO fjKP DO', '  fjSeedIt(500 + fjKn2 MOD 400);\n  fjKn2 := fjKn2 + 1;\n')
# ---- the form of the guess
r('  LOCAL spG, spOK, spD, spI;\n', '  LOCAL spG, spOK, spD, spI, spEr, spGo;\n')
S.cut('    spOK := INPUT(', '    fjG := spG;\n', '''    spGo := 0;
    WHILE spGo == 0 DO
      spOK := INPUT({{spG,[0]}}, "Your guess", {"Fish:"}, {"How many fish?  Up to 99,999"});
      fjAfter();
      IF spOK == 0 THEN RETURN 0; END;
      spEr := "";
      IF spG > 99999 OR FP(spG) <> 0 OR spG < 1 THEN
        spEr := "The guess must be a whole number of fish, up to 99,999, so nothing was changed.";
      ELSE
        IF spG < spD THEN
          spEr := "You have seen " + fjF(spD, 0) + " different fish already, so the pond holds at least " + fjF(spD, 0) + ", and nothing was changed.";
        END;
      END;
      IF DIM(spEr) > 0 THEN fjMsg(spEr); ELSE spGo := 1; END;
    END;
''')
r('" fish, and nobody knows.", G1, 6, 151', '" fish, and nobody knows how many.", G1, 6, 151'); r('"The pond holds from 100 to "', '"The pond holds 100 to "')
# ---- many ponds
r('"These nets are small for this pond, so the rule runs low."', '"These nets are small, so the average (magenta) is below red."')
hlp.loop(S, 'fjManySet', 'msOK', '  fjKN := msN; fjKP := msP;', 'fjMsg')
r('LOCAL mnK, mnM, mnM1, mnGo, mnAct, mnX;\n  LOCAL mnY;\n  fjManyRun();\n  mnGo := 1;\n', 'LOCAL mnK, mnM, mnM1, mnGo, mnAct, mnX;\n  LOCAL mnY, mnNew;\n  fjManyRun();\n  mnGo := 1; mnNew := 1;\n')
r('    fjManyDraw();\n    fjNote := "";\n', '    // beta ver05: a key or a tap without a job draws nothing\n    IF mnNew == 1 THEN fjManyDraw(); fjNote := ""; END;\n    mnNew := 0;\n')
r('    IF mnAct == 1 THEN fjManyRun(); END;\n', '    IF mnAct == 1 OR mnAct == 2 OR mnAct == 5 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN fjManyRun(); END;\n')
r('    IF mnAct == 5 THEN fjHelp(); END;\n    IF mnAct == 6 THEN mnGo := 0; END;', '    IF mnAct == 5 THEN fjHelp(4); END;\n    IF mnAct == 6 THEN mnGo := 0; END;')
# ---- the settings
hlp.loop(S, 'fjSet', 'seOK', '  seL := {250, 500, 1000};', 'fjMsg')
r('  fjM := seM; fjC := seB; fjSeed := seS;\n', '''  // beta ver05: without this the numbers would go on from the last
  // seed, the same on every calculator that used it
  IF seS == 0 AND fjSeed > 0 THEN
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN seI := seI; END;
  END;
  fjM := seM; fjC := seB; fjSeed := seS;
''')
# ---- help
i = S.t.index('// Six help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// MANY PONDS AT ONCE'); pg = hlp.split(S.t[i:j], 'fjPgEnd'); assert len(pg) == 6
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
def down(k, y0, d): pg[k] = re.sub(r', (\d+), (fj[A-Z]+)\);', lambda m: ', %d, %s);' % (int(m[1]) + (d if int(m[1]) >= y0 else 0), m[2]), pg[k])
e(1, '"A pond holds some fish, from 100 to 500 of them, and you"', '"A pond holds some fish, from 100 to " + fjF(fjMax, 0) + " of them, and you"')
e(1, '"Net 1 catches 40 fish.  Each one gets a tag, and all 40"', '"Net 1 catches " + fjF(fjM, 0) + " fish.  Each one gets a tag, and all " + fjF(fjM, 0)'); e(1, '"Net 2 catches 40 fish again.  Some of them have tags."', '"Net 2 catches " + fjF(fjC, 0) + " fish again.  Some of them have tags."')
down(3, 43, 0)
pg[3] = pg[3][:pg[3].index('  fjLn("less 1 (Seber')] + '''  fjLn("less 1 (Seber, 1982).  It never divides by 0.  With nets of 40", 43, fjBLK);
  fjLn("and 40, in ponds of up to 500 fish, it lands closer to the", 56, fjBLK);
  fjLn("truth, on average, than M " + CHAR(215) + " C / R, which runs high.", 69, fjBLK);
''' + pg[3][pg[3].index('  fjLn("Both forms are right only'):]
pg[4] = pg[4][:pg[4].index('  fjLn("With nets of 40 and 40')] + '''  fjLn("With nets of 40 and 40 and up to 500 fish, the guesses spread", 105, fjMAG);
  fjLn("out, and a few land far too high, but their average, the", 118, fjMAG);
  fjLn("magenta line, lands close to the truth, the red line.", 131, fjMAG);
  fjLn("Nets that are small for the pond catch few tagged fish, or", 149, fjRED);
  fjLn("none.  The rule then cannot guess high enough, and its average", 162, fjRED);
  fjLn("runs low: nets of 10 and 10 never give a guess above 120.", 175, fjRED);
''' + pg[4][pg[4].index('  fjLn("Set changes the fish'):]
e(6, 'Settings, Home, sources', 'Settings, limits, sources')
pg[6] = pg[6][:pg[6].index('  fjLn("Written new for the')] + '''  fjLn("Real animals learn to avoid nets, and tags fall off; this", 175, fjRED);
  fjLn("game leaves that out.  Not validated for research or legal", 188, fjRED);
  fjLn("use.  Written new by Roger D. Metcalf with Claude, 2026.", 201, fjRED);
'''
S.t = S.t[:i] + hlp.join(pg, 'fj', 'fjPgEnd') + '\n' + S.t[j:]
r('  IF muI == 6 THEN fjHelp(); END;', '  IF muI == 6 THEN fjHelp(1); END;'); r('    IF mnAct == 5 THEN fjHelp(); END;', '    IF mnAct == 5 THEN fjHelp(IFTE(fjSt >= 3, 2, 1)); END;')
# ---- the opening page and the main loop
r('"beta ver04", G1', '"beta ver05", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('A rule guesses too.  Can you beat it?", G1, 14, 102, 1, fjGRN, 292);', 'What to do: tap the first soft key, or the pond, three times.", G1, 14, 102, 1, fjGRN, 292);\n  TEXTOUT_P("Then type your guess.  A rule guesses too.  Can you beat it?", G1, 14, 115, 1, fjGRN, 292);')
for a, b in ((122, 135), (135, 148), (148, 161)): r(', G1, 14, %d, 1, fjBLUE, 292);' % a, ', G1, 14, %d, 1, fjBLUE , 292);' % b)
S.t = S.t.replace('fjBLUE , 292', 'fjBLUE, 292'); r('victims of a war for an international court.", G1, 14, 161, 1, fjBLUE, 292);', 'victims of a war for an international court.", G1, 14, 161, 1, fjBLUE, 292);\n  TEXTOUT_P("A teaching aid: not validated for research or legal use.", G1, 14, 181, 1, fjRED, 292);')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  fjWelcome();\n  mnGo := 1;\n', '  fjWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    fjVals();\n    fjDraw();\n    fjNote := "";                      // a note lasts one frame\n', '    // beta ver05: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN fjVals(); fjDraw(); fjNote := ""; END;\n    mnNew := 0;\n')
r('    IF mnAct == 1 THEN\n      IF fjSt < 4', '    IF mnAct > 0 AND mnAct <> 2 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN\n      IF fjSt < 4')
S.save()
META = dict(changed=[
 ('Help says for which ponds the rule is close to the truth.', 'Pages 3 and 4 said it of nets of 40 and 40, and Many takes ponds of up to 2,000 fish: there the average with those nets is about 1,150. They now say "up to 500 fish".'),
 ('The page of many ponds names its two lines also when the nets are small:', '"These nets are small, so the average (magenta) is below red."'),
 ('With a seed, every pond has its own random numbers.', 'A look at Many changed the next ponds, so that two students with one seed no longer had the same ones, and Again on Many showed the same picture. Pond 1 of a seed is the same as in beta ver04; the later ponds are others.'),
 ('Seed 0 after a seed starts from the clock.', 'The numbers went on from the last seed, the same on every calculator that had used it.'),
 ('Help page 1 gives the nets and the largest pond that are set.', 'It always said 40, 40 and 500.'),
 ('The form of the guess says its limit,', '"Up to 99,999", and the three forms come back with what was typed after a refusal.'),
 ('Help opens at the page about the screen in sight,', 'page 4 from Many and page 2 at the guess; the left key goes back. A key or a tap without a job draws nothing.'),
 ('The opening page says what to do first.', 'Help page 6 names what the game leaves out.')],
 fixed=[('Help said of every pond what holds up to 500 fish', 'The sentence was written for the ponds of the game, and Many takes larger ones'),
  ('Many changed the next ponds of a seeded game', 'One stream of random numbers served both')],
 steps=['The opening page: every line is whole.', 'Settings, 500 fish, 40, 40, seed 5; note the first pond\'s tags; Next; note the second one\'s. Then the same seed again with Many between the two ponds: the same tags.', 'Many, Set: 2,000 fish: the last line "These nets are small, so the average (magenta) is below red." is whole.', 'Help on Many: page 4. Help 3, 4 and 6: every line is whole.', 'Guess: the form\'s help line "How many fish?  Up to 99,999" is whole; type 5: refused, and the form comes back.'],
 choices=[('No birth, death or fear of nets in the pond', 'help pages 3 and 6 say so'), ('A guess earns 100 less its error in percent', 'help page 1 and the record say so')],
 limits='The history (Petersen, Lincoln, Ball) was not opened again.',
 book=['Where the text gives the second or a later pond of a seed, the numbers are others now; the first is the same.', 'A picture of the opening page or of help needs a new capture.'],
 same='The rule, the points, the exact probabilities and the chart are the same as before.')
