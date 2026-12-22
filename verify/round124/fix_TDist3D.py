"""fix_TDist3D.py: builds TDist3D beta ver04 from beta ver03 (round 124)"""
from pk import *
S = Prg('TDist3D', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 124: A SENTENCE THAT WAS NOT TRUE.  A number of degrees of freedom above 1,000 was
//   refused with "past 1,000 it is the normal curve to three decimals", but at 1,001 the 5% cut-off is 1.962 and the
//   normal one 1.960.  It now says that the two curves look the same (found by ChatGPT).  No number changed.
''')
r('tdNS + " must be from 0.5 to 1,000 here.  Below 0.5 the curve is all tail, and past 1,000 it is the normal curve to three decimals."', '"Enter " + tdNS + " from 0.5 to 1,000.  Below 0.5 the curve is all tail.  Past 1,000 it looks like the normal curve."')
r('"TDist3D beta ver03, December 2026', '"TDist3D beta ver04, December 2026', 2)
S.save()
