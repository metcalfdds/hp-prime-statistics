"""fix_NetLab.py: NetLab, the small faults (round 127)"""
from pk import *
S = Prg('NetLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: two message boxes needed six lines and
//   the calculator shows five, so what to do next was cut off; and Help in the menu opens at the page about the screen, as
//   the touch key does.
''')
r('"With these tables, that cannot happen together with what is already known, because its probability is 0, so nothing was changed.  Tap Forget first to say that nothing is known."', '"That cannot happen together with what is already known, so nothing was changed.  Tap Forget first to say that nothing is known."')
r('"With these numbers, what is known now could not happen, because its probability would be 0, so nothing was changed.  Use Forget on the network first, and then type them again."', '"With these numbers, what is known now could not happen, so nothing was changed.  Use Forget on the network first, then type them again."')
r('''  IF muI == 7 THEN nwHelp(1); END;
''', '''  IF muI == 7 THEN nwHelp(IFTE(SIZE(nwOrd) > 0, 4, IFTE(nwNt == 2, 7, 1))); END;
''')
S.save()
