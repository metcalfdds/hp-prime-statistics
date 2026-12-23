"""fix2_FinanceLab.py: builds FinanceLab beta ver15 from beta ver14 (round 126, what pull request 132 had and ver14 had not)"""
from pk import *
S = Prg('FinanceLab', 14, '95b6d1b'); r = S.r
S.head('''// beta ver15 (22 Dec 2026): Round 126, from pull request 132: Break-even's Plot refuses units, a price or a cost below 0
//   whichever value was worked out last (it drew them after another key had been pressed for the answer).
''')
r('''    fyMsg("The chart needs values that a business can have, and " + fyBeNm(fyBeLit) + " came out below 0, so no chart was drawn.");
    RETURN 0;
  END;
''', '''    fyMsg("The chart needs values that a business can have, and " + fyBeNm(fyBeLit) + " came out below 0, so no chart was drawn.");
    RETURN 0;
  END;
  // beta ver15: a typed value below 0 too
  FOR bsX FROM 1 TO 4 DO
    IF fyBeV(bsX) < 0 THEN
      fyMsg("The chart needs values that a business can have, and " + fyBeNm(bsX) + " is below 0, so no chart was drawn.");
      RETURN 0;
    END;
  END;
''')
r('"beta ver14"', '"beta ver15"', 1)
S.save()
