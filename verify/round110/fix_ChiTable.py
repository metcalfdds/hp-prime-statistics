from pk import *
S = Prg('ChiTable', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 110: the four-point standard (verify/standard/README.md).
//   * The page of "x10 N" said "p collapses. A tiny effect in a huge sample ..." under every table, also
//     under V = 0.500 and under p = 1 before and after.  Its words follow from the table now.
//   * Its refusal named a limit of 10,000,000; the limit is 100,000.
//   * When H0 is not rejected, page 5 says that V is a rough estimate from this sample, and no longer only
//     "a large effect" under "do not show an association".
//   * The Fisher plot worked every table out again at each key (2.9 s a key on a G1 near the limit): it keeps
//     them now (csFWKey), and a message stands on the screen while many tables are added up.
//   * Counts of 10,000 and more fit in the corner table of the Fisher plot and on the axis of the bars.
//   * RR and OR far from 1: "0.000" is six decimals or "< 0.000001", and a huge one no longer runs off the page.
//   * An opening page, two help pages with the words and the sources, Help in the results menu, and a line
//     of words under tables with three rows.
''')
r('LOCAL csRCKey, csRCP;\n', '''LOCAL csRCKey, csRCP;
// beta ver03: the table that csFW belongs to, its tallest bar and where that is
LOCAL csFWKey, csFMx, csFMd;
''')
# ---- waiting pages that know Esc, and a message line
r('''  csDrain();
  REPEAT waK := GETKEY; UNTIL waK == -1;
END;
''', '''  csDrain();
  // beta ver03: the key goes back to the caller, so that Esc can leave the help
  waM := waK;
  REPEAT waK := GETKEY; UNTIL waK == -1;
  RETURN waM;
END;

// beta ver03: a message on the screen that is showing, while a long job runs
csBusy(buS)
BEGIN
  RECT_P(G0, 5, 196, 314, 214, csORNG, csLORN);
  TEXTOUT_P(buS, G0, 10, 199, 1, csRED, 300);
END;
''')
# ---- csFishW: after csXKeyOf, with its memory
i = S.t.index('// beta 3: moved here from the Fisher plot section (beta 2 line 2123)'); j = S.t.index('// ------------------------------------------------------------\n// BETA 3: EXACT ANSWERS FROM THE CAS'); blk = S.t[i:j].rstrip('\n') + '\n\n'; S.t = S.t[:i] + S.t[j:]
r("// Fisher's exact two-sided p as a FRACTION (2 x 2 only).", blk + "// Fisher's exact two-sided p as a FRACTION (2 x 2 only).")
r('''  LOCAL fwW, fwT, fwI;
  fwR1 := csRT(1);''', '''  LOCAL fwW, fwT, fwI, fwKy;
  // beta ver03: the same table again costs nothing
  fwKy := csXKeyOf();
  IF fwKy == csFWKey THEN RETURN 1; END;
  csFWKey := "";
  fwR1 := csRT(1);''')
r('''  IF csFHi - csFLo > 3000 THEN RETURN 0; END;
''', '''  IF csFHi - csFLo > 3000 THEN RETURN 0; END;
  IF csFHi - csFLo > 300 THEN csBusy("Working: " + csCm(STRING(csFHi - csFLo + 1, 2, 0)) + " tables have these totals ..."); END;
''')
r('''  FOR fwI FROM 1 TO SIZE(csFW) DO csFW(fwI) := csFW(fwI) / fwT; END;
  RETURN 1;
''', '''  // and, in the same pass, the tallest bar and the bars to draw: every table
  // at least 1/100000 as probable as the tallest (weight 1), and always the
  // observed one -- the rest would be too short to see
  csFMx := 1 / fwT; csFMd := fwM;
  csFDL := csFHi; csFDH := csFLo;
  FOR fwI FROM 1 TO SIZE(csFW) DO
    IF csFW(fwI) >= 0.00001 THEN
      csFDL := MIN(csFDL, csFLo + fwI - 1);
      csFDH := MAX(csFDH, csFLo + fwI - 1);
    END;
    csFW(fwI) := csFW(fwI) / fwT;
  END;
  csFDL := MIN(csFDL, csO(1)); csFDH := MAX(csFDH, csO(1));
  csFWKey := fwKy;
  RETURN 1;
''')
S.cut("  // the tallest bar and where it is\n", "  fdNs := csFDH - csFDL + 1;", "  // csFishW has found the tallest bar and the tables to draw (beta ver03)\n  fdMx := csFMx; fdMd := csFMd;\n")
r('  LOCAL fdI, fdA, fdP, fdObs, fdMx, fdMd;', '  LOCAL fdA, fdP, fdObs, fdMx, fdMd;'); r('  LOCAL fdD;\n  fdObs', '  LOCAL fdD, fdW;\n  fdObs')
# the corner table: columns as wide as the counts
r('''  fdDec := MAX(0, -FLOOR(LOG(fdStp)));
''', '''  // beta ver03: columns of the corner table as wide as the largest total; a wide
  // table needs room above the bars, so the scale goes higher there
  fdW := 30;
  IF csN >= 10000 THEN fdW := 38; END;
  IF csN >= 100000 THEN fdW := 44; END;
  IF fdW > 30 THEN WHILE fdMx > 0.62 * fdYmx DO fdYmx := fdYmx + fdStp; END; END;
  fdDec := MAX(0, -FLOOR(LOG(fdStp)));
''')
r('  fdPx := csPR - 98;\n', '  fdPx := csPR - 3 * fdW - 8;\n')
r('fdPx + 96, fdPy + 50', 'fdPx + 3 * fdW + 6, fdPy + 50')
S.t = S.t.replace('fdPx + 34, fdPy', 'fdV, fdPy').replace('fdPx + 64, fdPy', 'fdN, fdPy')
r('  fdPy := csPT + 2;\n', '  fdPy := csPT + 2;\n  fdV := fdPx + fdW + 4; fdN := fdV + fdW;    // columns 2 and 3\n')
import re
i = S.t.index('  RECT_P(G1, fdPx, fdPy'); j = S.t.index('  // ---- readout ----', i); b = S.t[i:j]; n0 = len(re.findall(r'(#000000h|csORNG), (28|30)\);', b)); assert n0 == 9, n0
S.t = S.t[:i] + re.sub(r'(#000000h|csORNG), (28|30)\);', r'\1, fdW - 1);', b) + S.t[j:]
r('G1, fdPx - 6, csPB + 6, 1, csGRAY, 30);', 'G1, fdPx - 6, csPB + 6, 1, csGRAY, 40);')
# ---- Fisher and Freeman-Halton: messages
r('''  IF fxHi - fxLo > 3000 THEN RETURN -1; END;
''', '''  IF fxHi - fxLo > 3000 THEN RETURN -1; END;
  // beta ver03: more than half a second on a G1 gets a message (not while a bar is dragged)
  IF fxHi - fxLo > 400 AND csYF == 0 THEN csBusy("Working: Fisher's test adds up " + csCm(STRING(fxHi - fxLo + 1, 2, 0)) + " tables ..."); END;
''')
r('''  // the logs of C(c1, a), C(c2, b) and C(c3, c), each up to a constant
''', '''  IF frCnt > 150 THEN csBusy("Working: the exact test adds up " + csCm(STRING(frCnt, 2, 0)) + " tables ..."); END;
  // the logs of C(c1, a), C(c2, b) and C(c3, c), each up to a constant
''')
# ---- x10 N: words that follow from the table
r('MSGBOX("N would pass 10,000,000: the counts would no longer fit in the table\'s cells.");', 'MSGBOX("N would pass 100,000, more than this program takes here. The counts did not change.");')
S.cut('  IF scF > 1 THEN\n    TEXTOUT_P("Every count times 10', '  TEXTOUT_P("Any key or tap = back"', '''  // beta ver03: the words follow from this table's V, p and decision
  IF scF > 1 THEN
    TEXTOUT_P("Every count times 10: the row and column %", G1, 12, 158, 1, #000000h, 296);
    scY := " grows ten-fold.";
    IF scX2 < 0.0000001 THEN scY := " stays 0."; END;
    TEXTOUT_P("and V stay the same, and " + csX2S + scY, G1, 12, 171, 1, #000000h, 296);
    CASE
      IF scX2 < 0.0000001 THEN
        scS := "The rows have the same percentages, so p stays"; scY := "1.0000, however large the sample is.";
      END;
      IF csP >= csAlpha THEN
        scS := "p is smaller, but it is still not below " + csAl + ":"; scY := "ten times the data still do not show an effect.";
      END;
      IF csV < 0.1 THEN
        scS := "p is smaller only because there are more data."; scY := "The effect is significant, and still tiny.";
      END;
      IF scP >= csAlpha THEN
        scS := "The effect is the same size. Only the larger"; scY := "sample is enough evidence to reject " + csH0 + ".";
      END;
      DEFAULT
        scS := "p is smaller only because there are more data."; scY := "The size of the effect did not change.";
    END;
  ELSE
    TEXTOUT_P("Every count divided by 10 and rounded to a", G1, 12, 158, 1, #000000h, 296);
    scY := "whole number: the % and V hardly change.";
    IF ABS(csV - scV) > 0.02 THEN scY := "whole number, which changed the % and V a bit."; END;
    TEXTOUT_P(scY, G1, 12, 171, 1, #000000h, 296);
    CASE
      IF scP < csAlpha AND csP >= csAlpha THEN
        scS := "p is no longer below " + csAl + ": a small sample can"; scY := "miss an effect. Restore (Menu) = your counts.";
      END;
      IF csP > scP THEN
        scS := "With fewer data the same percentages give a"; scY := "larger p. Restore (Menu) = your counts.";
      END;
      DEFAULT
        scS := "So p did not grow here."; scY := "Restore (Menu) brings your counts back.";
    END;
  END;
  TEXTOUT_P(scS, G1, 12, 184, 1, #000000h, 296);
  TEXTOUT_P(scY, G1, 12, 197, 1, #000000h, 296);
''')
r("// percentages do not change, so neither does V -- but chi2 is\n// proportional to N, so p collapses.", "// percentages do not change, so neither does V -- but chi2 is\n// proportional to N, so p gets smaller.")
# ---- the results menu has Help
r('''    "N / 10: counts divided by 10",
    "Restore the original counts"});''', '''    "N / 10: counts divided by 10",
    "Restore the original counts",
    "Help: the words on the pages",
    "Help: all pages"});''')
r('  IF rmI == 4 THEN csRestore(); END;\n', '  IF rmI == 4 THEN csRestore(); END;\n  IF rmI == 5 THEN csHelp(7); END;\n  IF rmI == 6 THEN csHelp(1); END;\n')
# ---- one place for the limit of a count
r('''    IF csO(ckI) < 0 THEN ckBad := 1; END;
  END;
''', '''    IF csO(ckI) < 0 THEN ckBad := 1; END;
    IF csO(ckI) > 100000 AND ckBad == 0 THEN ckBad := 2; END;
  END;
  IF ckBad == 2 THEN
    MSGBOX("A count can be at most 100,000.");
    RETURN 0;
  END;
''')
r('akH := ("Observed count, a whole number " + CHAR(8805) + " 0");', 'akH := "A whole number, 0 to 100,000";')
r('''    MSGBOX("A count can be at most 100,000.");
  END;
  RETURN 1;''', '''    MSGBOX("A count can be at most 100,000. A count above that was not changed.");
  END;
  RETURN 1;''')
# ---- the grid: three rows leave a line for words
r('''  gmXT := gX0 + csNC * gCW;          // totals column, left edge''', '''  // beta ver03: rows a little lower in a three-row table, for a line of words under it
  gRH := 44; gTH := 32;
  IF csNR == 3 THEN gRH := 40; gTH := 29; END;
  gmXT := gX0 + csNC * gCW;          // totals column, left edge''')
r('gmYT + 18, 1, csORNG, 60);', 'gmYT + 16, 1, csORNG, 60);')
r('''  // beta 2: the soft keys take the bottom strip, so the results
''', '''  IF csNR == 3 THEN
    CASE
      IF gmMode == 1 THEN gmS := "Tap a cell to type its count.  Run: the test."; END;
      IF gmMode == 2 THEN gmS := "Tap a cell: how its E is made.  Red frame: E < 5."; END;
      IF gmMode == 3 THEN gmS := "Row % compares groups; col % profiles an outcome."; END;
      DEFAULT gmS := "Top: (O-E)" + csSqS + "/E, summing to " + csX2S + ".  |adj| " + CHAR(8805) + " 2: notable.";
    END;
    TEXTOUT_P(gmS, G1, 6, 203, 1, csGRAY, 308);
  END;
  // beta 2: the soft keys take the bottom strip, so the results
''')
r('TEXTOUT_P(csCm(gmS), G1, gmX + 32 - IP(5 * DIM(gmS)), gmY + 14, 3, #000000h, 62);', 'IF DIM(gmS) >= 7 THEN TEXTOUT_P(gmS, G1, gmX + 5, gmY + 15, 2, #000000h, 58); ELSE TEXTOUT_P(gmS, G1, gmX + 32 - IP(5 * DIM(gmS)), gmY + 14, 3, #000000h, 62); END;')
# ---- page 3: what C and G2 are
r('TEXTOUT_P("Contingency coefficient C = " + csCm(STRING(ROUND(csCC, 3), 2, 3)), G1, 12, 181', 'TEXTOUT_P("Also in software: contingency coefficient C = " + csCm(STRING(ROUND(csCC, 3), 2, 3)), G1, 12, 181')
r('TEXTOUT_P("Likelihood-ratio G" + csSqS + " = "', 'TEXTOUT_P("and likelihood-ratio G" + csSqS + " = "')
# ---- page 5: V when H0 is not rejected
r('''  TEXTOUT_P("Strength: V = " + csCm(STRING(ROUND(csV, 2), 2, 2)) + ", a " + csVWord(csV) + " effect (Cohen).", G1, 12, 106, 1, csBLUE, 296);
''', '''  // beta ver03: without evidence of an association V is only what this sample shows
  piS := ", a " + csVWord(csV) + " effect (Cohen).";
  IF csP >= csAlpha AND csV >= 0.1 THEN piS := " in this sample, too few cases to be sure."; END;
  TEXTOUT_P("Strength: V = " + csCm(STRING(ROUND(csV, 2), 2, 2)) + piS, G1, 12, 106, 1, csBLUE, 296);
''')
# ---- the bars: an axis for large counts, words
r('''    TEXTOUT_P(csCm(STRING(bcV, 2, bcDec)), G1, 4, bcY - 5, 1, csGRAY, 34);
''', '''    // beta ver03: from 100,000 the axis counts in thousands ("120k")
    IF bcYmx >= 100000 AND bcV > 0 THEN bcS := STRING(bcV / 1000, 2, 0) + "k"; ELSE bcS := csCm(STRING(bcV, 2, bcDec)); END;
    TEXTOUT_P(bcS, G1, 4, bcY - 5, 1, csGRAY, 34);
''')
r('''  LINE_P(G1, csPL, csPB, csPR, csPB, #000000h);
  // ---- the bars ----''', '''  LINE_P(G1, csPL, csPB, csPR, csPB, #000000h);
  IF bcYmx >= 100000 THEN TEXTOUT_P("k = 1,000", G1, 4, csPB + 5, 1, csGRAY, 60); END;
  // ---- the bars ----''')
r('''    IF DIM(bcS) <= 36 THEN TEXTOUT_P("drag bars", G1, 252, 204, 1, csGRAY, 56); END;''', '''    IF DIM(bcS) <= 32 THEN TEXTOUT_P("drag a solid bar", G1, 220, 204, 1, csGRAY, 96); END;''')
# ---- page 6: the fractions of p1 and p2 only where both fit
i = S.t.index('  TEXTOUT_P(csCm(("p" + CHAR(8321) + " = ")) + csCm(STRING(csO(1), 2, 0)) + "/"'); j = S.t.index('\n', i); l = S.t[i:j]
S.t = S.t[:i] + '''  // beta ver03: with counts near 100,000 the two fractions do not fit on one line
  IF DIM(csCm(STRING(csRT(1), 2, 0))) + DIM(csCm(STRING(csRT(2), 2, 0))) + DIM(csCm(STRING(csO(1), 2, 0))) + DIM(csCm(STRING(csO(3), 2, 0))) > 19 THEN
    TEXTOUT_P("p" + CHAR(8321) + " = " + STRING(ROUND(csP1, 4), 2, 4) + "   p" + CHAR(8322) + " = " + STRING(ROUND(csP2, 4), 2, 4) + "   (column 1 / row total)", G1, 12, 46, 1, #000000h, 296);
  ELSE
  ''' + l + '\n  END;' + S.t[j:]
# ---- the curve: an axis for a very large chi-square
r('''    TEXTOUT_P(csCm(STRING(cdV, 2, csCvDc)), G1, cdPx - 6, csPB + 6, 1, csGRAY, 30);''', '''    // beta ver03: from 10,000 the axis counts in thousands
    IF csCvX >= 10000 THEN cdS := STRING(cdV / 1000, 2, IFTE(csCvS < 1000, 1, 0)) + "k"; ELSE cdS := csCm(STRING(cdV, 2, csCvDc)); END;
    TEXTOUT_P(cdS, G1, MIN(cdPx - 6, 288), csPB + 6, 1, csGRAY, 32);''')
r('TEXTOUT_P(csX2S + " = " + csCm(STRING(ROUND(csX2, 2), 2, 2)), G1', 'TEXTOUT_P(csX2S + " = " + csCm(STRING(ROUND(csX2, 2), 2, IFTE(csX2 >= 10000, 0, 2))), G1', 2)
# ---- RR and OR far from 1
r('''// The APA form of a p-value''', '''// beta ver03: a ratio, RR or OR: three decimals; none from 10,000; six below 0.001;
// "> 1,000,000" and "< 0.000001" past that (a table like 99999, 1, 3, 100000)
csRat(rtV)
BEGIN
  IF rtV > 1000000 THEN RETURN "> 1,000,000"; END;
  IF rtV < 0.000001 THEN RETURN "< 0.000001"; END;
  IF rtV >= 10000 THEN RETURN csCm(STRING(rtV, 2, 0)); END;
  IF rtV < 0.001 THEN RETURN STRING(rtV, 2, 6); END;
  RETURN csCm(STRING(rtV, 2, 3));
END;

// the same after a name: "= 1.397", "> 1,000,000"
csRatEq(rqV)
BEGIN
  LOCAL rqS;
  rqS := csRat(rqV);
  IF rqV > 1000000 OR rqV < 0.000001 THEN RETURN rqS; END;
  RETURN "= " + rqS;
END;

// The APA form of a p-value''')
r('''TEXTOUT_P(csCm(("Relative risk p" + CHAR(8321) + "/p" + CHAR(8322) + " = ")) + csCm(STRING(ROUND(csRR, 3), 2, 3)) + " (" + csCm(STRING(ROUND(csRRL, 3), 2, 3)) + ", " + csCm(STRING(ROUND(csRRH, 3), 2, 3)) + ")",''', '''TEXTOUT_P("Relative risk p" + CHAR(8321) + "/p" + CHAR(8322) + " " + csRatEq(csRR) + " (" + csRat(csRRL) + ", " + csRat(csRRH) + ")",''')
r('''TEXTOUT_P("Odds ratio ad/bc = " + csCm(STRING(ROUND(csOdds, 3), 2, 3)) + " (" + csCm(STRING(ROUND(csORL, 3), 2, 3)) + ", " + csCm(STRING(ROUND(csORH, 3), 2, 3)) + ")",''', '''TEXTOUT_P("Odds ratio ad/bc " + csRatEq(csOdds) + " (" + csRat(csORL) + ", " + csRat(csORH) + ")",''')
# ---- the mosaic: a count only where it fits
r('''          TEXTOUT_P("C" + csCm(STRING(moC, 2, 0)) + " " + csCm(STRING(moL, 2, 0)), G1, moX + 3, moY + 2, 1, #000000h, moW - 4);''', '''          // beta ver03: the count only where all of it fits
          moS := "C" + STRING(moC, 2, 0);
          IF moW - 4 >= 18 + 6 * DIM(csCm(STRING(moL, 2, 0))) THEN moS := moS + " " + csCm(STRING(moL, 2, 0)); END;
          TEXTOUT_P(moS, G1, moX + 3, moY + 2, 1, #000000h, moW - 4);''')
# ---- help: moved in front of the results menu, Esc leaves, two pages of words
i = S.t.index('// beta 2, help page 4: why df = (r - 1)(c - 1), drawn on the'); j = S.t.index('// ------------------------------------------------------------\n// INIT AND MAIN'); H = S.t[i:j].rstrip('\n') + '\n\n'; S.t = S.t[:i] + S.t[j:]
H = H.replace('csHelp()\nBEGIN\n', '''// beta ver03: hpA is the page to start on: 1 for all, 7 for the words.  Esc leaves.
csHelp(hpA)
BEGIN
  IF hpA < 7 THEN
    IF csHelpA() == 4 THEN RETURN; END;
  END;
  csHelpW();
END;
''')
i = H.index('// beta ver03: hpA is'); top, rest = H[:i], H[i:]; k = rest.index('csHelpW();\nEND;\n') + len('csHelpW();\nEND;\n'); entry, body = rest[:k], rest[k:]
body = 'csHelpA()\nBEGIN\n' + body
assert body.count('  csWaitAny();\n') == 6
body = body.replace('  csWaitAny();\n', '  IF csWaitAny() == 4 THEN RETURN 4; END;\n')
body = body.rstrip('\n'); assert body.endswith('END;'); body = body[:-4] + '  RETURN 0;\nEND;\n\n'
for n in range(1, 7): 
    t = 'ChiTable help %d/6' % n
    top = top.replace(t, 'ChiTable help %d/8' % n); body = body.replace(t, 'ChiTable help %d/8' % n)
body = body.replace('"Any key = menu"', '"Any key = page 7, Esc = leave"'); top = top.replace('"Any key = page 6"', '"Any key = page 6, Esc = leave"')
for n in (2, 3, 4, 5): body = body.replace('"Any key = page %d"' % n, '"Any key = page %d, Esc = leave"' % n)
def page(title, foot, L):
    o = ['  DIMGROB_P(G1, 320, 240, #FFFFFFh);', '  RECT_P(G1, 4, 4, 315, 235, csBLUE, csLBLU);', '  TEXTOUT_P("%s", G1, 12, 8, 2, csBLUE, 296);' % title]; y = 30
    for l in L:
        if l is None: y += 5; continue
        c, t = l; o.append('  TEXTOUT_P(%s, G1, 12, %d, 1, %s, 298);' % (t, y, c)); y += 13
    assert y <= 222, y
    return '\n'.join(o + ['  TEXTOUT_P("%s", G1, 12, 222, 1, csFOOT, 296);' % foot, '  BLIT_P(G0, 0, 0, G1);']) + '\n'
B, M, K_, Y = 'csBLUE', 'csMAG', '#000000h', 'csGRAY'
W = '''// beta ver03: the words on the pages, and where the methods come from
csHelpW()
BEGIN
''' + page('ChiTable help 7/8: The words on the pages', 'Any key = page 8, Esc = leave', [
 (B, '"O: the count you observed.  E: the count expected if " + csH0 + " is true."'),
 (B, '"Adjusted residual (adj): how far O is from E, in standard errors."'),
 (B, '"  Beyond 2 or -2 is notable; beyond 3 or -3 is strong."'),
 None,
 (M, '"Cram" + CHAR(233) + "r\'s V: the strength, 0 (none) to 1 (perfect).  0.1 is small,"'),
 (M, '"  0.3 medium, 0.5 large (Cohen).  For these tables Cohen\'s w is"'),
 (M, '"  the same number, and so is " + CHAR(966) + " in a 2" + csTimes + "2, where " + CHAR(966) + " has a sign too."'),
 (M, '"C: an older measure of strength.  It never reaches 1."'),
 (M, '"G" + csSqS + ": a second way to test " + csH0 + ", built on logarithms.  In large"'),
 (M, '"  samples it is close to " + csX2S + "."'),
 None,
 (K_, '"p1, p2: the proportion of each row that is in column 1."'),
 (K_, '"z: the test that p1 = p2.  z" + csSqS + " is " + csX2S + ", so p is the same."'),
 (K_, '"p-value: how often " + csX2S + " would be this large or larger if " + csH0 + " is true."')]) + '  IF csWaitAny() == 4 THEN RETURN; END;\n' + page('ChiTable help 8/8: 2x2 words, limits, sources', 'Any key = back          ChiTable beta ver03, December 2026', [
 (K_, '"RD = p1 - p2.  RR = p1 / p2.  OR: the odds of column 1 in"'),
 (K_, '"  row 1 / its odds in row 2.  No effect: RD 0, RR 1, OR 1."'),
 (K_, '"Yates: " + csX2S + " made smaller, for small counts.  It is cautious."'),
 (K_, '"Fisher; Freeman-Halton (2" + csTimes + "3, 3" + csTimes + "2): exact p, any sample size."'),
 (K_, '"95% CI: made by a method that is right for 95 of 100 samples."'),
 None,
 (B, '"Each case counts once, in one cell.  Limits: counts to 100,000;"'),
 (B, '"  Fisher to 3,000 tables, Freeman-Halton to 10,000 (time)."'),
 None,
 (Y, '"Cohen 1988 (V, w); Haberman 1973 (adj); Yates 1934; Fisher"'),
 (Y, '"  1935; Freeman and Halton 1951; Newcombe 1998 (RD interval)."'),
 (Y, '"Examples: Radelet and Pierce 1991 and the General Social Survey"'),
 (Y, '"  2000, both as printed by Agresti."'),
 (Y, '"Written by Roger D. Metcalf with AI help (Claude)."')]) + '  csWaitAny();\nEND;\n\n'
HELLO = '''// beta ver03: the opening page
csHello()
BEGIN
''' + page('ChiTable: Do Two Things Go Together?', 'Any key or tap = start     ChiTable beta ver03, December 2026', [
 (K_, '"Is a death sentence tied to the victim\'s race? Is party tied"'),
 (K_, '"to gender? Count the cases in a table, and this program tests it."'),
 None,
 (B, '"It works out the counts you would expect if the two had"'),
 (B, '"nothing to do with each other, and compares them with yours."'),
 (B, '"A large difference gives a large " + csX2S + " and a small p-value."'),
 None,
 (K_, '"The table can have 2 rows and 2 or 3 columns, or 3 rows and"'),
 (K_, '"2 columns. Every case is counted once."'),
 None,
 (Y, '"A teaching aid, not checked for casework."'), None, 
 ('csRED', '"What to do: press any key, pick Examples, then the first one."'),
 ('csRED', '"Next turns the pages. Page 5 says what the result means."')]) + '  csWaitAny();\nEND;\n\n'
r('// The Menu soft key: a short list on top of whatever screen is\n', top + body + W + entry + '\n' + HELLO + '// The Menu soft key: a short list on top of whatever screen is\n')
r('IF mnI == 13 THEN csHelp(); END;', 'IF mnI == 13 THEN csHelp(1); END;')
r('  csInit();\n  mnRun := 1;', '  csInit();\n  csHello();\n  mnRun := 1;')
r('  csRCKey := ""; csRCP := -2;', '  csRCKey := ""; csRCP := -2; csFWKey := ""; csFMx := 1; csFMd := 0;')
S.save()
META = dict(changed=[
 ('The × 10 key says what the table shows.', 'After "every count times 10" the page always read "p collapses. A tiny effect", also when p had been small before or V is large. The words follow from the table now.'),
 ('A refusal names the right limit.', 'A count above 100,000 was refused with "10,000,000". The arrows and a drag stop at 100,000 too.'),
 ('No strength without evidence.', 'With H₀ not rejected the page still called a V of 0.50 a large effect. It reads "V = 0.50 in this sample, too few cases to be sure" now.'),
 ('Numbers far from 1.', 'A risk ratio of 0.0004 read 0.000; ratios have up to six decimals now, with "> 1,000,000" and "< 0.000001" past that.'),
 ('Large counts fit.', 'Counts of 10,000 or more ran into the next column of the corner table, and the axis labels of the bars into each other.'),
 ('The Fisher plot keeps its tables.', 'A key took about 2.9 s on a G1, now about 0.65 s, and "Working ..." shows while it counts.'),
 ('The forms name 0 to 100,000,', 'and C and G² are labelled as what other software shows.'),
 ('An opening page, eight help pages with the words, the limits and the sources, and Help in the results menu.', 'Esc leaves the help at once, and the version is on the screen.')],
 fixed=[('The page after "times 10" said "a tiny effect" for any table', 'A fixed sentence'),
  ('A count that was too large was refused with the wrong limit', 'The limit had changed, the sentence had not'),
  ('A strength was named for a table that gave no evidence of a link', 'The words looked at V alone'),
  ('A risk ratio below 0.0005 read 0.000', 'A fixed number of decimals'),
  ('Large counts ran into the next column', 'The columns were made for four digits')],
 steps=['The opening page and help 1 to 8: every line is whole, χ² and the arrows are drawn.', 'New table 2 × 2 with 3, 1, 1, 3: page 5 reads "V = 0.50 in this sample, too few cases to be sure".', 'The first example, Menu, times 10: the words under the table fit the table.', 'Type 100,001: refused, and the message says 100,000.', 'Plot: Fisher exact on the first example: "Working ..." at the start, then each key answers in under a second (note the time).', 'A 2 × 2 table with 60,000, 40,000, 50,000, 70,000: the corner table, the bars and the χ² curve have no label on another.'],
 choices=[('Counts stop at 100,000', 'the sums and the pictures stay readable'), ('χ² is given with and without the Yates correction', 'books differ')],
 limits='The times are worked out from the number of statements, not measured on a calculator.',
 book=['A picture of page 5, of the corner table or of the Fisher plot needs a new capture.', 'The program opens with a page before the menu: a step list that starts at the menu needs "press any key" first.'],
 same='No χ², p, V, RR, OR or Fisher p changed.')
