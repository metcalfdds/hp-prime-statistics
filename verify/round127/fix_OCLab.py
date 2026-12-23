"""fix_OCLab.py: OCLab, the small faults (round 127)"""
from pk import *
S = Prg('OCLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, small things of the Virtual Calculator check: Find n says "β < 0.0001", not "β = <
//   0.0001"; and the last help page no longer offers a next one.
''')
r('", β = " + ocP(ocCl(fnR)), 91, ocBLK);', '", β" + ocEq(ocP(ocCl(fnR))), 91, ocBLK);')
r('", β = " + ocP(ocCl(fnR)), 126, ocBLK);', '", β" + ocEq(ocP(ocCl(fnR))), 126, ocBLK);')
r('''ocP(ppV)
BEGIN
  IF ppV == 0 THEN RETURN "0.0000"; END;
  IF ppV == 1 THEN RETURN "1.0000"; END;
  IF ppV < 0.00005 THEN RETURN "< 0.0001"; END;
  IF ppV >= 0.99995 THEN RETURN "> 0.9999"; END;
  RETURN STRING(ROUND(ppV, 4), 2, 4);
END;
''', '''ocP(ppV)
BEGIN
  IF ppV == 0 THEN RETURN "0.0000"; END;
  IF ppV == 1 THEN RETURN "1.0000"; END;
  IF ppV < 0.00005 THEN RETURN "< 0.0001"; END;
  IF ppV >= 0.99995 THEN RETURN "> 0.9999"; END;
  RETURN STRING(ROUND(ppV, 4), 2, 4);
END;

// beta ver04: " = 0.2000", but " < 0.0001" and " > 0.9999" without the
// equals sign.
ocEq(eqS)
BEGIN
  IF MID(eqS, 1, 1) == "<" OR MID(eqS, 1, 1) == ">" THEN RETURN " " + eqS; END;
  RETURN " = " + eqS;
END;
''')
r('RETURN ocPgEnd(STRING(hgI, 2, 0) + "/6, right or tap = next page, left = the one before, Esc = back");', 'RETURN ocPgEnd(IFTE(hgI == 6, "6/6, the last page.  Left = the one before, any other key = back", STRING(hgI, 2, 0) + "/6, right or tap = next page, left = the one before, Esc = back"));')
S.save()
