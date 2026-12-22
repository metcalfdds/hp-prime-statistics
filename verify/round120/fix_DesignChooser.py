"""fix_DesignChooser.py: builds DesignChooser beta ver03 from beta ver02 (round 120)"""
from pk import *
import hlp
S = Prg('DesignChooser', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 120: THE FOUR-POINT STANDARD.  A new law in one city, with a similar city beside it that has no such
//   law, is a common quasi-experiment, and the answer "not mine to give" never led there.  Question 5 now asks what there
//   is from before and after the change, and has the answer "a similar group that it did not happen to".  The page of
//   the interrupted time series says that it is one kind of quasi-experiment, as Campbell and Stanley have it.
//   Places that enter a program at their worst "tend to" get better anyway: many do not.  On the first question the
//   keys Back and Start did nothing, and they are empty there now.  Help opens at page 2 (R, O and X) from a design's page,
//   the opening page says what to do, and a key or a tap without a job draws nothing.
''')
r('//     5  Is there a long record of counts, before and after?', '//     5  What is there from before the change and after it?')
r('//     5: a long record -> design 3;  no long record -> 6\n', '//     5: a long record -> design 3;  a similar group -> design 2;\n//        neither -> 6\n')
r('{"Is there a long record of counts, from", "before the change and after it?"}', '{"What do you have from before the", "change and from after it?"}')
S.cut('      RETURN {{"Yes.  Counts for many months or years, on both sides."', '    END;\n  END;\n  RETURN {{"Yes.  I can go back', '''      RETURN {{"A long record: counts for many months or years.", "Burglaries in every month before and after a new law.", 13, "a long record"},
              {"A few counts, and a similar group that it did not happen to.", "The city next door, which has no such law.", 12, "a similar group"},
              {"Neither of these.", "", 6, "neither"}};
''')
r('    vqDl("many times after it.", 2, vqBLK);\n', '    vqDl("many times after it.  It is one kind of quasi-experiment.", 2, vqBLK);\n')
r('"Caution: places that enter a program at their worst get"', '"Caution: places that enter a program at their worst tend"'); r('"better anyway.  RTMLab shows why."', '"to get better anyway.  RTMLab shows why."')
r('  BLIT_P(G0, 0, 0, G1);\n  DRAWMENU({"Back", "Start", "", "List", "Help", "Menu"});\nEND;\n\n\n// ------------------------------------------------------------\n// THE PAGE OF A DESIGN', '''  BLIT_P(G0, 0, 0, G1);
  // beta ver03: on the first page there is no way back
  IF SIZE(vqSt) == 1 THEN DRAWMENU({"", "", "", "List", "Help", "Menu"}); ELSE DRAWMENU({"Back", "Start", "", "List", "Help", "Menu"}); END;
END;


// ------------------------------------------------------------
// THE PAGE OF A DESIGN''')
# ---- help
i = S.t.index('// Three help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE MENU AND THE START'); pg = hlp.split(S.t[i:j], 'vqPgEnd'); assert len(pg) == 3
S.t = S.t[:i] + hlp.join(pg, 'vq', 'vqPgEnd') + '\n' + S.t[j:]
r('  IF muI == 3 THEN vqHelp(); END;', '  IF muI == 3 THEN vqHelp(1); END;'); r('    IF mnAct == 5 THEN vqHelp(); END;', '    IF mnAct == 5 THEN vqHelp(IFTE(mnCur >= 11 AND mnCur <= 15, 2, 1)); END;')
# ---- the opening page and the main loop
r('"beta ver02", G1', '"beta ver03", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('  TEXTOUT_P("point.", G1, 14, 148, 1, vqGRN, 292);', '  TEXTOUT_P("point.", G1, 14, 148, 1, vqGRN, 292);\n  TEXTOUT_P("What to do: think of one study, and tap the answers for it.", G1, 14, 166, 1, vqMAG, 292);\n  TEXTOUT_P("A teaching aid: a guide, and no rule for a real study.", G1, 14, 183, 1, vqRED, 292);')
r('  LOCAL mnB, mnS;\n', '  LOCAL mnB, mnS, mnNew;\n'); r('  vqWelcome();\n  mnGo := 1;\n', '  vqWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    IF mnCur <= 6 THEN vqDrawQ(mnCur); END;\n    IF mnCur >= 11 AND mnCur <= 19 THEN vqDrawD(mnCur - 10); END;\n    IF mnCur == 20 THEN vqDrawL(); END;\n', '''    // beta ver03: a key or a tap without a job draws nothing
    IF mnNew == 1 THEN
      IF mnCur <= 6 THEN vqDrawQ(mnCur); END;
      IF mnCur >= 11 AND mnCur <= 19 THEN vqDrawD(mnCur - 10); END;
      IF mnCur == 20 THEN vqDrawL(); END;
    END;
''')
r('    IF mnAct == 6 THEN mnGo := vqMenu(); END;\n', '    IF mnAct == 6 THEN mnGo := vqMenu(); END;\n    mnNew := IFTE(mnAct >= 5 OR vqSt(SIZE(vqSt)) <> mnCur, 1, 0);\n')
S.save()
META = dict(changed=[
 ('A new law in one city with a similar city beside it leads to a quasi-experiment.', 'After "not mine to give" the only ways led to a long record, the same people, or one measurement. Question 5 is now "What do you have from before the change and from after it?", with the answers "A long record", "A few counts, and a similar group that it did not happen to" and "Neither of these."'),
 ('The page of the interrupted time series says that it is one kind of quasi-experiment.', 'Campbell and Stanley, the program\'s own source, put it there.'),
 ('Places that enter a program at their worst "tend to get better anyway".', 'The page said that they get better.'),
 ('On the first question the keys Back and Start are empty.', 'They did nothing there.'),
 ('Help opens at page 2 (the letters R, O and X) from a page whose diagram uses them,', 'and the left key goes back.'),
 ('The opening page says what to do first,', 'and a key or a tap without a job draws nothing.')],
 fixed=[('The commonest quasi-experiment could not be reached from its own situation', 'Question 5 asked only for a long record'),
  ('Regression to the mean told as a fact about every place', 'It holds on average')],
 steps=['The opening page: every line is whole.', 'The first question: the first two soft keys are empty.', 'Whether one thing causes another; No, not mine to give: both lines of the question and all three answers are whole. The second answer: A quasi-experiment, "So far" is whole on the way.', 'List, An interrupted time series: "many times after it.  It is one kind of quasi-experiment." is whole.', 'Help there opens at page 2.'],
 choices=[('The questions are this program\'s own, a guide and no rule', 'help pages 1 and 3 and the opening page say so')],
 limits='Bachman and Schutt (2024) and Campbell and Stanley (1963) were not opened again.',
 book=['Where the text gives question 5 or its answers, they read otherwise now, and the answer "a similar group" is new.', 'A picture of the first question, of question 5, of the interrupted time series, of the evaluation or of the opening page needs a new capture.'],
 same='The nine designs, their diagrams and the other five questions are the same as before.')
