"""fix_NetworkLab.py: builds NetworkLab beta ver03 from beta ver02 (round 116)"""
from pk import *
import hlp
S = Prg('NetworkLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 116: THE FOUR-POINT STANDARD.  The line that goes back to Home names everyone who is level,
//   and says "nobody has a tie" when that is so; it named A as the one with the most ties in a network without a tie,
//   and as the go-between of a ring, where all are level.  A percent says "about" when it is rounded, and "less than
//   1%" where it rounded to 0%.  The numbers are worked out only when the network changed (they were worked out
//   again, about 1.7 s, at every key and tap), with a line that says so, and the opening page comes before them.
//   Help says how a pair without a path counts, names Brandes (2001), says what the program does not do, and opens
//   at the page about the screen in sight.  A key or a tap without a job draws nothing.
''')
r('// THE SOURCES (help pages 2 and 4)', '// THE SOURCES (help page 4)')
r('LOCAL zjTX, zjTY, zjNote;\n', 'LOCAL zjTX, zjTY, zjNote;\n// ---- beta ver03: 1 when the network changed, so that its numbers have\n//      to be worked out again ----\nLOCAL zjChg;\n')
S.cut('// A box in the middle of the screen while a long job runs.\nzjBusy(buS)', '// ------------------------------------------------------------\n// PAGES OF TEXT', '''// The last line of the page while the numbers are worked out: the
// network stays in sight.
zjBusy(buS)
BEGIN
  RECT_P(G0, 0, 164, 319, 217, zjWHT, zjWHT);
  TEXTOUT_P(buS, G0, 6, 177, 1, zjORNG, 310);
END;


''')
r('  zjT(12 * (stJ - 1) + stI) := stV;\n', '  zjT(12 * (stJ - 1) + stI) := stV;\n  zjChg := 1;\n')
r('  zjAc(zjSel) := 0;\n', '  zjAc(zjSel) := 0; zjChg := 1;\n'); r('  zjAc(adF) := 1; zjPX', '  zjAc(adF) := 1; zjChg := 1; zjPX'); r('    zjT := MAKELIST(0, muK, 1, 144);\n', '    zjT := MAKELIST(0, muK, 1, 144); zjChg := 1;\n')
# ---- the percent in words
r('// The names of everyone who is level', '''// beta ver03: the percent as text.  It is rounded to a whole percent,
// so it says "about" unless it is exact; one that rounds to 0 is "less
// than 1%", and one that rounds to 100 "over 99%".
zjPcS(ptI)
BEGIN
  LOCAL ptE;
  ptE := 200 * zjBt(ptI) / ((zjN - 1) * (zjN - 2));
  IF ABS(ptE - zjPct(ptI)) < 0.000001 THEN RETURN zjF(zjPct(ptI), 0) + "%"; END;
  IF zjPct(ptI) == 0 THEN RETURN "less than 1%"; END;
  IF zjPct(ptI) == 100 THEN RETURN "over 99%"; END;
  RETURN "about " + zjF(zjPct(ptI), 0) + "%";
END;

// The names of everyone who is level''')
r('between " + zjF(zjPct(zjTopB), 0) + "% of the pairs of others."', 'between " + zjPcS(zjTopB) + " of the pairs of others."'); r('each between " + zjF(zjPct(zjTopB), 0) + "% of pairs."', 'each for " + zjPcS(zjTopB) + " of pairs."')
r('go-between for " + zjF(zjPct(zjSel), 0) + "%.  Tap a second person."', 'go-between for " + zjPcS(zjSel) + ".  Tap a second person."')
r('the others still hang together."', 'the others are still in one piece."')
# ---- the start and the main loop
r('  zjReset();\n  zjStats();\n', '  zjReset();\n')
r('  LOCAL mnK, mnGo, mnAct, mnI, mnS;\n', '  LOCAL mnK, mnGo, mnAct, mnI, mnS, mnNew;\n'); r('  zjWelcome();\n  mnGo := 1;\n', '  zjWelcome();\n  RECT_P(G0, 0, 0, 319, 239, zjWHT, zjWHT);\n  mnGo := 1; mnNew := 1;\n')
r('    zjStats();\n    zjVals();\n    zjDraw();\n    zjNote := "";                      // a note lasts one frame\n', '''    // beta ver03: the numbers only when the network changed, and the
    // page only when something on it did; a note lasts one frame
    IF zjChg == 1 THEN
      zjBusy("Working out the numbers ...");
      zjStats();
      zjVals();
      zjChg := 0; mnNew := 1;
    END;
    IF mnNew == 1 THEN zjDraw(); zjNote := ""; END;
    mnNew := 0;
''')
r('        IF zjTY >= 34 AND zjTY <= 160 THEN\n', '        IF zjTY >= 34 AND zjTY <= 160 THEN\n          mnNew := 1;\n')
r('    IF mnAct == 1 THEN zjReset();', '    IF mnAct == 1 OR mnAct == 2 OR mnAct >= 5 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN zjReset();')
r('    IF mnAct == 5 THEN zjHelp(); END;', '    IF mnAct == 5 THEN zjHelp(IFTE(zjSel > 0, 3, 1)); END;'); r('  IF muI == 4 THEN zjHelp(); END;', '  IF muI == 4 THEN zjHelp(1); END;')
S.cut('  zjStats();\n  zjVals();\n  IF zjTopB > 0 THEN\n    mnS', '  RETURN mnS;', '''  // beta ver03: everyone who is level, and nobody where there is nobody
  mnS := "NetworkLab: " + zjF(zjN, 0) + " people, " + zjPl(zjNT, "tie");
  IF zjNT == 0 THEN
    mnS := mnS + "; nobody has a tie";
  ELSE
    mnS := mnS + "; most ties " + zjTops(1);
    IF zjTopB > 0 THEN mnS := mnS + ", go-between " + zjTops(2); ELSE mnS := mnS + ", no go-between"; END;
  END;
  mnS := mnS + "; see NK_VALS";
''')
# ---- help
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'zjPgEnd'); assert len(pg) == 4
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(2, 'of them runs through the person, the pair counts one half.", 113, zjMAG);\n', 'of them runs through the person, the pair counts one half.", 113, zjMAG);\n  zjLn("A pair with no path between the two counts 0.", 126, zjMAG);\n')
e(2, 'At the start G stands between 53% of the pairs of others,", 131', 'At the start G stands between about 53% of the pairs of", 144'); e(2, 'and A, with the most ties, between 11%.", 144', 'others, and A, with the most ties, between about 11%.", 157')
e(2, '(Freeman, 1977),", 162', '(Freeman, 1977),", 175'); e(2, 'high on it a broker.", 175', 'high on it a broker.", 188')
e(4, 'zjLn("Every person', 'zjLn("Brandes, U. (2001). A faster algorithm for betweenness", 146, zjGRAY);\n  zjLn("centrality. J. of Mathematical Sociology, 25(2), 163" + zjMn + "177.", 159, zjGRAY);\n  zjLn("Every person'); e(4, '35-41', '35" + zjMn + "41')
e(4, 'here is made up.", 149, zjORNG', 'here is made up.  The number says", 177, zjORNG);\n  zjLn("who stands between, not who leads or who did anything.", 190, zjORNG'); e(4, 'A teaching aid; not validated for forensic or legal use.", 162', 'Not validated for forensic, clinical or legal use.", 203'); e(4, 'Home, and sources', 'Home, sources, and limits')
S.t = S.t[:i] + hlp.join(pg, 'zj', 'zjPgEnd') + S.t[j:]
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('  TEXTOUT_P("Tap two people to add a tie or to remove one.  Tap empty", G1, 14, 128, 1, zjGRN, 292);\n  TEXTOUT_P("space to add a person.", G1, 14, 141, 1, zjGRN, 292);\n', '''  TEXTOUT_P("What to do: tap E and then I, and see what a new tie does.", G1, 14, 128, 1, zjGRN, 292);
  TEXTOUT_P("Tap two people to add or remove a tie, and empty space to", G1, 14, 141, 1, zjGRN, 292);
  TEXTOUT_P("add a person.", G1, 14, 154, 1, zjGRN, 292);
  TEXTOUT_P("A teaching aid: not validated for forensic use.", G1, 14, 174, 1, zjRED, 292);
''')
r('  LOCAL dwI, dwJ, dwX, dwY, dwF, dwC;', '  LOCAL dwI, dwJ, dwX, dwY, dwC;')
S.save()
META = dict(changed=[
 ('The line that goes back to Home names everyone who is level.', 'After Delete every tie it said "0 ties; most ties A", and for a ring "most ties A, go-between A", though in a ring nobody is more of a go-between than anybody else. It now says "nobody has a tie", or "A, B, C and others".'),
 ('A percent says "about" when it is rounded,', 'as in "between about 53% of the pairs of others" (53.33%), and "less than 1%" where it said 0% of a go-between.'),
 ('A tap that only picks a person answers at once.', 'The numbers were worked out again, about 1.7 s, at every key and tap, also at a dead key and on the way back from Help. Now they are worked out only when a tie or a person changed, and the line "Working out the numbers ..." says so while the network stays in sight.'),
 ('The opening page comes at once,', 'and says what to try first: tap E and then I.'),
 ('Help says that a pair with no path between the two counts 0,', 'names Brandes (2001), whose method the program uses, and says that the number does not show who leads or who did anything.'),
 ('Help opens at page 3, on tapping, when a person is picked,', 'and at page 1 otherwise; the left key goes back.'),
 ('"The others still hang together" is "are still in one piece".', 'A key or a tap without a job draws nothing.')],
 fixed=[('Home was told that A had the most ties in a network without a tie', 'The line used the first person on the list, not everyone who is level'),
  ('A go-between "between 0% of pairs"', 'A percent below one half was rounded to 0')],
 steps=['The opening page shows at once; then "Working out the numbers ..." and the network.', 'Tap A: the red edge comes at once. Tap B: the numbers are worked out, "The tie between A and B was removed."', 'Start; tap E, tap I: G falls to about 16%, and E is the go-between with about 38%.', 'Menu, Delete every tie, Quit: "NetworkLab: 11 people, 0 ties; nobody has a tie; see NK_VALS".', 'Help 2 and 4: every line is whole. With a person picked, Help opens page 3.'],
 choices=[('The percent is of all pairs of other people, also when a pair has no path', 'help page 2 says so'), ('A tie has no direction and all ties count the same', 'the page shows one line for a tie')],
 limits='Freeman, Brandes and the textbook were not opened. The times were worked out from the number of steps, not measured.',
 book=['Where the text quotes "53%" or "11%" from the page, it now reads "about 53%" and "about 11%".', 'A picture of the page or of help needs a new capture.'],
 same='No tie, percent or count of pieces is worked out in another way.')
