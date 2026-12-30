"""words_f.py: round 148, the lines that only one program has: TDist3D to TrendTest."""
W = {}
W['TDist3D'] = [
 ('"Arrows: Left and Right turn it; Up and Down look from higher or"', '"Arrow keys: left and right turn it; up, down look from higher or"'),
 ('tdNS + tdMin + " " + tdNS + "+ (or the " + tdMin + " and + keys): the next " + tdNS + "."', 'tdNS + tdMin + " and " + tdNS + "+, or the " + tdMin + " and + keys, go to the next " + tdNS + "."'),
 ('"In Curves, Up and Down move the slice, and tapping a curve"', '"In Curves, up and down keys move the slice.  A tap on a curve"'),
 ('"Menu (Enter): set "', '"Menu, or Enter: "'), ('help, quit.  Esc = quit."', 'help, quit.  Esc quits."'),
 ('"Move the red slice with the degrees-of-freedom keys."', '"Move the red slice with the buttons at the bottom."'),
]
W['TTestLab'] = [
 ('TEXTOUT_P("Esc = quit",G1,266,8', 'TEXTOUT_P("Esc quits.",G1,266,8'),
 ('"Tap Yes or No (or the soft keys); Run = run the test"', '"Tap Yes or No to answer.  Then tap Run to run the test."'),
 ('"TTestLab help 1/4: Keys"', '"TTestLab help 1/4: Buttons and keys"'),
 ('"SOFT KEYS: the five steps, 1 H (the hypotheses), 2 df, 3 crit"', '"BUTTONS: the five steps, 1 H (the hypotheses), 2 df, 3 crit"'),
 ('5 end (the decision);  Menu = the menu"', '5 end (the decision), and Menu"'),
 ('"Left / Right = the step before / the next step"', '"The left and right arrow keys go to the step before or the next."'),
 ('"Enter = menu,  Esc = quit"', '"Press Enter for the menu, or press Esc to quit."'),
 ('"The flowchart: tap Yes or No; Run = run the test"', '"The flowchart: tap Yes or No.  Then tap Run to run the test."'),
]
W['TTestLabG'] = [tuple(x.replace('TTestLab help', 'TTestLabG help') if isinstance(x, str) else x for x in e) for e in W['TTestLab']]
W['TankLab'] = [
 ('"Left of N = too low, tap or key = back"', '"Left of N is too low.  Press any key or tap the screen to go back."'),
 ('"Many (the soft key) plays many rounds at once with an N"', '"The button Many plays many rounds at once with an N"'),
 ('"Rounds (the soft key) shows how far off you, m, and the rule"', '"The button Rounds shows how far off you, m, and the rule"'),
 ('".  Esc stops."', '".  Press Esc to stop."'),
]
W['TestChooser'] = [
 ('"tap or any key = back, Quit = leave"', '"Press any key or tap the screen to go back.  Or tap Quit."'),
 ('"tap = pick, ⇆⇅ = move, Ent = pick, Back = menu"', '"Tap the answer that fits your study.  Tap Back for the menu."'),
 ('TEXTOUT_P("tap = up", G1, 238', 'TEXTOUT_P("Tap: go up", G1, 238'),
 ('"not on the Prime, tap or Ent = details"', '"Not on the Prime.  Tap here for the details."'),
 ('"tap here or Ent = all the details"', '"Tap here, or press Enter, for all the details."'),
 ('"tap the test or Ent = details, Back = up"', '"Tap the test for its details.  Tap Back to go up one level."'),
 ('"tap = pick, ⇆⇅ = move, Ent = pick, Back = up"', '"Tap the answer that fits.  Tap Back to go up one level."'),
 ('"tap twice or Ent = details, +/- = row/col"', '"Tap a test twice for its details.  Press + for its row, − for its column."'),
 ('"tap the test, ⇆⇅ + Ent = answer, Back = menu"', '"Tap the test that fits the case.  Tap Back for the menu."'),
 ('"tap green = its details, Ent or tap = next"', '"Tap the green test for its details, or tap elsewhere for the next case."'),
 ('"Right!  Any key or tap = its details, Back = menu"', '"Right!  Tap the screen for its details.  Tap Back for the menu."'),
 ('"Ent or tap = new round, Back = menu"', '"Tap the screen for a new round.  Tap Back for the menu."'),
 ('"tap or Ent = page 2, Back = menu"', '"Tap the screen for page 2.  Tap Back for the menu."'),
 ('"tap or Ent = menu, Left = page 1"', '"Tap the screen for the menu.  Left arrow key: page 1."'),
 ('"  test.  Tap the test (or Ent) for its details page. Back = up a level;"', '"  test.  Tap the test for its details page.  Back goes up a level."'),
 ('"  ⇆⇅ and Ent work too."', '"  The arrow keys and Enter work too."'),
 ('"Table: tap a cell to select it, tap it again (or Ent) for the details."', '"Table: tap a cell to select it.  Tap it again for the details."'),
 ('"  Tap a row name or a column heading to highlight it (or + for"', '"  Tap a row name or a column heading to highlight it (or press +"'),
 ('"  the row, - for the column).  The box in the top-left corner"', '"  for the row, − for the column).  The box in the top-left corner"'),
 ('"  switches to the one-sample column (so does Left from the"', '"  switches to the one-sample column."'),
 ('"  first column)."', '""'),
]
W['TippettLab'] = [
 ('"in it.  Drag the red line, or Left, Right."', '"in it.  Drag the red line to move it."'),
 ('"Drag the red line, or press Left and", "Right.  Tap LR = to type an LR."', '"Drag the red line, or press the left or right", "arrow key, to move it."'),
 ('"its cost.  Drag the red line."', '"its cost.  Drag the red line to move it."'),
 ('"Drag the red line, or press Left and Right (0.1) or Up and"', '"Drag the red line to move it, and read both proportions at the"'),
 ('"Down (1), and read both proportions at the right.  A tap on"', '"right.  The left and right arrow keys move it 0.1, up and down 1."'),
 ('"LR = at the right opens a form to type an LR for the line."', '"To choose an LR yourself, tap the button Type an LR."'),
 ('"The soft key Style switches between', '"The button Style switches between'), ('"The soft key Bars draws', '"The button Bars draws'),
]
W['TrendTest'] = [
 ('"1/4, ⇆ or tap = page, Esc = menu"', '"Page 1 of 4.  Tap the screen to turn the page, or press Esc."'), ('"2/4, ⇆ or tap = page, Esc = menu"', '"Page 2 of 4.  Tap the screen to turn the page, or press Esc."'),
 ('"3/4, ⇆ or tap = page, Esc = menu"', '"Page 3 of 4.  Tap the screen to turn the page, or press Esc."'), ('"4/4, ⇆ or tap = page, Esc = menu"', '"Page 4 of 4.  Tap the screen to turn the page, or press Esc."'),
 ('"drag a dot or ⇅ = cases, ⇆ = level, Esc = menu"', '"Drag a dot up or down to change its cases.  Press Esc for the menu."'),
 ('"⇆ or tap = level, Esc = menu"', '"Tap a level, or press the left or right arrow key, to read it."'),
 ('"Drag a dot up or down (or Up/Down) to change its cases: the"', '"Drag a dot up or down to change its cases: the"'),
 ('"TrendTest help 3/6: Keys; the same test elsewhere"', '"TrendTest help 3/6: Buttons, keys; elsewhere"'),
 ('"Soft keys: Prop and OR = the two plots;"', '"Buttons: Prop and OR show the two plots."'),
 ('"Scores = 1,2,3 / as entered / midranks; Data = type new counts;"', '"Scores: 1,2,3, as entered, or midranks.  Data: type new counts."'),
 ('"Restore = the counts and the scores as you entered them;"', '"Restore: the counts and the scores as you entered them."'),
 ('"Menu = back.  Keys: ⇆ = choose a level, ⇅ = change its"', '"Arrow keys: left and right choose a level, up and down change its"'),
 ('"cases, + = Scores, 0 = Restore, - = other plot, Esc = menu.  The"', '"cases.  + is Scores, 0 Restore, − the other plot.  The"'),
 ('"results run to 4 pages; turn them with ⇆ or a tap."', '"results run to 4 pages; tap the screen to turn them."'),
]
