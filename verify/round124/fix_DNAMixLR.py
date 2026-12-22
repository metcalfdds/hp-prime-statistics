"""fix_DNAMixLR.py: builds DNAMixLR beta ver08 from beta ver07 (round 124)"""
from pk import *
S = Prg('DNAMixLR', 7); r = S.r
S.head('''// beta ver08 (22 Dec 2026): Round 124: WHAT THE VIRTUAL CALCULATOR SHOWED in beta ver07.  No probability, LR or
//   formula changed.
//   * TOO FEW PEOPLE UNDER BOTH HYPOTHESES.  Five or more alleles with V + S against V + 1 unknown gave "Hd cannot
//     produce this mixture ... Check the genotypes", though the genotypes were right: a third person is needed on
//     both sides.  Every page now says how many more unknowns to try, under Hd and, when it needs them, under Hp.
//   * EIGHT ALLELES.  A form shows seven fields to a page.  The 7th Enter went back to field 1, so the 8th number
//     replaced the first and field 8 kept its default.  Eight alleles are now asked in two forms of four.
//   * A CUT NUMBER.  "4 unknowns must supply (six names): P = 3.177" had lost its E-4 at the edge of the screen.  When
//     the names do not fit, the line gives their number instead.
//   * THE THETA PLOT.  The factor of the halved curve read 0.000 for 0.000157.  After an LR of 0 the plot says what to
//     try, and with no other locus to draw it says so and draws no curve.
//   * NO LR AT ALL.  The ladder no longer marks "about equal", and the waterfall no longer draws a total of 0.00.
//   * "Single source: LR = 1/RMP" stands only beside an LR above 0; a frequency below 0.00005 stays in its box; the
//     third typed person is in the color key; "1 locus", not "1 loci".
''')
# ---- 1. the reason, for either hypothesis, and the advice
r('LOCAL dmWhy, dmNeed;\n', 'LOCAL dmWhy, dmNeed, dmTryC;\n')
r('''//  dmNeed  beta ver07: how many more unknowns Hp needs, over all the
//          included loci of kind 2
''', '''//          (beta ver08: for a locus without an LR, the same of Hd)
//  dmNeed  beta ver07: how many more unknowns Hp needs, over all the
//          included loci of kind 2
//  dmTryC  beta ver08: what to try when Hd has too few people at some
//          included locus ("try one more unknown under Hp and Hd"),
//          or "" when it has enough at every one
''')
r('''// beta ver07: the reason for P(E | Hp) = 0 at the locus held in dmLab
// and dmGen, tested the way dmProb tests it: {1, 0} an allele outside
// the mixture; {2, k} too few contributors, and k more unknowns under
// Hp would do; {0, 0} neither.
dmWhyF()
BEGIN
  LOCAL wyK, wyI, wyU;
  wyK := dmKnowns(dmHp);
''', '''// beta ver07: the reason for P(E | H) = 0 at the locus held in dmLab
// and dmGen, tested the way dmProb tests it: {1, 0} an allele outside
// the mixture; {2, k} too few contributors, and k more unknowns under
// H would do; {0, 0} neither.  beta ver08: wyH is dmHp or dmHd.
dmWhyF(wyH)
BEGIN
  LOCAL wyK, wyI, wyU;
  wyK := dmKnowns(wyH);
''')
r('  IF wyU > 2 * dmHp(4) THEN RETURN {2, CEILING(wyU / 2) - dmHp(4)}; END;\n', '  IF wyU > 2 * wyH(4) THEN RETURN {2, CEILING(wyU / 2) - wyH(4)}; END;\n')
r('''// beta ver07: the headline of a combined LR of 0''', '''// beta ver08: the advice when Hd needs tyD more unknowns and Hp tyP
// more ("" when Hd needs none).
dmTry(tyP, tyD)
BEGIN
  IF tyD == 0 THEN RETURN ""; END;
  IF tyP == 0 THEN RETURN "try " + dmMore(tyD) + " under Hd"; END;
  IF tyP == tyD THEN RETURN "try " + dmMore(tyD) + " under Hp and Hd"; END;
  RETURN "try " + dmMore(tyP) + " under Hp, " + STRING(tyD, 2, 0) + " under Hd";
END;

// beta ver07: the headline of a combined LR of 0''')
r('  LOCAL rcI, rcRec, rcR, rcW;\n', '  LOCAL rcI, rcRec, rcR, rcW, rcP, rcD;\n')
r('  dmWhy := {}; dmNeed := 0;\n  dmCvOK := 0;', '  dmWhy := {}; dmNeed := 0; dmTryC := "";\n  rcP := 0; rcD := 0;\n  dmCvOK := 0;')
r('    IF rcR(3) == 0 THEN rcW := dmWhyF(); END;\n', '''    IF rcR(3) == 0 THEN rcW := dmWhyF(dmHp); END;
    IF rcR(3) < 0 THEN rcW := dmWhyF(dmHd); END;         // beta ver08
''')
r('''      IF rcR(3) < 0 THEN dmNDrop := dmNDrop + 1; END;     // beta ver06: no LR, so it is not in the product
''', '''      IF rcR(3) < 0 THEN
        dmNDrop := dmNDrop + 1;                             // beta ver06: no LR, so it is not in the product
        rcD := MAX(rcD, rcW(2));
        rcW := dmWhyF(dmHp); rcP := MAX(rcP, rcW(2));
      END;
''')
r('''  // beta ver06: a product of no loci is no result (it read "LR = 1.000,
''', '''  dmNeed := MAX(dmNeed, rcP);
  dmTryC := dmTry(dmNeed, rcD);
  // beta ver06: a product of no loci is no result (it read "LR = 1.000,
''')
r('dmExcl := 0; dmWhy := {}; dmNeed := 0;\n', 'dmExcl := 0; dmWhy := {}; dmNeed := 0; dmTryC := "";\n')
# the locus page
r('  LOCAL dpTy, dpQ, dpTs;\n', '  LOCAL dpTy, dpQ, dpTs, dpW;\n')
r('        dpJ := dmWhyF();\n', '        dpJ := dmWhyF(dmHp);\n')
r('''      TEXTOUT_P("Hd cannot produce this mixture (P = 0): no LR.  This locus", G1, 10, 47, 1, dmRED, 304);
      TEXTOUT_P("is left out of the combined LR.  Check the genotypes.", G1, 10, 58, 1, dmRED, 304);
''', '''      IF dmWhy(dpI) == 2 THEN
        // beta ver08: the genotypes can be right; there are too few people
        dpJ := dmWhyF(dmHp); dpW := dmWhyF(dmHd);
        TEXTOUT_P("No LR: under Hd these are too few people to bring every", G1, 10, 47, 1, dmRED, 304);
        TEXTOUT_P("allele of M: " + dmTry(dpJ(2), dpW(2)) + ".", G1, 10, 58, 1, dmRED, 304);
        TEXTOUT_P("Until then this locus is left out of the combined LR.", G1, 10, 71, 1, dmRED, 304);
      ELSE
        TEXTOUT_P("Hd cannot produce this mixture (P = 0): no LR.  This locus", G1, 10, 47, 1, dmRED, 304);
        TEXTOUT_P("is left out of the combined LR.  Check the genotypes.", G1, 10, 58, 1, dmRED, 304);
      END;
''')
# the formula view
r('''      TEXTOUT_P(dmCm(("for every p and " + CHAR(952) + ", so no LR, no formula.")), G1, 10, fxY + 11, 1, dmRED, 300);
''', '''      TEXTOUT_P(dmCm(("for every p and " + CHAR(952) + ", so no LR, no formula.")), G1, 10, fxY + 11, 1, dmRED, 300);
      fxOn := dmWhyF(dmHd);
      IF fxOn(1) == 2 THEN TEXTOUT_P("There are too few people under Hd: see above.", G1, 10, fxY + 22, 1, dmRED, 300); END;     // beta ver08
''')
# results, strip, combined lines
r('TEXTOUT_P("Hd impossible", G1, 160, rsY, 1,', 'TEXTOUT_P(IFTE(dmWhy(rsI) == 2, "no LR: too few people", "Hd impossible"), G1, 160, rsY, 1,')
r('TEXTOUT_P("no LR: Hd impossible", G1, 6, 195, 1, dmRED);', 'TEXTOUT_P(IFTE(dmWhy(stI) == 2, "no LR: too few people under Hd", "no LR: Hd impossible"), G1, 6, 195, 1, dmRED, 168);')
r('''    IF cbVerb == 1 THEN TEXTOUT_P("Teaching aid; not for casework or legal use.", G1, 12, cbY + 11, 1, dmRED); END;
    RETURN 1;
''', '''    IF cbVerb == 1 THEN
      TEXTOUT_P("Teaching aid; not for casework or legal use.", G1, 12, cbY + 11, 1, dmRED);
      IF dmTryC <> "" THEN TEXTOUT_P("Too few people: " + dmTryC + ".", G1, 12, cbY + 22, 1, dmRED, 300); END;     // beta ver08
    END;
    RETURN 1;
''')
r('''        TEXTOUT_P("No combined LR: every locus is dropped or has no LR.", G1, 6, 195, 1, dmRED, 308);
''', '''        TEXTOUT_P(IFTE(dmTryC == "", "No combined LR: every locus is dropped or has no LR.", "No combined LR: " + dmTryC + "."), G1, 6, 195, 1, dmRED, 308);
''')
# the theta plot
r('''    MSGBOX("No combined LR to plot: every locus is dropped or has no LR.  See Results.");
    RETURN 0;
  END;
''', '''    MSGBOX("No combined LR to plot: every locus is dropped or has no LR.  " + IFTE(dmTryC == "", "See Results.", "Too few people under Hd: " + dmTryC + "."));
    RETURN 0;
  END;
  // beta ver08: an LR of 0 and no other locus with an LR: no curve
  IF dmExcl > 0 AND dmOthers() == 0 THEN
    MSGBOX(dmX0() + " at every " + CHAR(952) + ", and no other locus has an LR to plot." + IFTE(dmWhy(dmExcl) == 2, "  Too few contributors under Hp: try " + dmMore(dmNeed) + ".", ""));
    RETURN 0;
  END;
''')
r('''// Combined LR at some other theta, without disturbing the session.
''', '''// beta ver08: how many included loci have an LR above 0.
dmOthers()
BEGIN
  LOCAL otI, otN;
  otN := 0;
  FOR otI FROM 1 TO dmNL DO
    IF dmInc(otI) == 1 AND dmLR(otI) > 0 THEN otN := otN + 1; END;
  END;
  RETURN otN;
END;

// beta ver08: the factor by which theta moves an LR: 3 decimals, and
// 3 digits when it is small (0.000157 read 0.000).
dmFac(fcV)
BEGIN
  RETURN IFTE(fcV < 0.1, dmSig(fcV, 3), dmCm(dmF(fcV, 3)));
END;

// Combined LR at some other theta, without disturbing the session.
''')
r('''    TEXTOUT_P(dmX0() + IFTE(dmWhy(dmExcl) == 2, " (too few contributors)", " (LR = 0)") + "; curves = other loci", G2, 4, 195, 1, dmRED, 312);
''', '''    TEXTOUT_P(dmX0() + IFTE(dmWhy(dmExcl) == 2, ": try " + dmMore(dmNeed) + ".  Curves: the others", " (LR = 0); curves = other loci"), G2, 4, 195, 1, dmRED, 312);
''')
r('dmCm(dmF(10^(dmPtV(13) - dmPtV(1)), 3))', 'dmFac(10^(dmPtV(13) - dmPtV(1)))')
r('dmCm(dmF(10^(dmPtH(13) - dmPtH(1)), 3))', 'dmFac(10^(dmPtH(13) - dmPtH(1)))')
# the waterfall and the ladder without any LR
r('''    ELSE
      plY := plB - IP((plPC - plLo) / (plHi - plLo) * plH);
      RECT_P(G1, plX + 3, MIN(plY, plZero), plX + plBw - 3, MAX(plY, plZero), dmMAG, #FFFFFFh);
''', '''    ELSE
      IF dmComb <= 0 THEN
        TEXTOUT_P("no LR", G1, plCx - 15, plB - 14, 1, dmRED);        // beta ver08: a total of no loci is no 0.00
      ELSE
      plY := plB - IP((plPC - plLo) / (plHi - plLo) * plH);
      RECT_P(G1, plX + 3, MIN(plY, plZero), plX + plBw - 3, MAX(plY, plZero), dmMAG, #FFFFFFh);
''')
r('''      TEXTOUT_P(dmCm(plS), G1, plCx - 3 * SIZE(plS), MAX(18, MIN(plY, plZero) - 12), 1, dmMAG);
    END;
''', '''      TEXTOUT_P(dmCm(plS), G1, plCx - 3 * SIZE(plS), MAX(18, MIN(plY, plZero) - 12), 1, dmMAG);
      END;
    END;
''')
r('''    dmMark(92, 112, 22, 180, lfV);
    IF lfStep == 0 THEN
''', '''    IF lfStep == 0 OR lfN > 0 THEN dmMark(92, 112, 22, 180, lfV); END;     // beta ver08: no mark for no LR
    IF lfStep == 0 THEN
''')
r('''    IF lfStep == 0 OR lfN > 0 THEN TEXTOUT_P(dmVerbal(10^lfV), G1, 6, 195, 1, dmGRN, 308); END;
''', '''    IF lfStep == dmNL AND dmComb <= 0 THEN lfS := "No combined LR: every locus is dropped or has no LR."; END;     // beta ver08
''')
r('''    TEXTOUT_P(dmCm(lfS), G1, 6, 184, 1, dmMAG, 308);
''', '')
r('''    IF lfStep == dmNL AND dmComb <= 0 THEN lfS := "No combined LR: every locus is dropped or has no LR."; END;     // beta ver08
''', '''    IF lfStep == dmNL AND dmComb <= 0 THEN lfS := "No combined LR: every locus is dropped or has no LR."; END;     // beta ver08
    TEXTOUT_P(dmCm(lfS), G1, 6, 184, 1, dmMAG, 308);
    IF lfStep == 0 OR lfN > 0 THEN
      TEXTOUT_P(dmVerbal(10^lfV), G1, 6, 195, 1, dmGRN, 308);
    ELSE
      IF dmTryC <> "" THEN TEXTOUT_P("Too few people: " + dmTryC + ".", G1, 6, 195, 1, dmRED, 308); END;
    END;
''')
# the fallacy page
r('''    TEXTOUT_P("prior odds stay as they are.", G1, 84, 62, 1, dmRED, 230);
''', '''    TEXTOUT_P("prior odds stay as they are.", G1, 84, 62, 1, dmRED, 230);
    IF dmTryC <> "" THEN                                     // beta ver08
      TEXTOUT_P("Too few people under Hd:", G1, 84, 76, 1, dmRED, 230);
      TEXTOUT_P(dmTryC + ".", G1, 84, 87, 1, dmRED, 230);
    END;
''')
r('  IF dmNL > 0 THEN RETURN "DNAMixLR: no combined LR" + mnS; END;\n', '  IF dmNL > 0 THEN RETURN "DNAMixLR: no combined LR" + IFTE(dmTryC == "", "", ": " + dmTryC) + mnS; END;     // beta ver08: and what to try\n')
# ---- 2. eight alleles in two forms of four
S.cut('    IF liM == 8 THEN liOK := INPUT(', '  END;\n  IF liOK == 0 THEN RETURN {}; END;\n  RETURN SUB(', '''    // beta ver08: a form shows seven fields to a page, and the 7th Enter
    // goes back to the first: eight are asked in two forms of four
    IF liM == 8 THEN
      liOK := INPUT({{a1,[0]}, {a2,[0]}, {a3,[0]}, {a4,[0]}}, liTtl, {liLbl + " 1:", liLbl + " 2:", liLbl + " 3:", liLbl + " 4:"}, {liHlp, liHlp, liHlp, liHlp});
      IF liOK <> 0 THEN
        liOK := INPUT({{a5,[0]}, {a6,[0]}, {a7,[0]}, {a8,[0]}}, liTtl, {liLbl + " 5:", liLbl + " 6:", liLbl + " 7:", liLbl + " 8:"}, {liHlp, liHlp, liHlp, liHlp});
      END;
    END;
''')
# ---- 3. the cut probability
r('''        IF dpR(1) == 0 THEN dpTs := "nothing new (any of M)"; END;
''', '''        IF dpR(1) == 0 THEN dpTs := "nothing new (any of M)"; END;
        // beta ver08: the names pushed the end of P (its E-4) off the page
        IF dpR(1) > 0 AND SIZE(dpTs) + SIZE(dmPrb(dpP)) > 24 THEN dpTs := STRING(dpR(1), 2, 0) + " alleles"; END;
''')
# ---- 4. small points
r('IF dmFq(apJ) < 0.00005 THEN apPs := "<.0001"; END;', 'IF dmFq(apJ) < 0.00005 THEN apPs := IFTE(apBw >= 42, "<.0001", "tiny"); END;     // beta ver08: it left a narrow box')
r('dmHd(2) == 0 AND dmHd(4) == 1 THEN\n    // preset 3', 'dmHd(2) == 0 AND dmHd(4) == 1 AND dpLR > 0 THEN\n    // preset 3')
r('''    RECT_P(G1, 196, dmPcY - 10, 203, dmPcY - 3, dmGRN, dmGRN);
    TEXTOUT_P("V", G1, 206, dmPcY - 11, 1, dmGRN);
    RECT_P(G1, 220, dmPcY - 10, 227, dmPcY - 3, dmMAG, dmMAG);
    TEXTOUT_P("S", G1, 230, dmPcY - 11, 1, dmMAG);
''', '''    dpX := IFTE(dmPres(3) == 1, 172, 196);
    RECT_P(G1, dpX, dmPcY - 10, dpX + 7, dmPcY - 3, dmGRN, dmGRN);
    TEXTOUT_P("V", G1, dpX + 10, dmPcY - 11, 1, dmGRN);
    RECT_P(G1, dpX + 24, dmPcY - 10, dpX + 31, dmPcY - 3, dmMAG, dmMAG);
    TEXTOUT_P("S", G1, dpX + 34, dmPcY - 11, 1, dmMAG);
    IF dmPres(3) == 1 THEN                                   // beta ver08: the third typed person
      RECT_P(G1, 220, dmPcY - 10, 227, dmPcY - 3, dmORNG, dmORNG);
      TEXTOUT_P("T", G1, 230, dmPcY - 11, 1, dmORNG);
    END;
''')
r('"The typed persons changed, so the " + dmCm(STRING(dmNL, 2, 0)) + " stored loci were cleared: their genotypes no longer match."', '"The typed persons changed, so " + IFTE(dmNL == 1, "the stored locus was cleared: its", "the " + STRING(dmNL, 2, 0) + " stored loci were cleared: their") + " genotypes no longer match."')
r('mnS := ", " + dmCm(STRING(dmNL, 2, 0)) + " loci";', 'mnS := ", " + dmCm(STRING(dmNL, 2, 0)) + IFTE(dmNL == 1, " locus", " loci");')
r('    IF lfSt <> 3 AND lfSt <> 4 THEN TEXTOUT_P(dmCm(dmF(dmCuV(lfI), 2)), G1, 284', '    IF lfSt <> 3 AND lfSt <> 4 AND dmComb > 0 THEN TEXTOUT_P(dmCm(dmF(dmCuV(lfI), 2)), G1, 284')
S.save()
