"""fix_GlassLab.py: builds GlassLab beta ver06 from beta ver05 (round 125)"""
from pk import *
S = Prg('GlassLab', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 125: THE VALLEYS OF NARROW BUMPS.  Beta ver05 found every spike of the sum of bumps, but
//   it joined their tops with a line.  At lambda = 0.01 the curve falls almost to 0 between two windows and rises again,
//   dozens of times.  With narrow bumps each pixel column now shows how low and how high the curve goes inside it.  The
//   heights are worked out at the edges of the column, at every window's value and where two neighboring bumps are equally high.  No LR
//   or other number changed.
//   Every number: concentrations below 0.01, and from 1E10 up, ran into the next column.  They have a power of ten and
//   as many digits, up to five, as the column has room for.
''')
r('LOCAL glCY, glHB, glLamI, glLams;\n', 'LOCAL glCY, glHB, glLamI, glLams;\nLOCAL glCL, glBA;                 // beta ver06: the low end of the curve in each pixel column; the first value within reach\n')
r('''// ---- glBuildR: everything on the RI chart that does not move with
''', '''// beta ver06: the sum of the bumps of SD bmH at the value bmX.  A
// bump is added up to 4 of its SDs away: beyond, it is less than a
// thousandth of its height, and this sum is only drawn.  glBA is the first value within reach: set
// it to 1, then ask for values of bmX in increasing order.
glBmp(bmX, bmH)
BEGIN
  LOCAL bmS, bmJ, bmU, bmG;
  bmG := 1;
  WHILE bmG == 1 DO
    bmG := 0;
    IF glBA <= SIZE(glZ) THEN
      IF glZ(glBA) < bmX - 4 * bmH THEN glBA := glBA + 1; bmG := 1; END;
    END;
  END;
  bmS := 0; bmJ := glBA; bmG := 1;
  WHILE bmG == 1 DO
    bmG := 0;
    IF bmJ <= SIZE(glZ) THEN
      IF glZ(bmJ) <= bmX + 4 * bmH THEN
        bmU := (bmX - glZ(bmJ)) / bmH;
        bmS := bmS + glZc(bmJ) * EXP(-bmU * bmU / 2);
        bmJ := bmJ + 1; bmG := 1;
      END;
    END;
  END;
  RETURN bmS;
END;

// ---- glBuildR: everything on the RI chart that does not move with
''')
S.cut('''  glCY := MAKELIST(0, brI, 1, brC, 1);
  brA := 1;
''', '''  glYM := 1.08 * MAX(brM, MAX(glCY));
''', '''  brW := glBxR - glBxL;                // the chart is brW + 1 pixel columns wide
  brA := 0;                            // 1 = narrow bumps, drawn column by column
  IF (glX1 - glX0) / (brC - 1) > 0.4 * brH THEN brA := 1; END;
  IF brA == 0 THEN
    glCY := MAKELIST(0, brI, 1, brC, 1);
    glBA := 1;
    FOR brI FROM 1 TO brC DO
      glCY(brI) := brQ * glBmp(glX0 + (brI - 1) * (glX1 - glX0) / (brC - 1), brH);
    END;
  ELSE
    // beta ver06: how low and how high the curve goes in each column.
    // First at the edges, which two columns share, so that they touch
    brC := brW + 1;
    glCY := MAKELIST(0, brI, 1, brC, 1); glCL := glCY;
    glBA := 1;
    brT := brQ * glBmp(glX0, brH);
    FOR brI FROM 1 TO brC DO
      brS := brQ * glBmp(glX0 + MIN(brW, brI - 0.5) / brW * (glX1 - glX0), brH);
      glCY(brI) := MAX(brT, brS); glCL(brI) := MIN(brT, brS);
      brT := brS;
    END;
    // then at every value (the spikes) and between it and the next one
    // (the valleys), when a bump is not much wider than a column
    IF (glX1 - glX0) / brW > 0.4 * brH THEN
      glBA := 1;
      FOR brI FROM 1 TO SIZE(glZ) DO
        // a valley needs two values more than 2 SDs apart
        brU := 0;
        IF brI < SIZE(glZ) THEN brU := glZ(brI + 1) - glZ(brI); END;
        FOR brJ FROM 0 TO IFTE(brU > 2 * brH, 1, 0) DO
          brX := glZ(brI);
          // where the two bumps are equally high, near the lower one
          IF brJ == 1 THEN brX := brX + MAX(0, MIN(brU, brU / 2 + brH ^ 2 / brU * LN(glZc(brI) / glZc(brI + 1)))); END;
          IF brX >= glX0 AND brX <= glX1 THEN
            brS := brQ * glBmp(brX, brH);
            brK := ROUND((brX - glX0) / (glX1 - glX0) * brW, 0) + 1;
            glCY(brK) := MAX(glCY(brK), brS); glCL(brK) := MIN(glCL(brK), brS);
          END;
        END;
      END;
    END;
  END;
''')
S.cut('''  FOR brI FROM 2 TO brC DO
    brX := glBxL + IP((brI - 2)''', '''  TEXTOUT_P(IFTE(glBg == 1, "fragments", "windows")''', '''  IF brA == 1 THEN                     // beta ver06: from the lowest to the highest point of each column
    FOR brI FROM 1 TO brC DO
      LINE_P(G2, glBxL + brI - 1, glYP(glCL(brI)), glBxL + brI - 1, glYP(glCY(brI)) - 1, glBLUE);
    END;
  ELSE
    FOR brI FROM 2 TO brC DO
      brX := glBxL + IP((brI - 2) * (glBxR - glBxL) / (brC - 1) + 0.5);
      brW := glBxL + IP((brI - 1) * (glBxR - glBxL) / (brC - 1) + 0.5);
      LINE_P(G2, brX, glYP(glCY(brI - 1)), brW, glYP(glCY(brI)), glBLUE);
      LINE_P(G2, brX, glYP(glCY(brI - 1)) - 1, brW, glYP(glCY(brI)) - 1, glBLUE);
    END;
  END;
''')
r('"GlassLab beta ver05, December 2026', '"GlassLab beta ver06, December 2026'); r('"beta ver05", G1, 244', '"beta ver06", G1, 244')
r('  LOCAL brT, brW, brG, brC, brL, brD;\n', '  LOCAL brT, brW, brC, brL, brD;\n')
r("""// with a power of ten from 1,000,000 on (the columns ran together).
glSg5(s5V)
BEGIN
  IF ABS(s5V) >= 999999.5 THEN RETURN IFTE(s5V < 0, glMn, "") + glEV(ABS(s5V), 5); END;
  RETURN glSig(s5V, 5);
END;
""", """// with a power of ten from 1,000,000 on (the columns ran together).
// beta ver06: below 0.01 too, and never more than 8 characters, the
// room of a column: a digit less where the power needs two or three.
glSg5(s5V)
BEGIN
  LOCAL s5D, s5S;
  s5S := glSig(s5V, 5);
  IF s5V <> 0 AND (ABS(s5V) >= 999999.5 OR DIM(s5S) > 8) THEN
    s5D := 6;
    REPEAT
      s5D := s5D - 1;
      s5S := IFTE(s5V < 0, glMn, "") + glEV(ABS(s5V), s5D);
    UNTIL DIM(s5S) <= 8 OR s5D <= 2;
  END;
  RETURN s5S;
END;
""")
S.save()
