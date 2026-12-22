"""fix_FDAES.py: FDAES beta ver01 -> beta ver02 (round 105, 22 Dec 2026), by exact, counted replacements."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r105 import B
b = B('programs/FDAES_beta_ver01.txt', 'programs/FDAES_beta_ver02.txt')
b.r('// FDAES - beta ver01\n', '// FDAES - beta ver02\n')
b.r('fdPage("FDAES beta ver01", {', 'fdPage("FDAES beta ver02", {')
b.r('fdPage("ABOUT FDAES beta ver01", {', 'fdPageN("ABOUT FDAES beta ver02", {')
b.r('''      "FDAES beta ver01 has run on a test",
      "harness and the Virtual Calculator",
      "only; not validated on casework.",
''', '''      "FDAES beta ver02 has run on a PC",
      "test harness only (beta ver01 also",
      "on the Virtual Calculator); it is",
      "not validated on casework.",
''')
b.r('// beta ver01 (1 Dec 2026): Round 45:', '''// beta ver02 (22 Dec 2026): Round 105: FAULTS FOUND BY READING.  No table, no equation, no SD and no pooled number
//   changed (the x 1.25 for one method alone is left as it was, a choice for Roger).
//   - A LIVERSIDGE ESTIMATE THAT ITS OWN PAGE REJECTS IS NOT POOLED.  With a girl's tooth 31 at G and 32 to 37 at
//     H, the page gives 7.66 yr from that one tooth and draws no band, because the teeth at H say at least 14.78;
//     the pool still offered it, and Bayesian Combination then said "probably < 18, P(age >= 18) < 0.1%".  The
//     pool question now uses the page's own test (the floor above the estimate), and the page and help topic 3
//     say so.
//   - THE SAME TEETH TWICE.  A second Willems or Liversidge estimate, or a second one with the name of one that is
//     stored (Lamendin and Prince-Ubelaker count as one), was added without a word.  FDAES now asks: replace the
//     stored one, or leave the pool as it is; for Lamendin, Prince-Ubelaker and Johanson also "these are other
//     teeth".
//   - THE REPORT says "floored" only when the floor was used, and names the x 1.25.
//   - JOHANSON: right scores that give an age below 18 were called wrong ("Check scores.").  The box now says that
//     FDAES gives no Johanson age below 18, and the first page says it too.
//   - LEAVING with stored estimates that were not combined asks first, and the line returned to Home counts them
//     (it said "no estimate").
//   - ABOUT, "v3.5 CHANGES", said "Setup sex not applied", which has not been true since v3.7.
//   - M3, "Not visible / absent" went back to the menu without a word: a box says that Mincer's table starts at D.
//   - A typed threshold outside 0 to 110 years is refused with a sentence (it was changed to 0 or 110).
//   - The footers of pages that lead on say "next" (they said "back"), and "Setup saved" says that stored
//     estimates keep the sex they were made with.
//   The change note is docs/changes/FDAES_beta_ver02_CHANGES.md.
// beta ver01 (1 Dec 2026): Round 45:''')
b.r('''//   No version from v3.3 on has run on a G1 or G2.
''', '''//   beta ver02 (round 105, 22 Dec 2026) has run on a PC runner only.
//   No version from v3.3 on has run on a G1 or G2.
''')
NX = 'fdFtX := "any key or tap = next";'
# ---- the footer "next": a page that leads on
b.r('''// A dotted vertical line in G1 (LINE_P has no dash style).
''', '''// The same page when something follows it: its last footer says
// "next", not "back" (beta ver02)
fdPageN(ttl, lst)
BEGIN
  fdFtX := "any key or tap = next";
  fdPage(ttl, lst);
END;

// ------------------------------------------------------------
// Is this estimate in the pool already (beta ver02)?  One result per
// tooth: a second estimate from the same teeth would count the same
// evidence twice.  Willems and Liversidge read the same seven teeth,
// and Lamendin and Prince-Ubelaker the same three heights, so each
// pair counts as one here.
//   agL  the stored labels;  agN  the new estimate's label
//   agO  1 when a second estimate may come from other teeth
// Returns 0 to add it, k to put it in place of stored estimate k,
// or -1 to leave the pool as it is.
// ------------------------------------------------------------
fdAgain(agL, agN, agO)
BEGIN
  LOCAL agI, agK, agC, agP;
  agP := agN;
  IF agN == "Willems 2001" THEN agP := "Liversidge 2006"; END;
  IF agN == "Liversidge 2006" THEN agP := "Willems 2001"; END;
  IF agN == "Lamendin" THEN agP := "P-U 2002"; END;
  IF agN == "P-U 2002" THEN agP := "Lamendin"; END;
  agK := 0;
  FOR agI FROM 1 TO SIZE(agL) DO
    IF agL(agI) == agN OR agL(agI) == agP THEN agK := agI; END;
  END;
  IF agK == 0 THEN RETURN 0; END;
  agC := 0;                     // CANCEL leaves the pool as it is
  IF agO == 1 THEN
    CHOOSE(agC, "Same teeth: count them once", {
      "Replace " + agL(agK),
      "Leave the pool as it is",
      "Add it: these are other teeth"});
  ELSE
    CHOOSE(agC, "Same teeth: count them once", {
      "Replace " + agL(agK),
      "Leave the pool as it is"});
  END;
  IF agC == 1 THEN RETURN agK; END;
  IF agC == 3 THEN RETURN 0; END;
  RETURN -1;
END;

// A dotted vertical line in G1 (LINE_P has no dash style).
''')
# result pages
b.r('''      fdPageV("WILLEMS (2001): the published method", wpL, wpR(4));''', '''      fdFtX := "any key or tap = next";          // Liversidge's page follows
      fdPageV("WILLEMS (2001): the published method", wpL, wpR(4));''')
b.r('''    fdPageV("LIVERSIDGE (2006): tooth by tooth", lpL, lpB);''', '''    fdFtX := "any key or tap = next";            // the pool question follows
    fdPageV("LIVERSIDGE (2006): tooth by tooth", lpL, lpB);''')
b.r('''    fdPageV("LIVERSIDGE (2006): tooth by tooth", lpL, -1);''', '''    fdFtX := "any key or tap = next";
    fdPageV("LIVERSIDGE (2006): tooth by tooth", lpL, -1);''')
b.r('''      fdPageV("LAMENDIN 1992 / P-U 2002", lpTx, vpr);''', '''      fdFtX := "any key or tap = next";
      fdPageV("LAMENDIN 1992 / P-U 2002", lpTx, vpr);''')
b.r('''          fdPageV("JOHANSON (1971) result", {''', '''          fdFtX := "any key or tap = next";
          fdPageV("JOHANSON (1971) result", {''')
b.r('''        fdPageV("BANG & RAMM (1970)  root "''', '''        fdFtX := "any key or tap = next";
        fdPageV("BANG & RAMM (1970)  root "''')
b.r('''        fdPageV("BANG & RAMM: one person", brL, vpr);''', '''        fdFtX := "any key or tap = next";
        fdPageV("BANG & RAMM: one person", brL, vpr);''')
b.r('''      fdPageV("BAYESIAN POSTERIOR", wmsg, p18/100);''', '''      fdFtX := "any key or tap = next";          // the curve follows
      fdPageV("BAYESIAN POSTERIOR", wmsg, p18/100);''')
for t in ('LAMENDIN 1992 / PRINCE-UBELAKER 2002", {', 'JOHANSON (1971)  Histological", {', 'BANG & RAMM (1970)", {', 'ARITHMETIC SELF-CHECK", {',
          'ARITHMETIC SELF-CHECK  (2)", {', 'ARITHMETIC SELF-CHECK  (3)", {', 'ARITHMETIC SELF-CHECK  (4)", {', 'ARITHMETIC SELF-CHECK  (5)", {',
          'WHY GUSTAFSON 1950 IS EXCLUDED", {', 'A SHORT HISTORY", {', 'BAYESIAN FRAMEWORK", {', 'v3.4 CORRECTIONS", {', 'v3.5 CHANGES", {',
          'v3.6 NEW SCREENS", {', 'v3.6 NOTES", {', 'v3.7 M3: THE CORRECTED TABLE", {', 'v3.8 WILLEMS AND LIVERSIDGE", {', 'v3.9 CHANGES", {'):
    b.r('fdPage("' + t, 'fdPageN("' + t)
# ---- Liversidge under a floor
b.r('''        lpL := CONCAT(lpL, {"That floor is above the estimate,",
                            ("so no P(age " + CHAR(8805) + " 18) band is drawn.")});''', '''        lpL := CONCAT(lpL, {"That floor is above the estimate,",
                            ("so no P(age " + CHAR(8805) + " 18) band is drawn"),
                            "and the pool is not offered it."});''')
b.r('''      "an H floor above the estimate, no",
      "band. No in-stage mean exceeds",
      "13.42 yr: the children were all",
      "under 17."});''', '''      "an H floor above the estimate, no",
      "band, not pooled. No in-stage mean",
      "exceeds 13.42 yr: the children were",
      "all under 17."});''')
b.r('''//         an age (wr(1) = 1) that is not the tables' ceiling (all
//         seven at H, wr(11) = 1; Roger's D7)
''', '''//         an age (wr(1) = 1) that is not the tables' ceiling (all
//         seven at H, wr(11) = 1; Roger's D7)
//   wlof  (beta ver02) 1 when the Liversidge estimate may be offered:
//         an estimate (wlr(1) > 0) with no H floor above it
//   dupI  (beta ver02) fdAgain's answer: 0 add, k replace entry k, -1 leave
''')
b.r('LOCAL whg, wofr;', 'LOCAL whg, wofr, wlof, dupI;')
b.r('''        IF wr(11) == 1 THEN wofr := 0; END;
''', '''        IF wr(11) == 1 THEN wofr := 0; END;
        // beta ver02: the same for a Liversidge estimate that a tooth at
        // H contradicts (its floor is above it; fdLPage draws no band)
        wlof := 0;
        IF wlr(1) > 0 AND wlr(7) <= wlr(2) THEN wlof := 1; END;
''')
b.r('''          IF wofr == 1 AND wlr(1) > 0 THEN''', '''          IF wofr == 1 AND wlof == 1 THEN''')
b.r('''          IF wofr == 1 AND wlr(1) == 0 THEN''', '''          IF wofr == 1 AND wlof == 0 THEN''')
b.r('''          IF wofr == 0 AND wlr(1) > 0 THEN''', '''          IF wofr == 0 AND wlof == 1 THEN''')
b.r('''          IF wofr == 0 AND wlr(1) == 0 THEN''', '''          IF wofr == 0 AND wlof == 0 THEN''')
# ---- the same teeth twice
def add(ind, cond, m, s, lab, other, old, new):
    p = ' ' * ind
    b.r(old, p + 'dupI := -1;\n' + p + 'IF ' + cond + ' THEN dupI := fdAgain(lbls, "' + lab + '", ' + other + '); END;\n' +
        p + 'IF dupI > 0 THEN\n' + p + '  means(dupI) := ' + m + '; sds(dupI) := ' + s + '; lbls(dupI) := "' + lab + '"; postOk := 0;\n' +
        p + '  MSGBOX("Replaced. " + STRING(n_est,1,0) + " method(s) active.");\n' + p + 'END;\n' + new)
add(8, 'wac == 1', 'wr(2)', 'wr(3)', 'Willems 2001', '0', '        IF wac == 1 THEN\n', '        IF dupI == 0 THEN\n')
add(8, 'wac == 2', 'wlr(2)', 'wlr(4)', 'Liversidge 2006', '0', '        IF wac == 2 THEN\n', '        IF dupI == 0 THEN\n')
b.r('''      IF lk == 1 THEN
        means := CONCAT(means, {laP});''', '''      // beta ver02: one of the two from this tooth in the pool already?
      dupI := -1;
      IF lk == 1 THEN dupI := fdAgain(lbls, "P-U 2002", 1); END;
      IF lk == 2 THEN dupI := fdAgain(lbls, "Lamendin", 1); END;
      IF dupI > 0 THEN
        IF lk == 1 THEN means(dupI) := laP; sds(dupI) := lsP; lbls(dupI) := "P-U 2002"; END;
        IF lk == 2 THEN means(dupI) := laL; sds(dupI) := lsL; lbls(dupI) := "Lamendin"; END;
        postOk := 0;
        MSGBOX("Replaced. " + STRING(n_est,1,0) + " method(s) active.");
      END;
      IF dupI <> 0 THEN lk := 0; END;
      IF lk == 1 THEN
        means := CONCAT(means, {laP});''')
add(10, 'ch_yn == 1', 'ae', 'sv', 'Johanson', '1', '''          IF ch_yn == 1 THEN
            means := CONCAT(means, {ae});''', '''          IF dupI == 0 THEN
            means := CONCAT(means, {ae});''')
add(6, 'ch_yn == 1', 'ae', 'sv', 'Bang-Ramm', '0', '''      IF ch_yn == 1 THEN
        means := CONCAT(means, {ae});''', '''      IF dupI == 0 THEN
        means := CONCAT(means, {ae});''')
# ---- the report
b.r('''        "Methods are NOT independent; SD is",
        "floored, not covariance-corrected."};
''', '''        "Methods are NOT independent; SD is",
        "floored, not covariance-corrected."};
      // beta ver02: the last two lines say what was done to this SD
      IF pfl == 0 THEN
        wmsg(12) := ("SD " + CHAR(215) + " 1.25, not covariance-corrected.");
        wmsg(11) := "Methods are NOT independent;";
        IF n_est == 1 THEN
          wmsg(11) := "One method; its SD was multiplied by";
          wmsg(12) := "1.25, FDAES's own allowance.";
        END;
      END;
''')
# ---- Johanson below 18
b.r('''      ("S " + CHAR(215) + " 2.30  Secondary Dentin [LEAST]"),
      "",
      "Gustafson summed all six equally",
      "(1950, p 49); these weights differ.",
''', '''      ("S " + CHAR(215) + " 2.30  Secondary Dentin [LEAST]"),
      "Gustafson summed all six equally",
      "(1950, p 49); these weights differ.",
      "For adults: no age below 18 is given.",
''')
b.r('''          MSGBOX("Age " + STRING(ae,2,1) + " yr outside" + NL +
                 "valid range 18-110. Check scores.");''', '''          // beta ver02: the scores can be right (the largest age that six
          // scores give is 100.5, so only an age below 18 comes here)
          MSGBOX("These scores give " + STRING(ae,2,1) + " yr.  FDAES gives no Johanson age below 18: his people were 23 to 79.  Nothing stored.");''')
# ---- leaving
b.r('''  IF ch == 0 OR ch == 7 THEN
    run := 0;
    ch := 0;
  END;''', '''  // (beta ver02: with stored estimates that were not combined it asks
  // first, because leaving drops them)
  IF ch == 0 OR ch == 7 THEN
    ch_yn := 2;
    IF n_est > 0 AND postOk == 0 THEN
      ch_yn := 0;               // CANCEL stays
      CHOOSE(ch_yn, "Leave FDAES?", {
        "Stay: " + STRING(n_est,1,0) + " not combined yet",
        "Leave: the pool is dropped"});
    END;
    IF ch_yn == 2 THEN run := 0; END;
    ch := 0;
  END;''')
b.r('''RETURN "FDAES (teaching aid; not for legal use): no estimate";''', '''IF n_est > 0 THEN
  RETURN "FDAES (teaching aid; not for legal use): " + STRING(n_est,1,0) + " estimate(s) stored, not combined";
END;
RETURN "FDAES (teaching aid; not for legal use): no estimate";''')
# ---- About, v3.5
b.r('''      "M3: one set of figures (pooled/",
      "  male); Setup sex not applied.",''', '''      "M3: one set of figures (pooled/",
      "  male); from v3.7 by Setup's sex.",''')
# ---- M3 absent
b.r('''    IF m3c >= 2 THEN
      // the chosen jaw's''', '''    IF m3c == 1 THEN
      MSGBOX("Mincer's Table 4 has grades D to H" + NL +
             "only: it has no figure for a third" + NL +
             "molar that is not visible or absent.");
    END;
    IF m3c >= 2 THEN
      // the chosen jaw's''')
# ---- the typed threshold
b.r('''                    {"threshold age in years"},''', '''                    {"threshold age, 0 to 110 years"},''')
b.r('''        // 0.05 printed in scientific form, "P(age >= 5.0E-2)".
        poThr := ROUND(MAX(0, MIN(110, poIn)), 1);
        IF poThr < poXlo OR poThr > poXhi THEN poFit := 1; END;
''', '''        // 0.05 printed in scientific form, "P(age >= 5.0E-2)".
        // beta ver02: an age outside 0 .. 110 is refused, not changed
        IF poIn < 0 OR poIn > 110 THEN
          MSGBOX("The threshold age runs from 0 to 110 years.  Nothing changed.");
          REPEAT poK := GETKEY; UNTIL poK == -1;
          fdDrain();
        ELSE
          poThr := ROUND(poIn, 1);
        END;
        IF poThr < poXlo OR poThr > poXhi THEN poFit := 1; END;
''')
# ---- Setup saved
b.r('''      "Active estimates: " + STRING(n_est,1,0),
      "",
''', '''      "Active estimates: " + STRING(n_est,1,0),
      IFTE(n_est > 0, "They keep the sex they were made with.", ""),
''')
# ---- the misprint's second page: it leads on in About, back in M3
b.r('''            G1, 8, 205, 1, #008000h, 305);
  TEXTOUT_P("any key or tap = back", G1, 6, 224, 1, #1E90FFh, 308);''', '''            G1, 8, 205, 1, #008000h, 305);
  TEXTOUT_P("any key or tap = go on", G1, 6, 224, 1, #1E90FFh, 308);''')
b.write()
