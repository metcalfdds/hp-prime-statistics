"""fix_SurvLab.py: SurvLab, the small faults (round 127)"""
from pk import *
S = Prg('SurvLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: in the life table's plot the tallest bar
//   covered the feet of the line above it; the sentence under the table says that its percentage is an estimate when people
//   left the study before the end; one person still followed "counts", not "count"; and on the median page a tap on the plot
//   speaks of the bars only when there are bars.
''')
r('lpH := IP(svLQ(lpI) / lpQm * 36 + 0.5);', 'lpH := IP(svLQ(lpI) / lpQm * 32 + 0.5);')
r('''" still followed at " + sv_Cm(sv_TS(svLB(svLK))) + " count in full."''', '''" still followed at " + sv_Cm(sv_TS(svLB(svLK))) + IFTE(svLF(svLK) == 1, " counts in full.", " count in full.")''')
r('''  // beta ver03: the table in a sentence; the rows stand beside the rule for n'
  TEXTOUT_P("By " + sv_Cm(sv_TS(svLB(ltL))) + sv_Un() + ", " + ''', '''  // beta ver03: the table in a sentence; the rows stand beside the rule for n'
  // beta ver04: "about" when somebody left before, because 1 - S is then an estimate and not a count
  ltS := "";
  FOR ltI FROM 1 TO ltL DO IF svLC(ltI) > 0 AND svLS(ltL) < 1 THEN ltS := "about "; END; END;
  TEXTOUT_P("By " + sv_Cm(sv_TS(svLB(ltL))) + sv_Un() + ", " + ltS + ''')
r('''". Bars: each group's 95% CI";''', '''".";''')
r('''  LOCAL qdH;
  IF svNG == 2 THEN qdRw''', '''  LOCAL qdH, qdBr;
  qdBr := 0;                         // beta ver04: is there a bar?
  IF svNG == 2 THEN qdRw''')
r('''    IF qdL(qdR) >= 0 THEN
      qdX1 := sv_XP(qdL(qdR));
''', '''    IF qdL(qdR) >= 0 THEN
      qdBr := 1;
      qdX1 := sv_XP(qdL(qdR));
''')
r('''    TEXTOUT_P(svInfo, G1, 4, 196, 1, svInfC, 314);''', '''    TEXTOUT_P(svInfo + IFTE(qdBr == 1 AND LEFT(svInfo, 8) == "Red dots", " Bars: each group's 95% CI", ""), G1, 4, 196, 1, svInfC, 314);''')
S.save()
