"""fix_TrendTest.py: TrendTest, the small faults (round 127)"""
from pk import *
S = Prg('TrendTest', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check, all with very large tables: the numbers on
//   the axis of the OR plot keep clear of each other; the last score under a plot stays on the screen; an odds ratio from
//   10,000,000 up is shown as 1.2E9, one from 100,000 up without decimals; and two long lines (Pearson = trend +
//   departure, and an exact fraction) are whole.  Scores close together (1, 2 and 1,000) are
//   no longer written on each other under the plots: one that would lie on another is left out.
''')
r('''  IF osV >= 100 THEN RETURN STRING(osV, 2, 1); END;
''', '''  LOCAL osE;
  IF osV >= 10000000 THEN
    osE := FLOOR(LOG(osV));
    IF ROUND(osV / 10 ^ osE, 1) >= 10 THEN osE := osE + 1; END;
    RETURN STRING(ROUND(osV / 10 ^ osE, 1), 2, 1) + "E" + STRING(osE, 2, 0);
  END;
  IF osV >= 100000 THEN RETURN STRING(ROUND(osV, 0), 2, 0); END;
  IF osV >= 100 THEN RETURN STRING(osV, 2, 1); END;
''')
r('trCm(trFx(trX2P, 3)) + " = trend " + trCm(trFx(trX2T, 3)) + " + departure " + trCm(trFx(trX2D, 3))', 'trCm(trFx(trX2P, IFTE(trX2P < 10000, 3, 1))) + " = trend " + trCm(trFx(trX2T, IFTE(trX2P < 10000, 3, 1))) + " + departure " + trCm(trFx(trX2D, IFTE(trX2P < 10000, 3, 1)))')
r('''    TEXTOUT_P(trCm(clL(clI)), G1, 10, clYy, 1, clC, 302);
''', '''    // beta ver05: with its commas only when they have room
    TEXTOUT_P(IFTE(3 * DIM(clL(clI)) + 3 * DIM(trCm(clL(clI))) > 312, clL(clI), trCm(clL(clI))), G1, 10, clYy, 1, clC, 302);
''')
r('TEXTOUT_P(trCm(trXStr(trX(dpI))), G1, dpX - 8, trPB + 5, 1, trGRAY, 40);', 'TEXTOUT_P(trCm(trXStr(trX(dpI))), G1, MIN(dpX - 8, 317 - 6 * DIM(trCm(trXStr(trX(dpI))))), trPB + 5, 1, trGRAY, 50);')
r('TEXTOUT_P(trCm(trXStr(trX(doI))), G1, doX - 8, trPB + 6, 1, trGRAY, 40);', 'TEXTOUT_P(trCm(trXStr(trX(doI))), G1, MIN(doX - 8, 317 - 6 * DIM(trCm(trXStr(trX(doI))))), trPB + 6, 1, trGRAY, 50);')
r('  LOCAL doD, doM, doTk, doS, doV, doMul;\n', '  LOCAL doD, doM, doTk, doS, doV, doMul;\n  LOCAL doLs;\n')
r('''  doMul := {1, 2, 5};
''', '''  doMul := {1, 2, 5};
  doLs := 1000;                      // beta ver05: where the last number stands
''')
r('''    FOR doM FROM 1 TO 3 DO
      doTk := doD + LOG(doMul(doM));
''', '''    FOR doM FROM 1 TO IFTE(doLhi - doLlo > 4, 1, 3) DO
      doTk := doD + LOG(doMul(doM));
''')
r('''        doV := doMul(doM) * 10^doD;
        IF doV >= 1 THEN
          TEXTOUT_P(trCm(STRING(doV, 2, 0)), G1, 6, doY - 5, 1, trGRAY, 38);
        ELSE
          TEXTOUT_P(trCm(STRING(doV, 2, MAX(1, -doD))), G1, 6, doY - 5, 1, trGRAY, 38);
        END;
''', '''        doV := doMul(doM) * 10^doD;
        IF doLs - doY >= 11 THEN
          doLs := doY;
          IF doV >= 1000000 THEN
            TEXTOUT_P(STRING(doMul(doM), 2, 0) + "E" + STRING(doD, 2, 0), G1, 6, doY - 5, 1, trGRAY, 38);
          ELSE
            IF doV >= 1 THEN
              TEXTOUT_P(trCm(STRING(doV, 2, 0)), G1, 6, doY - 5, 1, trGRAY, 40);
            ELSE
              TEXTOUT_P(IFTE(doD < -4, STRING(doMul(doM), 2, 0) + "E" + STRING(doD, 2, 0), trCm(STRING(doV, 2, MAX(1, -doD)))), G1, 6, doY - 5, 1, trGRAY, 38);
            END;
          END;
        END;
''')
# scores close together (doses 1, 2 and 1,000): one routine draws the ticks and the scores of both plots, and a score that would lie on another is left out
r('''trDrawProp(dpF)
BEGIN
''', '''trXLabs(xlY)
BEGIN
  LOCAL xlI, xlX, xlT, xlP, xlE, xlZ;
  xlE := -9;                         // where the label before ends
  xlT := trCm(trXStr(trX(trK)));     // the last score is always written
  xlZ := MIN(trPxOf(trX(trK), trXlo, trXhi) - 8, 317 - 6 * DIM(xlT));
  FOR xlI FROM 1 TO trK DO
    xlX := trPxOf(trX(xlI), trXlo, trXhi);
    LINE_P(G1, xlX, trPB, xlX, trPB + 3, #000000h);
    xlT := trCm(trXStr(trX(xlI)));
    xlP := MIN(xlX - 8, 317 - 6 * DIM(xlT));
    IF xlI == trK OR (xlP >= xlE AND xlP + 6 * DIM(xlT) <= xlZ) THEN
      TEXTOUT_P(xlT, G1, xlP, xlY, 1, trGRAY, 50);
      xlE := xlP + 6 * DIM(xlT);
    END;
  END;
END;

trDrawProp(dpF)
BEGIN
''')
r('''  FOR dpI FROM 1 TO trK DO
    dpX := trPxOf(trX(dpI), trXlo, trXhi);
    LINE_P(G1, dpX, trPB, dpX, trPB + 3, #000000h);
    TEXTOUT_P(trCm(trXStr(trX(dpI))), G1, MIN(dpX - 8, 317 - 6 * DIM(trCm(trXStr(trX(dpI))))), trPB + 5, 1, trGRAY, 50);
  END;
''', '''  trXLabs(trPB + 5);
''')
r('''  FOR doI FROM 1 TO trK DO
    doX := trPxOf(trX(doI), trXlo, trXhi);
    LINE_P(G1, doX, trPB, doX, trPB + 3, #000000h);
    TEXTOUT_P(trCm(trXStr(trX(doI))), G1, MIN(doX - 8, 317 - 6 * DIM(trCm(trXStr(trX(doI))))), trPB + 6, 1, trGRAY, 50);
  END;
''', '''  trXLabs(trPB + 6);
''')
S.save()
