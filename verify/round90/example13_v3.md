## 13. A complete example that passes the checks

A 2 × 2 table analyzer: the first line and the four Home settings, one `INPUT` form with number-only fields and two refusals that each name the rule broken, the chi-square with and without Yates's correction, the odds ratio with its 95% interval, a result screen with commas in its big numbers that waits for a key or a tap, a short line returned to the Program Catalog, and a clean exit. Each helper is defined above the routine that calls it. It passes the gate (`tools/ppl_gate_v1e.py`) and `tools/case_scan_v3.py --strict`, runs in the PC harness (`tools/ppl_run_v3e.py`) with the default table, a Cancel, a count over 100,000, a count of 2.5, a row of zeros, a cell of 0, the largest counts and large unequal counts, and passes 1,000 runs of the monkey test (`verify/round90/check_steps.py`, 16 December 2026). It has not yet been Checked on HP's Virtual Calculator or run on a calculator.

```
#pragma mode( separator(.,;) integer(h32) )
// ============================================================
// TBL2X2 - version 3
// Chi-square and odds ratio for a 2 x 2 table (a b / c d)
// ============================================================
// Author: Roger Metcalf, 2026. Written with AI assistance (Anthropic
//   Claude). Free for educational and personal use; no warranty.
// Checked by ppl_gate_v1e and case_scan_v3, run in the PC harness
//   (ppl_run_v3e) and 1,000 runs of the monkey test; not yet on a
//   calculator.

// tbCm(cmS): the text cmS with a comma before every three digits in
//   each run of 4 or more digits, but not in the digits after a point
tbCm(cmS)
BEGIN
  LOCAL cmO, cmI, cmJ, cmN, cmR, cmK;
  cmN := DIM(cmS);
  IF cmN < 4 THEN RETURN cmS; END;
  cmO := ""; cmI := 1;
  WHILE cmI <= cmN DO
    IF INSTRING("0123456789", MID(cmS, cmI, 1)) > 0 THEN
      // a run of digits from cmI to cmJ
      cmJ := cmI;
      WHILE cmJ < cmN AND INSTRING("0123456789", MID(cmS, cmJ + 1, 1)) > 0 DO cmJ := cmJ + 1; END;
      cmR := MID(cmS, cmI, cmJ - cmI + 1);
      IF DIM(cmR) >= 4 AND (cmI == 1 OR MID(cmS, MAX(1, cmI - 1), 1) <> ".") THEN
        // the first group takes 1 to 3 digits, then a comma before every three
        cmK := DIM(cmR) MOD 3;
        IF cmK == 0 THEN cmK := 3; END;
        cmO := cmO + LEFT(cmR, cmK);
        WHILE cmK < DIM(cmR) DO
          cmO := cmO + "," + MID(cmR, cmK + 1, 3);
          cmK := cmK + 3;
        END;
      ELSE
        cmO := cmO + cmR;
      END;
      cmI := cmJ + 1;
    ELSE
      cmO := cmO + MID(cmS, cmI, 1);
      cmI := cmI + 1;
    END;
  END;
  RETURN cmO;
END;

// the upper tail of chi-square with 1 df, as a lower normal tail:
// it keeps its digits where 1 - CHISQUARE_CDF would be exactly 0
tbPVal(pvX)
BEGIN
  RETURN 2 * NORMALD_CDF(0, 1, -(pvX^0.5));
END;

// p as text: four decimals, or "p < 0.0001"
tbPStr(psP)
BEGIN
  IF psP < 0.0001 THEN RETURN "p < 0.0001"; END;
  RETURN "p = " + STRING(psP, 2, 4);
END;

// a number as text, with nmD decimals and commas in its big numbers
tbNum(nmX, nmD)
BEGIN
  RETURN tbCm(STRING(nmX, 2, nmD));
END;

// tbDrain: wait, for one second at the most, until no finger touches
//   the screen (TICKS is the clock in milliseconds)
tbDrain()
BEGIN
  LOCAL drT;
  drT := TICKS;
  REPEAT UNTIL MOUSE(1) == -1 OR TICKS - drT > 1000;
END;

// tbWaitAny: drain, wait for a key or a tap, and drain again. A GETKEY
//   drain does not drain the touch screen, so the MOUSE drain is here too.
tbWaitAny()
BEGIN
  LOCAL waK, waM, waM1, waK2;
  REPEAT waK := GETKEY; UNTIL waK == -1;          // the key that closed INPUT
  tbDrain();
  REPEAT
    waK := GETKEY;
    waM := MOUSE;
    waM1 := waM(1);
  UNTIL waK > -1 OR SIZE(waM1) > 0;               // a key, or a finger on the screen
  tbDrain();
  REPEAT waK2 := GETKEY; UNTIL waK2 == -1;
  RETURN waK;
END;

tbShow(shA, shB, shC, shD, shX2, shYt)
BEGIN
  LOCAL shOR, shSE, shLo, shHi, shY, shH;
  // odds ratio with Woolf's interval; 0.5 added to every cell if one is 0
  shH := 0;
  IF MIN(shA, shB, shC, shD) == 0 THEN shH := 0.5; END;
  shOR := (shA + shH) * (shD + shH) / ((shB + shH) * (shC + shH));
  shSE := (1 / (shA + shH) + 1 / (shB + shH) + 1 / (shC + shH) + 1 / (shD + shH))^0.5;
  shLo := shOR * EXP(-1.959964 * shSE);
  shHi := shOR * EXP(1.959964 * shSE);
  DIMGROB_P(G1, 320, 240, RGB(255, 255, 255));
  TEXTOUT_P("2 x 2 table", G1, 10, 6, 3, RGB(0, 0, 160));
  shY := 34;
  TEXTOUT_P("a = " + tbNum(shA, 0) + "   b = " + tbNum(shB, 0), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 16;
  TEXTOUT_P("c = " + tbNum(shC, 0) + "   d = " + tbNum(shD, 0), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 24;
  TEXTOUT_P(CHAR(967) + CHAR(178) + " = " + tbNum(shX2, 3) + " (1 df),  " + tbPStr(tbPVal(shX2)), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 16;
  TEXTOUT_P("Yates " + CHAR(967) + CHAR(178) + " = " + tbNum(shYt, 3) + ",  " + tbPStr(tbPVal(shYt)), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 24;
  TEXTOUT_P("Odds ratio = " + tbNum(shOR, 3), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 16;
  TEXTOUT_P("95% CI from " + tbNum(shLo, 3), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 16;
  TEXTOUT_P("          to " + tbNum(shHi, 3), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 16;
  IF shH > 0 THEN
    TEXTOUT_P("(0.5 added to every cell, because a cell was 0)", G1, 10, shY, 1, RGB(90, 90, 90));
  END;
  TEXTOUT_P("Any key or a tap: quit", G1, 10, 222, 1, RGB(90, 90, 90));
  BLIT_P(G0, 0, 0, G1);
  tbWaitAny();
END;

EXPORT TBL2X2()
BEGIN
  LOCAL tbA, tbB, tbC, tbD, tbOK, tbR1;
  LOCAL tbR2, tbC1, tbC2, tbN, tbX2, tbYt;
  HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;     // the book's four Home settings
  tbA := 10; tbB := 20; tbC := 30; tbD := 15;
  tbOK := INPUT({{tbA,[0]}, {tbB,[0]}, {tbC,[0]}, {tbD,[0]}}, "2 x 2 table",
                {"a", "b", "c", "d"},
                {"Row 1, column 1: 0 to 100,000", "Row 1, column 2: 0 to 100,000",
                 "Row 2, column 1: 0 to 100,000", "Row 2, column 2: 0 to 100,000"},
                {10, 20, 30, 15});
  IF tbOK == 0 THEN RETURN "TBL2X2: no table"; END;     // Cancel
  IF MIN(tbA, tbB, tbC, tbD) < 0 OR MAX(tbA, tbB, tbC, tbD) > 100000 THEN
    MSGBOX("Each count of the 2 x 2 table must be from 0 to 100,000, so nothing was worked out.");
    RETURN "TBL2X2: nothing worked out";
  END;
  IF FP(tbA) <> 0 OR FP(tbB) <> 0 OR FP(tbC) <> 0 OR FP(tbD) <> 0 THEN
    MSGBOX("Each count of the 2 x 2 table must be a whole number, so nothing was worked out.");
    RETURN "TBL2X2: nothing worked out";
  END;
  tbR1 := tbA + tbB; tbR2 := tbC + tbD;
  tbC1 := tbA + tbC; tbC2 := tbB + tbD;
  tbN := tbR1 + tbR2;
  IF MIN(tbR1, tbR2, tbC1, tbC2) == 0 THEN
    MSGBOX("A row or column total of the 2 x 2 table is 0, so the chi-square cannot be worked out.");
    RETURN "TBL2X2: nothing worked out";
  END;
  // Pearson chi-square and Yates's correction, 1 df
  tbX2 := tbN * (tbA * tbD - tbB * tbC)^2 / (tbR1 * tbR2 * tbC1 * tbC2);
  tbYt := tbN * MAX(0, ABS(tbA * tbD - tbB * tbC) - tbN / 2)^2 / (tbR1 * tbR2 * tbC1 * tbC2);
  tbShow(tbA, tbB, tbC, tbD, tbX2, tbYt);
  RETURN "Chi-square = " + tbNum(tbX2, 3) + ", " + tbPStr(tbPVal(tbX2));
END;
```
