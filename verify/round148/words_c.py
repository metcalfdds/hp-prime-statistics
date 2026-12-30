"""words_c.py: round 148, the lines that only one program has: FinanceLab to MatchLab."""
W = {}
W['FinanceLab'] = [
 ('"Tap a key or row = choose, Ent = menu, Esc = back"', '"Tap a row to choose it.  Press Enter for the menu, Esc to go back."'),
 ('(Ent, item 6)."', '(press Enter, item 6)."'),
 ('choose an example (Ent)."', 'press Enter for examples."', 2),
 ('choose a smaller #P (Ent)."', 'press Enter to choose a smaller #P."'),
 ('"Tap a row or key = type it, Ent = menu, Esc = back"', '"Tap a row to type its value.  Press Enter for the menu."', 3),
 ('"Drag = move the yield, Left/Right = 0.05%, Esc = back"', '"Drag, or press the left or right arrow key, to change the yield."'),
 ('"Tap a row = choose, again = type it, Ent = menu, Esc = back"', '"Tap a row twice to type its value.  Press Enter for the menu."', 2),
 ('"Tap = a period, PV = the values now, Esc = back"', '"Tap PV to see what the flows are worth now.  Press Esc to go back."'),
 ('"Drag = move I%, Left/Right = 0.1%, Esc = back"', '"Drag, or press the left or right arrow key, to change I%."'),
 ('"Ent = menu, Esc = back"', '"Press Enter for the menu, or press Esc to go back."'),
 ('"Tap a bar or Left/Right = choose, Ent = menu, Esc = back"', '"Tap a bar to read it.  Press Enter for the menu, or Esc to go back."'),
 ('"Left/Right = fewer or more times a year, Esc = back"', '"Press the left or right arrow key for fewer or more times a year."'),
 ('"Drag = move P, Left/Right = next P, Esc = back"', '"Drag, or press the left or right arrow key, to change P."'),
 ('"Tap a year or Left/Right = the year, Esc = back"', '"Tap a year, or press the left or right arrow key, to choose it."'),
 ('"a year, or use Left and Right."', '"a year, or press the left or right arrow key, to choose it."'),
 ('"Drag = move x, Left/Right = step x, Esc = back"', '"Drag, or press the left or right arrow key, to change x."'),
 ('"Row = type it, key = work it out, Ent = menu, Esc = back"', '"Tap a row to type its value.  Tap a button below to work it out."', 2),
 ('Tap another soft key first', 'Tap another button first', 2),
 ('"Drag = try an order size, Left/Right = step, Esc = back"', '"Drag, or press the left or right arrow key, to try an order size."'),
 ('"Left/Right = smaller or larger orders, Esc = back"', '"Press the left or right arrow key for smaller or larger orders."'),
 ('Tap a soft key to make that"', 'Tap a button to make that"'),
 ('"Drag = " + IFTE(fyBeDM == 1, "the price", "units sold") + ", Left/Right = units, Up/Down = price"', '"Drag, or press an arrow key, to change " + IFTE(fyBeDM == 1, "the price.", "the units.")'),
 ('"Up and Down step the PRICE.  PROFIT is the orange row,"', '"Up and down arrow keys step the PRICE.  PROFIT is the row"'),
 ('"worked out at each step."', '"in orange, worked out at each step."'),
 ('"Row = type it, key = change it, Ent = menu, Esc = back"', '"Tap a row to type its values.  Press Enter for the menu."'),
 ('"Drag = move the red line, Up/Down = step, Esc = back"', '"Drag, or press the up or down arrow key, to move the red line."'),
 ('"Tap a limit\'s soft key to turn', '"Tap a limit\'s button to turn'),
 ('The first soft key,"', 'The first button,"'),
 ('Use Up or Down to move the"', 'Up and down keys move the"'),
 ('"On each page, Ent opens its menu, with help and examples"', '"On each page, Enter opens its menu, with help and examples"'),
]
W['FishLab'] = [('"soft key, at each step."', '"button, at each step."'), ('".  Esc stops."', '".  Press Esc to stop."')]
W['FitCheck'] = [
 ('", Esc = stop"', '".  Press Esc to stop."'), ('" of 19, Esc = stop"', '" of 19.  Press Esc to stop."'),
 ('"cells " + fc_Cm(fc_I(tbA))', '"Cells " + fc_Cm(fc_I(tbA))'), ('", " + fcUD + " = page, tap = pick"', '".  The down arrow key shows more."'),
 ('"page " + fc_Cm(fc_I(glPg))', '"Page " + fc_Cm(fc_I(glPg))'), ('"page " + fc_Cm(fc_I(nlPg))', '"Page " + fc_Cm(fc_I(nlPg))'), ('"page " + fc_Cm(fc_I(bpPg))', '"Page " + fc_Cm(fc_I(bpPg))'),
 ('", " + fcUD + " or tap = page"', '".  Tap the screen to turn the page."', 3),
 ('"tap a plot = pick it, Show = reveal, Esc = back"', '"Tap the plot that you think is your data.  Then tap Show."'),
 ('"New = a new lineup, Why = what it means, Esc = back"', '"Tap New for a new lineup, or tap Why to see what this one means."'),
 ('"page " + fc_Cm(fc_I(shP))', '"Page " + fc_Cm(fc_I(shP))', 2), ('", any key or tap = next, Esc = menu"', '".  Tap the screen to go on.  Press Esc for the menu."'), ('", any key or tap = menu"', '".  Press any key or tap the screen for the menu."'),
 ('" soft key asks the same', '" button asks the same'),
 ('"KEYS.  Soft keys move between', '"KEYS.  The buttons move between'), ('to read it; " + fcLR + " move "', 'to read it.  The left and right arrow keys move "'), ('"the choice; " + fcUD + " turn text pages.  Esc or Enter = menu."', '"the choice, and the up and down arrow keys turn text pages.  Press Esc or Enter for the menu."'),
 ('" E < 5: tap Merge"', '" E < 5: tap Merge"'),
]
W['FitCheck'].pop()
W['GaltonBoard'] = [
 ('"⇆ = p, ⇅ = rows (clear), tap bar = info, Esc = quit"', '"Tap Drop.  Drag over the pegs to change p.  Tap a bar to read it."'),
 ('", tap, 0 or Esc = stop"', '".  Tap the screen to stop."'),
 ('"Try it: Up for 12 rows; then Left a few times, and watch the"', '"Try it: press the up arrow key for 12 rows, then the left one, and"'),
 ('"shape lean to one side."', '"watch the shape lean to one side."'),
 ('"Drop: one ball, and you watch it fall. The - key does the same."', '"Drop: one ball, and you watch it fall. The − key does the same."'),
 ('"Rows: how many rows. Menu: everything else; so does Enter."', '"Rows changes the number of rows. Menu, or Enter, has the rest."'),
 ('"Tap a bar: its numbers. Tap it again: the paths that lead there."', '"Tap a bar for its numbers. Tap it again for the paths to it."'),
 ('"⇆ change p by 0.05, ⇅ change the rows by 1. A new p or R"', '"Left and right arrow keys change p, up and down the rows. This"'),
 ('"Tap a bar, or press ⇆, to pick another k. The four numbers"', '"Tap a bar, or press an arrow key, for another k. The four numbers"'),
 ('", any key = back"', '".  Press any key to go back."'),
 ('"tap this bar again = its paths, another bar = its numbers"', '"Tap this bar again for its paths, or another bar for its numbers."'),
]
W['GlassLab'] = [
 ('"Drag across the rows to change k, or press Left and Right."', '"Drag across the rows, or press the left or right arrow key, for k."', 2),
 ('"Drag the red line, or press Left and Right. Set: other numbers."', '"Drag the red line, or press the left or right arrow key, to move it."'),
 ('Left and Right change"', 'The left and right"'),
 ('"k by 0.1, and Up and Down by 1.  The soft key k, or a tap"', '"keys change k by 0.1, up and down by 1.  The button k, or a tap"'),
]
W['IDLab'] = [
 ('"Tap or drag: length.  Left/Right: 1 mm.  Up/Down: 10 mm."', '"Drag, or press an arrow key, to change the length of the femur."'),
 ('"The case found 0.  Left and Right try other numbers."', '"The case found 0.  You can try other numbers of matches."'),
 ('"Left/Right: 1 match fewer or more.  Up/Down: 10."', '"Press the left or right arrow key for 1 match fewer or more."'),
 ('"Up/Down or a tap: the group to compare with."', '"Tap a group to compare with it, or press an arrow key."'),
 ('"Tap or Left/Right: N.  Up/Down: 2, 40,479 or 105,847 missing."', '"Tap the chart, or press an arrow key, to change N."'),
 ('"Tap a row, or press Up or Down, to see its numbers on the"', '"Tap a row, or press an arrow key, to see its numbers on the"'),
 ('Drop (the soft key, or the minus"', 'Drop (the button, or the minus"'),
 ('On its page Left and Right try other numbers of"', 'On its page the arrow keys try other numbers of"'),
 ('"its page Up and Down choose the group."', '"its page the up and down arrow keys choose the group."'),
]
W['JuryLab'] = [
 ('"Use Up or Down to change the count. Tap Deal to simulate."', '"Up and down arrow keys change the count. Tap Deal to simulate."'),
 ('"You can also use Left and Right."', '"You can also use the left and right arrow keys."'),
 ('"2. Change the observed count with Up and Down or tap the"', '"2. The up and down arrow keys, or the minus and plus boxes,"'), ('"minus or plus box.  Watch the probability change."', '"change the observed count.  Watch the probability change."'),
]
W['LRLab'] = [
 ('"the Left and Right keys."', '"the left or right arrow key."'),
 ('"or press Up and Down"', '"or press an arrow key"'), ('"Press Up and Down"', '"Press an arrow key"'),
 ('"Hp, Hd = type a curve\'s mean and SD (standard deviation)"', '"Hp and Hd: type a curve\'s mean and SD (standard deviation)."'),
 ('"Value (or a tap on the numbers) = type the value seen"', '"Value, or a tap on the numbers, lets you type the value seen."'),
 ('"Left, Right = move the red line; Up, Down = ten steps"', '"Arrow keys move the red line; up and down go ten steps."'),
 ('"Menu (or Enter) = examples, counted evidence, help"', '"Menu, or the Enter key, has examples, evidence and help."'),
]
W['LineupLab'] = [
 ('"Press Left or Right, or tap a point, to choose the confidence."', '"Tap a point, or press an arrow key, to choose a level of confidence."'),
 ('"Left and Right choose a group; Up and Down, the guilty suspects."', '"Press the left or right arrow key for another group of witnesses."'),
 ('"Press Left or Right, or tap a point.  The panel gives both rates"', '"Tap a point, or press an arrow key.  The panel gives both rates"'),
 ('Area (soft key 3) turns the shading', 'The button Area turns the shading'),
 ('"Sure (soft key 2) shows, of the witnesses who chose the"', '"The button Sure shows, of the witnesses who chose the"'),
 ('(Each, soft key 3)', '(the button Each)'),
 ('"Guilty (soft key 4), or Up and Down, sets that proportion, p."', '"The button Guilty sets that proportion, p."'),
]
W['MatchLab'] = [
 ('mkRt("Up, Down", 246, 25', 'mkRt("Up or down arrow key", 246, 33'), ('mkRt("Left, Right"', 'mkRt("Left or right arrow key"'),
 ('"1. Use Up or Down to change the number of people.  Use Left"', '"1. Up and down arrow keys change the number of people.  Left"'),
 ('"or Right to change the match rate.  You can also tap the minus"', '"and right change the match rate.  You can also tap the minus"'),
 ('"or plus boxes or enter values in City."', '"or plus boxes, or type values in City."'),
 ('"Tap or use Up or Down"', '"Tap a row to choose it"'),
]
