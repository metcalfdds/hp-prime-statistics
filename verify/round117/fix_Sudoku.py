"""fix_Sudoku.py: builds Sudoku beta ver02 from beta ver01 (round 117)"""
from pk import *
S = Prg('Sudoku', 1, d='extras/sudoku'); r = S.r
r('// WHAT CHANGED\n// beta ver01', '''// WHAT CHANGED
// beta ver02 (22 Dec 2026): Round 117: THE FOUR-POINT STANDARD.  After Watch or Solve the panel says "Tap New", and New is
//   now on the screen (the second set of soft keys stayed).  Hint says "an 8".  After a finished game Hint, Check and
//   the pencil marks say that the puzzle is finished; they did nothing and said nothing.  Help while a puzzle is typed
//   opens at the page about it.  A first page says what the program does and what to do first, and the title
//   shows the version.  "Working ..." shows while Hint or all the pencil marks are worked out.  The pencil marks are
//   drawn with fewer steps.  Undo no longer takes digits out of a finished puzzle.  A number in
//   M9 that is not a real number is refused in words.
// beta ver01''')
r('''// Firmware tested on: none yet. Not yet run on a G1, a G2 or the
// Virtual Calculator; checked in the PC harness, ppl_run_v3e (see
// Sudoku_beta2a_CHANGES.md).
''', '''// Firmware tested on: beta 2a ran on the Virtual Calculator (26 Nov
// 2026); not yet on a G1 or a G2.  This version was checked on a PC.
''')
# ---- the pencil marks: each digit's strokes written out
g = [int(x) for x in re.search(r'LOCAL suGlyO := \{([^}]*)\}', S.t)[1].split(',')]; a = [int(x) for x in re.search(r'LOCAL suGlyS := \{([^}]*)\}', S.t)[1].split(',')]; n = [int(x) for x in re.search(r'LOCAL suGlyN := \{([^}]*)\}', S.t)[1].split(',')]
p = lambda v, k: v + (' + %d' % k if k else '')
def digit(d, pad):
    o = '%sIF suGlD == %d THEN\n' % (pad, d)
    for i in range(n[d - 1]):
        x1, y1, x2, y2 = g[a[d - 1] - 1 + 4 * i:a[d - 1] + 3 + 4 * i]; o += '%s  LINE_P(G1, %s, %s, %s, %s, suGlC);\n' % (pad, p('suGlX', x1), p('suGlY', y1), p('suGlX', x2), p('suGlY', y2))
    return o + pad + 'END;\n'
S.cut('// suGlyph: pencil mark d, 3 x 5 pixels', '// suDraw: the playing screen', '''// suGlyph: pencil mark d, 3 x 5 pixels, its corner at (x, y) in G1.
// beta ver02: the strokes stand here one by one, because a loop over a
// list of them took more than half of the time that a board full of
// pencil marks needs
suGlyph(suGlD, suGlX, suGlY, suGlC)
BEGIN
  IF suGlD <= 5 THEN
''' + ''.join(digit(d, '    ') for d in range(1, 6)) + '  ELSE\n' + ''.join(digit(d, '    ') for d in range(6, 10)) + '''  END;
END;

''')
S.cut('// the little digits of the pencil marks, 3 px wide', '// the help pages: their titles', '')
# ---- an 8
r('// suHint: show a square that can be worked out now', '''// suAn: "a 7", but "an 8" (beta ver02)
suAn(suAnD)
BEGIN
  IF suAnD == 8 THEN RETURN "an 8"; END;
  RETURN "a " + CHAR(48 + suAnD);
END;

// suWork: a line in the message's place while a longer job runs (beta ver02)
suWork()
BEGIN
  RECT_P(G0, 222, 108, 319, 217, RGB(255,255,255), RGB(255,255,255));
  TEXTOUT_P("Working ...", G0, 222, 110, 1, RGB(255,69,0));
END;

// suHint: show a square that can be worked out now''')
r('"Hint: only a " + CHAR(48 + suHc), "fits the green"', '"Hint: only " + suAn(suHc), "fits the green"')
r('"a " + CHAR(48 + suHd) + " fits in only"', 'suAn(suHd) + " fits in only"', 3)
r('"the others have a", CHAR(48 + suHd) + " in ', '"the others have", suAn(suHd) + " in ', 3)
r('  suClearHint();\n  suHints := suHints + 1;\n', '  suClearHint();\n  suWork();\n  suHints := suHints + 1;\n')
r('  suPush(0, -11, -11, suNote);\n  IF suFnOn == 1 THEN\n', '  suPush(0, -11, -11, suNote);\n  IF suFnOn == 1 THEN\n    suWork();\n')
# ---- New is on the screen when the panel names it
r('  suGame := 2; suWatched := 1;\n  IF suWaN', '  suGame := 2; suWatched := 1; suPage := 1;\n  IF suWaN'); r('  suGame := 2; suWatched := 1; suFlash := {};\n', '  suGame := 2; suWatched := 1; suFlash := {}; suPage := 1;\n'); r('  suSel := 0; suFlash := {};\n  suMsgSet({"Solved!', '  suSel := 0; suFlash := {}; suPage := 1;\n  suMsgSet({"Solved!')
r('IF suGame == 1 THEN suHint(); END;', 'IF suOver() == 0 THEN suHint(); END;'); r('IF suGame == 1 THEN suCheck(); END;', 'IF suOver() == 0 THEN suCheck(); END;')
r('  IF suAcA == 12 THEN\n    IF suGame == 1 THEN', '  IF suAcA == 12 THEN\n    IF suOver() == 0 THEN'); r('  IF suAcA == 13 THEN\n    IF suGame == 1 THEN', '  IF suAcA == 13 THEN\n    IF suOver() == 0 THEN')
r('  IF suAcA == 8 THEN\n    IF suGame == 1 THEN', '  IF suAcA == 8 THEN\n    IF suOver() == 0 THEN')
r('    suMsgSet({"This puzzle is", "finished. Tap New", "for another one."}, RGB(90,90,90));\n    RETURN 0;\n  END;\n  IF suClue(suPlK) > 0 THEN', '    RETURN 0;\n  END;\n  IF suClue(suPlK) > 0 THEN'); r('  IF suGame <> 1 THEN\n    RETURN 0;', '  IF suOver() == 1 THEN\n    RETURN 0;')
r('// suPlace: the player writes digit d in the selected square', '''// suOver: 1, with a sentence, when the puzzle is finished (beta ver02)
suOver()
BEGIN
  IF suGame == 1 THEN RETURN 0; END;
  suPage := 1;
  suMsgSet({"This puzzle is", "finished. Tap New", "for another one."}, RGB(90,90,90));
  RETURN 1;
END;

// suPlace: the player writes digit d in the selected square''')
# ---- help
r('// suHelp: the help pages from the first\nsuHelp()\nBEGIN\n  suHelpFrom(1);\nEND;', '// suHelp: the help pages from the first, or while a puzzle is typed from\n// page 6, which is about that (beta ver02)\nsuHelp()\nBEGIN\n  IF suMode == 2 THEN suHelpFrom(6); ELSE suHelpFrom(1); END;\nEND;')
r('      IF suMain == 7 THEN suHelp(); END;', '      IF suMain == 7 THEN suHelpFrom(1); END;')
r('"(2024) and HPleak\'s (2023)."}};', '"(2024) and HPleak\'s (2023).", "", "This is Sudoku beta ver02, December 2026. Its", "four levels are its own: a newspaper may call", "the same puzzle by another name. It is a game,", "and not a test of anybody."}};')
r('"Credits"};', '"Credits and limits"};')
# ---- M9
r('    IF suMV < 0 OR suMV > 9 OR suMV <> IP(suMV) THEN\n', '    // beta ver02: a complex number cannot be compared, so it is caught first\n    IF TYPE(suMV) > 1 THEN suMV := -1; END;\n    IF suMV < 0 OR suMV > 9 OR suMV <> IP(suMV) THEN\n')
# ---- the first page and the title
r('// suTitle: a colorful title behind the first menu\n', '''// suWelcome: the first page, once after the program was checked or sent
// (beta ver02)
suWelcome()
BEGIN
  LOCAL suWeL, suWeI;
  suWeL := {"Fill the grid so that every row, every column", "and every 3 x 3 box holds the digits 1 to 9.", "", "What to do: choose an Easy puzzle. Tap a square,", "and then a digit on the pad at the right. Hint", "finds a square that can be worked out now, and",
    "says why. Watch shows how a computer solves", "the puzzle, step by step.", "", "Your game is kept when you leave, and every", "puzzle you finish goes into My games."};
  DIMGROB_P(G1, 320, 240, RGB(255,255,255));
  RECT_P(G1, 4, 4, 315, 235, RGB(255,69,0), RGB(255,240,220));
  TEXTOUT_P("Sudoku", G1, 14, 10, 3, RGB(0,60,200));
  TEXTOUT_P("beta ver02", G1, 244, 14, 1, RGB(90,90,90));
  FOR suWeI FROM 1 TO SIZE(suWeL) DO TEXTOUT_P(suWeL(suWeI), G1, 14, 36 + 14 * (suWeI - 1), 2, RGB(0,0,0), 298); END;
  TEXTOUT_P("Any key or tap = start", G1, 14, 208, 2, RGB(30,144,255));
  BLIT_P(G0, 0, 0, G1);
  suWaitAny();
END;

// suTitle: a colorful title behind the first menu
''')
r('  TEXTOUT_P("Play, learn, and watch a solver think", G1, 30, 54, 2, RGB(0,60,200));\n', '  TEXTOUT_P("Play, learn, and watch a solver think", G1, 30, 54, 2, RGB(0,60,200));\n  TEXTOUT_P("beta ver02", G1, 252, 226, 1, RGB(90,90,90));\n')
r('  IF suReady <> 1 THEN suSetup(); END;\n', '  IF suReady <> 1 THEN suSetup(); suWelcome(); END;\n')
# ---- 1 clue
r('// suTime: milliseconds as m:ss', '''// suPlC: "1 clue", "24 clues" (beta ver02)
suPlC(suPcN)
BEGIN
  IF suPcN == 1 THEN RETURN "1 clue"; END;
  RETURN suNs(suPcN) + " clues";
END;

// suTime: milliseconds as m:ss''')
r('"Only " + suNs(suAcN) + " clues are in. A Sudoku', '"You have typed " + suPlC(suAcN) + " so far. A Sudoku'); r('suNs(suDfil) + " clues"', 'suPlC(suDfil)'); r('suNs(suCountClues()) + " clues)"', 'suPlC(suCountClues()) + ")"')
r('"Yes, clear all " + suNs(SIZE(suGLv)) + " games"', 'IFTE(SIZE(suGLv) == 1, "Yes, clear the 1 game", "Yes, clear all " + suNs(SIZE(suGLv)) + " games")')
r('  IF suUL < 1 THEN\n    suMsgSet({"There is nothing"', '''  // beta ver02: a finished board stays whole, since no digit can go back in
  IF suMode == 1 THEN
    IF suOver() == 1 THEN RETURN 0; END;
  END;
  IF suUL < 1 THEN\n    suMsgSet({"There is nothing"''')
S.t = S.t.replace('// Sudoku beta ver01  -  play', '// Sudoku beta ver02  -  play', 1)
S.save()
META = dict(changed=[
 ('"Tap New to play" is said while New is on the screen.', 'After Watch and after Solve the soft keys were still Watch, Solve, Type, Restart, Help and More, so the key that the panel named was not there.'),
 ('After a finished game Hint, Check, Solve and the pencil marks say that the puzzle is finished.', 'They did nothing and said nothing.'),
 ('Undo leaves a finished board whole.', 'It took digits out of a finished puzzle, and none could be put back.'),
 ('Hint says "an 8".', 'It said "only a 8" and "a 8 fits in only one square".'),
 ('Help while a puzzle is typed opens at "Your own puzzles",', 'page 6. It opened at page 1.'),
 ('A first page says what the program does and what to do first.', 'It shows once after the program was checked or sent. The version stands there, behind the first menu, and on the last help page.'),
 ('"Working ..." shows', 'while Hint works out a square, or all pencil marks are filled in (1.7 s and 1.9 s by the count of steps).'),
 ('A board full of pencil marks is drawn faster,', 'by the count of steps about 0.8 s where it was 1.1 s.'),
 ('A complex number in M9 is refused in words,', 'as a number that is not whole is.')],
 fixed=[('The panel named a key that was not on the screen', 'More had turned the soft keys over to Watch and Solve, and nothing turned them back'),
  ('Undo made a hole in a finished puzzle that could not be filled again', 'The list of changes was not closed when the puzzle was finished'),
  ('Hint and Check were silent after a finished game', 'They only asked whether a game is on')],
 steps=['After Check, run it: the first page shows once, every line whole. Run it again: the menu comes at once.', 'New puzzle: Easy; More; Watch (skip with a key): New is on the soft keys, and the bar chart says "Tap New to play."', 'Then Hint: "This puzzle is finished. Tap New for another one."', 'Expert; Enter, Fill in all pencil marks: "Working ..." shows, and the marks 1 to 9 look right.', 'Hint until an 8 comes: "an 8", and every line fits the panel.', 'Type in a puzzle, Help: "Your own puzzles" opens.', 'Help, the last page: every line is whole.'],
 choices=[('The clock runs only while the board is on the screen', 'help page 8 says so'), ('Solve and Watch are not kept in My games', 'help page 8 says why'), ('The levels are the program\'s own', 'the last help page says so')],
 limits='The 24 puzzles were checked for one answer each again. The times were worked out from the number of steps, not measured. `build/` still makes beta 2a.',
 book=['The book no longer has a part on Sudoku.', 'The Prime Loader and the starter pack hold the version before; `extras/sudoku/README.md` names beta 2a.'],
 same='The puzzles, the solver, My games and its line and r are the same as before.')
