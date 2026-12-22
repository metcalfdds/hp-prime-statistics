"""fix_ResampLab.py -- round 105: ResampLab beta ver03 from beta ver02, by exact, counted replacements."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r105 import B
b = B('programs/ResampLab_beta_ver02.txt', 'programs/ResampLab_beta_ver03.txt')
b.r('// RESAMPLAB - beta ver02  (13 Dec 2026)\n', '// RESAMPLAB - beta ver03  (22 Dec 2026)\n')
b.r('beta ver02 13 Dec 2026", 205', 'beta ver03 22 Dec 2026", 205')
b.r('// beta ver02 (13 Dec 2026): Round 81:', '''// beta ver03 (22 Dec 2026): Round 105: faults that a reading of the whole program found.  With no shuffle as
//   extreme, the Details page said "less than once in 10,000" even after 10 shuffles (5 v 5: the exact count
//   is 12 of 252) and gave a margin of 0; it says now "0 of 10 shuffles ... so far: run more", and gives no
//   margin for a count of 0 or of all.  Its last words were lost when the page was full; the text is shorter
//   and all of it shows.  An interval from too few resamples for its level (100 at 99.9%) says so.  The first
//   four menu items load a usual data set when there are no data yet, and say which.  "Tap Once, ..." stands
//   on a white box, clear of the red line.  One list in D1 has "Ha: mean" and 0, not A and B.  A key that does
//   nothing no longer draws the page again (6 seconds with 500 + 500 values on a G1), and "Working ..." shows
//   before more than 100 values are set up.  "(not checked here)" is gone from Darwin's Details page.  No
//   count, p or interval changed.
// beta ver02 (13 Dec 2026): Round 81:''')
# ---- 9: one list: Ha about the mean of the differences
b.r('''rs_HaTxt()
BEGIN
''', '''rs_HaTxt()
BEGIN
  // beta ver03: one list of differences (D1 alone) has no A and B
  IF rsMode == 2 AND rsNB == 0 THEN
    IF rsHa == 1 THEN RETURN "mean > 0"; END;
    IF rsHa == 2 THEN RETURN "mean < 0"; END;
    RETURN "mean " + rsNE + " 0";
  END;
''')
# ---- 1, 2: nothing as extreme so far
b.r('''    ipS := "= " + rs_Cm(rs_PStr((ipP * (1 - ipP) / rsB)^0.5));
    IF ipC == 0 OR ipC == rsB THEN ipS := "= 0"; END;
    IF LEFT(ipS, 3) == "= <" THEN ipS := MID(ipS, 3); END;
''', '''    ipS := "= " + rs_Cm(rs_PStr((ipP * (1 - ipP) / rsB)^0.5));
    IF LEFT(ipS, 3) == "= <" THEN ipS := MID(ipS, 3); END;
    ipS := ", give or take " + rsSQ + "(p(1 - p)/B) " + ipS;
    // beta ver03: a count of 0 or of all gives a margin of 0, which would
    // claim more than B shuffles can show: no margin then
    IF ipC == 0 OR ipC == rsB THEN ipS := ""; END;
''')
b.r('rs_Cm(rs_PFr(ipC, rsB)) + ", give or take " + rsSQ + "(p(1 - p)/B) " + ipS + ".  Plus-one: ("', 'rs_Cm(rs_PFr(ipC, rsB)) + ipS + ".  Plus-one: ("')
b.r('''    ipS := "about " + rs_Cm(STRING(ROUND(ipP, 4), 2, 4)) + " of the time";
    IF ipP < 0.0001 THEN ipS := "less than once in 10,000"; END;
    ipY := rs_Para("If " + rsH0 + " were true, a d this extreme would turn up " + ipS + ".  Small p: evidence against " + rsH0 + "; large p: no evidence of a difference.", ipY + 3, rsGRN);
''', '''    ipS := "about " + rs_Cm(STRING(ROUND(ipP, 4), 2, 4)) + " of the time";
    IF ipP < 0.0001 THEN ipS := "less than once in 10,000"; END;
    ipS := "If " + rsH0 + " were true, a d this extreme would turn up " + ipS;
    // beta ver03: no count in B shuffles is no proof of a tiny p
    IF rsXOK <> 2 AND ipP == 0 THEN
      ipS := "0 of " + rs_Cm(rs_Shuf(rsB)) + " gave a d this extreme so far";
      IF rsB < 1000 THEN ipS := ipS + ": run more"; END;
    END;
    ipY := rs_Para(ipS + ".  Small p: evidence against " + rsH0 + "; large p: no evidence.", ipY + 3, rsGRN);
''')
# ---- 8
b.r('+ " obs; his figures: the book (not checked here).", ipY + 4, rsMAG);', '+ " obs.", ipY + 4, rsMAG);')
b.r('counts all 32,768 here; his figures: the book (not checked here).", ipY + 4, rsMAG);', 'counts all 32,768 here.", ipY + 4, rsMAG);')
# ---- 5: too few resamples for the level
b.r('''// The status lines under the histogram.
rs_DrawStat()
''', '''// beta ver03: the smallest B whose middle rsLev of the values leaves at
// least one value beyond each end: 40 at 95%, 200 at 99%, 2,000 at 99.9%.
rs_BMin()
BEGIN
  RETURN CEILING(ROUND(2 / (1 - rsLev), 6));
END;

// The status lines under the histogram.
rs_DrawStat()
''')
b.r('''      TEXTOUT_P("B = " + rs_Cm(rs_Int(rsB)) + ",  SE* = " + rs_Cm(rs_Fmt(rsSEs, rsDec)) + " (SD of the B values)", G1, 4, dsY + 12, 1, #000000h, 312);
''', '''      dsS := " (SD of the B values)";
      IF rsB < rs_BMin() THEN dsS := ".  Too few for " + rs_LevS() + "%: use " + rs_Int(rs_BMin()); END;
      TEXTOUT_P("B = " + rs_Cm(rs_Int(rsB)) + ",  SE* = " + rs_Cm(rs_Fmt(rsSEs, rsDec)) + rs_Cm(dsS), G1, 4, dsY + 12, 1, #000000h, 312);
''')
b.r('''  rs_Ln("If they differ a lot: skew or lumps", 205, rsGRAY);
''', '''  IF rsB < rs_BMin() THEN
    rs_Ln("B is too small for " + cpS + ": run " + rs_Cm(rs_Int(rs_BMin())) + " or more", 205, rsRED);
  ELSE
    rs_Ln("If they differ a lot: skew or lumps", 205, rsGRAY);
  END;
''')
# ---- 7: the hint on a white box
b.r('''    TEXTOUT_P("Tap Once, x10, x100 or x1000.", G1, 90, rsHT + 22, 1, rsGRAY, 220);
''', '''    // beta ver03: on a white box, clear of the red line and its mirror
    RECT_P(G1, 86, rsHT + 20, 262, rsHT + 36, #FFFFFFh);
    TEXTOUT_P("Tap Once, x10, x100 or x1000.", G1, 90, rsHT + 22, 1, rsGRAY, 220);
''')
# ---- 6: a word before a long setting up; the page is drawn only when something changed
b.r('''  LOCAL stOK;
  stOK := 0;
''', '''  LOCAL stOK;
  stOK := 0;
  // beta ver03: setting up more than about 100 values takes over a second
  IF rsNA + rsNB > 100 THEN
    RECT_P(G0, 90, 104, 230, 128, rsBLUE, rsLBLU);
    TEXTOUT_P("Working ...", G0, 132, 111, 1, #000000h, 96);
  END;
''')
b.r('''  LOCAL lbGo, lbK, lbMs, lbM1, lbSl, lbA;
  rsMode := lbM;
  IF rs_Start() == 0 THEN RETURN; END;
  rs_Keys();
  lbGo := 1;
''', '''  LOCAL lbGo, lbK, lbMs, lbM1, lbSl, lbA;
  LOCAL lbDr, lbT;
  rsMode := lbM;
  IF rs_Start() == 0 THEN RETURN; END;
  rs_Keys();
  lbGo := 1; lbDr := 1;
''')
b.r('''    rs_DrawLab(1);
    REPEAT
      lbK := GETKEY;
      lbMs := MOUSE;
''', '''    // beta ver03: drawn again only after an action, the menu of actions or
    // a new note from a tap, not after a key or a tap that does nothing
    IF lbDr == 1 THEN rs_DrawLab(1); END;
    lbDr := 0; lbT := rsTapM;
    REPEAT
      lbK := GETKEY;
      lbMs := MOUSE;
''')
b.r('''      IF lbK == 30 THEN lbA := rs_KeyMenu(); END;
''', '''      IF lbK == 30 THEN lbDr := 1; lbA := rs_KeyMenu(); END;
''')
b.r('''      IF DIM(lbA) > 0 THEN rs_Do(lbA); END;
    END;
''', '''      IF DIM(lbA) > 0 THEN lbDr := 1; rs_Do(lbA); END;
    END;
    IF rsTapM <> lbT THEN lbDr := 1; END;
''')
# ---- 4: the first four menu items with no data yet
b.r('''// its source on the data page.  Returns the lab page it suits (0 = none).
rs_Preset()
''', '''// its source on the data page.  Returns the lab page it suits (0 = none).
// beta ver03: prQ = 0 asks which; 1 to 6 loads that one.
rs_Preset(prQ)
''')
b.r('''  prI := 0;
  CHOOSE(prI, "Load a preset", {"MockJury: Unattr. v Beaut.", "MockJury: Unattr. v Avg.", "Rossi: weeks to arrest", "Darwin: Zea mays pairs", "BJS: months served (41)", "5 v 5 illustrative numbers"});
''', '''  prI := prQ;
  IF prI == 0 THEN
    prI := 0;
    CHOOSE(prI, "Load a preset", {"MockJury: Unattr. v Beaut.", "MockJury: Unattr. v Avg.", "Rossi: weeks to arrest", "Darwin: Zea mays pairs", "BJS: months served (41)", "5 v 5 illustrative numbers"});
  END;
''')
b.r('''          MSGBOX("No data yet: Load a preset, or Use my data (D1, D2).");
        ELSE
          rs_Lab(mnI);
        END;
''', '''          // beta ver03: the usual data set for the item, and its name
          mnM := {1, 4, 5, 1};
          mnM := rs_Preset(mnM(mnI));
          MSGBOX("No data yet: " + rsShort + " loaded. (Load a preset or Use my data to change it.)");
          rs_DataPage();
        END;
        rs_Lab(mnI);
''')
b.r('        mnM := rs_Preset();\n', '        mnM := rs_Preset(0);\n')
b.write()
