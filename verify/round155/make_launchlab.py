#!/usr/bin/env python3
"""make_launchlab.py -- writes LaunchLab_beta_ver02.txt. The 23 flights: Dalal, Fowlkes, and Hoadley (1989), Table 1, and the report of the Presidential Commission (1986)."""
import io, os, sys
import labgen as L
T = 'lh'; N = 'LaunchLab'
FL = ["51-C","41-B","61-C","41-C","1","6","51-A","51-D","5","3","2","41-D","9","51-G","7","8","61-A","51-B","51-I","61-B","41-G","51-J","51-F"]
TE = [53,57,58,63,66,67,67,67,68,69,70,70,70,70,72,73,75,75,76,76,78,79,81]
DA = [3,1,1,1,0,0,0,0,0,0,1,1,0,0,0,0,2,0,0,0,0,0,0]
DT = {"1":"April 12, 1981","2":"November 12, 1981","3":"March 22, 1982","5":"November 11, 1982","6":"April 4, 1983","7":"June 18, 1983","8":"August 30, 1983","9":"November 28, 1983","41-B":"February 3, 1984","41-C":"April 6, 1984","41-D":"August 30, 1984","41-G":"October 5, 1984","51-A":"November 8, 1984","51-C":"January 24, 1985","51-D":"April 12, 1985","51-B":"April 29, 1985","51-G":"June 17, 1985","51-F":"July 29, 1985","51-I":"August 27, 1985","51-J":"October 3, 1985","61-A":"October 30, 1985","61-B":"November 26, 1985","61-C":"January 12, 1986"}
assert len(FL) == len(TE) == len(DA) == len(DT) == 23 and TE == sorted(TE) and sum(d > 0 for d in DA) == 7 and sum(t for t, d in zip(TE, DA) if d) == 446
def stack(key):
    seen = {}; o = []
    for i in range(23): k = key(i); o.append(seen.get(k, 0)); seen[k] = o[-1] + 1
    return o
S1 = stack(lambda i: (TE[i], DA[i])); S2 = stack(lambda i: (TE[i], DA[i] > 0))
nl = lambda name, v, per=12: '  @%s := {%s};' % (name, ',\n    '.join(', '.join(map(str, v[i:i + per])) for i in range(0, len(v), per)))
DATA = '\n'.join([nl('T', TE), nl('D', DA), nl('S1', S1), nl('S2', S2), nl('Fl', [L.q(f) for f in FL]), nl('Dt', [L.q(DT[f]) for f in FL], 4)])

WHAT = '''A demonstration for a statistics or a research methods course: does cold weather matter, and what did the left-out flights show?
  On January 28, 1986, the space shuttle Challenger was lost after a launch on a cold morning.  Seven earlier flights had come back with damaged rubber rings, and the people who discussed the cold on the evening before looked at those seven flights only.  The student drags a red line along the temperatures, and two bars compare the flights on its two sides.  With the seven flights alone, every bar is 100%.  Add puts in the 16 flights without damage, and the pattern appears.  Curve fits the probability of damage at each temperature, and a tap leaves a flight out or brings it back.  Shuffle asks whether random variation could have made the pattern.'''
MORE = '''Run LaunchLab() from the Program Catalog.  The list LH_VALS holds the last numbers, and it stays in Home when the program ends:
|  {the red line of the first page, colder flights with damage,
|  colder flights, warmer flights with damage, warmer flights, how many
|  flights are in, the curve's constant at 0 degrees, its slope, the
|  curve's probability at the red line of the second page, how many
|  shuffles, how many of them had a difference as large as the real one}.

THE DATA
  The 23 flights before January 28, 1986, whose boosters were examined: the temperature of the joint at the launch, and how many of the six primary O-rings of the field joints were damaged (erosion or blow-by).  The source is Table 1 of Dalal, Fowlkes, and Hoadley (1989), who took it from the report of the Presidential Commission (1986).  The boosters of a 24th flight, the fourth one, were lost at sea.

THE CURVE
  Logistic regression: the probability of damage at T degrees is 1 / (1 + e^(-(a + b (T - 70)))), and a and b are the values that make the flights that are in most probable (maximum likelihood), found by Newton's method.  The band is the 95% confidence interval of the curve: a + b (T - 70) plus and minus 1.959964 standard errors from the information matrix, turned into probabilities.  When every flight that is in had damage, the curve is flat at 100%.  When no flight without damage was colder than a flight with damage, there is no best slope: the curve gets steeper without an end, and the page shows a step.  When flights of both kinds were at the temperature of the step, the curve there is the proportion of them with damage, which is the limit of the steeper and steeper curves.  When all flights that are in had the same temperature, no slope can be found, and the curve is flat at the proportion with damage.

THE SHUFFLES
  The 7 damaged flights are drawn at random from the 23, and the temperatures stay.  The number for each shuffle is how much colder the 7 flights were, on average, than the other 16.  For the real flights it is 72.125 - 63.714 = 8.4 degrees.  Of all 245,157 ways to draw 7 of the 23 flights, 1,101 give a difference at least this large, which is 0.449%, or 1 in 223.  This number was counted on a PC.

SOURCES
  Presidential Commission on the Space Shuttle Challenger Accident (1986). Report to the President (Vol. 1). Washington, DC.
  Dalal, S. R., Fowlkes, E. B., & Hoadley, B. (1989). Risk analysis of the space shuttle: Pre-Challenger prediction of failure. Journal of the American Statistical Association, 84(408), 945-957.

CREDITS: The data are a classic example, and JMP IN and many textbooks have them.  This program was written new, with none of their code.'''

VER = '02'
NEWS = '''beta ver02 (2 January 2027), after the automatic review of pull request 202: the page of the curve.  A student can leave out flights until flights with damage and flights without damage meet only at one temperature, such as 70 degrees.  The curve said 50% there, whatever the flights said, and the page said that the two kinds do not overlap.  Now the curve says the proportion with damage at that temperature, and the sentence names it.  When every flight that is in was at the same temperature, the curve is flat, because no slope can be found.  Also, the first page no longer speaks of a picked flight that is not on it.'''
HELP = [
 ('What to do', '@LBLU', [
  ('@BLK', 'Each dot is a flight.  The farther right it is, the warmer was the joint of the booster rocket at the launch, in degrees Fahrenheit.  The higher it is, the more of its six rubber rings were damaged.'),
  ('@BLUE', '1.  Drag the red line left and right.  The two bars count the colder flights and the warmer ones.  The magenta part of a bar is the flights with damage.'),
  ('@MAG', '2.  Tap the Add button.  It puts in the 16 flights without damage, which were missing.  Drag the red line again.'),
  ('@GRN', '3.  Tap the Curve button, and drag the red line there.  How probable is damage at 75 degrees, and how probable at 31?'),
  ('@ORNG', 'Tap a dot to read about that flight.  The left and right arrow keys move the red line, and the up and down arrow keys go from flight to flight.')]),
 ('Cases that are left out', '@WHT', [
  ('@BLK', 'A chart of the flights with damage cannot show what caused the damage.  Every flight on it had damage, cold or warm.  The cause can only be seen beside the flights without damage.'),
  ('@BLUE', 'The mistake is easy to make in the study of crime, too.  A student visits 50 houses that were broken into, and 40 of them have no dog.  Does a dog keep burglars away?  Nobody can tell until we know how many of the other houses have no dog.'),
  ('@MAG', 'Interviews with people who went back to prison have the same problem.  What they have in common may be just as common among the people who never went back.'),
  ('@GRN', 'This mistake is called selecting on the outcome.  It is one kind of selection bias.')]),
 ('The curve', '@WHT', [
  ('@BLK', 'The blue curve is the probability of damage at each temperature.  It is found by logistic regression, the usual method when the result of a case is yes or no.'),
  ('@BLUE', 'The pale band is the 95% confidence interval of the curve.  It is wide, because 23 flights are few.'),
  ('@ORNG', 'No flight was colder than 53 degrees.  To the left of that, the curve goes on without any data.  This is called extrapolation, and it is the reason for the very wide band at 31 degrees.'),
  ('@MAG', 'Tap a dot to leave that flight out, and tap the hollow dot to bring it back.  The program fits the curve again each time.  Which flights change the curve the most?'),
  ('@GRN', 'Leave out all the flights without damage, and the curve is flat at 100%: every flight that is left had damage.')]),
 ('Shuffle', '@WHT', [
  ('@BLK', 'The 7 damaged flights were 8.4 degrees colder, on average, than the other 16.  Could random variation have done that?'),
  ('@BLUE', 'If temperature made no difference, then any 7 of the 23 flights could have been the damaged ones.  A shuffle draws 7 of them at random and finds the difference again.'),
  ('@MAG', 'The bars show the differences of all shuffles, and the red ones are at least as large as the real difference.  There are few of them.  Of all the ways to draw 7 flights, 1 in 223 gives such a difference.'),
  ('@GRN', 'This is called a permutation test, and that proportion is its p-value (one-sided, because only colder counts).  It needs no normal curve and no formula.  ResampLab does the same with your own numbers.')]),
 ('What happened', '@LBLU', [
  ('@BLK', 'On January 28, 1986, the space shuttle Challenger broke apart 73 seconds after its launch.  The seven people on board died.  Hot gas had passed a joint of the right booster rocket, which two rubber rings (O-rings) should have sealed.'),
  ('@BLUE', 'The joint was at about 31 degrees Fahrenheit, just below freezing.  The coldest launch before that had been at 53 degrees.'),
  ('@MAG', 'On the evening before, engineers of the company that made the boosters had advised against a launch below 53 degrees.  The people who discussed it looked at the flights with damage and saw no pattern, because rings had been damaged at 53 and also at 75 degrees.  The flights without damage were left out.'),
  ('@GRN', 'The Commission wrote that a careful look at all the flights would have shown that damage goes with cold.  Nobody had done it.')]),
 ('Settings, Home, and sources', '@WHT', [
  ('@BLK', 'Choose Settings in the menu, and type a seed above 0, and the shuffles are the same ones every time.'),
  ('@GRN', 'When the program ends, the list LH_VALS in Home holds the red line, the four counts of the two bars, the flights that are in, the curve, and the shuffles.'),
  ('@GRAY', 'Presidential Commission on the Space Shuttle Challenger Accident. (1986). Report to the President (Vol.~1).'),
  ('@GRAY', 'Dalal, S. R., Fowlkes, E. B., & Hoadley, B. (1989). Risk analysis of the space shuttle: Pre-Challenger prediction of failure. Journal of the American Statistical Association, 84, 945-957.'),
  ('@ORNG', 'The boosters of one more flight, the fourth one, were lost at sea, so nobody knows about its rings.  The Commission used the temperature of the joint, which it worked out from the weather.')]),
]
WELCOME = [
 (2, '@BLK', 'In January 1986, rubber rings in a joint of the space shuttle Challenger failed, and seven people died.'),
 (2, '@BLK', 'Had earlier flights given a warning? Drag the red line with your finger or the mouse, and compare the colder flights with the warmer ones. Then tap Add.'),
 (1, '@MAG', 'The Add button puts in the 16 flights that had been left out.  The Curve button shows how probable damage is at each temperature.  The Shuffle button asks whether random variation could do this.'),
 (1, '@GRN', 'The flights are real (Presidential Commission, 1986).'),
]

CODE = r'''EXPORT LH_VALS;

// ---- the 23 flights from the coldest to the warmest: temperature, damaged
//      rings, how high in a stack of dots on pages 1 and 2, name, date ----
LOCAL @T, @D, @S1, @S2, @Fl, @Dt;
// ---- is a flight in (1) or left out (0), and how many are in ----
LOCAL @In, @Nin;
// ---- the places of the dots: x, y on page 1, y on page 2 ----
LOCAL @X, @Y1, @Y2;
// ---- the page in sight (1 flights, 2 curve, 3 shuffle), the flight that
//      is picked (0: none), the red lines of pages 1 and 2 ----
LOCAL @Pg, @Pk, @Cut, @At;
// ---- the curve: its kind (1 a curve, 2 flat at 100%, 3 flat at 0%, 4 a
//      step down, 5 a step up, 6 flat, because all flights had the same
//      temperature), the constant and the slope for (T - 70) / 10, the
//      information matrix, the place of a step, and the proportion with
//      damage there when flights of both kinds were there (or -1) ----
LOCAL @Kd, @B0, @B1, @I0, @I1, @I2;
LOCAL @Stp, @Mix;
// ---- the curve and the outline of its band as pixels ----
LOCAL @Cx, @Cy, @Bd;
// ---- shuffles: how many in each of 23 bars, how many, how many at least
//      as large as the real difference, the last one, its sum ----
LOCAL @H, @Sn, @Sx, @Sl, @Ss;
LOCAL @Seed, @SdOK, @Lim;
// ---- the place of the last tap ----
LOCAL @TX, @TY;
@@COLDECL@@LOCAL @PALE, @EDGE, @HAZE;

@@HELPERS@@// ------------------------------------------------------------
// THE FLIGHTS
// ------------------------------------------------------------

// The 23 flights (written by the build script), and the places of their
// dots: 30 degrees are at x = 28, and a degree is 5.1 pixels wide.
@Load()
BEGIN
  LOCAL ldI, ldL;
@@DATA@@
  @X := MAKELIST(ROUND(28 + 5.1 * (@T(ldI) - 30), 0), ldI, 1, 23);
  ldL := {112, 84, 62, 42};
  @Y1 := MAKELIST(ldL(@D(ldI) + 1) - 9 * @S1(ldI), ldI, 1, 23);
  @Y2 := MAKELIST(IFTE(@D(ldI) > 0, 45 + 9 * @S2(ldI), 138 - 9 * @S2(ldI)), ldI, 1, 23);
END;

// Puts all flights in (1), or only the seven with damage (0).
@Put(puA)
BEGIN
  LOCAL puI;
  @In := MAKELIST(IFTE(puA == 1 OR @D(puI) > 0, 1, 0), puI, 1, 23);
  @Nin := IFTE(puA == 1, 23, 7);
  @Fit();
END;

// The two sides of the red line of page 1: {colder with damage, colder,
// warmer with damage, warmer}.
@Cnt()
BEGIN
  LOCAL cnI, cnL, cnK;
  cnL := {0, 0, 0, 0};
  FOR cnI FROM 1 TO 23 DO
    IF @In(cnI) == 1 THEN
      cnK := IFTE(@T(cnI) < @Cut, 1, 3);
      cnL(cnK + 1) := cnL(cnK + 1) + 1;
      IF @D(cnI) > 0 THEN cnL(cnK) := cnL(cnK) + 1; END;
    END;
  END;
  RETURN cnL;
END;

// A dot, 9 pixels wide: full (1) or a ring (0).
@Dot(doX, doY, doC, doF)
BEGIN
  FILLPOLY_P(G1, {{doX - 2, doY - 4}, {doX + 2, doY - 4}, {doX + 4, doY - 2}, {doX + 4, doY + 2},
    {doX + 2, doY + 4}, {doX - 2, doY + 4}, {doX - 4, doY + 2}, {doX - 4, doY - 2}}, doC);
  IF doF == 0 THEN RECT_P(G1, doX - 2, doY - 2, doX + 2, doY + 2, @WHT, @WHT); END;
END;

// The dot under a finger at htX, htY on page htP, or 0.
@Hit(htX, htY, htP)
BEGIN
  LOCAL htI, htD, htB, htR;
  htB := 65; htR := 0;
  FOR htI FROM 1 TO 23 DO
    IF htP == 2 OR @In(htI) == 1 THEN
      htD := htY - IFTE(htP == 1, @Y1(htI), @Y2(htI));
      htD := (htX - @X(htI)) * (htX - @X(htI)) + htD * htD;
      IF htD < htB THEN htB := htD; htR := htI; END;
    END;
  END;
  RETURN htR;
END;

// The picked flight as a line of text.
@Who()
BEGIN
  LOCAL whD, whS;
  // ---- the first page speaks only of a flight that is on it ----
  whD := @Pk;
  IF whD > 0 AND @Pg == 1 THEN IF @In(whD) == 0 THEN whD := 0; END; END;
  IF whD == 0 THEN RETURN "Tap a dot to read about that flight."; END;
  whD := @D(@Pk);
  whS := " rings damaged.";
  IF whD == 0 THEN whS := "no ring damaged."; ELSE IF whD == 1 THEN whS := "1 ring damaged."; ELSE whS := @F2(whD, 0) + whS; END; END;
  RETURN "Flight " + @Fl(@Pk) + ", " + @Dt(@Pk) + ": " + @F2(@T(@Pk), 0) + " degrees, " + whS;
END;

// ------------------------------------------------------------
// THE CURVE
// ------------------------------------------------------------

// The probability for the number lgE (the logit), safe at both ends.
@Lg(lgE)
BEGIN
  IF lgE > 400 THEN RETURN 1; END;
  IF lgE < -400 THEN RETURN 0; END;
  RETURN 1 / (1 + EXP(0 - lgE));
END;

// The curve at lvT degrees: {probability, lower limit, upper limit}.
@At3(lvT)
BEGIN
  LOCAL lvU, lvE, lvS;
  IF @Kd == 2 THEN RETURN {1, 1, 1}; END;
  IF @Kd == 3 THEN RETURN {0, 0, 0}; END;
  IF @Kd == 6 THEN RETURN {@Mix, @Mix, @Mix}; END;
  IF @Kd >= 4 THEN
    lvE := IFTE(lvT < @Stp, 1, 0);
    IF @Kd == 5 THEN lvE := 1 - lvE; END;
    IF lvT == @Stp THEN lvE := IFTE(@Mix < 0, 0.5, @Mix); END;
    RETURN {lvE, lvE, lvE};
  END;
  lvU := (lvT - 70) / 10;
  lvE := @B0 + @B1 * lvU;
  lvS := 1.959964 * (MAX(0, @I2 - 2 * lvU * @I1 + lvU * lvU * @I0) / (@I0 * @I2 - @I1 * @I1)) ^ 0.5;
  RETURN {@Lg(lvE), @Lg(lvE - lvS), @Lg(lvE + lvS)};
END;

// The curve and its band as pixels, a point at every second degree for
// the band and at every degree for the curve.
@Pix()
BEGIN
  LOCAL pxI, pxL, pxA, pxB;
  @Cx := MAKELIST(ROUND(22.9 + 5.1 * pxI, 0), pxI, 1, 56);
  @Cy := MAKELIST(0, pxI, 1, 56);
  pxA := {}; pxB := {};
  FOR pxI FROM 1 TO 56 DO
    pxL := @At3(29 + pxI);
    @Cy(pxI) := ROUND(145 - 107 * pxL(1), 0);
    IF @Kd == 1 AND (pxI MOD 2 == 0 OR pxI == 1) THEN
      pxA := CONCAT(pxA, {{22.9 + 5.1 * pxI, 145 - 107 * pxL(2)}});
      pxB := CONCAT({{22.9 + 5.1 * pxI, 145 - 107 * pxL(3)}}, pxB);
    END;
  END;
  @Bd := CONCAT(pxA, pxB);
END;

// Fits the curve to the flights that are in.
@Fit()
BEGIN
  LOCAL ftI, ftS, ftU, ftP, ftW, ftK;
  LOCAL ftA, ftB, ftC, ftD, ftG, ftH;
  LOCAL ftZ;
  // ---- the warmest and the coldest flight of each kind ----
  ftS := 0; ftA := -99; ftB := 999; ftC := -99; ftD := 999;
  FOR ftI FROM 1 TO 23 DO
    IF @In(ftI) == 1 THEN
      IF @D(ftI) > 0 THEN
        ftS := ftS + 1; ftA := MAX(ftA, @T(ftI)); ftB := MIN(ftB, @T(ftI));
      ELSE
        ftC := MAX(ftC, @T(ftI)); ftD := MIN(ftD, @T(ftI));
      END;
    END;
  END;
  @Kd := 1;
  IF ftS == @Nin THEN @Kd := 2; END;
  IF ftS == 0 THEN @Kd := 3; END;
  IF @Kd == 1 AND ftA <= ftD THEN @Kd := 4; @Stp := (ftA + ftD) / 2; END;
  IF @Kd == 1 AND ftB >= ftC THEN @Kd := 5; @Stp := (ftB + ftC) / 2; END;
  // ---- flights at the temperature of the step: there are some only when
  //      both kinds were there ----
  @Mix := -1;
  IF @Kd >= 4 THEN
    ftG := 0; ftH := 0;
    FOR ftI FROM 1 TO 23 DO
      IF @In(ftI) == 1 AND @T(ftI) == @Stp THEN
        ftG := ftG + 1;
        IF @D(ftI) > 0 THEN ftH := ftH + 1; END;
      END;
    END;
    IF ftG > 0 THEN @Mix := ftH / ftG; END;
    IF ftG == @Nin THEN @Kd := 6; END;
  END;
  @B0 := 0; @B1 := 0; @I0 := 1; @I1 := 0; @I2 := 1;
  IF @Kd == 1 THEN
    ftK := 0;
    REPEAT
      @I0 := 0; @I1 := 0; @I2 := 0; ftG := 0; ftH := 0;
      FOR ftI FROM 1 TO 23 DO
        IF @In(ftI) == 1 THEN
          ftU := (@T(ftI) - 70) / 10;
          ftP := @Lg(@B0 + @B1 * ftU);
          ftW := ftP * (1 - ftP);
          @I0 := @I0 + ftW; @I1 := @I1 + ftW * ftU; @I2 := @I2 + ftW * ftU * ftU;
          ftP := IFTE(@D(ftI) > 0, 1, 0) - ftP;
          ftG := ftG + ftP; ftH := ftH + ftP * ftU;
        END;
      END;
      ftW := @I0 * @I2 - @I1 * @I1;
      ftU := (@I2 * ftG - @I1 * ftH) / ftW;
      ftZ := (@I0 * ftH - @I1 * ftG) / ftW;
      // a step that is too long is made shorter
      ftP := MAX(1, MAX(ABS(ftU), ABS(ftZ)) / 4);
      @B0 := @B0 + ftU / ftP; @B1 := @B1 + ftZ / ftP;
      ftK := ftK + 1;
    UNTIL MAX(ABS(ftU), ABS(ftZ)) < 0.0000001 OR ftK > 60;
  END;
  @Pix();
END;

// ------------------------------------------------------------
// PAGE 1: THE FLIGHTS
// ------------------------------------------------------------

// The frame, the scale of temperatures, and the day of the launch; the
// frame ends at the pixel frB.
@Frame(frB)
BEGIN
  LOCAL frI, frX;
  RECT_P(G1, 28, 33, 312, frB, @GRAY, @WHT);
  FOR frI FROM 30 TO 80 STEP 10 DO
    frX := ROUND(28 + 5.1 * (frI - 30), 0);
    LINE_P(G1, frX, frB, frX, frB + 3, @GRAY);
    @Mid(STRING(frI, 2, 0), frX, frB + 5, @GRAY);
  END;
  TEXTOUT_P("°F", G1, 303, frB + 5, 1, @GRAY, 14);
  FILLPOLY_P(G1, {{28, frB - 9}, {28, frB - 1}, {37, frB - 1}}, @ORNG);
END;

// The red line at rlT degrees, with its handle and its label.
@Line(rlT, rlB)
BEGIN
  LOCAL rlX;
  rlX := ROUND(28 + 5.1 * (rlT - 30), 0);
  LINE_P(G1, rlX, 33, rlX, rlB, @RED);
  LINE_P(G1, rlX + 1, 33, rlX + 1, rlB, @RED);
  FILLPOLY_P(G1, {{rlX - 5, 33}, {rlX + 6, 33}, {rlX + 6, 38}, {rlX + 1, 43}, {rlX, 43}, {rlX - 5, 38}}, @RED);
END;

// One bar: br1 flights with damage (magenta) and the rest without (blue).
@Bar(brY, br1, br2)
BEGIN
  LOCAL brX;
  IF br2 == 0 THEN TEXTOUT_P("no flights", G1, 226, brY, 1, @GRAY, 60); RETURN 0; END;
  brX := 226 + ROUND(58 * br1 / br2, 0);
  RECT_P(G1, 226, brY + 1, 284, brY + 10, @BLUE, @BLUE);
  IF br1 > 0 THEN RECT_P(G1, 226, brY + 1, brX, brY + 10, @MAG, @MAG); END;
  TEXTOUT_P(@F2(100 * br1 / br2, 0) + "%", G1, 288, brY, 1, @MAG, 30);
  RETURN 1;
END;

@Draw()
BEGIN
  LOCAL dwI, dwL, dwS, dwK, dwM;
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("LaunchLab: does cold weather matter?", G1, 6, 2, 2, @BLUE, 312);
  TEXTOUT_P("Each dot is a flight.  Drag the red line, and compare the two bars.", G1, 6, 19, 1, @ORNG, 312);
  @Frame(120);
  dwL := {112, 84, 62, 42};
  FOR dwI FROM 1 TO 4 DO
    LINE_P(G1, 29, dwL(dwI) + 5, 311, dwL(dwI) + 5, @GRID);
    TEXTOUT_P(STRING(dwI - 1, 2, 0), G1, 18, dwL(dwI) - 5, 1, @GRAY, 8);
  END;
  TEXTOUT_P("31: the launch of January 28", G1, 41, 106, 1, @ORNG, 164);
  TEXTOUT_P("damaged rings", G1, 31, 35, 1, @GRAY, 72);
  @Line(@Cut, 120);
  FOR dwI FROM 1 TO 23 DO
    IF @In(dwI) == 1 THEN @Dot(@X(dwI), @Y1(dwI), IFTE(@D(dwI) > 0, @MAG, @BLUE), 1); END;
  END;
  IF @Pk > 0 THEN
    IF @In(@Pk) == 1 THEN RECT_P(G1, @X(@Pk) - 1, @Y1(@Pk) - 1, @X(@Pk) + 1, @Y1(@Pk) + 1, @WHT, @WHT); END;
  END;
  // ---- the two bars ----
  dwL := @Cnt();
  dwS := @F2(@Cut, 0) + " degrees";
  TEXTOUT_P("Colder than " + dwS + ": " + @F2(dwL(1), 0) + " of " + @F2(dwL(2), 0) + " had damage", G1, 6, 139, 1, @BLK, 216);
  @Bar(139, dwL(1), dwL(2));
  TEXTOUT_P(dwS + " or warmer: " + @F2(dwL(3), 0) + " of " + @F2(dwL(4), 0) + " had damage", G1, 6, 153, 1, @BLK, 216);
  @Bar(153, dwL(3), dwL(4));
  TEXTOUT_P(@Who(), G1, 6, 169, 1, @GRAY, 312);
  // ---- what it means, and what to do next ----
  IF @Kd == 2 AND @Nin == 7 THEN
    dwM := @@N1@@;
  ELSE
    IF @Nin == 23 THEN
      dwM := @@N2@@;
    ELSE
      dwM := {IFTE(@Nin == 22, "1 of the 23 flights is left out.  Tap Add to put it in.", @F2(23 - @Nin, 0) + " of the 23 flights are left out.  Tap Add to put them in."), "", ""};
    END;
  END;
  TEXTOUT_P(dwM(1), G1, 6, 183, 1, @ORNG, 312);
  TEXTOUT_P(dwM(2), G1, 6, 195, 1, @ORNG, 312);
  TEXTOUT_P(dwM(3), G1, 6, 207, 1, @ORNG, 312);
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({IFTE(@Nin < 23, "Add", "Hide"), "Curve", "Shuffle", "Story", "Help", "Menu"});
END;

// ------------------------------------------------------------
// PAGE 2: THE CURVE
// ------------------------------------------------------------

@Draw2()
BEGIN
  LOCAL d2I, d2L, d2S, d2C, d2M;
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("LaunchLab: how probable is damage?", G1, 6, 2, 2, @BLUE, 312);
  TEXTOUT_P("Drag the red line.  Tap a dot to leave that flight out.", G1, 6, 19, 1, @ORNG, 312);
  @Frame(150);
  IF @Kd == 1 THEN FILLPOLY_P(G1, @Bd, @PALE); END;
  LINE_P(G1, 29, 91, 311, 91, @GRID);
  TEXTOUT_P("100%", G1, 1, 32, 1, @GRAY, 27);
  TEXTOUT_P("50%", G1, 7, 86, 1, @GRAY, 21);
  TEXTOUT_P("0%", G1, 13, 139, 1, @GRAY, 15);
  FOR d2I FROM 2 TO 56 DO
    LINE_P(G1, @Cx(d2I - 1), @Cy(d2I - 1), @Cx(d2I), @Cy(d2I), @BLUE);
    LINE_P(G1, @Cx(d2I - 1), @Cy(d2I - 1) + 1, @Cx(d2I), @Cy(d2I) + 1, @BLUE);
  END;
  @Line(@At, 150);
  FOR d2I FROM 1 TO 23 DO
    d2C := IFTE(@D(d2I) > 0, @MAG, @BLUE);
    @Dot(@X(d2I), @Y2(d2I), d2C, @In(d2I));
  END;
  IF @Pk > 0 THEN RECT_P(G1, @X(@Pk) - 1, @Y2(@Pk) - 1, @X(@Pk) + 1, @Y2(@Pk) + 1, @RED, @RED); END;
  // ---- the numbers at the red line ----
  d2L := @At3(@At);
  TEXTOUT_P("At " + @F2(@At, 0) + " degrees, the curve says " + IFTE(@Kd == 1, @Pct(d2L(1)), @F2(100 * d2L(1), 0) + "%") + ".", G1, 6, 166, 2, @BLUE, 312);
  IF @Kd == 1 THEN
    TEXTOUT_P("95% confidence interval: from " + @Pct(d2L(2)) + " to " + @Pct(d2L(3)) + ".", G1, 6, 182, 1, @BLK, 312);
    IF @At < 53 THEN
      d2M := "No flight was colder than 53 degrees, so this part is a guess.";
    ELSE
      d2M := @Who();
    END;
  ELSE
    IF @Kd == 2 THEN
      TEXTOUT_P("The curve is flat, because every flight that is in had damage.", G1, 6, 182, 1, @BLK, 312);
      d2M := "Tap Add, or tap a hollow dot, to bring in flights without damage.";
    ELSE
      IF @Kd == 3 THEN
        TEXTOUT_P("The curve is flat, because no flight that is in had damage.", G1, 6, 182, 1, @BLK, 312);
        d2M := "Tap a hollow dot at the top to bring a flight back.";
      ELSE
        d2S := @F2(@Stp, 0) + " degrees.";
        IF @Kd == 6 THEN
          TEXTOUT_P("The curve is flat, because every flight that is in was at " + d2S, G1, 6, 182, 1, @BLK, 312);
          d2M := "Tap a hollow dot to bring in a flight at another temperature.";
        ELSE
          TEXTOUT_P(IFTE(@Mix < 0, "Now a step fits best, because the two kinds do not overlap.", "Now a step fits best: the two kinds overlap only at " + d2S), G1, 6, 182, 1, @BLK, 312);
          d2M := "There is no best curve, and there is no interval.";
        END;
      END;
    END;
  END;
  TEXTOUT_P(d2M, G1, 6, 194, 1, IFTE(@Kd == 1 AND @At >= 53, @GRAY, @ORNG), 312);
  TEXTOUT_P(@F2(@Nin, 0) + " of the 23 flights are in.  A hollow dot is a flight that is left out.", G1, 6, 206, 1, @GRAY, 312);
  BLIT_P(G0, 0, 0, G1);
  d2S := "Out";
  IF @Pk > 0 THEN IF @In(@Pk) == 0 THEN d2S := "In"; END; END;
  DRAWMENU({d2S, IFTE(@Nin < 23, "Add", "Hide"), "Back", "31°F", "Help", "Menu"});
END;

// Leaves flight tgI out, or brings it back.
@Tog(tgI)
BEGIN
  @Pk := tgI;
  IF @In(tgI) == 1 AND @Nin <= 3 THEN
    @Msg("At least 3 flights must stay in, so nothing was changed.");
    RETURN 0;
  END;
  @In(tgI) := 1 - @In(tgI);
  @Nin := @Nin + IFTE(@In(tgI) == 1, 1, -1);
  @Fit();
  RETURN 1;
END;

// ------------------------------------------------------------
// PAGE 3: SHUFFLE
// ------------------------------------------------------------

// Draws 7 of the 23 flights at random: 1 for each of the seven.
@Deal()
BEGIN
  LOCAL deI, deK, deP, deQ;
  deP := MAKELIST(deI, deI, 1, 23);
  @Ss := 0;
  FOR deI FROM 1 TO 7 DO
    deK := MIN(23, deI + IP(RANDOM * (24 - deI)));
    deQ := deP(deK); deP(deK) := deP(deI); deP(deI) := deQ;
    @Ss := @Ss + @T(deQ);
  END;
  RETURN deP;
END;

// 200 more shuffles.  A bar is 5 wide in the sum of the 7 temperatures;
// a sum of 446 or less is a difference of 8.4 degrees or more.
@More()
BEGIN
  LOCAL moI, moP, moK;
  IF @Sn == 0 THEN @H := MAKELIST(0, moI, 1, 23); @Sx := 0; END;
  @Busy("Shuffling 200 times ...");
  FOR moI FROM 1 TO 200 DO
    moP := @Deal();
    moK := IP((@Ss - 427) / 5) + 1;
    @H(moK) := @H(moK) + 1;
    IF @Ss <= 446 THEN @Sx := @Sx + 1; END;
  END;
  @Sl := MAKELIST(0, moI, 1, 23);
  FOR moI FROM 1 TO 7 DO @Sl(moP(moI)) := 1; END;
  @Sn := @Sn + 200;
END;

// Opens page 3, with 200 shuffles when there are none yet.
@Shuf()
BEGIN
  IF @Sn == 0 THEN @More(); END;
  @Pg := 3;
END;

@Draw3()
BEGIN
  LOCAL d3I, d3X, d3M, d3C, d3D;
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("LaunchLab: could random variation do this?", G1, 6, 2, 2, @BLUE, 312);
  TEXTOUT_P("A shuffle gives the damage to 7 of the 23 flights at random.", G1, 6, 19, 1, @ORNG, 312);
  // ---- the real flights and the last shuffle, from cold to warm ----
  TEXTOUT_P("The real flights, from the coldest to the warmest:", G1, 22, 33, 1, @BLK, 290);
  TEXTOUT_P("The last shuffle:  (magenta: damage, blue: no damage)", G1, 22, 57, 1, @BLK, 290);
  FOR d3I FROM 1 TO 23 DO
    d3X := 10 + 12 * d3I;
    d3C := IFTE(@D(d3I) > 0, @MAG, @BLUE);
    RECT_P(G1, d3X, 45, d3X + 10, 53, d3C, d3C);
    d3C := IFTE(@Sl(d3I) > 0, @MAG, @BLUE);
    RECT_P(G1, d3X, 69, d3X + 10, 77, d3C, d3C);
  END;
  // ---- the bars: the largest difference at the right ----
  d3M := MAX(@H);
  FOR d3I FROM 1 TO 23 DO
    d3X := 22 + 12 * (23 - d3I);
    IF @H(d3I) > 0 THEN
      d3C := IFTE(d3I <= 4, @RED, @EDGE);
      RECT_P(G1, d3X, 150 - MAX(1, ROUND(64 * @H(d3I) / d3M, 0)), d3X + 10, 150, d3C, d3C);
    END;
  END;
  LINE_P(G1, 20, 151, 300, 151, @GRAY);
  FOR d3I FROM -10 TO 10 STEP 5 DO
    d3X := ROUND(152.9 + 11.687 * d3I, 0);
    LINE_P(G1, d3X, 151, d3X, 154, @GRAY);
    @Mid(STRING(d3I, 2, 0), d3X, 156, @GRAY);
  END;
  LINE_P(G1, 249, 84, 249, 151, @RED);
  TEXTOUT_P("8.4", G1, 253, 82, 1, @RED, 20);
  @Mid("degrees colder than the other 16 flights, on average", 160, 167, @GRAY);
  d3D := "In " + @F2(@Sx, 0) + " of " + @F2(@Sn, 0) + " shuffles, the difference was 8.4 degrees or more.";
  TEXTOUT_P(d3D, G1, 6, 181, 1, @RED, 312);
  TEXTOUT_P("Of all 245,157 ways to draw 7 flights, 1 in 223 does this.", G1, 6, 193, 1, @BLK, 312);
  TEXTOUT_P("The real flights hardly look like a random draw.", G1, 6, 205, 1, @ORNG, 312);
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"+200", "", "Back", "Story", "Help", "Menu"});
END;

// ------------------------------------------------------------
// A FINGER ON THE PLOT
// ------------------------------------------------------------

// Sets the red line of the page in sight; returns 1 when it moved.
@Move(mvX)
BEGIN
  LOCAL mvT;
  mvT := ROUND(30 + (mvX - 28) / 5.1, 0);
  IF @Pg == 1 THEN
    mvT := MAX(32, MIN(84, mvT));
    IF mvT == @Cut THEN RETURN 0; END;
    @Cut := mvT;
  ELSE
    mvT := MAX(30, MIN(85, mvT));
    IF mvT == @At THEN RETURN 0; END;
    @At := mvT;
  END;
  RETURN 1;
END;

// A finger at slX, slY: on a dot it is a tap, unless it moves; anywhere
// else it takes the red line along.  The wait has a limit of 20 seconds
// (TICKS), because a MOUSE reading can stay "down" on some hardware.
@Slide(slX, slY)
BEGIN
  LOCAL slM, slM1, slT, slH, slGo, slA;
  slT := TICKS; slA := slX;
  slH := @Hit(slX, slY, @Pg);
  slGo := IFTE(slH > 0, 0, 1);
  REPEAT
    IF slGo == 0 AND ABS(slX - slA) > 6 THEN slGo := 1; END;
    IF slGo == 1 THEN
      IF @Move(slX) == 1 THEN IF @Pg == 1 THEN @Draw(); ELSE @Draw2(); END; END;
    END;
    slM := MOUSE;
    slM1 := slM(1);
    IF SIZE(slM1) > 0 THEN slX := slM1(1); END;
  UNTIL SIZE(slM1) == 0 OR TICKS - slT > 20000;
  IF slGo == 0 THEN
    IF @Pg == 1 THEN @Pk := slH; ELSE @Tog(slH); END;
  END;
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
  CHOOSE(muI, "LaunchLab", {"The flights", "The curve", "Shuffle the damage", "What happened", "Settings", "Help", "Quit"});
  @After();
  IF muI == 1 THEN @Pg := 1; END;
  IF muI == 2 THEN @Pg := 2; END;
  IF muI == 3 THEN @Shuf(); END;
  IF muI == 4 THEN @Help(5); END;
  IF muI == 5 THEN @Set(); END;
  IF muI == 6 THEN @Help(@Hp()); END;
  IF muI == 7 THEN RETURN 0; END;
  RETURN 1;
END;

@Init()
BEGIN
@@COLORS@@  @PALE := #C8DCFFh; @EDGE := #8CA5E6h; @HAZE := #C1C73Fh;
  @Load();
  @Pg := 1; @Pk := 0; @Cut := 65; @At := 65;
  @Sn := 0; @Sx := 0; @Sl := {}; @Seed := 0;
  @Stp := 0; @Mix := -1; @Lim := 12699455;
  @Put(0);
  @Start();
  LH_VALS := {};
END;

// LH_VALS: the last numbers, kept in Home.
@Vals()
BEGIN
  LOCAL vaL, vaP;
  vaL := @Cnt(); vaP := @At3(@At);
  LH_VALS := {@Cut, vaL(1), vaL(2), vaL(3), vaL(4), @Nin, IFTE(@Kd == 1, @B0 - 7 * @B1, 0), IFTE(@Kd == 1, @B1 / 10, 0), vaP(1), @Sn, @Sx};
END;

@@WELCOME@@// ------------------------------------------------------------
// MAIN
// ------------------------------------------------------------
EXPORT LaunchLab()
BEGIN
  LOCAL mnK, mnM, mnM1, mnGo, mnAct, mnX;
  LOCAL mnY, mnS, mnNew, mnQ;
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
      IF @Pg == 1 THEN @Draw(); END;
      IF @Pg == 2 THEN @Draw2(); END;
      IF @Pg == 3 THEN @Draw3(); END;
    END;
    mnNew := 0;
    REPEAT
      mnK := GETKEY;
      mnM := MOUSE;
      mnM1 := mnM(1);                  // the first finger, if any
    UNTIL mnK > -1 OR SIZE(mnM1) > 0;
    // mnAct: 1 to 6 the soft keys; a finger on the plot of page 1 or 2
    // moves the red line, or taps a flight
    mnAct := 0;
    IF SIZE(mnM1) > 0 THEN
      mnX := mnM1(1); mnY := mnM1(2);
      IF mnY >= 218 THEN
        @Drain();
        // the soft-key strip: six 53-px slots, left to right
        mnAct := MIN(6, IP(mnX / 53.4) + 1);
      ELSE
        IF @Pg < 3 AND mnY <= IFTE(@Pg == 1, 136, 164) THEN
          @Slide(mnX, mnY);
          mnNew := 1;
        ELSE
          @Drain();
        END;
      END;
    ELSE
      // the keys
      IF mnK == 4 THEN                                     // Esc = back to the flights, or quit
        IF @Pg > 1 THEN @Pg := 1; mnNew := 1; ELSE mnGo := 0; END;
      END;
      IF mnK == 30 THEN mnAct := 6; END;                   // Enter = Menu
      IF @Pg < 3 AND (mnK == 7 OR mnK == 8) THEN           // left and right: the red line
        mnQ := IFTE(mnK == 7, -1, 1);
        IF @Pg == 1 THEN @Cut := MAX(32, MIN(84, @Cut + mnQ)); ELSE @At := MAX(30, MIN(85, @At + mnQ)); END;
        mnNew := 1;
      END;
      IF @Pg < 3 AND (mnK == 2 OR mnK == 12) THEN          // up and down: the flight
        mnQ := @Pk;
        REPEAT
          mnQ := mnQ + IFTE(mnK == 2, -1, 1);
          IF mnQ < 1 THEN mnQ := 23; END;
          IF mnQ > 23 THEN mnQ := 1; END;
        UNTIL @Pg == 2 OR @In(mnQ) == 1;
        @Pk := mnQ; mnNew := 1;
      END;
    END;
    IF mnAct > 0 THEN mnNew := 1; END;
    IF mnAct == 6 THEN mnGo := @Menu(); END;
    IF mnAct == 5 THEN @Help(@Hp()); END;
    IF @Pg == 1 THEN
      IF mnAct == 1 THEN @Put(IFTE(@Nin < 23, 1, 0)); END;
      IF mnAct == 2 THEN @Pg := 2; END;
      IF mnAct == 3 THEN @Shuf(); END;
      IF mnAct == 4 THEN @Help(5); END;
    ELSE
      IF @Pg == 2 THEN
        IF mnAct == 1 THEN
          IF @Pk > 0 THEN @Tog(@Pk); ELSE @Msg("No flight is picked. Tap a dot, or press the up or down arrow key to pick a flight."); END;
        END;
        IF mnAct == 2 THEN @Put(IFTE(@Nin < 23, 1, 0)); END;
        IF mnAct == 4 THEN @At := 31; END;
      ELSE
        IF mnAct == 1 THEN @More(); END;
        IF mnAct == 4 THEN @Help(5); END;
      END;
      IF mnAct == 3 THEN @Pg := 1; END;
    END;
  END;
  // Hand a summary back as the program's value.  Run from the Program
  // Catalog, the calculator shows it in a box of five lines.
  @Vals();
  mnQ := @Cnt();
  mnS := "LaunchLab: colder than " + @F2(@Cut, 0) + ": " + @F2(mnQ(1), 0) + " of " + @F2(mnQ(2), 0) + " had damage; warmer: " + @F2(mnQ(3), 0) + " of " + @F2(mnQ(4), 0) + "; see LH_VALS";
  RETURN mnS;
END;
'''

N1 = 'Every bar is 100%, wherever you put the line, because the 16 flights without damage are left out.  Tap the Add button to put them in.'
N2 = 'Now all 23 flights are here.  On the day of the launch, the joint was at 31 degrees, far colder than on any flight before.  Tap Curve next.'
FRHELP = L.note('@', 'Help: reading the result', ['The magenta part of a bar is the percent of the flights that had damage. When the two bars differ a lot, temperature may matter.',
    'But look at what is missing. A bar that holds only flights with damage is always 100%, so it says nothing.'], 'Tap the screen for more help, or press Esc to go back.')
def lst(t):
    l = L.wrap(t, 312); assert len(l) <= 3; l += [''] * (3 - len(l)); return '{' + ', '.join(L.q(x) for x in l) + '}'
def build():
    c = CODE
    # the routine Put calls Fit, so it stands after it
    a = c.index('// Puts all flights in (1)'); b = c.index('// The two sides of the red line of page 1'); put = c[a:b]; c = c[:a] + c[b:]
    k = c.index('// ------------------------------------------------------------\n// PAGE 1: THE FLIGHTS'); c = c[:k] + put + c[k:]
    for k, v in (('COLDECL', L.COLDECL), ('HELPERS', L.helpers(T, ('F2', 'TW', 'Mid', 'Pct', 'Busy'))), ('DATA', DATA), ('N1', lst(N1)), ('N2', lst(N2)), ('HELP', L.helpcode('@', N, HELP)), ('FRHELP', FRHELP),
                 ('COMMON', L.common('@', N, len(HELP), (1, 3, 4), 'From 0 to 9,999; 0 gives new shuffles', 'The seed could not be set on this calculator, so the shuffles will be new ones.', '  @Sn := 0;\n  IF @Pg == 3 THEN @Shuf(); END;\n')),
                 ('COLORS', L.COLORS), ('WELCOME', L.welcome('@', N, WELCOME, VER))):
        assert c.count('@@%s@@' % k) == 1, k; c = c.replace('@@%s@@' % k, v)
    assert '@@' not in c, c[c.index('@@') - 50:c.index('@@') + 50]
    return L.header(N, WHAT, MORE, VER, NEWS) + c.replace('@', T)
if __name__ == '__main__':
    t = build(); io.open(os.path.join(L.REPO, 'candidates', 'LaunchLab_beta_ver02.txt'), 'w', encoding='utf-8', newline='\n').write(t); print(len(t), 'characters', t.count('\n'), 'lines')
