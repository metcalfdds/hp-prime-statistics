"""fix_DiceLab.py: builds DiceLab beta ver07 from beta ver06 (round 124)"""
from pk import *
S = Prg('DiceLab', 6); r = S.r
S.head('''// beta ver07 (22 Dec 2026): Round 124: AFTER A CALL WITHOUT A ROLL the page said "No rolls yet.  Tap Roll or Roll 10.",
//   though the case was decided and those buttons were gone.  It says "You made this call without a roll."  Nothing
//   else changed.
''')
r('  IF dzN == 0 THEN drS := "No rolls yet.  Tap Roll or Roll 10."; END;\n', '  IF dzN == 0 THEN drS := IFTE(dzSt == 1, "No rolls yet.  Tap Roll or Roll 10.", "You made this call without a roll."); END;\n')
r('TEXTOUT_P("beta ver06", G1, 244', 'TEXTOUT_P("beta ver07", G1, 244')
S.save()
