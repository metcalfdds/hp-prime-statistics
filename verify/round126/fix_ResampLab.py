"""fix_ResampLab.py: builds ResampLab beta ver06 from beta ver05 (round 126)"""
from pk import *
S = Prg('ResampLab', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 126: "BCa details" STOPPED THE PROGRAM with "Error: Invalid input" (Virtual
//   Calculator, 22 Dec 2026).  The page looks for the word "stopped" in the reason why there is no a, and when there
//   is an a that text is empty: INSTRING refuses an empty first text.  It is looked at only when it holds something.
//   No number changed.
''')
r('''  LOCAL bpZa, bpS, bpLo, bpHi, bpI, bpY;
''', '''  LOCAL bpZa, bpS, bpLo, bpHi, bpI, bpY;
  LOCAL bpE;
''')
r('''  IF INSTRING(rsJkW, "stopped") > 0 THEN
    bpY := rs_Para("Jackknife''', '''  // beta ver06: INSTRING refuses an empty first text, and rsJkW is empty when nothing went wrong
  bpE := 0;
  IF DIM(rsJkW) > 0 THEN bpE := INSTRING(rsJkW, "stopped"); END;
  IF bpE > 0 THEN
    bpY := rs_Para("Jackknife''')
r('''    IF INSTRING(rsJkW, "stopped") == 0 THEN bpY''', '''    IF bpE == 0 THEN bpY''')
r('Metcalf; beta ver05 22 Dec 2026"', 'Metcalf; beta ver06 22 Dec 2026"')
S.save()
