"""fix_AnovaLab.py -- round 105: builds programs/AnovaLab_beta_ver03.txt from beta ver02 by exact, counted replacements."""
from r105 import B
b = B('programs/AnovaLab_beta_ver02.txt', 'programs/AnovaLab_beta_ver03.txt')
b.r('// ANOVALAB - beta ver02  (13 Dec 2026)\n', '// ANOVALAB - beta ver03  (22 Dec 2026)\n')
b.r('  av_Band("AnovaLab - beta ver02");', '  av_Band("AnovaLab - beta ver03");')
b.r('''// beta ver02 (13 Dec 2026): Round 81: "PROB''', '''// beta ver03 (22 Dec 2026): Round 105: FAULTS FOUND BY READING, nearly all on the Variances pages.  (1) Leaving
//   "1 sigma" or "2 sigma" by Esc before the end changed the page: the old problem stood under the new label, or
//   its numbers were worked as the other kind of test.  Now a problem left by Esc changes nothing (av_V1Ask,
//   av_V2Ask).  (2) A one-sided test that is not significant said "No evidence against it" or "No evidence they
//   differ", which can be false in the other direction; it now says "No evidence that" and the alternative's own
//   words, and that the CI is two-sided.  (3) Numbers under 0.001 on these pages read 0.0000; they are written in
//   the Prime's scientific form (av_FitN).  (4) The page was worked out again at every key, 2 to 3 seconds each
//   with n = 1,000; now only for new data or a new alpha, after a "Working ..." line.  (5) The one-way "Working"
//   page comes from 200 values up (it was above 500), so the 1970 draft preset no longer stands still without a
//   word.  (6) Alpha is kept to 4 decimals and shown with as many as it has (0.0125 read 0.013), and a confidence
//   level with 2 decimals when it needs them (98.75%).  (7) Titles and labels are cut only when they do not fit:
//   the first dot plot's title and the label of typed numbers are whole.  (8) The word "area" twice on the curve
//   page, and a help line that gives the largest n.  No statistic, p-value or interval changed.
//   verify/round105/test/test_AnovaLab.py is the check.
// beta ver02 (13 Dec 2026): Round 81: "PROB''')
# 8. alpha and the confidence level as text
b.r('''// alpha as text: 0.05, 0.01, 0.001 ...
av_AS()
BEGIN
  IF ABS(avAlpha - ROUND(avAlpha, 2)) < 0.000000001 THEN RETURN av_Cm(av_Fx(avAlpha, 2)); END;
  RETURN av_Cm(av_Fx(avAlpha, 3));
END;
''', '''// alpha as text: 0.05, 0.01, 0.001, 0.0125 ... (av_SetAlpha keeps 4 decimals)
av_AS()
BEGIN
  IF ABS(avAlpha - ROUND(avAlpha, 2)) < 0.000000001 THEN RETURN av_Cm(av_Fx(avAlpha, 2)); END;
  IF ABS(avAlpha - ROUND(avAlpha, 3)) < 0.000000001 THEN RETURN av_Cm(av_Fx(avAlpha, 3)); END;
  RETURN av_Cm(av_Fx(avAlpha, 4));
END;
''')
b.r('''  RETURN av_Cm(av_Fx(clV, 1)) + "%";
END;
''', '''  IF ABS(clV - ROUND(clV, 1)) < 0.000001 THEN RETURN av_Cm(av_Fx(clV, 1)) + "%"; END;
  RETURN av_Cm(av_Fx(clV, 2)) + "%";
END;
''')
b.r('{"From 0.001 to 0.2; 0.05 is usual"}', '{"From 0.001 to 0.2, kept to 4 decimals; 0.05 is usual"}')
b.r('    avAlpha := saV;\n', '    avAlpha := ROUND(saV, 4);      // round 105: the alpha used is the alpha shown\n')
# 9. titles and labels
b.r('''  // a title longer than the band (font 2, about 8 px a character) is
  // shortened with ".." rather than cut mid-letter
  IF DIM(bnT) > 38 THEN
    TEXTOUT_P(LEFT(bnT, 36) + "..", G1, 4, 2, 2, #FFFFFFh, 312);
''', '''  // a title longer than the band (font 2, about 5.5 px a character as
  // measured) is shortened with ".." rather than cut mid-letter
  IF DIM(bnT) > 48 THEN
    TEXTOUT_P(LEFT(bnT, 46) + "..", G1, 4, 2, 2, #FFFFFFh, 312);
''')
b.r('av_Tx(av_Cut(avVLbl, 310), 4, 21, avGRAY);', 'av_Tx(av_Cut(avVLbl, 352), 4, 21, avGRAY);', 2)   # 55 characters
# 6. the Working page from 200 values
b.r('''  // block is copied out once and sorted.  Above 500 values a Working
  // page shows a bar per group, and Esc stops.
  avStop := 0;
  IF ocN > 500 THEN av_Busy("one-way ANOVA", ocN); END;''', '''  // block is copied out once and sorted.  From 200 values a Working
  // page shows a bar per group, and Esc stops.
  avStop := 0;
  IF ocN >= 200 THEN av_Busy("one-way ANOVA", ocN); END;''')
b.r('''    IF ocN > 500 THEN
      av_BusyStep(ocG, ocK);''', '''    IF ocN >= 200 THEN
      av_BusyStep(ocG, ocK);''')
# 4. small numbers on the Variances pages
b.r('": " + avSg + " = " + av_Gn(avVSg0) + "    " + avH1 + ": " + av_VAltS(av_Gn(avVSg0)), 4, 35', '": " + avSg + " = " + av_FitN(avVSg0, 80) + "    " + avH1 + ": " + av_VAltS(av_FitN(avVSg0, 80)), 4, 35')
b.r('av_Tx("s = " + av_Gn(avVS1) + ", s" + avSq + " = " + av_Gn(avVS1^2) + ", n = "', 'av_Tx("s = " + av_FitN(avVS1, 80) + ", s" + avSq + " = " + av_FitN(avVS1^2, 80) + ", n = "')
b.r('av_FitG(avVS1^2, 53) + " / " + av_FitG(avVSg0^2, 53)', 'av_FitN(avVS1^2, 60) + " / " + av_FitN(avVSg0^2, 60)')
b.r('av_Tx("s" + avS1 + " = " + av_Gn(avVS1) + " (n " + av_I(avVN1) + "),  s" + avS2 + " = " + av_Gn(avVS2) + " (n "', 'av_Tx("s" + avS1 + " = " + av_FitN(avVS1, 80) + " (n " + av_I(avVN1) + "),  s" + avS2 + " = " + av_FitN(avVS2, 80) + " (n "')
b.r('av_FitG(avVS1^2, 50) + " / " + av_FitG(avVS2^2, 50)', 'av_FitN(avVS1^2, 58) + " / " + av_FitN(avVS2^2, 58)')
b.r('": (" + av_Gn(avVLo) + ", " + av_Gn(avVHi) + ")", 4, 107, avGRN);', '": (" + av_FitN(avVLo, 80) + ", " + av_FitN(avVHi, 80) + ")", 4, 107, avGRN);', 2)
b.r('": (" + av_Gn(SQRT(avVLo)) + ", " + av_Gn(SQRT(avVHi)) + ")", 4, 119, avGRN);', '": (" + av_FitN(SQRT(avVLo), 80) + ", " + av_FitN(SQRT(avVHi), 80) + ")", 4, 119, avGRN);', 2)
# 3. the verdict of a one-sided test
b.r('''  av_Tx("(CIs for the population, from this sample)", 4, 131, avGRAY);
  IF avVMode == 1 THEN
''', '''  av_Tx("(CIs for the population, from this sample)", 4, 131, avGRAY);
  // round 105: a one-sided test speaks only of its own alternative
  IF avVMode == 1 THEN
    vrS := "No evidence against it (not proof it holds).";
    IF avVAlt > 1 THEN vrS := "No evidence that " + av_VAltS(av_FitN(avVSg0, 80)) + ".  (The CI is two-sided.)"; END;
''')
b.r('''evidence " + avSg + " is not " + av_Gn(avVSg0) + ".",
      "(" + avH1 + ": " + av_VAltS(av_Gn(avVSg0)) + ")",''', '''evidence " + avSg + " is not " + av_FitN(avVSg0, 80) + ".",
      "(" + avH1 + ": " + av_VAltS(av_FitN(avVSg0, 80)) + ")",''')
b.r('''(" + avSg + " = " + av_Gn(avVSg0) + ").",
      "No evidence against it (not proof it holds).");
  ELSE
''', '''(" + avSg + " = " + av_FitN(avVSg0, 80) + ").",
      vrS);
  ELSE
    vrS := "No evidence they differ (not proof of equal).";
    IF avVAlt > 1 THEN vrS := "No evidence that " + av_VAltS("1") + ".  (The CI is two-sided.)"; END;
''')
b.r('''      "No evidence they differ (not proof of equal).");
''', '''      vrS);
''')
# 7. "area" twice
b.r('av_Tx("area (" + av_PT(MIN(avVPL, avVPU)) + " each), p "', 'av_Tx("(" + av_PT(MIN(avVPL, avVPU)) + " each), p "')
# 1., 2., 5., 10. the questions
b.r('''  LOCAL vaI, vaS, vaN, vaS0, vaC, vaG;
  LOCAL vaL1, vaL2;
''', '''  LOCAL vaI, vaS, vaN, vaS0, vaC, vaG;
  LOCAL vaL1, vaL2, vaT, vaM;
''')
b.r('    avVLbl := avOSh(vaG) + ": " + avOTtl;', '    vaT := avOSh(vaG) + ": " + avOTtl;')
b.r('"Sample size (a whole number, 2 or more)"', '"Sample size: a whole number, 2 to 10,000"')
b.r('    avVLbl := "Typed: s = " + av_Gn(vaS) +', '    vaT := "Typed: s = " + av_FitN(vaS, 80) +')
b.r('''  avVMode := 1;
  vaI := av_PickAlt(av_Gn(vaS0));
  IF vaI == 0 THEN RETURN 0; END;
  avVAlt := vaI; avVS1 := vaS; avVN1 := vaN; avVSg0 := vaS0; avVCL := vaC;
  av_VCompute();
  RETURN 1;''', '''  // round 105: a problem left by Esc changes nothing (the kind of test goes back, the label waits until here)
  vaM := avVMode; avVMode := 1;
  vaI := av_PickAlt(av_FitN(vaS0, 80));
  IF vaI == 0 THEN avVMode := vaM; RETURN 0; END;
  avVAlt := vaI; avVS1 := vaS; avVN1 := vaN; avVSg0 := vaS0; avVCL := vaC; avVLbl := vaT;
  avVHas := 1;                       // av_VView works it out
  RETURN 1;''')
b.r('''  LOCAL vbG1, vbG2, vbL;
''', '''  LOCAL vbG1, vbG2, vbL, vbT, vbM;
''')
b.r('    avVLbl := avOSh(vbG1) + " / " + avOSh(vbG2) + ": " + avOTtl;', '    vbT := avOSh(vbG1) + " / " + avOSh(vbG2) + ": " + avOTtl;')
b.r('    avVLbl := "Typed (illustrative numbers)";', '    vbT := "Typed (illustrative numbers)";')
b.r('''  avVMode := 2;
  vbI := av_PickAlt("1");
  IF vbI == 0 THEN RETURN 0; END;''', '''  vbM := avVMode; avVMode := 2;
  vbI := av_PickAlt("1");
  IF vbI == 0 THEN avVMode := vbM; RETURN 0; END;''')
b.r('''avVN2 := vbN2; avVCL := vbC;
  av_VCompute();
  RETURN 1;''', '''avVN2 := vbN2; avVCL := vbC; avVLbl := vbT;
  avVHas := 1;                       // av_VView works it out
  RETURN 1;''')
b.r('''  LOCAL vvK, vvA, vvGo, vvSl;
  IF avVHas == 0 THEN RETURN 0; END;
  avScr := 1; vvGo := 1;
''', '''  LOCAL vvK, vvA, vvGo, vvSl, vvC;
  IF avVHas == 0 THEN RETURN 0; END;
  avScr := 1; vvGo := 1;
  vvC := 1;                          // round 105: 1 = work it out (new data or a new alpha), 0 = only draw
''')
b.r('''  WHILE vvGo == 1 DO
    av_VCompute();
''', '''  WHILE vvGo == 1 DO
    IF vvC == 1 THEN
      IF avVN1 >= 200 THEN
        RECT_P(G0, 0, 204, 319, 217, #FFFFFFh, #FFFFFFh);
        TEXTOUT_P("Working ...", G0, 4, 206, 1, avRED);
      END;
      av_VCompute(); vvC := 0;
    END;
''')
b.r('    IF vvA == 3 THEN av_V1Ask(); avScr := 1; END;\n    IF vvA == 4 THEN av_V2Ask(); avScr := 1; END;\n', '    IF vvA == 3 THEN vvC := av_V1Ask(); avScr := 1; END;\n    IF vvA == 4 THEN vvC := av_V2Ask(); avScr := 1; END;\n')
b.r('    IF vvA == 13 THEN av_SetAlpha(); END;\n', '    IF vvA == 13 THEN av_SetAlpha(); vvC := 1; END;\n')
b.write()
