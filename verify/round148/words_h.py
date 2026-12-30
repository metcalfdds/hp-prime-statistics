"""words_h.py: round 148, what the pictures of the screens showed after the first build: a main screen that had sliders or a picture to turn
and did not say so, "+ or -" without the word key, and the last lines of the form "Enter: menu"."""
W = {}


def add(name, *L): W.setdefault(name, []).extend(L)


BACK = '"Tap the screen or press any key to go back."'
# ---- the word key, and whole sentences
add('AgreeLab', ('"Tap a tile, then press + or − to change it.  Drag to move a count."', '"Tap a tile, then press the + or − key.  Drag to move a count."'),
    ('"Cleared.  Tap a tile.  Then press +, or tap it again to type a count."', '"Cleared.  Tap a tile.  Press the + key, or tap it to type a count."'),
    ('"Tap the plot to read a point.  Press + or − for another pair."', '"Tap the plot to read a point.  The + and − keys show another pair."'),
    ('"Tap a tile.  Then press + to add 1, or tap it again to type a count."', '"Tap a tile.  Press the + key to add 1, or tap it to type a count."'))
add('AnovaLab', ('"Pairs page: tap a tab, or press + or −, for a method.  Tap a pair."', '"Pairs page: a tab, or the + or − key, picks a method.  Tap a pair."'),
    ('"The arrow keys, + and −, and Enter can do all that a tap does."', '"The arrow keys, the + and − keys and Enter can do all a tap does."'))
add('BayesTree', ('"Arrow keys: left and right change spec, up and down sens. + and"', '"Left and right arrow keys change spec, up and down sens.  + and"'))
add('BetaDistLab', ('"Tap or press a key to return."', BACK), ('"Before rounding, t = a + b. Tap or press a key to return."', '"Before rounding, t = a + b.  Tap or press any key to go back."'),
    ('"11/11   Tap or press a key to return."', '"Page 11 of 11.  Tap the screen or press any key to go back."'),
    ('bdF(hgI, 0) + "/11   Tap or press a key to continue. Esc goes back."', '"Page " + bdF(hgI, 0) + " of 11.  Tap for the next page.  Press Esc to go back."'))
add('BloodLab', ('"Tap or press a key to return."', BACK))
add('BurrLab', ('"Press + or − for a linear or log x-axis, or tap the screen to go back."', '"Press the + or − key for a linear or log x-axis.  Tap to go back."'))
add('CentralLimit', ('"Its mean goes in the lower graph. Tap or press a key to skip."', '"Its mean goes in the lower graph. Tap the screen to skip ahead."'),
    ('"n− n+ (or − +): change n (1, 4, 16, 64, 100), new samples."', '"n− and n+, or the − and + keys, change n (1, 4, 16, 64, 100)."'))
add('ChiTable', ('"Mosaic: Morph (or +) changes the observed counts, step by"', '"Mosaic: Morph or the + key moves the observed counts, step by"'))
add('DNAMixLR', ('"Tap a bar for its numbers, or press + for a waterfall plot."', '"Tap a bar for its numbers.  Press the + key for a waterfall plot."'),
    ('"Tap a bar for its numbers, or press + for the plain bars."', '"Tap a bar for its numbers.  Press the + key for the plain bars."'),
    ('"Press +, or tap the title, for the waterfall plot."', '"Press the + key, or tap the title, for the waterfall plot."'),
    ('"LOCUS PAGE: tap the boxes, or press +, for Hp or Hd:"', '"LOCUS PAGE: tap the boxes, or press the + key, for Hp or Hd:"'),
    ('"supply.  Arrow keys: another locus.  The − key: the formula."', '"supply.  The arrow keys change the locus; the − key, the formula."'),
    ('"Tap here for the picture.  Arrow keys: another locus."', '"Tap here for the picture.  An arrow key shows another locus."'),
    ('"Tap here for the formula.  Arrow keys: another locus."', '"Tap here for the formula.  An arrow key shows another locus."'),
    ('"Enter: more", G1, 254, 206', '"Press Enter for more.", G1, 216, 206'))
add('DamagesLab', ('"Tap or press a key to return."', BACK))
add('DescribeLab', ('".  Press + or − for another width."', '".  Press the + or − key for another width."'),
    ('"Same data, different pictures: press + and " + dscMn + " and watch"', '"Same data, different pictures: press the + and " + dscMn + " keys and watch"'))
add('EpiStats', ('"Drag to change the prevalence.  Press + or − for another page."', '"Drag to change the prevalence.  The + and − keys turn the page."'))
add('ErrorRate', ('"Press + or − to change n.  Press any other key to go back."', '"Press the + or − key to change n, or any other key to go back."'),
    ('"Left and right arrow keys: the rate.  Up, down, + and −: n."', '"Left and right arrow keys change the rate; up, down, + and −, n."'))
add('EyewitnessLab', ('"Tap or press a key to return."', BACK), ('"Tap or press a key to begin."', '"Press any key or tap the screen to start."'))
add('JuryLab', ('"Tap or press a key to return."', BACK), ('"Tap or press a key to see the numbers."', '"Tap the screen or press any key to see the numbers."'))
add('MatchLab', ('"Tap or press a key to return."', BACK, 3))
add('MeasureLab', ('"Drag the two sliders.  Noise shows what a poor measure costs."', '"Drag the two sliders.  Tap Noise to see what a poor measure costs."'))
add('NetLab', ('"With the keys: left and right pick a box; up and down, a state."', '"The left and right arrow keys pick a box; up and down, a state."'))
add('NetworkLab', ('"Tap two people for a tie.  Tap empty space for a person."', '"Tap two people to tie them.  Tap an empty place to add a person."'),
    ('"Every tie was removed.  Tap two people for a tie."', '"Every tie was removed.  Tap two people to tie them."'),
    ('" and a second person for a tie."', '" and a second person to tie them."'))
add('PowerViz', ('"+ and − step α through those values.  0 redraws the plot to fit."', '"The + and − keys step α through those values.  0 redraws the plot."'))
add('ProfileLab', ('pfHint("Drag θ, or press an arrow key.", ', 'pfHint("Drag the red dot to change θ.", '))
add('RRLab', ('"Drag a slider: the same 200 people, with a new setting."', '"Drag a slider to ask the same 200 people with a new setting."'))
add('RankLab', ('"The 5th button (or −) switches Rising and Falling.  Choose the"', '"The 5th button (or the − key) switches Rising and Falling.  Set the"'))
add('RegressLab', ('"Galileo\'s ramp.  Press + to add a"; rgNot2 := "term; Model tests each degree."', '"Galileo\'s ramp.  Press the + key for"; rgNot2 := "another term.  Tap Model for tests."', 2),
    ('"HP\'s example, with HP\'s fit.  Model"', '"HP\'s example, with HP\'s fit.  Tap"'), ('"shows which terms earn their place."', '"Model: which terms earn a place?"'))
add('ScatterLab', ('"Point 1 is selected.  Press + or − to pick another."', '"Point 1 is selected.  Press the + or − key to pick another."'),
    ('"No point is selected.  Press + or − to pick one."', '"No point is selected.  Press the + or − key to pick one."'),
    ('"+ and − pick a point, and the arrow keys move it one tick."', '"The + and − keys pick a point; the arrow keys move it one tick."'))
add('StatDist', ('"+ and − zoom.  0 redraws the plot to fit."', '"The + and − keys zoom, and the 0 key fits the plot again."'))
add('StudRange', ('"Arrow keys: q and α.  + and −: k.  0: q crit."', '"Arrow keys change q and α; + and − change k."', 2))
add('TestChooser', ('"Tap a test twice for its details.  Press + for its row, − for its column."', '"Tap a test twice for details.  The + key shows its row, − its column."'),
    ('"  Tap a row name or a column heading to highlight it (or press +"', '"  Tap a row name or a column heading to highlight it (or the + key"'))
# ---- a main screen says what can be dragged or tapped
add('BiNorm3D', ('"Shots, or a tap on"', '"Tap Shots or the plot"'), ('"the plot: 50 more"', '"to fire 50 shots."'))
add('GraphLab', ('"Burglaries in a made-up city, last year and this year."', '"Burglaries in a made-up city.  Drag the green sliders."'),
    ('"The pictures are scaled by their height."', '"The pictures are scaled by their height.  Drag the green slider."'),
    ('"The pictures are scaled by their area."', '"The pictures are scaled by their area.  Drag the green slider."'))
add('RTMLab', ('"Across: crimes in year 1.  Up: crimes in year 2."', '"Across: crimes in year 1.  Up: crimes in year 2.  Drag the sliders."'))
add('StudRange', ('"Tap the q crit box to set q obs to q crit."', '"Tap the q crit box, or press 0: q obs = q crit."', 2),
    ('any key or tap = next, Esc = menu"', 'Tap the screen for the next page.  Press Esc for the menu."', 5))
add('StatDist', ('"Press Enter for options: numbers page, Formula page, CDF,"', '"Press Enter for options: numbers, Formula page, CDF,"'))
