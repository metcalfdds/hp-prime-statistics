"""words_g.py: round 148, the lists that explained a button with an equals sign, and a few lines found after the first build."""
W = {}
W['BayesLab'] = [('"+ Success and + Failure, or the up and down arrows, add a case."', '"+ Success and + Failure, or up and down arrow keys, add a case."')]
W['CheckLab'] = [
 ('"Type = your own result.  Cases = five made-up results."', '"Tap Type for your own result, or Cases for five made-up ones."'),
 ('"Type = a value of your own table.  Cases = three misprints."', '"Tap Type for your own value, or Cases for three misprints."'),
]
W['ChiTable'] = [('would add to 0: lift = refused"', 'would add to 0, so it is refused"')]
W['DescribeLab'] = [
 ('"Table = the frequency table.  Histo = the histogram and"', '"Table shows the frequency table, Histo the histogram and"'),
 ('"the frequency polygon.  Ogive = the ogive, for reading"', '"the frequency polygon, Ogive the ogive, for reading"'),
 ('"percentiles.  Stats = the statistics, and their work."', '"percentiles, and Stats the statistics and their work."'),
 ('"Data = the Rossi data, your own list, or your own table."', '"Data has the Rossi data, your own list, or your own table."'),
]
W['FDAES'] = [('"  Table = numbers, Age = type t."', '"  Tap Table for numbers, Age for t."')]
W['FitCheck'] = [('Why = the Court\'s SD reasoning; " + fcX2S + " = the two-category test."', 'Why shows the Court\'s SD reasoning, and " + fcX2S + " the two-category test."')]
W['GlassLab'] = [
 ('"Window, Found = type the means; Width = type " + CHAR(955) + ";"', '"Window and Found let you type the means, and Width " + CHAR(955) + "."'),
 ('"Data = other windows, or measurements in two lists."', '"Data has other windows, or measurements in two lists."'),
]
W['LineupLab'] = [('luPgEnd("1/" + luF(swN, 0) + ", tap or key = next page, Esc = back")', 'luPgEnd("Page 1 of " + luF(swN, 0) + ".  Tap the screen for page 2.  Press Esc to go back.")')]
W['SampleLab'] = [
 ('"Draw = a new sample.  Size = N and n.  Order = the order"', '"Draw takes a new sample.  Size sets N and n.  Order: the order"'),
 ('"100 = 100 more samples, counted: a darker square was"', '"100 takes 100 more samples.  A darker square was"'),
 ('"Draw = a new assignment.  Size = how many subjects and"', '"Draw makes a new assignment.  Size: how many subjects and"'),
 ('"View = the men, or the re-runs.  Own = your own subjects."', '"View: the men, or the re-runs.  Own: your own subjects."'),
 ('"Model = the model and its numbers.  n = how many values."', '"Model sets the model and its numbers, and n how many values."'),
 ('"Store = into D1 to D9,', '"Store: into D1 to D9,'),
]


def add(name, *L): W.setdefault(name, []).extend(L)


add('BayesLab', ('"No data yet: press Data and"', '"No data yet: tap Data and"'))
add('BayesTree', ('"decimal, tap"', '"Tap for exact."'), ('"exact (CAS), tap"', '"exact: tap here"'), ('"tap for exact"', '"Tap for exact."'))
add('DamagesLab', ('Tap a bar.", 197', 'Tap a bar to read it.", 197'), ('". Tap the graph."', '". Tap the graph to read it."'),
    ('djRt("Up or down arrow key", 246, 24', 'djRt("Up or down arrow key", 246, 31'))
add('EyewitnessLab', ('"Press the down arrow key to lower the probability before it."', '"Press the down arrow key to lower the starting probability."'))
add('JuryLab', ('"Tap for math"', '"Tap here for math"'))
add('MatchLab', ('"Tap to explore"', '"Tap a claim to explore it"'))
add('RegressLab', ('(p = 0.1510): Model, tap depth."', '(p = 0.1510): tap Model, then depth."'))
add('SampleLab', ('SMP_X keeps the data.  Tap a bar."', 'SMP_X keeps them.  Tap a bar to read it."'))
add('SeriesLab', ('a program began.  Drag it."', 'a program began.  Drag it to move it."'))
