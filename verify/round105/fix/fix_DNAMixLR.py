"""fix_DNAMixLR.py: DNAMixLR beta ver04 -> beta ver05 (round 105, 22 Dec 2026), by exact, counted replacements."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r105 import B
b = B('programs/DNAMixLR_beta_ver04.txt', 'programs/DNAMixLR_beta_ver05.txt')
b.r('// DNAMIXLR - beta ver04\n', '// DNAMIXLR - beta ver05\n')
b.r('// beta ver04 (21 Dec 2026): Round 100:', '''// beta ver05 (22 Dec 2026): Round 105: FIVE FAULTS FOUND BY READING.  No formula changed, and every LR that beta
//   ver04 gave for a list of different alleles is the same.
//   * AN ALLELE NAMED TWICE.  The form asks for different alleles, but 10, 10, 10, 10 (OK pressed through the
//     form, whose fields all start at 10) was taken as four alleles and gave an LR of 45.080.  A name that is in
//     the list twice is now refused with a sentence, and nothing is stored.
//   * THE THETA PLOT SAYS THAT IT IS WORKING.  The first plot took some 8 seconds for the worked example on a G1,
//     by estimate, and 24 for twelve loci, with the old page standing still.  "Working out the curves ..." is on
//     the screen meanwhile, and "Working out the band edge ..." after Enter has kept a new theta.
//   * THE MAIN MENU FITS ITS BOX (about 31 characters show).  Its first item, "Hypotheses:  V + S, no unknown  vs
//     V + 1 unknown", was cut before Hd: it is "Hypotheses (Hp vs Hd)", and the Results page and every locus page
//     name both.  Its title was cut after an exclusion or a dropped locus: it now reads "EXCLUDED at locus 4 (4
//     loci)" and "LR 208.6 (2 of 3 loci)".
//   * HELP PAGE 2 writes NRC II's formula with the theta sign, as every other line does (it had "th").
//   * THE FALLACY PAGE FOR AN LR BELOW 1 printed a probability above 1, "P(Hd|E) = 1/LR = 1.165".  Below 1 it now
//     prints the same mistake the other way round, "P(Hp|E) = LR = 0.858", beside the true P(Hp|E).
// beta ver04 (21 Dec 2026): Round 100:''')
# --- 1. an allele named twice
b.r('''  FOR elI FROM 1 TO elM DO
    IF elL(elI) < 1 OR elL(elI) >= 100 THEN
      MSGBOX("An allele's name is its repeat number, from 1 to 99 (14.3 for a microvariant).");
      RETURN;
    END;
  END;
''', '''  FOR elI FROM 1 TO elM DO
    IF elL(elI) < 1 OR elL(elI) >= 100 THEN
      MSGBOX("An allele's name is its repeat number, from 1 to 99 (14.3 for a microvariant).");
      RETURN;
    END;
    // beta ver05: the model takes each name as a DIFFERENT allele
    FOR elJ FROM 1 TO elI - 1 DO
      IF elL(elJ) == elL(elI) THEN
        MSGBOX("Allele " + dmAllStr({elL(elI)}) + " is in the list twice.  List each allele once.  Nothing was stored.");
        RETURN;
      END;
    END;
  END;
''')
b.r('  LOCAL elM, elI, elSum, elL;', '  LOCAL elM, elI, elSum, elL, elJ;')
# --- 2. the theta plot says that it is working
b.r('''  IF dmCvOK == 0 THEN dmCurves(); END;        // 42 passes, once, cached
  ptPv''', '''  IF dmCvOK == 0 THEN
    // beta ver05: say so first (seconds on a G1); the page comes when it is done
    RECT_P(G0, 0, 0, 319, 239, #FFFFFFh, #FFFFFFh);
    TEXTOUT_P("Working out the curves ...", G0, 24, 100, 2, dmBLUE);
    dmCurves();                               // 42 passes, once, cached
  END;
  ptPv''')
b.r('''        dmCvOK := ptCv;
        dmThStatic(); ''', '''        dmCvOK := ptCv;
        // beta ver05: dmEdge looks for the band edge again; say so in the readout's row
        RECT_P(G0, 0, 19, 236, 30, #FFFFFFh, #FFFFFFh);
        TEXTOUT_P("Working out the band edge ...", G0, 4, 20, 1, dmGRN);
        dmThStatic(); ''')
# --- 3. the main menu's title and first item
b.r('''    mnT := "DNAMixLR  loci " + dmCm(STRING(dmNL, 2, 0));
    IF dmExcl > 0 THEN
      mnT := mnT + "  EXCLUDED at locus " + dmCm(STRING(dmExcl, 2, 0));
    ELSE
      IF dmComb > 0 THEN mnT := mnT + "  LR " + dmCm(dmBig(dmComb)); END;
    END;
    IF dmNDrop > 0 THEN mnT := mnT + "  (" + dmCm(STRING(dmNDrop, 2, 0)) + " dropped)"; END;
''', '''    // beta ver05: 31 characters at most in every case (the box cuts the
    // rest): after an exclusion or a drop the program's name gives way
    mnT := "DNAMixLR  loci " + dmCm(STRING(dmNL, 2, 0));
    IF dmComb > 0 AND dmExcl == 0 THEN mnT := mnT + "  LR " + dmCm(dmBig(dmComb)); END;
    IF dmExcl > 0 OR dmNDrop > 0 THEN
      IF dmExcl > 0 THEN mnT := "EXCLUDED at locus " + STRING(dmExcl, 2, 0); ELSE mnT := "LR " + dmCm(dmBig(dmComb)); END;
      mnT := mnT + " (";
      IF dmNDrop > 0 THEN mnT := mnT + STRING(dmNL - dmNDrop, 2, 0) + " of "; END;
      mnT := mnT + STRING(dmNL, 2, 0);
      IF dmExcl == 0 OR dmNDrop == 0 THEN mnT := mnT + IFTE(dmNL == 1, " locus", " loci"); END;
      mnT := mnT + ")";
    END;
''')
b.r('''      "Hypotheses:  " + dmHypStr(dmHp) + "  vs  " + dmHypStr(dmHd),
''', '''      "Hypotheses (Hp vs Hd)",
''')
# --- 4. help page 2: the theta sign
b.r('''    TEXTOUT_P("th + (1-th) p_a)/(1 + (n-1) th)", G1''', '''    TEXTOUT_P(dmTHG + " + (1-" + dmTHG + ") p_a)/(1 + (n-1) " + dmTHG + ")", G1''')
# --- 5. the fallacy page, LR below 1
b.r('''    TEXTOUT_P("Fallacy: P(Hd|E) = 1/LR = " + dmCm(dmBig(1 / dfLR)) + "; truly " + dmCm(dmPStr(dfQ, dfP)), G1, 4, 175, 1, dmGRAY, 312);
''', '''    // beta ver05: 1/LR is above 1 when the LR is below 1, and no one reads that as a
    // probability; the same mistake is then to read the LR itself as P(Hp | E)
    IF dfLR < 1 THEN
      TEXTOUT_P("Fallacy: P(Hp|E) = LR = " + dmCm(dmBig(dfLR)) + "; truly " + dmCm(dmPStr(dfP, dfQ)), G1, 4, 175, 1, dmGRAY, 312);
    ELSE
      TEXTOUT_P("Fallacy: P(Hd|E) = 1/LR = " + dmCm(dmBig(1 / dfLR)) + "; truly " + dmCm(dmPStr(dfQ, dfP)), G1, 4, 175, 1, dmGRAY, 312);
    END;
''')
b.write()
