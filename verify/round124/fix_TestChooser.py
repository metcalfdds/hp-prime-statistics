"""fix_TestChooser.py: builds TestChooser beta ver06 from beta ver05 (round 124)"""
from pk import *
S = Prg('TestChooser', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 124: TWO SMALL POINTS from the Virtual Calculator.  In the quiz the reason for a right
//   answer stood for 0.6 seconds and was not repeated; it now stays until a key or a tap.  In the Guide the orange
//   frame of the chosen path touched the first line of two; the two lines stand a pixel closer.  No test, case or
//   answer changed.
''')
r('''    TEXTOUT_P(ndTx(1), G1, ndX1 + 8, ndY1 + 3, 1, ndFg, ndW);
    TEXTOUT_P(ndTx(2), G1, ndX1 + 8, ndY1 + 16, 1, ndFg, ndW);
''', '''    TEXTOUT_P(ndTx(1), G1, ndX1 + 8, ndY1 + 4, 1, ndFg, ndW);
    TEXTOUT_P(ndTx(2), G1, ndX1 + 8, ndY1 + 15, 1, ndFg, ndW);
''')
r('''    TEXTOUT_P(qwS, G1, 6, 181, 1, tcGRN, 308);
''', '''    TEXTOUT_P(qwS, G1, 6, 181, 1, tcGRN, 308);
    TEXTOUT_P("Right!  Any key or tap = its details, Back = menu", G1, 6, 205, 1, tcFOOT, 308);     // beta ver06
''')
r('''              tcPause(600);
              qzDr := tcDetails(tcIdFor(qzR, qzD), qzR, qzD);
              IF qzDr > 0 AND qzDr <> 3 THEN qzRet := qzDr; END;
''', '''              // beta ver06: the reason stays until a key or a tap (it stood for 0.6 seconds)
              IF tcWaitAny() == 4 THEN
                qzRet := 0;
              ELSE
                qzDr := tcDetails(tcIdFor(qzR, qzD), qzR, qzD);
                IF qzDr > 0 AND qzDr <> 3 THEN qzRet := qzDr; END;
              END;
''')
S.save()
