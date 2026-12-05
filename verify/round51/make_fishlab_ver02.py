#!/usr/bin/env python3
"""Builds candidates/FishLab_beta_ver02.txt from beta ver01 by exact replacements, each matching once (round 51, 5 Dec 2026).
The fix for the review finding on pull request #71: the help page and the page of many ponds said that the rule's average
lands close to the truth, which is true for the nets the game starts with and false for small nets.
    git show a71a4c3:candidates/FishLab_beta_ver01.txt > /tmp/FishLab_beta_ver01.txt
    python3 verify/round51/make_fishlab_ver02.py /tmp/FishLab_beta_ver01.txt"""
import sys, io
src = io.open(sys.argv[1], encoding='utf-8').read()
R = [
 ('// FISHLAB - beta ver01', '// FISHLAB - beta ver02'),
 ('//   verify_FishLab_beta_ver01.py checks every number against', '//   verify_FishLab_beta_ver02.py checks every number against'),
 ('''// beta ver01 (5 Dec 2026): first version.''',
  '''// beta ver02 (5 Dec 2026): what changed.  A review of beta ver01 (Codex,
//   on pull request #71) found that help page 4 said the average of
//   the rule's guesses lands close to the truth.  That holds for the
//   nets the game starts with (40 and 40: the exact average is 299.5
//   for a pond of 300 fish) and not for small nets: with nets of 10
//   and 10 the rule's largest guess is (11 x 11) - 1 = 120 fish, and
//   its exact average for a pond of 300 is 101.6.  Help pages 3 and 4
//   now say for which nets their claims hold, and help page 4 tells
//   of small nets; and the page of many ponds says so on its last
//   line when the rule's exact average is below 95% of the pond.
//   Nothing else changed.
// beta ver01 (5 Dec 2026): first version.'''),
 ('''  fjLn("less 1 (Seber, 1982).  It never divides by 0, and on average", 43, fjBLK);
  fjLn("it lands closer to the truth than M " + CHAR(215) + " C / R, which runs high.", 56, fjBLK);''',
  '''  fjLn("less 1 (Seber, 1982).  It never divides by 0.  With nets of 40", 43, fjBLK);
  fjLn("and 40 it lands closer to the truth, on average, than", 56, fjBLK);
  fjLn("M " + CHAR(215) + " C / R, which runs high.", 69, fjBLK);'''),
 ('''  fjLn("Both forms are right only when these things are true:", 74, fjRED);
  fjLn("no fish are born, die, come or go between the two nets;", 87, fjRED);
  fjLn("every fish has the same chance of being caught; tags do not", 100, fjRED);
  fjLn("fall off; and a tag does not change how a fish behaves.", 113, fjRED);
  fjLn("In this game all of them are true, so only luck, the fish", 131, fjGRAY);
  fjLn("that happen to swim into the net, makes the rule miss.", 144, fjGRAY);''',
  '''  fjLn("Both forms are right only when these things are true:", 87, fjRED);
  fjLn("no fish are born, die, come or go between the two nets;", 100, fjRED);
  fjLn("every fish has the same chance of being caught; tags do not", 113, fjRED);
  fjLn("fall off; and a tag does not change how a fish behaves.", 126, fjRED);
  fjLn("In this game all of them are true, so only luck, the fish", 144, fjGRAY);
  fjLn("that happen to swim into the net, makes the rule miss.", 157, fjGRAY);'''),
 ('''  fjLn("The guesses spread out, and a few land far too high, but", 105, fjMAG);
  fjLn("their average, the magenta line, lands close to the truth.", 118, fjMAG);
  fjLn("Set (the soft key) changes the fish and the number of", 136, fjGRAY);
  fjLn("ponds.  Settings in Menu change the nets: bigger nets", 149, fjGRAY);
  fjLn("catch more tags, and the guesses spread out less.", 162, fjGRAY);''',
  '''  fjLn("With nets of 40 and 40, the guesses spread out, and a few", 105, fjMAG);
  fjLn("land far too high, but their average, the magenta line,", 118, fjMAG);
  fjLn("lands close to the truth.", 131, fjMAG);
  fjLn("Small nets catch few tagged fish, or none.  Then the rule", 149, fjRED);
  fjLn("cannot guess high enough, and its average runs low: nets of", 162, fjRED);
  fjLn("10 and 10 fish never give a guess above 120 fish.", 175, fjRED);
  fjLn("Set changes the fish and the ponds; Settings, the nets.", 193, fjGRAY);'''),
 ('''    TEXTOUT_P("Red: the true number.  Magenta: the average guess.", G1, 6, 203, 1, fjGRAY, 308);''',
  '''    // when the exact average is below 95% of the pond, the nets are
    // too small for it, and the page says so
    IF mdMn < 0.95 * fjKN THEN
      TEXTOUT_P("These nets are small for this pond, so the rule runs low.", G1, 6, 203, 1, fjORNG, 308);
    ELSE
      TEXTOUT_P("Red: the true number.  Magenta: the average guess.", G1, 6, 203, 1, fjGRAY, 308);
    END;'''),
 ('''  TEXTOUT_P("beta ver01", G1, 244, 14, 1, fjGRAY, 64);''', '''  TEXTOUT_P("beta ver02", G1, 244, 14, 1, fjGRAY, 64);'''),
]
for a, b in R:
    assert src.count(a) == 1, (src.count(a), a[:70])
    src = src.replace(a, b)
io.open('candidates/FishLab_beta_ver02.txt', 'w', encoding='utf-8', newline='\n').write(src)
print('wrote candidates/FishLab_beta_ver02.txt: %d replacements, %d lines' % (len(R), src.count('\n')))
