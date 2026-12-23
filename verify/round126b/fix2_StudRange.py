"""fix2_StudRange.py: builds StudRange beta ver06 from beta ver05 (round 126, what pull request 132 had and ver05 had not)"""
from pk import *
S = Prg('StudRange', 5, '95b6d1b'); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 126, from pull request 132: the p-VALUE with more than 10 means uses twice the intervals,
//   so that its fifth decimal is right too (100 means, df 3, q 7: it read 0.32895 for 0.32896).  It takes about three
//   times as long there.  The last line of the box after Quit has room for its last word, Python.
//   And THE FIRST SIMULATION WAS THE SAME ON EVERY NEW CALCULATOR: beta ver05 began the random numbers from RANDOM, and
//   RANDOM itself begins at the same place on a calculator that was never used or was reset.  The clock is added now.
''')
r('        p = 1.0 - scdf(num("SR_Q"), k, v)\n', '''        # beta ver06: twice the intervals for more than 10 means
        if k > 10:
            p = 1.0 - scdf(num("SR_Q"), k, v, 128, 192)
        else:
            p = 1.0 - scdf(num("SR_Q"), k, v)
''')
r('RETURN qsS+" (engine: "+SR_ENGINE+")";', 'RETURN qsS+IFTE(SR_ENGINE=="none",""," ("+SR_ENGINE+")");')
r('''    # calculator; PPL's RANDOM does not
    seed(int(num("RANDOM") * 1000000000))
''', '''    # calculator; PPL's RANDOM does not
    # beta ver06: but RANDOM does on every new calculator: the clock too
    seed(int(num("RANDOM") * 1000000000) + int(num("TICKS") + 0.5) % 1000000007)
''')
S.save()
