#!/usr/bin/env python3
"""make_alarmlab.py -- writes AlarmLab_beta_ver02.txt"""
import io, os
import labgen as L
T = 'aw'; N = 'AlarmLab'
WHAT = '''A demonstration for a statistics or a crime analysis course: is this month's crime count unusual?
  A town has some burglaries every month, and the count goes up and down by itself.  When should the chief of police worry?  The student drags a red alarm line up and down on a chart of 36 months.  A low line gives many false alarms, and a high line finds a real rise late.  Two sliders change the average month and the size of a real rise that begins in month 25.  News shows the percent changes from month to month, which make big news out of random variation.  Month finds the probability of one month's count.'''
MORE = '''Run AlarmLab() from the Program Catalog.  The list AW_VALS holds the last numbers, and it stays in Home when the program ends:
|  {the average month, the rise in percent, the alarm line (the
|  smallest count that sounds the alarm), the probability of a false
|  alarm in a month, the probability of an alarm in a month after the
|  rise, the average and the count of the page Month, and the
|  probability on that page}.

THE MODEL
  The count of a month is a Poisson number.  Its average is the average month, and from month 25 on the average is larger by the rise.  Each of the 36 months keeps one random number between 0 and 1, and its count is the smallest k with P(X <= k) at or above that number.  So the same months change smoothly while a slider is dragged.

THE FORMULAS (m is the average)
  The SD of a Poisson count is the square root of m.  The alarm sounds when a count is at or above the line L.  Months are independent, so the average number of months until an alarm is 1 / P(X >= L).
  P(X >= L) is a sum of positive terms from L up, and never 1 minus the other part, so that a small probability keeps its digits.
  THREE SDs: the line is the smallest whole number at or above m + 3 m^0.5, which is the rule of Shewhart.

SOURCES
  Shewhart, W. A. (1931). Economic control of quality of manufactured product. Van Nostrand.
  Wheeler, A. P. (2016). Tables and graphs for monitoring temporal crime trends: Translating theory into practical crime analysis advice. International Journal of Police Science & Management, 18(3), 159-172.

CREDITS: The control chart is Shewhart's (1924), and every large statistics program has one; StatGraphics, NCSS, and JMP IN gave the idea for this demonstration.  It was written new, with none of their code.'''
VER = '02'
NEWS = '''beta ver02 (2 January 2027), after the automatic review of pull request 202: the News page.  When two months in a row had no burglaries, the headline of the second one said that burglars are back.  Now it says that there are still no burglaries.  Also, the pink stripe shows the picked month when that month has no bar, and the first sentence of the chart gives its count of false alarms after the arrow keys or the + and - keys were used, as it did after a finger had moved something.'''
HELP = [
 ('What to do', '@LBLU', [
  ('@BLK', 'Each dot is a month, and its height is the number of burglaries.  In the first 24 months nothing changes in the town.  In month 25, a real rise begins.'),
  ('@RED', '1.  Drag the red line down.  Dots at or above it turn red: the alarm sounds.  Before month 25, these alarms are false.'),
  ('@MAG', '2.  Drag the red line up.  The false alarms go away, but the real rise is found later.'),
  ('@BLUE', '3.  Drag the two sliders.  Is it easier to find a rise in a small town or in a large one?'),
  ('@ORNG', 'Tap the New button for 36 other months.  The up and down arrow keys move the red line, the left and right arrow keys change the average, and the + and − keys change the rise.')]),
 ('Two mistakes', '@WHT', [
  ('@BLK', 'An alarm line can make two mistakes.  It can sound the alarm when nothing has changed.  Or it can stay silent when something has changed.'),
  ('@BLUE', 'No line avoids both.  A lower line finds a rise sooner and gives more false alarms.  A higher line does the opposite.  The two sentences under the chart show this with exact numbers.'),
  ('@MAG', 'A hypothesis test has the same problem.  There the false alarm is called a Type I error, and the rise that is missed is called a Type II error.'),
  ('@GRN', 'In a town with 40 burglaries a month, a line at 3 SDs finds a rise of 50% in about 2 months.  In a town with 2 a month, it takes 30 months, although the rise is just as large.')]),
 ('Three standard deviations', '@WHT', [
  ('@BLK', 'Walter Shewhart worked for the company that made telephones for the Bell System.  In 1924 he drew the first chart of this kind, to see when a machine in a factory needed repair.'),
  ('@BLUE', 'He put the line 3 standard deviations (SDs) above the average.  It is called a control chart.  The button 3 SDs puts the red line there.'),
  ('@MAG', 'For counts of rare events, the SD is about the square root of the average.  An average of 16 burglaries has an SD of 4, so a month with 20 is only 1 SD above the average.'),
  ('@GRN', 'A control chart also has a line below the average.  A month under it says that something got better.')]),
 ('The news', '@WHT', [
  ('@BLK', 'Newspapers like percents: burglaries up 60% in one month!  The News page shows the change of every month from the month before.'),
  ('@BLUE', 'When the counts are small, large percents are common.  From 5 to 8 is a rise of 60%, and it can be random variation and nothing else.  From 0, no percent can be worked out, so a month that follows a month with no burglaries has no bar.'),
  ('@MAG', 'There is a second trap.  A rise of 100% and then a fall of 50% brings the count back to where it was, but the two percents look different.'),
  ('@GRN', 'A better way is to compare this month with the average of many months, and to ask how often a count this large comes by itself.  Wheeler (2016) gives this advice to crime analysts.')]),
 ('Real towns', '@WHT', [
  ('@BLK', 'In this program, one month tells nothing about the next one, and every month has the same average.  Real towns are less simple.'),
  ('@BLUE', 'Crime has seasons.  Compare this July with other Julys, and not with January.'),
  ('@MAG', 'One burglar can break into ten houses in a week.  Because of this, real counts often vary more than the square root says, and a line at 3 SDs gives more false alarms than the program tells you.'),
  ('@ORNG', 'People also report more in some months than in others, and a new way of counting looks like a change in crime.'),
  ('@GRN', 'SeriesLab shows how to judge a change that began at a known time, and RateLab compares towns of different size.')]),
 ('One month, Settings, and sources', '@WHT', [
  ('@BLK', 'The Month page asks about one month.  Drag the red line to its count, or tap Type and type your own town\'s average and its count.'),
  ('@BLUE', 'Choose Settings in the menu, and type a seed above 0, and the months are the same ones every time.'),
  ('@GRN', 'When the program ends, the list AW_VALS in Home holds the average, the rise, the alarm line, the two probabilities of an alarm in a month, and the numbers of the Month page.'),
  ('@GRAY', 'Shewhart, W. A. (1931). Economic control of quality of manufactured product. Van Nostrand.'),
  ('@GRAY', 'Wheeler, A. P. (2016). Tables and graphs for monitoring temporal crime trends. International Journal of Police Science & Management, 18(3), 159-172.')]),
]
WELCOME = [
 (2, '@BLK', 'This town has about 12 burglaries in a month. This month it had 19. Should the chief of police worry?'),
 (2, '@BLK', 'Drag the red alarm line up and down with your finger or the mouse, and watch the two numbers under the chart.'),
 (1, '@MAG', 'The News button shows why a headline such as "up 60%!" can be nothing.  The Month button finds how often a count comes by itself.'),
 (1, '@GRN', 'The town and its burglaries are made up.'),
]
CODE = r'''EXPORT AW_VALS;

// ---- the average month, the rise in percent, the place of the alarm line
//      in SDs above the average, and as a count ----
LOCAL @Av, @Ri, @Sg3, @L;
// ---- a random number for each of the 36 months, the months in the order
//      of these numbers (1 to 24, and then 25 to 36), and the counts ----
LOCAL @R, @Od, @Y;
// ---- the top of the chart, the two probabilities of an alarm, and was
//      anything moved yet ----
LOCAL @Top, @P0, @P1, @Mv;
// ---- the page in sight (1 chart, 2 news, 3 month), the month that is
//      picked on page 2, the average and the count of page 3, its bars,
//      how many of them, and its probability ----
LOCAL @Pg, @Pk, @Ma, @Mk, @Mb, @Mx;
LOCAL @Mp, @Mw;
LOCAL @Seed, @SdOK, @NMax;
// ---- the place of the last tap ----
LOCAL @TX, @TY;
@@COLDECL@@LOCAL @WARM, @PINK, @EDGE, @SOFT;

@@HELPERS@@// ------------------------------------------------------------
// THE MONTHS
// ------------------------------------------------------------

// P(X >= ulK) for a Poisson number with the average ulM, as a sum of
// positive terms.
@Up(ulM, ulK)
BEGIN
  LOCAL ulT, ulS, ulI;
  IF ulK <= 0 THEN RETURN 1; END;
  ulT := EXP(0 - ulM);
  IF ulK > ulM THEN
    FOR ulI FROM 1 TO ulK DO ulT := ulT * ulM / ulI; END;
    ulS := 0; ulI := ulK;
    REPEAT
      ulS := ulS + ulT; ulI := ulI + 1; ulT := ulT * ulM / ulI;
    UNTIL ulT < ulS * 0.00000000001;
    RETURN MIN(1, ulS);
  END;
  // ---- below the average the other part is not small ----
  ulS := ulT;
  FOR ulI FROM 1 TO ulK - 1 DO ulT := ulT * ulM / ulI; ulS := ulS + ulT; END;
  RETURN MAX(0, 1 - ulS);
END;

// The counts of the months scA to scB for the average scM: the months are
// taken in the order of their random numbers, so one walk up the Poisson
// probabilities is enough.
@Walk(scA, scB, scM)
BEGIN
  LOCAL scI, scK, scT, scC, scP;
  scK := 0; scT := EXP(0 - scM); scC := scT;
  FOR scI FROM scA TO scB DO
    scP := @Od(scI);
    WHILE scC < @R(scP) AND scK < 400 DO scK := scK + 1; scT := scT * scM / scK; scC := scC + scT; END;
    @Y(scP) := scK;
  END;
END;

// The alarm line as a count, the top of the chart, and the two
// probabilities.
@Line()
BEGIN
  LOCAL lnT;
  lnT := @Av * (1 + @Ri / 100);
  @Top := lnT + 4.6 * lnT ^ 0.5 + 1;
  @L := CEILING(@Av + @Sg3 * @Av ^ 0.5 - 0.000000001);
  @L := MAX(FLOOR(@Av) + 1, MIN(IP(@Top), @L));
  @P0 := @Up(@Av, @L);
  @P1 := @Up(lnT, @L);
END;

// Everything that depends on the average and the rise.
@Calc()
BEGIN
  @Walk(1, 24, @Av);
  @Walk(25, 36, @Av * (1 + @Ri / 100));
  @Line();
END;

// 36 new months.
@New()
BEGIN
  LOCAL neI, neJ, neT, neA;
  @R := MAKELIST(RANDOM, neI, 1, 36);
  @Od := MAKELIST(neI, neI, 1, 36);
  // ---- put the months of each part in the order of their numbers ----
  FOR neI FROM 2 TO 36 DO
    neT := @Od(neI); neJ := neI - 1; neA := IFTE(neI <= 24, 1, 25);
    WHILE neJ >= neA DO
      IF @R(@Od(neJ)) > @R(neT) THEN @Od(neJ + 1) := @Od(neJ); neJ := neJ - 1; ELSE @Od(neJ + 1) := neT; neA := 99; END;
    END;
    IF neA < 99 THEN @Od(neJ + 1) := neT; END;
  END;
  @Y := MAKELIST(0, neI, 1, 36);
  @Pk := 0;
  @Calc();
END;

// ------------------------------------------------------------
// PAGE 1: THE CHART
// ------------------------------------------------------------

// A slider from siA to siB at y = 204, with its knob at siX.
@Knob(siA, siB, siX, siC)
BEGIN
  RECT_P(G1, siA, 203, siB, 205, @GRID, @GRID);
  RECT_P(G1, siX - 5, 197, siX + 5, 211, @WHT, siC);
  LINE_P(G1, siX, 200, siX, 208, @WHT);
END;

// The average number of months until an alarm, for its probability in each
// month: "6.4 months", "27 months (2.2 years)", "1,492 years".
@Wait(waP)
BEGIN
  LOCAL waN;
  IF waP < 0.000001 THEN RETURN "over 80,000 years"; END;
  waN := 1 / waP;
  IF waN >= 1200 THEN RETURN @F2(waN / 12, 0) + " years"; END;
  IF waN >= 23.95 THEN RETURN @F2(waN, 0) + " months (" + @F2(waN / 12, 1) + " years)"; END;
  RETURN @F2(waN, IFTE(waN < 9.95, 1, 0)) + IFTE(waN < 1.05, " month", " months");
END;

// What the alarms on the chart are.
@Tell()
BEGIN
  LOCAL teI, teF, teR, teS;
  teF := 0; teR := 0;
  FOR teI FROM 1 TO 36 DO
    IF @Y(teI) >= @L THEN
      IF teI <= 24 OR @Ri == 0 THEN teF := teF + 1; ELSE IF teR == 0 THEN teR := teI; END; END;
    END;
  END;
  teS := "In this chart: " + @F2(teF, 0) + " false " + IFTE(teF == 1, "alarm", "alarms");
  IF @Ri == 0 THEN RETURN teS + ", and no real rise."; END;
  IF teR == 0 THEN RETURN teS + ", and the rise is not found."; END;
  RETURN teS + ", and the rise is found in month " + @F2(teR, 0) + ".";
END;

@Draw()
BEGIN
  LOCAL dwI, dwX, dwY, dwS, dwT, dwO;
  LOCAL dwC;
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("AlarmLab: is this month unusual?", G1, 6, 2, 2, @BLUE, 312);
  TEXTOUT_P(IFTE(@Mv == 1, @Tell(), "Drag the red line.  When should the chief of police worry?"), G1, 6, 19, 1, @ORNG, 312);
  IF @Ri > 0 THEN RECT_P(G1, 218, 34, 312, 127, @WARM, @WARM); END;
  // ---- the scale: a step of 1, 2, 5, 10, 20, or 50 ----
  dwS := 94 / @Top;
  dwT := 1;
  WHILE @Top / dwT > 6 DO dwT := dwT * IFTE(INSTRING("25", LEFT(STRING(dwT, 2, 0), 1)) == 1, 2.5, 2); END;
  FOR dwI FROM 0 TO IP(@Top / dwT) DO
    dwY := ROUND(128 - dwS * dwI * dwT, 0);
    LINE_P(G1, 24, dwY, 312, dwY, IFTE(dwI == 0, @GRAY, @GRID));
    @Rt(@F2(dwI * dwT, 0), 21, dwY - 6, @GRAY);
  END;
  TEXTOUT_P("burglaries", G1, 27, 34, 1, @GRAY, 60);
  @Mid("no real change", IFTE(@Ri > 0, 150, 190), 34, @BLUE);
  IF @Ri > 0 THEN @Mid("a real rise", 265, 34, @ORNG); END;
  // ---- the average, in green ----
  dwY := ROUND(128 - dwS * @Av, 0);
  FOR dwI FROM 24 TO 304 STEP 10 DO LINE_P(G1, dwI, dwY, dwI + 5, dwY, @GRN); END;
  // ---- the months ----
  FOR dwI FROM 1 TO 36 DO
    dwX := 20 + 8 * dwI; dwY := ROUND(128 - dwS * @Y(dwI), 0);
    IF dwI > 1 THEN LINE_P(G1, dwX - 8, dwO, dwX, dwY, @EDGE); END;
    dwO := dwY;
  END;
  FOR dwI FROM 1 TO 36 DO
    dwX := 20 + 8 * dwI; dwY := MAX(35, ROUND(128 - dwS * @Y(dwI), 0));
    IF @Y(dwI) >= @L THEN
      RECT_P(G1, dwX - 3, dwY - 3, dwX + 3, dwY + 3, @RED, @RED);
    ELSE
      RECT_P(G1, dwX - 2, dwY - 2, dwX + 2, dwY + 2, @BLUE, @BLUE);
    END;
  END;
  FOR dwI FROM 1 TO 4 DO dwC := {1, 12, 24, 36}; @Mid(@F2(dwC(dwI), 0), 20 + 8 * dwC(dwI), 130, @GRAY); END;
  TEXTOUT_P("month", G1, 252, 130, 1, @GRAY, 40);
  // ---- the alarm line, half a step under the count that sounds it ----
  dwY := ROUND(128 - dwS * (@L - 0.5), 0);
  LINE_P(G1, 24, dwY, 312, dwY, @RED); LINE_P(G1, 24, dwY + 1, 312, dwY + 1, @RED);
  RECT_P(G1, 313, dwY - 4, 319, dwY + 5, @RED, @RED);
  // ---- what the line does ----
  TEXTOUT_P("The alarm comes at " + @F2(@L, 0) + " or more, " + @F2((@L - @Av) / @Av ^ 0.5, 1) + " SDs above the average of " + @F2(@Av, 0) + ".", G1, 6, 143, 1, @RED, 312);
  TEXTOUT_P("If nothing changes: a false alarm every " + @Wait(@P0) + ".", G1, 6, 155, 1, @BLUE, 312);
  IF @Ri > 0 THEN
    TEXTOUT_P("A real rise of " + @F2(@Ri, 0) + "% is found after about " + @Wait(@P1) + ".", G1, 6, 167, 1, @MAG, 312);
  ELSE
    TEXTOUT_P("There is no real rise now.  Drag the right slider for one.", G1, 6, 167, 1, @MAG, 312);
  END;
  // ---- the two sliders ----
  TEXTOUT_P("Average month: " + @F2(@Av, 0), G1, 6, 182, 1, @BLK, 150);
  @Knob(12, 140, ROUND(12 + 128 * (@Av - 2) / 38, 0), @GRN);
  TEXTOUT_P("Real rise from month 25: " + @F2(@Ri, 0) + "%", G1, 168, 182, 1, @MAG, 150);
  @Knob(174, 304, 174 + 13 * @Ri / 10, @MAG);
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"New", "3 SDs", "News", "Month", "Help", "Menu"});
END;

// ------------------------------------------------------------
// PAGE 2: THE HEADLINE
// ------------------------------------------------------------

// The change of month pcI from the month before, in percent; 9999 when the
// month before had no burglary.
@Chg(pcI)
BEGIN
  IF @Y(pcI - 1) == 0 THEN RETURN 9999; END;
  RETURN 100 * (@Y(pcI) - @Y(pcI - 1)) / @Y(pcI - 1);
END;

// Picks the month with the largest rise in percent.
@Big()
BEGIN
  LOCAL bgI, bgM;
  bgM := -101; @Pk := 2;
  FOR bgI FROM 2 TO 36 DO
    IF @Chg(bgI) > bgM AND @Chg(bgI) < 9999 THEN bgM := @Chg(bgI); @Pk := bgI; END;
  END;
END;

@Draw2()
BEGIN
  LOCAL d2I, d2X, d2Y, d2C, d2N, d2S;
  LOCAL d2B, d2A;
  IF @Pk == 0 THEN @Big(); END;
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("AlarmLab: the news", G1, 6, 2, 2, @BLUE, 312);
  TEXTOUT_P("Each bar compares a month with the month before.  Tap a bar.", G1, 6, 19, 1, @ORNG, 312);
  // ---- the bars: 100% is 40 pixels, and a rise over 130% is cut ----
  @Rt("100%", 31, 42, @GRAY); @Rt("0%", 31, 82, @GRAY); @Rt("−100%", 31, 122, @GRAY);
  LINE_P(G1, 34, 48, 314, 48, @GRID); LINE_P(G1, 34, 128, 314, 128, @GRID);
  d2N := 0; d2B := 0;
  FOR d2I FROM 2 TO 36 DO
    d2X := 20 + 8 * d2I; d2C := @Chg(d2I);
    IF d2I == @Pk THEN RECT_P(G1, d2X - 4, 35, d2X + 4, 129, @PINK, @PINK); END;
    IF d2C < 9999 THEN
      d2B := d2B + 1;
      IF d2C >= 25 THEN d2N := d2N + 1; END;
      d2Y := ROUND(88 - 0.4 * MIN(130, d2C), 0);
      IF d2C > 0 THEN RECT_P(G1, d2X - 2, d2Y, d2X + 2, 88, @MAG, @MAG); END;
      IF d2C < 0 THEN RECT_P(G1, d2X - 2, 88, d2X + 2, d2Y, @BLUE, @BLUE); END;
    END;
  END;
  LINE_P(G1, 34, 88, 314, 88, @GRAY);
  // ---- the headline of the picked month ----
  d2C := @Chg(@Pk);
  RECT_P(G1, 20, 136, 300, 158, @BLK, #F5F2E6h);
  IF d2C == 9999 THEN
    d2S := IFTE(@Y(@Pk) == 0, "STILL NO BURGLARIES!", "BURGLARS ARE BACK!");
  ELSE
    d2S := "BURGLARIES " + IFTE(d2C > 0, "UP ", "DOWN ") + @F2(ABS(d2C), 0) + "%!";
  END;
  IF d2C == 0 THEN d2S := "NO NEWS TODAY"; END;
  TEXTOUT_P(d2S, G1, 30, 139, 3, @BLK, 264);
  d2A := @Av * IFTE(@Pk >= 25, 1 + @Ri / 100, 1);
  TEXTOUT_P("Month " + @F2(@Pk, 0) + " had " + @F2(@Y(@Pk), 0) + ", and month " + @F2(@Pk - 1, 0) + " had " + @F2(@Y(@Pk - 1), 0) + ".  The average is " + @F2(d2A, IFTE(d2A == IP(d2A), 0, 1)) + IFTE(@Pk >= 25 AND @Ri > 0, " now.", "."), G1, 6, 164, 1, @BLK, 312);
  IF @Pk == 25 AND @Ri > 0 THEN
    TEXTOUT_P("The real rise began in this month.", G1, 6, 177, 1, @MAG, 312);
  ELSE
    TEXTOUT_P("Nothing had changed in the town.  This is random variation.", G1, 6, 177, 1, @MAG, 312);
  END;
  TEXTOUT_P("In " + @F2(d2N, 0) + " of these " + @F2(d2B, 0) + " months, the count went up by 25% or more.", G1, 6, 190, 1, @RED, 312);
  TEXTOUT_P("Small counts make large percents.", G1, 6, 203, 1, @GRN, 312);
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"New", "Largest", "Back", "", "Help", "Menu"});
END;

// ------------------------------------------------------------
// PAGE 3: ONE MONTH
// ------------------------------------------------------------

// The Poisson probabilities for the average of page 3, from 0 up.
@Bars()
BEGIN
  LOCAL baI, baT;
  @Mx := CEILING(@Ma + 5 * @Ma ^ 0.5 + 2);
  @Mb := MAKELIST(0, baI, 1, @Mx + 1);
  baT := EXP(0 - @Ma);
  @Mb(1) := baT;
  FOR baI FROM 1 TO @Mx DO baT := baT * @Ma / baI; @Mb(baI + 1) := baT; END;
  @Mw := 290 / (@Mx + 1);
END;

// The probability of the count of page 3 or more, or of it or fewer when
// it is below the average.
@Prob()
BEGIN
  LOCAL prI, prS;
  IF @Mk >= @Ma THEN @Mp := @Up(@Ma, @Mk); RETURN 1; END;
  prS := 0;
  FOR prI FROM 1 TO @Mk + 1 DO prS := prS + @Mb(prI); END;
  @Mp := prS;
  RETURN 0;
END;

@Draw3()
BEGIN
  LOCAL d3I, d3X, d3W, d3M, d3C, d3H;
  LOCAL d3S, d3T;
  d3H := @Prob();
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("AlarmLab: one month", G1, 6, 2, 2, @BLUE, 312);
  TEXTOUT_P("Drag the red line to a count.  How often does it come by itself?", G1, 6, 19, 1, @ORNG, 312);
  d3M := MAX(@Mb);
  d3W := MAX(0, IP(@Mw) - 2);
  FOR d3I FROM 0 TO @Mx DO
    d3X := ROUND(16 + @Mw * d3I, 0);
    d3C := @EDGE;
    IF d3H == 1 AND d3I >= @Mk THEN d3C := @RED; END;
    IF d3H == 0 AND d3I <= @Mk THEN d3C := @RED; END;
    RECT_P(G1, d3X, 134 - MAX(1, ROUND(96 * @Mb(d3I + 1) / d3M, 0)), d3X + d3W, 134, d3C, d3C);
  END;
  LINE_P(G1, 12, 135, 312, 135, @GRAY);
  // ---- the scale ----
  d3T := 1;
  WHILE @Mx / d3T > 8 DO d3T := d3T * IFTE(INSTRING("25", LEFT(STRING(d3T, 2, 0), 1)) == 1, 2.5, 2); END;
  FOR d3I FROM 0 TO IP(@Mx / d3T) DO
    d3X := ROUND(16 + @Mw * d3I * d3T + d3W / 2, 0);
    LINE_P(G1, d3X, 135, d3X, 138, @GRAY);
    IF d3X < 304 THEN @Mid(@F2(d3I * d3T, 0), d3X, 140, @GRAY); END;
  END;
  // ---- the average in green, and the count in red ----
  d3X := ROUND(16 + @Mw * @Ma + d3W / 2, 0);
  LINE_P(G1, d3X, 34, d3X, 134, @GRN);
  d3X := ROUND(16 + @Mw * @Mk + d3W / 2, 0);
  LINE_P(G1, d3X, 34, d3X, 134, @RED);
  FILLPOLY_P(G1, {{d3X - 5, 33}, {d3X + 5, 33}, {d3X, 41}}, @RED);
  // ---- the answer in words ----
  TEXTOUT_P("Average (green): " + @F2(@Ma, IFTE(FP(@Ma) == 0, 0, 1)) + ".  This month (red): " + @F2(@Mk, 0) + ".", G1, 6, 154, 2, @BLK, 312);
  d3S := IFTE(d3H == 1, " or more", " or fewer");
  IF @Mk == 0 THEN d3S := ""; END;
  TEXTOUT_P("A count of " + @F2(@Mk, 0) + d3S + " comes in " + @Pct(@Mp) + " of all months.", G1, 6, 173, 1, @RED, 312);
  IF @Mp < 0.000001 THEN
    TEXTOUT_P("That is less than one month in 1,000,000.", G1, 6, 186, 1, @RED, 312);
  ELSE
    TEXTOUT_P("That is about one month in " + @F2(1 / @Mp, IFTE(@Mp > 0.1, 1, 0)) + ".", G1, 6, 186, 1, @RED, 312);
  END;
  IF @Mp > 0.05 THEN
    d3S := "Such a month is nothing unusual.";
  ELSE
    IF @Mp > 0.0027 THEN d3S := "This is not common.  Look at the next month, too."; ELSE d3S := "This is rare.  Something may have changed."; END;
  END;
  TEXTOUT_P(d3S, G1, 6, 201, 1, @GRN, 312);
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"Type", "", "Back", "", "Help", "Menu"});
END;

// The page in sight.
@Show()
BEGIN
  IF @Pg == 1 THEN @Draw(); END;
  IF @Pg == 2 THEN @Draw2(); END;
  IF @Pg == 3 THEN @Draw3(); END;
END;

// Opens page 3 with the average of the chart and the count 19 for 12.
@Go3()
BEGIN
  @Pg := 3;
  IF @Ma == 0 THEN
    @Ma := @Av; @Mk := CEILING(@Av + 2 * @Av ^ 0.5);
    @Bars();
  END;
END;

// Type a town's average and the count of one month.  Cancel changes
// nothing.
@Type()
BEGIN
  LOCAL tyA, tyK, tyGo, tyOK;
  tyA := @Ma; tyK := @Mk;
  tyGo := 0;
  WHILE tyGo == 0 DO
    tyOK := INPUT({{tyA,[0]}, {tyK,[0]}}, "One month", {"Average:", "This month:"},
      {"Average count in a month, from 0.5 to 60", "Count of this month, a whole number from 0"});
    @After();
    IF tyOK == 0 THEN RETURN 0; END;
    IF tyA < 0.5 OR tyA > 60 THEN
      @Msg("The average must be from 0.5 to 60, so nothing was changed.");
    ELSE
      tyA := ROUND(tyA, 1);
      IF tyK < 0 OR FP(tyK) <> 0 OR tyK > CEILING(tyA + 5 * tyA ^ 0.5 + 2) THEN
        @Msg("The count of this month must be a whole number from 0 to " + @F2(CEILING(tyA + 5 * tyA ^ 0.5 + 2), 0) + " for this average, so nothing was changed.");
      ELSE
        tyGo := 1;
      END;
    END;
  END;
  @Ma := tyA; @Mk := tyK;
  @Bars();
  RETURN 1;
END;

// A finger that slides from slX, slY: 1 the alarm line, 2 and 3 the two
// sliders of page 1, 4 the bars of page 2, 5 the count of page 3.  The wait
// has a limit of 20 seconds (TICKS), because a MOUSE reading can stay
// "down" on some hardware.
@Slide(slW, slX, slY)
BEGIN
  LOCAL slM, slM1, slT, slN;
  slT := TICKS;
  REPEAT
    IF slW == 1 THEN
      slN := MAX(FLOOR(@Av) + 1, MIN(IP(@Top), ROUND((128 - slY) * @Top / 94 + 0.5, 0)));
      IF slN <> @L THEN @Sg3 := (slN - @Av) / @Av ^ 0.5; @Mv := 1; @Line(); @Draw(); END;
    END;
    IF slW == 2 THEN
      slN := MAX(2, MIN(40, 2 + ROUND((slX - 12) * 38 / 128, 0)));
      IF slN <> @Av THEN @Av := slN; @Mv := 1; @Calc(); @Draw(); END;
    END;
    IF slW == 3 THEN
      slN := MAX(0, MIN(100, 10 * ROUND((slX - 174) / 13, 0)));
      IF slN <> @Ri THEN @Ri := slN; @Mv := 1; @Calc(); @Draw(); END;
    END;
    IF slW == 4 THEN
      slN := MAX(2, MIN(36, ROUND((slX - 20) / 8, 0)));
      IF slN <> @Pk THEN @Pk := slN; @Draw2(); END;
    END;
    IF slW == 5 THEN
      slN := MAX(0, MIN(@Mx, IP((slX - 15) / @Mw)));
      IF slN <> @Mk THEN @Mk := slN; @Draw3(); END;
    END;
    slM := MOUSE;
    slM1 := slM(1);
    IF SIZE(slM1) > 0 THEN slX := slM1(1); slY := slM1(2); END;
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
// THE MENU AND THE START
// ------------------------------------------------------------

@Menu()
BEGIN
  LOCAL muI;
  muI := 0;
  CHOOSE(muI, "AlarmLab", {"The chart", "The news", "One month", "New months", "The line at 3 SDs", "Settings", "Help", "Quit"});
  @After();
  IF muI == 1 THEN @Pg := 1; END;
  IF muI == 2 THEN @Pg := 2; END;
  IF muI == 3 THEN @Go3(); END;
  IF muI == 4 THEN @New(); IF @Pg == 3 THEN @Pg := 1; END; END;
  IF muI == 5 THEN @Sg3 := 3; @Line(); @Pg := 1; END;
  IF muI == 6 THEN @Set(); END;
  IF muI == 7 THEN @Help(@Hp()); END;
  IF muI == 8 THEN RETURN 0; END;
  RETURN 1;
END;

@Init()
BEGIN
@@COLORS@@  @WARM := #FFF3E0h; @PINK := #FFD2D2h; @EDGE := #A0B4E6h; @SOFT := #2286ADh;
  @Av := 12; @Ri := 50; @Sg3 := 2; @Pg := 1; @Mv := 0;
  @Ma := 0; @Mk := 0; @Mp := 0; @Seed := 0;
  @NMax := 2262701;
  @Start();
  @New();
  AW_VALS := {};
END;

// AW_VALS: the last numbers, kept in Home.
@Vals()
BEGIN
  AW_VALS := {@Av, @Ri, @L, @P0, @P1, @Ma, @Mk, @Mp};
END;

@@WELCOME@@// ------------------------------------------------------------
// MAIN
// ------------------------------------------------------------
EXPORT AlarmLab()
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
    IF mnNew == 1 THEN @Show(); @Vals(); END;
    mnNew := 0;
    REPEAT
      mnK := GETKEY;
      mnM := MOUSE;
      mnM1 := mnM(1);                  // the first finger, if any
    UNTIL mnK > -1 OR SIZE(mnM1) > 0;
    // mnAct: 1 to 6 the soft keys; a finger on a page drags what is there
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
          IF mnY >= 180 THEN mnS := IFTE(mnX < 157, 2, 3); ELSE IF mnY >= 28 AND mnY <= 138 THEN mnS := 1; END; END;
        ELSE
          IF mnY >= 28 AND mnY <= 150 THEN mnS := IFTE(@Pg == 2, 4, 5); END;
        END;
        IF mnS > 0 THEN @Slide(mnS, mnX, mnY); mnNew := 1; ELSE @Drain(); END;
      END;
    ELSE
      // the keys
      IF mnK == 4 THEN                                     // Esc = back to the chart, or quit
        IF @Pg > 1 THEN @Pg := 1; mnNew := 1; ELSE mnGo := 0; END;
      END;
      IF mnK == 30 THEN mnAct := 6; END;                   // Enter = Menu
      IF @Pg == 1 THEN
        IF mnK == 2 OR mnK == 12 THEN                      // up and down: the alarm line
          mnS := MAX(FLOOR(@Av) + 1, MIN(IP(@Top), @L + IFTE(mnK == 2, 1, -1)));
          @Sg3 := (mnS - @Av) / @Av ^ 0.5; @Line(); @Mv := 1; mnNew := 1;
        END;
        IF mnK == 7 OR mnK == 8 THEN                       // left and right: the average
          @Av := MAX(2, MIN(40, @Av + IFTE(mnK == 7, -1, 1))); @Calc(); @Mv := 1; mnNew := 1;
        END;
        IF mnK == 50 OR mnK == 45 THEN                     // + and -: the rise
          @Ri := MAX(0, MIN(100, @Ri + IFTE(mnK == 50, 10, -10))); @Calc(); @Mv := 1; mnNew := 1;
        END;
      END;
      IF @Pg == 2 AND (mnK == 7 OR mnK == 8) THEN          // left and right: the month
        @Pk := MAX(2, MIN(36, @Pk + IFTE(mnK == 7, -1, 1))); mnNew := 1;
      END;
      IF @Pg == 3 AND (mnK == 7 OR mnK == 8) THEN          // left and right: the count
        @Mk := MAX(0, MIN(@Mx, @Mk + IFTE(mnK == 7, -1, 1))); mnNew := 1;
      END;
    END;
    IF mnAct > 0 THEN mnNew := 1; END;
    IF mnAct == 6 THEN mnGo := @Menu(); END;
    IF mnAct == 5 THEN @Help(@Hp()); END;
    IF @Pg == 1 THEN
      IF mnAct == 1 THEN @New(); END;
      IF mnAct == 2 THEN @Sg3 := 3; @Line(); @Mv := 1; END;
      IF mnAct == 3 THEN @Pg := 2; END;
      IF mnAct == 4 THEN @Go3(); END;
    ELSE
      IF @Pg == 2 THEN
        IF mnAct == 1 THEN @New(); END;
        IF mnAct == 2 THEN @Big(); END;
      ELSE
        IF mnAct == 1 THEN @Type(); END;
      END;
      IF mnAct == 3 THEN @Pg := 1; END;
    END;
  END;
  // Hand a summary back as the program's value.  Run from the Program
  // Catalog, the calculator shows it in a box of five lines.
  @Vals();
  mnS := "AlarmLab: average " + @F2(@Av, 0) + ", alarm at " + @F2(@L, 0) + ": a false alarm every " + @Wait(@P0) + "; see AW_VALS";
  RETURN mnS;
END;
'''
FRHELP = L.note('@', 'Help: reading the result', ['The count of a month goes up and down although nothing changes in the town. Most months are near the average, and a few are far from it.',
    'The red line decides which months count as unusual. A month far above the average is worth a look, but even then it may be random variation.'], 'Tap the screen for more help, or press Esc to go back.')
def build():
    c = CODE
    com = L.common('@', N, len(HELP), (1, 4, 6), 'From 0 to 9,999; 0 gives new months', 'The seed could not be set on this calculator, so the months will be new ones.', '  @New();\n')
    for k, v in (('COLDECL', L.COLDECL), ('HELPERS', L.helpers(T, ('F2', 'TW', 'Mid', 'Rt', 'Pct'))), ('HELP', L.helpcode('@', N, HELP)), ('FRHELP', FRHELP), ('COMMON', com), ('COLORS', L.COLORS),
                 ('WELCOME', L.welcome('@', N, WELCOME, VER))):
        assert c.count('@@%s@@' % k) == 1, k; c = c.replace('@@%s@@' % k, v)
    assert '@@' not in c, c[c.index('@@') - 50:c.index('@@') + 50]
    return L.header(N, WHAT, MORE, VER, NEWS) + c.replace('@', T)
if __name__ == '__main__':
    t = build(); io.open(os.path.join(L.REPO, 'candidates', 'AlarmLab_beta_ver02.txt'), 'w', encoding='utf-8', newline='\n').write(t); print(len(t), 'characters', t.count('\n'), 'lines')
