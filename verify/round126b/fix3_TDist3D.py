"""fix3_TDist3D.py: builds TDist3D beta ver06 from my beta ver05 of pull request 133 (commit 95b6d1b); pull request 132 had put another file on main as beta ver05"""
from pk import *
S = Prg('TDist3D', 5, '95b6d1b'); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 126: A NUMBER OF ITS OWN.  Pull request 132 brought another beta ver05 with the same
//   mend for nu below 1.  This is the file of pull request 133, whose help says so too.  Only the version number changed.
''')
r('"TDist3D beta ver05, December 2026', '"TDist3D beta ver06, December 2026', 2)
S.save()
