"""fix_CorrLab.py: builds CorrLab beta ver04 from beta ver03 (round 118)"""
from pk import *
import hlp
S = Prg('CorrLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 118: THE FOUR-POINT STANDARD.  The answer page now says in words what the r means
//   (uphill or downhill, and how closely the points keep to a line) and whether the guess had the direction right;
//   a miss of 0.50 or more earns 0 points either way, and nothing said so.  The words for the closeness are this program's own
//   (help page 2): very close from 0.90, fairly close from 0.70, loosely from 0.40, only a weak trend from 0.20.
//   "Least squares" was explained nowhere: help page 2 does it now.  r squared is the proportion of the spread
//   measured in squares, and help and the answer page say so.
//   With a seed, each plot has its own random numbers, so a look at Many no longer changes the next plots, and Again
//   draws new ones.  Seed 0 after a seed starts the random numbers from the clock.  Points times plots on Many can be
//   at most 6,000 (about 25 s; 200 plots of 100 points took about 81 s).  Help opens at the page about the screen in
//   sight, forms come back after a refusal, and a key or a tap without a job draws nothing.
''')
# ---- the seed
r('LOCAL gqTX, gqTY, gqNote;\n', '''LOCAL gqTX, gqTY, gqNote;
// ---- beta ver04: the plots made and the times Many ran (for the seed) ----
LOCAL gqPlC, gqKn2;
''')
r('// A new plot: a population correlation picked at random', '''// beta ver04: the random numbers of one plot, or of one page of many
// plots.  With a seed, plot 1 starts from the seed itself, and every
// later plot and every page of many plots from a number of its own,
// 10,000 apart, so that no page changes the next plot.
gqSeedIt(siK)
BEGIN
  IF gqSeed == 0 THEN RETURN 0; END;
  IFERR RANDSEED(gqSeed + 10000 * siK); THEN gqSdOK := 0; END;
  RETURN 1;
END;

// beta ver04: an r of rwH hundredths in words.
gqWords(rwH)
BEGIN
  LOCAL rwA, rwS;
  rwA := ABS(rwH);
  IF rwA < 20 THEN RETURN "The points follow hardly any line."; END;
  rwS := IFTE(rwH > 0, "Uphill, ", "Downhill, ");
  IF rwA < 40 THEN RETURN rwS + "but only a weak trend."; END;
  IF rwA < 70 THEN RETURN rwS + "loosely along a line."; END;
  IF rwA < 90 THEN RETURN rwS + "fairly close to a line."; END;
  RETURN rwS + "very close to a line.";
END;

// beta ver04: what your guess says of the direction, next to those
// words.  An r below 0.10 has no direction worth a word.
gqWay()
BEGIN
  IF ABS(gqRh) < 10 OR gqLo == 0 THEN RETURN ""; END;
  IF gqGs == 0 THEN RETURN "  You guessed no direction."; END;
  IF SIGN(gqGs) <> SIGN(gqRh) THEN RETURN IFTE(gqGs > 0, "  You guessed uphill.", "  You guessed downhill."); END;
  IF gqPts(gqGs) == 0 THEN RETURN "  You had the direction right."; END;
  RETURN "";
END;

// A new plot: a population correlation picked at random''')
r('  LOCAL nwR, nwI, nwM;\n', '  LOCAL nwR, nwI, nwM;\n  gqSeedIt(gqPlC MOD 500);\n  gqPlC := gqPlC + 1;\n')
r('// A new game: the record emptied, and a new plot.  A seed sets the\n// random numbers here, so that the same seed gives the same plots.\n', '// A new game: the record emptied, and a new plot.\n')
r('  gqSdOK := 1;\n  IF gqSeed > 0 THEN\n    IFERR RANDSEED(gqSeed); THEN gqSdOK := 0; END;\n  END;\n  gqNew();', '  gqSdOK := 1; gqPlC := 0; gqKn2 := 0;\n  gqNew();')
r('  IF gqSeed > 0 THEN\n    IFERR RANDSEED(gqSeed); THEN gqSdOK := 0; END;\n  END;\n  FOR mrI', '  gqSeedIt(500 + gqKn2 MOD 400);\n  gqKn2 := gqKn2 + 1;\n  FOR mrI')
# ---- the answer page
S.cut('    TEXTOUT_P("The magenta line is the line of best fit (least', '  END;\n  IF DIM(gqNote)', '''    TEXTOUT_P(gqWords(gqRh) + gqWay(), G1, 6, 164, 1, gqBLUE, 308);
    TEXTOUT_P("The line of best fit is magenta.  r squared = " + gqF(dwQ, 2) + ":", G1, 6, 177, 1, gqMAG, 308);
    TEXTOUT_P("it accounts for " + gqF(100 * dwQ, 0) + "% of the spread in y (in squares: Help).", G1, 6, 190, 1, gqMAG, 308);
''')
# ---- many plots
r('"In each plot, from 5 to 100", "From 20 to 200; 100 is usual"', '"In each plot, from 5 to 100", "20 to 200; times points, to 6,000"')
r('  gqKR := ROUND(msR, 2); gqKN := msN;', '''  IF msN * msP > 6000 THEN
    gqMsg("Points times plots can be at most 6,000, or it takes too long, so nothing was changed.  With 100 points, up to 60 plots.");
    RETURN 0;
  END;
  gqKR := ROUND(msR, 2); gqKN := msN;''')
hlp.loop(S, 'gqManySet', 'msOK', '  gqKR := ROUND(msR, 2);', 'gqMsg')
r('  LOCAL mnY;\n  gqManyRun();\n  mnGo := 1;\n', '  LOCAL mnY, mnNew;\n  gqManyRun();\n  mnGo := 1; mnNew := 1;\n')
r('    gqManyDraw();\n    gqNote := "";\n', '    // beta ver04: a key or a tap without a job draws nothing\n    IF mnNew == 1 THEN gqManyDraw(); gqNote := ""; END;\n    mnNew := 0;\n')
r('    IF mnAct == 1 THEN gqManyRun(); END;\n', '    IF mnAct == 1 OR mnAct == 2 OR mnAct == 5 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN gqManyRun(); END;\n')
r('    IF mnAct == 5 THEN gqHelp(); END;\n    IF mnAct == 6 THEN mnGo := 0; END;', '    IF mnAct == 5 THEN gqHelp(4); END;\n    IF mnAct == 6 THEN mnGo := 0; END;')
# ---- the settings
hlp.loop(S, 'gqSet', 'seOK', '  gqLo := -100;', 'gqMsg')
r('  gqPN := seN; gqSeed := seS;\n', '''  // beta ver04: without this the numbers would go on from the last
  // seed, the same on every calculator that used it
  IF seS == 0 AND gqSeed > 0 THEN
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN seI := seI; END;
  END;
  gqPN := seN; gqSeed := seS;
''')
# ---- help
i = S.t.index('// Six help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// MANY PLOTS AT ONCE'); pg = hlp.split(S.t[i:j], 'gqPgEnd'); assert len(pg) == 6
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(1, '"off, and never fewer than 0 points."', '"off, and never fewer than 0: a miss of 0.50 or more earns 0."')
pg[2] = pg[2][:pg[2].index('  gqLn("In between, the sign')] + '''  gqLn("In between, the sign says uphill or downhill, and the size", 92, gqBLK);
  gqLn("says how close to a line.  This program calls 0.90 and up", 105, gqBLK);
  gqLn("very close, 0.70 fairly close, 0.40 loose, and 0.20 weak.", 118, gqBLK);
  gqLn("The line of best fit is the one whose up-and-down misses,", 136, gqMAG);
  gqLn("squared and added up, come to the least (least squares).", 149, gqMAG);
  gqLn("r times r is r squared: the proportion of the spread in y that", 162, gqMAG);
  gqLn("the line accounts for, measured in squares.  With r = 0.8 it", 175, gqMAG);
  gqLn("is 0.64: 64% is accounted for, and 36% is left.", 188, gqMAG);
  gqLn("The full name of r: the Pearson correlation coefficient.", 206, gqGRAY);
'''
e(4, '"Tap Set and try 10 points, then 100.  Small plots give r\'s"', '"Tap Set and try 10 points, then 60.  Small plots give r\'s"')
S.t = S.t[:i] + hlp.join(pg, 'gq', 'gqPgEnd') + '\n' + S.t[j:]
r('  IF muI == 6 THEN gqHelp(); END;', '  IF muI == 6 THEN gqHelp(1); END;'); r('    IF mnAct == 5 THEN gqHelp(); END;', '    IF mnAct == 5 THEN gqHelp(IFTE(gqSt == 2, 2, 1)); END;')
# ---- the opening page and the main loop
r('"beta ver03", G1', '"beta ver04", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('with the measurements of men\'s bodies.", G1, 14, 148, 1, gqBLUE, 292);', 'with the measurements of men\'s bodies.", G1, 14, 148, 1, gqBLUE, 292);\n  TEXTOUT_P("A teaching aid: not validated for forensic or legal use.", G1, 14, 172, 1, gqRED, 292);')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  gqWelcome();\n  mnGo := 1;\n', '  gqWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    gqVals();\n    gqDraw();\n    gqNote := "";                      // a note lasts one frame\n', '    // beta ver04: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN gqVals(); gqDraw(); gqNote := ""; END;\n    mnNew := 0;\n')
r('          gqSlide(mnX);\n', '          gqSlide(mnX);\n          mnNew := 1;\n')
r('      IF gqSt == 1 THEN\n        IF mnK == 50', '      IF gqSt == 1 THEN\n        IF mnK == 50 OR mnK == 45 OR mnK == 8 OR mnK == 7 THEN mnNew := 1; END;\n        IF mnK == 50')
r('    IF mnAct == 1 THEN\n      IF gqSt == 1 THEN gqOK()', '    IF mnAct > 0 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN\n      IF gqSt == 1 THEN gqOK()')
S.save()
META = dict(changed=[
 ('The answer page says in words what the r means,', 'for example "Downhill, fairly close to a line.", and "You guessed uphill." or "You had the direction right." A miss of 0.50 or more earns 0 points either way, and nothing said so.'),
 ('"Least squares" is explained,', 'on help page 2; the answer page no longer names it.'),
 ('r squared is the proportion of the spread measured in squares.', 'The answer page and help page 2 said "the spread" alone.'),
 ('With a seed, every plot has its own random numbers.', 'A look at Many changed the next plots, so that two students with one seed no longer had the same ones, and Again showed the same picture. Plot 1 of a seed is the same as in beta ver03; the later plots are others.'),
 ('Seed 0 after a seed starts from the clock.', 'The numbers went on from the last seed, the same on every calculator that had used it.'),
 ('Points times plots on Many can be at most 6,000,', 'about 25 s on a G1. 200 plots of 100 points took about 81 s. Help page 4 now proposes 10 points, then 60.'),
 ('Help opens at the page about the screen in sight,', 'page 4 from Many and page 2 at the answer; the left key goes back. Forms come back with what was typed after a refusal, and a key or a tap without a job draws nothing.'),
 ('The opening page says that the program is not validated for forensic or legal use.', 'Only help page 6 did.')],
 fixed=[('A guess on the wrong side of 0 and a far guess on the right side looked the same', 'The points stop at 0, and no line named the direction'),
  ('Many changed the next plots of a seeded game', 'One stream of random numbers served both')],
 steps=['The opening page: every line is whole.', 'Settings, from −1 to 1, 30 points, seed 5; tap OK at once with the guess 0.00: the blue line under the plot is whole, and so are the two magenta ones.', 'Next, Many, Back, Next: note r of the plots; the same seed without Many gives the same ones.', 'Many, Set: 100 points and 100 plots: refused, and the form comes back with them; its help lines are whole; then 60 plots, and time it.', 'Help 1, 2 and 4: every line is whole. Help on Many opens at page 4.'],
 choices=[('The words for how close the points keep to a line', 'help page 2 gives their limits and says that they are this program\'s'), ('100 points less 2 for each 0.01, never below 0', 'help page 1 says so')],
 limits='The history (Galton, Wagih), Cleveland and others and Fisher were not opened again.',
 book=['Where the text gives the second or a later plot of a seed, the numbers are others now; the first is the same.', 'Where the text says to try Many with 100 points, the plots can be at most 60.', 'A picture of the answer page, the opening page or help needs a new capture.'],
 same='r, the line, the points, Fisher\'s limits and the charts are the same as before.')
