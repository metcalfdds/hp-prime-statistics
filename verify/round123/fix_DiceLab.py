"""fix_DiceLab.py: builds DiceLab beta ver06 from beta ver05 (round 123)"""
from pk import *
S = Prg('DiceLab', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 123: TEN ROLLS COST ONE POINT.  Roger, 22 Dec 2026, of the eleven changes that the
//   testing had brought up: "Make all 11".  A roll used to cost 1 point, so that for a die loaded 1 time in 4 the best
//   play was to guess at once.  Now every 10 rolls cost 1 point (one roll, 0.1), so that gathering evidence pays:
//   30 rolls cost 3 points and win back about 8 on average, and 150 to 200 rolls score best.  Help 1/6 says so, and that
//   for a die loaded 1 time in 5 no fixed number of rolls pays (exact sums: verify/round123).  Points can have one
//   decimal now.  A right call still wins 50 and a wrong call still costs 50.
''')
r('//   like, then decide.  Each roll costs a point, and a wrong\n', '//   like, then decide.  Ten rolls cost a point, and a wrong\n')
r('//   Points: each roll costs 1; a right call wins 50; a wrong call costs\n', '//   Points: 10 rolls cost 1; a right call wins 50; a wrong call costs\n')
r('// Rolls the die r times; each roll costs a point.  At most 1,000 rolls\n', '// Rolls the die r times; ten rolls cost a point.  At most 1,000 rolls\n')
r('  dzPts := dzPts - rnR;\n', '  dzPts := ROUND(dzPts - rnR / 10, 1);            // beta ver06\n')
r('''// A whole number with its sign: "+82", "-24" (the minus sign that
// STRING writes), "0".
dzSg(sgV)
BEGIN
  IF sgV > 0 THEN RETURN "+" + dzF(sgV, 0); END;
  RETURN dzF(sgV, 0);
END;
''', '''// Points as text: whole, or with one decimal ("0.3").
dzPt(ptV)
BEGIN
  RETURN dzF(ptV, IFTE(FP(ROUND(ptV, 1)) == 0, 0, 1));
END;

// Points with their sign: "+49.7", "-24" (the minus sign that
// STRING writes), "0".
dzSg(sgV)
BEGIN
  IF sgV > 0 THEN RETURN "+" + dzPt(sgV); END;
  RETURN dzPt(sgV);
END;
''')
r('"Each roll costs 1 point; a right call wins 50."', '"Ten rolls cost 1 point; a right call wins 50."')
r('"right!  50 points, less " + dzPl(dzN, "roll") + "."', '"right!  50 points, less " + dzPt(dzN / 10) + " for rolls."')
r('dzMn + "50 points, less " + dzPl(dzN, "roll") + "."', 'dzMn + "50 points, less " + dzPt(dzN / 10) + " for rolls."')
r('''  dzLn("Points: each roll costs 1, a right call wins 50, and a wrong", 87, dzGRN);
  dzLn("call costs 50.  Evidence costs something, and so does a wrong", 100, dzGRN);
  dzLn("decision.  A lightly loaded die is hard to catch: for 1 time in", 113, dzGRN);
  dzLn("4, 30 rolls cost 30 points and win back at most about 8 on", 126, dzGRN);
  dzLn("average: you are right more often, but you score less.", 139, dzGRN);
''', '''  dzLn("Points: 10 rolls cost 1 (one roll, 0.1), a right call wins 50,", 87, dzGRN);
  dzLn("and a wrong call costs 50.  For a die loaded 1 time in 4, 30", 100, dzGRN);
  dzLn("rolls cost 3 points and win back about 8 on average; 150 to", 113, dzGRN);
  dzLn("200 rolls score best.  A die loaded 1 time in 5 is so hard to", 126, dzGRN);
  dzLn("catch that no fixed number of rolls pays for itself.", 139, dzGRN);
''')
r('"beta ver05", G1', '"beta ver06", G1')
r('"Each roll costs a point, a right call wins 50, and a wrong"', '"Ten rolls cost a point, a right call wins 50, and a wrong"')
r('"; points " + dzF(dzPts, 0) +', '"; points " + dzPt(dzPts) +')
S.save()
META = dict(changed=[('Ten rolls cost one point.', 'A roll used to cost 1 point, and for a die loaded 1 time in 4 the best play was then to guess at once. Now one roll costs 0.1 point, so points can have one decimal, and gathering evidence pays: 30 rolls cost 3 points and win back about 8 on average. The rolling page, the opening page and help page 1 say it.')],
  same='Everything else is as it was: the dice, chi-square, p, Record, Many, the settings and `DI_VALS`, whose second number, the points, can now have a decimal.',
  book=['Every place that says "each roll costs 1 point" now needs "10 rolls cost 1 point", and example scores change with it.'],
  choice={'A roll costs 1 point and a call is worth 50': ('Ten rolls cost 1 point and a call is worth 50', 'Help page 1: 10 rolls cost 1 (one roll, 0.1); for a die loaded 1 time in 4, 30 rolls cost 3 points and win back about 8 on average')},
  limits='The best number of rolls was worked out for a player who judges as well as the counts allow.',
  steps=['The opening page says "Ten rolls cost a point". Any key; Roll: the points read -0.1.', 'Roll 10, then Fair or Loaded: the green line reads "50 points, less 1.1 for rolls." and is whole.', 'Menu, Next die; Roll once, call; Help page 1: every line is whole.'])
