#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_round81.py -- round 81 (13 Dec 2026): "probability" and "proportion" on the programs' screens.

Roger, of the book (12 Dec 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I
don't like the reference to "chances" instead of probability"; (23:32) "I still don't like the way you use the word
"chance"  I told you to rewrite and I want you to rewrite it".  The book's Draft 178 has neither word.  Then, of the
programs, whose screens the book's figures show (13 Dec 2026, 07:40): "Well,change the wording in the programs" and
"...and screenshots".

So, in the text that a program puts on the screen:
  - "chance" for a probability is "probability";
  - a sentence in which chance does something says what is random (a random draw, at random, the random re-runs);
  - for two raters, the agreement "by chance" is the agreement by coincidence, and kappa's pe is the "expected
    agreement" (the agreement expected if each rater chose at random at their own rates);
  - "share" for a part of a whole is "proportion".  The verb stays (TankLab: "shared among k gaps").
Comments keep their wording.  No number, no formula, no key and no layout changes; only text inside quotation marks
changes, and where a line grew, the words of that line or of the next were turned so that every line stays inside the
room that its place has (FIT, below: each new line at its widest numbers, measured with the glyph widths of
verify/round11/glyph_widths_vc.json; BOX: each message box in the calculator's five lines, by tools/msgbox_fit_v1.py).

Each program is built from its file on main (BASE) by exact replacements (each old text must stand exactly as many
times as the table says, or the build stops), written as programs/<Name>_beta_verNN.txt with the next number, and its
old file is removed (git keeps it).

    python3 verify/round81/make_round81.py [NAME...]            (build all, or the programs named)
    python3 verify/round81/make_round81.py --check [NAME...]    (build in memory and compare with programs/)
"""
import io, os, subprocess, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from fit import width
import msgbox_fit_v1
BASE = os.environ.get('R81_BASE', '823b8f3')       # main once rounds 77 to 80 (#96) were merged
DAY = '13 Dec 2026'

def old_source(old):
    s = subprocess.run(['git', 'show', BASE + ':programs/%s.txt' % old], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    assert s, old
    return s

WHY = ('Round 81: "PROBABILITY" AND "PROPORTION" ON THE SCREEN.  Roger, 12 and 13 Dec 2026, of the book and then of the '
       'programs: "I don\'t like the use of the word "share" instead of "proportion"", "I don\'t like the reference to '
       '"chances" instead of probability", "change the wording in the programs".  ')

def entry(label, what, wrap=108):
    """a "What changed" entry of the header, in lines of the header's width"""
    lines = textwrap.wrap('beta %s (%s): %s%s  No number, no formula and no key changed; only words on the screen did.'
                          % (label, DAY, WHY, what), wrap)
    return ''.join('// ' + l + '\n' if i == 0 else '//   ' + l + '\n' for i, l in enumerate(lines))

T = '×'; SQ = '²'; H0 = 'H₀'
# name: (old file, new file, where the entry goes ('first' = before the newest entry, 'last' = after the last one),
#        [(old, new, count)], what the entry says, FIT [(text at its widest, font, pixels of room)], BOX [text])
PROGRAMS = {
  'TankLab': ('TankLab_beta_ver01', 'TankLab_beta_ver02', 'last', [
    ('// TANKLAB - beta ver01\n', '// TANKLAB - beta ver02\n', 1),
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, kqGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, kqGRAY, 64);', 1),
    ('then the share below N:"', 'then the proportion below N:"', 1),
  ], 'The page Many says "the proportion below N" where it said "the share below N".',
  [('Average, then SD (the spread), then the proportion below N:', 1, 308)], []),

  'MontyLab': ('MontyLab_beta_ver01', 'MontyLab_beta_ver02', 'last', [
    ('// MONTYLAB - beta ver01\n', '// MONTYLAB - beta ver02\n', 1),
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, mhGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, mhGRAY, 64);', 1),
    ('"The red marks stand at the exact chances: staying "', '"The red marks stand at the exact probabilities: staying "', 1),
    ('"is behind each door with the same chance."', '"is behind each door with the same probability."', 1),
    ('"The chart follows the share of the games won so far: blue"', '"The chart follows the proportion of the games won so far: blue"', 1),
    ('"the exact chances.  After a few games the two lines wander;"', '"the exact probabilities.  After a few games the two lines wander;"', 1),
    ('"That settling is called the law of large numbers: the share"', '"That settling is called the law of large numbers: the proportion"', 1),
    ('"in many tries comes close to the chance of one try."', '"in many tries comes close to the probability of one try."', 1),
    ('"The share of the games won: blue switching, magenta staying."', '"The proportion of games won: blue switching, magenta staying."', 1),
    ('"The exact chances: switching "', '"The exact probabilities: switching "', 1),
  ], 'The record, the page Many and two help pages say "the exact probabilities" and "the proportion of games won" '
     'where they said "the exact chances" and "the share of the games won".',
  [('The red marks stand at the exact probabilities: staying 1/10,', 1, 296),
   ('is behind each door with the same probability.', 1, 296),
   ('The chart follows the proportion of the games won so far: blue', 1, 296),
   ('the exact probabilities.  After a few games the two lines wander;', 1, 296),
   ('That settling is called the law of large numbers: the proportion', 1, 296),
   ('in many tries comes close to the probability of one try.', 1, 296),
   ('The proportion of games won: blue switching, magenta staying.', 1, 308),
   ('The exact probabilities: switching 9/10, staying 1/10.', 1, 308)], []),

  'RiskLab': ('RiskLab_beta_ver01', 'RiskLab_beta_ver02', 'first', [
    ('// RISKLAB - beta ver01  (28 Nov 2026)\n', '// RISKLAB - beta ver02  (13 Dec 2026)\n', 1),
    ('"beta ver01, 28 Nov 2026.  Help is in the menu."', '"beta ver02, 13 Dec 2026.  Help is in the menu."', 1),
    ('"dots = people (Y=1 top); green = bin share"', '"dots = people (Y=1 top); green = bin proportion"', 1),
    ('"green = share with Y = 1 at each score"', '"green = proportion with Y = 1 at each score"', 1),
    ('"AUC = shaded area; dotted = chance (0.5)"', '"AUC = shaded area; dotted = random guessing (0.5)"', 1),
    ('"share of everyone flagged high risk"', '"proportion of everyone flagged high risk"', 1),
    ('rl_FairTop("share with Y = 1 by score")', 'rl_FairTop("proportion with Y = 1 by score")', 1),
    ('"base rate = share with Y = 1 in the group"', '"base rate = proportion with Y = 1 in the group"', 1),
    ('"not a share of variance explained."', '"not a proportion of variance explained."', 1),
    ('"TPR (sensitivity) = flagged share of Y = 1;"', '"TPR (sensitivity) = flagged proportion of Y = 1;"', 1),
    ('"FPR = 1 - specificity = flagged share of Y=0."', '"FPR = 1 - specificity = flagged proportion of Y=0."', 1),
    ('"0.5 = chance, 1 = perfect.  SE: DeLong et al."', '"0.5 = random guessing, 1 = perfect.  SE: DeLong et al."', 1),
    ('"PPV = TP/(TP + FP): of those flagged, the share with Y = 1.  It",\n    "depends on the base rate: the same sensitivity and specificity"',
     '"PPV = TP/(TP + FP): of those flagged, the proportion with Y = 1.",\n    "It depends on the base rate: the same sensitivity and specificity"', 1),
  ], 'Every page and help page says "proportion" where it said "share" (the bins, the base rate, TPR and FPR, PPV, '
     'McFadden\'s R squared), and the ROC page and help page 3 say that the dotted line and an AUC of 0.5 are '
     '"random guessing" where they said "chance".',
  [('dots = people (Y=1 top); green = bin proportion', 1, 314), ('green = proportion with Y = 1 at each score', 1, 314),
   ('AUC = shaded area; dotted = random guessing (0.5)', 1, 314), ('proportion of everyone flagged high risk', 1, 314),
   ('Fairness: proportion with Y = 1 by score', 2, 312), ('base rate = proportion with Y = 1 in the group', 1, 314),
   ('not a proportion of variance explained.', 1, 302), ('TPR (sensitivity) = flagged proportion of Y = 1;', 1, 302),
   ('FPR = 1 - specificity = flagged proportion of Y=0.', 1, 302), ('0.5 = random guessing, 1 = perfect.  SE: DeLong et al.', 1, 302),
   ('PPV = TP/(TP + FP): of those flagged, the proportion with Y = 1.', 1, 302),
   ('It depends on the base rate: the same sensitivity and specificity', 1, 302)], []),

  'SampleLab': ('SampleLab_beta_ver01', 'SampleLab_beta_ver02', 'last', [
    ('// SAMPLELAB - beta ver01\n', '// SAMPLELAB - beta ver02\n', 1),
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, smpGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, smpGRAY, 64);', 1),
    ('"Each unit\'s chance of being in it: "', '"Each unit\'s probability of being in it: "', 1),
    ('smpUnder("Every unit has the same chance, so the counts differ only",\n             "by chance, and less and less, for their size, as samples add up.");',
     'smpUnder("Every unit is equally likely to be drawn, so the counts differ only",\n             "at random, and less and less, for their size, as samples add up.");', 1),
    ('"The real study\'s difference is one that chance alone makes,"', '"The real study\'s difference is like those of the random re-runs,"', 1),
    ('smpUnder("Chance, not a person, chose who got aid, so the groups were",\n             "alike before the aid began, in age and in prior convictions.");',
     'smpUnder("A random draw, not a person, chose who got aid, so the groups",\n             "were alike before the aid began, in age and in prior convictions.");', 1),
    ('smpUnder("Chance decides who gets which treatment, so the groups",\n           "differ only by chance, in age, in health and in all else.");',
     'smpUnder("A random draw decides who gets which treatment, so the groups",\n           "differ only at random, in age, in health and in all else.");', 1),
    ('"The chance of a success: from 0 to 1"', '"The probability of a success: from 0 to 1"', 1),
    ('"p is a chance, from 0 to 1"', '"p is a probability, from 0 to 1"', 1),
    ('"whole.  SampleLab picks samples by chance, in four labs:"', '"whole.  SampleLab picks samples at random, in four labs:"', 1),
    ('"4. Synthetic data: numbers made by chance from a model."', '"4. Synthetic data: random numbers made from a model."', 1),
    ('"would by hand.  Then every unit has the same chance, n/N,"', '"would by hand.  Then every unit has the same probability, n/N,"', 1),
    ('"only by chance, and less and less for their size as the"', '"only at random, and less and less for their size as the"', 1),
    ('smpLn("In an experiment, chance decides which subjects get which", 30, smpBLK);\n    smpLn("treatment.  Then the groups differ only by chance, in age,", 43, smpBLK);',
     'smpLn("In an experiment, a random draw decides which subjects get", 30, smpBLK);\n    smpLn("which treatment.  Then the groups differ only at random, in age,", 43, smpBLK);', 1),
    ('"treatment, or to chance, which a statistical test weighs."', '"treatment, or to the random draw, which a test weighs."', 1),
    ('"study\'s difference is among those that chance alone makes."', '"study\'s difference is among those of the random re-runs."', 1),
    ('"Synthetic data are made up by chance from a model, as a"', '"Synthetic data are made up at random from a model, as a"', 1),
    ('"from a RANDOM number looked up in the model\'s chances."', '"from a RANDOM number and the model\'s probabilities."', 1),
    ('"How chance picks a sample, why a sample that chance picks"', '"How a random draw picks a sample, why a random sample"', 1),
  ], 'Every lab, the help pages and the opening page say "probability" where "chance" meant one (each unit\'s '
     'probability of being in the sample; the probability of a success), and "a random draw", "at random" and "the '
     'random re-runs" where they said that chance picks, decides or makes something.',
  [("Each unit's probability of being in it: 1,999/2,000 = 0.9995.", 1, 308),
   ('Every unit is equally likely to be drawn, so the counts differ only', 1, 308),
   ('at random, and less and less, for their size, as samples add up.', 1, 308),
   ("The real study's difference is like those of the random re-runs,", 1, 308),
   ('A random draw, not a person, chose who got aid, so the groups', 1, 308),
   ('were alike before the aid began, in age and in prior convictions.', 1, 308),
   ('A random draw decides who gets which treatment, so the groups', 1, 308),
   ('differ only at random, in age, in health and in all else.', 1, 308),
   ('whole.  SampleLab picks samples at random, in four labs:', 1, 296),
   ('4. Synthetic data: random numbers made from a model.', 1, 296),
   ('would by hand.  Then every unit has the same probability, n/N,', 1, 296),
   ('only at random, and less and less for their size as the', 1, 296),
   ('In an experiment, a random draw decides which subjects get', 1, 296),
   ('which treatment.  Then the groups differ only at random, in age,', 1, 296),
   ('treatment, or to the random draw, which a test weighs.', 1, 296),
   ("study's difference is among those of the random re-runs.", 1, 296),
   ('Synthetic data are made up at random from a model, as a', 1, 296),
   ("from a RANDOM number and the model's probabilities.", 1, 296),
   ('How a random draw picks a sample, why a random sample', 1, 292),
   ('The probability of a success: from 0 to 1', 1, 308), ('p is a probability, from 0 to 1', 1, 308)], []),

  'AgreeLab': ('AgreeLab_beta_ver02', 'AgreeLab_beta_ver03', 'first', [
    ('// AGREELAB - beta ver02  (29 Nov 2026)\n', '// AGREELAB - beta ver03  (13 Dec 2026)\n', 1),
    ('ag_Band("AgreeLab - beta ver02");', 'ag_Band("AgreeLab - beta ver03");', 1),
    ('"AgreeLab help 1/9: Agreement beyond chance"', '"AgreeLab help 1/9: Agreement beyond coincidence"', 1),
    ('"share on the diagonal of the table."', '"proportion on the diagonal of the table."', 1),
    ('"Some agreement happens by chance: if the"', '"Some agreement happens by coincidence: if the"', 1),
    ('"rates, pe = sum of (row share " + agTm + " column share)."', '"rates, pe = sum of (row proportion " + agTm + " column proportion)."', 1),
    ('"the share of the possible agreement beyond"', '"the proportion of the possible agreement beyond"', 1),
    ('"chance that was reached.  1 = perfect,"', '"coincidence that was reached.  1 = perfect,"', 1),
    ('"0 = chance level, below 0 = worse than chance."', '"0 = coincidence alone, below 0 = worse than that."', 1),
    ('ag_Tx("It is not the chance that " + agH0 + " is true, and \'better than chance\' is", 10, 124, hpB);\n    ag_Tx("easy to reach: raters who agree on only 1 item in 3 can reach it.", 10, 137, hpB);',
     'ag_Tx("It is not the probability that " + agH0 + " is true.  \'Better than coincidence\'", 10, 124, hpB);\n    ag_Tx("is easy to reach: raters who agree on only 1 item in 3 can reach it.", 10, 137, hpB);', 1),
    ('"P_i = share of subject i\'s m(m-1)/2 rater"', '"P_i = proportion of subject i\'s m(m-1)/2 rater"', 1),
    ('", p_j = category j\'s share."', '", p_j = category j\'s proportion."', 1),
    ('ag_Tx("chance pe = "', 'ag_Tx("expected pe = "', 1),
    ('"chance agreement pe = "', '"expected agreement pe = "', 1),
    ('ag_Band("Null curve: kappa if only chance");', 'ag_Band("Null curve: kappa if only coincidence");', 1),
    ('the share of the N items on the diagonal', 'the proportion of the N items on the diagonal', 1),
    ('"Chance agreement pe: the agreement expected', '"Expected agreement pe: the agreement expected', 1),
    ('sum of row share " + agTm + " column share."', 'sum of row proportion " + agTm + " column proportion."', 1),
    ('the share of the possible agreement beyond chance that was reached. 1 perfect, 0 chance level."',
     'the proportion of the possible agreement beyond coincidence that was reached. 1 perfect, 0 coincidence alone."', 1),
    ('better than chance is a low bar."', 'better than coincidence is a low bar."', 1),
    ('Magenta: chance agreement pe.', 'Magenta: expected agreement pe.', 1),
    ('agreed only by chance.', 'agreed only by coincidence.', 1),
    ('"Every rating is in one category: chance"', '"Every rating is in one category: expected"', 1),
    ('"chance Pe = sum of p"', '"expected Pe = sum of p"', 1),
    ('": share p = "', '": proportion p = "', 1),
    ('", the share of its rater pairs that agree"', '", the proportion of its rater pairs that agree"', 1),
    ('who rated a subject, the share that agree;', 'who rated a subject, the proportion that agree;', 1),
    ('"Chance Pe: the agreement expected', '"Expected Pe: the agreement expected', 1),
    ('agreement beyond chance as a share of what is possible. The raters need not be the same people for every subject."',
     'agreement beyond coincidence, as a proportion of what is possible. The raters may differ from subject to subject."', 1),
    ("'no better than chance'", "'no better than coincidence'", 1),
    ('Magenta: chance agreement Pe.', 'Magenta: expected agreement Pe.', 1),
    ('"Do raters agree beyond chance? How well?"', '"Do raters agree beyond coincidence? How well?"', 1),
  ], 'Agreement "by chance" is agreement "by coincidence" on every page, help page and message box; kappa\'s pe and '
     'Fleiss\'s Pe are the "expected agreement" (the agreement expected if each rater chose at random at their own '
     'rates) where they were the "chance agreement"; a p-value "is not the probability that H0 is true"; and "share" is '
     '"proportion".',
  [('AgreeLab help 1/9: Agreement beyond coincidence', 2, 300), ('proportion on the diagonal of the table.', 1, 306),
   ('Some agreement happens by coincidence: if the', 1, 306), ('rates, pe = sum of (row proportion ' + T + ' column proportion).', 1, 306),
   ('the proportion of the possible agreement beyond', 1, 306), ('coincidence that was reached.  1 = perfect,', 1, 306),
   ('0 = coincidence alone, below 0 = worse than that.', 1, 306),
   ('It is not the probability that ' + H0 + " is true.  'Better than coincidence'", 1, 306),
   ('is easy to reach: raters who agree on only 1 item in 3 can reach it.', 1, 306),
   ("P_i = proportion of subject i's m(m-1)/2 rater", 1, 306), ('Pe = sum of p_j' + SQ + ", p_j = category j's proportion.", 1, 306),
   ('expected pe = 0.999', 1, 118), ('expected agreement pe = 0.999 (rows ' + T + ' columns)', 1, 312),
   ('Every rating is in one category: expected', 1, 312), ('expected Pe = sum of p' + SQ + ' = 0.999 (magenta)', 1, 312),
   ('green = P, the proportion of its rater pairs that agree', 1, 312), ('Do raters agree beyond coincidence? How well?', 1, 306),
   ('9 Personality disorder: proportion p = 0.999', 1, 312), ('Null curve: kappa if only coincidence', 2, 312)],
  ['Observed agreement po: the proportion of the N items on the diagonal, where both raters chose the same category.',
   'Expected agreement pe: the agreement expected if each rater chose at random at their own rates: sum of row proportion ' + T + ' column proportion.',
   'kappa = (po - pe)/(1 - pe): the proportion of the possible agreement beyond coincidence that was reached. 1 perfect, 0 coincidence alone.',
   'z = kappa/SE₀, SE₀ being the SE if kappa were 0. p = P(z this big | kappa = 0): better than coincidence is a low bar.',
   'The bar runs from 0 to 1. Magenta: expected agreement pe. Green: agreement beyond it, up to po. kappa = green length / (1 - pe).',
   "Blue: kappa's spread if the raters agreed only by coincidence. Red: the observed kappa; shaded: the one-sided p. Green: 95% CI; gray: kappa max.",
   'Subject agreement P: of the m(m-1)/2 pairs of raters who rated a subject, the proportion that agree; averaged over the subjects.',
   'Expected Pe: the agreement expected if every rating fell in category j at its overall rate p, independently: the sum of p' + SQ + '.',
   "Fleiss' kappa (1971) = (P - Pe)/(1 - Pe): agreement beyond coincidence, as a proportion of what is possible. The raters may differ from subject to subject.",
   "The SE of Fleiss, Nee & Landis (1979) is right only when kappa = 0, so it gives a test of 'no better than coincidence' but no CI.",
   'The bar runs from 0 to 1. Magenta: expected agreement Pe. Green: mean agreement P beyond it. kappa = green length / (1 - Pe).']),
}

# texts whose room is a count of characters: an INPUT form shows about 47 characters of a help line (Lessons Learned
# section 4), and AgreeLab's band cuts a title of more than 38 characters
CHARS = {'SampleLab': [('The probability of a success: from 0 to 1', 47)],
         'AgreeLab': [('Null curve: kappa if only coincidence', 38)]}

# The programs after the first five are in tables of their own, one file for each group that was built and checked
# together (batch_a.py and so on), in the same shape.  Besides PROGRAMS and CHARS a table may hold
#   KEEP   name: [texts that stay as they are: the verb "to share" (two groups share one curve), and the name of the
#                 magazine Chance in a reference]
#   LINES  name: [(a line as the new file draws it, the same line as the old file drew it)], for a paragraph that the
#                 program breaks into lines itself, so that the same keys can be compared line by line
#   WRAP   name: the width of the header's lines (108 unless the table names another)
#   RETURNED name: [the line that the program returns, at its widest]: at most five lines in the Program Catalog's
#                 box, as tools/msgbox_fit_v1.py's returned_lines() sets it, and no line that ends in a sign
#   REFLOW name: True for a program that breaks its paragraphs into lines itself (FitCheck's fc_TL, ResampLab's
#                 rs_Para), whose pages the check compares word for word and not line for line
#   SELFWRAP name: [pieces of the paragraphs that such a program breaks into lines itself]
KEEP, LINES, WRAP, RETURNED, REFLOW, SELFWRAP = {}, {}, {}, {}, {}, {}
HELP_ROOM = 316      # pixels, at the glyph widths of font 3: the help line of an INPUT form (see make(), below)
import importlib
BATCHES = [m for m in ('batch_a', 'batch_b', 'batch_c', 'batch_d', 'batch_e') if os.path.exists(os.path.join(HERE, m + '.py'))]
for _m in BATCHES:
    _b = importlib.import_module(_m)
    for _n in _b.PROGRAMS:
        assert _n not in PROGRAMS, _n
    PROGRAMS.update(_b.PROGRAMS)
    for _d, _e in ((CHARS, 'CHARS'), (KEEP, 'KEEP'), (LINES, 'LINES'), (WRAP, 'WRAP'), (RETURNED, 'RETURNED'), (REFLOW, 'REFLOW'), (SELFWRAP, 'SELFWRAP')):
        _d.update(getattr(_b, _e, {}))

def entry_for(name):
    old, new, where, reps, what, fit, box = PROGRAMS[name]
    return entry(new.split('_beta_')[1], what, WRAP.get(name, 108))

def make(name, s):
    old, new, where, reps, what, fit, box = PROGRAMS[name]
    for a, b, n in reps:
        c = s.count(a)
        if c != n:
            raise SystemExit('BUILD STOPPED: %s: %d matches (wanted %d): %r' % (name, c, n, a[:80]))
        s = s.replace(a, b)
    for text, font, room in fit:
        w = width(text, font)
        if w > room:
            raise SystemExit('BUILD STOPPED: %s: %d pixels in a room of %d: %r' % (name, w, room, text))
    for text, most in CHARS.get(name, []):
        if len(text) > most:
            raise SystemExit('BUILD STOPPED: %s: %d characters where %d show: %r' % (name, len(text), most, text))
        # 13 Dec 2026, on the Virtual Calculator: the help line at the foot of an INPUT form is set at the glyph widths
        # of font 3 from x = 1 (CentralLimit's "Probability of success per try, between 0 and 1", 300 pixels by those
        # widths, ran from column 1 to column 296 of the 320), so a text of this table is also held to 316 pixels there
        if width(text, 3) > HELP_ROOM:
            raise SystemExit('BUILD STOPPED: %s: %d pixels at font 3 where a form\'s help line has %d: %r' % (name, width(text, 3), HELP_ROOM, text))
    for text in box:
        n = len(msgbox_fit_v1.box_lines(text))
        if n > 5:
            raise SystemExit('BUILD STOPPED: %s: a message box of %d lines: %r' % (name, n, text[:60]))
    for text in RETURNED.get(name, []):
        ls = msgbox_fit_v1.returned_lines(new, text)
        if len(ls) > 5 or any(l.rstrip()[-1:] in '<>=' for l in ls):
            raise SystemExit('BUILD STOPPED: %s: the returned line takes %d lines in the box: %r' % (name, len(ls), ls))
    head = s.index('\nEXPORT ')
    ent = entry_for(name)
    if where == 'first':
        i = s.index('\n// beta ver', 0, head) + 1
        return s[:i] + ent + s[i:]
    i = s.rindex('\n// beta ver', 0, head)
    j = s.index('// ====', i)
    return s[:j] + ent + s[j:]

if __name__ == '__main__':
    check = '--check' in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    bad = 0
    for name, (old, new, where, reps, what, fit, box) in PROGRAMS.items():
        if only and name not in only:
            continue
        s = make(name, old_source(old))
        p = os.path.join(ROOT, 'programs', new + '.txt')
        if check:
            same = os.path.exists(p) and io.open(p, encoding='utf-8', newline='').read() == s
            bad += not same
            print('%-11s %s %s' % (name, new, 'SAME' if same else 'DIFFERS'))
        else:
            io.open(p, 'w', encoding='utf-8', newline='').write(s)
            q = os.path.join(ROOT, 'programs', old + '.txt')
            if os.path.exists(q):
                os.remove(q)
            print('%-11s %s written, %d lines, %d replacements, %d lines measured, %d boxes; %s removed'
                  % (name, new, s.count('\n'), len(reps), len(fit), len(box), old))
    sys.exit(1 if bad else 0)
