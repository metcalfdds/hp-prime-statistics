"""fix3_ResampLab.py: builds ResampLab beta ver07 from my beta ver06 of pull request 133 (commit 95b6d1b); pull request 132 had put another file on main as beta ver06"""
from pk import *
S = Prg('ResampLab', 6, '95b6d1b'); r = S.r
S.head('''// beta ver07 (22 Dec 2026): Round 126: A NUMBER OF ITS OWN.  Pull request 132 brought another beta ver06 with the same
//   mend of "BCa details".  This is the file of pull request 133, with the right z0 on that page as well.  Only the
//   version number changed.
''')
r('"(C) 2026 Roger D. Metcalf; beta ver06 22 Dec 2026"', '"(C) 2026 Roger D. Metcalf; beta ver07 22 Dec 2026"', 1)
S.save()
