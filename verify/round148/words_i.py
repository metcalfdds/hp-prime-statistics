"""words_i.py: round 148, the programs outside the main set: the candidate, the six showcase programs, the three casino games, Sudoku,
RetroRPN, the Math Labs and the five parts of CipherLab."""
W = {}


def add(name, *L): W.setdefault(name, []).extend(L)


add('DisparityLab', ('dyRt("Up, Down", 314, 28, dyGRAY);', 'dyRt("Up or down", 314, 17, dyGRAY); dyRt("arrow key", 314, 29, dyGRAY);'), ('"Left, Right"', '"Left or right arrow key"'),
    ('"Tap for details"', '"Tap a check for details"'),
    ('"2. Press Right to make the groups larger.  The rates stay the"', '"2. Press the right arrow key for larger groups.  The rates stay the"'),
    ('"3. Press Up or Down to change the number picked in group 2"', '"3. The up and down arrow keys change the number for group 2"'),
    ('"Press Right a few times.  The rates stay at 50% and 35%.  When"', '"Press the right arrow key a few times.  The rates stay the same."'), ('"do the other checks flag the gap?"', '"When do the other checks flag the gap?"'),
    ('"Press Up once.  If one more woman gets a job, which group"', '"Press the up arrow key once.  If one more woman gets a job,"'), ('"now has the higher hiring rate?"', '"which group now has the higher hiring rate?"'),
    ('"Press Up twice.  If two more Black candidates pass, does the"', '"Press the up arrow key twice.  If two more Black candidates"'), ('"gap still exceed 2 SDs?"', '"pass, does the gap still exceed 2 SDs?"'),
    ('"Tap or press a key to see the numbers."', '"Tap the screen or press any key to see the numbers."'),
    ('"Press Right to try larger groups at the same rates."', '"Press the right arrow key to try larger groups at the same rates."'),
    ('"Tap or press a key to return."', '"Tap the screen or press any key to go back."'),
    ('"ver03, December 2026.', '"ver04, December 2026.'))
FOOT = '"The + key adds 100 points and - clears.  Press Enter for the menu."'
add('ChaosLab', ('"+ = 100 points, - = clear, Ent = menu, Esc = quit"', FOOT, 2),
    ('"+ = 100 points, - = clear, drag a corner, Ent = menu, Esc = quit"', '"Drag a corner.  Press the + key for 100 points, Enter for the menu."'),
    ('".  Soft key Step makes one move."', '".  Tap Step to make one move."'),
    ('"The fern has no corners to drag.  Soft key Rule has the other rules."', '"The fern has no corners to drag.  Tap Rule for the other rules."'),
    ('"Soft key Step makes one move and shows it: the black dot is"', '"Tap Step to make one move and see it: the black dot is"'),
    ('"Soft key +1,000 makes 1,000 moves, and the + key makes 100."', '"Tap +1,000 to make 1,000 moves.  The + key makes 100."'),
    ('"after thousands of moves each is close to 1/3. Soft key Bars"', '"after thousands of moves each is close to 1/3. The button Bars"'))
STOP = '"The paths are running.  Press any key or tap the screen to stop."'
add('LorenzLab', ('"The paths are running: any key or tap stops them"', STOP, 2),
    ('"Tap the picture = start there, Ent = menu, Esc = quit"', '"Tap the picture to start the paths there.  Press Enter for the menu."'),
    ('"Ent = menu, Esc = quit"', '"Press Enter for the menu, or press Esc to quit."'),
    ('"Magenta line: 10 times wider every 2.5 of time.  Esc = quit"', '"Magenta line: 10 times wider every 2.5 of time."'),
    ('"Up one line = 10 times wider.  Across: time."', '"One line higher is a gap 10 times wider.  Across: time."'),
    ('"Soft key Go lets the paths run, and any key or tap stops them."', '"Tap Go to let the paths run, and press any key to stop them."'),
    ('"Soft key +10 moves them 10 units of time at once. A tap on the"', '"Tap +10 to move them 10 units of time at once. A tap on the"'),
    ('"wings, and from then on one says nothing about the other. Soft"', '"wings, and from then on one says nothing about the other. Tap"'),
    ('"key Gap plots the gap."', '"Gap to plot the gap."'),
    ('"The run has ended at t = 60.  Soft key New starts another."', '"The run has ended at t = 60.  Tap New to start another."', 2))
add('MandelLab', ('"Drawing ... a key or a tap stops it."', '"Drawing ... press any key or tap the screen to stop it."'),
    ('"Drawing, and this many steps take longer.  A key stops it."', '"Drawing: this many steps take longer.  Press any key to stop it."'),
    ('"PPL is drawing, which takes minutes.  A key stops it."', '"PPL is drawing, which takes minutes.  Press any key to stop it."'))
add('SpatterLab', ('"From the side.  Soft key Lines draws the strings."', '"From the side.  Tap Lines to draw the strings."'),
    ('"The source is hidden.  Soft key Lines draws the lines."', '"The source is hidden.  Tap Lines to draw the lines."'),
    ('" cm up.  Touch the floor to move it."', '" cm up.  Tap the floor to move it."'),
    ('"The source is hidden.  Soft key New puts it in a new place."', '"The source is hidden.  Tap New to put it in a new place."'),
    ('"stain. At 30 degrees the stain is twice as long as it is wide. Soft"', '"stain. At 30 degrees the stain is twice as long as it is wide. Tap"'),
    ('"key Stain shows one stain; a finger, or + and -, tilts the path."', '"Stain to see one stain; a finger, or the + or - key, tilts the path."'),
    ('"where the strings meet is called the area of origin. Soft key Side"', '"where the strings meet is called the area of origin.  Button Side"'))
GAME = '"Page 9 of 9.  Tap the screen to go back to the game."'
MORE = '"Help pages 2 to 4 say more.  Tap the screen to go back."'
for g in ('Blackjack', 'Keno', 'Roulette'):
    add(g, ('"9/9, tap or key = back to the game"', GAME), ('"Help pages 2 to 4 say more; tap or key = back"', MORE))
add('Blackjack', ('"Only half a chip left", "No chips left") + ": Menu, then Start a new game."', '"Only half a chip left", "No chips left") + ".  Tap Menu, and choose Start a new game."'),
    ('"The bet is more than your chips: tap Bet."', '"The bet is more than your chips.  Tap Bet to change it."'), ('" is playing.  Esc stops."', '" is playing.  Press Esc to stop."'),
    ('"Finish this hand first: Hit, Stand or Double."', '"Finish this hand first: tap Hit, Stand or Double."', 2),
    ('"Esc again to leave; this hand will not count."', '"Press Esc again to leave.  This hand will not count."'))
add('Blackjack', ('"Your turn: Hit, Stand or Double."', '"Your turn: tap Hit, Stand or Double."'))
add('FieldLab', ('"Drag a charge.  Tap one to pick it, or tap empty space."', '"Drag a charge.  Tap one to pick it.  Tap empty space for the probe."'))
add('Keno', ('"Tap numbers to pick them, or Quick; then Draw."', '"Tap the numbers you want, or tap Quick.  Then tap Draw."'),
    ('"Pick 1 to 10 numbers first: tap them, or Quick."', '"Pick 1 to 10 numbers first: tap them, or tap Quick."'),
    ('"No chips left: Menu, then Start a new game."', '"No chips left.  Tap Menu, and choose Start a new game."'), ('" is playing.  Esc stops."', '" is playing.  Press Esc to stop."'),
    ('"10 spots at most: tap a blue one to take it off."', '"10 spots at most.  Tap a blue one to take it off."'))
add('Roulette', ('"No chips left: Menu, then Start a new game."', '"No chips left.  Tap Menu, and choose Start a new game."'),
    ('"The stake is more than your chips: tap Stake."', '"The stake is more than your chips.  Tap Stake to change it."'), ('" is spinning.  Esc stops."', '" is spinning.  Press Esc to stop."'),
    ('"The record holds 100,000 spins at most: tap Clear."', '"The record holds 100,000 spins at most.  Tap Clear to empty it."'))
add('Sudoku', ('"A key or a tap: next    Left: back    Esc: done"', '"Tap the screen for the next page.  Press Esc to go back."'),
    ('"Press a key or tap to go on."', '"Press any key or tap the screen to go on."', 2), ('"or press Undo."', '"or tap Undo."'), ('"press Undo."', '"tap Undo."', 2),
    ('"Press Hint again"', '"Tap Hint again"', 5), ('"Press Hint again and the digit is filled in for', '"Tap Hint again and the digit is filled in for'),
    ('"Notes on (the soft key, or the Notes button),"', '"Tap Notes on, or the Notes button on the pad,"'),
    ('"Watch (after More) shows how a computer solves"', '"Tap More, then Watch, to see a computer solve"'),
    ('"Type (after More) lets you enter a puzzle from"', '"Tap More, then Type, to enter a puzzle from"'))
add('RetroRPN', ('"Left   swap 1 and 2"', '"Left arrow  swap 1 and 2"'), ('"Up, Down  roll the stack"', '"Up/down arrow  roll stack"'), ('"+/-    change the sign"', '"+/- key  change the sign"'), ('"THE SOFT KEYS"', '"THE SCREEN BUTTONS"'))
# ---- the Math Labs
add('CollatzLab_Claude', ('"exact on this calculator. n+1, or the left and right arrows:"', '"exact on this calculator. n+1, or the left and right arrow keys:"'))
add('PerfectNumberLab_Claude', ('"Up and Down arrows: turn the page of a long list."', '"The up and down arrow keys turn the page of a long list."'),
    ('" (Up, Down):"', '" (arrow keys):"'))
add('PrimeSpiralLab_Claude', ('"keys, or the arrows, change it by 1 or by 10."', '"keys, or the arrow keys, change it by 1 or by 10."'))
for n, k in (('CollatzLab', 1), ('EuclidLab', 2), ('PvsNPLab', 1), ('RiemannLab', 1)):
    add(n + '_Claude', ('  Esc stops."', '  Press Esc to stop."', k))
add('PiDigitsLab_Claude', ('" of 6).  Esc stops."', '" of 6).  Press Esc to stop."'))
add('PvsNPLab_Claude', ('"All six take about 15 s on a G1.  Esc stops them."', '"All six take about 15 s on a G1.  Press Esc to stop them."', 2))
# ---- CipherLab
add('CipherLab1_Claude', ('"Left, Right: change the shift.  Up, Down: move the text."', '"The left and right arrow keys shift it; up and down move the text."'),
    ('"Slide with Left and Right, or tap either side of the chart."', '"Press the left or right arrow key, or tap either side of the chart."'),
    ('"letters match as often as English. Up, Down: another length."', '"letters match as in English.  The up and down arrow keys change L."'),
    ('"Up, Down: move the text. On Length, Up and Down try another L."', '"The up and down arrow keys move the text; on Length they change L."'),
    ('"Left, Right pick a rotor. Up, Down turn it (a new message)."', '"Left and right arrow keys pick a rotor; up and down turn it."'),
    ('"Up, Down: move the text. Left, Right: change the key."', '"Up and down arrow keys move text; left and right change the key."'),
    ('"Up, Down: more letters. Left, Right: change the key."', '"Up and down arrow keys show more; left and right change the key."'),
    ('"Press Right until the two shapes match."', '"Press the right arrow key until the two shapes match."'),
    ('"leave 14 in each. Up and Down try another length."', '"leave 14 in each. The up and down arrow keys change the length."'),
    ('"Left and Right take the next key. New, or Enter, types"', '"The left and right arrow keys change the key. New, or Enter, types"'),
    ('"Shift Code, Slide: press Right until the"', '"Shift Code, Slide: press the right arrow key until the"'))
add('CipherLab2_Claude', ('"The row with r = 1 gives d.  Up, Down: move the table."', '"The row with r = 1 gives d.  The up and down arrow keys scroll."'),
    ('"Up, Down: move the table."', '"The up and down arrow keys move the table."'), ('"Press New and choose another m', '"Tap New and choose another m'),
    ('": making it, locking, counting. Any key stops."', '": made, locked, counted.  Press any key to stop."'),
    ('"Up and Down move through a long number."', '"The up and down arrow keys move through a long number."'),
    ('"Block, or Left and Right: the next block."', '"Block, or the left and right arrow keys: another block."', 2))
add('CipherLab3_Claude', ('"Up, Down: move the table."', '"The up and down arrow keys move the table."', 2), ('      Any key stops the run."', '      Press any key to stop the run."', 4),
    ('for a line yet. Press Run."', 'for a line yet. Tap Run."'), ('Times do: press Time.', 'Times do: tap Time.'))
add('CipherLab4_Claude', ('"Up and Down move the message. Block: what gets mixed."', '"The up and down arrow keys scroll.  Tap Block to see what is mixed."'),
    ('"Left and Right change the block. The length is in the last."', '"Left and right arrow keys change the block.  The length is in the last."'),
    ('"No changes yet. Press Run."', '"No changes yet. Tap Run."', 2), ('"Too few sizes yet for an interval. Press Run."', '"Too few sizes yet for an interval. Tap Run."'),
    ('"No pair yet. Press Run."', '"No pair yet. Tap Run."'), ('      Any key stops it."', '      Press any key to stop it."', 2), (' ...   Any key stops."', ' ...   Press any key to stop."'),
    ('". Left, Right: the others."', '". Arrow keys: the others."'), ('Can you see where? Press Check."', 'Can you see where? Tap Check."'), ('after it was sealed. Press Check."', 'after it was sealed. Tap Check."'),
    ('"Seal the file first: press Seal."', '"Seal the file first: tap Seal."'), ('to check against. Press Seal first."', 'to check against. Tap Seal first."'), ('to check yet. Press Sign first."', 'to check yet. Tap Sign first."'),
    ('"Left and Right: the other blocks."', '"The left and right arrow keys show the other blocks."'), ('"Next, or the arrows: another change. New: another message,"', '"Next, or an arrow key: another change. New: another message,"'),
    ('"So one small P proves nothing. Press More, and see if it"', '"So one small P proves nothing. Tap More, and see if it"'), ('"Left and Right: the other pairs that were found."', '"The left and right arrow keys show the other pairs that were found."'),
    ('"Up and Down move the boxes that hold more than they show."', '"The up and down arrow keys move a box that shows only a part."'), ('"Press More, or try another message."', '"Tap More, or try another message."'),
    ('"Change One Letter: press Next twenty times and"', '"Change One Letter: tap Next twenty times and"'), ('"broken? Press More three times and look again."', '"broken? Tap More three times and look again."'),
    ('More data will tell: press More.', 'More data will tell: tap More.'))
add('CipherLab5_Claude', ('"Any key stops it."', '"Press any key to stop."'), ('"Up and Down scroll. "', '"The arrow keys scroll. "'),
    ('"Blue: the link. Red: the digits. Grey: end and filler. Up, Down."', '"Blue: link. Red: digits. Grey: filler. Up and down arrow keys scroll."'),
    ('"Check words: the remainder of a division. Left, Right: block."', '"Check words: a remainder. Left, right arrow keys: another block."'),
    ('"Left, Right: one word. Up, Down: ten words."', '"Left and right arrow keys move one word, up and down ten words."'), ('"Left, Right: the eight masks."', '"The left and right arrow keys show the eight masks."'),
    ('5 not read. Press Run again."', '5 not read. Tap Run again."'), ('What was done is kept. Press Run for more."', 'What was done is kept. Tap Run for more."'),
    ('"Python. New: another message or signing key. Up and Down"', '"Python. New: another message or key. The up and down arrow keys"'), ('"Up and Down scroll."', '"The up and down arrow keys scroll."', 2),
    ('"Left and Right: the other blocks. The page Damage and"', '"Left and right arrow keys: the other blocks. The page Damage and"'),
    ('"The word in yellow is the one described at the right. Left"', '"The word in yellow is the one described at the right. The left"'), ('"and Right move one word, Up and Down ten."', '"and right arrow keys move one word, up and down ten."'),
    ('"Left and Right: the eight masks. Check: PPL scores all"', '"Left and right arrow keys: the eight masks. Check: PPL scores all"'),
    ('"so one small P proves little. Press Run again, and see if it"', '"so one small P proves little. Tap Run again, and see if it"'), ('TEXTOUT_P("Enter: back"', 'TEXTOUT_P(IFTE(316-xr>=118,"Press Enter to go back.","Press Enter")'))
# the first page of a Math Lab says "Choose One Number ..." and shows one button, Start; PvsNPLab's page says "What to do: tap Start" already
for n in ('Collatz', 'Euclid', 'Goldbach', 'PerfectNumber', 'PrimeRace', 'PrimeSpiral', 'Riemann', 'TwinPrime'):
    add(n + 'Lab_Claude', ('"On every screen, Help explains what you are looking at."', '"Tap Start.  On every screen, Help explains what you are looking at."'))
for n in ('Logic', 'PiDigits'):
    add(n + 'Lab_Claude', ('"On each screen, Help explains what you are looking at."', '"Tap Start.  On each screen, Help explains what you are looking at."'))
add('FirstDigitLab_Claude', ('"On the results, Help explains what you are looking at."', '"Tap Start.  On the results, Help explains what you are looking at."'))
