"""fix_RRLab.py: builds RRLab beta ver03 from beta ver02 (round 119)"""
from pk import *
import hlp
S = Prg('RRLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 119: THE FOUR-POINT STANDARD.  With the real question at 100%, which help page 3 asks for, the page
//   still said "Nobody can tell why a person said yes.", right under "about 100% have the trait": a yes then gives the
//   person away, and the page says so now.  The line under the title follows the second slider; it spoke of a coin at
//   every setting.  When all 200 people say the same the page said "Give or take: 0.0", as if the survey were exact;
//   it says now that the margin cannot be worked out, and RR_VALS holds -1.  The true proportion stood twice on the
//   page; one of the two places says now by how much the estimate missed it.
//   With a seed, each set of people has its own random numbers, so a look at Many no longer changes the next people, and
//   Again draws new surveys.  Seed 0 after a seed starts the random numbers from the clock.  Help opens at the page about
//   the screen in sight, the form comes back after a refusal, and a key or a tap without a job draws nothing.
''')
# ---- the seed
r('LOCAL qyTX, qyTY, qyNote;\n', '''LOCAL qyTX, qyTY, qyNote;
// ---- beta ver03: the sets of people made and the times Many ran (for the
//      seed) ----
LOCAL qyMade, qyRuns;
''')
r('qyNewPeople()\nBEGIN\n  LOCAL npI;\n', 'qyNewPeople()\nBEGIN\n  LOCAL npI;\n  qySeedIt(qyMade MOD 500);\n  qyMade := qyMade + 1;\n')
i = S.t.index('qyNewPeople()\nBEGIN'); k = S.t.rindex('\n\n', 0, i) + 2
S.t = S.t[:k] + '''// beta ver03: the random numbers of one set of people, or of one page of
// 100 surveys.  With a seed, set 1 starts from the seed itself, and every
// later set and every page of surveys from a number of its own, 10,000
// apart, so that no page changes the next people.
qySeedIt(siK)
BEGIN
  IF qySeed == 0 THEN RETURN 0; END;
  IFERR RANDSEED(qySeed + 10000 * siK); THEN qySdOK := 0; END;
  RETURN 1;
END;

''' + S.t[k:]
r('  qyEs := MAKELIST(0, myI, 1, 100);\n', '  qySeedIt(500 + qyRuns MOD 400);\n  qyRuns := qyRuns + 1;\n  qyEs := MAKELIST(0, myI, 1, 100);\n')
r('// Sets the random numbers from the seed, then draws new people.  The\n', '// The random numbers start again, and new people are drawn.  The\n')
r('  qySdOK := 1;\n  IF qySeed > 0 THEN\n    IFERR RANDSEED(qySeed); THEN qySdOK := 0; END;\n  END;\n  qyNS := 0;\n', '  qySdOK := 1; qyMade := 0; qyRuns := 0;\n  qyNS := 0;\n')
r('  qySeed := seS;\n', '''  // beta ver03: without this the numbers would go on from the last
  // seed, the same on every calculator that used it
  IF seS == 0 AND qySeed > 0 THEN
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN seS := 0; END;
  END;
  qySeed := seS;
''')
hlp.loop(S, 'qySet', 'seOK', '  // beta ver03: without this', 'qyMsg')
# ---- the page
r('// New people, counted.\n', '''// beta ver03: the margin of error as text; there is none when all 200
// people said the same.
qyMarT(mtY, mtP)
BEGIN
  IF mtY == 0 OR mtY == 200 THEN RETURN "none, all agree"; END;
  RETURN qyF(qyMar(mtY, mtP), 1);
END;

// beta ver03: who gets the real question, for the second slider's setting.
qyWho()
BEGIN
  IF qyP == 50 THEN RETURN "Heads: answer the real question.  Tails: say yes."; END;
  IF qyP == 100 THEN RETURN "Everyone answers the real question; no coin is flipped."; END;
  RETURN qyF(qyP, 0) + " people in 100 get the real question; the others say yes.";
END;

// New people, counted.
''')
r('TEXTOUT_P("Heads: answer the real question.  Tails: say yes.", G1, 6, 19', 'TEXTOUT_P(qyWho(), G1, 6, 19')
r('"Give or take: " + qyF(qyMar(qyYes, qyP), 1), G1', '"Give or take: " + qyMarT(qyYes, qyP), G1')
r('"The true proportion: " + qyF(qyPi, 0) + "%", G1', '"Missed the truth by " + qyF(ABS(qyEst(qyYes, qyP) - qyPi), 1), G1')
r('"Blue: said yes.  Nobody can tell why a person said yes."', 'IFTE(qyP == 100, "Blue: said yes.  With no coin, a yes gives the person away.", "Blue: said yes.  Nobody can tell why a person said yes.")')
r('"Red: has the trait.  The researcher never sees this."', 'IFTE(qyP == 100, "Red: has the trait.  With no coin, each yes shows it.", "Red: has the trait.  The researcher never sees this.")')
r('ROUND(qyMar(qyYes, qyP), 1)};', 'IFTE(qyYes == 0 OR qyYes == 200, -1, ROUND(qyMar(qyYes, qyP), 1))};')
r('"%, give or take " + qyF(qyMar(qyYes, qyP), 1) + "; see RR_VALS"', '"%, give or take " + qyMarT(qyYes, qyP) + "; see RR_VALS"')
# ---- help
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE SETTINGS, THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'qyPgEnd'); assert len(pg) == 4
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(3, 'qyLn("question to 100%, then to 20%, and tap Many each time.", 188, qyBLUE);', 'qyLn("question to 100%, then to 20%, and tap Many each time.", 188, qyBLUE);\n  qyLn("The margin is rough when nearly everyone says the same.", 204, qyORNG);')
e(4, 'and its margin of error.', 'and its margin (" + qyMn + "1: none).')
S.t = S.t[:i] + hlp.join(pg, 'qy', 'qyPgEnd') + '\n' + S.t[j:]
r('  IF muI == 5 THEN qyHelp(); END;', '  IF muI == 5 THEN qyHelp(1); END;'); r('    IF mnAct == 5 THEN qyHelp(); END;', '    IF mnAct == 5 THEN qyHelp(IFTE(qyPg == 2, 3, IFTE(qyView == 1, 2, 1))); END;')
# ---- the opening page and the main loop
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('TEXTOUT_P("error.", G1, 14, 161, 1, qyMAG, 292);', 'TEXTOUT_P("error.", G1, 14, 161, 1, qyMAG, 292);\n  TEXTOUT_P("What to do: tap Truth, then drag the two sliders.", G1, 14, 176, 1, qyBLUE, 292);\n  TEXTOUT_P("Made-up answers; not validated for forensic or legal use.", G1, 14, 190, 1, qyRED, 292);')
r('"Any key or tap = start", G1, 14, 205', '"Any key or tap = start", G1, 14, 210')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  qyWelcome();\n  mnGo := 1;\n', '  qyWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    qyVals();\n    IF qyPg == 1 THEN qyDraw(); ELSE qyManyDraw(); END;\n    qyNote := "";                      // a note lasts one frame\n', '''    // beta ver03: drawn when something changed; a note lasts one frame
    IF mnNew == 1 THEN
      qyVals();
      IF qyPg == 1 THEN qyDraw(); ELSE qyManyDraw(); END;
      qyNote := "";
    END;
    mnNew := 0;
''')
for k in '12': r('qySlide(%s, mnX);\n' % k, 'qySlide(%s, mnX); mnNew := 1;\n' % k)
r('IF qyPg == 2 THEN qyPg := 1; ELSE mnGo := 0; END;\n', 'IF qyPg == 2 THEN qyPg := 1; mnNew := 1; ELSE mnGo := 0; END;\n')
r('    IF mnAct == 1 AND qyPg == 1 THEN qyNew();', '    IF mnAct > 0 AND mnAct <> 4 AND (mnAct <> 2 OR qyPg == 1) THEN mnNew := 1; END;\n    IF mnAct == 1 AND qyPg == 1 THEN qyNew();')
S.save()
META = dict(changed=[
 ('With the real question at 100% the page says that a yes gives the person away.', 'It said "Nobody can tell why a person said yes." right under "Of the people who say yes, about 100% have the trait."'),
 ('The line under the title follows the second slider:', '"70 people in 100 get the real question; the others say yes." It spoke of heads and tails at every setting, and a coin gives 50 in 100.'),
 ('"Give or take: none, all agree"', 'when all 200 people say yes, or none do. The page said 0.0, as if the survey were exact. RR_VALS holds −1 then.'),
 ('"Missed the truth by 3.0"', 'stands where the true proportion stood a second time.'),
 ('With a seed, every set of people has its own random numbers.', 'A look at Many changed the next people. Set 1 of a seed is the same as in beta ver02; later sets and the 100 surveys are others.'),
 ('Seed 0 after a seed starts from the clock.', 'The numbers went on from the last seed, the same on every calculator that had used it.'),
 ('Help opens at the page about the screen in sight,', 'and the left key goes back; page 3 says when the margin is rough. The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.'),
 ('The opening page says what to do first,', 'and that the program is not validated for forensic or legal use.')],
 fixed=[('"Nobody can tell why a person said yes" when everyone got the real question', 'The line was fixed text, and the slider goes to 100%'),
  ('"Give or take: 0.0" when all 200 people said the same', 'The formula gives 0 there, and 0 was printed')],
 steps=['The opening page: every line is whole, and the last one clear of the line above it.', 'Drag the second slider to 100%: "Everyone answers the real question; no coin is flipped." and "Blue: said yes.  With no coin, a yes gives the person away." are whole. Truth: "Red: has the trait.  With no coin, each yes shows it."', 'Drag the second slider to 70%: "70 people in 100 get the real question; the others say yes." is whole.', 'Drag the first slider to 100%: "Give or take: none, all agree" is whole at the right edge.', 'Settings, seed 5; New; note the number who said yes. Seed 5 again; Many, Survey, New: the same number.', 'Help on Many opens at page 3; its last line is clear of the bottom line.'],
 choices=[('The version with a coin whose tails mean yes, not Warner\'s own', 'help page 4 says so'), ('A margin of 1.96 standard errors', 'help page 3 says what it means and when it is rough')],
 limits='Warner\'s article was not read.',
 book=['Where the text quotes "Nobody can tell why a person said yes." for 100%, or a margin of 0.0, the page reads otherwise now.', 'Where the text gives the second or a later set of people of a seed, or its 100 surveys, the numbers are others now.', 'A picture of the survey page, of the opening page or of help pages 3 and 4 needs a new capture.'],
 same='The people, the estimate, the margin and the chart are worked out as before.')
