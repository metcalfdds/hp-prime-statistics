"""fix_GaltonBoard.py: builds GaltonBoard beta ver04 from beta ver03 (round 126)"""
from pk import *
S = Prg('GaltonBoard', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 126: "FILL TO 5,000" WAS THE SAME AFTER EVERY START.  MicroPython's urandom begins at the
//   same place each time the calculator is switched on, so the nine bins came out the same three times out of three
//   (Virtual Calculator, 22 Dec 2026).  It is now started from PPL's RANDOM, which differs, as the other drops do.
''')
r('''from urandom import random, getrandbits
''', '''from urandom import random, getrandbits, seed
''')
r('''def main():
    R = int(float(ppl("GB_R")) + 0.5)
''', '''def main():
    # beta ver04: urandom gives the same numbers after every start; RANDOM does not
    seed(int(float(ppl("RANDOM")) * 1000000000))
    R = int(float(ppl("GB_R")) + 0.5)
''')
r('"GaltonBoard beta ver03, December 2026.', '"GaltonBoard beta ver04, December 2026.'); r('gbLn("GaltonBoard beta ver03"', 'gbLn("GaltonBoard beta ver04"')
S.save()
