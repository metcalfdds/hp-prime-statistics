"""fix_StatDist.py: builds StatDist beta ver04 from beta ver03 (round 124)"""
from pk import *
S = Prg('StatDist', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 124: THE POISSON FORM is titled "Poisson".  "Poisson: calls per shift" named one use
//   and confused a student who counts something else (found by ChatGPT).  No number changed.
''')
r('"Poisson: calls per shift",', '"Poisson",', 2)
S.save()
