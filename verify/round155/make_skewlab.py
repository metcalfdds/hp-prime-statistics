#!/usr/bin/env python3
"""make_skewlab.py -- writes SkewLab_beta_ver02.txt; the five made-up sets of 120 numbers are in skew_data.json (drawn by skew_data.py)"""
import io, json, os
import labgen as L
T = 'sk'; N = 'SkewLab'; HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'skew_data.json'))); DEC = [0, 1, 1, 0, 0]; BEST = [0.0, 0.5, -1.0, 2.5, 1.0]
def num(v, d): return ('%.*f' % (d, v)) if d else '%d' % v
DATA = []
for i, (x, d) in enumerate(zip(D, DEC), 1):
    v = [num(a, d) for a in x]; rows = [', '.join(v[k:k + 20]) for k in range(0, 120, 20)]
    DATA.append('  IF daI == %d THEN @X := {%s}; END;' % (i, ',\n      '.join(rows)))
DATA = '\n'.join(DATA)
WHAT = '''A demonstration for a statistics course: make a skewed histogram symmetric.
  Many numbers in the study of crime have a long tail on one side: days until a dead person is identified, fines, response times.  The student drags a slider, and the program raises every number to a power, or takes its logarithm, and draws the histogram again.  The marks on the scale keep the old units, so the student sees how the slider stretches the small numbers and squeezes the large ones.  A red triangle marks the mean, and a green one marks the median.  When the histogram is symmetric, the two meet.  Dots draws the normal plot, and Table compares the mean and the standard deviation as they are and after the change, turned back into the old units.'''
MORE = '''Run SkewLab() from the Program Catalog.  The list SK_VALS holds the last numbers, and it stays in Home when the program ends:
|  {the set of numbers (1 to 5, or 6 for D1), how many numbers, the
|  power, the skewness at that power, the skewness of the numbers as
|  they are, the mean and the median turned back, the percent within
|  one SD of the mean}.

THE NUMBERS
  Five sets of 120 made-up numbers, each with a reason for its best power: days until a person is identified (the logarithm), areas of bloodstains (the square root, which goes with the width), minutes for the same 10 miles (1 divided by the number, which goes with the speed), exam scores with a tail at the left (the power 2.5), and heights, which are symmetric as they are.  The build script drew them, and no study has measured them.  The sixth set is the student's own list D1: 10 to 120 numbers from 0.01 to 99,999.

THE FORMULAS
  For the power p, a number x gets the place u = (x^p - a^p) / (b^p - a^p) between 0 and 1, where a is the smallest and b is the largest number.  For p = 0, u = LN(x / a) / LN(b / a), which is the limit of the first formula when p goes to 0.  A negative power turns the order around, and this formula turns it back.  Every number keeps its place in the order, whatever the power is.  This is the family of Box and Cox (1964).
  The skewness is the mean of (u - m)^3, divided by the 1.5th power of the mean of (u - m)^2, where m is the mean of u.  It is 0 for a symmetric set, above 0 for a long tail at the right, and below 0 for one at the left.  A larger power always makes it larger, so Best finds the power with the skewness nearest to 0 by cutting the slider in half again and again.
  TURNED BACK: the mean of u, or the mean plus or minus one SD, is turned into a number in the old units with the formula read backward.
  THE MEDIAN: half of the numbers are below it, whatever the power is.  With an even number of numbers, it is halfway between the two middle ones on the changed scale, and it is turned back, too: for the power p it is ((x^p + y^p) / 2)^(1 / p), and for the logarithm it is the square root of x y, where x and y are the two middle numbers.
  THE NORMAL PLOT: number i of n is drawn against the normal quantile of (i - 0.375) / (n + 0.25).

SOURCES
  Box, G. E. P., & Cox, D. R. (1964). An analysis of transformations. Journal of the Royal Statistical Society, Series B, 26(2), 211-252.
  Tukey, J. W. (1977). Exploratory data analysis. Addison-Wesley.
  Young, F. W. (1996). ViSta: The Visual Statistics System. University of North Carolina.

CREDITS: The slider for the power is an idea from ViSta, a free program by Forrest W. Young, whose plots change while the power of Box and Cox is dragged.  This program was written new, with none of its code.'''
VER = '02'
NEWS = '''beta ver02 (2 January 2027), after the automatic review of pull request 202: the median.  With an even number of numbers, the median is halfway between the two middle ones.  The program took the middle of the two as they are and then looked for its place on the changed scale.  Now it takes the middle on the changed scale and turns it back, as it does with the mean.  For the five sets of the program nothing changes that a student can see, because their two middle numbers are nearly the same.  For a student's own numbers the green triangle can stand elsewhere.  Also, the sentence about the best power speaks of the powers on the slider, because a power beyond its ends may have a skewness closer to 0.'''
HELP = [
 ('What to do', '@LBLU', [
  ('@BLK', '1.  Drag the slider slowly to the left.  The histogram changes its shape, and the marks under it move, but they keep their numbers.'),
  ('@MAG', '2.  Stop when the left half and the right half of the histogram look alike.  The red triangle (the mean) and the green triangle (the median) are at the same place then, and the skewness is near 0.'),
  ('@BLUE', '3.  Tap the Best button to see the power that makes the skewness smallest.  Were you close?'),
  ('@GRN', '4.  Tap the Data button for other numbers.  The bloodstains, the drive, and the exam each need another power, and the heights need none.'),
  ('@ORNG', 'The left and right arrow keys move the slider by 0.1, and the up and down arrow keys change the numbers.')]),
 ('What the slider does', '@WHT', [
  ('@BLK', 'The program raises every number to a power.  The power 1 leaves the numbers as they are, 0.5 is the square root, 2 is the square, and −1 is 1 divided by the number.  At 0 the program takes the logarithm.'),
  ('@BLUE', 'Powers below 1 stretch the small numbers apart and push the large ones together, so they shorten a tail at the right.  Powers above 1 do the opposite and shorten a tail at the left.'),
  ('@MAG', 'The order never changes.  The fastest case stays the fastest one, and the middle one stays in the middle.  With a power below 0, the program turns the scale around so that large numbers stay at the right.'),
  ('@GRN', 'On the scale of logarithms, equal steps are equal factors: from 1 to 10 days is as far as from 10 to 100.')]),
 ('Why anybody does this', '@WHT', [
  ('@BLK', 'The mean and the standard deviation (SD) describe a symmetric set of numbers well.  With a long tail, a few very large numbers pull the mean toward them and make the SD large.'),
  ('@BLUE', 'Look at the Table page for the days.  As they are, the mean minus one SD is below 0 days, which cannot be.  After the logarithm, it is a sensible number.'),
  ('@MAG', 'Many tests, such as the t-test, work best when the numbers in each group are symmetric.  So a study of a long-tailed measure often tests the logarithms.'),
  ('@GRN', 'The first page finds the mean on the changed scale and turns it back into the old units.  For logarithms, this is called the geometric mean.  It is near the median when the logarithms are symmetric.')]),
 ('What it cannot do', '@WHT', [
  ('@BLK', 'All numbers must be above 0.  A count of 0 has no logarithm, and 1 divided by 0 is no number.'),
  ('@BLUE', 'A power cannot repair two hills.  Two hills often mean two groups, and then it is better to look at each group by itself.'),
  ('@MAG', 'When the largest number is only a little larger than the smallest one, as with the heights, no power changes the shape much, and there is no reason to use one.'),
  ('@ORNG', 'A result on the changed scale must be told in the old units.  A difference of logarithms is a ratio: one group may take twice as long as another one.'),
  ('@GRN', 'Choose the power before you test, and say in the report which one you used.')]),
 ('Dots, and your own numbers', '@WHT', [
  ('@BLK', 'The Dots button draws a normal plot.  Every number is a dot.  When the dots follow the straight line, the numbers look like a normal curve.  A bow means skewness.  FitCheck does more of this.'),
  ('@MAG', 'To use your own numbers, type them into the list D1 in the Statistics 1Var app, or load them with DataLoad.  Then tap the Data button and choose My numbers in D1.  There must be 10 to 120 numbers from 0.01 to 99,999.'),
  ('@GRN', 'When the program ends, the list SK_VALS in Home holds the set, how many numbers, the power, the two values of the skewness, the mean and the median turned back, and the percent within one SD.'),
  ('@BLUE', 'The skewness is the average cubed distance from the mean, in units of the SD.')]),
 ('Credits and sources', '@WHT', [
  ('@BLK', 'The five sets of numbers are made up.  For real times until unidentified people were identified, see Metcalf, R. D. (2025). Benchmarks for time to identify unidentified human remains. Journal of Forensic Identification, 75(2), 187-198.'),
  ('@GRAY', 'The slider for the power is an idea from ViSta, a free program by Forrest W. Young (1996).  This program was written new, with none of its code.'),
  ('@GRAY', 'Box, G. E. P., & Cox, D. R. (1964). An analysis of transformations. Journal of the Royal Statistical Society, Series B, 26(2), 211-252.'),
  ('@GRAY', 'Tukey, J. W. (1977). Exploratory data analysis. Addison-Wesley.')]),
]
WELCOME = [
 (2, '@BLK', 'Most of these people were identified in a few weeks, but some took more than a year. The histogram has a long tail.'),
 (2, '@BLK', 'Drag the slider with your finger or the mouse, and watch the histogram change its shape. Can you make it symmetric?'),
 (1, '@MAG', 'The red triangle is the mean, and the green one is the median.  They meet when the histogram is symmetric.'),
 (1, '@GRN', 'The numbers are made up.  You can use your own list D1, too.'),
]
MSG = ['Symmetric.  On this scale, from 1 to 10 is as far as from 10 to 100.', 'Symmetric.  The square root of its area tells how wide a stain is.', 'Symmetric.  1 divided by the time tells how fast the car went.', 'Symmetric.  This power stretches the high scores apart.', 'Symmetric.  It was already symmetric as it is, at the power 1.', 'Symmetric.  The skewness is near 0 now.']
TKS = [[1, 2, 5, 10, 20, 50, 100, 200, 300, 400, 500], [2, 5, 10, 20, 30, 40, 50, 60, 70], [10, 12, 15, 20, 25, 30, 35, 40], [30, 40, 50, 60, 70, 80, 90, 95], [145, 150, 155, 160, 165, 170, 175, 180]]
for m in MSG: assert L.px(m) <= 312, m
CODE = r'''EXPORT SK_VALS;

// ---- the numbers in order, how many, the smallest and the largest one,
//      the two middle ones (the same one twice when there is one in the
//      middle), and the decimals that the page shows ----
LOCAL @X, @N, @A, @B, @M1, @M2;
LOCAL @Dc;
// ---- the set (1 to 6), the place of the slider (1 to 51: the power is
//      (place - 21) / 10), the page in sight (1 bars, 2 dots, 3 table) ----
LOCAL @Ds, @Pi, @Pg;
// ---- what was found at each place of the slider, kept: was it done, and
//      {counts of 16 bars, mean, SD, skewness, percent within one SD} ----
LOCAL @Ck, @Cc;
// ---- names, units, marks on the scale, and the sentences ----
LOCAL @Nm, @Nc, @Un, @Tk, @Ms, @Mk;
// ---- the normal quantiles of the plot, and the place of the slider that
//      Best found for these numbers (0: not looked for yet) ----
LOCAL @Q, @Cap, @Bp;
// ---- the place of the last tap ----
LOCAL @TX, @TY;
@@COLDECL@@LOCAL @HIST, @CURV, @MIST;

@@HELPERS@@// ------------------------------------------------------------
// THE NUMBERS
// ------------------------------------------------------------

// Gets set gsI ready: in order, with its middle and its marks.
@Ready(gsI)
BEGIN
  LOCAL rdI, rdK;
  @Ds := gsI;
  @N := SIZE(@X);
  @A := @X(1); @B := @X(@N);
  @M1 := @X(IP((@N + 1) / 2)); @M2 := @X(IP(@N / 2) + 1);
  @Ck := MAKELIST(0, rdI, 1, 51);
  @Cc := MAKELIST(0, rdI, 1, 51);
  @Q := MAKELIST(NORMALD_ICDF(0, 1, (rdI - 0.375) / (@N + 0.25)), rdI, 1, @N);
  @Dc := 1;
  IF gsI < 6 THEN
    @Mk := @Tk(gsI);
  ELSE
    // ---- marks at 1, 2, and 5 times a power of ten ----
    @Mk := {};
    FOR rdK FROM -2 TO 4 DO
      FOR rdI FROM 1 TO 3 DO @Mk := CONCAT(@Mk, {ROUND(rdI * rdI * 0.5 - rdI * 0.5 + 1 + IFTE(rdI == 3, 1, 0), 0) * 10 ^ rdK}); END;
    END;
    IF @M1 + @M2 < 20 THEN @Dc := 2; END;
  END;
  @Pi := 31; @Bp := 0;
END;

// The five made-up sets (written by the build script).
@Data(daI)
BEGIN
@@DATA@@
  @Ready(daI);
END;

// The list D1, when it can be used.  Returns 1, or 0 after a message.
@Mine()
BEGIN
  LOCAL miL, miI, miC, miB;
  miC := 1;
  IFERR miL := D1; THEN miC := 0; END;
  IF miC == 0 THEN
    @Msg("D1 could not be read, so nothing was changed. Open the Statistics 1Var app once, type your numbers in D1, and choose this again.");
    RETURN 0;
  END;
  IF TYPE(miL) <> 6 THEN @Msg("D1 does not hold a list of numbers, so nothing was changed."); RETURN 0; END;
  miC := SIZE(miL);
  IF miC < 10 OR miC > 120 THEN
    @Msg("D1 must have 10 to 120 numbers, and it has " + @F2(miC, 0) + ", so nothing was changed.");
    RETURN 0;
  END;
  miB := 0;
  FOR miI FROM 1 TO miC DO
    IF miB == 0 THEN
      IF TYPE(miL(miI)) <> 0 THEN miB := -1; ELSE IF miL(miI) < 0.01 OR miL(miI) > 99999 THEN miB := miI; END; END;
    END;
  END;
  IF miB == -1 THEN @Msg("D1 holds something that is not a number, so nothing was changed."); RETURN 0; END;
  IF miB > 0 THEN
    @Msg("Number " + @F2(miB, 0) + " in D1 is not from 0.01 to 99,999, so nothing was changed.");
    RETURN 0;
  END;
  miL := SORT(miL);
  IF miL(miC) < 1.05 * miL(1) THEN @Msg("The numbers in D1 are all nearly the same, so nothing was changed."); RETURN 0; END;
  @X := miL;
  @Ready(6);
  RETURN 1;
END;

// The place of the number uvX between 0 and 1 at the power uvP.
@U(uvX, uvP)
BEGIN
  IF uvP == 0 THEN RETURN LN(uvX / @A) / LN(@B / @A); END;
  RETURN ((uvX / @A) ^ uvP - 1) / ((@B / @A) ^ uvP - 1);
END;

// The number that has the place bkU at the power bkP; -1 when there is
// none.
@Back(bkU, bkP)
BEGIN
  LOCAL bkV;
  IF bkP == 0 THEN RETURN @A * (@B / @A) ^ bkU; END;
  bkV := 1 + bkU * ((@B / @A) ^ bkP - 1);
  IF bkV <= 0 THEN RETURN -1; END;
  RETURN @A * bkV ^ (1 / bkP);
END;

// The median at the power mdP, in the old units: halfway between the two
// middle numbers on the changed scale, and turned back.
@Md(mdP)
BEGIN
  IF @M1 == @M2 THEN RETURN @M1; END;
  IF mdP == 1 THEN RETURN (@M1 + @M2) / 2; END;
  IF mdP == 0 THEN RETURN (@M1 * @M2) ^ 0.5; END;
  RETURN ((@M1 ^ mdP + @M2 ^ mdP) / 2) ^ (1 / mdP);
END;

// Counts, mean, SD, skewness, and the percent within one SD at the place
// clI of the slider, worked out once and kept.
@Calc(clI)
BEGIN
  LOCAL clP, clL, clH, clK, clA, clB;
  LOCAL clC, clU, clM, clV, clS, clJ;
  IF @Ck(clI) == 1 THEN RETURN 0; END;
  clP := (clI - 21) / 10;
  clL := MAKELIST(@U(@X(clJ), clP), clJ, 1, @N);
  clH := {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
  clA := 0; clB := 0; clC := 0;
  FOR clJ FROM 1 TO @N DO
    clU := clL(clJ);
    clK := MIN(16, IP(16 * clU + 0.000000001) + 1);
    clH(clK) := clH(clK) + 1;
    clA := clA + clU; clB := clB + clU * clU; clC := clC + clU * clU * clU;
  END;
  clM := clA / @N;
  clV := clB / @N - clM * clM;
  clS := (clC / @N - 3 * clM * clB / @N + 2 * clM * clM * clM) / clV ^ 1.5;
  clV := (clV * @N / (@N - 1)) ^ 0.5;
  clK := 0;
  FOR clJ FROM 1 TO @N DO IF ABS(clL(clJ) - clM) <= clV THEN clK := clK + 1; END; END;
  @Cc(clI) := {clH, clM, clV, clS, 100 * clK / @N};
  @Ck(clI) := 1;
  RETURN 1;
END;

// The place of the slider with the skewness nearest to 0.  A larger power
// always makes the skewness larger.
@Best()
BEGIN
  LOCAL beA, beB, beM, beL, beS;
  beA := 1; beB := 51;
  WHILE beB - beA > 1 DO
    beM := IP((beA + beB) / 2);
    @Calc(beM); beL := @Cc(beM);
    IF beL(4) < 0 THEN beA := beM; ELSE beB := beM; END;
  END;
  @Calc(beA); @Calc(beB);
  beL := @Cc(beA); beS := ABS(beL(4)); beL := @Cc(beB);
  @Pi := IFTE(beS <= ABS(beL(4)), beA, beB);
  @Bp := @Pi;
END;

// ------------------------------------------------------------
// PAGES 1 AND 2: THE BARS AND THE DOTS
// ------------------------------------------------------------

// The name of the power in sight.
@Say()
BEGIN
  LOCAL syP, syS;
  syP := (@Pi - 21) / 10;
  syS := "Power " + @F2(syP, IFTE(FP(syP) == 0, 0, 1));
  IF syP == 1 THEN syS := syS + " (as it is)"; END;
  IF syP == 0 THEN syS := syS + " (logarithm)"; END;
  IF syP == 0.5 THEN syS := syS + " (square root)"; END;
  IF syP == 2 THEN syS := syS + " (square)"; END;
  IF syP == -1 THEN syS := syS + " (1 / number)"; END;
  RETURN syS;
END;

// The frame around what both pages have: title, texts, and slider.
@Rest(rsS)
BEGIN
  LOCAL rsI, rsX, rsV, rsL, rsP, rsT;
  rsL := @Cc(@Pi); rsP := (@Pi - 21) / 10;
  TEXTOUT_P("SkewLab: " + @Nm(@Ds), G1, 6, 2, 2, @BLUE, 312);
  IF ABS(rsL(4)) < 0.1 THEN
    TEXTOUT_P(@Ms(@Ds), G1, 6, 19, 1, @GRN, 312);
  ELSE
    IF @Pi == @Bp THEN rsS := "No other power on the slider has a skewness closer to 0."; END;
    TEXTOUT_P(rsS, G1, 6, 19, 1, @ORNG, 312);
  END;
  TEXTOUT_P(@Say(), G1, 6, 153, 2, @BLUE, 176);
  TEXTOUT_P("Skewness " + @F2(rsL(4), 2), G1, 190, 153, 2, @BLK, 128);
  rsV := @Back(rsL(2), rsP);
  TEXTOUT_P("Mean (red): " + @F2(rsV, @Dc) + @Un(@Ds), G1, 6, 169, 1, @RED, 150);
  TEXTOUT_P("Median (green): " + @F2(@Md(rsP), @Dc) + @Un(@Ds), G1, 160, 169, 1, @GRN, 156);
  // ---- the slider, from -2 to 3 ----
  RECT_P(G1, 22, 193, 297, 195, @GRID, @GRID);
  rsT := {"1/x²", "1/x", "log", "as it is", "square", "cube"};
  FOR rsI FROM 0 TO 5 DO
    rsX := 22 + 55 * rsI;
    LINE_P(G1, rsX, 190, rsX, 198, @GRAY);
    @Mid(rsT(rsI + 1), rsX, 203, @GRAY);
  END;
  rsX := ROUND(22 + 5.5 * (@Pi - 1), 0);
  RECT_P(G1, rsX - 5, 185, rsX + 5, 201, @WHT, @MAG);
  LINE_P(G1, rsX, 188, rsX, 198, @WHT);
END;

@Draw()
BEGIN
  LOCAL dwI, dwX, dwY, dwM, dwL, dwH;
  LOCAL dwP, dwC, dwE, dwU;
  @Calc(@Pi);
  dwL := @Cc(@Pi); dwH := dwL(1); dwP := (@Pi - 21) / 10;
  DIMGROB_P(G1, 320, 240, @WHT);
  // ---- the normal curve with the same mean and SD, and the bars ----
  dwC := MAKELIST(@N / 16 * NORMALD(dwL(2), dwL(3), (dwI - 1) / 32), dwI, 1, 33);
  dwM := MAX(MAX(dwH), MAX(dwC));
  FOR dwI FROM 1 TO 16 DO
    IF dwH(dwI) > 0 THEN RECT_P(G1, 18 * dwI - 2, 130 - ROUND(92 * dwH(dwI) / dwM, 0), 18 * dwI + 14, 130, @HIST, @HIST); END;
  END;
  FOR dwI FROM 2 TO 33 DO LINE_P(G1, 9 * dwI - 2, 130 - ROUND(92 * dwC(dwI - 1) / dwM, 0), 9 * dwI + 7, 130 - ROUND(92 * dwC(dwI) / dwM, 0), @CURV); END;
  LINE_P(G1, 14, 131, 306, 131, @GRAY);
  // ---- the marks in the old units, from the right to the left: one that
  //      has no room gets no number ----
  dwE := 999;
  FOR dwI FROM SIZE(@Mk) DOWNTO 1 DO
    IF @Mk(dwI) >= @A AND @Mk(dwI) <= @B THEN
      dwX := ROUND(16 + 288 * @U(@Mk(dwI), dwP), 0);
      LINE_P(G1, dwX, 131, dwX, 139, @GRAY);
      dwU := @F2(@Mk(dwI), IFTE(@Mk(dwI) < 0.1, 2, IFTE(@Mk(dwI) < 1, 1, 0)));
      dwY := IP(@TW(dwU) / 2);
      IF dwX + dwY + 4 < dwE AND dwX - dwY > 2 AND dwX + dwY < 318 THEN @Mid(dwU, dwX, 140, @GRAY); dwE := dwX - dwY; END;
    END;
  END;
  // ---- the two triangles ----
  dwX := ROUND(16 + 144 * (@U(@M1, dwP) + @U(@M2, dwP)), 0);
  FILLPOLY_P(G1, {{dwX, 124}, {dwX - 6, 136}, {dwX + 6, 136}}, @GRN);
  dwX := ROUND(16 + 288 * dwL(2), 0);
  FILLPOLY_P(G1, {{dwX, 124}, {dwX - 4, 133}, {dwX + 4, 133}}, @RED);
  @Rest("Drag the slider until the two triangles meet.");
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"Data", "Best", "Dots", "Table", "Help", "Menu"});
END;

@Draw2()
BEGIN
  LOCAL d2I, d2L, d2P, d2U, d2X, d2Y;
  @Calc(@Pi);
  d2L := @Cc(@Pi); d2P := (@Pi - 21) / 10;
  DIMGROB_P(G1, 320, 240, @WHT);
  RECT_P(G1, 46, 33, 274, 146, @GRAY, @WHT);
  // ---- the line through the mean with the slope of one SD: -2.7 to 2.7
  //      is 226 pixels wide, and 0 to 1 is 104 pixels high ----
  d2X := MAX(-2.7, (-0.029 - d2L(2)) / d2L(3));
  d2Y := MIN(2.7, (1.038 - d2L(2)) / d2L(3));
  LINE_P(G1, ROUND(160 + 41.8 * d2X, 0), ROUND(142 - 104 * (d2L(2) + d2L(3) * d2X), 0), ROUND(160 + 41.8 * d2Y, 0), ROUND(142 - 104 * (d2L(2) + d2L(3) * d2Y), 0), @GRAY);
  FOR d2I FROM 1 TO @N DO
    d2X := ROUND(160 + 41.8 * @Q(d2I), 0);
    d2Y := ROUND(142 - 104 * @U(@X(d2I), d2P), 0);
    RECT_P(G1, d2X - 1, d2Y - 1, d2X + 1, d2Y + 1, @BLUE, @BLUE);
  END;
  TEXTOUT_P("large", G1, 14, 36, 1, @GRAY, 30);
  TEXTOUT_P("small", G1, 14, 132, 1, @GRAY, 30);
  @Rest("Drag the slider until the dots follow the line.");
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"Data", "Best", "Bars", "Table", "Help", "Menu"});
END;

// ------------------------------------------------------------
// PAGE 3: THE TABLE
// ------------------------------------------------------------

// A number turned back, as text.
@Txt(txU, txP)
BEGIN
  LOCAL txV;
  txV := @Back(txU, txP);
  IF txV == -1 THEN RETURN IFTE(txP > 0, "below 0", "no number"); END;
  RETURN @F2(txV, @Dc);
END;

@Draw3()
BEGIN
  LOCAL d3I, d3L, d3P, d3X, d3A, d3Y;
  LOCAL d3T, d3M, d3S;
  @Calc(31); @Calc(@Pi);
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("SkewLab: what it does to the mean and the SD", G1, 6, 2, 2, @BLUE, 312);
  TEXTOUT_P(@Nc(@Ds) + ": " + @F2(@N, 0) + " numbers.  All results are in the old units.", G1, 6, 19, 1, @ORNG, 312);
  @Rt("As they are", 218, 38, @GRAY);
  d3P := (@Pi - 21) / 10;
  @Rt("Power " + @F2(d3P, IFTE(FP(d3P) == 0, 0, 1)), 306, 38, @GRAY);
  LINE_P(G1, 6, 51, 313, 51, @GRID);
  d3T := {"Mean", "Median", "Mean minus one SD", "Mean plus one SD", "Within one SD of the mean", "Skewness"};
  FOR d3I FROM 1 TO 6 DO TEXTOUT_P(d3T(d3I), G1, 8, 42 + 14 * d3I, 1, @BLK, 150); END;
  FOR d3I FROM 1 TO 2 DO
    IF d3I == 1 THEN d3L := @Cc(31); d3A := 1; d3X := 218; ELSE d3L := @Cc(@Pi); d3A := d3P; d3X := 306; END;
    d3M := d3L(2); d3S := d3L(3);
    @Rt(@Txt(d3M, d3A), d3X, 56, @RED);
    @Rt(@F2(@Md(d3A), @Dc), d3X, 70, @GRN);
    @Rt(@Txt(d3M - d3S, d3A), d3X, 84, @BLUE);
    @Rt(@Txt(d3M + d3S, d3A), d3X, 98, @BLUE);
    @Rt(@F2(d3L(5), 0) + "%", d3X, 112, @MAG);
    @Rt(@F2(d3L(4), 2), d3X, 126, @BLK);
  END;
  LINE_P(G1, 6, 141, 313, 141, @GRID);
  TEXTOUT_P("A normal curve has 68% of its area within one SD of the mean.", G1, 8, 147, 1, @MAG, 308);
  TEXTOUT_P("At the right, the program changes the numbers first.  Then it", G1, 8, 163, 1, @GRAY, 308);
  TEXTOUT_P("finds the mean and the SD, and turns the results back.", G1, 8, 175, 1, @GRAY, 308);
  TEXTOUT_P("Tap Back, drag the slider, and tap Table again to compare.", G1, 8, 193, 1, @ORNG, 308);
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"Data", "Best", "Back", "", "Help", "Menu"});
END;

// The page in sight.
@Show()
BEGIN
  IF @Pg == 1 THEN @Draw(); END;
  IF @Pg == 2 THEN @Draw2(); END;
  IF @Pg == 3 THEN @Draw3(); END;
END;

// A finger on the slider.  The wait has a limit of 20 seconds (TICKS),
// because a MOUSE reading can stay "down" on some hardware.
@Slide(slX)
BEGIN
  LOCAL slM, slM1, slT, slN;
  slT := TICKS;
  REPEAT
    slN := MAX(1, MIN(51, ROUND((slX - 22) / 5.5, 0) + 1));
    IF slN <> @Pi THEN @Pi := slN; @Show(); END;
    slM := MOUSE;
    slM1 := slM(1);
    IF SIZE(slM1) > 0 THEN slX := slM1(1); END;
  UNTIL SIZE(slM1) == 0 OR TICKS - slT > 20000;
END;

// ------------------------------------------------------------
// HELP
// ------------------------------------------------------------

@@HELP@@// The first page of Help: how to read the result.
@FrHelp()
BEGIN
  RETURN @@FRHELP@@;
END;

@@COMMON@@// ------------------------------------------------------------
// THE MENUS AND THE START
// ------------------------------------------------------------

// Asks for a set of numbers.  Cancel changes nothing.
@Ask()
BEGIN
  LOCAL akI;
  akI := 0;
  CHOOSE(akI, "Which numbers?", @Nc);
  @After();
  IF akI > 0 AND akI < 6 THEN @Data(akI); END;
  IF akI == 6 THEN @Mine(); END;
END;

@Menu()
BEGIN
  LOCAL muI;
  muI := 0;
  CHOOSE(muI, "SkewLab", {"The histogram", "The normal plot", "The table", "Other numbers", "The best power", "Help", "Quit"});
  @After();
  IF muI > 0 AND muI < 4 THEN @Pg := muI; END;
  IF muI == 4 THEN @Ask(); END;
  IF muI == 5 THEN @Best(); END;
  IF muI == 6 THEN @Help(@Hp()); END;
  IF muI == 7 THEN RETURN 0; END;
  RETURN 1;
END;

@Init()
BEGIN
@@COLORS@@  @HIST := #A0B9F0h; @CURV := #787878h; @MIST := #10F0F5h;
  @Nm := {"days until identified", "areas of bloodstains", "minutes to drive 10 miles", "exam scores", "heights of women", "my numbers in D1"};
  @Nc := {"Days until identified", "Areas of bloodstains", "Minutes for 10 miles", "Exam scores", "Heights of women", "My numbers in D1"};
  @Un := {" days", " mm²", " min", " points", " cm", ""};
  @Tk := {@@TKS@@};
  @Ms := {@@MSG@@};
  @Pg := 1;
  @Cap := 1110261;
  @Data(1);
  SK_VALS := {};
END;

// SK_VALS: the last numbers, kept in Home.
@Vals()
BEGIN
  LOCAL vaL, vaO;
  @Calc(31); @Calc(@Pi);
  vaL := @Cc(@Pi); vaO := @Cc(31);
  SK_VALS := {@Ds, @N, (@Pi - 21) / 10, vaL(4), vaO(4), @Back(vaL(2), (@Pi - 21) / 10), @Md((@Pi - 21) / 10), vaL(5)};
END;

@@WELCOME@@// ------------------------------------------------------------
// MAIN
// ------------------------------------------------------------
EXPORT SkewLab()
BEGIN
  LOCAL mnK, mnM, mnM1, mnGo, mnAct, mnX;
  LOCAL mnY, mnS, mnNew;
  HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;   // the book's four Home settings, left on
  @Init();
  @Welcome();
  mnGo := 1; mnNew := 1;
  WHILE mnGo == 1 DO
    // a key or a finger left over from a dialog or a tap must not
    // count as a new press: drain both before the next frame
    REPEAT mnK := GETKEY; UNTIL mnK == -1;
    @Drain();
    IF mnNew == 1 THEN @Vals(); @Show(); END;
    mnNew := 0;
    REPEAT
      mnK := GETKEY;
      mnM := MOUSE;
      mnM1 := mnM(1);                  // the first finger, if any
    UNTIL mnK > -1 OR SIZE(mnM1) > 0;
    // mnAct: 1 to 6 the soft keys; on pages 1 and 2 a finger drags the
    // slider
    mnAct := 0;
    IF SIZE(mnM1) > 0 THEN
      mnX := mnM1(1); mnY := mnM1(2);
      IF mnY >= 218 THEN
        @Drain();
        // the soft-key strip: six 53-px slots, left to right
        mnAct := MIN(6, IP(mnX / 53.4) + 1);
      ELSE
        IF @Pg < 3 AND mnY >= 180 THEN @Slide(mnX); mnNew := 1; ELSE @Drain(); END;
      END;
    ELSE
      // the keys
      IF mnK == 4 THEN                                     // Esc = back to the histogram, or quit
        IF @Pg > 1 THEN @Pg := 1; mnNew := 1; ELSE mnGo := 0; END;
      END;
      IF mnK == 30 THEN mnAct := 6; END;                   // Enter = Menu
      IF mnK == 7 OR mnK == 8 THEN                         // left and right: the slider
        @Pi := MAX(1, MIN(51, @Pi + IFTE(mnK == 7, -1, 1)));
        mnNew := 1;
      END;
      IF mnK == 2 OR mnK == 12 THEN                        // up and down: the set of numbers
        mnS := @Ds + IFTE(mnK == 2, -1, 1);
        IF mnS < 1 THEN mnS := 5; END;
        IF mnS > 5 THEN mnS := 1; END;
        @Data(mnS); mnNew := 1;
      END;
    END;
    IF mnAct > 0 THEN mnNew := 1; END;
    IF mnAct == 6 THEN mnGo := @Menu(); END;
    IF mnAct == 5 THEN @Help(@Hp()); END;
    IF mnAct == 1 THEN @Ask(); END;
    IF mnAct == 2 THEN @Best(); END;
    IF mnAct == 3 THEN @Pg := IFTE(@Pg == 1, 2, 1); END;
    IF mnAct == 4 AND @Pg < 3 THEN @Pg := 3; END;
  END;
  // Hand a summary back as the program's value.  Run from the Program
  // Catalog, the calculator shows it in a box of five lines.
  @Vals();
  mnS := "SkewLab: " + @Nm(@Ds) + ": the power " + @F2(SK_VALS(3), IFTE(FP(SK_VALS(3)) == 0, 0, 1)) + " gives a skewness of " + @F2(SK_VALS(4), 2) + "; see SK_VALS";
  RETURN mnS;
END;
'''
FRHELP = L.note('@', 'Help: reading the result', ['The skewness says how lopsided the histogram is. It is above 0 for a long tail at the right, below 0 for a long tail at the left, and near 0 when both sides look alike.',
    'The gray curve is a normal curve with the same mean and standard deviation. The bars follow it when the power is right.'], 'Tap the screen for more help, or press Esc to go back.')
def build():
    c = CODE
    # 1, 2, 5 without the puzzle: the marks for D1
    a = c.index('      FOR rdI FROM 1 TO 3 DO @Mk'); b = c.index('\n', a); c = c[:a] + '      @Mk := CONCAT(@Mk, {10 ^ rdK, 2 * 10 ^ rdK, 5 * 10 ^ rdK});' + c[b:]
    com = L.common('@', N, len(HELP), (1, 5, 3), '', '', '')
    for k, v in (('COLDECL', L.COLDECL), ('HELPERS', L.helpers(T, ('F2', 'TW', 'Mid', 'Rt'))), ('DATA', DATA), ('HELP', L.helpcode('@', N, HELP)), ('FRHELP', FRHELP), ('COMMON', com), ('COLORS', L.COLORS),
                 ('TKS', ',\n    '.join('{' + ', '.join(map(str, t)) + '}' for t in TKS)), ('MSG', ',\n    '.join(L.q(m) for m in MSG)), ('WELCOME', L.welcome('@', N, WELCOME, VER))):
        assert c.count('@@%s@@' % k) == 1, k; c = c.replace('@@%s@@' % k, v)
    assert '@@' not in c, c[c.index('@@') - 50:c.index('@@') + 50]
    return L.header(N, WHAT, MORE, VER, NEWS) + c.replace('@', T)
if __name__ == '__main__':
    t = build(); io.open(os.path.join(L.REPO, 'candidates', 'SkewLab_beta_ver02.txt'), 'w', encoding='utf-8', newline='\n').write(t); print(len(t), 'characters', t.count('\n'), 'lines')
