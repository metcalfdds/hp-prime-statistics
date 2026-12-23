"""fix2_NormExplorer.py: builds NormExplorer beta ver04 from beta ver03 (round 126, what pull request 132 had and ver03 had not)"""
from pk import *
S = Prg('NormExplorer', 3, '95b6d1b'); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 126, from pull request 132: THE FIRST RANDOM RUN WAS THE SAME ON EVERY NEW CALCULATOR.
//   Beta ver03 began the random numbers from RANDOM, and RANDOM itself begins at the same place on a calculator that was
//   never used or was reset.  The clock (TICKS) is added now, so two calculators differ too.
''')
r('''    _start(int(float(ppl("RANDOM")) * 1000000000))
''', '''    # beta ver04: RANDOM begins at the same place on every new
    # calculator, so the clock is added
    _start(int(float(ppl("RANDOM")) * 1000000000) + int(float(ppl("TICKS")) + 0.5) % 1000000007)
''')
r('NormExplorer beta ver03, Dec 2026', 'NormExplorer beta ver04, Dec 2026', 1)
r('NormExplorer beta ver03, December 2026', 'NormExplorer beta ver04, December 2026', 1)
S.save()
