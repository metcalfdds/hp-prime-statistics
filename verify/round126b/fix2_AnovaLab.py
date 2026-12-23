"""fix2_AnovaLab.py: builds AnovaLab beta ver07 from beta ver06 (round 126, what pull request 132 had and ver06 had not)"""
from pk import *
S = Prg('AnovaLab', 6, '95b6d1b'); r = S.r
S.head('''// beta ver07 (22 Dec 2026): Round 126, from pull request 132: "TUKEY p FOR THIS PAIR" opens its page at once.  Beta ver06
//   changed the method to Tukey there, and so a question about q crit (up to a minute's work on a G1) came first, that
//   nobody had asked for.  The page says where q crit is to be had: More - Tukey p.  No formula changed.
''')
r('IF avPTk(t1R) >= 0 THEN avMeth := 1; RETURN 0; END;', 'IF avPTk(t1R) >= 0 THEN avMeth := 1; IF avQc == -1 THEN avQc := -2; END; RETURN 0; END;')
r('IF avStop == 0 THEN avPTk(t1R) := MAX(0, 1 - t1F); avMeth := 1; END;', '''IF avStop == 0 THEN
    avPTk(t1R) := MAX(0, 1 - t1F); avMeth := 1;
    IF avQc == -1 THEN avQc := -2; END;      // beta ver07: q crit is not asked for on top of it
  END;''')
r('"AnovaLab - beta ver06"', '"AnovaLab - beta ver07"', 1)
S.save()
