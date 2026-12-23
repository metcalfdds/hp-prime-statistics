"""fix_StatDist.py: builds StatDist beta ver05 from beta ver04 (round 126)"""
from pk import *
S = Prg('StatDist', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 126: STUDENT'S t WITH A df BELOW 1 STOPPED THE PROGRAM with "Error: Invalid input"
//   (Virtual Calculator, 22 Dec 2026).  The form takes every df above 0, but STUDENT_CDF refuses fewer than 1; the note
//   of v2.7b below, that all of Student's t takes any df, is right for the density only.  Below 1 the area now comes
//   from the program's own incomplete beta (st_tTail).  From 1 on nothing changed.
//   - AN x, a OR b FAR FROM THE CURVE stretched the plot until the curve was thinner than a pixel, and the picture was
//     empty.  A value more than 10 windows away no longer stretches it; the probability was and is right.
''')
r('''// ---- hypergeometric probability by COMB ----
''', '''// ---- beta ver05: Student's t with fewer than 1 degree of freedom ----
// P(T > ttT) for ttT >= 0; STUDENT_CDF refuses such a df.  The smaller
// of x^2/(df + x^2) and df/(df + x^2) goes in, so no digits cancel.
st_tTail(ttN, ttT)
BEGIN
  LOCAL ttQ;
  ttQ := ttT*ttT;
  IF ttQ < ttN THEN RETURN 0.5 - 0.5*st_betaI(0.5, ttN/2, ttQ/(ttN + ttQ)); END;
  RETURN 0.5*st_betaI(ttN/2, 0.5, ttN/(ttN + ttQ));
END;

// ---- hypergeometric probability by COMB ----
''')
r('''    IF dId == 7 THEN RETURN STUDENT_CDF(pr1, dX); END;
''', '''    IF dId == 7 THEN
      // beta ver05: STUDENT_CDF refuses a df below 1
      IF pr1 < 1 THEN
        IF dX > 0 THEN RETURN 1 - st_tTail(pr1, dX); END;
        RETURN st_tTail(pr1, -dX);
      END;
      RETURN STUDENT_CDF(pr1, dX);
    END;
''')
r('''    IF dId == 7 THEN RETURN STUDENT_CDF(pr1, -dX); END;
''', '''    IF dId == 7 THEN
      IF pr1 < 1 THEN                    // beta ver05, as in st_cdf
        IF dX < 0 THEN RETURN 1 - st_tTail(pr1, -dX); END;
        RETURN st_tTail(pr1, dX);
      END;
      RETURN STUDENT_CDF(pr1, -dX);
    END;
''')
r('''        IF stAv < fiLo THEN fiLo := stAv - 0.05*fiW; END;
        IF stBv > fiHi THEN fiHi := stBv + 0.05*fiW; END;
      ELSE
        IF stXv < fiLo THEN fiLo := stXv - 0.05*fiW; END;
        IF stXv > fiHi THEN fiHi := stXv + 0.05*fiW; END;
''', '''        // beta ver05: not for a value more than 10 windows away, or the
        // curve gets thinner than a pixel and the picture is empty
        IF stAv < fiLo AND fiLo - stAv <= 10*fiW THEN fiLo := stAv - 0.05*fiW; END;
        IF stBv > fiHi AND stBv - fiHi <= 10*fiW THEN fiHi := stBv + 0.05*fiW; END;
      ELSE
        IF stXv < fiLo AND fiLo - stXv <= 10*fiW THEN fiLo := stXv - 0.05*fiW; END;
        IF stXv > fiHi AND stXv - fiHi <= 10*fiW THEN fiHi := stXv + 0.05*fiW; END;
''')
S.save()
