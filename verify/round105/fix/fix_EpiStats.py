"""fix_EpiStats.py -- round 105: builds programs/EpiStats_beta_ver04.txt from beta ver03 by exact, counted replacements."""
import re
from r105 import B
b = B('programs/EpiStats_beta_ver03.txt', 'programs/EpiStats_beta_ver04.txt')
b.r('// EPISTATS - beta ver03\n', '// EPISTATS - beta ver04\n')
b.r('CHOOSE(choice, "EpiStats beta ver03 ═════",', 'CHOOSE(choice, "EpiStats beta ver04 ═════",')
b.r('{"EpiStats beta ver03",', '{"EpiStats beta ver04",')
b.r('''// beta ver03 (21 Dec 2026): Round 100: THE LABELS''', '''// beta ver04 (22 Dec 2026): Round 105: FAULTS FOUND BY READING.  (1) 999 was both a number and the code for
//   "undefined": the table 27, 1, 1, 37, whose OR is 999, read "undef".  Inside the program the code is now esUD
//   (-1E99, which no result can take); in Home an undefined result is still 999, as help page 8 says (es_Home).
//   (2) Results that are 0/0 read as numbers: PPV with no positive test and NPV with no negative test (0.0%), the
//   attributable fractions with no case among the exposed (0.0%), and kappa when only one answer was used
//   (1.000, "Almost Perfect"); they read "undef".  (3) A power under half of alpha gave a sample size from the
//   square of a negative sum; the forms now take a power from 0.5 to 0.999.  (4) The tests page said
//   "* Significant at α = 0.05" for every table; it now says what the three p-values are.  (5) The risk pages said
//   that the exposure INCREASES risk, whatever the data; they now give the difference in these data, say whether
//   the 95% CI of the RR includes 1, and say "if the exposure is the cause".  "2.00x higher" is "2.00 times the
//   risk in the unexposed group".  (6) Stratified: a stratum with a wide CI is "too wide to draw", not without
//   one; a missing Breslow-Day test gives its true reason; and a large Breslow-Day p is "no sign" that the ORs
//   differ, not proof that they are alike.  (7) Fisher's test walks from one table to the next by the ratio of
//   neighbors (as es_NCFill does): the same p.  The largest table's results come in about 6 s, not 24, after a
//   line "Working ...".  (8) A ratio above 9,999 is a whole number, an interval with a negative upper end reads
//   "-81.0 to -19.0%", and three help lines and the note on page 7 of the 2×2 module are mended.
//   verify/round105/test/test_EpiStats.py is the check.
// beta ver03 (21 Dec 2026): Round 100: THE LABELS''')
# ---- 7. the code for "undefined"
b.r('''    IF x == 999 OR x == 9999 THEN RETURN "undef"; END;
    IF ABS(x) > 9999 THEN RETURN STRING(x, 1, 0); END;
''', '''    IF x == esUD THEN RETURN "undef"; END;       // beta ver04: esUD, not 999 (an OR can be 999)
    IF ABS(x) > 9999 THEN RETURN STRING(ROUND(x, 0), 2, 0); END;
''')
b.r('''    IF x == 999 OR x == 9999 THEN RETURN "undef"; END;
''', '''    IF x == esUD THEN RETURN "undef"; END;
''')
b.r('''// v1.4: a CI is blanked when it is the "not computed" default {0,0}
// OR when either bound is the 999 sentinel that es_CalcRRCI returns
''', '''// v1.4: a CI is blanked when it is the "not computed" default {0,0}
// OR when either bound is the esUD code (999 before beta ver04) that es_CalcRRCI returns
''')
# ---- 14. a negative upper end
b.r('''    IF asPct THEN
        RETURN "(" + STRING(ROUND(cil(1)*100, 1), 2, 1) + "-" + STRING''', '''    IF asPct THEN
        // beta ver04: "(-81.0 to -19.0%)", not "(-81.0--19.0%)"
        IF cil(2) < 0 THEN RETURN "(" + STRING(ROUND(cil(1)*100, 1), 2, 1) + " to " + STRING(ROUND(cil(2)*100, 1), 2, 1) + "%)"; END;
        RETURN "(" + STRING(ROUND(cil(1)*100, 1), 2, 1) + "-" + STRING''')
b.r('''        IF fdRE(fdI) == 999 OR fdRE(fdI) <= 0 OR fdRL(fdI) <= 0 OR fdRH(fdI) >= 999 THEN fdRF(fdI) := -1; END;
''', '''        IF fdRE(fdI) == esUD OR fdRE(fdI) <= 0 OR fdRL(fdI) <= 0 OR fdRH(fdI) >= 1000 THEN fdRF(fdI) := -1; END;
''')
out = []; n = 0
for ln in b.t.split('\n'):
    if not ln.lstrip().startswith('//') and '"' not in ln.split('//')[0]:
        code, sep, com = ln.partition('//')
        code, k = re.subn(r'(?<![\d.,])999(?![\d.,])', 'esUD', code); n += k; ln = code + sep + com
    out.append(ln)
b.t = '\n'.join(out); b.n += n
print('999 -> esUD in', n, 'places of the code')
b.r('    IF stV == 999 THEN RETURN "undef"; END;', '    IF stV == esUD THEN RETURN "undef"; END;')
b.r('        IF etL(1) == 999 THEN RETURN "undef"; END;', '        IF etL(1) == esUD THEN RETURN "undef"; END;')
b.r('    IF cil(1) == 999 OR cil(2) == 999 THEN RETURN ""; END;', '    IF cil(1) == esUD OR cil(2) == esUD THEN RETURN ""; END;')
b.r('''// ---- the 2x2 being typed in the entry grid ----
LOCAL esCel,''', '''// ---- beta ver04: the code for "undefined", -1E99 (set in es_Init): no result can take it, as an OR can take 999 ----
LOCAL esUD;
// ---- the 2x2 being typed in the entry grid ----
LOCAL esCel,''')
b.r('''    // an empty table for each of modules 1-3
    esM1 :=''', '''    esUD := -1E99;                     // beta ver04
    // an empty table for each of modules 1-3
    esM1 :=''')
b.r('''            IF choice == 8 THEN RETURN "Results in EP_* variables"; END;
        END;

    UNTIL choice == 0 OR choice == 8;

''', '''            IF choice == 8 THEN es_Home(); RETURN "Results in EP_* variables"; END;
        END;

    UNTIL choice == 0 OR choice == 8;

    es_Home();
''')
b.r('''    es_Module_Table2x2();
    esDir := 0;
    RETURN EP_fisher_p;
END;
''', '''    es_Module_Table2x2();
    esDir := 0;
    es_Home();
    RETURN EP_fisher_p;
END;

// beta ver04: what Home sees.  Inside the program an undefined result is
// esUD; when the program ends it becomes 999, the code that help page 8
// names.  es_HomeV takes one result, a number or a list {low, high}.
es_HomeV(hmV)
BEGIN
    LOCAL hmI;
    IF TYPE(hmV) == 6 THEN
        FOR hmI FROM 1 TO SIZE(hmV) DO
            IF hmV(hmI) == esUD THEN hmV(hmI) := 999; END;
        END;
        RETURN hmV;
    END;
    IF hmV == esUD THEN RETURN 999; END;
    RETURN hmV;
END;

es_Home()
BEGIN
    EP_OR := es_HomeV(EP_OR); EP_OR_CI := es_HomeV(EP_OR_CI);
    EP_RR := es_HomeV(EP_RR); EP_RR_CI := es_HomeV(EP_RR_CI);
    EP_RD := es_HomeV(EP_RD); EP_NNT := es_HomeV(EP_NNT);
    EP_AFe := es_HomeV(EP_AFe); EP_AFp := es_HomeV(EP_AFp);
    EP_sens := es_HomeV(EP_sens); EP_spec := es_HomeV(EP_spec);
    EP_ppv := es_HomeV(EP_ppv); EP_npv := es_HomeV(EP_npv);
    EP_LRpos := es_HomeV(EP_LRpos); EP_LRneg := es_HomeV(EP_LRneg);
    EP_youden := es_HomeV(EP_youden); EP_kappa := es_HomeV(EP_kappa);
    EP_OR_CMLE := es_HomeV(EP_OR_CMLE); EP_OR_CMLE_CI := es_HomeV(EP_OR_CMLE_CI);
    EP_IRR := es_HomeV(EP_IRR);
    EP_OR_MH := es_HomeV(EP_OR_MH); EP_RR_MH := es_HomeV(EP_RR_MH); EP_IRR_MH := es_HomeV(EP_IRR_MH);
END;
''')
# ---- 5. Fisher's test by the ratio of neighbors
b.r('''    LOCAL r1, r2, k1, k2, N;
    LOCAL amin, amax, fa, fb, fc, fd;   // v1.4: the loop cells were ai..di; "ci" is the built-in Ci
    LOCAL lnp0, lnpi, psum, constpart;
''', '''    LOCAL r1, r2, k1, k2, N;
    LOCAL amin, amax, fa;
    LOCAL lnp0, lnpi, psum, constpart;
''')
b.r('''    psum := 0;
    FOR fa FROM amin TO amax DO
        fb := r1 - fa;
        fc := k1 - fa;
        fd := k2 - fb;
        lnpi := constpart - es_lngamma(fa+1)-es_lngamma(fb+1)-es_lngamma(fc+1)-es_lngamma(fd+1);
        IF lnpi <= lnp0 + 0.00000001 THEN
            psum := psum + EXP(lnpi);
        END;
    END;
''', '''    // beta ver04: from the observed table up to amax, then down to amin,
    // by the ratio of neighbors, one LN a table (four log-gammas a table
    // took 24 s for N = 2,000).  lnpi is ln(P/P observed).  The log
    // probabilities rise to one peak and fall, so below -46 (1E-20 of the
    // observed table's own) every later table is smaller still: stop.
    psum := EXP(lnp0);
    fa := a; lnpi := 0;
    WHILE fa < amax AND lnpi > -46 DO
        lnpi := lnpi + LN((r1 - fa)*(k1 - fa)/((fa + 1)*(k2 - r1 + fa + 1)));
        fa := fa + 1;
        IF lnpi <= 0.00000001 THEN psum := psum + EXP(lnp0 + lnpi); END;
    END;
    fa := a; lnpi := 0;
    WHILE fa > amin AND lnpi > -46 DO
        lnpi := lnpi + LN(fa*(k2 - r1 + fa)/((r1 - fa + 1)*(k1 - fa + 1)));
        fa := fa - 1;
        IF lnpi <= 0.00000001 THEN psum := psum + EXP(lnp0 + lnpi); END;
    END;
''')
b.r('''    hfLL := MAKELIST(0, K, 1, hfNA, 1);
    hfMx := hfL0; hfS := 0;
    FOR hfI FROM 1 TO hfNA DO
        hfAp := hfMin + hfI - 1;
        hfLL(hfI) := hfCst - es_lngamma(hfAp+1) - es_lngamma(hfR1-hfAp+1) - es_lngamma(hfC1-hfAp+1) - es_lngamma(hfC2-hfR1+hfAp+1);
        IF hfLL(hfI) > hfMx THEN hfMx := hfLL(hfI); END;
        IF hfLL(hfI) <= hfL0 + 0.00000001 THEN hfS := hfS + EXP(hfLL(hfI)); END;
    END;
    // trim the far tails (ln 1E-7 = -16.1), never past the observed bar
    hfOb := hfA - hfMin + 1;
''', '''    // beta ver04: by the ratio of neighbors, as es_FisherExact; a table
    // never reached (below e^-46 of the observed one) keeps -100,000
    hfLL := MAKELIST(-100000, K, 1, hfNA, 1);
    hfOb := hfA - hfMin + 1;
    hfLL(hfOb) := hfL0;
    hfMx := hfL0; hfS := EXP(hfL0);
    hfI := hfOb; hfLo := 0;
    WHILE hfI < hfNA AND hfLo > -46 DO
        hfAp := hfMin + hfI - 1;
        hfLo := hfLo + LN((hfR1 - hfAp)*(hfC1 - hfAp)/((hfAp + 1)*(hfC2 - hfR1 + hfAp + 1)));
        hfI := hfI + 1;
        hfLL(hfI) := hfL0 + hfLo;
        IF hfLL(hfI) > hfMx THEN hfMx := hfLL(hfI); END;
        IF hfLo <= 0.00000001 THEN hfS := hfS + EXP(hfLL(hfI)); END;
    END;
    hfI := hfOb; hfLo := 0;
    WHILE hfI > 1 AND hfLo > -46 DO
        hfAp := hfMin + hfI - 1;
        hfLo := hfLo + LN(hfAp*(hfC2 - hfR1 + hfAp)/((hfR1 - hfAp + 1)*(hfC1 - hfAp + 1)));
        hfI := hfI - 1;
        hfLL(hfI) := hfL0 + hfLo;
        IF hfLL(hfI) > hfMx THEN hfMx := hfLL(hfI); END;
        IF hfLo <= 0.00000001 THEN hfS := hfS + EXP(hfLL(hfI)); END;
    END;
    // trim the far tails (ln 1E-7 = -16.1), never past the observed bar
''')
b.r('''    c2 := b + d;
    p1 := r1 * r2 * c1 * c2;
''', '''    c2 := b + d;
    p1 := r1 * r2 * c1 * c2;
    IF N > 40 THEN es_Busy(); END;     // beta ver04: about 2 s for N = 100, 6 s for N = 2,000
''')
b.r('''  esOOK := 2;
  IF esCO(4) >= 3 THEN RETURN 0; END;
  cfS := esNHi - esNLo + 1;
''', '''  esOOK := 2;
  IF esCO(4) >= 3 THEN RETURN 0; END;
  cfS := esNHi - esNLo + 1;
  IF cfS > 40 THEN es_Busy(); END;           // beta ver04: about 4 s for the largest table
''')
b.r('''// Draw Page Header
''', '''// beta ver04: a line on the screen before a computation of 2 s or more;
// the page that follows covers it.
es_Busy()
BEGIN
    RECT_P(G0, 0, 203, 319, 217, #FFFFFFh, #FFFFFFh);
    TEXTOUT_P("Working ...", G0, 8, 205, 1, esRED);
END;

// Draw Page Header
''')
# ---- 12. kappa of a table with one answer
b.r('''        rpK := 1;
        IF rpPe < 1 THEN rpK''', '''        rpK := esUD;
        IF rpPe < 1 THEN rpK''')
b.r('''        rpY := es_ALine("Kappa = (po-pe)/(1-pe) = " + es_Cm(STRING(ROUND(rpK, 3), 2, 3)) + " (" + es_KapTxt(rpK) + ")", rpY, esGRN);
''', '''        // beta ver04: pe = 1 makes kappa 0/0
        IF rpK == esUD THEN
            rpS := "undef (only one answer was used)";
        ELSE
            rpS := es_Cm(STRING(ROUND(rpK, 3), 2, 3)) + " (" + es_KapTxt(rpK) + ")";
        END;
        rpY := es_ALine("Kappa = (po-pe)/(1-pe) = " + rpS, rpY, esGRN);
''')
b.r('''        kappa := 1;
    END;
    EP_kappa := kappa;''', '''        kappa := esUD;                      // beta ver04: 0/0, only one answer was used
    END;
    EP_kappa := kappa;''')
b.r('''    TEXTOUT_P("(" + kappaInterp + ")", G1, 210, y, 1, RGB(90,90,90));
''', '''    IF kappa == esUD THEN kappaInterp := "one answer only"; END;
    TEXTOUT_P("(" + kappaInterp + ")", G1, 210, y, 1, RGB(90,90,90));
''')
# ---- 1. the tests page
b.r('''    TEXTOUT_P("* Significant at α = 0.05", G1, 10, y, 1, RGB(255,0,0));
''', '''    // beta ver04: what the p-values above say (Fisher's is -1 when it is not computed)
    IF MAX(MAX(chisq_p, chisq_yates_p), fisher_p) < 0.05 THEN
        TEXTOUT_P("* p < 0.05 in every test: significant at α = 0.05", G1, 10, y, 1, RGB(255,0,0));
    ELSE
        IF MIN(MIN(chisq_p, chisq_yates_p), IFTE(fisher_p < 0, 1, fisher_p)) < 0.05 THEN
            TEXTOUT_P("* marks p < 0.05.  The tests disagree: a borderline result.", G1, 10, y, 1, RGB(255,0,0));
        ELSE
            TEXTOUT_P("No p here is under 0.05: not significant at α = 0.05", G1, 10, y, 1, RGB(90,90,90));
        END;
    END;
''')
# ---- 2., 13. the risk module
b.r('''    // v1.4: the "x higher / x lower" ratio divides by the smaller
    // risk, which is 0 when one group has no events (c = 0 or a = 0).
''', '''    // beta ver04: what the data show, not that the exposure causes it,
    // and the ratio is always Re/Ru, the RR of page 2.
    // v1.4: the "x higher / x lower" ratio divides by the smaller
    // risk, which is 0 when one group has no events (c = 0 or a = 0).
''')
b.r('"Exposure INCREASES risk"', '"Risk was higher in the exposed group"')
b.r('"Exposure DECREASES risk"', '"Risk was lower in the exposed group"')
b.r('es_Cm(es_FmtNum(Rexp/Runexp, 2)) + "x higher in exposed"', 'es_Cm(es_FmtNum(Rexp/Runexp, 2)) + " times the risk in the unexposed group"')
b.r('es_Cm(es_FmtNum(Runexp/Rexp, 2)) + "x lower in exposed"', 'es_Cm(es_FmtNum(Rexp/Runexp, 2)) + " times the risk in the unexposed group"')
b.r('"Ratio undefined: no events in exposed group"', '"No events in the exposed group: the RR is 0"')
b.r('''            TEXTOUT_P("No difference in risk", G1, 10, y, 2, RGB(0,0,0));
        END;
    END;
''', '''            TEXTOUT_P("No difference in risk", G1, 10, y, 2, RGB(0,0,0));
        END;
    END;
    IF Rexp <> Runexp AND EP_RR_CI(2) <> esUD THEN
        y := y + 13;
        IF EP_RR_CI(1) <= 1 AND EP_RR_CI(2) >= 1 THEN
            TEXTOUT_P("The 95% CI of the RR includes 1: it may be no difference.", G1, 10, y, 1, RGB(0,0,0));
        ELSE
            TEXTOUT_P("The 95% CI of the RR does not include 1.", G1, 10, y, 1, RGB(0,0,0));
        END;
    END;
''')
b.r('"1 additional case occurs due to exposure"', '"1 additional case, if the exposure is the cause"')
b.r('''                TEXTOUT_P("1 case", G1, 10, y, 1, RGB(90,90,90));''', '''                TEXTOUT_P("1 case, if the exposure is the cause", G1, 10, y, 1, RGB(90,90,90));''')
b.r('"% of cases in exposed due to exposure"', '"of the cases in the exposed, if the exposure is the cause"')
b.r('"% of all cases due to exposure"', '"of all the cases, if the exposure is the cause"')
# ---- 8. the attributable fractions
b.r('''        AFe := 0;
        EP_AFe := 0;
''', '''        AFe := esUD;                        // beta ver04: no case in the exposed: a division by 0
        EP_AFe := esUD;
''')
b.r('''        AFp := 0;
        EP_AFp := 0;
''', '''        AFp := esUD;
        EP_AFp := esUD;
''')
b.r('''        APe := 0;
''', '''        APe := esUD;                        // beta ver04: no case in the exposed: a division by 0
''')
b.r('''        APt := 0;
''', '''        APt := esUD;
''')
b.r('TEXTOUT_P(IFTE(APe < -9999, "< " + CHAR(8722) + "9,999", es_Cm(es_FmtNum(APe, 1))) + "%",', 'TEXTOUT_P(IFTE(APe == esUD, "undef", IFTE(APe < -9999, "< " + CHAR(8722) + "9,999", es_Cm(es_FmtNum(APe, 1))) + "%"),')
b.r('TEXTOUT_P(IFTE(APt < -9999, "< " + CHAR(8722) + "9,999", es_Cm(es_FmtNum(APt, 1))) + "%",', 'TEXTOUT_P(IFTE(APt == esUD, "undef", IFTE(APt < -9999, "< " + CHAR(8722) + "9,999", es_Cm(es_FmtNum(APt, 1))) + "%"),')
# ---- 3. PPV and NPV (and what Home holds for a sensitivity or a specificity with an empty column)
b.r('''    ELSE
        sens := 0;
''', '''    ELSE
        sens := 0; EP_sens := esUD;
''')
b.r('''    ELSE
        spec := 0;
''', '''    ELSE
        spec := 0; EP_spec := esUD;
''')
b.r('''        ppv := 0;
''', '''        ppv := esUD; EP_ppv := esUD;        // beta ver04: no positive test: 0/0
''')
b.r('''        npv := 0;
''', '''        npv := esUD; EP_npv := esUD;        // beta ver04: no negative test: 0/0
''')
b.r('''    TEXTOUT_P(es_Cm(es_FmtPct(ppv)), G1, 120, y, 2, RGB(0,140,60));
''', '''    s1S := es_Cm(es_FmtPct(ppv));
    IF ppv == esUD THEN s1S := "undef (no Test+)"; END;
    TEXTOUT_P(s1S, G1, 120, y, 2, RGB(0,140,60));
''')
b.r('''    TEXTOUT_P(es_Cm(es_FmtPct(npv)), G1, 120, y, 2, RGB(0,140,60));
''', '''    s1S := es_Cm(es_FmtPct(npv));
    IF npv == esUD THEN s1S := "undef (no Test-)"; END;
    TEXTOUT_P(s1S, G1, 120, y, 2, RGB(0,140,60));
''')
# ---- 9. to 11. the stratified pages
b.r('''                fdS := fdNm + " = " + es_Cm(es_FmtNum(fdRE(fdI), 2)) + ": no log-scale CI";
''', '''                fdS := fdNm + " = " + es_Cm(es_FmtNum(fdRE(fdI), 2)) + ": no log-scale CI";
                IF fdRL(fdI) > 0 AND fdRH(fdI) >= 1000 THEN fdS := fdNm + " = " + es_Cm(es_FmtNum(fdRE(fdI), 2)) + ": CI too wide to draw"; END;
''')
b.r('''                smY := es_ALine("Breslow-Day: undefined (an empty margin)", smY, esGRAY);
''', '''                // beta ver04: the reason that holds for these data
                smS := "an empty margin";
                IF smM(1) == esUD THEN smS := "the M-H OR is undefined"; END;
                IF smM(1) == 0 THEN smS := "the M-H OR is 0"; END;
                smY := es_ALine("Breslow-Day: undefined (" + smS + ")", smY, esGRAY);
''')
b.r('''                rtY := es_ALine("Strata ORs homogeneous (Breslow-Day p = " + es_Cm(STRING(rtM(12), 2, 2)) + "):", rtY, #000000h);
                rtY := es_ALine("one adjusted OR is a fair summary.", rtY, #000000h);
''', '''                rtY := es_ALine("No sign that the strata ORs differ (Breslow-Day p = " + es_Cm(STRING(rtM(12), 2, 2)) + "):", rtY, #000000h);
                rtY := es_ALine("one adjusted OR is fair, but small strata can hide a difference.", rtY, #000000h);
''')
b.r('''            rtY := es_ALine("No Breslow-Day test (an empty row or column", rtY, esGRAY);
            rtY := es_ALine("in a stratum): compare the strata on page 3.", rtY, esGRAY);
''', '''            IF rtM(1) == esUD OR rtM(1) == 0 THEN
                rtY := es_ALine("No Breslow-Day test (the M-H OR is " + IFTE(rtM(1) == 0, "0", "undefined") + "):", rtY, esGRAY);
                rtY := es_ALine("compare the strata on page 3.", rtY, esGRAY);
            ELSE
                rtY := es_ALine("No Breslow-Day test (an empty row or column", rtY, esGRAY);
                rtY := es_ALine("in a stratum): compare the strata on page 3.", rtY, esGRAY);
            END;
''')
# ---- 4., 17. sample size
b.r('"Desired power (e.g. 0.80)"', '"From 0.5 to 0.999; 0.80 is usual"', 2)
b.r('''    IF power <= 0 OR power >= 1 THEN
        MSGBOX("Power must be between 0 and 1 (0.80 is usual).");
''', '''    // beta ver04: below α/2 the formula squares a negative sum, and n grows again as the power falls
    IF power < 0.5 OR power > 0.999 THEN
        MSGBOX("Power must be from 0.5 to 0.999 (0.80 is usual).");
''', 2)
b.r('''    IF 2*n >= 1000000 THEN y := y + 20; END;
    TEXTOUT_P("N = " + es_Cm(STRING(2*n,1,0)), G1, IFTE(2*n >= 1000000, 150, 200), y, 3, RGB(0,140,60));
    es_DrawFooter(0);''', '''    IF 2*n >= 1000000 THEN y := y + 20; END;
    TEXTOUT_P("N = " + es_Cm(STRING(2*n,1,0)), G1, IFTE(2*n >= 1000000, 150, 200), y, 3, RGB(0,140,60));
    TEXTOUT_P("Normal approximation: a t-test needs slightly more.", G1, 10, 207, 1, RGB(90,90,90));
    es_DrawFooter(0);''')
# ---- 6., 16., 18. words
b.r('"% for any p, so it is wider than Wilson (conservative).",', '"% for any p, so it is usually wider than Wilson (conservative).",')
b.r('''        // right -- the longer of the two, since exact never covers less
        // than 95 %''', '''        // right -- usually the longer of the two, since exact never covers
        // less than 95 % (not for 0 or n of 46 or more)''')
b.r('"A rare disease makes most positives false.",', '"A rare disease can make most positives false.",')
b.r('''  TEXTOUT_P("Why two? This one fixes all four totals, as", G1, 6, 188, 1, #000000h, 308);
  TEXTOUT_P("Fisher's test does: nearer 1; big N: the same.", G1, 6, 200, 1, #000000h, 308);
''', '''  TEXTOUT_P("The exact OR fixes all four totals, as Fisher's test does.", G1, 6, 188, 1, #000000h, 308);
  TEXTOUT_P("It is nearer to 1 than ad/bc; in a big table the two agree.", G1, 6, 200, 1, #000000h, 308);
''')
b.write()
