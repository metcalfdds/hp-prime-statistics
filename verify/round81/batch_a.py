#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""batch_a.py -- round 81, the second group: 17 programs with one to four texts each that said "chance" or "share".

The table has the shape of make_round81.PROGRAMS:
  name: (old file, new file, where the header's entry goes, [(old, new, count)], what the entry says,
         FIT [(a new line at its widest, font, pixels of room)], BOX [the text of a changed message box])
The room of each place was read in the program: a line helper (bnLn, zfLn, gqLn, dscLn, dzLn, zqLn, zjLn, jqLn, tdLn,
slHT, rs_Ln) is TEXTOUT_P at x = 12 with a width of 296; a TEXTOUT_P with a width argument has that width; one with
none runs to the screen's edge, 320 - x.  FDAES is not here: its one text with the word has the verb ("the methods
share root transparency"), which stays, so FDAES keeps its version.
"""
from r81lib import title, stamp, q, para

CHI2 = 'χ²'; SQ = '²'; H0 = 'H₀'; Z0 = 'z₀'; PM = '±'; AL = 'α'
D1, D2 = '28 Nov 2026', '13 Dec 2026'

PROGRAMS = {
  'BiNorm3D': ('BiNorm3D_beta_ver02', 'BiNorm3D_beta_ver03', 'first', [
    title('BINORM3D', 'ver02', 'ver03'),
    q('Share of all (x, y)', 'Proportion of all (x, y)'),
    q(' with 2 df, so the share inside', ' with 2 df, so the proportion inside'),
  ], 'The legend beside the surface and help page 2 say "the proportion" of the (x, y) pairs inside an ellipse where '
     'they said "the share".',
  [('Proportion of all (x, y)', 1, 118), ('Q is ' + CHI2 + ' with 2 df, so the proportion inside', 1, 296)], []),

  'CentralLimit': ('CentralLimit_beta_ver01', 'CentralLimit_beta_ver02', 'first', [
    title('CENTRALLIMIT', 'ver01', 'ver02'),
    ('tdS3 := "share = " + cltCm', 'tdS3 := "proportion = " + cltCm', 1),
    q('Chance of success on each try, between 0 and 1', 'Probability of success per try, between 0 and 1'),
    q('  share of the total.', '  proportion of the total.'),
  ], 'The box that a held bar opens says "proportion = " where it said "share = ", help page 2 says "its range, count '
     'and proportion of the total", and the form of the geometric population says "Probability of success per try" '
     'where it said "Chance of success on each try".',
  [('proportion = 100.0% of 3,000', 1, 145), ('  proportion of the total.', 1, 312)], []),

  'ChiTable': ('ChiTable_beta_ver01', 'ChiTable_beta_ver02', 'first', [
    title('CHITABLE', 'ver01', 'ver02'),
    q('the chance of top-left count a, totals fixed.', 'the probability of top-left count a, totals fixed.'),
    q('p adds up the chances of every table no more likely than yours.',
      'p adds the probabilities of all tables no more likely than yours.'),
  ], 'The page of the exact test says "the probability of top-left count a", and help page 6 says "p adds the '
     'probabilities of all tables no more likely than yours", where they said "the chance" and "the chances".',
  [('the probability of top-left count a, totals fixed.', 1, 296),
   ('p adds the probabilities of all tables no more likely than yours.', 1, 296)], []),

  'ConfoundLab': ('ConfoundLab_beta_ver01', 'ConfoundLab_beta_ver02', 'last', [
    title('CONFOUNDLAB', 'ver01', 'ver02'), stamp('zf', 'ver01', 'ver02'),
    q('State by state, illiteracy and the share of people born', 'State by state, illiteracy and the proportion of people born'),
  ], 'Help page 4, on Robinson\'s states, says "the proportion of people born abroad" where it said "the share".',
  [('State by state, illiteracy and the proportion of people born', 1, 296)], []),

  'CorrLab': ('CorrLab_beta_ver02', 'CorrLab_beta_ver03', 'last', [
    title('CORRLAB', 'ver02', 'ver03'), stamp('gq', 'ver02', 'ver03'),
    q('r times r, called r squared, is the share of the spread in y', 'r times r, called r squared, is the proportion of the spread in y'),
  ], 'Help page 2 says that r squared is "the proportion of the spread in y that the line accounts for" where it said "the share".',
  [('r times r, called r squared, is the proportion of the spread in y', 1, 296)], []),

  'DNAMixLR': ('DNAMixLR_beta_ver02', 'DNAMixLR_beta_ver03', 'first', [
    title('DNAMIXLR', 'ver02', 'ver03'),
    q("P(E|H): the chance that the x unknowns' 2x alleles (two each,", "P(E|H): the probability that the x unknowns' 2x alleles (two each,"),
    # found while the round's forms were looked at on the Virtual Calculator: two help lines of DNAMixLR's forms, 58
    # characters each, are 387 and 359 pixels at font 3, the font of a form's help line, on a screen of 320
    q('How many DIFFERENT alleles the mixed profile shows: 2 to 8', 'DIFFERENT alleles in the mixed profile: 2 to 8'),
    q('0 = product rule; 0.01 typical; 0.03 conservative (NRC II)', '0 = product rule; 0.01 usual; 0.03 conservative'),
  ], 'Help page 1 says "P(E|H): the probability that" where it said "the chance that".  ("People in the same '
     'subpopulation share ancestry", on help page 2, has the verb and stays.)  Two help lines of the forms are shorter, '
     'because each was wider than the screen: "DIFFERENT alleles in the mixed profile: 2 to 8" (it began "How many" and '
     'said "the mixed profile shows"), and "0 = product rule; 0.01 usual; 0.03 conservative" (it said "typical" and '
     'ended "(NRC II)"; help page 2 names the NRC II report and has the same words, "0.01 is usual, 0.03 conservative").',
  [("P(E|H): the probability that the x unknowns' 2x alleles (two each,", 1, 308)], []),

  'DescribeLab': ('DescribeLab_beta_ver01', 'DescribeLab_beta_ver02', 'last', [
    title('DESCRIBELAB', 'ver01', 'ver02'), stamp('dsc', 'ver01', 'ver02'),
    q('% is f as a share of n.  Cum f counts the values in this', '% is f as a percent of n.  Cum f counts the values in this'),
    q('class and in every class below it, and Cum % is that share', 'class and in every class below it, and Cum % is that count'),
    q("of n, so the last row's is 100%.", "as a percent of n, so the last row's is 100%."),
  ], 'The help page on the frequency table says that % is f "as a percent of n" and that Cum % is the count "as a '
     'percent of n", where it said "as a share of n" and "that share of n".',
  [('% is f as a percent of n.  Cum f counts the values in this', 1, 296),
   ('class and in every class below it, and Cum % is that count', 1, 296),
   ("as a percent of n, so the last row's is 100%.", 1, 296)], []),

  'DiceLab': ('DiceLab_beta_ver02', 'DiceLab_beta_ver03', 'last', [
    title('DICELAB', 'ver02', 'ver03'), stamp('dz', 'ver02', 'ver03'),
    q('The p-value is the chance that a fair die would give a', 'The p-value is the probability that a fair die would give a'),
    q("The share of loaded dice caught is the rule's power.  It", "The proportion of loaded dice caught is the rule's power.  It"),
  ], 'Two help pages say "the p-value is the probability that a fair die would give" and "the proportion of loaded '
     'dice caught" where they said "the chance" and "the share".  (The magazine Chance, in the reference to Labby, '
     '2009, keeps its name.)',
  [('The p-value is the probability that a fair die would give a', 1, 296),
   ("The proportion of loaded dice caught is the rule's power.  It", 1, 296)], []),

  'GaltonBoard': ('GaltonBoard_beta_ver01', 'GaltonBoard_beta_ver02', 'first', [
    title('GALTONBOARD', 'ver01', 'ver02'),
    q('one ball: at every peg R (right, chance p) or L', 'one ball: at every peg R (right, probability p) or L'),
    ('"Chance of a right bounce", {"p:"}', '"Probability of a right bounce", {"p:"}', 1),
    ('    "Chance of a right bounce p",\n', '    "Right-bounce probability p",\n', 1),
  ], 'The menu\'s seventh item is "Right-bounce probability p" where it was "Chance of a right bounce p" (the same '
     'place in the menu), its form is titled "Probability of a right bounce", and the line under a single ball says '
     '"(right, probability p)".',
  [('one ball: at every peg R (right, probability p) or L', 1, 316)], []),

  'MeasureLab': ('MeasureLab_beta_ver01', 'MeasureLab_beta_ver02', 'last', [
    title('MEASURELAB', 'ver01', 'ver02'), stamp('zq', 'ver01', 'ver02'),
    q('Reliability, here, is the share of the spread of a measured', 'Reliability, here, is the proportion of the spread of a measured'),
  ], 'Help page 3 says that reliability is "the proportion of the spread of a measured score that is true score" where '
     'it said "the share".',
  [('Reliability, here, is the proportion of the spread of a measured', 1, 296)], []),

  'NetworkLab': ('NetworkLab_beta_ver01', 'NetworkLab_beta_ver02', 'last', [
    title('NETWORKLAB', 'ver01', 'ver02'), stamp('zj', 'ver01', 'ver02'),
    q('percent is the share of all the pairs of other people for', 'percent is the proportion of all the pairs of other people for'),
  ], 'Help page 2 says that the go-between\'s percent is "the proportion of all the pairs of other people" where it said '
     '"the share".',
  [('percent is the proportion of all the pairs of other people for', 1, 296)], []),

  'ResampLab': ('ResampLab_beta_ver01', 'ResampLab_beta_ver02', 'first', [
    title('RESAMPLAB', 'ver01', 'ver02', D1, D2),
    q('(C) 2026 Roger D. Metcalf; beta ver01 28 Nov 2026', '(C) 2026 Roger D. Metcalf; beta ver02 13 Dec 2026'),
    q('share = (below + half the ties)/B = ', 'proportion = (below + ties/2)/B = '),
    q(' = the normal quantile of the share = ', ' = the normal quantile of the proportion = '),
    ('how often would chance alone give a difference as big as the one we saw?"',
     'how often would random shuffling alone give a difference as big as the one we saw?"', 1),
  ], 'Help page 1 asks "how often would random shuffling alone give a difference as big as the one we saw?" where it '
     'said "chance alone", and the page on BCa says "proportion = (below + ties/2)/B" and "the normal quantile of the '
     'proportion" where it said "share" (ties/2 is half the ties; each paragraph takes as many lines as before).',
  [('(C) 2026 Roger D. Metcalf; beta ver02 13 Dec 2026', 1, 296),
   ('did not matter (' + H0 + '), how often would random', 1, 296), ('shuffling alone give a difference as big as', 1, 296),
   ('the one we saw?', 1, 296), ('proportion = (below + ties/2)/B = 1.0000', 1, 296),
   (Z0 + ' = the normal quantile of the proportion =', 1, 296)], []),

  'ScatterLab': ('ScatterLab_beta_ver01', 'ScatterLab_beta_ver02', 'first', [
    title('SCATTERLAB', 'ver01', 'ver02'),
    q(', the share explained', ', the proportion explained'),
    q(' = 1 - SSE / SST: the share of the variation in y that the line', ' = 1 - SSE / SST: the proportion of the variation in y that the'),
    ('"accounts for.  r" + slSQ + " = 0.64 means 64% explained and 36% left over"',
     '"line accounts for.  r" + slSQ + " = 0.64 means 64% explained and 36% left"', 1),
    q('in the residuals.  (It is also r times r.)', 'over in the residuals.  (It is also r times r.)'),
    q('line brings it down to SSE; the drop, as a share of SST, is r', 'line brings it down to SSE; the drop, as a proportion of SST, is r'),
  ], 'Help page 2 is titled "r squared, the proportion explained" and says "the proportion of the variation in y" and '
     '"as a proportion of SST" where it said "share"; two words moved to the next line so that each line stays inside '
     'the page.',
  [('ScatterLab help 2/7: r' + SQ + ', the proportion explained', 2, 296),
   ('r' + SQ + ' = 1 - SSE / SST: the proportion of the variation in y that the', 1, 296),
   ('line accounts for.  r' + SQ + ' = 0.64 means 64% explained and 36% left', 1, 296),
   ('over in the residuals.  (It is also r times r.)', 1, 296),
   ('line brings it down to SSE; the drop, as a proportion of SST, is r' + SQ + '.', 1, 296)], []),

  'SeriesLab': ('SeriesLab_beta_ver01', 'SeriesLab_beta_ver02', 'last', [
    title('SERIESLAB', 'ver01', 'ver02'), stamp('jq', 'ver01', 'ver02'),
    q("on it, because every month's count has some chance in it.", "on it, because every month's count is partly random."),
  ], 'Help page 2 says that the jump is not exactly on the truth "because every month\'s count is partly random" '
     'where it said "has some chance in it".',
  [("on it, because every month's count is partly random.", 1, 296)], []),

  'StudRange': ('StudRange_beta_ver01', 'StudRange_beta_ver02', 'first', [
    title('STUDRANGE', 'ver01', 'ver02'),
    ('"smallest), so q > q crit has chance ' + AL + ' for the",\n     "whole family of pairs."}',
     '"smallest), so q > q crit has probability ' + AL + '",\n     "for the whole family of pairs."}', 1),
  ], 'Help page 3 says "q > q crit has probability alpha for the whole family of pairs" where it said "has chance '
     'alpha"; "for the" moved to the next line.',
  [('smallest), so q > q crit has probability ' + AL, 3, 308), ('for the whole family of pairs.', 3, 308)], []),

  'SurvLab': ('SurvLab_beta_ver01', 'SurvLab_beta_ver02', 'first', [
    title('SURVLAB', 'ver01', 'ver02', D1, D2),
    q('beta ver01, 28 Nov 2026.  Help is in the menu.', 'beta ver02, 13 Dec 2026.  Help is in the menu.'),
    q('n(t)/n(0): the share still at risk at t', 'n(t)/n(0): the proportion still at risk at t'),
  ], 'A tap on the lower panel of the test\'s third page says "n(t)/n(0): the proportion still at risk at t" where it '
     'said "the share".  ("The two groups share one survival curve" has the verb and stays.)',
  [('n(t)/n(0): the proportion still at risk at t', 1, 314)], []),

  'TDist3D': ('TDist3D_beta_ver01', 'TDist3D_beta_ver02', 'first', [
    title('TDIST3D', 'ver01', 'ver02'),
    q('2: P(|t| > 2), the chance of a value past 2 in either', '2: P(|t| > 2), the probability of a value past 2 in either'),
    q('its t crit (2.5 %) and the chance beyond ', 'its t crit (2.5 %) and the probability beyond '),
  ], 'The opening page and help page 3 say "the probability beyond +/-2" and "the probability of a value past 2 in '
     'either direction" where they said "the chance".',
  [('beyond ' + PM + '2: P(|t| > 2), the probability of a value past 2 in either', 1, 296),
   ('its t crit (2.5 %) and the probability beyond ' + PM + '2.', 1, 292)], []),
}

# a count of characters is the room: an INPUT form shows about 47 characters of a help line (Lessons Learned section
# 4; in the calculator's 14-pixel font the new line is 300 pixels and the old one was 305); a CHOOSE item shows 30;
# an INPUT form's title of 29 characters is shorter than the titles of 31 to 34 that the main set already has
# (StatDist, EpiStats, DNAMixLR)
CHARS = {'CentralLimit': [('Probability of success per try, between 0 and 1', 47)],
         'DNAMixLR': [('DIFFERENT alleles in the mixed profile: 2 to 8', 49), ('0 = product rule; 0.01 usual; 0.03 conservative', 49)],
         'GaltonBoard': [('Right-bounce probability p', 30), ('Probability of a right bounce', 34)]}

# texts that stay: the verb "to share", and the name of the magazine Chance
KEEP = {'CentralLimit': ['Both panels share ONE x-axis'],
        'DNAMixLR': ['people in the same subpopulation share'],
        'DiceLab': ['Chance 22(4)'],
        'FDAES': ['the methods share root transparency'],
        'SurvLab': ['if both groups share one curve', 'the two groups share one survival curve']}

# ResampLab breaks its paragraphs into lines of at most 45 characters itself (rs_Para), so the lines that the new
# file draws are paired here with the lines that the old file drew, at the same places
_o = para('A permutation test asks: if the group labels did not matter (' + H0 + '), how often would chance alone give a difference as big as the one we saw?')
_n = para('A permutation test asks: if the group labels did not matter (' + H0 + '), how often would random shuffling alone give a difference as big as the one we saw?')
assert len(_o) == len(_n) == 4, (_o, _n)
LINES = {'ResampLab': [(b, a) for a, b in zip(_o, _n) if a != b]
                      + [(' = the normal quantile of the proportion =', ' = the normal quantile of the share =')]}

# the newer programs' headers are 72 characters wide
WRAP = {n: 72 for n in ('ConfoundLab', 'CorrLab', 'DescribeLab', 'DiceLab', 'MeasureLab', 'NetworkLab', 'SeriesLab')}
