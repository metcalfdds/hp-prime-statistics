#!/usr/bin/env python3
"""make_slopelab.py -- writes SlopeLab_beta_ver01.txt"""
import io, os
import labgen as L
T = 'sp'; N = 'SlopeLab'
# half the width of the band that holds 95% of the lines, for a scatter of 1, at 0, 2, ..., 10 from the middle of the plot: from a million samples of each size (band_table.py)
W = [[1.084, 1.158, 1.369, 1.669, 2.013, 2.383], [0.665, 0.708, 0.826, 0.992, 1.183, 1.391], [0.451, 0.479, 0.555, 0.662, 0.787, 0.923], [0.314, 0.333, 0.384, 0.457, 0.542, 0.635]]
WHAT = '''A demonstration for a statistics course: how much does a slope change from sample to sample?
  Neighborhoods have vacant houses and burglaries, and a straight line says how the two go together.  The green line is the truth.  A study sees only a few neighborhoods, and its own line.  Draw takes another sample and draws its line, and after 30 samples the lines make a bundle.  The student drags the end of the true line, the scatter, and the number of neighborhoods in a sample, and the whole bundle changes at once.  A finger on the plot moves a red line that shows how far apart the lines are at that place.  Slopes shows the slopes of 200 samples at a time.'''
MORE = '''Run SlopeLab() from the Program Catalog.  The list SP_VALS holds the last numbers, and it stays in Home when the program ends:
|  {the true slope, the scatter, the neighborhoods in a sample, the
|  lines on the first page, the slope of the last sample, the samples
|  of the second page, the mean and the SD of their slopes, how many of
|  them had the wrong sign, how many had a p below 0.05}.

THE MODEL
  A neighborhood has x vacant houses of each 100 houses, drawn at random from 0 to 20, and y = 30 + b (x - 10) + s z burglaries a year for each 1,000 houses, where b is the true slope, s is the scatter, and z is a standard normal number.  Each of the 30 samples on the first page keeps its 40 neighborhoods, and a sample of 5, 10, or 20 is the first ones of them.  So the lines change smoothly while a slider is dragged.

THE FORMULAS (n neighborhoods in a sample)
  The line of a sample is the line of least squares: slope = S(x - mx)(y - my) / S(x - mx)^2, where mx and my are the two means, and S is the sum over the sample.
  THE PALE BAND holds 95% of all lines at each place.  Its half width is the scatter times a number that was found from a million samples of each size on a PC.
  THE SLOPES of the second page: with x drawn as above, the slope is b + s z / Sxx^0.5, where Sxx = S(x - mx)^2, and the scatter that the sample itself shows is s (Q / (n - 2))^0.5, where Q is a chi-square number with n - 2 degrees of freedom.  The test of the slope has p below 0.05 when the slope divided by its standard error is farther from 0 than the t value for n - 2 degrees of freedom.
  The normal numbers come from the polar method.

SOURCES
  Newton, H. J., & Harvill, J. L. (1997). StatConcepts: A visual tour of statistical ideas. Duxbury Press.

CREDITS: The idea comes from the lab Least Squares of StatConcepts, a set of labs for the old program StataQuest, which draws the lines of 20 or 100 samples.  This program was written new, with none of its code.'''
HELP = [
 ('What to do', '@LBLU', [
  ('@BLK', '1.  Tap the Draw button a few times.  Each tap draws a new sample of neighborhoods (the magenta dots) and its line (dark blue).  The lines of earlier samples stay in light blue.'),
  ('@MAG', '2.  Tap +30 for 30 samples at once.  Then drag the slider for the neighborhoods in a sample.  More neighborhoods make the lines lie closer together.'),
  ('@BLUE', '3.  Drag the slider for the scatter, and watch the lines move apart and together.'),
  ('@GRN', '4.  Drag the right end of the green line, where the red arrows are.  This changes the true slope.'),
  ('@ORNG', 'The up and down arrow keys change the true slope, the left and right arrow keys move the red line, and the + and − keys change the scatter.')]),
 ('Why the lines differ', '@WHT', [
  ('@BLK', 'The true line never moves while you tap Draw.  Only the neighborhoods change, and they do not lie on the line.  Some lie above it, and some lie below it.  This is the scatter.'),
  ('@BLUE', 'Ten other neighborhoods give ten other dots, so they give another line.  This is called sampling variation.  A real study has only one of these lines and does not know which one.'),
  ('@MAG', 'The lines lie close together when the scatter is small, and when a sample has many neighborhoods.  With four times as many neighborhoods, the slopes differ about half as much.'),
  ('@GRN', 'The line says only that vacant houses and burglaries go together.  It does not say that one of them causes the other.')]),
 ('The bundle of lines', '@WHT', [
  ('@BLK', 'The lines are closest together in the middle of the plot and far apart at the two ends.  Put a finger on the plot, and the red line shows how far apart they are at that place.'),
  ('@BLUE', 'So a line is a good guide in the middle of its data and a poor one at the ends.  Beyond the ends it is worse still.  Going on past the data is called extrapolation.'),
  ('@GRN', 'The pale green band holds 95% of all lines at each place.  With 30 lines on the screen, one or two of them leave the band somewhere near the red line.'),
  ('@MAG', 'When a computer draws a band around the line of one study, it is this kind of band, worked out from the one sample.')]),
 ('The slopes', '@WHT', [
  ('@BLK', 'The Slopes button draws 200 samples and shows their slopes as bars.  The green line is the true slope, and the black line is 0.'),
  ('@BLUE', 'The SD of the slopes is called the standard error of the slope.  A computer estimates it from one sample.'),
  ('@RED', 'Red bars: these samples have a line that goes the wrong way.  It goes down where the true line goes up, or up where the true line goes down.'),
  ('@MAG', 'The test of the slope asks whether the true slope could be 0.  The percent of samples with a p below 0.05 is called the power of the study.'),
  ('@GRN', 'Set the true slope to 0, and tap Slopes again.  About 5% of the samples still have a p below 0.05, and each one is a false alarm.')]),
 ('Settings, Home, and credits', '@WHT', [
  ('@BLK', 'Choose Settings in the menu, and type a seed above 0, and the samples are the same ones every time.'),
  ('@GRN', 'When the program ends, the list SP_VALS in Home holds the true slope, the scatter, the neighborhoods in a sample, the lines on the first page, the slope of the last sample, and the numbers of the Slopes page.'),
  ('@BLUE', 'RegressLab fits a line to your own numbers, and CorrLab is a game about the correlation.'),
  ('@GRAY', 'The idea comes from the lab Least Squares of StatConcepts, by H. Joseph Newton and Jane L. Harvill (1997), which draws the lines of 20 or 100 samples.  This program was written new, with none of its code.'),
  ('@ORNG', 'The neighborhoods are made up.  Vacant houses are counted for each 100 houses, and burglaries for each 1,000 houses in a year.')]),
]
WELCOME = [
 (2, '@BLK', 'A study of 10 neighborhoods finds a line: more vacant houses go with more burglaries. Would 10 other neighborhoods give the same line?'),
 (2, '@BLK', 'Tap the Draw button a few times, and watch the lines. Then drag the sliders with your finger or the mouse.'),
 (1, '@MAG', 'The green line is the truth, which a real study never sees.  The Slopes button shows the slopes of 200 samples.'),
 (1, '@GRN', 'The neighborhoods are made up.'),
]
CODE = r'''EXPORT SP_VALS;

// ---- the true slope, the scatter, and the place of the sample size in
//      the list of the four sizes ----
LOCAL @Sl, @Sd, @Ni, @Ns;
// ---- how many samples are kept (at most 30) and the place of the last
//      one; for sample j and size k, at 4 (j - 1) + k: how far its slope
//      and its height at x = 10 are from the truth, for a scatter of 1 ----
LOCAL @M, @K, @U, @V;
// ---- the last sample: 40 places x and 40 normal numbers ----
LOCAL @Xx, @Zz;
// ---- the red line on the plot, the page in sight (1 lines, 2 slopes) ----
LOCAL @At, @Pg;
// ---- half the width of the band, for each size and place ----
LOCAL @W;
// ---- page 2: counts in 24 bars, how many samples, the sum and the sum of
//      the squares of their slopes, how many with the wrong sign and with
//      p below 0.05, the left end and the width of the bars ----
LOCAL @H, @Hn, @Hs, @Hq, @Hw, @Hp;
LOCAL @Lo, @Bw, @Bi, @Tc;
LOCAL @Seed, @SdOK, @MaxR;
// ---- the place of the last tap ----
LOCAL @TX, @TY;
@@COLDECL@@LOCAL @PLN, @BAND, @EDGE, @RIM;

@@HELPERS@@// ------------------------------------------------------------
// THE SAMPLES
// ------------------------------------------------------------

@@PAIR@@// One more sample of 40 neighborhoods: its line for each of the four
// sizes.  The 31st sample takes the place of the oldest one.
@Samp()
BEGIN
  LOCAL saI, saX, saZ, saA, saB, saC;
  LOCAL saD, saT, saU, saP, saN;
  @Xx := MAKELIST(20 * RANDOM, saI, 1, 40);
  @Zz := MAKELIST(0, saI, 1, 40);
  FOR saI FROM 1 TO 39 STEP 2 DO
    saP := @Pair();
    @Zz(saI) := saP(1); @Zz(saI + 1) := saP(2);
  END;
  @K := @K MOD 30 + 1; @M := MIN(30, @M + 1);
  saA := 0; saB := 0; saC := 0; saD := 0; saT := 1;
  FOR saI FROM 1 TO 40 DO
    saX := @Xx(saI) - 10; saZ := @Zz(saI);
    saA := saA + saX; saB := saB + saZ; saC := saC + saX * saX; saD := saD + saX * saZ;
    IF saI == @Ns(saT) THEN
      saU := (saD - saA * saB / saI) / (saC - saA * saA / saI);
      saN := 4 * (@K - 1) + saT;
      @U(saN) := saU; @V(saN) := (saB - saU * saA) / saI;
      saT := saT + 1;
    END;
  END;
END;

// 30 new samples.
@All()
BEGIN
  LOCAL alI;
  @Busy("Drawing 30 more samples ...");
  FOR alI FROM 1 TO 30 DO @Samp(); END;
END;

// Takes all lines away but that of a new sample.
@Clear()
BEGIN
  @M := 0; @K := 0;
  @Samp();
END;

// The slope of the last sample.
@Last()
BEGIN
  RETURN @Sl + @Sd * @U(4 * (@K - 1) + @Ni);
END;

// ------------------------------------------------------------
// PAGE 1: THE LINES
// ------------------------------------------------------------
// x = 0 to 20 is from pixel 26 to 216 (9.5 for each), and y = 0 to 60 is
// from pixel 146 up to 33 (1.88 for each).

// A slider from siA to siB at y = 204, with its knob at siX.
@Knob(siA, siB, siX, siC)
BEGIN
  RECT_P(G1, siA, 203, siB, 205, @GRID, @GRID);
  RECT_P(G1, siX - 5, 197, siX + 5, 211, @WHT, siC);
  LINE_P(G1, siX, 200, siX, 208, @WHT);
END;

@Draw()
BEGIN
  LOCAL dwI, dwK, dwC, dwD, dwA, dwB;
  LOCAL dwX, dwY, dwS, dwL, dwH, dwQ;
  LOCAL dwE, dwF, dwN;
  DIMGROB_P(G1, 320, 240, @WHT);
  dwS := 1.88 * @Sd;
  // ---- the pale band that holds 95% of all lines ----
  dwL := @W(@Ni);
  dwQ := MAKELIST({26 + 19 * dwI, 89.6 - 1.88 * @Sl * (2 * dwI - 10) - dwS * dwL(ABS(dwI - 5) + 1)}, dwI, 0, 10);
  dwQ := CONCAT(dwQ, MAKELIST({216 - 19 * dwI, 89.6 - 1.88 * @Sl * (10 - 2 * dwI) + dwS * dwL(ABS(dwI - 5) + 1)}, dwI, 0, 10));
  FILLPOLY_P(G1, dwQ, @BAND);
  // ---- the names of the two scales, in corners where few lines pass ----
  TEXTOUT_P("burglaries", G1, 30, 34, 1, @GRAY, 60);
  IF @Sl < 0 THEN TEXTOUT_P("vacant houses", G1, 30, 133, 1, @GRAY, 80); ELSE @Rt("vacant houses", 171, 133, @GRAY); END;
  // ---- the lines of the samples: dwC is the height at x = 10, dwD is
  //      half of the rise, dwE and dwF the lowest and the highest line at
  //      the red line, dwA and dwB the smallest and the largest slope ----
  dwA := 1E9; dwB := -1E9; dwE := 1E9; dwF := -1E9;
  dwX := @At - 10;
  FOR dwI FROM 1 TO @M DO
    dwK := 4 * (dwI - 1) + @Ni;
    dwC := @Sd * @V(dwK); dwD := @Sl + @Sd * @U(dwK);
    dwA := MIN(dwA, dwD); dwB := MAX(dwB, dwD);
    dwH := dwC + dwD * dwX;
    dwE := MIN(dwE, dwH); dwF := MAX(dwF, dwH);
    dwC := 89.6 - 1.88 * dwC; dwD := 18.8 * dwD;
    LINE_P(G1, 26, ROUND(dwC + dwD, 0), 216, ROUND(dwC - dwD, 0), @PLN);
  END;
  // ---- the truth, and then the last sample and its line ----
  dwD := 18.8 * @Sl;
  LINE_P(G1, 26, ROUND(89.6 + dwD, 0), 216, ROUND(89.6 - dwD, 0), @GRN);
  LINE_P(G1, 26, ROUND(89.6 + dwD, 0) + 1, 216, ROUND(89.6 - dwD, 0) + 1, @GRN);
  dwK := 4 * (@K - 1) + @Ni;
  dwC := 89.6 - dwS * @V(dwK); dwD := 18.8 * (@Sl + @Sd * @U(dwK));
  LINE_P(G1, 26, ROUND(dwC + dwD, 0), 216, ROUND(dwC - dwD, 0), @BLUE);
  LINE_P(G1, 26, ROUND(dwC + dwD, 0) + 1, 216, ROUND(dwC - dwD, 0) + 1, @BLUE);
  dwN := @Ns(@Ni);
  FOR dwI FROM 1 TO dwN DO
    dwX := ROUND(26 + 9.5 * @Xx(dwI), 0);
    dwY := MAX(35, MIN(144, ROUND(89.6 - 1.88 * @Sl * (@Xx(dwI) - 10) - dwS * @Zz(dwI), 0)));
    RECT_P(G1, dwX - 1, dwY - 1, dwX + 1, dwY + 1, @MAG, @MAG);
  END;
  // ---- white above and below the plot, where a steep line may end ----
  RECT_P(G1, 0, 0, 319, 32, @WHT, @WHT);
  RECT_P(G1, 0, 147, 319, 239, @WHT, @WHT);
  // ---- the red line: a thick part from the lowest to the highest line ----
  dwX := ROUND(26 + 9.5 * @At, 0);
  LINE_P(G1, dwX, 33, dwX, 146, @RED);
  RECT_P(G1, dwX - 1, MAX(33, MIN(146, ROUND(89.6 - 1.88 * dwF, 0))), dwX + 1, MAX(33, MIN(146, ROUND(89.6 - 1.88 * dwE, 0))), @RED, @RED);
  // ---- the frame, the scales, and the titles ----
  LINE_P(G1, 26, 33, 26, 146, @GRAY); LINE_P(G1, 26, 146, 216, 146, @GRAY);
  FOR dwI FROM 0 TO 60 STEP 20 DO @Rt(STRING(dwI, 2, 0), 23, MAX(32, ROUND(140 - 1.88 * dwI, 0)), @GRAY); END;
  FOR dwI FROM 0 TO 20 STEP 5 DO @Mid(STRING(dwI, 2, 0), ROUND(26 + 9.5 * dwI, 0), 148, @GRAY); END;
  TEXTOUT_P("SlopeLab: how much does a slope change?", G1, 6, 2, 2, @BLUE, 312);
  IF @M < 4 THEN dwQ := "Tap the Draw button for another sample and its line."; ELSE dwQ := "Drag a slider, or drag the right end of the green line."; END;
  TEXTOUT_P(dwQ, G1, 6, 19, 1, @ORNG, 312);
  // ---- the handle at the right end of the true line ----
  dwY := ROUND(89.6 - 18.8 * @Sl, 0);
  FILLPOLY_P(G1, {{218, dwY - 2}, {228, dwY - 2}, {223, dwY - 9}}, @RED);
  FILLPOLY_P(G1, {{218, dwY + 3}, {228, dwY + 3}, {223, dwY + 10}}, @RED);
  // ---- the numbers at the right ----
  TEXTOUT_P("True slope:", G1, 236, 33, 1, @GRN, 82);
  TEXTOUT_P(@F2(@Sl, 1), G1, 236, 45, 1, @GRN, 82);
  TEXTOUT_P("Slope of the", G1, 236, 62, 1, @BLUE, 82);
  TEXTOUT_P("last sample:", G1, 236, 74, 1, @BLUE, 82);
  TEXTOUT_P(@F2(@Last(), 2), G1, 236, 86, 1, @BLUE, 82);
  IF @M > 1 THEN
    TEXTOUT_P(@F2(@M, 0) + " samples:", G1, 236, 103, 1, @BLK, 82);
    TEXTOUT_P("slopes from", G1, 236, 115, 1, @BLK, 82);
    TEXTOUT_P(@F2(dwA, 2), G1, 236, 127, 1, @BLK, 82);
    TEXTOUT_P("to " + @F2(dwB, 2), G1, 236, 139, 1, @BLK, 82);
  END;
  // ---- what the red line says ----
  IF @M > 1 THEN
    dwQ := "At " + @F2(@At, 0) + IFTE(@At == 1, " vacant house", " vacant houses") + ", the lines go from " + IFTE(dwE < -30, "below 0", @F2(30 + dwE, 1)) + " to " + @F2(30 + dwF, 1) + " burglaries.";
  ELSE
    dwQ := "At " + @F2(@At, 0) + IFTE(@At == 1, " vacant house", " vacant houses") + ", the line says " + IFTE(dwE < -30, "below 0", @F2(30 + dwE, 1)) + " burglaries.";
  END;
  TEXTOUT_P(dwQ, G1, 6, 162, 1, @RED, 312);
  // ---- the two sliders ----
  TEXTOUT_P("Scatter (SD): " + @F2(@Sd, 0), G1, 6, 178, 1, @MAG, 152);
  @Knob(12, 140, ROUND(12 + 12.8 * (@Sd - 2), 0), @MAG);
  TEXTOUT_P("Neighborhoods: " + @F2(dwN, 0), G1, 172, 178, 1, @BLK, 144);
  @Knob(172, 307, 127 + 45 * @Ni, @GRAY);
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"Draw", "+30", "Clear", "Slopes", "Help", "Menu"});
END;

// A changed line, scatter, or size starts page 2 again.
@New()
BEGIN
  @Hn := 0;
  @Draw();
END;

// A finger that slides from slX, slY: on the handle (1) it changes the true
// slope, on the plot (2) it moves the red line, and below (3, 4) it moves a
// slider.  The wait has a limit of 20 seconds (TICKS), because a MOUSE
// reading can stay "down" on some hardware.
@Slide(slW, slX, slY)
BEGIN
  LOCAL slM, slM1, slT, slN;
  slT := TICKS;
  REPEAT
    IF slW == 1 THEN
      slN := MAX(-1.5, MIN(1.5, ROUND((89.6 - slY) / 18.8, 1)));
      IF slN <> @Sl THEN @Sl := slN; @New(); END;
    END;
    IF slW == 2 THEN
      slN := MAX(0, MIN(20, ROUND((slX - 26) / 9.5, 0)));
      IF slN <> @At THEN @At := slN; @Draw(); END;
    END;
    IF slW == 3 THEN
      slN := MAX(2, MIN(12, 2 + ROUND((slX - 12) / 12.8, 0)));
      IF slN <> @Sd THEN @Sd := slN; @New(); END;
    END;
    IF slW == 4 THEN
      slN := MAX(1, MIN(4, ROUND((slX - 127) / 45, 0)));
      IF slN <> @Ni THEN @Ni := slN; @New(); END;
    END;
    slM := MOUSE;
    slM1 := slM(1);
    IF SIZE(slM1) > 0 THEN slX := slM1(1); slY := slM1(2); END;
  UNTIL SIZE(slM1) == 0 OR TICKS - slT > 20000;
END;

// ------------------------------------------------------------
// PAGE 2: THE SLOPES OF MANY SAMPLES
// ------------------------------------------------------------

// The width of a bar: the smallest of five widths with which 24 bars hold 4
// standard errors on each side of the true slope.
@Bars()
BEGIN
  LOCAL baE, baL;
  baE := {0.1105, 0.0616, 0.0407, 0.028};
  baL := {0.02, 0.05, 0.1, 0.2, 0.5};
  @Bi := 1;
  WHILE @Bi < 5 AND 24 * baL(@Bi) < 8 * @Sd * baE(@Ni) DO @Bi := @Bi + 1; END;
  @Bw := baL(@Bi);
  @Lo := ROUND(@Sl / @Bw, 0) - 12;
  @H := {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
  @Hs := 0; @Hq := 0; @Hw := 0; @Hp := 0;
END;

// 200 more samples of the size in sight.
@More()
BEGIN
  LOCAL moI, moJ, moN, moF, moA, moB;
  LOCAL moX, moP, moS, moU, moT, moK;
  moN := @Ns(@Ni); moF := moN - 2;
  IF @Hn == 0 THEN @Bars(); END;
  @Busy("Drawing 200 more samples ...");
  FOR moI FROM 1 TO 200 DO
    moA := 0; moB := 0;
    FOR moJ FROM 1 TO moN DO
      moX := 20 * RANDOM - 10;
      moA := moA + moX; moB := moB + moX * moX;
    END;
    moB := (moB - moA * moA / moN) ^ 0.5;
    moP := @Pair();
    moS := @Sl + @Sd * moP(1) / moB;
    // a chi-square number with moF degrees of freedom
    moU := 1;
    FOR moJ FROM 1 TO IP(moF / 2) DO moU := moU * (1 - RANDOM); END;
    moT := 0 - 2 * LN(moU);
    IF moF MOD 2 == 1 THEN moT := moT + moP(2) * moP(2); END;
    IF ABS(moS) * moB > @Tc(@Ni) * @Sd * (moT / moF) ^ 0.5 THEN @Hp := @Hp + 1; END;
    IF moS * @Sl < 0 THEN @Hw := @Hw + 1; END;
    @Hs := @Hs + moS; @Hq := @Hq + (moS - @Sl) * (moS - @Sl);
    moK := MAX(1, MIN(24, FLOOR(moS / @Bw - @Lo) + 1));
    @H(moK) := @H(moK) + 1;
  END;
  @Hn := @Hn + 200;
END;

// The SD of the slopes, from the sums around the true slope.
@Se()
BEGIN
  LOCAL sdM;
  sdM := @Hs / @Hn - @Sl;
  RETURN (MAX(0, @Hq - @Hn * sdM * sdM) / (@Hn - 1)) ^ 0.5;
END;

// Opens page 2, with 200 samples when there are none yet.
@Many()
BEGIN
  IF @Hn == 0 THEN @More(); END;
  @Pg := 2;
END;

@Draw2()
BEGIN
  LOCAL d2I, d2X, d2M, d2C, d2L, d2N;
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("SlopeLab: the slopes of many samples", G1, 6, 2, 2, @BLUE, 312);
  TEXTOUT_P("Each sample of " + @F2(@Ns(@Ni), 0) + " neighborhoods gives a slope of its own.", G1, 6, 19, 1, @ORNG, 312);
  d2M := MAX(@H);
  FOR d2I FROM 1 TO 24 DO
    d2X := 8 + 12 * d2I;
    d2C := @EDGE;
    IF @Sl > 0 AND d2I + @Lo <= 0 THEN d2C := @RED; END;
    IF @Sl < 0 AND d2I + @Lo > 0 THEN d2C := @RED; END;
    IF @H(d2I) > 0 THEN RECT_P(G1, d2X, 138 - MAX(1, ROUND(96 * @H(d2I) / d2M, 0)), d2X + 10, 138, d2C, d2C); END;
  END;
  LINE_P(G1, 18, 139, 310, 139, @GRAY);
  // ---- the scale: a number at every fifth bar ----
  d2L := {1, 2, 1, 0, 1};
  FOR d2I FROM CEILING(@Lo / 5) TO FLOOR((@Lo + 24) / 5) DO
    d2X := 20 + 12 * (5 * d2I - @Lo);
    LINE_P(G1, d2X, 139, d2X, 142, @GRAY);
    IF d2X >= 20 AND d2X <= 300 THEN @Mid(@F2(5 * d2I * @Bw, d2L(@Bi)), d2X, 144, @GRAY); END;
  END;
  IF @Lo <= 0 AND @Lo >= -24 THEN
    d2X := 20 - 12 * @Lo;
    LINE_P(G1, d2X, 36, d2X, 139, @BLK);
  END;
  d2X := ROUND(20 + 12 * (@Sl / @Bw - @Lo), 0);
  LINE_P(G1, d2X, 36, d2X, 139, @GRN); LINE_P(G1, d2X + 1, 36, d2X + 1, 139, @GRN);
  d2N := " of " + @F2(@Hn, 0) + " samples (";
  IF @Sl <> 0 THEN
    TEXTOUT_P("In " + @F2(@Hw, 0) + d2N + @F2(100 * @Hw / @Hn, 1) + "%), the line goes the wrong way.", G1, 6, 158, 1, @RED, 312);
  ELSE
    TEXTOUT_P("The true slope is 0, so every slope here is random variation.", G1, 6, 158, 1, @RED, 312);
  END;
  TEXTOUT_P("In " + @F2(@Hp, 0) + d2N + @F2(100 * @Hp / @Hn, 1) + "%), the test has a p below 0.05.", G1, 6, 171, 1, @BLK, 312);
  TEXTOUT_P("SD of the slopes: " + @F2(@Se(), 2) + ".  This is called the standard error.", G1, 6, 184, 1, @BLUE, 312);
  IF @Sl <> 0 THEN
    TEXTOUT_P("A real study has one sample, so it sees one of these slopes.", G1, 6, 199, 1, @ORNG, 312);
  ELSE
    TEXTOUT_P("Each p below 0.05 is a false alarm here.", G1, 6, 199, 1, @ORNG, 312);
  END;
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"+200", "", "Back", "", "Help", "Menu"});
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
// THE MENU AND THE START
// ------------------------------------------------------------

// Asks for the number of neighborhoods.  Cancel changes nothing.
@Size()
BEGIN
  LOCAL szI;
  szI := 0;
  CHOOSE(szI, "Neighborhoods in a sample", {"5 neighborhoods", "10 neighborhoods", "20 neighborhoods", "40 neighborhoods"});
  @After();
  IF szI > 0 AND szI <> @Ni THEN @Ni := szI; @Hn := 0; END;
  IF @Pg == 2 THEN @Many(); END;
END;

@Menu()
BEGIN
  LOCAL muI;
  muI := 0;
  CHOOSE(muI, "SlopeLab", {"The lines", "The slopes", "Neighborhoods in a sample", "Start again", "Settings", "Help", "Quit"});
  @After();
  IF muI == 1 THEN @Pg := 1; END;
  IF muI == 2 THEN @Many(); END;
  IF muI == 3 THEN @Size(); END;
  IF muI == 4 THEN @Sl := 0.8; @Sd := 8; @Ni := 2; @At := 16; @Pg := 1; @Hn := 0; @Clear(); END;
  IF muI == 5 THEN @Set(); END;
  IF muI == 6 THEN @Help(@Hp0()); END;
  IF muI == 7 THEN RETURN 0; END;
  RETURN 1;
END;

@Init()
BEGIN
  LOCAL inI;
@@COLORS@@  @PLN := #94AFEBh; @BAND := #DCF2E1h; @EDGE := #8CA5E6h; @RIM := #564B57h;
  @Ns := {5, 10, 20, 40};
  @W := {@@W@@};
  @Tc := MAKELIST(STUDENT_ICDF(@Ns(inI) - 2, 0.975), inI, 1, 4);
  @U := MAKELIST(0, inI, 1, 120); @V := MAKELIST(0, inI, 1, 120);
  @Sl := 0.8; @Sd := 8; @Ni := 2; @At := 16; @Pg := 1;
  @Hn := 0; @Hs := 0; @Hq := 0; @Hw := 0; @Hp := 0; @H := {0};
  @Seed := 0;
  @MaxR := 5655383;
  @Start();
  @Clear();
  SP_VALS := {};
END;

// SP_VALS: the last numbers, kept in Home.
@Vals()
BEGIN
  SP_VALS := {@Sl, @Sd, @Ns(@Ni), @M, @Last(), @Hn, IFTE(@Hn > 0, @Hs / MAX(1, @Hn), 0), IFTE(@Hn > 0, @Se(), 0), @Hw, @Hp};
END;

@@WELCOME@@// ------------------------------------------------------------
// MAIN
// ------------------------------------------------------------
EXPORT SlopeLab()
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
    IF mnNew == 1 THEN
      @Vals();
      IF @Pg == 1 THEN @Draw(); ELSE @Draw2(); END;
    END;
    mnNew := 0;
    REPEAT
      mnK := GETKEY;
      mnM := MOUSE;
      mnM1 := mnM(1);                  // the first finger, if any
    UNTIL mnK > -1 OR SIZE(mnM1) > 0;
    // mnAct: 1 to 6 the soft keys; on page 1 a finger drags the end of the
    // true line, the red line, or a slider
    mnAct := 0;
    IF SIZE(mnM1) > 0 THEN
      mnX := mnM1(1); mnY := mnM1(2);
      IF mnY >= 218 THEN
        @Drain();
        // the soft-key strip: six 53-px slots, left to right
        mnAct := MIN(6, IP(mnX / 53.4) + 1);
      ELSE
        mnS := 0;
        IF @Pg == 1 THEN
          IF mnY >= 176 THEN
            mnS := IFTE(mnX < 156, 3, 4);
          ELSE
            IF mnY >= 30 AND mnY <= 158 THEN mnS := IFTE(mnX >= 207, IFTE(mnX <= 234, 1, 0), 2); END;
          END;
        END;
        IF mnS > 0 THEN @Slide(mnS, mnX, mnY); mnNew := 1; ELSE @Drain(); END;
      END;
    ELSE
      // the keys
      IF mnK == 4 THEN                                     // Esc = back to the lines, or quit
        IF @Pg == 2 THEN @Pg := 1; mnNew := 1; ELSE mnGo := 0; END;
      END;
      IF mnK == 30 THEN mnAct := 6; END;                   // Enter = Menu
      IF @Pg == 1 THEN
        IF mnK == 2 OR mnK == 12 THEN                      // up and down: the true slope
          @Sl := MAX(-1.5, MIN(1.5, ROUND(@Sl + IFTE(mnK == 2, 0.1, -0.1), 1)));
          @Hn := 0; mnNew := 1;
        END;
        IF mnK == 7 OR mnK == 8 THEN                       // left and right: the red line
          @At := MAX(0, MIN(20, @At + IFTE(mnK == 7, -1, 1)));
          mnNew := 1;
        END;
        IF mnK == 50 OR mnK == 45 THEN                     // + and -: the scatter
          @Sd := MAX(2, MIN(12, @Sd + IFTE(mnK == 50, 1, -1)));
          @Hn := 0; mnNew := 1;
        END;
      END;
    END;
    IF mnAct > 0 THEN mnNew := 1; END;
    IF mnAct == 6 THEN mnGo := @Menu(); END;
    IF mnAct == 5 THEN @Help(@Hp0()); END;
    IF @Pg == 1 THEN
      IF mnAct == 1 THEN @Samp(); END;
      IF mnAct == 2 THEN @All(); END;
      IF mnAct == 3 THEN @Clear(); END;
      IF mnAct == 4 THEN @Many(); END;
    ELSE
      IF mnAct == 1 THEN @More(); END;
      IF mnAct == 3 THEN @Pg := 1; END;
    END;
  END;
  // Hand a summary back as the program's value.  Run from the Program
  // Catalog, the calculator shows it in a box of five lines.
  @Vals();
  mnS := "SlopeLab: the true slope is " + @F2(@Sl, 1) + ", and the last sample's slope is " + @F2(@Last(), 2) + "; see SP_VALS";
  RETURN mnS;
END;
'''
PAIR = '''// Two independent standard normal numbers, by the polar method: no
// sine and no cosine, so the angle setting does not matter.
@Pair()
BEGIN
  LOCAL npU, npV, npS, npF;
  REPEAT
    npU := 2 * RANDOM - 1;
    npV := 2 * RANDOM - 1;
    npS := npU * npU + npV * npV;
  UNTIL npS < 1 AND npS > 0;
  npF := (0 - 2 * LN(npS) / npS) ^ 0.5;
  RETURN {npU * npF, npV * npF};
END;

'''
FRHELP = L.note('@', 'Help: reading the result', ['Each light blue line is the result of one study. All of the studies took their neighborhoods from the same big county, and still their lines differ.',
    'When the lines lie close together, one study can be trusted. When they fan out, one study may be far from the truth, which is the green line.'], 'Tap the screen for more help, or press Esc to go back.')
def build():
    c = CODE
    com = L.common('@', N, len(HELP), (1, 4), 'From 0 to 9,999; 0 gives new samples', 'The seed could not be set on this calculator, so the samples will be new ones.', '  @Clear(); @Hn := 0;\n  IF @Pg == 2 THEN @Many(); END;\n').replace('@Hp()\n', '@Hp0()\n')
    for k, v in (('COLDECL', L.COLDECL), ('HELPERS', L.helpers(T, ('F2', 'TW', 'Mid', 'Rt', 'Busy'))), ('PAIR', PAIR), ('HELP', L.helpcode('@', N, HELP)), ('FRHELP', FRHELP), ('COMMON', com), ('COLORS', L.COLORS),
                 ('W', ',\n    '.join('{' + ', '.join('%.3f' % v for v in r) + '}' for r in W)), ('WELCOME', L.welcome('@', N, WELCOME))):
        assert c.count('@@%s@@' % k) == 1, k; c = c.replace('@@%s@@' % k, v)
    assert '@@' not in c, c[c.index('@@') - 50:c.index('@@') + 50]
    return L.header(N, WHAT, MORE) + c.replace('@', T)
if __name__ == '__main__':
    t = build(); io.open(os.path.join(L.REPO, 'candidates', 'SlopeLab_beta_ver01.txt'), 'w', encoding='utf-8', newline='\n').write(t); print(len(t), 'characters', t.count('\n'), 'lines')
