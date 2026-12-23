"""fix2_ErrorRate.py: builds ErrorRate beta ver06 from beta ver05 (round 126, what pull request 132 had and ver05 had not)"""
from pk import *
S = Prg('ErrorRate', 5, '95b6d1b'); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 126, from pull request 132: the word "density" is left out where it lay under the label
//   of the upper bound.  And THE FIRST SIMULATION WAS THE SAME ON EVERY NEW CALCULATOR: beta ver05 began the random numbers
//   from RANDOM, and RANDOM itself begins at the same place on a calculator that was never used or was reset.  The clock
//   (TICKS) is added now.  No formula changed.
''')
r('  TEXTOUT_P("density", G1, erlPL + 3, erlPT + 2, 1, erlGRAY, 50);\n', '''  // beta ver06: left out where the label of the upper bound stands
  IF erlBX(erlBUp) > erlPL + 80 THEN TEXTOUT_P("density", G1, erlPL + 3, erlPT + 2, 1, erlGRAY, 50); END;
''')
r('"ErrorRate beta ver05, December 2026. Roger D. Metcalf, written"', '"ErrorRate beta ver06, December 2026. Roger D. Metcalf, written"', 1)
r('"ErrorRate beta ver05, December 2026"', '"ErrorRate beta ver06, December 2026"', 1)
r('''    seed(int(float(ppl("RANDOM")) * 1000000000))
''', '''    # beta ver06: but RANDOM does on every new calculator, so the clock is added
    seed(int(float(ppl("RANDOM")) * 1000000000) + int(float(ppl("TICKS")) + 0.5) % 1000000007)
''')
S.save()
