"""fix_TTestLab.py: TTestLab beta ver06 from beta ver05, and TTestLabG beta ver05 from beta ver04, the general version, with the
same changes (round 129): six of Hewlett-Packard's published examples"""
from pk import *
CREDIT = '''// Written with AI assistance. The concept, direction, decisions and all
//   hardware testing are Roger D. Metcalf's; the code, drafting and
//   source-checking were done with Anthropic's Claude, October to
//   December 2026 (beta ver%02d: Claude Opus 5.6).
//
// HP'S PUBLISHED EXAMPLES (Examples, HP's published examples).  The
//   numbers of six worked examples are Hewlett-Packard's own, from the
//   books of its programs; the page of each names its book, HP's answer
//   and this program's.  No HP program is in this file.
//   1 HP 9100A/B Stat-Pac, Vol. I, 09100-70800, program III-2, page 6;
//     HP-65 Stat Pac 1, 00065-90212, 1974, page 65; HP-55 Statistics
//     Programs, 00055-90004, 1974, page 89; Step-by-Step Solutions:
//     Probability and Statistics (HP-28S and HP-28C), 00028-90104,
//     1988, pages 61 and 62
//   2 HP 9100A/B Stat-Pac, Vol. I, program III-1, page 2; HP-55
//     Statistics Programs, page 92
//   3 HP-55 Statistics Programs, page 109; HP-65 Stat Pac 2, 1975,
//     page 74
//   4 HP 9100A/B Stat-Pac, Vol. I, program III-3, page 9
//   5 HP-55 Statistics Programs, page 95; HP-65 Stat Pac 2, page 67
//   6 HP-75 Users' Library Solutions: Test Statistics, 00075-90076,
//     page 2 (its program is by George and Richard Rankin)
//
'''
HEAD = '''// beta ver%02d (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLES.  Roger, 22 Dec 2026: "I think that it's cool to use the
//   old HP examples--and credit them too please" and "Yes please add many of the HP examples".  Both example menus have
//   a new item, HP's published examples, with six of them: five pairs, two means (pooled and separate variances), and
//   three one-sample tests.  Each opens on a page with the book, its part number and page, the answer that HP printed
//   and the one that this program works out; then the five steps, as for every example.  Step 1 names the book.  No
//   formula, no test and no older example changed.
'''
DATA = ''' // ---- (beta ver06) Hewlett-Packard's published examples, 11 to 16 ----
 IF ek == 11 THEN
  ttTY := 3; ttSRC := 2; ttTL := 0; ttAL := 0.05;
  ttX1 := {14,17.5,17,17.5,15.4};
  ttX2 := {17,20.7,21.6,20.9,17.2};
  ttK1 := 1; ttK2 := 1;
  ttG1 := "HP's x"; ttG2 := "HP's y";
  ttDV := "Data: HP 9100A/B Stat-Pac, Vol. I, III-2, page 6";
 END;
 IF ek == 12 OR ek == 13 THEN
  // the same two samples: with pooled variances, and with separate ones
  ttTY := ek-11; ttSRC := 2; ttTL := 0; ttAL := 0.05;
  ea := tt_MSN({79,84,108,114,120,103,122,120});
  eb := tt_MSN({91,103,90,113,108,87,100,80,99,54});
  ttM1 := ea(1); ttS1 := ea(2); ttN1 := ea(3);
  ttM2 := eb(1); ttS2 := eb(2); ttN2 := eb(3);
  ttG1 := "HP's x"; ttG2 := "HP's y";
  ttDV := "Data: HP 9100A/B Stat-Pac, Vol. I, III-1, page 2";
  IF ek == 13 THEN ttDV := "Data: HP-55 Statistics Programs (1974), page 109"; END;
 END;
 IF ek == 14 THEN
  ttTY := 4; ttSRC := 1; ttTL := 0; ttAL := 0.05;
  ttMO := 175; ttSO := 25; ttNO := 15; ttMU := 188;
  ttG1 := "HP's sample"; ttG2 := "Group 2";
  ttDV := "Data: HP 9100A/B Stat-Pac, Vol. I, III-3, page 9";
 END;
 IF ek == 15 THEN
  ttTY := 4; ttSRC := 2; ttTL := 0; ttAL := 0.05;
  ttXO := {2.73,0.45,2.52,1.19,3.51,2.75,1.79,1.83,1,0.87,1.9,1.62,1.74,1.92,1.24,2.68};
  ttMU := 2;
  ttG1 := "HP's sample"; ttG2 := "Group 2";
  ttDV := "Data: HP-55 Statistics Programs (1974), page 95";
 END;
 IF ek == 16 THEN
  ttTY := 4; ttSRC := 2; ttTL := 0; ttAL := 0.05;
  ttXO := {109,115,125,113,103};
  ttMU := 100;
  ttG1 := "HP's sample"; ttG2 := "Group 2";
  ttDV := "Data: HP-75 Test Statistics, page 2";
 END;
END;

// ---- (beta ver06) the page of HP's example hpI (1 to 6): the book, HP's
//      answer, this program's answer, and what there is to see ----
LOCAL tt_HPPg(hpI)
BEGIN
 LOCAL hpT, hpB, hpA, hpN, hpY, hpJ;
 hpT := ""; hpB := {}; hpA := ""; hpN := {};
 IF hpI == 1 THEN
  hpT := "five pairs";
  hpB := {"HP 9100A/B Stat-Pac, Vol. I, part no. 09100-70800,","program III-2, page 6; also HP-65 Stat Pac 1 (1974), page 65,","and HP's other statistics books up to the HP-28S (1988)."};
  hpA := "mean difference -3.2, sD = 1, t = -7.1554, df = 4";
  hpN := {"Every difference is below 0 and they are much alike, so even","five pairs give a t far beyond t crit: H"+CHAR(8320)+" is rejected."};
 END;
 IF hpI == 2 THEN
  hpT := "two means";
  hpB := {"HP 9100A/B Stat-Pac, Vol. I, part no. 09100-70800,","program III-1, page 2; also HP-55 Statistics Programs (1974),","page 92."};
  hpA := "means 106.25 and 92.50, t = 1.73, df = 16";
  hpN := {"The means are 13.75 apart, but the scores in each sample","spread widely (both SDs are near 17), so H"+CHAR(8320)+" is retained."};
 END;
 IF hpI == 3 THEN
  hpT := "separate variances";
  hpB := {"HP-55 Statistics Programs (1974), part no. 00055-90004,","page 109; also HP-65 Stat Pac 2 (1975), page 74."};
  hpA := "Behrens-Fisher statistic d = 1.73, angle 47.88 degrees";
  hpN := {"HP's d is this t.  HP's user looked d and the angle up in","Fisher and Yates's tables; Welch's df replaces those tables."};
 END;
 IF hpI == 4 THEN
  hpT := "is the mean 188?";
  hpB := {"HP 9100A/B Stat-Pac, Vol. I, part no. 09100-70800,","program III-3, page 9."};
  hpA := "t = -2.01395, not beyond 2.14";
  hpN := {"HP's book says that H"+CHAR(8320)+" is accepted.  We say retained, because","this test does not show that the mean is 188."};
 END;
 IF hpI == 5 THEN
  hpT := "sixteen scores";
  hpB := {"HP-55 Statistics Programs (1974), part no. 00055-90004,","page 95; also HP-65 Stat Pac 2 (1975), page 67."};
  hpA := "mean 1.86, s = 0.82, t = -0.69 for μ"+CHAR(8320)+" = 2";
  hpN := {"The sample's mean is less than one SE below 2, so H"+CHAR(8320)+" is","retained."};
 END;
 IF hpI == 6 THEN
  hpT := "five IQ scores";
  hpB := {"HP-75 Users' Library Solutions: Test Statistics, part no.","00075-90076, page 2 (program by George and Richard Rankin)."};
  hpA := "mean 113, s = 8.124, t = 3.5781, z = 1.9379";
  hpN := {"HP gave two answers.  The z uses the SD of everyone, 15; the t","uses the SD of these five scores, 8.124.  At α = .05 the t","rejects H"+CHAR(8320)+", and the z, below 1.96, does not."};
 END;
 tt_Frame("HP's example: "+hpT);
 hpY := 31;
 FOR hpJ FROM 1 TO SIZE(hpB) DO TEXTOUT_P(hpB(hpJ),G1,8,hpY,1,ttBLK); hpY := hpY+13; END;
 hpY := hpY+6;
 TEXTOUT_P("HP printed:",G1,8,hpY,1,ttGRAY);
 TEXTOUT_P(hpA,G1,8,hpY+13,1,ttMAG);
 hpY := hpY+32;
 TEXTOUT_P("TTestLab works out:",G1,8,hpY,1,ttGRAY);
 TEXTOUT_P(tt_TDf()+" = "+tt_Cm(tt_Fmt(ttT,4))+", p"+tt_Rel(tt_Cm(tt_FmtP(ttP,4)))+", "+tt_TailS(),G1,8,hpY+13,1,ttBLUE);
 hpY := hpY+32;
 FOR hpJ FROM 1 TO SIZE(hpN) DO TEXTOUT_P(hpN(hpJ),G1,8,hpY,1,ttGRN); hpY := hpY+13; END;
 TEXTOUT_P("The data and the printed answer are Hewlett-Packard's.",G1,8,200,1,ttGRAY);
 TEXTOUT_P("any key or tap = the five steps",G1,8,222,1,ttFOOT);
 BLIT_P(G0,0,0,G1);
 tt_WaitAny();
END;

// ---- (beta ver06) the menu of HP's examples: 0 = none chosen, 1 = one is
//      loaded and worked out, and its page has been read ----
LOCAL tt_HPEx()
BEGIN
 LOCAL hx;
 hx := 0;
 CHOOSE(hx,"HP's published examples",{"Five pairs (HP 9100)","Two means, pooled (HP 9100)","The same, separate (HP-55)","Is the mean 188? (HP 9100)","Sixteen scores (HP-55)","Five IQ scores (HP-75)"});
 tt_Settle();
 IF hx == 0 THEN RETURN 0; END;
 tt_Example(10+hx);
 tt_Calc();
 tt_HPPg(hx);
 RETURN 1;
END;

// ---------------- help ----------------
'''
OUTS = '''// ---- (beta ver06) the line under the data: the outcome, or HP's book ----
LOCAL tt_Out()
BEGIN
 IF ttEX > 10 THEN RETURN ttDV; END;
 RETURN "Outcome: "+ttDV;
END;

// ---------------- step 1: the hypotheses and the data ----------------
'''
HELP4 = ''' TEXTOUT_P("any key or tap = next page",G1,8,222,1,ttFOOT);
 BLIT_P(G0,0,0,G1);
 tt_WaitAny();
 // page 4 (beta ver06): where HP's examples come from
 tt_Frame("TTestLab help 4/4: HP's published examples");
 TEXTOUT_P("Long before the Prime, Hewlett-Packard printed worked examples",G1,8,30,1,ttBLK);
 TEXTOUT_P("in the books of its programs.  Six of them are under Examples,",G1,8,43,1,ttBLK);
 TEXTOUT_P("HP's published examples.  Each one opens on a page with its",G1,8,56,1,ttBLK);
 TEXTOUT_P("book, HP's answer and TTestLab's.",G1,8,69,1,ttBLK);
 TEXTOUT_P("HP 9100A/B Stat-Pac, Vol. I: programs III-1, III-2, III-3",G1,8,88,1,ttBLUE);
 TEXTOUT_P("HP-55 Statistics Programs (1974): pages 95 and 109",G1,8,101,1,ttBLUE);
 TEXTOUT_P("HP-75 Users' Library Solutions: Test Statistics: page 2",G1,8,114,1,ttBLUE);
 TEXTOUT_P("The data and the printed answers are Hewlett-Packard's, and no",G1,8,133,1,ttGRN);
 TEXTOUT_P("HP program is in TTestLab.  The five steps and the remarks",G1,8,146,1,ttGRN);
 TEXTOUT_P("were added here.",G1,8,159,1,ttGRN);
 TEXTOUT_P("any key or tap = back",G1,8,222,1,ttFOOT);
 BLIT_P(G0,0,0,G1);
 tt_WaitAny();
END;

// ---------------- the menu ----------------
'''

def make(name, old, col, num):
    G = name == 'TTestLabG'; v = old + 1
    def tr(s):       # the general version's names are tz where the advanced one's are tt
        s = s.replace('beta ver06', 'beta ver%02d' % v)
        if G: s = re.sub(r'\btt([A-Z0-9])', r'tz\1', s.replace('TTESTLAB', 'TTESTLABG').replace('TTestLab', 'TTestLabG').replace('tt_', 'tz_'))
        return s
    P = Prg(name, old); r = lambda a, b, n=1: P.r(tr(a), tr(b), n)
    r('''// (C) 2026 Roger D. Metcalf.  Written with AI assistance (Anthropic
//   Claude); every formula checked against SciPy before delivery.
''', '''// (C) 2026 Roger D. Metcalf.  Every formula checked against SciPy before
//   delivery.
''' + (CREDIT % v).rstrip('\n').rsplit('\n', 1)[0] + '\n')
    P.head((HEAD % v))
    # names and colours
    r('LOCAL ttWHT, ttLMAG, ttLGRN;\n', 'LOCAL ttWHT, ttLMAG, ttLGRN, ttMIST, ttMaxR;\n')
    r(''' ttLGRN:=RGB(232,246,235);    // the chosen test's box
''', ''' ttLGRN:=RGB(232,246,235);    // the chosen test's box
 ttMIST:=%s;
''' % col)
    r('''// the example on screen: 0 none, 1-%d the examples
''' % (7 if G else 6), '''// the example on screen: 0 none, 1-%d the examples, 11-16 HP's
''' % (7 if G else 6))
    # step 1 names HP's book
    r('// ---------------- step 1: the hypotheses and the data ----------------\n', OUTS)
    r('"Outcome: "+ttDV,G1', 'tt_Out(),G1', 5)
    # the data, the pages and the menu
    r('''LOCAL tt_Example(ek)
BEGIN
''' + (' LOCAL er1, er2;\n' if G else ''), '''LOCAL tt_Example(ek)
BEGIN
 LOCAL ''' + ('er1, er2, ' if G else '') + '''ea, eb;
''')
    r('''  ttDV := "re-arrested within 52 weeks (Rossi)";
 END;
END;

// ---------------- help ----------------
''', '''  ttDV := "re-arrested within 52 weeks (Rossi)";
 END;
''' + DATA)
    # help
    for i in (1, 2, 3): r('TTestLab help %d/3:' % i, 'TTestLab help %d/4:' % i)
    r(''' TEXTOUT_P("any key or tap = back",G1,8,222,1,ttFOOT);
 BLIT_P(G0,0,0,G1);
 tt_WaitAny();
END;

// ---------------- the menu ----------------
''', HELP4)
    # the two menus of examples
    last = '"Re-arrest (2 proportions)"});\n  tt_Settle();\n  IF mt > 0 THEN tt_Example(mt); tt_Calc(); END;\n'
    k = 8 if G else 7
    r(last, '"Re-arrest (2 proportions)","HP\'s published examples"});\n  tt_Settle();\n  IF mt == %d THEN\n   tt_HPEx();\n  ELSE\n   IF mt > 0 THEN tt_Example(mt); tt_Calc(); END;\n  END;\n' % k)
    m = 7 if G else 6                               # Help's place in the first menu; HP's examples take it, and Help goes one down
    r('"Examples: one sample, z-tests","Help"});', '"Examples: one sample, z-tests","HP\'s published examples","Help"});')
    r('  IF ms == %d THEN tt_Help(); END;\n' % m, '''  IF ms == %d THEN tt_Help(); END;
  // beta ver06: Esc in the list of HP's examples comes back to this menu
  mh := 0;
  IF ms == %d THEN mh := tt_HPEx(); END;
''' % (m + 1, m))
    r(' LOCAL ms, mt, mx, mgo;\n', ' LOCAL ms, mt, mx, mgo, mh;\n')
    r(' OR mgo == 1;\n', ' OR mgo == 1 OR mh == 1;\n')
    r(' IF ms == 0 THEN RETURN "TTestLab: cancelled"; END;\n', ' IF ms == 0 THEN RETURN "TTestLab: cancelled"; END;\n')
    r(' tt_Init();\n // Help returns', ' tt_Init();\n ttMaxR := %d;\n // Help returns' % num)
    P.save()

make('TTestLab', 5, 'RGB(124,159,202)', 8167370)
make('TTestLabG', 4, 'RGB(30,93,200)', 1990088)
