"""fix_TestChooser.py: builds TestChooser beta ver07 from beta ver06 (round 125)"""
from pk import *
S = Prg('TestChooser', 6); r = S.r
S.head('''// beta ver07 (22 Dec 2026): Round 125: THE SOFT KEYS AFTER A RIGHT ANSWER in the quiz.  Any tap opened the details, a tap
//   on Back, Quit, Guide or Table too.  Those keys now do what they say.  The orange frame of the chosen path has no
//   inner line any more; it touched the tall letters.  Both found on the Virtual Calculator.  No test or answer changed.
''')
r('''              IF tcWaitAny() == 4 THEN
                qzRet := 0;
              ELSE
''', '''              // beta ver07: a soft key does what it says, here too
              qzK := tcWaitAny();
              qzSa := -1;
              IF qzK == -1 AND tcTY >= 218 THEN qzSa := tcSoftAct(tcSlot(tcTX)); END;
              IF qzK == 4 OR qzSa == 0 THEN
                qzRet := 0;
              ELSE
                IF qzSa > 0 AND qzSa <> 3 THEN qzRet := qzSa; END;
              END;
              IF qzRet == -1 THEN
''')
r('ndX2 - 3, ndY2 - 3, tcORNG, tcLORN);', 'ndX2 - 3, ndY2 - 3, tcLORN, tcLORN);')
S.save()
