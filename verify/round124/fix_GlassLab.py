"""fix_GlassLab.py: builds GlassLab beta ver05 from beta ver04 (round 124)"""
from pk import *
S = Prg('GlassLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 124: WHAT THE VIRTUAL CALCULATOR SHOWED in beta ver04.  Every number was right and is
//   unchanged; one curve and some words were not.
//   * THE SUM OF BUMPS WITH NARROW BUMPS.  It is drawn through 95 points at most.  From about lambda = 0.02 down the
//     bumps are narrower than the space between two points, so whole spikes were missed and the highest spike drawn
//     was the wrong one.  Now the height above every window's own value is worked out too, and the nearest point
//     takes it when it is higher.
//   * WIDTH, THEN OK WITHOUT A CHANGE moved both lines on an axis that was not drawn again.  The picture is now drawn
//     again whenever the axis is.
//   * "No window lies within 4 bump widths of them" names the one value when only one is far.  "LR < 1E-999" has one
//     sign, not two.  Numbers from 1,000,000 up have a power of ten on the pages of every number, where the columns ran
//     into each other.  The first line of help page 10 is whole.
''')
r('LOCAL glOK1, glOK2, glG2, glTX, glTY, glMn;\n', 'LOCAL glOK1, glOK2, glG2, glTX, glTY, glMn;\nLOCAL glFarS;                     // beta ver05: what is far from every window: "them", x_bar or y_bar\n')
r('''  IF crX > 4 * (crH + crV / glM) ^ 0.5 OR crY > 4 * (crH + crV / glN) ^ 0.5 THEN glFar := 1; END;
''', '''  glFarS := "";
  IF crX > 4 * (crH + crV / glM) ^ 0.5 THEN glFar := 1; glFarS := CHAR(57344); END;
  IF crY > 4 * (crH + crV / glN) ^ 0.5 THEN glFar := 1; glFarS := IFTE(glFarS == "", CHAR(563), "them"); END;
''')
r('RETURN "No window lies within 4 bump widths of them: do not use this LR.";', 'RETURN "No window lies within 4 bump widths of " + glFarS + ": do not use this LR.";')
r('''  glYM := 1.08 * MAX(brM, MAX(glCY));
''', '''  // beta ver05: bumps narrower than the space between two points fell
  // between them: the height above each value itself goes to the point
  // nearest to it, when it is higher than what stands there
  IF (glX1 - glX0) / (brC - 1) > 0.4 * brH THEN
    brA := 1;
    FOR brI FROM 1 TO SIZE(glZ) DO
      brX := glZ(brI);
      IF brX >= glX0 AND brX <= glX1 THEN
        WHILE glZ(brA) < brX - 6 * brH DO brA := brA + 1; END;
        brS := 0; brJ := brA; brG := 1;
        WHILE brG == 1 DO
          brU := (brX - glZ(brJ)) / brH;
          brS := brS + glZc(brJ) * EXP(-brU * brU / 2);
          brJ := brJ + 1;
          IF brJ > SIZE(glZ) THEN
            brG := 0;
          ELSE
            IF glZ(brJ) > brX + 6 * brH THEN brG := 0; END;
          END;
        END;
        brK := ROUND((brX - glX0) / (glX1 - glX0) * (brC - 1), 0) + 1;
        glCY(brK) := MAX(glCY(brK), brQ * brS);
      END;
    END;
  END;
  glYM := 1.08 * MAX(brM, MAX(glCY));
''')
r('''  glSetL(flV);
  glWinR();
''', '''  glSetL(flV);
  glWinR();
  glOK2 := 0;                          // beta ver05: the axis can have moved, also when lambda did not
''')
# the signs, the wide numbers, the help line
r('''// A share as a percent with one decimal, "85.6%", for the page of
''', '''// beta ver05: "= 24.6", or "< 1E-999" with no "=" before it.
glEq(eqS)
BEGIN
  RETURN IFTE(LEFT(eqS, 1) == "<" OR LEFT(eqS, 1) == ">", "", "= ") + eqS;
END;

// beta ver05: five digits for the columns of the pages of every number,
// with a power of ten from 1,000,000 on (the columns ran together).
glSg5(s5V)
BEGIN
  IF ABS(s5V) >= 999999.5 THEN RETURN IFTE(s5V < 0, glMn, "") + glEV(ABS(s5V), 5); END;
  RETURN glSig(s5V, 5);
END;

// A share as a percent with one decimal, "85.6%", for the page of
''')
r('"LR = " + glLRs(glL10), G1, 206, 92', '"LR " + glEq(glLRs(glL10)), G1, 206, 92')
r('CHAR(563) + ") = " + glLRs(glL10), 172', 'CHAR(563) + ") " + glEq(glLRs(glL10)), 172')
r('"f = " + glEL(glLd, 4)', '"f " + glEq(glEL(glLd, 4))')
r('"With one normal curve for the windows: LR = " + glLRs(glN10)', '"With one normal curve for the windows: LR " + glEq(glLRs(glN10))')
r('"; LR = " + glLRs(glL10) + IFTE(glFar', '"; LR " + glEq(glLRs(glL10)) + IFTE(glFar')
for a in ('glMean(seJ)', 'glSD(seJ)', '0.03 * ABS(glMean(seJ))', 'glUse(seJ)', 'glMean(seJ) - glKk * glUse(seJ)', 'glMean(seJ) + glKk * glUse(seJ)', 'glRM(seJ)'): r('glRt(glSig(%s, 5),' % a, 'glRt(glSg5(%s),' % a)
r('''  glLn("Known: the glass of the broken window. Recovered, or found: the", 30, glBLK);
  glLn("glass on the suspect. SD, standard deviation: the usual distance", 43, glBLK);
  glLn("of a measurement from the mean.", 56, glBLK);
''', '''  glLn("Known: the glass of the broken window. Recovered or found:", 30, glBLK);
  glLn("the glass on the suspect. SD, standard deviation: the usual", 43, glBLK);
  glLn("distance of a measurement from the mean.", 56, glBLK);
''')
r('"GlassLab beta ver04, December 2026', '"GlassLab beta ver05, December 2026'); r('"beta ver04", G1, 244', '"beta ver05", G1, 244')
S.save()
