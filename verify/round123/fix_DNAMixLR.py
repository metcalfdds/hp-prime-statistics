"""fix_DNAMixLR.py: builds DNAMixLR beta ver07 from beta ver06 (round 123)"""
from pk import *
S = Prg('DNAMixLR', 6); r = S.r
S.head('''// beta ver07 (22 Dec 2026): Round 123: TOO FEW CONTRIBUTORS IS NOT AN EXCLUSION.  Roger, 22 Dec 2026, of the eleven
//   changes that the testing had brought up: "Make all 11".  An LR of 0 has two causes, and every page called both
//   "excluded".  (1) A known contributor under Hp has an allele that the mixture does not show: that is an exclusion,
//   and no other number of contributors changes it.  (2) Every allele of the known people is in the mixture, but
//   together with the unknowns of Hp they are too few to bring all its alleles: P(E | Hp) is 0 only for this number
//   of contributors, and with one more unknown the same data can give an LR above 0.  For (2) every page now says
//   "LR = 0 ... with this number of contributors" and how many more unknowns to try (dmWhyF), never "excluded", and
//   never that only a dropout model could rescue it.  When some loci are of each kind, the exclusion is the one named.
//   No probability, LR or formula changed.
''')
# ---- the reason, worked out with the LRs
r('''LOCAL dmPres, dmHp, dmHd, dmExcl, dmComb;
''', '''LOCAL dmPres, dmHp, dmHd, dmExcl, dmComb;
LOCAL dmWhy, dmNeed;
//  dmWhy   beta ver07: why a locus has LR = 0, one number per locus:
//          1 an allele outside the mixture (an exclusion), 2 too few
//          contributors under Hp, 0 neither
//  dmNeed  beta ver07: how many more unknowns Hp needs, over all the
//          included loci of kind 2
''')
r('''//  dmExcl  number of the first INCLUDED locus with LR = 0 (the
//          suspect is EXCLUDED there), or 0 when none excludes
''', '''//  dmExcl  number of the first INCLUDED locus with LR = 0 (beta
//          ver07: the first that is an exclusion, when one is; dmWhy
//          says which kind it is), or 0 when none has LR = 0
''')
r('''// Recompute every stored locus (after theta changes) and the
''', '''// beta ver07: the reason for P(E | Hp) = 0 at the locus held in dmLab
// and dmGen, tested the way dmProb tests it: {1, 0} an allele outside
// the mixture; {2, k} too few contributors, and k more unknowns under
// Hp would do; {0, 0} neither.
dmWhyF()
BEGIN
  LOCAL wyK, wyI, wyU;
  wyK := dmKnowns(dmHp);
  FOR wyI FROM 1 TO SIZE(wyK) DO
    IF wyK(wyI) == 0 THEN RETURN {1, 0}; END;
  END;
  wyU := SIZE(dmUSet(wyK));
  IF wyU > 2 * dmHp(4) THEN RETURN {2, CEILING(wyU / 2) - dmHp(4)}; END;
  RETURN {0, 0};
END;

// beta ver07: "one more unknown", "2 more unknowns".
dmMore(moN)
BEGIN
  IF moN == 1 THEN RETURN "one more unknown"; END;
  RETURN STRING(moN, 2, 0) + " more unknowns";
END;

// beta ver07: the headline of a combined LR of 0: "EXCLUDED at locus 4"
// or "LR = 0 at locus 4".
dmX0()
BEGIN
  RETURN IFTE(dmWhy(dmExcl) == 2, "LR = 0 at locus ", "EXCLUDED at locus ") + STRING(dmExcl, 2, 0);
END;

// Recompute every stored locus (after theta changes) and the
''')
r('  LOCAL rcI, rcRec, rcR;\n', '  LOCAL rcI, rcRec, rcR, rcW;\n')
r('  dmComb := 1; dmExcl := 0; dmNDrop := 0;\n', '  dmComb := 1; dmExcl := 0; dmNDrop := 0;\n  dmWhy := {}; dmNeed := 0;\n')
r('''      IF rcR(3) == 0 AND dmExcl == 0 THEN dmExcl := rcI; END;
''', '''      IF rcR(3) == 0 THEN
        // beta ver07: an exclusion is named before a locus with too few contributors
        IF dmExcl == 0 THEN
          dmExcl := rcI;
        ELSE
          IF rcW(1) == 1 AND dmWhy(dmExcl) <> 1 THEN dmExcl := rcI; END;
        END;
        dmNeed := MAX(dmNeed, rcW(2));
      END;
''')
r('''    dmLR := CONCAT(dmLR, {rcR(3)});
''', '''    dmLR := CONCAT(dmLR, {rcR(3)});
    rcW := {0, 0};
    IF rcR(3) == 0 THEN rcW := dmWhyF(); END;
    dmWhy := CONCAT(dmWhy, {rcW(1)});
''')
r('''// and reported on its own -- and an LR of 0 is an EXCLUSION: the
// suspect cannot have contributed, so the true combined LR is 0
// whatever the other loci say.''', '''// and reported on its own -- and with an LR of 0 the data cannot
// come about under Hp as it stands, so the true combined LR is 0
// whatever the other loci say.''')
r('  dmExcl := 0;\n', '  dmExcl := 0; dmWhy := {}; dmNeed := 0;\n')
# ---- the locus plot
r('''            TEXTOUT_P("excl.", G1, plCx - 15, plLy, 1, dmRED);
''', '''            IF dmWhy(plI) == 2 THEN TEXTOUT_P("LR 0", G1, plCx - 12, plLy, 1, dmRED); ELSE TEXTOUT_P("excl.", G1, plCx - 15, plLy, 1, dmRED); END;
''')
r('''            TEXTOUT_P("excl.", G1, plCx - 15, plLy, 1, dmGRAY);
''', '''            IF dmWhy(plI) == 2 THEN TEXTOUT_P("LR 0", G1, plCx - 12, plLy, 1, dmGRAY); ELSE TEXTOUT_P("excl.", G1, plCx - 15, plLy, 1, dmGRAY); END;
''')
r('          TEXTOUT_P("EXCLUDED", G1, plX + 2, plT + 2, 1, dmRED);\n', '          TEXTOUT_P(IFTE(dmWhy(plI) == 2, "LR = 0", "EXCLUDED"), G1, plX + 2, plT + 2, 1, dmRED);\n')
r('      TEXTOUT_P("EXCLUDED at locus " + dmCm(STRING(dmExcl, 2, 0)) + " (LR = 0)", G1, 6, 195, 1, dmRED);\n', '''      IF dmWhy(dmExcl) == 2 THEN
        TEXTOUT_P(dmX0() + ": too few contributors.  Try " + dmMore(dmNeed) + ".", G1, 6, 195, 1, dmRED, 308);
      ELSE
        TEXTOUT_P(dmX0() + " (LR = 0)", G1, 6, 195, 1, dmRED);
      END;
''')
r('    IF stLR == 0 THEN TEXTOUT_P("LR = 0: excluded here", G1, 6, 195, 1, dmRED); END;\n', '    IF stLR == 0 THEN TEXTOUT_P(IFTE(dmWhy(stI) == 2, "LR = 0: too few contributors", "LR = 0: excluded here"), G1, 6, 195, 1, dmRED, 166); END;\n')
r('      TEXTOUT_P("excl.", G1, plCx - 15, plB - 14, 1, dmRED);\n', '      IF dmWhy(dmExcl) == 2 THEN TEXTOUT_P("LR 0", G1, plCx - 12, plB - 14, 1, dmRED); ELSE TEXTOUT_P("excl.", G1, plCx - 15, plB - 14, 1, dmRED); END;\n')
# ---- the theta plot
r('    TEXTOUT_P("EXCLUDED at locus " + dmCm(STRING(dmExcl, 2, 0)) + " (LR = 0); curves = other loci", G2, 4, 195, 1, dmRED, 312);\n', '    TEXTOUT_P(dmX0() + IFTE(dmWhy(dmExcl) == 2, " (too few contributors)", " (LR = 0)") + "; curves = other loci", G2, 4, 195, 1, dmRED, 312);\n')
# ---- the results
r('''    TEXTOUT_P("Combined: EXCLUDED at locus " + dmCm(STRING(dmExcl, 2, 0)) + " (LR = 0)", G1, 12, cbY, 1, dmRED);
    IF cbVerb == 1 THEN
      TEXTOUT_P("exclusion - not rescued without a dropout model", G1, 12, cbY + 11, 1, dmRED);
''', '''    IF dmWhy(dmExcl) == 2 THEN
      TEXTOUT_P("Combined: " + dmX0() + " with this number of people", G1, 12, cbY, 1, dmRED, 300);
    ELSE
      TEXTOUT_P("Combined: " + dmX0() + " (LR = 0)", G1, 12, cbY, 1, dmRED);
    END;
    IF cbVerb == 1 THEN
      IF dmWhy(dmExcl) == 2 THEN
        TEXTOUT_P("Not an exclusion: try " + dmMore(dmNeed) + " under Hp.", G1, 12, cbY + 11, 1, dmRED, 300);
      ELSE
        TEXTOUT_P("exclusion - not rescued without a dropout model", G1, 12, cbY + 11, 1, dmRED);
      END;
''')
r('TEXTOUT_P("excluded (LR = 0)", G1, 160, rsY, 1,', 'TEXTOUT_P(IFTE(dmWhy(rsI) == 2, "LR 0: too few people", "excluded (LR = 0)"), G1, 160, rsY, 1,')
# ---- the locus page
r('''        TEXTOUT_P("LR = 0: under Hp the contributors cannot", G1, 10, 47, 1, dmRED);
        TEXTOUT_P("account for every allele of M.  Excluded.", G1, 10, 58, 1, dmRED);
''', '''        // beta ver07: not an exclusion; the number of unknowns is short
        dpJ := dmWhyF();
        TEXTOUT_P("LR = 0: under Hp these are too few people to bring every", G1, 10, 47, 1, dmRED, 304);
        TEXTOUT_P("allele of M.  Not an exclusion: try " + dmMore(dpJ(2)) + ".", G1, 10, 58, 1, dmRED, 304);
''')
# ---- the ladder
r('      IF lfSt == 3 THEN lfS := "excl."; END;\n', '      IF lfSt == 3 THEN lfS := IFTE(dmWhy(lfI) == 2, "LR 0", "excl."); END;\n')
r('''    TEXTOUT_P("EXCLUDED at locus " + dmCm(STRING(lfEx, 2, 0)) + ": LR = 0, the climb stops", G1, 6, 184, 1, dmRED, 308);
    TEXTOUT_P("exclusion - not rescued without a dropout model", G1, 6, 195, 1, dmRED, 308);
''', '''    IF dmWhy(lfEx) == 2 THEN
      TEXTOUT_P("LR = 0 at locus " + STRING(lfEx, 2, 0) + ": the climb stops.  Too few contributors", G1, 6, 184, 1, dmRED, 308);
      TEXTOUT_P("under Hp, not an exclusion: try " + dmMore(dmNeed) + ".", G1, 6, 195, 1, dmRED, 308);
    ELSE
      TEXTOUT_P("EXCLUDED at locus " + dmCm(STRING(lfEx, 2, 0)) + ": LR = 0, the climb stops", G1, 6, 184, 1, dmRED, 308);
      TEXTOUT_P("exclusion - not rescued without a dropout model", G1, 6, 195, 1, dmRED, 308);
    END;
''')
# ---- the fallacy page
r('''    TEXTOUT_P("EXCLUDED at locus " + dmCm(STRING(dmExcl, 2, 0)) + ": LR = 0,", G1, 84, 40, 1, dmRED, 230);
    TEXTOUT_P("so the posterior is 0", G1, 84, 51, 1, dmRED, 230);
    TEXTOUT_P("whatever the prior.", G1, 84, 62, 1, dmRED, 230);
''', '''    IF dmWhy(dmExcl) == 2 THEN
      TEXTOUT_P(dmX0() + ", but only with this", G1, 84, 40, 1, dmRED, 230);
      TEXTOUT_P("number of contributors.  Before you use", G1, 84, 51, 1, dmRED, 230);
      TEXTOUT_P("it, try " + dmMore(dmNeed) + " under Hp.", G1, 84, 62, 1, dmRED, 230);
    ELSE
      TEXTOUT_P(dmX0() + ": LR = 0,", G1, 84, 40, 1, dmRED, 230);
      TEXTOUT_P("so the posterior is 0", G1, 84, 51, 1, dmRED, 230);
      TEXTOUT_P("whatever the prior.", G1, 84, 62, 1, dmRED, 230);
    END;
''')
# ---- help, the menu's title and the line for Home
r('"EXCLUDED means LR = 0, for any reason: see the locus page."', '"EXCLUDED: an allele not in M.  LR = 0 alone: too few people."')
r('mnT := "EXCLUDED at locus " + STRING(dmExcl, 2, 0);', 'mnT := dmX0();')
r('''    RETURN "DNAMixLR: EXCLUDED at locus " + dmCm(STRING(dmExcl, 2, 0)) + " (LR = 0)" + mnS;
''', '''    // beta ver07: and what to try when the contributors are too few
    IF dmWhy(dmExcl) == 2 THEN RETURN "DNAMixLR: " + dmX0() + " with this number of contributors: try " + dmMore(dmNeed) + mnS; END;
    RETURN "DNAMixLR: " + dmX0() + " (LR = 0)" + mnS;
''')
S.save()
META = dict(changed=[('Too few contributors is no longer called an exclusion.', 'An LR of 0 has two causes. When a known person has an allele that the mixture does not show, the page still says "Excluded". When every allele fits and there are only too few people under Hp to bring all the alleles, each page now says "LR = 0 with this number of people" and how many more unknowns to try. The results, both plots, the ladder, the locus page, the page on the prosecutor\'s fallacy, the menu\'s title and the line in Home all follow the same rule.')],
  fixed=[('When only the number of contributors did not fit, the program said "Excluded" and "not rescued without a dropout model", though one more unknown contributor gives an LR of 2.879 for the same data', 'Every LR of 0 was treated as an exclusion')],
  same='No probability, LR or formula changed. `DM_LR` is still 0 in both cases.',
  book=['A sentence that says that an LR of 0 always means "excluded" needs the second case: too few contributors, so try one more unknown.'],
  choice={'The word "Excluded" for every LR of 0, also when only the number of contributors does not fit': ('"Excluded" stands only for an allele outside the mixture; an LR of 0 from too few contributors says to try more unknowns', 'Every page, and help page 2: EXCLUDED: an allele not in M. LR = 0 alone: too few people.')},
  limits='The formula view made by the calculator\'s algebra system was not run.',
  steps=['Hypotheses: victim + suspect against victim + 1 unknown. Enter a locus with 4 alleles 12, 13, 14, 15 (0.1, 0.2, 0.15, 0.05), victim 12/13, suspect 14/14: the locus page says "too few people ... Not an exclusion: try one more unknown."', 'Results, Locus (the plot, and its waterfall), Theta, Ladder and Prosecutor\'s fallacy: each says LR = 0 and what to try, and no line is cut.', 'The same locus with an allele of the suspect that is not in the mixture (0): "Excluded" on every page.', 'Help page 2: the last line is whole.'])
