"""fix_ErrorRate.py: builds ErrorRate beta ver05 from beta ver04 (round 126)"""
from pk import *
S = Prg('ErrorRate', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 126: THE FIRST SIMULATION WAS THE SAME AFTER EVERY START.  MicroPython's urandom begins at
//   the same place each time the calculator is switched on: 2,109 of 10,000 came three times out of three (Virtual
//   Calculator, 22 Dec 2026), so a class could all get one result.  It is now started from PPL's RANDOM, which differs.
''')
r('''from urandom import random
import math
''', '''from urandom import random, seed
import math
''')
r('''def main():
    mark(1)
    n = int(float(ppl("ER_PYN")) + 0.5)
''', '''def main():
    mark(1)
    # beta ver05: urandom gives the same numbers after every start; RANDOM does not
    seed(int(float(ppl("RANDOM")) * 1000000000))
    n = int(float(ppl("ER_PYN")) + 0.5)
''')
r('ErrorRate beta ver04, December 2026', 'ErrorRate beta ver05, December 2026', 2)
S.save()
