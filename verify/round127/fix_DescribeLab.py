"""fix_DescribeLab.py: builds DescribeLab beta ver04 from beta ver03 (round 127)"""
from pk import *
S = Prg('DescribeLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: under the histogram a boundary's label
//   was left out though there was room for it (13.5 between 11.5 and 15.5); s corrected for grouping (Sheppard) is right to
//   its last digit, and so is the interquartile range, because the lines of their work take one decimal more when
//   rounding would change that digit; and the
//   title of page 1 no longer says "Table: Table C2, C3".
''')
r('''      IF blL >= blR + 6 THEN
''', '''      IF blL >= blR + 3 THEN
''')
r('''        IF ROUND(ROUND(dscRS(2), sxE) ^ 0.5, dscDd(8)) <> ROUND(dscRS(3), dscDd(8)) THEN sxS := 1; END;
      END;
''', '''        IF ROUND(ROUND(dscRS(2), sxE) ^ 0.5, dscDd(8)) <> ROUND(dscRS(3), dscDd(8)) THEN sxS := 1; END;
      END;
      // beta ver04: and at whose rounding the corrected s of row 11 is right too
      IF dscRows() == 11 AND dscGS(2) > dscW ^ 2 / 12 THEN
        sxQ := MAX(0, ROUND(dscGS(2), sxE) - ROUND(dscW ^ 2 / 12, sxE + 2));
        IF ROUND(sxQ ^ 0.5, dscDd(8)) <> ROUND((dscGS(2) - dscW ^ 2 / 12) ^ 0.5, dscDd(8)) THEN sxS := 1; END;
      END;
''')
r('''  dscFrame("Table: " + dscName);
''', '''  // beta ver04: a typed table's name begins with "Table" already
  dscFrame(IFTE(LEFT(dscName, 6) == "Table ", dscName, "Table: " + dscName));
''')
# the interquartile range is right to its last digit too
r('LOCAL dscSrc, dscName, dscNS, dscNP, dscRaw, dscSrt;', 'LOCAL dscSrc, dscName, dscNS, dscNP, dscRaw, dscSrt;\nLOCAL dscXt;')
r('''  dscDd(rwI) := rwD;
''', '''  rwD := MIN(12, rwD + dscXt);      // beta ver04: dscXt more decimals, for the quartiles
  dscDd(rwI) := rwD;
''')
r('''  sxR := 1;
  IF dscSrc == 5 THEN sxR := 0; END;
  // 1: n
''', '''  sxR := 1; dscXt := 0;
  IF dscSrc == 5 THEN sxR := 0; END;
  // 1: n
''')
r('''  sxD := MAX(dscDd(5), dscDd(6));
  dscDd(7) := sxD;
''', '''  // beta ver04: the quartiles get more decimals when their rounding
  // would change the last digit of the difference
  REPEAT
    dscRowSet(5, dscGS(5), dscRS(5), 1); dscRowSet(6, dscGS(6), dscRS(6), 1);
    sxD := MAX(dscDd(5), dscDd(6)); sxS := 0;
    IF ROUND(ROUND(dscGS(6), dscDd(6)) - ROUND(dscGS(5), dscDd(5)), sxD) <> ROUND(dscGS(6) - dscGS(5), sxD) THEN sxS := 1; END;
    IF sxR == 1 THEN
      IF ROUND(ROUND(dscRS(6), dscDd(6)) - ROUND(dscRS(5), dscDd(5)), sxD) <> ROUND(dscRS(6) - dscRS(5), sxD) THEN sxS := 1; END;
    END;
    dscXt := dscXt + 1;
  UNTIL sxS == 0 OR dscXt > 3;
  dscXt := 0;
  dscDd(7) := sxD;
''')
S.save()
