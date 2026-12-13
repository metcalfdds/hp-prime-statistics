#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""rules.py -- round 81: what draft.py needs to know about each program of the later groups.

  META      name: (NAME of the title line, old version, new version, where the header's entry goes, the tag of the
                   opening page's version line or None, what the entry says[, (old date, new date) of the title line])
  RULES     name: [(pattern, new words)], the program's own phrases, applied before the general rules
  PROTECT   name: [phrases that stay: the verb "to share", the magazine Chance]
  OVERRIDE  name: {an old line: its new line, written by hand}
  EXTRA     name: [(old, new, count)], replacements written by hand: texts that hold a variable, menu items, form
                   lines, soft keys, and lines without the word that take words from the line before
  EXTRAFIT  name: [(a hand-made line at its widest, font, pixels of room)]
  BOX       name: [the text of a changed message box, at its widest]
  CHARS     name: [(a text whose room is a count of characters, the count)]
  KEEP      name: [texts that stay and that the check allows]
  RETURNED  name: [the line that the program returns, at its widest: at most five lines in the Program Catalog's box]
  REFLOW    name: True for a program that breaks its paragraphs into lines itself
  WRAP      name: the width of the header's lines (108 unless named)
"""
MN = '−'; SQ = '²'; H0 = 'H₀'; TM = '×'
D1, D2 = '28 Nov 2026', '13 Dec 2026'
BATCH_TITLE = {'c': 'the fourth group: 12 programs with ten to twenty texts each that said "chance" or "share".',
               'd': 'the fifth group: NetLab and ProfileLab, with about forty texts each that said "chance" or "share".'}
META, RULES, PROTECT, OVERRIDE, EXTRA, EXTRAFIT = {}, {}, {}, {}, {}, {}
BOX, CHARS, KEEP, LINES, WRAP, RETURNED, REFLOW = {}, {}, {}, {}, {}, {}, {}

# ---------------------------------------------------------------------------------------------------------- IDLab
META['IDLab'] = ('IDLAB', 'ver02', 'ver03', 'last', 'id',
    'Every page and help page says "the probability" where it said "the chance" (the probability that it is him, the '
    'probability of the evidence, the probability of male), the page of the fractures says "its probability is the '
    'proportion with one" where it said "its chance is the share with one", and the line that IDLab returns says "it is '
    'him with probability" where it said "the chance that it is him is", which keeps the line in five lines of the '
    'Program Catalog\'s box.')
WRAP['IDLab'] = 72
OVERRIDE['IDLab'] = {
    'else, its chance is the share with one, so LR = number/with one.': 'probability is the proportion with one: LR = number/with one.'}
EXTRA['IDLab'] = [
    ('"A healed fracture is certain if it is him; if it is someone"', '"A healed fracture is certain if it is him; if it is someone else, its"', 1),
    ('", the chance that it is him: "', '", the probability that it is him: "', 1),
    ('"If it is him, the chance of male is 427/432 = "', '"If it is him, the probability of male is 427/432 = "', 1),
    ('"The chance that it is him: "', '"The probability that it is him: "', 1),
    ('", the chance that it is him is "', '", it is him with probability "', 1)]
EXTRAFIT['IDLab'] = [
    ('A healed fracture is certain if it is him; if it is someone else, its', 1, 296),
    ('If he is 1 of 105,847, the probability that it is him: 99.9999%', 1, 308),
    ('If it is him, the probability of male is 427/432 = 0.9884.', 1, 296),
    ('The probability that it is him: 99.9999%', 1, 308)]
RETURNED['IDLab'] = ['IDLab: LR 999 million from 10 of 10; with N = 1,000,000,000, it is him with probability over 99.9%; see ID_VALS',
                     'IDLab: LR 9.99E' + MN + '200 from 10 of 10; with N = 1,000,000,000, it is him with probability under 0.1%; see ID_VALS']

# ---------------------------------------------------------------------------------------------------------- LRLab
PROTECT['LRLab'] = ['people share the']
META['LRLab'] = ('LRLAB', 'ver03', 'ver04', 'last', 'lr',
    'Every page and help page says "the probability" where it said "the chance" (P(E | Hd) is the probability of the '
    'type if Hd is true, not the probability that Hd is true; odds compare two probabilities), and the two forms are '
    'titled "If Hp: the probability of the type" and "If Hd: the probability of the type".  ("1% of 10,000 people share '
    'the type" has the verb and stays.)')
WRAP['LRLab'] = 72
KEEP['LRLab'] = ['people share the']
EXTRA['LRLab'] = [('"If Hp: the chance of the type"', '"If Hp: the probability of the type"', 1),
                  ('"If Hd: the chance of the type"', '"If Hd: the probability of the type"', 1)]
# an INPUT form's title of 34 characters: the main set has had one of 34 since DNAMixLR ("Hp (prosecution): who contributed?")
CHARS['LRLab'] = [('If Hp: the probability of the type', 34), ('If Hd: the probability of the type', 34)]

# ------------------------------------------------------------------------------------------------------ LineupLab
META['LineupLab'] = ('LINEUPLAB', 'ver02', 'ver03', 'last', 'lu',
    'Every page, form and help page says "proportion" where it said "share" (the proportion who chose the culprit, the '
    'proportion right, the proportion of guilty suspects); the menu\'s item is "Type a percent, from 1 to 99%"; and help '
    'page 6 says that a point that rests on few witnesses "can move far at random" where it said "by chance".')
WRAP['LineupLab'] = 72
RULES['LineupLab'] = [(r'can move far by chance,', 'can move far at random,')]
OVERRIDE['LineupLab'] = {
    'Guilty (soft key 4), or Up and Down, sets that share, p.  Then': 'Guilty (soft key 4), or Up and Down, sets that proportion, p.'}
EXTRA['LineupLab'] = [
    ('"the share right is p h / (p h + (1 " + luMn + " p) f), where h is the"', '"Then the proportion right is p h / (p h + (1 " + luMn + " p) f), where h is"', 1),
    ('"group\'s correct ID rate and f its false ID rate: Bayes\'"', '"the group\'s correct ID rate and f its false ID rate: Bayes\'"', 1),
    ('"On the dotted line, the share right equals the confidence."', '"On the dotted line, the proportion right equals the confidence."', 1),
    ('"Type a share, from 1 to 99%"', '"Type a percent, from 1 to 99%"', 1),
    ('"As in the study: each kind of lineup has its own share"', '"As in the study: each kind of lineup has its own proportion"', 1),
    ('"A share of the suspects, from 1 to 99 (%)"', '"A proportion of the suspects, from 1 to 99 (%)"', 1),
    ('"The share of guilty suspects must be from 1 to 99 (%), so nothing was changed."',
     '"The proportion of guilty suspects must be from 1 to 99 (%), so nothing was changed."', 1)]
EXTRAFIT['LineupLab'] = [
    ('Then the proportion right is p h / (p h + (1 ' + MN + ' p) f), where h is', 1, 296),
    ("the group's correct ID rate and f its false ID rate: Bayes'", 1, 296),
    ('On the dotted line, the proportion right equals the confidence.', 1, 308),
    ('As in the study: each kind of lineup has its own proportion', 1, 308)]
BOX['LineupLab'] = ['The proportion of guilty suspects must be from 1 to 99 (%), so nothing was changed.']
CHARS['LineupLab'] = [('Type a percent, from 1 to 99%', 30), ('A proportion of the suspects, from 1 to 99 (%)', 47)]
LINES['LineupLab'] = [('Then the proportion right is p h / (p h + (1 ' + MN + ' p) f), where h is', 'the share right is p h / (p h + (1 ' + MN + ' p) f), where h is the')]

# -------------------------------------------------------------------------------------------------------- MetaLab
META['MetaLab'] = ('METALAB', 'ver01', 'ver02', 'last', 'mq',
    'Every page and help page says "proportion" where it said "share" (the proportion with the event in each group, '
    'the proportion of the variance, the proportion of the variation); the p-value of Q is "the probability of a Q at '
    'least this large"; and the help pages say that the studies "differ only at random", and that I squared is the '
    'part that "comes from real differences, not random ones", where they said "by chance" and "rather than chance".')
WRAP['MetaLab'] = 72
RULES['MetaLab'] = [(r'differ only by chance', 'differ only at random')]
OVERRIDE['MetaLab'] = {
    'comes from real differences rather than chance.  Higgins et al.': 'comes from real differences, not random ones.  Higgins et al.'}
EXTRA['MetaLab'] = [('": the share of the variance of one variable"', '": the proportion of the variance of one variable"', 1)]
EXTRAFIT['MetaLab'] = [('r' + SQ + ' = 0.999: the proportion of the variance of one variable', 1, 296)]

# ---------------------------------------------------------------------------------------------------------- OCLab
META['OCLab'] = ('OCLAB', 'ver01', 'ver02', 'last', 'oc',
    'The help pages, the form of the sampling plans and the line that OCLab returns say "probability" where they said '
    '"chance" (alpha and beta are probabilities; the OC curve shows the probability of accepting the lot; '
    '"Probability of rejecting a good lot").')
WRAP['OCLab'] = 72
EXTRA['OCLab'] = [
    ('"Chance of rejecting a good lot: 0.001 to 0.2"', '"Probability of rejecting a good lot: 0.001 to 0.2"', 1),
    ('"Chance of accepting a bad lot: 0.001 to 0.5"', '"Probability of accepting a bad lot: 0.001 to 0.5"', 1),
    ('"; the chance of each at the marker is in OC_PA"', '"; the probability of each at the marker is in OC_PA"', 1)]
# the two help lines of the form are 49 and 48 characters, and 299 and 295 pixels in the calculator's 14-pixel font,
# where CentralLimit's line of 46 characters was 305 pixels: they are looked at on the Virtual Calculator
CHARS['OCLab'] = [('Probability of rejecting a good lot: 0.001 to 0.2', 49), ('Probability of accepting a bad lot: 0.001 to 0.5', 49)]
RETURNED['OCLab'] = ['OCLab: lower-tail t-test, 12 curves; the probability of each at the marker is in OC_PA',
                     'OCLab: sampling plans, 12 curves; the probability of each at the marker is in OC_PA']

# ---------------------------------------------------------------------------------------------------------- RRLab
META['RRLab'] = ('RRLAB', 'ver01', 'ver02', 'last', 'qy',
    'The first slider is "The true proportion" where it was "The true share", and every page and help page says "the '
    'proportion who said yes" and "the probability of the real question" where they said "share" and "chance"; help '
    'page 3 says that an estimate "can even fall below 0% at random".')
WRAP['RRLab'] = 72
RULES['RRLab'] = [(r'fall below 0% by chance\.', 'fall below 0% at random.')]
EXTRA['RRLab'] = [('"The true share: "', '"The true proportion: "', 1), ('"True share: "', '"True proportion: "', 1),
                  ('"True share "', '"True proportion "', 1)]
EXTRAFIT['RRLab'] = [('The true proportion: 100%', 1, 144), ('True proportion: 100%', 1, 142),
                     ('True proportion 100%, real question to 100% of people.', 1, 310)]

# ----------------------------------------------------------------------------------------------------- TippettLab
META['TippettLab'] = ('TIPPETTLAB', 'ver03', 'ver04', 'last', 'tp',
    'Every page and help page says "proportion" where it said "share" (the proportion of the same-source LRs that are '
    'larger, both proportions at the right, the proportion above the red line), and the plot\'s title is "Tippett plot: '
    'the proportion of LRs larger".')
WRAP['TippettLab'] = 72
OVERRIDE['TippettLab'] = {
    '(histograms): each bar shows the share of each kind whose': '(histograms): a bar shows the proportion of each kind whose',
    'the share above the red line is all the bars to its right, added up.': 'the proportion above the red line adds up the bars to its right.'}
EXTRA['TippettLab'] = [
    ('"Tippett plot: the share of LRs larger"', '"Tippett plot: the proportion of LRs larger"', 1),
    ('"Each bar: the share of one kind of LR"', '"Each bar: the proportion of one kind of LR"', 1),
    ('"show the share of LRs larger."', '"show the proportion of LRs larger."', 1)]
EXTRAFIT['TippettLab'] = [('Tippett plot: the proportion of LRs larger', 1, 308), ('Each bar: the proportion of one kind of LR', 1, 196),
                          ('show the proportion of LRs larger.', 1, 196)]

# ----------------------------------------------------------------------------------------------------- HotSpotLab
META['HotSpotLab'] = ('HOTSPOTLAB', 'ver01', 'ver02', 'last', 'jz',
    'The program asked "hot spots, or chance?"; it now asks "hot spots, or random scatter?".  Where a page said that '
    'dots fell "by chance alone", it says that they fell "at random", and where chance alone did something (reached a '
    'number, made a square busy), "random scatter alone" does it.  The page of 200 maps says "As high at random" where '
    'it said "As high by chance".')
WRAP['HotSpotLab'] = 72
RULES['HotSpotLab'] = [
    (r'^chance alone can do\.$', 'random scatter can do.'),
    (r'fell by chance alone', 'fell at random'),
    (r'^How many dots are in the busiest square, by chance alone\?$', 'How many dots does random scatter put in the busiest square?'),
    (r'^By chance alone the busiest', 'By random scatter alone the busiest'),
    (r'When dots fall by chance,', 'When dots fall at random,'),
    (r'where chance put them\.', 'where they fell at random.'),
    (r'better than chance does\.', 'better than random scatter does.'),
    (r'or is it chance\?', 'or is it random scatter?'),
    (r'^by chance alone\.$', 'at random.'),
    (r'can be by chance alone\.', 'can be when dots fall at random.'),
    (r'\b[Cc]hance alone\b', lambda m: 'Random scatter alone' if m.group(0)[0] == 'C' else 'random scatter alone')]
EXTRA['HotSpotLab'] = [
    ('"Chance alone reached "', '"Random scatter alone reached "', 1),
    ('".  As high by chance: "', '".  As high at random: "', 1),
    ('"HotSpotLab help 1/4: Hot spots, or chance?"', '"HotSpotLab help 1/4: Hot spots, or random scatter?"', 1)]
EXTRAFIT['HotSpotLab'] = [('Random scatter alone reached 99 or more in 200 of 200 maps.', 1, 310),
                          ('Variance / mean: yours 99.99.  As high at random: 200 of 200.', 1, 310),
                          ('HotSpotLab help 1/4: Hot spots, or random scatter?', 2, 296)]

# -------------------------------------------------------------------------------------------------- DesignChooser
META['DesignChooser'] = ('DESIGNCHOOSER', 'ver01', 'ver02', 'last', 'vq',
    'Where a question, an answer, a design\'s page or a help page said that chance decides, puts, picks or forms '
    'something, it says that "a random draw" does ("Can a random draw decide who gets the treatment?"); the groups of '
    'a true experiment "differ only at random", and "a test weighs the draw"; the key to the diagrams reads "R = at '
    'random"; the words for that answer in the line "So far" are "at random"; and an example asks "What proportion of '
    'residents fear crime at night?" where it said "What share".')
WRAP['DesignChooser'] = 72
RULES['DesignChooser'] = [(r'R = by chance,', 'R = at random,'),
                          (r'means that chance put each person', 'means that a random draw put each person')]
OVERRIDE['DesignChooser'] = {
    'Chance puts each person into the treatment group or the': 'A random draw puts each person into the treatment group or',
    'comparison group, so the two groups differ only by chance': 'the comparison group, so the two groups differ only at random',
    'doing or chance, and a test weighs chance.  No design is': "doing or the draw's, and a test weighs the draw.  No design is",
    'A treatment group and a comparison group that chance did': 'A treatment group and a comparison group that a random draw',
    "not form: two cities, two prisons, this year's cases and": "did not form: two cities, two prisons, this year's cases and",
    'Ask the same questions of a sample of people.  When chance': 'Ask the same questions of a sample of people.  When a random',
    'picks the sample, the sample stands for the whole': 'draw picks the sample, the sample stands for the whole',
    'people.  A dashed line between two rows means that chance': 'people.  A dashed line between two rows means that a random',
    'did not form the two groups.': 'draw did not form the two groups.'}
EXTRA['DesignChooser'] = [
    ('{"Can chance decide who gets the", "treatment: a coin flip, a random number?"}', '{"Can a random draw decide who gets the", "treatment: a coin flip, a random number?"}', 1),
    ('"What share of residents fear crime at night?"', '"What proportion of residents fear crime at night?"', 1),
    ('{"Yes.  Chance can put each person into a group.", "", 11, "by chance"}', '{"Yes.  A random draw can put each person into a group.", "", 11, "at random"}', 1)]
EXTRAFIT['DesignChooser'] = [('Can a random draw decide who gets the', 2, 310), ('What proportion of residents fear crime at night?', 1, 294),
                             ('Yes.  A random draw can put each person into a group.', 1, 294)]

# ----------------------------------------------------------------------------------------------------- BenfordLab
META['BenfordLab'] = ('BENFORDLAB', 'ver01', 'ver02', 'last', 'bj',
    'The help pages say "the law\'s proportion" and "the data\'s proportion" where they said "share" (Nigrini\'s AP and '
    'EP are the actual and the expected proportion), and the p-value is "the probability of a chi-square at least this '
    'large"; where a page said what chance alone gives, it says what happens "when the law holds" ("Orange: z above '
    '1.96, seen 5% of the time when the law holds").  Where a line grew, its last words moved to the next line.')
WRAP['BenfordLab'] = 72
OVERRIDE['BenfordLab'] = {
    'Orange: z above 1.96, which chance alone gives 5% of the time.': 'Orange: z above 1.96, seen 5% of the time when the law holds.',
    "expects, which is the number of values times the law's share.": "expects: the number of values times the law's proportion.",
    "its share of the values, the law's share, and its z-statistic:": "its proportion, the law's proportion, and its z-statistic:",
    "data's share, EP the law's share, and N the number of values.": "data's proportion, EP the law's proportion, and N the number",
    'The 1/(2N) is a continuity correction, a small allowance for': 'of values.  The 1/(2N) is a continuity correction, a small',
    'counts that are whole numbers; it is used only when it is': 'allowance for counts that are whole numbers; it is used only',
    'are tested at once, a few can pass 1.96 by chance alone, so': 'are tested at once, a few can pass 1.96 even when the law holds,',
    'look first at the digits with the largest z.': 'so look first at the digits with the largest z.',
    'with the share log(1 + 1/n).  With 90 bars this test needs many': 'with proportion log(1 + 1/n).  With 90 bars this test needs many'}
EXTRA['BenfordLab'] = [('"smaller than |AP " + bjMn + " EP| (Nigrini, 2012)."', '"when it is smaller than |AP " + bjMn + " EP| (Nigrini, 2012)."', 1)]
EXTRAFIT['BenfordLab'] = [('when it is smaller than |AP ' + MN + ' EP| (Nigrini, 2012).', 1, 296)]
LINES['BenfordLab'] = [('when it is smaller than |AP ' + MN + ' EP| (Nigrini, 2012).', 'smaller than |AP ' + MN + ' EP| (Nigrini, 2012).')]

# ------------------------------------------------------------------------------------------------------ ErrorRate
META['ErrorRate'] = ('ERRORRATE LAB', 'ver01', 'ver02', 'first', None,
    'The page of the sample size says "exact probability" where it said "exact chance", and help pages 2 and 3 say "the '
    'probability of a record this good"; on the page of the database trawl, its worked page and help page 7, a "chance '
    'match" is a "random match", the word that RMP, the random match probability, already has ("P(at least one random '
    'match)", "each profile is a random match with probability RMP").')
EXTRA['ErrorRate'] = [
    ('"exact chance (1 - p)^"', '"exact probability (1 - p)^"', 1),
    ('"exact chance (BINOMIAL_CDF)"', '"exact probability (BINOMIAL_CDF)"', 1),
    ('"P(at least one chance match)"', '"P(at least one random match)"', 1),
    ('"expected chance matches N "', '"expected random matches N "', 1),
    ('"in the database, each one matches by chance"', '"in the database, each one is a random match"', 1),
    ('"Blue: the chance of a record this good (k or fewer errors in n) at"', '"Blue: the probability of a record this good (k or fewer errors"', 1),
    ('"each true rate."', '"in n) at each true rate."', 1),
    ('"Magenta: the rate under your finger, and the chance of the"', '"Magenta: the rate under your finger, and the probability of the"', 1),
    ('"not in the database, each profile matches by chance with"', '"not in the database, each profile is a random match with"', 1),
    ('"P(at least one chance match) = 1-(1-RMP)^N."', '"P(at least one random match) = 1-(1-RMP)^N."', 1),
    ('"Expected chance matches: N "', '"Expected random matches: N "', 1)]
EXTRAFIT['ErrorRate'] = [
    ('exact probability (1 - p)^100,000 = 99.9999 %', 1, 316), ('exact probability (BINOMIAL_CDF) > 99.9999 %', 1, 316),
    ('P(at least one random match) > 99.9999 %', 1, 316), ('expected random matches N ' + TM + ' RMP = 1,000,000,000.000', 1, 316),
    ('in the database, each one is a random match', 1, 296),
    ('Blue: the probability of a record this good (k or fewer errors', 1, 296), ('in n) at each true rate.', 1, 296),
    ('Magenta: the rate under your finger, and the probability of the', 1, 296),
    ('not in the database, each profile is a random match with', 1, 296),
    ('P(at least one random match) = 1-(1-RMP)^N.', 1, 296),
    ('Expected random matches: N ' + TM + ' RMP.  When that is 1, P is 63.2', 1, 296)]

# ------------------------------------------------------------------------------------------------------- FitCheck
SELFWRAP = {}
META['FitCheck'] = ('FITCHECK', 'ver03', 'ver04', 'first', None,
    'A goodness-of-fit test\'s expected "shares" are "proportions": the menus read "My counts D1, proportions D2" and '
    '"D1 counts, D2 proportions", the fit\'s title "My counts (D1), proportions (D2)", and the two message boxes, the '
    'note and the help say "proportion"; equal shares are "equally likely" ("My counts D1, equally likely"), the words '
    'that the source line already had ("every cell equally likely").  "Chance" is "probability" (the Castaneda page: '
    '"It put the probability of so large a gap at"; the outlier help: "THE P is the probability"), and "chance selection '
    'alone" is "random selection alone", the opinion\'s own words two lines above.',
    ('1 Dec 2026', D2))
REFLOW['FitCheck'] = True
EXTRA['FitCheck'] = [
    ('"FitCheck - beta ver03"', '"FitCheck - beta ver04"', 1),
    ('goodness-of-fit test with shares 182 : 184?', 'goodness-of-fit test with proportions 182 : 184?', 1),
    ('It put the chance of so large a gap at ', 'It put the probability of so large a gap at ', 1),
    ('from chance selection alone.', 'from random selection alone.', 1),
    ('"D2 must hold one expected share for each count in D1 (D1 has "', '"D2 must hold one expected proportion for each count in D1 (D1 has "', 1),
    ('"Every share in D2 must be above 0 (a cell with share 0 would be impossible)."',
     '"Every proportion in D2 must be above 0 (a cell with proportion 0 would be impossible)."', 1),
    ('"My counts (D1), shares (D2)", "your counts, list D1; expected shares, list D2"',
     '"My counts (D1), proportions (D2)", "your counts, list D1; expected proportions, list D2"', 1),
    ('"The shares in D2 added up to "', '"The proportions in D2 added up to "', 1),
    ('"My counts (D1), equal shares"', '"My counts (D1), equally likely"', 1),
    ('"The share under "', '"The proportion under "', 1),
    ('"Counts with equal shares: D1 = the observed count of each category."',
     '"Counts, each category equally likely: D1 = the observed count of each category."', 1),
    ('"Counts with your shares: D1 = the counts, D2 = each category\'s expected share, in the same order',
     '"Counts with your proportions: D1 = the counts, D2 = each category\'s expected proportion, in the same order', 1),
    ('as a share of the spread.', 'as a proportion of the spread.', 1),
    ('"THE P is the chance, in a normal sample', '"THE P is the probability, in a normal sample', 1),
    ('"My counts D1, equal shares", "My counts D1, shares in D2"', '"My counts D1, equally likely", "My counts D1, proportions D2"', 2),
    ('"D1 counts, equal shares"', '"D1 counts, equally likely"', 1),
    ('"D1 counts, D2 shares"', '"D1 counts, D2 proportions"', 1)]
EXTRAFIT['FitCheck'] = [('My counts (D1), proportions (D2): cells', 2, 312), ('My counts (D1), proportions (D2): test', 2, 312),
                        ('My counts (D1), equally likely: cells', 2, 312)]
BOX['FitCheck'] = ['D2 must hold one expected proportion for each count in D1 (D1 has 5,000, D2 has 5,000).',
                   'Every proportion in D2 must be above 0 (a cell with proportion 0 would be impossible).']
CHARS['FitCheck'] = [('My counts D1, equally likely', 30), ('My counts D1, proportions D2', 30), ('D1 counts, equally likely', 30),
                     ('D1 counts, D2 proportions', 30), ('The proportion under ' + H0 + ': 0 < p₀ < 1', 47), ('FitCheck - beta ver04', 38)]
# pieces of the paragraphs that FitCheck breaks into lines of 46 characters itself (fc_TL): verify/round81/reflow_check.py
# builds the pages of the old file and of the new one and compares their lines and their number of pages
SELFWRAP['FitCheck'] = ['goodness-of-fit test with proportions 182 : 184?', 'It put the probability of so large a gap at ',
                        'The proportions in D2 added up to ', 'your counts, list D1; expected proportions, list D2',
                        'Counts, each category equally likely: D1 = the observed count of each category.',
                        "Counts with your proportions: D1 = the counts, D2 = each category's expected proportion, in the same order",
                        'as a proportion of the spread.', 'THE P is the probability, in a normal sample', 'from random selection alone.']

# --------------------------------------------------------------------------------------------------------- NetLab
META['NetLab'] = ('NETLAB', 'ver02', 'ver03', 'last', 'nw',
    'Every page, form, message box and help page says "probability" where it said "chance": the page and the menu\'s '
    'item are "The tables of probabilities", help page 6 is "The probability before", and the column of the page '
    'Every is headed "prob." (the line above it says "Each row\'s probability"), because the whole word would have '
    'met the name of the last box.  Where a line grew, its last words moved to the next line; in three paragraphs '
    'that were already full the words were turned so that the paragraph keeps its number of lines (a box with an arrow '
    'into it "has such a set for each state of the box that the arrow comes from"; the witness\'s own probabilities "are '
    'the same in every city").')
WRAP['NetLab'] = 72
OVERRIDE['NetLab'] = {
    "of what is known; each state's chance is its rows' sum over it:": "of what is known; a state's probability is its rows' sum over it:",
    'Each box holds a table of chances.  A box with no arrow into it': 'Each box holds a table of probabilities.  A box with no arrow',
    'has a chance for each of its states.  A box with an arrow into it': 'into it has one probability for each of its states.  A box with an',
    'has a chance for each of its states for each state of the box that': 'arrow into it has such a set for each state of the box that the',
    'Odds compare the chances of two states: 75% and 25% are odds': 'Odds compare the probabilities of two states: 75% and 25% are',
    'of 3 to 1.  The likelihood ratio (LR) of a piece of evidence is its': 'odds of 3 to 1.  The likelihood ratio (LR) of a piece of evidence',
    'chance if the cab was blue divided by its chance if the cab was': 'is its probability if the cab was blue divided by its probability if',
    'white; for the witness who says blue, the LR is 0.7 / 0.2 = 3.5': 'the cab was white; for the witness who says blue, the LR is',
    '(Handbook, p. 171).': '0.7 / 0.2 = 3.5 (Handbook, p. 171).',
    'chances, which stay the same from one city to another, while the': 'probabilities, which are the same in every city, while the',
    'chance after the evidence depends on the chance before the': 'probability after the evidence depends on the probability before',
    'evidence as well (Handbook, p. 171).  Set the fleet WHITE to 0.5': 'the evidence as well (Handbook, p. 171).  Set the fleet WHITE to',
    'with Tables: each color then has a chance of 0.5, as in the': '0.5 with Tables: each color then has a probability of 0.5, as in',
    "Handbook's Table 8.3, and the witness's blue gives 77.8% (the": "the Handbook's Table 8.3, and the witness's blue gives 77.8%",
    "Handbook's 0.78) instead of 68.2%.": "(the Handbook's 0.78) instead of 68.2%."}
EXTRA['NetLab'] = [
    ('because its chance is 0, so nothing was changed."', 'because its probability is 0, so nothing was changed."', 1),
    ('"The chance that the fleet is WHITE, 0 to 1"', '"Probability that the fleet is WHITE, 0 to 1"', 1),
    ('"The chance that it is the suspect, 0 to 1"', '"Probability that it is the suspect, 0 to 1"', 1),
    ('"A chance must be from 0 to 1, so nothing was changed."', '"A probability must be from 0 to 1, so nothing was changed."', 1),
    ('"A chance above 0 must be at least 1E"', '"A probability above 0 must be at least 1E"', 1),
    ('"40, because a product of four smaller chances could be too small', '"40, because a product of four smaller probabilities could be too small', 1),
    ('because its chance would be 0, so nothing was changed."', 'because its probability would be 0, so nothing was changed."', 1),
    ('nwPage("The tables of chances"', 'nwPage("The tables of probabilities"', 1),
    ('nwCell("chance", 250, 60, nwBLUE);', 'nwCell("prob.", 250, 60, nwBLUE);', 1),
    (' marked in add up to " + nwSix(nwPe, 5) + ", the chance"', ' marked in add up to " + nwSix(nwPe, 5) + ", the probability"', 1),
    ('"the arrow comes from, which is what " + nwQt', '"arrow comes from, which is what " + nwQt', 1),
    ('"NetLab help 6/10: The chance before"', '"NetLab help 6/10: The probability before"', 1),
    ('"Step by step", "The tables of chances"', '"Step by step", "The tables of probabilities"', 1),
    ('nwNote := "Nothing is known now, so every box shows its chances"', 'nwNote := "Nothing is known now, so every box shows its probabilities"', 2)]
EXTRAFIT['NetLab'] = [
    ('The tables of probabilities', 2, 296), ('prob.', 1, 38),
    ('The 16 rows marked in add up to 0.12345, the probability', 1, 296),
    ('arrow comes from, which is what "given" means on the', 1, 296),
    ('NetLab help 6/10: The probability before', 2, 296),
    ('Nothing is known now, so every box shows its probabilities', 1, 308)]
BOX['NetLab'] = [
    'With these tables, that cannot happen together with what is already known, because its probability is 0, so nothing was changed.',
    'A probability must be from 0 to 1, so nothing was changed.',
    'A probability above 0 must be at least 1E' + MN + '40, because a product of four smaller probabilities could be too small for the calculator, so nothing was changed.',
    'With these numbers, what is known now could not happen, because its probability would be 0, so nothing was changed.']
CHARS['NetLab'] = [('Probability that the fleet is WHITE, 0 to 1', 47), ('Probability that it is the suspect, 0 to 1', 47),
                   ('The tables of probabilities', 30)]
LINES['NetLab'] = [('arrow comes from, which is what "given" means on the', 'the arrow comes from, which is what "given" means on the')]

# ----------------------------------------------------------------------------------------------------- ProfileLab
TH = 'θ'
META['ProfileLab'] = ('PROFILELAB', 'ver02', 'ver03', 'last', 'pf',
    'Every page and help page says "probability" where it said "chance" (the probability that he is the father, the '
    'probability before and the probability after, the probability of at least one match).  The third soft key, which '
    'opens the page "The probability that he is the father", is "Father" where it was "Chance", because "Probability" '
    'is too wide for a soft key; the hint and the help follow ("Father key: other probabilities before").  The left '
    'axis of the database page is headed "prob.", in the 40 pixels that the place has.  ("People who share ancestors" '
    'has the verb and stays.)')
WRAP['ProfileLab'] = 72
PROTECT['ProfileLab'] = ['share ancestors']
KEEP['ProfileLab'] = ['share ancestors']
RULES['ProfileLab'] = [(r'The Chance key shows them\.', 'The Father key shows them.')]
EXTRA['ProfileLab'] = [
    ('"Chance key: other chances before."', '"Father key: other probabilities before."', 1),
    ('DRAWMENU({"Trio", "Group", "Chance", "Profile", "Search", "Menu"});', 'DRAWMENU({"Trio", "Group", "Father", "Profile", "Search", "Menu"});', 1),
    ('pfPage("The chance that he is the father"', 'pfPage("The probability that he is the father"', 1),
    ('TEXTOUT_P("chance", G1, 2, 16, 1, pfGRAY, 40);', 'TEXTOUT_P("prob.", G1, 2, 16, 1, pfGRAY, 40);', 1),
    ('"1E10 people give a chance of"', '"1E10 people give a probability of"', 1),
    ('"With a chance before of 1/2, the chance after is "', '"At a probability before of 1/2, the probability after is "', 1),
    ('"the profile\'s chance with ' + TH + '"', '"the profile\'s probability with ' + TH + '"', 1),
    ('"The chance of none, (1 "', '"The probability of none, (1 "', 1),
    ('"The chance of at least one: "', '"The probability of at least one: "', 1),
    ('"p is the profile\'s chance with ' + TH + ' again."', '"p is the profile\'s probability with ' + TH + ' again."', 1)]
EXTRAFIT['ProfileLab'] = [
    ('Father key: other probabilities before.', 1, 196), ('The probability that he is the father', 2, 296), ('prob.', 1, 40),
    ('1E10 people give a probability of', 1, 160),
    ('At a probability before of 1/2, the probability after is 1.23E' + MN + '301.', 1, 296),
    ('p = 1 in 9,999,999,999 (the profile\'s probability with ' + TH + ')', 1, 296),
    ('The probability of none, (1 ' + MN + ' p)^N: > 0.9999', 1, 296), ('The probability of at least one: > 0.9999', 1, 296),
    ('p is the profile\'s probability with ' + TH + ' again.', 1, 196)]
# a soft key's label has about 53 pixels: "Father" is 41 in font 3 where "Chance" was 46 ("Chances", 52, was cut)
CHARS['ProfileLab'] = [('Father', 6)]
