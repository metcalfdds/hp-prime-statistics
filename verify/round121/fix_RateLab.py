"""fix_RateLab.py: builds RateLab beta ver03 from beta ver02 (round 121)"""
from pk import *
import hlp
S = Prg('RateLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 121: THE FOUR-POINT STANDARD.  When two cities had the same count or the same rate, the page
//   named the first of them alone; it now adds "(a tie)".  "1 burglary for every 2 people" stood for anything from 1.5 to
//   2.4, and 1.4 was called "about as many burglaries as people"; below 10 the number now has one decimal.  Help page 3
//   says that each step to the right is ten times as many people, and that a small town has fewer than 30,000.
//   Help opens at the page about the screen in sight, and the left key goes back.  Seed 0 after a seed starts the random
//   numbers from the clock, the form comes back after a refusal, and a key or a tap without a job draws nothing.
''')
# ---- ties
r('''// The five cities as at the start.
qjReset()''', '''// " (a tie)" when another city has the same value as city tiI (tiW as
// in qjMax), and otherwise "".
qjTie(tiW, tiI)
BEGIN
  LOCAL tiJ, tiN;
  tiN := 0;
  FOR tiJ FROM 1 TO 5 DO
    IF tiW == 1 THEN
      IF qjCnt(qjC(tiJ)) == qjCnt(qjC(tiI)) THEN tiN := tiN + 1; END;
    ELSE
      IF qjRate(tiJ) == qjRate(tiI) THEN tiN := tiN + 1; END;
    END;
  END;
  IF tiN > 1 THEN RETURN " (a tie)"; END;
  RETURN "";
END;

// The five cities as at the start.
qjReset()''')
r('qjNm(dwB) + ", " + qjF(dwMC, 0) + "."', 'qjNm(dwB) + ", " + qjF(dwMC, 0) + qjTie(1, dwB) + "."'); r('" for each 100,000 people.", G1, 6, 177', '" for each 100,000 people" + qjTie(2, dwH) + ".", G1, 6, 177')
r('  IF dwP >= 1.5 THEN\n', '  // beta ver03: one decimal below 10\n  IF dwP >= 1.05 THEN\n'); r('" + qjF(dwP, 0) + " people in a year."', '" + qjF(dwP, IFTE(dwP < 9.95, 1, 0)) + " people in a year."')
r('qjNm(qjMax(1)) + ", highest rate in " + qjNm(qjMax(2)) + "; see', 'qjNm(qjMax(1)) + qjTie(1, qjMax(1)) + ", highest rate in " + qjNm(qjMax(2)) + qjTie(2, qjMax(2)) + "; see')
# ---- the seed
r('''    IFERR RANDSEED(qjSeed); THEN qjSdOK := 0; END;
''', '''    IFERR RANDSEED(qjSeed); THEN qjSdOK := 0; END;
  ELSE
    // beta ver03: without this the numbers would go on from the last
    // seed, the same on every calculator that used it
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN qjSdOK := 1; END;
''')
hlp.loop(S, 'qjSet', 'seOK', '  qjSeed := seS;', 'qjMsg')
# ---- help
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE SETTINGS, THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'qjPgEnd'); assert len(pg) == 4
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
pg[3] = pg[3].split('  qjLn("Between the orange')[0] + '''  qjLn("Each step to the right is ten times as many people.  Here a", 98, qjBLUE);
  qjLn("town with fewer than 30,000 people is called small.", 111, qjBLUE);
  qjLn("Between the orange curves is where random variation alone", 127, qjORNG);
  qjLn("leaves most towns: far apart on the left, close on the right.", 140, qjORNG);
  qjLn("So the towns with the highest and the lowest rate are nearly", 156, qjMAG);
  qjLn("always small.  Tap New and watch.  Wainer (2007) showed the", 169, qjMAG);
  qjLn("same for kidney cancer: the counties with the lowest rates", 182, qjMAG);
  qjLn("and with the highest were both mostly ones with few people.", 195, qjMAG);
'''
e(4, 'towns every time.  A small town has fewer than 30,000 people."', 'towns every time.  A rate above 1,200 is drawn at the top edge."')
S.t = S.t[:i] + hlp.join(pg, 'qj', 'qjPgEnd') + '\n' + S.t[j:]
r('  IF muI == 5 THEN qjHelp(); END;', '  IF muI == 5 THEN qjHelp(IFTE(qjPg == 2, 3, 1)); END;'); r('    IF mnAct == 5 THEN qjHelp(); END;', '    IF mnAct == 5 THEN qjHelp(IFTE(qjPg == 2, 3, 1)); END;')
# ---- the opening page and the main loop
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin", G1, 14, 205', '"Any key or tap = start", G1, 14, 210')
r('"Tap a city and drag its number of people, and watch the"', '"What to do: tap a city, drag its number of people, and"'); r('"count and the rate part ways.", G1', '"watch the count and the rate part ways.", G1')
r('"rates of small towns.", G1, 14, 174, 1, qjMAG, 292);', '"rates of small towns.", G1, 14, 174, 1, qjMAG, 292);\n  TEXTOUT_P("Made-up places; not validated for forensic or legal use.", G1, 14, 190, 1, qjRED, 292);')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  qjWelcome();\n  mnGo := 1;\n', '  qjWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    qjVals();\n    IF qjPg == 1 THEN qjDraw(); ELSE qjChDraw(); END;\n    qjNote := "";                      // a note lasts one frame\n', '    // beta ver03: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN\n      qjVals();\n      IF qjPg == 1 THEN qjDraw(); ELSE qjChDraw(); END;\n      qjNote := "";\n    END;\n    mnNew := 0;\n')
for k in '12': r('qjSlide(%s, mnX);\n' % k, 'qjSlide(%s, mnX); mnNew := 1;\n' % k)
r('          qjSel := MAX(1, MIN(5, IP((mnY - 46) / 16) + 1));\n', '          qjSel := MAX(1, MIN(5, IP((mnY - 46) / 16) + 1)); mnNew := 1;\n')
r('IF qjPg == 2 THEN qjPg := 1; ELSE mnGo', 'IF qjPg == 2 THEN qjPg := 1; mnNew := 1; ELSE mnGo')
r('    IF mnAct == 1 AND qjPg == 1 THEN', '    IF mnAct > 0 AND mnAct <> 2 AND mnAct <> 4 THEN mnNew := 1; END;\n    IF mnAct == 1 AND qjPg == 1 THEN')
S.save()
META = dict(changed=[
 ('Two cities with the same count or the same rate are called a tie:', '"Most burglaries: Alder, 4,000 (a tie)." The page, and the sentence at the end, named the first of them alone.'),
 ('"1 burglary for every N people" has one decimal when N is below 10.', '"Every 2 people" stood for anything from 1.5 to 2.4, and 1.4 people for each burglary was called "about as many burglaries as people".'),
 ('Help page 3 explains the scale across:', 'each step to the right is ten times as many people. No page said so.'),
 ('Help page 3 says what a small town is:', 'one with fewer than 30,000 people. It stood on help page 4 alone, and page 4 now says that a rate above 1,200 is drawn at the top edge.'),
 ('Seed 0 after a seed starts from the clock.', 'The numbers went on from the last seed, the same on every calculator that had used it.'),
 ('Help opens at page 3 from the page of the 40 towns, and the left key goes back.', 'The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.'),
 ('The opening page says what to do first,', 'and that the program is not validated for forensic or legal use.')],
 fixed=[('The page named one city as the highest when two were equal', 'Only the first of two equal cities was named'),
  ('"1 burglary for every 2 people" stood for 1.5 to 2.4', 'The number was rounded to a whole one, however small')],
 steps=['The opening page: every line is whole, and the red line clear of the line above it.', 'Tap Birch and drag its burglaries to 4,000: "Most burglaries: Alder, 4,000 (a tie)."', 'Tap Maple and drag its people to 1,000 and its burglaries to 710: "Maple: 1 burglary for every 1.4 people in a year."', 'Towns, then Help: it opens at page 3, and every line is whole.', 'Settings, seed 7, twice: the same 40 towns.', 'Help 4: "towns every time.  A rate above 1,200 is drawn at the top edge." is whole.'],
 choices=[('A town is small below 30,000 people', 'help page 3 says so'), ('Bars are drawn against the longest on their side', 'help page 2 says so')],
 limits='Wainer (2007) was not read again. Dragging was tried as single taps in the simulation.',
 book=['Where the text says that help page 4 defines a small town, it is help page 3 now.', 'A picture of the opening page or of help pages 3 or 4 needs a new capture.'],
 same='The five cities, their rates, the 40 towns and every number in RT_VALS are the same as before, also with a seed.')
