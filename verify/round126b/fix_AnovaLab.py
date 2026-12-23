"""fix_AnovaLab.py: builds AnovaLab beta ver06 from beta ver05 (round 126)"""
from pk import *
S = Prg('AnovaLab', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 126: "TUKEY p FOR THIS PAIR" SHOWED ANOTHER METHOD'S p.  It worked Tukey's p out and
//   came back to the page with the method as it was, so Beautiful - Average in the attractiveness data showed Holm's
//   0.6601 where Tukey's is 0.8985 (Virtual Calculator, 22 Dec 2026).  It now changes the method to Tukey, as "Tukey p for
//   every pair" does.  After Esc the method stays as it was.  From a page that shows no Tukey p (Table, Checks, F,
//   Dunnett) it now goes to Dots, where the pair is.
''')
r('''  IF avPTk(t1R) >= 0 THEN RETURN 0; END;
''', '''  // beta ver06: the page shows the method's p, so the method becomes Tukey
  IF avPTk(t1R) >= 0 THEN avMeth := 1; RETURN 0; END;
''')
r('''  IF avStop == 0 THEN avPTk(t1R) := MAX(0, 1 - t1F); END;
''', '''  IF avStop == 0 THEN avPTk(t1R) := MAX(0, 1 - t1F); avMeth := 1; END;
''')
r('''    IF ovA == 14 THEN av_TukeyP1(avPIx); END;
''', '''    IF ovA == 14 THEN
      av_TukeyP1(avPIx);
      // beta ver06: to a page that shows the pair's p
      IF avPIx >= 1 AND avPIx <= avNP THEN
        IF avPTk(avPIx) >= 0 AND avScr <> 3 THEN avScr := 4; END;
      END;
    END;
''')
r('"AnovaLab - beta ver05"', '"AnovaLab - beta ver06"')
S.save()
