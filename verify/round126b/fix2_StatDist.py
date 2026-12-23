"""fix2_StatDist.py: builds StatDist beta ver06 from beta ver05 (round 126, what pull request 132 had and ver05 had not)"""
from pk import *
S = Prg('StatDist', 5, '95b6d1b'); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 126, from pull request 132: an x, a or b that is not on the plot is named at that edge
//   ("<< x is off the plot"), and the arrows and the zoom keep the curve in view when the value is more than 5 windows
//   away (they went after it, to an empty picture).  The probability was and is right.
//  stFA, stFB  (beta ver06) the window before it is stretched to show x, a or b
''')
r('LOCAL stId, stPar, stTl, stXv, stAv, stBv;\n', """LOCAL stId, stPar, stTl, stXv, stAv, stBv;
LOCAL stFA, stFB;                    // beta ver06
""")
r("// ---- beta ver05: Student's t with fewer than 1 degree of freedom ----\n", """// ---- beta ver06: 1 = a value more than 5 of the curve's own windows
// away.  The plot does not go after it: the curve would be thinner than
// a pixel.
st_Far(faV)
BEGIN
  IF stDisc == 1 THEN RETURN 0; END;
  IF faV < stFA - 5*(stFB - stFA) OR faV > stFB + 5*(stFB - stFA) THEN RETURN 1; END;
  RETURN 0;
END;

// ---- beta ver05: Student's t with fewer than 1 degree of freedom ----
""")
r("    fiLo := fiW(1); fiHi := fiW(2);\n", """    fiLo := fiW(1); fiHi := fiW(2);
    stFA := fiLo; stFB := IFTE(fiHi > fiLo, fiHi, fiLo + 1);      // beta ver06, for st_Far
""")
r('''        // beta ver05: not for a value more than 10 windows away, or the
''', '''        // beta ver05: not for a value far away (st_Far, beta ver06), or the
''')
for a_ in ('stAv', 'stXv'): r('IF %s < fiLo AND fiLo - %s <= 10*fiW THEN' % (a_, a_), 'IF %s < fiLo AND st_Far(%s) == 0 THEN' % (a_, a_))
for a_ in ('stBv', 'stXv'): r('IF %s > fiHi AND %s - fiHi <= 10*fiW THEN' % (a_, a_), 'IF %s > fiHi AND st_Far(%s) == 0 THEN' % (a_, a_))
r('  IF mkPx < stPL OR mkPx > stPR THEN RETURN 0; END;\n', '''  // beta ver06: a value outside the window is named at that edge
  IF mkPx < stPL THEN TEXTOUT_P("<< " + st_Cm(mkL) + " is off the plot", G1, stPL + 3, stPT + IFTE(mkL == "b", 25, 14), 1, stRED, 110); RETURN 0; END;
  IF mkPx > stPR THEN TEXTOUT_P(st_Cm(mkL) + " is off the plot >>", G1, stPR - 106, stPT + IFTE(mkL == "b", 25, 14), 1, stRED, 110); RETURN 0; END;
''')
r('  IF paV >= stLo AND paV <= stHi THEN RETURN 0; END;\n', '''  IF paV >= stLo AND paV <= stHi THEN RETURN 0; END;
  IF st_Far(paV) == 1 THEN RETURN 0; END;      // beta ver06: the plot stays on the curve
''')
r('  IF stTl == 3 THEN zmC := (stAv + stBv)/2; ELSE zmC := stXv; END;\n', '''  IF stTl == 3 THEN zmC := (stAv + stBv)/2; ELSE zmC := stXv; END;
  IF st_Far(zmC) == 1 THEN zmC := (stLo + stHi)/2; END;      // beta ver06
''')
r('stFW := 1; stWK := {};', 'stFW := 1; stFA := 0; stFB := 1; stWK := {};')
S.save()
