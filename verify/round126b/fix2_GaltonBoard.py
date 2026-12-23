"""fix2_GaltonBoard.py: builds GaltonBoard beta ver05 from beta ver04 (round 126, what pull request 132 had and ver04 had not)"""
from pk import *
S = Prg('GaltonBoard', 4, '95b6d1b'); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 126, from pull request 132: THE FIRST RANDOM RUN WAS THE SAME ON EVERY NEW CALCULATOR.
//   Beta ver04 began the random numbers from RANDOM, and RANDOM itself begins at the same place on a calculator that was
//   never used or was reset.  The clock (TICKS) is added now, so two calculators differ too.
''')
r('''    # beta ver04: urandom gives the same numbers after every start; RANDOM does not
    seed(int(float(ppl("RANDOM")) * 1000000000))
''', '''    # beta ver04: urandom gives the same numbers after every start; RANDOM does not
    # beta ver05: but RANDOM does on every new calculator, so the clock is added
    seed(int(float(ppl("RANDOM")) * 1000000000) + int(float(ppl("TICKS")) + 0.5) % 1000000007)
''')
r('GaltonBoard beta ver04, December 2026', 'GaltonBoard beta ver05, December 2026', 1)
r('"GaltonBoard beta ver04"', '"GaltonBoard beta ver05"', 1)
S.save()
