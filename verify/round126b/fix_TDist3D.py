"""fix_TDist3D.py: builds TDist3D beta ver05 from beta ver04 (round 126)"""
from pk import *
S = Prg('TDist3D', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 126: EVERY nu BELOW 1 STOPPED THE PROGRAM with "Error: Invalid input" (Virtual
//   Calculator, 22 Dec 2026): the key nu-, a tap on the lowest curve, and 0.5 typed.  STUDENT_CDF and STUDENT_ICDF
//   refuse fewer than 1 degree of freedom; the density STUDENT does not.  Below 1 the program now works out the tail
//   and the critical value itself (tdSer).  From 1 on nothing changed.
''')
r('''// The slice: the row nu = nu0 at 49 values of t, its peak, its
''', '''// beta ver05: the calculator's STUDENT_CDF and STUDENT_ICDF refuse
// fewer than 1 degree of freedom.  With a = nu/2, x = nu/(nu + t^2):
//   P(|T| > t) = I_x(a, 1/2) = x^a/(a B(a, 1/2)) * tdSer(a, x),
//   tdSer = 1 + the sum over n of (1/2)(3/2)..(n - 1/2)/n! a/(a + n) x^n,
// and 1/B(a, 1/2) = sqrt(nu) times the peak, STUDENT(nu, 0).  Here x is
// 0.2 or less, so 25 terms are more than enough.
tdSer(srA, srX)
BEGIN
  LOCAL srN, srC, srS;
  srC := 1; srS := 1;
  FOR srN FROM 1 TO 25 DO
    srC := srC * (srN - 0.5) / srN * srX;
    srS := srS + srC * srA / (srA + srN);
  END;
  RETURN srS;
END;

// The slice: the row nu = nu0 at 49 values of t, its peak, its
''')
r('''  LOCAL slI, slT;
  FOR slI FROM 1 TO 49 DO
''', '''  LOCAL slI, slT, slA, slK;
  FOR slI FROM 1 TO 49 DO
''')
r('''  // the mirrored form: never ICDF(1 - alpha) (Lessons Learned s3)
  tdSCr := -STUDENT_ICDF(tdNu, 0.025);
  // a lower tail, doubled: 1 - CDF would lose its digits
  tdSP2 := 2 * STUDENT_CDF(tdNu, -2);
''', '''  IF tdNu >= 1 THEN
    // the mirrored form: never ICDF(1 - alpha) (Lessons Learned s3)
    tdSCr := -STUDENT_ICDF(tdNu, 0.025);
    // a lower tail, doubled: 1 - CDF would lose its digits
    tdSP2 := 2 * STUDENT_CDF(tdNu, -2);
  ELSE
    // beta ver05: our own below 1 (tdSer).  t crit: x^a = 0.05/(K tdSer),
    // from x = 0; each round gains two digits or more, as x is 0.006 at most
    slA := tdNu / 2; slK := 2 * tdSPk / SQRT(tdNu);
    slT := tdNu / (tdNu + 4);
    tdSP2 := slK * slT^slA * tdSer(slA, slT);
    slT := 0;
    FOR slI FROM 1 TO 7 DO
      slT := (0.05 / (slK * tdSer(slA, slT)))^(1 / slA);
    END;
    tdSCr := SQRT(tdNu * (1 - slT) / slT);
  END;
''')
S.t = S.t.replace('\ntdSlice();\n', '\ntdSlice();\ntdSer();\n', 1) if '\ntdSlice();\n' in S.t else S.t
r('''  tdLn("The curves come from the calculator's own STUDENT functions,", 62, #000000h);
  tdLn("compared with the t functions of the software R.", 75, #000000h);
''', '''  tdLn("The curves come from the calculator's own STUDENT functions", 62, #000000h);
  tdLn("(below " + tdNS + " = 1 the program's own tails), compared with R.", 75, #000000h);
''')
r('TDist3D beta ver04, December 2026', 'TDist3D beta ver05, December 2026', 2)
S.save()
