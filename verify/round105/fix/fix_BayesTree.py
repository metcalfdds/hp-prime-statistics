"""fix_BayesTree.py: BayesTree beta ver03 -> beta ver04 (round 105, 22 Dec 2026), by exact, counted replacements."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r105 import B
b = B('programs/BayesTree_beta_ver03.txt', 'programs/BayesTree_beta_ver04.txt')
b.r('// BAYESTREE - beta ver03\n', '// BAYESTREE - beta ver04\n')
b.r('// beta ver03 (13 Dec 2026): Round 81:', '''// beta ver04 (22 Dec 2026): Round 105: WHERE THE TREE IS NOT THE STUDENT'S OWN NUMBERS, IT SAYS SO.  No number that
//   the tree works with has changed, and the limits (sens and spec at most 0.999, Roger's choice) are as they were.
//   - ENTER COUNTS.  Counts with a 0, or with a very rare condition, go past those limits: TP 8, FN 2, FP 0, TN 990
//     makes the spec 1, the tree takes 0.999, and its PPV is 0.890 where the counts give 8/8 = 1.  A box now says
//     so and gives the PPV and the NPV of the counts themselves, and a red line under the tree repeats them until
//     a value is changed.
//   - ENTER VALUES and SECOND TEST: a typed 1 (or 0) was moved to the nearest limit without a word.  A box says it.
//   - FORENSIC LABELS: a prior of 0.7 read "1 in 1", because "1 in N" had N as a whole number.  Above 0.1 the
//     prior is written as a proportion, on the slider, on the two pages that a tap opens and in the break-even
//     lines.
//   - WITH TWO TESTS a tap on D+ said "Before any test is run"; it says that these people were positive on test 1.
//   - The numbers beside the lower branches (1 - sens, 1 - spec, spec) have white behind them: the branch line ran
//     through their last digits.
//   - Two sentences in plain words: the false positives ("Few per person, but many people") and the note under the
//     Diagnostics ("cell-proportion functions").
// beta ver03 (13 Dec 2026): Round 81:''')
# ---- helpers
b.r('''// Breadcrumb formatter (beta 7): two decimals in the middle of the
''', '''// beta ver04: a prior in forensic words, "1 in 1,000"; above 0.1 the
// whole number N would be too rough (0.7 read "1 in 1"), so the
// proportion is written instead: "prior 0.700".
bt_OneIn(oiP)
BEGIN
  IF oiP > 0.1000001 THEN RETURN "prior " + bt_fmtp(oiP, 3); END;
  RETURN "1 in " + bt_Cm(bt_fmtc(1/oiP));
END;

// beta ver04: a proportion worked out from typed counts, " = 1.000",
// or " none" when there is nobody to take it from (0 of 0).
bt_OwnP(owA, owB)
BEGIN
  IF owB == 0 THEN RETURN " none"; END;
  RETURN bt_Eq(bt_fmtp(owA/owB, 3));
END;

// Breadcrumb formatter (beta 7): two decimals in the middle of the
''')
# ---- forensic "1 in N"
b.r('''        niTx := {"Picture " + bt_Cm(bt_fmtc(niNN)) + " suspects, each picked from a",
                 "pool in which 1 in " + bt_Cm(bt_fmtc(1/niPr)) + " is the source.",
                 "Below: who is the source, then who matches."};''', '''        niTx := {"Picture " + bt_Cm(bt_fmtc(niNN)) + " suspects, each picked from a",
                 "pool in which " + bt_OneIn(niPr) + " is the source.",
                 "Below: who is the source, then who matches."};
        // beta ver04: above 0.1 a proportion, not "1 in 1"
        IF niPr > 0.1000001 THEN niTx(2) := "pool; the proportion who are the source is " + bt_fmtp(niPr,3) + "."; END;''')
b.r('''      niV := "prior" + bt_Eq(bt_Cm(bt_fmtp(niPr,3))) + " (1 in " + bt_Cm(bt_fmtc(1/niPr)) + ")";
      niTx := {"The prior: 1 in " + bt_Cm(bt_fmtc(1/niPr)) + " of the suspect pool is",''', '''      niV := "prior" + bt_Eq(bt_Cm(bt_fmtp(niPr,3)));
      IF niPr <= 0.1000001 THEN niV := niV + " (" + bt_OneIn(niPr) + ")"; END;
      niTx := {"The prior: " + IFTE(niPr > 0.1000001, "a proportion " + bt_fmtp(niPr,3), bt_OneIn(niPr)) + " of the suspect pool is",''')
b.r('''          TEXTOUT_P("Below 1 in " + bt_Cm(bt_fmtc(1/pvBE)) + ", most''', '''          TEXTOUT_P("Below " + bt_OneIn(pvBE) + ", most''')
b.r('''{"Below 1 in " + bt_Cm(bt_fmtc(1/evBE)) + ", a person''', '''{"Below " + bt_OneIn(evBE) + ", a person''')
b.r('''{"Below 1 in " + bt_Cm(bt_fmtc(1/evBE)) + ", a match''', '''{"Below " + bt_OneIn(evBE) + ", a match''')
b.r('''      TEXTOUT_P("1 in " + bt_Cm(bt_fmtc(1/prior)), G1, 107, 6, 1, cAx);''', '''      TEXTOUT_P(bt_OneIn(prior), G1, 107, 6, 1, cAx);''')
b.r('''      TEXTOUT_P("below 1 in " + bt_Cm(bt_fmtc(1/beP)), G1''', '''      TEXTOUT_P("below " + bt_OneIn(beP), G1''')
b.r('''               "  prior = 1 in N of the suspect pool.",''', '''               "  prior = 1 in N of the suspect pool (a proportion above 0.1).",''')
# ---- two tests: a tap on D+ and on the prior's branch
b.r('''               "Before any test is run.  The prior is the",
               "prevalence."};
    END;
''', '''               "Before any test is run.  The prior is the",
               "prevalence."};
    END;
    // beta ver04: with two tests these people were positive on test 1
    IF btNS > 1 THEN
      niTx(2) := "After test 1, before test 2: everyone here was";
      niTx(3) := "positive on test 1.  The prior is test 1's PPV.";
    END;
''')
b.r('''               "it, before any test.  Move it with the",
               "slider at the top or with + and -."};
    END;
    IF btNS > 1 THEN
''', '''               "it, before any test.  Move it with the",
               "slider at the top or with + and -."};
      IF btNS > 1 THEN niTx(2) := "it, after test 1.  Move it with the"; END;
    END;
    IF btNS > 1 THEN
''')
# ---- plain words
b.r('''               "Does not have it, test says yes.  Few per",
               "person, but many people."};''', '''               "Does not have it, test says yes.  The test may be",
               "seldom wrong about one person, but it is used on",
               "many people."};''')
b.r('''  TEXTOUT_P("All are cell-proportion functions: valid for", G1, 14, yy+6, 1, RGB(90,90,90));
  TEXTOUT_P("expected (forward) AND observed (counts) tables.", G1, 14, yy+20, 1, RGB(90,90,90));''', '''  TEXTOUT_P("All of these come from the four counts in the 2×2", G1, 14, yy+6, 1, RGB(90,90,90));
  TEXTOUT_P("table, whether you typed them or the tree worked them out.", G1, 14, yy+20, 1, RGB(90,90,90));''')
# ---- typed values moved to a limit
b.r('''            NP    := IP(np2);
''', '''            NP    := IP(np2);
            // beta ver04: and a value that was moved to a limit is said
            IF prior <> pr2 OR sens <> se2 OR spec <> sp2 THEN
              MSGBOX("BayesTree keeps the prior from 0.0001 to 0.999, and sens and spec from 0.01 to 0.999.  A value you typed is outside that, so the tree uses the nearest limit.");
            END;
''')
b.r('''            spec := MIN(0.999, MAX(0.01, sp2));
          END;
''', '''            spec := MIN(0.999, MAX(0.01, sp2));
            IF sens <> se2 OR spec <> sp2 THEN
              MSGBOX("BayesTree keeps sens and spec from 0.01 to 0.999.  A value you typed is outside that, so the tree uses the nearest limit.");
            END;
          END;
''')
# ---- typed counts past a limit
b.r('''              prior := MIN(0.999, MAX(0.0001, prior));
              btNS := 1;          // beta 7: four counts describe ONE test
''', '''              prior := MIN(0.999, MAX(0.0001, prior));
              btNS := 1;          // beta 7: four counts describe ONE test
              // beta ver04: the limits above can move what the counts say (0
              // false positives is a spec of 1): then a box and a red line on
              // the tree give the counts' own PPV and NPV
              btCutK := {0};
              IF prior <> (tp+fn)/NP OR sens <> tp/(tp+fn) OR spec <> tn/(btFP+tn) THEN
                btCutK := {btNS, prior, sens, spec};
                btCutS := "Your counts: PPV" + bt_OwnP(tp, tp+btFP) + ", NPV" + bt_OwnP(tn, tn+fn);
                MSGBOX("Your counts go past the tree's limits (0.001 to 0.999; the prior from 0.0001), so its PPV and NPV are not theirs.  " + btCutS + ".");
              END;
''')
b.r('''  LOCAL btOdL;            // beta 8f: the odds line under the root
''', '''  LOCAL btOdL;            // beta 8f: the odds line under the root
  LOCAL btCutK, btCutS;   // beta ver04: the values that typed counts were cut to, and the counts' own PPV and NPV
''')
b.r('''  btCasMs := 0; btCasAu := 1;

''', '''  btCasMs := 0; btCasAu := 1;
  btCutK := {0}; btCutS := "";

''')
b.r('''    TEXTOUT_P("⇆ = spec, ⇅ = sens, +/- = prior", G1, 4, 204, 1, RGB(30,144,255));
''', '''    // beta ver04: while the tree stands on typed counts that were cut to
    // the limits, their own PPV and NPV take this row, in red
    IF bt_Same(btCutK, {btNS, prior, sens, spec}) == 1 THEN
      TEXTOUT_P(btCutS, G1, 4, 204, 1, cX0);
    ELSE
      TEXTOUT_P("⇆ = spec, ⇅ = sens, +/- = prior", G1, 4, 204, 1, RGB(30,144,255));
    END;
''')
# ---- the numbers on the branch lines
b.r('''    TEXTOUT_P(bt_Cm(bt_fmtq(ROUND(sens,3), sens)), G1, 168, 34, 1, cNeg);
''', '''    // beta ver04: white behind the three that a branch line crosses
    RECT_P(G1, 167, 74, 196, 84, RGB(255,255,255), RGB(255,255,255));
    RECT_P(G1, 167, 152, 196, 162, RGB(255,255,255), RGB(255,255,255));
    RECT_P(G1, 167, 192, 196, 202, RGB(255,255,255), RGB(255,255,255));
    TEXTOUT_P(bt_Cm(bt_fmtq(ROUND(sens,3), sens)), G1, 168, 34, 1, cNeg);
''')
b.write()
