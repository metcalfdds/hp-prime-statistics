"""fix_FishLab.py: builds FishLab beta ver06 from beta ver05 (round 124)"""
from pk import *
S = Prg('FishLab', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 124: NO TAG IN THE SECOND NET does not mean a big pond.  The page said "the pond must
//   be big", but two nets of 10 in a pond of 100 come back without a tag about one time in three.  It now says that
//   small nets can miss the tagged fish (found by ChatGPT).  No number changed.
''')
r('"So the tagged fish are rare, and the pond must be big."', '"Small nets can miss the tagged fish, even in a small pond."')
r('"beta ver05", G1, 244', '"beta ver06", G1, 244')
S.save()
