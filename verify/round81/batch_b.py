#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""batch_b.py -- round 81, the third group: 12 programs with five to eight texts each that said "chance" or "share".

The table has the shape of make_round81.PROGRAMS (see batch_a.py).  The rooms, read in each program:
  AnovaLab   av_Tx(text, x, y, colour) is TEXTOUT_P with a width of 316 - x
  BayesLab, CoinLab, FishLab, GlassLab, RTMLab, RateLab, RegressLab   the line helper is TEXTOUT_P at x = 12, width 296
  BayesTree  a node's box runs from x = 8 to 312, its lines start at x = 18 and its rule ends at 302, so 284 pixels;
             the help lines start at x = 8 with no width, and the widest of them today is 300; the lines of the
             page of the 2 by 2 table start at x = 14 with no width, so 306 to the screen's edge
  CICatcher  cqPage draws each line at x = 12 with a width of 296
  EpiStats   es_ALine is TEXTOUT_P at x = 14, width 294; es_HelpPage draws at x = 12 with no width (308 to the edge)
  RankLab    rk_Ln is TEXTOUT_P at x = 8, width 304; rk_HPage draws at x = 10 with a width of 300, the "*" taken off
Where a line grew past its room, the words at its end moved to the next line, and the lines after it were turned so
that the paragraph has as many lines as before.
"""
from r81lib import title, stamp, q

SQ = '²'; AL = 'α'; H0 = 'H₀'; MU = 'μ'; MN = '−'; GE = '≥'
D1, D2 = '28 Nov 2026', '13 Dec 2026'

PROGRAMS = {
  'AnovaLab': ('AnovaLab_beta_ver01', 'AnovaLab_beta_ver02', 'first', [
    title('ANOVALAB', 'ver01', 'ver02', D1, D2),
    q('AnovaLab - beta ver01', 'AnovaLab - beta ver02'),
    q('  (share of SS between groups)', '  (proportion of SS between groups)'),
    q('subtracts the part chance alone would give.', 'subtracts the part that random variation alone would give.'),
    q('Many t-tests raise the chance of at least one false alarm; these', 'Many t-tests raise the probability of at least one false alarm;'),
    q('keep that chance at ', 'these keep that probability at '),
    q('keeps the chance of ANY false alarm in the family at ', 'keeps the probability of ANY false alarm in the family at '),
    q('Adjusted p: the chance that the LARGEST |t| of the', 'Adjusted p: the probability that the LARGEST |t| of the'),
    q(') cannot rule out chance.', ') cannot rule out random variation.'),
    q('): chance not ruled out.', '): random variation not ruled out.'),
  ], 'The one-way table says eta squared is the "proportion of SS between groups" where it said "share"; help pages '
     '3 and 5 say "the probability of at least one false alarm" and "the probability that the LARGEST |t|" where '
     'they said "the chance"; and help page 1 and the note under the interaction plot say "random variation" where '
     'they said "chance" ("cannot rule out random variation").',
  [('eta' + SQ + ' = 1.000  (proportion of SS between groups)', 1, 312),
   ('subtracts the part that random variation alone would give.', 1, 306),
   ('Many t-tests raise the probability of at least one false alarm;', 1, 306),
   ('these keep that probability at ' + AL + ' for the whole set (the family):', 1, 306),
   ('keeps the probability of ANY false alarm in the family at ' + AL + '.', 1, 306),
   ('Adjusted p: the probability that the LARGEST |t| of the', 1, 306),
   ('but p = 0.999 (n 1,000-9,999) cannot rule out random variation.', 1, 312),
   ('Here p = 0.999 (n 1,000-9,999): random variation not ruled out.', 1, 312)], []),

  'BayesLab': ('BayesLab_beta_ver01', 'BayesLab_beta_ver02', 'last', [
    title('BAYESLAB', 'ver01', 'ver02'), stamp('by', 'ver01', 'ver02'),
    ('TEXTOUT_P("Chance that", G2, 206, 170, 1, byGRAY, 112);', 'TEXTOUT_P("Probability that", G2, 206, 170, 1, byGRAY, 112);', 1),
    q('interval and these two chances.', 'interval and these two probabilities.'),
    q('the chance below the marker and the chance above.', 'the probability below the marker and the probability above.'),
    q('posterior.  Given the prior and the data, the chance is', 'posterior.  Given the prior and the data, the probability is'),
    q('own.  BayesLab gives the chance that p₁ < p₂ beside', 'own.  BayesLab gives the probability that p₁ < p₂ beside'),
    q('the chance that p₁ > p₂, and the bar under the chart', 'the probability that p₁ > p₂, and the bar under the chart'),
    q('the other tail, so a very small chance stays exact.', 'the other tail, so a very small probability stays exact.'),
    q('Drag the red marker to read the chance on each side.', 'Drag the red marker to read the probability on each side.'),
  ], 'The page of two proportions, the page of every number, the opening page and four help pages say "probability" '
     'where they said "chance" ("Probability that p1 < p2", "the probability below the marker and the probability '
     'above").',
  [('Probability that', 1, 112), ('interval and these two probabilities.', 1, 296),
   ('the probability below the marker and the probability above.', 1, 296),
   ('posterior.  Given the prior and the data, the probability is', 1, 296),
   ('own.  BayesLab gives the probability that p₁ < p₂ beside', 1, 296),
   ('the probability that p₁ > p₂, and the bar under the chart', 1, 296),
   ('the other tail, so a very small probability stays exact.', 1, 296),
   ('Drag the red marker to read the probability on each side.', 1, 292)], []),

  'BayesTree': ('BayesTree_beta_ver02', 'BayesTree_beta_ver03', 'first', [
    title('BAYESTREE', 'ver02', 'ver03'),
    q('The share of them who have it, ', 'The proportion of them who have it, '),
    q('Of the N people, the share who really have', 'Of the N people, the proportion who really have'),
    q('The share who do not have it.  Every false', 'The proportion who do not have it.  Every false'),
    q('the column: of the D+ people, the share who', 'the column: of the D+ people, the proportion who'),
    q('   (se+sp' + MN + '1; ROC height above chance)', '   (se+sp' + MN + '1; ROC height above the diagonal)'),
    q("Leaf bars: each leaf's share of N (a share below 1 % gets a short", "Leaf bars: each leaf's proportion of N (a proportion below 1 %"),
    q('bar on a log scale).', 'gets a short bar on a log scale).'),
  ], 'Four of the boxes that a tap on the tree opens, and help page 2, say "proportion" where they said "share"; and '
     'the page of the 2 by 2 table says that Youden\'s J is the "ROC height above the diagonal" where it said "above '
     'chance" (the diagonal of the ROC square is where a test that guesses at random lies).',
  [('The proportion of them who have it, < 0.001 (test 1\'s', 1, 284), ('Of the N people, the proportion who really have', 1, 284),
   ('The proportion who do not have it.  Every false', 1, 284), ('the column: of the D+ people, the proportion who', 1, 284),
   ('Youden J = ' + MN + '0.999   (se+sp' + MN + '1; ROC height above the diagonal)', 1, 306),
   ("Leaf bars: each leaf's proportion of N (a proportion below 1 %", 1, 300), ('gets a short bar on a log scale).', 1, 300)], []),

  'CICatcher': ('CICatcher_beta_ver01', 'CICatcher_beta_ver02', 'first', [
    title('CICATCHER', 'ver01', 'ver02'),
    q('The 95 % is the share of intervals the METHOD catches in the', 'The 95 % is the proportion of intervals the METHOD catches in'),
    q('long run, not a property of any one interval. Keep adding', 'the long run, not a property of any one interval. Keep adding'),
    ('"the truth 95 % of the time -- not \'a 95 % chance " + cqMuS + " is in"',
     '"the truth 95 % of the time -- not \'a 95 % probability that " + cqMuS + " is"', 1),
    q("THIS interval'.", "in THIS interval'."),
    q('value, so EVERY line grows, red lines turn blue and the share', 'value, so EVERY line grows, red lines turn blue and the'),
    q('caught rises. 99 % catches more, but its longer lines give a less', 'proportion caught rises. 99 % catches more, but its longer lines'),
    q('precise answer.', 'give a less precise answer.'),
    q('The level is the share of samples whose line holds its 90 %:', 'The level is the proportion of samples whose line holds its'),
    q("the 'all' rate at the top settles near it.", "90 %: the 'all' rate at the top settles near it."),
    q("RIGHT: 'We are 95 % confident the true share", "RIGHT: 'We are 95 % confident the true proportion"),
    q("WRONG: 'There is a 95 % chance the true share", "WRONG: 'There is a 95 % probability that the true"),
    q("is in this interval.' The share is fixed;", "proportion is in this interval.' The proportion is fixed;"),
  ], 'Help pages 1, 2, 5 and 6 say "the proportion of intervals the METHOD catches", "the proportion caught", "the '
     'proportion of samples" and "the true proportion" where they said "share", and the two wrong readings of an '
     'interval say "a 95 % probability that" where they said "a 95 % chance"; where a line grew, its last words '
     'moved to the next line.',
  [('The 95 % is the proportion of intervals the METHOD catches in', 1, 296),
   ('the long run, not a property of any one interval. Keep adding', 1, 296),
   ("the truth 95 % of the time -- not 'a 95 % probability that " + MU + ' is', 1, 296), ("in THIS interval'.", 1, 296),
   ('value, so EVERY line grows, red lines turn blue and the', 1, 296),
   ('proportion caught rises. 99 % catches more, but its longer lines', 1, 296), ('give a less precise answer.', 1, 296),
   ('The level is the proportion of samples whose line holds its', 1, 296), ("90 %: the 'all' rate at the top settles near it.", 1, 296),
   ("RIGHT: 'We are 95 % confident the true proportion", 1, 296), ("WRONG: 'There is a 95 % probability that the true", 1, 296),
   ("proportion is in this interval.' The proportion is fixed;", 1, 296)], []),

  'CoinLab': ('CoinLab_beta_ver02', 'CoinLab_beta_ver03', 'last', [
    title('COINLAB', 'ver02', 'ver03'), stamp('xq', 'ver02', 'ver03'),
    q('In 200 flips of a real coin, the chance of a run of 6 or', 'In 200 flips of a real coin, the probability of a run of 6 or'),
    q('Under the bars stands the exact chance that a real list has', 'Under the bars stands the exact probability that a real list has'),
    q('runs are rarer: with 50 flips the chance of a run of 6 or', 'runs are rarer: with 50 flips the probability of a run of 6 or'),
    q('The exact chance for ', 'The exact probability for '),
  ], 'The page of many lists and help pages 2 and 4 say "the exact probability" and "the probability of a run of 6 '
     'or more" where they said "the chance".  (The magazine Chance, in the reference to Hill, 1999, keeps its name.)',
  [('In 200 flips of a real coin, the probability of a run of 6 or', 1, 296),
   ('Under the bars stands the exact probability that a real list has', 1, 296),
   ('runs are rarer: with 50 flips the probability of a run of 6 or', 1, 296),
   ('The exact probability for 400 flips: 100.0%.', 1, 308)], []),

  'EpiStats': ('EpiStats_beta_ver01', 'EpiStats_beta_ver02', 'first', [
    title('EPISTATS', 'ver01', 'ver02'),
    q('EpiStats beta ver01 ═════', 'EpiStats beta ver02 ═════'),
    ('{"EpiStats beta ver01",', '{"EpiStats beta ver02",', 1),
    q('Agreement by chance pe = ', 'Expected agreement pe = '),
    q('Dotted line = chance: LR+ = LR- = 1.', 'Dotted line = random guessing: LR+ = LR- = 1.'),
    q('Measures agreement beyond chance.', 'Measures agreement beyond coincidence.'),
    q('Page 6, the mosaic: bar width = row share of', 'Page 6, the mosaic: bar width = row proportion'),
    q('N, tile height = row %.  Blue = more than', 'of N, tile height = row %.  Blue = more than'),
    q('(1,1); dotted = chance.', '(1,1); dotted = random guessing.'),
  ], 'As in AgreeLab, kappa\'s pe is the "Expected agreement" where it was the "Agreement by chance", and kappa '
     '"measures agreement beyond coincidence" (help page 7); the dotted line of the ROC square is "random guessing" '
     'where it was "chance" (the ROC page and help page 11); and help page 10 says "row proportion of N" where it '
     'said "row share".',
  [('Expected agreement pe = 100.0%', 1, 294), ('Dotted line = random guessing: LR+ = LR- = 1.', 1, 308),
   ('Measures agreement beyond coincidence.', 1, 308), ('Page 6, the mosaic: bar width = row proportion', 1, 308),
   ('of N, tile height = row %.  Blue = more than', 1, 308), ('(1,1); dotted = random guessing.', 1, 308)], []),

  'FishLab': ('FishLab_beta_ver03', 'FishLab_beta_ver04', 'last', [
    title('FISHLAB', 'ver03', 'ver04'), stamp('fj', 'ver03', 'ver04'),
    q('sample of the pond.  So the share of tagged fish in the net', 'sample of the pond.  So the proportion of tagged fish in the'),
    q('is about the share of tagged fish in the whole pond.', 'net is about the proportion of tagged fish in the whole pond.'),
    q('every fish has the same chance of being caught; tags do not', 'every fish is equally likely to be caught; tags do not'),
    q('The black dots show how many ponds the exact chances', 'The black dots show how many ponds the exact probabilities'),
    q('back the bands of the banded ducks they shot, and the share', 'back the bands of the banded ducks they shot, and the'),
    q('of bands returned told how many ducks there were.', 'proportion of bands returned told how many ducks there were.'),
    q("The rule's guesses: blue bars; the exact chances: dots.", "The rule's guesses: blue bars; the exact probabilities: dots."),
    q('The exact chance of a guess within 20%: ', 'The exact probability of a guess within 20%: '),
  ], 'The page of many ponds and help pages 2 to 5 say "the exact probabilities", "the proportion of tagged fish" and '
     '"every fish is equally likely to be caught" where they said "the exact chances", "the share of tagged fish" '
     'and "every fish has the same chance of being caught".',
  [('sample of the pond.  So the proportion of tagged fish in the', 1, 296),
   ('net is about the proportion of tagged fish in the whole pond.', 1, 296),
   ('every fish is equally likely to be caught; tags do not', 1, 296),
   ('The black dots show how many ponds the exact probabilities', 1, 296),
   ('back the bands of the banded ducks they shot, and the', 1, 296),
   ('proportion of bands returned told how many ducks there were.', 1, 296),
   ("The rule's guesses: blue bars; the exact probabilities: dots.", 1, 308),
   ('The exact probability of a guess within 20%: 100.0%.', 1, 308)], []),

  'GlassLab': ('GlassLab_beta_ver02', 'GlassLab_beta_ver03', 'last', [
    title('GLASSLAB', 'ver02', 'ver03'), stamp('gl', 'ver02', 'ver03'),
    q("The chance that the SD of the window's measurements is", "The probability that the SD of the window's measurements is"),
    q('Shares of comparisons that the rule calls the same.', 'Proportions of comparisons that the rule calls the same.'),
    q("Bumps' SD as a share of s: 0.001 to 10", "Bumps' SD as a multiple of s: 0.001 to 10"),
    q('not make it narrower, and the share can even rise (the', 'not make it narrower, and the proportion called the same can'),
    q('Handbook of Forensic Statistics, Section 18.4).', 'even rise (the Handbook of Forensic Statistics, Section 18.4).'),
    q('coincidence probability: the chance that glass from a window', 'coincidence probability: the probability that glass from a'),
    q('chosen at random would be called similar too (Aitken and', 'window chosen at random would be called similar too (Aitken'),
    q('Taroni, 2004, Section 4.7).', 'and Taroni, 2004, Section 4.7).'),
    q('LR = P(E | Hp) / P(E | Hd): P(E | Hp) is the chance of the', 'LR = P(E | Hp) / P(E | Hd): P(E | Hp) is the probability of the'),
    q('elements outside, smallest k, share at the red line} in', 'elements outside, smallest k, proportion at the red line} in'),
  ], 'The page of every number on the errors and help pages 5, 6, 7 and 9 say "probability" where they said "chance" '
     'and "proportion" where they said "share" (help page 5 now says which proportion: "the proportion called the '
     'same can even rise"); the form of the bumps\' width says "as a multiple of s", because the width may be up to '
     '10 times s.',
  [("The probability that the SD of the window's measurements is", 1, 296),
   ('Proportions of comparisons that the rule calls the same.', 1, 296),
   ('not make it narrower, and the proportion called the same can', 1, 296),
   ('even rise (the Handbook of Forensic Statistics, Section 18.4).', 1, 296),
   ('coincidence probability: the probability that glass from a', 1, 296),
   ('window chosen at random would be called similar too (Aitken', 1, 296), ('and Taroni, 2004, Section 4.7).', 1, 296),
   ('LR = P(E | Hp) / P(E | Hd): P(E | Hp) is the probability of the', 1, 296),
   ('elements outside, smallest k, proportion at the red line} in', 1, 296)], []),

  'RTMLab': ('RTMLab_beta_ver01', 'RTMLab_beta_ver02', 'last', [
    title('RTMLAB', 'ver01', 'ver02'), stamp('qk', 'ver01', 'ver02'),
    q('Share that is chance: ', 'Proportion that is luck: '),
    q('Share that is chance sets how much of the spread among the', 'Proportion that is luck sets how much of the spread among the'),
    q('In the long run a group keeps the share that is not chance', 'In the long run a group keeps the proportion that is not luck'),
    q('then let chance decide which half gets the program.  Both', 'then let a random draw decide which half gets the program.'),
    q('halves come back toward the average, and the program', 'Both halves come back toward the average, and the program'),
    q('share that is chance, the places picked, their average in', 'proportion that is luck, the places picked, their average in'),
    q('Two sliders set how much of every count is chance, and', 'Two sliders set how much of every count is luck, and'),
  ], 'The first slider is "Proportion that is luck" where it was "Share that is chance": luck is the word that help '
     'page 2 already gives to the part of a count that changes every year ("Every count is part level and part '
     'luck").  The opening page and help pages 2 and 4 follow, and help page 3 says "let a random draw decide which '
     'half gets the program" where it said "let chance decide".',
  [('Proportion that is luck: 100%', 1, 172), ('Proportion that is luck sets how much of the spread among the', 1, 296),
   ('In the long run a group keeps the proportion that is not luck', 1, 296),
   ('then let a random draw decide which half gets the program.', 1, 296),
   ('Both halves come back toward the average, and the program', 1, 296),
   ('proportion that is luck, the places picked, their average in', 1, 296),
   ('Two sliders set how much of every count is luck, and', 1, 292)], []),

  'RankLab': ('RankLab_beta_ver01', 'RankLab_beta_ver02', 'first', [
    title('RANKLAB', 'ver01', 'ver02', D1, D2),
    q('RankLab - rank tests, beta ver01', 'RankLab - rank tests, beta ver02'),
    q('Runs / mean = 1.00 (as many runs as chance gives)', 'Runs / mean = 1.00 (as many runs as a random order gives)'),
    q('sign is + or - with chance 1/2, 2^n patterns;', 'sign is + or - with probability 1/2, 2^n patterns;'),
    ('TOO MANY runs: the two kinds alternate more than chance does."', 'TOO MANY runs: the two kinds alternate too often to be random."', 1),
    ('), not the chance that"', '), not the probability"', 1),
    ('"*" + rkH0 + " is true.  p " + rkGE + " 0.05 means no evidence of a difference; it is not"',
     '"*that " + rkH0 + " is true.  p " + rkGE + " 0.05 means no evidence of a difference; it is"', 1),
    ('"*proof that there is none."', '"*not proof that there is none."', 1),
  ], 'The runs test\'s results say "as many runs as a random order gives" where they said "as chance gives", and its '
     'help page 7 says that with too many runs "the two kinds alternate too often to be random"; help page 3 says '
     '"with probability 1/2"; and help page 8 says that a p-value is "not the probability that H0 is true" where it '
     'said "not the chance".  ("Tied values share the average of the ranks" has the verb and stays.)',
  [('Runs / mean = 1.00 (as many runs as a random order gives)', 1, 304),
   ('sign is + or - with probability 1/2, 2^n patterns;', 1, 300),
   ('TOO MANY runs: the two kinds alternate too often to be random.', 1, 300),
   ('A p-value is P(a statistic this extreme | ' + H0 + '), not the probability', 1, 300),
   ('that ' + H0 + ' is true.  p ' + GE + ' 0.05 means no evidence of a difference; it is', 1, 300),
   ('not proof that there is none.', 1, 300)], []),

  'RateLab': ('RateLab_beta_ver01', 'RateLab_beta_ver02', 'last', [
    title('RATELAB', 'ver01', 'ver02'), stamp('qj', 'ver01', 'ver02'),
    ('DRAWMENU({"Reset", "", "Chance", "", "Help", "Menu"});', 'DRAWMENU({"Reset", "", "Towns", "", "Help", "Menu"});', 1),
    q('Chance opens the page of the 40 towns.', 'Towns opens the page of the 40 towns.'),
    q('RateLab help 3/4: Chance and small towns', 'RateLab help 3/4: Random variation and small towns'),
    q('Between the orange curves is where chance alone leaves', 'Between the orange curves is where random variation alone'),
    q('most towns.  The curves are wide on the left and narrow on', 'leaves most towns.  The curves are wide on the left and narrow'),
    q('the right.', 'on the right.'),
    ('"The five cities", "Chance and small towns", "Reset the cities"', '"The five cities", "40 towns, one true rate", "Reset the cities"', 1),
    q('A second page shows what chance does to the rates of', 'A second page shows what random variation does to the'),
    q('small towns.', 'rates of small towns.'),
  ], 'The soft key that opens the page of the 40 towns is "Towns" where it was "Chance" (the key that goes back is '
     '"Cities"), and the menu\'s second item is "40 towns, one true rate", the title of that page, where it was '
     '"Chance and small towns" (the same place in the menu).  Help page 3 is titled "Random variation and small '
     'towns", and it and the opening page say "random variation" where they said "chance".',
  [('Towns opens the page of the 40 towns.', 1, 296), ('RateLab help 3/4: Random variation and small towns', 2, 296),
   ('Between the orange curves is where random variation alone', 1, 296),
   ('leaves most towns.  The curves are wide on the left and narrow', 1, 296), ('on the right.', 1, 296),
   ('A second page shows what random variation does to the', 1, 292), ('rates of small towns.', 1, 292)], []),

  'RegressLab': ('RegressLab_beta_ver01', 'RegressLab_beta_ver02', 'last', [
    title('REGRESSLAB', 'ver01', 'ver02'), stamp('rg', 'ver01', 'ver02'),
    q('A degree earns its place when the chance above F is small.', 'A degree earns its place when the probability above F is small.'),
    q(" is the share of y's variation that the model explains.", " is the proportion of y's variation that the model explains."),
    q('Tails = every test, the chance below and the chance above', 'Tails = every test, with the probability below and above it'),
    q('top term.  When the chance above F is large, the new', 'top term.  When the probability above F is large, the new'),
    q('anything, and its p-value is the chance above F.', 'anything, and its p-value is the probability above F.'),
    q("because its share of single parents is far above any state's.", "because its proportion of single parents is far above any state's."),
    q('other tail, so a very small chance keeps its digits.', 'other tail, so a very small probability keeps its digits.'),
  ], 'The page of the degrees and help pages 2, 3, 4 and 6 say "the probability above F" and "a very small '
     'probability" where they said "the chance", and help pages 1 and 5 say "the proportion of y\'s variation" and '
     '"its proportion of single parents" where they said "share".',
  [('A degree earns its place when the probability above F is small.', 1, 296),
   ('R' + SQ + " is the proportion of y's variation that the model explains.", 1, 296),
   ('Tails = every test, with the probability below and above it', 1, 296),
   ('top term.  When the probability above F is large, the new', 1, 296),
   ('anything, and its p-value is the probability above F.', 1, 296),
   ("because its proportion of single parents is far above any state's.", 1, 296),
   ('other tail, so a very small probability keeps its digits.', 1, 296)], []),
}

# a soft key's label has about 53 pixels ("Towns" is 34 in the keys' font where "Chance" was 39); a CHOOSE item shows
# 30 characters; an INPUT form shows about 47 characters of a help line
CHARS = {'RateLab': [('40 towns, one true rate', 30), ('Towns', 6)],
         'GlassLab': [("Bumps' SD as a multiple of s: 0.001 to 10", 47)],
         'AnovaLab': [('AnovaLab - beta ver02', 38)]}

# texts that stay: the verb "to share", and the name of the magazine Chance
KEEP = {'CoinLab': ['Chance 12(3)', 'The difficulty of faking data.  Chance'],
        'RankLab': ['Tied values share the average of the ranks']}

# lines whose break moved inside a text that holds a variable, as the new file draws them and as the old file drew them
LINES = {'CICatcher': [("the truth 95 % of the time -- not 'a 95 % probability that " + MU + ' is',
                        "the truth 95 % of the time -- not 'a 95 % chance " + MU + ' is in')],
         'RankLab': [('that ' + H0 + ' is true.  p ' + GE + ' 0.05 means no evidence of a difference; it is',
                      H0 + ' is true.  p ' + GE + ' 0.05 means no evidence of a difference; it is not'),
                     ('not proof that there is none.', 'proof that there is none.')]}

WRAP = {n: 72 for n in ('BayesLab', 'CoinLab', 'FishLab', 'GlassLab', 'RTMLab', 'RateLab', 'RegressLab')}
