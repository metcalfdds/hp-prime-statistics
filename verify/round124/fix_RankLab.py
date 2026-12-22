"""fix_RankLab.py: builds RankLab beta ver06 from beta ver05 (round 124)"""
from pk import *
S = Prg('RankLab', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 124: FOUR POINTS OF DRAWING from the Virtual Calculator, where beta ver05 gave every
//   listed result.  No statistic, p-value or key changed.
//   - Friedman, 10 to 12 treatments: the mean ranks under the grid ran together.  Rank sums and mean ranks now stand
//     on two lines each, the second one for every other treatment, under seven rows of blocks.
//   - The names over the grid are cut by their width, not by their count of letters: "Written rulings" is whole.
//   - The red label of the observed statistic has a white ground, so it can be read where it lies on the bars.
//   - The chi-square curve with 2 df starts at its true height; its top was cut flat.
''')
r('''// rk_Zeros: a list of n zeros (MAKELIST with a LOCAL counter,
''', '''// rk_PxW: the width of a text in font 1, in pixels, from the widths
// measured on the Virtual Calculator (as in GlassLab); a character in
// none of the lists counts as 6.  (beta ver06)
rk_PxW(pwS)
BEGIN
  LOCAL pwI, pwW, pwC;
  pwW := 0;
  FOR pwI FROM 1 TO DIM(pwS) DO
    pwC := MID(pwS, pwI, 1);
    IF INSTRING(" !'(),.:;I[]fijlt", pwC) > 0 THEN
      pwW := pwW + 3;
    ELSE
      IF INSTRING("/?rz{}", pwC) > 0 THEN
        pwW := pwW + 4;
      ELSE
        IF INSTRING("*EFJLSTXYZ^acegksvxy", pwC) > 0 THEN
          pwW := pwW + 5;
        ELSE
          pwW := pwW + IFTE(INSTRING("&DGHNOQUw", pwC) > 0, 7, IFTE(INSTRING("@MWm", pwC) > 0, 9, 6));
        END;
      END;
    END;
  END;
  RETURN pwW;
END;

// rk_Fit: the longest beginning of a name that is ftW pixels wide at
// most.  (beta ver06)
rk_Fit(ftS, ftW)
BEGIN
  LOCAL ftT;
  ftT := ftS;
  WHILE DIM(ftT) > 1 AND rk_PxW(ftT) > ftW DO ftT := LEFT(ftT, DIM(ftT) - 1); END;
  RETURN ftT;
END;

// rk_GrR: how many blocks the Friedman grid shows: nine, or seven when
// ten or more treatments need two more lines under it.  (beta ver06)
rk_GrR()
BEGIN
  RETURN MIN(rkFB, IFTE(rkFK > 9, 7, 9));
END;

// rk_Zeros: a list of n zeros (MAKELIST with a LOCAL counter,
''')
r('  grRows := MIN(grB, 9);\n', '  grRows := rk_GrR();\n')
r('tpR < MIN(rkFB, 9) THEN', 'tpR < rk_GrR() THEN')
r('TEXTOUT_P(rk_Trunc(rkFTn(grJ), MAX(1, IP((grCw - 2) / 6.5))), G1,', 'TEXTOUT_P(rk_Fit(rkFTn(grJ), grCw - 3), G1,')
r('''  TEXTOUT_P("mean", G1, 2, grY + 12, 1, rkGRN, 40);
''', '''  TEXTOUT_P("mean", G1, 2, grY + IFTE(grK > 9, 24, 12), 1, rkGRN, 40);
''')
r('''    TEXTOUT_P(rk_Cm(rk_Num(rkFRS(grJ))), G1, grX + 2, grY, 1, rkMAG, grCw - 2);
    TEXTOUT_P(rk_Cm(rk_Fx(rkFRS(grJ) / grB, 2)), G1, grX + 2, grY + 12, 1, rkGRN, grCw - 2);
''', '''    IF grK > 9 THEN                        // beta ver06: every other one a line lower
      grF := grY + 12 * ((grJ + 1) MOD 2);
      TEXTOUT_P(rk_Cm(rk_Num(rkFRS(grJ))), G1, grX + 2, grF, 1, rkMAG, 2 * grCw - 4);
      TEXTOUT_P(rk_Cm(rk_Fx(rkFRS(grJ) / grB, 2)), G1, grX + 2, grF + 24, 1, rkGRN, 2 * grCw - 4);
    ELSE
      TEXTOUT_P(rk_Cm(rk_Num(rkFRS(grJ))), G1, grX + 2, grY, 1, rkMAG, grCw - 2);
      TEXTOUT_P(rk_Cm(rk_Fx(rkFRS(grJ) / grB, 2)), G1, grX + 2, grY + 12, 1, rkGRN, grCw - 2);
    END;
''')
r('  LOCAL mrS, mrJ, mrT, mrL;\n  mrS := "Mean ranks: "; mrL := 0;\n', '  LOCAL mrS, mrJ, mrT, mrL, mrN;\n  mrS := "Mean ranks: "; mrL := 0;\n  mrN := IFTE(SIZE(mrM) <= 3, 15, 9);          // beta ver06: room for whole names\n')
r('rk_Trunc(mrNm(mrJ), 9) + " "', 'rk_Trunc(mrNm(mrJ), mrN) + " "')
r('    IF cfK <> 2 OR cfI >= IP(cfW / 25) THEN', '    IF cfK <> 2 OR rkDf >= 2 OR cfI >= IP(cfW / 25) THEN')
r('''    TEXTOUT_P(nlS, G1, nlPx - 3 - 6 * DIM(nlS), rkPT + 2, 1, rkRED, 6 * DIM(nlS) + 12);
  ELSE
    TEXTOUT_P(nlS, G1, MAX(rkPL + 2, MIN(rkPR - 7 * DIM(nlS) - 2, nlPx + 3)), rkPT + 2, 1, rkRED, 120);
  END;
''', '''    nlX1 := nlPx - 3 - 6 * DIM(nlS);
  ELSE
    nlX1 := MAX(rkPL + 2, MIN(rkPR - 7 * DIM(nlS) - 2, nlPx + 3));
  END;
  // beta ver06: a white ground, so that it can be read on the bars
  RECT_P(G1, nlX1 - 1, rkPT + 1, nlX1 + rk_PxW(nlS), rkPT + 12, #FFFFFFh, #FFFFFFh);
  LINE_P(G1, nlPx, rkPT, nlPx, rkPB, rkRED);
  TEXTOUT_P(nlS, G1, nlX1, rkPT + 2, 1, rkRED, 120);
''')
r('"RankLab - rank tests, beta ver05"', '"RankLab - rank tests, beta ver06"')
S.save()
