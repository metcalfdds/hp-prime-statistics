"""fix_RiskLab.py: RiskLab, the small faults (round 127)"""
from pk import *
S = Prg('RiskLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: on the page of the fitted curve the red
//   line of a predictor with few values, such as 0 and 1, starts at a value that occurs, and Left and Right go from one such
//   value to the next (it stood at -0.06, 0.94 and 1.06, never at 0 or 1).  While Rossi's data are fitted, the page says "6
//   steps and a last look", as the table does after it.
''')
r('''  IF rlMode == 2 THEN rlCurX := rlLv(IP((rlM + 1) / 2)); END;
END;
''', '''  IF rlMode == 2 THEN rlCurX := rlLv(IP((rlM + 1) / 2)); END;
  // beta ver04: few values: start at the one nearest to the mean
  IF rlMode == 1 AND rlBnLo(1) == rlBnHi(1) THEN
    csV := rlBnLo(1);
    FOR csI FROM 2 TO rlBnK DO
      IF ABS(rlBnLo(csI) - rlCurX) < ABS(csV - rlCurX) - 0.000000001 THEN csV := rlBnLo(csI); END;
    END;
    rlCurX := csV;
  END;
END;

// beta ver04: where the red line goes with Left (nxD = -1) and Right
// (1): a step of nxS, or for a predictor with few values the next one.
rl_CurNx(nxD, nxS)
BEGIN
  LOCAL nxI, nxV;
  IF rlBnLo(1) == rlBnHi(1) AND rlBnK > 1 THEN
    nxV := rlCurX;
    FOR nxI FROM 1 TO rlBnK DO
      IF nxD < 0 AND rlBnLo(nxI) < rlCurX - 0.000000001 THEN nxV := rlBnLo(nxI); END;
      IF nxD > 0 AND rlBnLo(rlBnK + 1 - nxI) > rlCurX + 0.000000001 THEN nxV := rlBnLo(rlBnK + 1 - nxI); END;
    END;
    RETURN nxV;
  END;
  RETURN MAX(rlXlo, MIN(rlXhi, rlCurX + nxD * nxS));
END;
''')
r('rlCurX := MAX(rlXlo, rlCurX - cvSt);', 'rlCurX := rl_CurNx(-1, cvSt);')
r('rlCurX := MIN(rlXhi, rlCurX + cvSt);', 'rlCurX := rl_CurNx(1, cvSt);')
r('"Rossi\'s fit takes 7 passes.  Esc = stop"', '"Rossi\'s fit takes 6 steps and a last look.  Esc = stop"')
S.save()
