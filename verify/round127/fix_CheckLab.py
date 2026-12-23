"""fix_CheckLab.py: builds CheckLab beta ver03 from beta ver02 (round 127)"""
from pk import *
S = Prg('CheckLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: a p-value that four decimals would show
//   as 0.0500 has as many decimals as it takes to see on which side of 0.05 it lies ("0.05004"); and help page 3 names the
//   magenta line, which is not the last one of the page.
''')
r('''kzP4(p4V)
BEGIN
''', '''kzP4(p4V)
BEGIN
  LOCAL p4D;
''')
r('''  RETURN kzF(p4V, 4);
''', '''  p4D := 4;
  IF ABS(p4V - 0.05) > 0.0000001 THEN
    WHILE ROUND(p4V, p4D) == 0.05 AND p4D < 8 DO p4D := p4D + 1; END;
  END;
  RETURN kzF(p4V, p4D);
''')
r('''    kzLn("The last line of the page says which upper tail the printed", 162, kzBLUE);
''', '''    kzLn("The magenta line says which upper tail the printed", 162, kzBLUE);
''')
S.save()
