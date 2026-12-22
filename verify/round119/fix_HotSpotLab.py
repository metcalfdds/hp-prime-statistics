"""fix_HotSpotLab.py: builds HotSpotLab beta ver03 from beta ver02 (round 119)"""
from pk import *
import hlp
S = Prg('HotSpotLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 119: THE FOUR-POINT STANDARD.  The page of 200 maps ended with the same line for every map,
//   "Fewer than 10 of 200 (5%) is a sign of real hot spots."; it now says what that rule gives for the map in sight,
//   and calls a map without hot spots that passes it a false alarm (about 6 such maps in 100, by simulation, on one of
//   the two numbers; help page 3).  Help said that one square has 5, 6 or more dots, and in 10.6% of all random maps the
//   busiest has 4 or fewer (exact).  With 1 or 2 dots in hot spots the map said that three hot spots hold them.
//   With a seed, each map has its own random numbers, so a look at Many no longer changes the next map, and Again
//   draws new maps.  Seed 0 after a seed starts the random numbers from the clock.  Help opens at the page about the
//   screen in sight, the form comes back after a refusal, and a key or a tap without a job draws nothing.
''')
# ---- the seed
r('LOCAL jzTX, jzTY, jzNote;\n', '''LOCAL jzTX, jzTY, jzNote;
// ---- beta ver03: the maps made and the times Many ran (for the seed) ----
LOCAL jzMade, jzRuns;
''')
r('// Seventy-two new dots, each with its two places, and three new hot\n', '''// beta ver03: the random numbers of one map, or of one set of 200 maps.
// With a seed, map 1 starts from the seed itself, and every later map
// and every set from a number of its own, 10,000 apart, so that no page
// changes the next map.
jzSeedIt(siK)
BEGIN
  IF jzSeed == 0 THEN RETURN 0; END;
  IFERR RANDSEED(jzSeed + 10000 * siK); THEN jzSdOK := 0; END;
  RETURN 1;
END;

// Seventy-two new dots, each with its two places, and three new hot
''')
r('jzNew()\nBEGIN\n', 'jzNew()\nBEGIN\n  jzSeedIt(jzMade MOD 500);\n  jzMade := jzMade + 1;\n')
r('  jzMx := MAKELIST(0, myI, 1, 200); jzSq', '  jzSeedIt(500 + jzRuns MOD 400);\n  jzRuns := jzRuns + 1;\n  jzMx := MAKELIST(0, myI, 1, 200); jzSq')
r('// Sets the random numbers from the seed, then draws new dots.  The 200\n', '// The random numbers start again, and new dots are drawn.  The 200\n')
r('  jzSdOK := 1;\n  IF jzSeed > 0 THEN\n    IFERR RANDSEED(jzSeed); THEN jzSdOK := 0; END;\n  END;\n  jzNS := 0;\n', '  jzSdOK := 1; jzMade := 0; jzRuns := 0;\n  jzNS := 0;\n')
r('  jzSeed := seS;\n', '''  // beta ver03: without this the numbers would go on from the last
  // seed, the same on every calculator that used it
  IF seS == 0 AND jzSeed > 0 THEN
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN seS := 0; END;
  END;
  jzSeed := seS;
''')
hlp.loop(S, 'jzSet', 'seOK', '  // beta ver03: without this', 'jzMsg')
# ---- the map
r('    TEXTOUT_P("Three hot spots hold " + jzF(jzNH, 0) + " of the 72 dots.", G1, 6, 184, 1, jzMAG, 308);\n', '''    // beta ver03: 1 or 2 dots cannot be in three hot spots
    dwX := "Three hot spots hold " + jzF(jzNH, 0) + " of the 72 dots.";
    IF jzNH == 1 THEN dwX := "One dot of the 72 is in a hot spot."; END;
    IF jzNH == 2 THEN dwX := "Two dots of the 72 are in hot spots."; END;
    TEXTOUT_P(dwX, G1, 6, 184, 1, jzMAG, 308);
''')
# ---- the 200 maps
r('// Draws 200 maps: 72 dots each', '''// beta ver03: what the 5% rule says of the map in sight: rrA and rrB are
// how many of the 200 maps were as high on each of the two numbers.
jzRule(rrA, rrB)
BEGIN
  LOCAL rrN;
  rrN := IFTE(rrA < 10, 1, 0) + IFTE(rrB < 10, 1, 0);
  IF jzNH == 0 THEN
    IF rrN == 0 THEN RETURN "Not rare: random scatter could well give this map."; END;
    RETURN "Rare (under 10 of 200), yet no hot spot is here: a false alarm.";
  END;
  IF rrN == 2 THEN RETURN "Both are rare (under 10 of 200): a sign of real hot spots."; END;
  IF rrN == 1 THEN RETURN "One of the two is rare (under 10 of 200): a weak sign."; END;
  RETURN "Not rare: these numbers do not show the hot spots.";
END;

// Draws 200 maps: 72 dots each''')
r('  LOCAL mdB, mdG, mdC;\n', '  LOCAL mdB, mdG, mdC, mdO;\n'); r('  mdN := jzAsHigh(2, jzSS);\n', '  mdO := mdN;\n  mdN := jzAsHigh(2, jzSS);\n')
r('TEXTOUT_P("Fewer than 10 of 200 (5%) is a sign of real hot spots."', 'TEXTOUT_P(jzRule(mdO, mdN)')
# ---- help
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE SETTINGS, THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'jzPgEnd'); assert len(pg) == 4
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(1, 'Some are empty, and one has 5, 6 or more dots.', 'Some are empty, and one often has 5, 6 or more.')
pg[3] = pg[3][:pg[3].index('  jzLn("Many researchers draw')] + '''  jzLn("Many researchers draw the line at 5%: under 10 of 200 maps.", 113, jzGRN);
  jzLn("About 6 random maps in 100 pass that line on one of the two", 126, jzRED);
  jzLn("numbers: a false alarm.  And a weak hot spot can miss it.", 139, jzRED);
  jzLn("Variance / mean uses all 36 squares, not only the busiest.", 157, jzMAG);
  jzLn("A caution: another grid would count other squares, and", 175, jzORNG);
  jzLn("the answer can change with the grid.  Crime analysts use", 188, jzORNG);
  jzLn("finer methods.  This page shows the idea behind them.", 201, jzORNG);
'''
S.t = S.t[:i] + hlp.join(pg, 'jz', 'jzPgEnd') + '\n' + S.t[j:]
r('  IF muI == 5 THEN jzHelp(); END;', '  IF muI == 5 THEN jzHelp(1); END;'); r('    IF mnAct == 5 THEN jzHelp(); END;', '    IF mnAct == 5 THEN jzHelp(IFTE(jzPg == 2, 3, IFTE(jzNH > 0, 2, 1))); END;')
# ---- the opening page and the main loop
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('when dots fall at random.", G1, 14, 148, 1, jzMAG, 292);', 'when dots fall at random.", G1, 14, 148, 1, jzMAG, 292);\n  TEXTOUT_P("What to do: tap Many, then Map, then drag the slider.", G1, 14, 166, 1, jzBLUE, 292);\n  TEXTOUT_P("Made-up dots; not validated for forensic or legal use.", G1, 14, 183, 1, jzRED, 292);')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  jzWelcome();\n  mnGo := 1;\n', '  jzWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    jzVals();\n    IF jzPg == 1 THEN jzDraw(); ELSE jzManyDraw(); END;\n    jzNote := "";                      // a note lasts one frame\n', '''    // beta ver03: drawn when something changed; a note lasts one frame
    IF mnNew == 1 THEN
      jzVals();
      IF jzPg == 1 THEN jzDraw(); ELSE jzManyDraw(); END;
      jzNote := "";
    END;
    mnNew := 0;
''')
r('          jzSlide(mnX);\n', '          jzSlide(mnX); mnNew := 1;\n'); r('IF jzPg == 2 THEN jzPg := 1; ELSE mnGo := 0; END;\n', 'IF jzPg == 2 THEN jzPg := 1; mnNew := 1; ELSE mnGo := 0; END;\n')
r('    IF mnAct == 1 AND jzPg == 1 THEN jzNew();', '    IF mnAct > 0 AND mnAct <> 2 AND mnAct <> 4 THEN mnNew := 1; END;\n    IF mnAct == 1 AND jzPg == 1 THEN jzNew();')
S.save()
META = dict(changed=[
 ('The page of 200 maps gives a verdict on the student\'s own map.', 'It ended with the rule "Fewer than 10 of 200 (5%) is a sign of real hot spots." for every map. Now, for example, "Not rare: random scatter could well give this map." or "Both are rare (under 10 of 200): a sign of real hot spots."'),
 ('A false alarm is named.', 'About 6 random maps in 100 pass the rule on one of the two numbers (simulation). With the slider at 0 the page says "Rare (under 10 of 200), yet no hot spot is here: a false alarm.", and help page 3 tells how often.'),
 ('Help page 1 says that one square often has 5, 6 or more dots.', 'It said that one has; in 10.6% of random maps the busiest square has 4 or fewer.'),
 ('"One dot of the 72 is in a hot spot."', 'With 1 or 2 dots the map said "Three hot spots hold 1 of the 72 dots."'),
 ('With a seed, every map has its own random numbers.', 'A look at Many changed the next map, so that two students with one seed no longer had the same ones. Map 1 of a seed is the same as in beta ver02; the later maps and the 200 maps are others.'),
 ('Seed 0 after a seed starts from the clock.', 'The numbers went on from the last seed, the same on every calculator that had used it.'),
 ('Help opens at the page about the screen in sight,', 'and the left key goes back. The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.'),
 ('The opening page says what to do first,', 'and that the program is not validated for forensic or legal use.')],
 fixed=[('The rule for a real hot spot stood under every map, whatever its numbers', 'The line was fixed text'),
  ('"Three hot spots hold 1 of the 72 dots."', 'The sentence was written for 3 dots or more')],
 steps=['The opening page: every line is whole.', 'Many: note the last line; Map; drag the slider to 30; Many: "Both are rare (under 10 of 200): a sign of real hot spots." is whole (or the line for one of the two).', 'Drag the slider to 1, then to 2: "One dot of the 72 is in a hot spot.", "Two dots of the 72 are in hot spots."', 'Settings, seed 5; New; note the busiest square. Seed 5 again; Many, Map, New: the same busiest square.', 'Help on Many opens at page 3; every line of page 3 is whole and clear of the bottom line.'],
 choices=[('The line is drawn at 5%, under 10 of 200 maps', 'help page 3 says so'), ('One grid of 36 squares', 'help page 3 warns that another grid can change the answer')],
 limits='The 6 in 100 is from a simulation of 4,000 maps, not an exact number. The textbook was not opened.',
 book=['Where the text quotes "Fewer than 10 of 200 (5%) is a sign of real hot spots.", the page now gives a verdict.', 'Where the text gives the second or a later map of a seed, or its 200 maps, the numbers are others now.', 'A picture of the page of 200 maps, of the opening page or of help pages 1 and 3 needs a new capture.'],
 same='The dots, the counts, variance / mean and the chart are worked out as before.')
