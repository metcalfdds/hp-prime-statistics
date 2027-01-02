#!/usr/bin/env python3
"""make_bonelab.py -- writes BoneLab_beta_ver01.txt"""
import io, os
import labgen as L
T = 'bx'; N = 'BoneLab'
WHAT = '''A demonstration for a statistics or a forensic science course: male or female?
  The head of a man's thigh bone is larger than a woman's, on average, and the two groups overlap.  The student drags a red line between 50 women and 50 men and counts the people on the wrong side.  An undecided zone around the line makes the mistakes fewer and leaves more people without an answer.  New brings 100 other people, and the same line is tested on people who were not used to draw it.  Two adds the upper arm bone, and the line can be turned.  Case is about one bone that was found, and it shows how much the answer depends on how many of the cases are men.'''
MORE = '''Run BoneLab() from the Program Catalog.  The list BX_VALS holds the last numbers, and it stays in Home when the program ends:
|  {the line in mm, the width of the undecided zone in mm, women called
|  men, men called women, undecided, the wrong ones with two bones, the
|  bone of the page Case in mm, the percent of men among the cases, the
|  probability that it is a man}.

THE PEOPLE
  They are made up.  Their averages are those of 237 white Americans of the Bass Donated Collection (Milner and Boldsen, 2012): the head of the thigh bone (femur) measures 42.2 mm in women and 48.4 mm in men, and the head of the upper arm bone (humerus) 42.1 and 49.0 mm.  The spreads and the correlation are our own choice: for the thigh bone an SD of 2.3 mm in women and 2.7 mm in men, for the upper arm bone 2.4 and 2.9 mm, and a correlation of 0.7 between the two bones within each group.  Every measurement follows a normal curve and is rounded to half a millimeter.

THE FORMULAS
  ONE BONE: a person is called a man when the bone is above the line (and above the undecided zone), and a woman when it is below.  Best finds the line with the fewest wrong ones among the people in sight.
  TWO BONES: Best finds Fisher's linear discriminant.  With the two means of each group and the pooled sums of squares and products W, the line is w1 x + w2 y = c, where (w1, w2) solves W w = the differences of the means, and c is its value halfway between the two groups.
  ONE CASE: the heights of the two normal curves at the bone give the likelihood ratio R = height for men / height for women.  With a proportion m of men among the cases, the probability of a man is m R / (m R + 1 - m).
  The normal numbers come from the polar method.

SOURCES
  Milner, G. R., & Boldsen, J. L. (2012). Humeral and femoral head diameters in recent white American skeletons. Journal of Forensic Sciences, 57(1), 35-40.
  Boldsen, J. L., Milner, G. R., & Boldsen, S. K. (2015). Brief communication: Sex estimation from modern American humeri and femora, accounting for sample variance structure. American Journal of Physical Anthropology, 158(4), 745-750. (The percents of Help 2 were read in its abstract.)
  Stewart, T. D. (1979). Essentials of forensic anthropology, especially as developed in the United States. Charles C Thomas. (His rule for the head of the thigh bone of white Americans, page 120, was read in an open textbook, Introduction to Human Osteology.)
  Fisher, R. A. (1936). The use of multiple measurements in taxonomic problems. Annals of Eugenics, 7(2), 179-188.

CREDITS: Discriminant analysis is in every large statistics program; NCSS and StatGraphics gave the idea for this demonstration.  It was written new, with none of their code.'''
HELP = [
 ('What to do', '@LBLU', [
  ('@BLK', 'Each square is a person, placed by the size of the head of the thigh bone (the ball at its upper end).  The women are above the scale, and the men are below it.'),
  ('@RED', '1.  Drag the red line left and right.  Everybody to the right of it is called a man.  The ones who are called wrong turn orange.'),
  ('@MAG', '2.  Drag the slider for the undecided zone.  The people in the gray zone get no answer.'),
  ('@BLUE', '3.  Tap the New button a few times.  Your line stays, and 100 other people come.  Does it do as well with them?'),
  ('@GRN', '4.  Tap the Two button for a second bone, and turn the line by its two red knobs.'),
  ('@ORNG', 'The left and right arrow keys move the line, and the + and − keys change the zone.')]),
 ('Two kinds of mistakes', '@WHT', [
  ('@BLK', 'A large woman can be called a man, and a small man can be called a woman.  Move the line to the right, and the first mistake gets rarer, but the second one gets more common.  No line avoids both.'),
  ('@BLUE', 'The undecided zone is a third answer: I cannot tell.  A wider zone makes the wrong answers fewer, and it leaves more people without an answer.'),
  ('@MAG', 'Both numbers belong in a report: how many answers were wrong, and how many were missing.  In a study of 258 American skeletons, the best combination of measurements was wrong for 0.9% and gave no answer for 10.8% (Boldsen and others, 2015).'),
  ('@GRN', 'T. D. Stewart (1979) gave such a rule: under 42.5 mm a woman, over 47.5 mm a man, and no answer from 43.5 to 46.5 mm.  In the two gaps between them, the answer is \'probably\'.')]),
 ('New people', '@WHT', [
  ('@BLK', 'You put the line where it does best for the 100 people on the screen.  Some of them are unusual, and the line fits them, too.  New people are unusual in other ways.'),
  ('@BLUE', 'So a rule usually makes more mistakes with new people than with the people who were used to make it.  Tap Best, and then tap New many times.  The last sentence on the page keeps the count.'),
  ('@MAG', 'This matters in court.  An error rate should come from people who were not used to make the rule.  Statisticians call the two groups the training set and the test set.'),
  ('@GRN', 'The difference is larger when the rule has more parts to adjust, and when it was made from few people.')]),
 ('Two bones', '@WHT', [
  ('@BLK', 'Now each person has a place: to the right for a larger thigh bone, and up for a larger upper arm bone.  A slanted line can use both bones.'),
  ('@BLUE', 'The Best button finds the line that R. A. Fisher described in 1936.  The method is called discriminant analysis.'),
  ('@MAG', 'A second bone helps less than one may hope.  Large people have large bones everywhere, so the second bone says much of the same again.  Statisticians say that the two are correlated.'),
  ('@ORNG', 'The arrow keys move the knob with the white middle, and the + key changes to the other knob.')]),
 ('One case', '@WHT', [
  ('@BLK', 'A thigh bone is found.  Drag the red line to its size.  The two curves show how common this size is among women and among men.'),
  ('@BLUE', 'The ratio of the two heights is called the likelihood ratio.  It is what the bone itself says.'),
  ('@MAG', 'Then drag the slider.  If most of the unidentified dead in a county are men, the same bone is more probably a man\'s.  At 45 mm the curves are nearly level, and the slider decides.'),
  ('@GRN', 'When the pelvis is there, an anthropologist looks at it first, because it tells more than one measurement of a limb bone.'),
  ('@ORNG', 'These averages are for white Americans of recent times.  Other groups have other averages, so the same line can be wrong for them.  IDLab and LRLab go on from here.')]),
 ('The numbers, Settings, and sources', '@WHT', [
  ('@BLK', 'The people are made up.  Their averages are real (Milner and Boldsen, 2012), and the spreads and the correlation of 0.7 are our own choice.'),
  ('@BLUE', 'Choose Settings in the menu, and type a seed above 0 for the same people every time.  When the program ends, the list BX_VALS in Home holds the last numbers.'),
  ('@GRAY', 'Milner, G. R., & Boldsen, J. L. (2012). Humeral and femoral head diameters in recent white American skeletons. Journal of Forensic Sciences, 57(1), 35-40.'),
  ('@GRAY', 'Boldsen, J. L., and others (2015). American Journal of Physical Anthropology, 158(4), 745-750.'),
  ('@GRAY', 'Stewart, T. D. (1979). Essentials of forensic anthropology. Charles C Thomas.'),
  ('@GRAY', 'Fisher, R. A. (1936). The use of multiple measurements in taxonomic problems. Annals of Eugenics, 7(2), 179-188.')]),
]
WELCOME = [
 (2, '@BLK', 'A skeleton is found. Was this person a man or a woman? The head of the thigh bone is a clue.'),
 (2, '@BLK', 'Drag the red line between 50 women and 50 men with your finger or the mouse. How few can you get wrong?'),
 (1, '@MAG', 'The New button tests your line on 100 other people.  The Two button adds a second bone.  The Case button is about one bone that was found.'),
 (1, '@GRN', 'The people are made up, and their averages are real.'),
]
CODE = r'''EXPORT BX_VALS;

// ---- 100 people, 50 women first: the thigh bone and the upper arm bone in
//      mm, the height of each square in its stack, and how many women and
//      men there are at each half millimeter from 34 to 58 ----
LOCAL @X, @Y, @St, @Hw, @Hm;
// ---- page 1: the line and the width of the undecided zone; women called
//      men, men called women, undecided, and how many the line would call
//      wrong with no undecided zone ----
LOCAL @Cu, @Zo, @Wm, @Mw, @Un, @W1;
// ---- page 2: the two knobs of the line, the one that is picked, the
//      direction that points to the men, its limit, and the wrong ones ----
LOCAL @Kx, @Ky, @Kn, @Nx, @Ny, @Nc;
LOCAL @W2;
// ---- for pages 1 and 2: wrong among the people who were used to set the
//      line, wrong among new people, and how many new people ----
LOCAL @Uw, @Nw, @Nn;
// ---- page 3: the bone that was found, the percent of men, the two heights,
//      and the probability of a man ----
LOCAL @Ca, @Pm, @Fw, @Fm, @Pr;
// ---- the page in sight (1 one bone, 2 two bones, 3 one case) ----
LOCAL @Pg, @Seed, @SdOK, @Lim;
// ---- the place of the last tap ----
LOCAL @TX, @TY;
@@COLDECL@@LOCAL @ZONE, @BAD, @BADT, @TINT;

@@HELPERS@@// ------------------------------------------------------------
// THE PEOPLE
// ------------------------------------------------------------

@@PAIR@@// The counts of page 1, from the counts at each half millimeter.
@Count()
BEGIN
  LOCAL coI, coV, coA, coB;
  coA := @Cu - @Zo / 2; coB := @Cu + @Zo / 2;
  @Wm := 0; @Mw := 0; @Un := 0; @W1 := 0;
  FOR coI FROM 1 TO 49 DO
    coV := 33.5 + coI / 2;
    @W1 := @W1 + IFTE(coV > @Cu, @Hw(coI), @Hm(coI));
    IF coV > coB THEN
      @Wm := @Wm + @Hw(coI);
    ELSE
      IF coV < coA THEN @Mw := @Mw + @Hm(coI); ELSE @Un := @Un + @Hw(coI) + @Hm(coI); END;
    END;
  END;
END;

// The direction of the line of page 2 and the wrong ones.  A person is
// called a man when Nx x + Ny y is above the limit.
@Cnt2()
BEGIN
  LOCAL ctI, ctV;
  @Nx := @Ky(1) - @Ky(2); @Ny := @Kx(2) - @Kx(1);
  IF @Nx + @Ny < 0 THEN @Nx := 0 - @Nx; @Ny := 0 - @Ny; END;
  @Nc := @Nx * @Kx(1) + @Ny * @Ky(1);
  @W2 := 0;
  FOR ctI FROM 1 TO 100 DO
    ctV := @Nx * @X(ctI) + @Ny * @Y(ctI);
    IF (ctI <= 50 AND ctV > @Nc) OR (ctI > 50 AND ctV <= @Nc) THEN @W2 := @W2 + 1; END;
  END;
END;

// 100 new people.
@People()
BEGIN
  LOCAL peI, peP, peK, peX, peY;
  @X := MAKELIST(0, peI, 1, 100); @Y := @X; @St := @X;
  @Hw := MAKELIST(0, peI, 1, 49); @Hm := @Hw;
  FOR peI FROM 1 TO 100 DO
    peP := @Pair();
    IF peI <= 50 THEN
      peX := 42.2 + 2.3 * peP(1);
      peY := 42.1 + 2.4 * (0.7 * peP(1) + 0.714142842854 * peP(2));
    ELSE
      peX := 48.4 + 2.7 * peP(1);
      peY := 49 + 2.9 * (0.7 * peP(1) + 0.714142842854 * peP(2));
    END;
    peX := MAX(34, MIN(58, ROUND(2 * peX, 0) / 2));
    @X(peI) := peX; @Y(peI) := MAX(34, MIN(58, ROUND(2 * peY, 0) / 2));
    peK := 2 * peX - 67;
    IF peI <= 50 THEN
      @St(peI) := @Hw(peK); @Hw(peK) := @Hw(peK) + 1;
    ELSE
      @St(peI) := @Hm(peK); @Hm(peK) := @Hm(peK) + 1;
    END;
  END;
  @Count();
  @Cnt2();
END;

// The line of page tlP was moved: the people in sight are now the ones who
// were used to set it.
@Tally(tlP)
BEGIN
  @Uw(tlP) := IFTE(tlP == 1, @Wm + @Mw, @W2);
  @Nw(tlP) := 0; @Nn(tlP) := 0;
END;

// 100 new people, and both lines are tested on them.
@New()
BEGIN
  @People();
  @Nw(1) := @Nw(1) + @Wm + @Mw; @Nn(1) := @Nn(1) + 100;
  @Nw(2) := @Nw(2) + @W2; @Nn(2) := @Nn(2) + 100;
END;

// What the line does with the people it was set with, and with new ones.
@Tell(teP)
BEGIN
  IF @Nn(teP) == 0 THEN RETURN "Tap New to test this line on 100 other people."; END;
  RETURN "Its own people: " + @F2(@Uw(teP), 0) + "% wrong.  New people: " + @F2(100 * @Nw(teP) / @Nn(teP), 1) + "% (" + @F2(@Nw(teP), 0) + " of " + @F2(@Nn(teP), 0) + ").";
END;

// The line with the fewest wrong ones among the people in sight; of equal
// ones the middle one is taken.  When the line moves on by one place, the
// women of one size are no longer called men, and the men of one size are
// now called women.
@Best()
BEGIN
  LOCAL beI, beJ, beM, beA, beB, beW;
  beW := 0;
  FOR beI FROM @Zo + 2 TO 49 DO beW := beW + @Hw(beI); END;
  IF @Zo == 0 THEN beW := beW + @Hm(1); END;
  beM := beW; beA := 0; beB := 0;
  FOR beI FROM 1 TO 47 DO
    beJ := beI + @Zo + 1;
    IF beJ <= 49 THEN beW := beW - @Hw(beJ); END;
    beJ := beI - @Zo + 1;
    IF beJ >= 1 THEN beW := beW + @Hm(beJ); END;
    IF beW < beM THEN
      beM := beW; beA := beI; beB := beI;
    ELSE
      IF beW == beM AND beI == beB + 1 THEN beB := beI; END;
    END;
  END;
  @Cu := 34.25 + IP((beA + beB) / 2) / 2;
  @Count();
  @Tally(1);
END;

// Fisher's line for the people in sight.
@Fish()
BEGIN
  LOCAL fiI, fiA, fiB, fiC, fiD, fiE;
  LOCAL fiP, fiQ, fiR, fiU, fiV, fiW;
  LOCAL fiX, fiY;
  fiA := 0; fiB := 0; fiC := 0; fiD := 0;
  FOR fiI FROM 1 TO 50 DO
    fiA := fiA + @X(fiI); fiB := fiB + @Y(fiI);
    fiC := fiC + @X(fiI + 50); fiD := fiD + @Y(fiI + 50);
  END;
  fiA := fiA / 50; fiB := fiB / 50; fiC := fiC / 50; fiD := fiD / 50;
  fiP := 0; fiQ := 0; fiR := 0;
  FOR fiI FROM 1 TO 100 DO
    IF fiI <= 50 THEN fiU := @X(fiI) - fiA; fiV := @Y(fiI) - fiB; ELSE fiU := @X(fiI) - fiC; fiV := @Y(fiI) - fiD; END;
    fiP := fiP + fiU * fiU; fiQ := fiQ + fiU * fiV; fiR := fiR + fiV * fiV;
  END;
  // ---- the direction, up to a factor, and the limit ----
  fiU := fiR * (fiC - fiA) - fiQ * (fiD - fiB);
  fiV := fiP * (fiD - fiB) - fiQ * (fiC - fiA);
  fiW := (fiU * (fiA + fiC) + fiV * (fiB + fiD)) / 2;
  // ---- the knobs: where the line crosses a smaller box ----
  fiE := {};
  FOR fiI FROM 1 TO 2 DO
    fiX := IFTE(fiI == 1, 35.5, 56.5);
    IF fiV <> 0 THEN
      fiY := (fiW - fiU * fiX) / fiV;
      IF fiY >= 35.5 AND fiY <= 56.5 THEN fiE := CONCAT(fiE, {fiX, fiY}); END;
    END;
    fiY := IFTE(fiI == 1, 56.5, 35.5);
    IF fiU <> 0 AND SIZE(fiE) < 4 THEN
      fiX := (fiW - fiV * fiY) / fiU;
      IF fiX > 35.5 AND fiX < 56.5 THEN fiE := CONCAT(fiE, {fiX, fiY}); END;
    END;
  END;
  IF SIZE(fiE) >= 4 THEN @Kx := {fiE(1), fiE(3)}; @Ky := {fiE(2), fiE(4)}; END;
  @Cnt2();
  @Tally(2);
END;

// ------------------------------------------------------------
// PAGE 1: ONE BONE
// ------------------------------------------------------------

// A slider from siA to siB at y = 204, with its knob at siX.
@Knob(siA, siB, siX, siC)
BEGIN
  RECT_P(G1, siA, 203, siB, 205, @GRID, @GRID);
  RECT_P(G1, siX - 5, 197, siX + 5, 211, @WHT, siC);
  LINE_P(G1, siX, 200, siX, 208, @WHT);
END;

// The scale of millimeters: 34 is at x = 16, and a millimeter is 12 pixels.
@Scale(scY)
BEGIN
  LOCAL scI, scX;
  FOR scI FROM 36 TO 56 STEP 4 DO
    scX := 16 + 12 * (scI - 34);
    LINE_P(G1, scX, scY, scX, scY + 3, @GRAY);
    @Mid(STRING(scI, 2, 0), scX, scY + 5, @GRAY);
  END;
  TEXTOUT_P("mm", G1, 296, scY + 5, 1, @GRAY, 20);
END;

@Draw()
BEGIN
  LOCAL dwI, dwX, dwY, dwA, dwB, dwC;
  LOCAL dwV;
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("BoneLab: male or female?", G1, 6, 2, 2, @BLUE, 312);
  IF @Nn(1) == 0 THEN dwC := "Drag the red line so that few people are on the wrong side."; ELSE dwC := "These are new people.  Your line was not drawn for them."; END;
  TEXTOUT_P(dwC, G1, 6, 19, 1, @ORNG, 312);
  // ---- the undecided zone and the scale ----
  dwA := @Cu - @Zo / 2; dwB := @Cu + @Zo / 2;
  IF @Zo > 0 THEN RECT_P(G1, 16 + 12 * (dwA - 34), 33, 16 + 12 * (dwB - 34), 145, @ZONE, @ZONE); END;
  LINE_P(G1, 10, 90, 310, 90, @GRAY);
  LINE_P(G1, 10, 146, 310, 146, @GRID);
  @Scale(146);
  TEXTOUT_P("50 women", G1, 8, 34, 1, @MAG, 60);
  TEXTOUT_P("50 men", G1, 8, 132, 1, @BLUE, 60);
  // ---- the people ----
  FOR dwI FROM 1 TO 100 DO
    dwV := @X(dwI);
    dwX := 16 + 12 * (dwV - 34);
    IF dwI <= 50 THEN
      dwY := 84 - 6 * @St(dwI);
      dwC := IFTE(dwV > dwB, @BAD, @MAG);
    ELSE
      dwY := 92 + 6 * @St(dwI);
      dwC := IFTE(dwV < dwA, @BAD, @BLUE);
    END;
    RECT_P(G1, dwX - 2, dwY, dwX + 2, dwY + 4, dwC, dwC);
  END;
  // ---- the line ----
  dwX := 16 + 12 * (@Cu - 34);
  LINE_P(G1, dwX, 33, dwX, 145, @RED); LINE_P(G1, dwX + 1, 33, dwX + 1, 145, @RED);
  FILLPOLY_P(G1, {{dwX - 5, 32}, {dwX + 6, 32}, {dwX + 6, 37}, {dwX + 1, 42}, {dwX, 42}, {dwX - 5, 37}}, @RED);
  // ---- the counts ----
  TEXTOUT_P("Line at " + @F2(@Cu, 2) + " mm.  Women called men: " + @F2(@Wm, 0) + ".  Men called women: " + @F2(@Mw, 0) + ".", G1, 6, 162, 1, @BLK, 312);
  TEXTOUT_P("Wrong: " + @F2(@Wm + @Mw, 0) + " of 100.  Undecided: " + @F2(@Un, 0) + " of 100.", G1, 6, 174, 1, @BADT, 312);
  TEXTOUT_P(@Tell(1), G1, 6, 186, 1, @GRN, 312);
  TEXTOUT_P("Undecided zone: " + @F2(@Zo, 0) + " mm", G1, 6, 199, 1, @GRAY, 130);
  @Knob(150, 300, ROUND(150 + 18.75 * @Zo, 0), @GRAY);
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"New", "Best", "Two", "Case", "Help", "Menu"});
END;

// ------------------------------------------------------------
// PAGE 2: TWO BONES
// ------------------------------------------------------------
// 34 to 58 mm is from x = 24 to 216 (8 for each mm) and from y = 188 up to
// 33 (6.46 for each mm).

@Draw2()
BEGIN
  LOCAL d2I, d2X, d2Y, d2C, d2V, d2L;
  LOCAL d2A, d2B;
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("BoneLab: two bones", G1, 6, 2, 2, @BLUE, 312);
  IF @Nn(2) == 0 THEN d2C := "Drag the two red knobs so that few people are wrong."; ELSE d2C := "These are new people.  Your line was not drawn for them."; END;
  TEXTOUT_P(d2C, G1, 6, 19, 1, @ORNG, 312);
  RECT_P(G1, 24, 33, 216, 188, @GRAY, @WHT);
  FOR d2I FROM 36 TO 56 STEP 5 DO
    d2X := 24 + 8 * (d2I - 34); d2Y := ROUND(188 - 6.46 * (d2I - 34), 0);
    LINE_P(G1, d2X, 188, d2X, 191, @GRAY); @Mid(STRING(d2I, 2, 0), d2X, 193, @GRAY);
    LINE_P(G1, 21, d2Y, 24, d2Y, @GRAY); @Rt(STRING(d2I, 2, 0), 19, d2Y - 6, @GRAY);
  END;
  // ---- the line, from edge to edge of the plot ----
  d2L := {};
  FOR d2I FROM 1 TO 2 DO
    d2V := IFTE(d2I == 1, 34, 58);
    IF ABS(@Ny) > 0.000001 THEN
      d2Y := (@Nc - @Nx * d2V) / @Ny;
      IF d2Y >= 34 AND d2Y <= 58 THEN d2L := CONCAT(d2L, {d2V, d2Y}); END;
    END;
    IF ABS(@Nx) > 0.000001 THEN
      d2X := (@Nc - @Ny * d2V) / @Nx;
      IF d2X > 34 AND d2X < 58 THEN d2L := CONCAT(d2L, {d2X, d2V}); END;
    END;
  END;
  IF SIZE(d2L) >= 4 THEN
    d2X := ROUND(24 + 8 * (d2L(1) - 34), 0); d2Y := ROUND(188 - 6.46 * (d2L(2) - 34), 0);
    d2A := ROUND(24 + 8 * (d2L(3) - 34), 0); d2B := ROUND(188 - 6.46 * (d2L(4) - 34), 0);
    LINE_P(G1, d2X, d2Y, d2A, d2B, @RED); LINE_P(G1, d2X, d2Y + 1, d2A, d2B + 1, @RED);
  END;
  // ---- the people: a square for a woman, a diamond for a man ----
  FOR d2I FROM 1 TO 100 DO
    d2X := 24 + 8 * (@X(d2I) - 34); d2Y := ROUND(188 - 6.46 * (@Y(d2I) - 34), 0);
    d2V := @Nx * @X(d2I) + @Ny * @Y(d2I);
    IF d2I <= 50 THEN
      d2C := IFTE(d2V > @Nc, @BAD, @MAG);
      RECT_P(G1, d2X - 2, d2Y - 2, d2X + 2, d2Y + 2, d2C, d2C);
    ELSE
      d2C := IFTE(d2V <= @Nc, @BAD, @BLUE);
      FILLPOLY_P(G1, {{d2X - 4, d2Y}, {d2X, d2Y - 4}, {d2X + 4, d2Y}, {d2X, d2Y + 4}}, d2C);
    END;
  END;
  // ---- the two knobs; the one that the keys move has a white middle ----
  FOR d2I FROM 1 TO 2 DO
    d2X := ROUND(24 + 8 * (@Kx(d2I) - 34), 0); d2Y := ROUND(188 - 6.46 * (@Ky(d2I) - 34), 0);
    FILLPOLY_P(G1, {{d2X - 3, d2Y - 7}, {d2X + 3, d2Y - 7}, {d2X + 7, d2Y - 3}, {d2X + 7, d2Y + 3}, {d2X + 3, d2Y + 7}, {d2X - 3, d2Y + 7}, {d2X - 7, d2Y + 3}, {d2X - 7, d2Y - 3}}, @RED);
    IF d2I == @Kn THEN RECT_P(G1, d2X - 2, d2Y - 2, d2X + 2, d2Y + 2, @WHT, @WHT); END;
  END;
  // ---- the words at the right ----
  RECT_P(G1, 226, 37, 230, 41, @MAG, @MAG);
  TEXTOUT_P("a woman", G1, 237, 33, 1, @MAG, 80);
  FILLPOLY_P(G1, {{224, 53}, {228, 49}, {232, 53}, {228, 57}}, @BLUE);
  TEXTOUT_P("a man", G1, 237, 47, 1, @BLUE, 80);
  RECT_P(G1, 226, 65, 230, 69, @BAD, @BAD);
  TEXTOUT_P("called wrong", G1, 237, 61, 1, @BADT, 80);
  TEXTOUT_P("Wrong:", G1, 224, 84, 2, @BADT, 90);
  TEXTOUT_P(@F2(@W2, 0) + " of 100", G1, 224, 100, 2, @BADT, 90);
  // ---- the line of page 1 on the same people, with no undecided zone ----
  TEXTOUT_P("With the thigh", G1, 224, 124, 1, @GRAY, 94);
  TEXTOUT_P("bone alone, " + @F2(@W1, 0), G1, 224, 136, 1, @GRAY, 94);
  TEXTOUT_P(IFTE(@W1 == 1, "is wrong.", "are wrong."), G1, 224, 148, 1, @GRAY, 94);
  TEXTOUT_P("Right: thigh bone", G1, 224, 172, 1, @GRAY, 94);
  TEXTOUT_P("Up: upper arm", G1, 224, 184, 1, @GRAY, 94);
  TEXTOUT_P(@Tell(2), G1, 6, 205, 1, @GRN, 312);
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"New", "Best", "Back", "Case", "Help", "Menu"});
END;

// ------------------------------------------------------------
// PAGE 3: ONE CASE
// ------------------------------------------------------------

// The heights of the two curves at the bone, and the probability of a man.
@Case()
BEGIN
  @Fw := NORMALD(42.2, 2.3, @Ca);
  @Fm := NORMALD(48.4, 2.7, @Ca);
  @Pr := @Pm * @Fm / (@Pm * @Fm + (100 - @Pm) * @Fw);
END;

@Draw3()
BEGIN
  LOCAL d3I, d3X, d3A, d3B, d3C, d3D;
  LOCAL d3R, d3S;
  @Case();
  DIMGROB_P(G1, 320, 240, @WHT);
  TEXTOUT_P("BoneLab: one bone was found", G1, 6, 2, 2, @BLUE, 312);
  TEXTOUT_P("Drag the red line to its size, and drag the slider.", G1, 6, 19, 1, @ORNG, 312);
  // ---- the two curves: 0.18 is 104 pixels high ----
  d3A := 136; d3C := 136;
  FOR d3I FROM 1 TO 48 DO
    d3X := 34 + d3I / 2;
    d3B := ROUND(136 - 578 * NORMALD(42.2, 2.3, d3X), 0);
    d3D := ROUND(136 - 578 * NORMALD(48.4, 2.7, d3X), 0);
    LINE_P(G1, 10 + 6 * d3I, d3A, 16 + 6 * d3I, d3B, @MAG);
    LINE_P(G1, 10 + 6 * d3I, d3C, 16 + 6 * d3I, d3D, @BLUE);
    d3A := d3B; d3C := d3D;
  END;
  LINE_P(G1, 10, 137, 310, 137, @GRAY);
  @Scale(137);
  TEXTOUT_P("women", G1, 60, 50, 1, @MAG, 40);
  TEXTOUT_P("men", G1, 226, 50, 1, @BLUE, 40);
  d3X := ROUND(16 + 12 * (@Ca - 34), 0);
  LINE_P(G1, d3X, 33, d3X, 136, @RED); LINE_P(G1, d3X + 1, 33, d3X + 1, 136, @RED);
  FILLPOLY_P(G1, {{d3X - 5, 32}, {d3X + 6, 32}, {d3X + 6, 37}, {d3X + 1, 42}, {d3X, 42}, {d3X - 5, 37}}, @RED);
  d3A := ROUND(136 - 578 * @Fw, 0); d3B := ROUND(136 - 578 * @Fm, 0);
  RECT_P(G1, d3X - 3, d3A - 3, d3X + 4, d3A + 3, @WHT, @MAG);
  RECT_P(G1, d3X - 3, d3B - 3, d3X + 4, d3B + 3, @WHT, @BLUE);
  // ---- what it says ----
  IF @Fm >= @Fw THEN d3R := @Fm / @Fw; d3S := " mm: men have this size "; ELSE d3R := @Fw / @Fm; d3S := " mm: women have this size "; END;
  TEXTOUT_P("At " + @F2(@Ca, 1) + d3S + IFTE(d3R > 999, "over 999", @F2(d3R, IFTE(d3R < 10, 1, 0))) + " times as often as " + IFTE(@Fm >= @Fw, "women.", "men."), G1, 6, 154, 1, @BLK, 312);
  TEXTOUT_P("Of each 100 cases, " + @F2(@Pm, 0) + " are men and " + @F2(100 - @Pm, 0) + " are women.", G1, 6, 167, 1, @GRAY, 312);
  TEXTOUT_P("The probability of a man is " + @Pct(@Pr) + ".", G1, 6, 180, 2, @RED, 312);
  TEXTOUT_P("Men among the cases: " + @F2(@Pm, 0) + "%", G1, 6, 199, 1, @BLUE, 148);
  @Knob(165, 303, ROUND(165 + 138 * (@Pm - 5) / 90, 0), @BLUE);
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"", "", "Back", "", "Help", "Menu"});
END;

// The page in sight.
@Show()
BEGIN
  IF @Pg == 1 THEN @Draw(); END;
  IF @Pg == 2 THEN @Draw2(); END;
  IF @Pg == 3 THEN @Draw3(); END;
END;

// Puts knob mkI of page 2 at mkX, mkY in mm, when the two knobs stay at
// least 4 mm apart.  Returns 1 when it moved.
@Put(mkI, mkX, mkY)
BEGIN
  LOCAL mkA, mkB;
  mkX := MAX(34, MIN(58, ROUND(2 * mkX, 0) / 2)); mkY := MAX(34, MIN(58, ROUND(2 * mkY, 0) / 2));
  IF mkX == @Kx(mkI) AND mkY == @Ky(mkI) THEN RETURN 0; END;
  mkA := mkX - @Kx(3 - mkI); mkB := mkY - @Ky(3 - mkI);
  IF mkA * mkA + mkB * mkB < 16 THEN RETURN 0; END;
  @Kx(mkI) := mkX; @Ky(mkI) := mkY;
  @Cnt2(); @Tally(2);
  RETURN 1;
END;

// A finger that slides from slX, slY: 1 the line of page 1, 2 its zone, 3 a
// knob of page 2, 4 the bone of page 3, 5 its slider.  The wait has a limit
// of 20 seconds (TICKS), because a MOUSE reading can stay "down" on some
// hardware.
@Slide(slW, slX, slY)
BEGIN
  LOCAL slM, slM1, slT, slN, slA, slB;
  slT := TICKS;
  IF slW == 3 THEN
    // ---- the nearer knob ----
    slA := 24 + 8 * (@Kx(1) - 34) - slX; slB := 188 - 6.46 * (@Ky(1) - 34) - slY;
    slN := slA * slA + slB * slB;
    slA := 24 + 8 * (@Kx(2) - 34) - slX; slB := 188 - 6.46 * (@Ky(2) - 34) - slY;
    @Kn := IFTE(slN <= slA * slA + slB * slB, 1, 2);
  END;
  REPEAT
    IF slW == 1 THEN
      slN := MAX(34.25, MIN(57.75, ROUND((slX - 19) / 6, 0) / 2 + 34.25));
      IF slN <> @Cu THEN @Cu := slN; @Count(); @Tally(1); @Draw(); END;
    END;
    IF slW == 2 THEN
      slN := MAX(0, MIN(8, ROUND((slX - 150) / 18.75, 0)));
      IF slN <> @Zo THEN @Zo := slN; @Count(); @Tally(1); @Draw(); END;
    END;
    IF slW == 3 THEN
      IF @Put(@Kn, 34 + (slX - 24) / 8, 34 + (188 - slY) / 6.46) == 1 THEN @Draw2(); END;
    END;
    IF slW == 4 THEN
      slN := MAX(34, MIN(58, ROUND((slX - 16) / 6, 0) / 2 + 34));
      IF slN <> @Ca THEN @Ca := slN; @Draw3(); END;
    END;
    IF slW == 5 THEN
      slN := MAX(5, MIN(95, 5 * ROUND((slX - 165) / 7.67, 0) + 5));
      IF slN <> @Pm THEN @Pm := slN; @Draw3(); END;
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

// The lines at the place where they start, and no new people yet.
@Again()
BEGIN
  @Cu := 47.25; @Zo := 0;
  @Kx := {45, 48}; @Ky := {55, 36}; @Kn := 1;
  @Ca := 45; @Pm := 50;
  @People();
  @Tally(1); @Tally(2);
  @Pg := 1;
END;

@Menu()
BEGIN
  LOCAL muI;
  muI := 0;
  CHOOSE(muI, "BoneLab", {"One bone", "Two bones", "One case", "New people", "Start again", "Settings", "Help", "Quit"});
  @After();
  IF muI > 0 AND muI < 4 THEN @Pg := muI; END;
  IF muI == 4 THEN @New(); IF @Pg == 3 THEN @Pg := 1; END; END;
  IF muI == 5 THEN @Again(); END;
  IF muI == 6 THEN @Set(); END;
  IF muI == 7 THEN @Help(@Hp()); END;
  IF muI == 8 THEN RETURN 0; END;
  RETURN 1;
END;

@Init()
BEGIN
@@COLORS@@  @ZONE := #E4E7EEh; @BAD := #FF8C00h; @BADT := #B45000h; @TINT := #DA57AFh;
  @Uw := {0, 0}; @Nw := {0, 0}; @Nn := {0, 0}; @Pr := 0;
  @Seed := 0; @Lim := 14309295;
  @Start();
  @Again();
  BX_VALS := {};
END;

// BX_VALS: the last numbers, kept in Home.
@Vals()
BEGIN
  @Case();
  BX_VALS := {@Cu, @Zo, @Wm, @Mw, @Un, @W2, @Ca, @Pm, @Pr};
END;

@@WELCOME@@// ------------------------------------------------------------
// MAIN
// ------------------------------------------------------------
EXPORT BoneLab()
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
        IF @Pg == 1 THEN IF mnY >= 194 THEN mnS := 2; ELSE IF mnY >= 28 AND mnY <= 158 THEN mnS := 1; END; END; END;
        IF @Pg == 2 THEN IF mnX >= 16 AND mnX <= 222 AND mnY >= 28 AND mnY <= 196 THEN mnS := 3; END; END;
        IF @Pg == 3 THEN IF mnY >= 194 THEN mnS := 5; ELSE IF mnY >= 28 AND mnY <= 150 THEN mnS := 4; END; END; END;
        IF mnS > 0 THEN @Slide(mnS, mnX, mnY); mnNew := 1; ELSE @Drain(); END;
      END;
    ELSE
      // the keys
      IF mnK == 4 THEN                                     // Esc = back to one bone, or quit
        IF @Pg > 1 THEN @Pg := 1; mnNew := 1; ELSE mnGo := 0; END;
      END;
      IF mnK == 30 THEN mnAct := 6; END;                   // Enter = Menu
      mnS := 0;
      IF mnK == 7 THEN mnS := -1; END;
      IF mnK == 8 THEN mnS := 1; END;
      IF mnS <> 0 THEN                                     // left and right: the line, the knob, the bone
        IF @Pg == 1 THEN @Cu := MAX(34.25, MIN(57.75, @Cu + mnS / 2)); @Count(); @Tally(1); END;
        IF @Pg == 2 THEN @Put(@Kn, @Kx(@Kn) + mnS / 2, @Ky(@Kn)); END;
        IF @Pg == 3 THEN @Ca := MAX(34, MIN(58, @Ca + mnS / 2)); END;
        mnNew := 1;
      END;
      IF @Pg == 2 AND (mnK == 2 OR mnK == 12) THEN         // up and down: the knob
        @Put(@Kn, @Kx(@Kn), @Ky(@Kn) + IFTE(mnK == 2, 0.5, -0.5)); mnNew := 1;
      END;
      IF mnK == 50 OR mnK == 45 THEN                       // + and -: the zone, the other knob, the percent
        mnS := IFTE(mnK == 50, 1, -1);
        IF @Pg == 1 THEN @Zo := MAX(0, MIN(8, @Zo + mnS)); @Count(); @Tally(1); END;
        IF @Pg == 2 THEN @Kn := 3 - @Kn; END;
        IF @Pg == 3 THEN @Pm := MAX(5, MIN(95, @Pm + 5 * mnS)); END;
        mnNew := 1;
      END;
    END;
    IF mnAct > 0 THEN mnNew := 1; END;
    IF mnAct == 6 THEN mnGo := @Menu(); END;
    IF mnAct == 5 THEN @Help(@Hp()); END;
    IF @Pg < 3 THEN
      IF mnAct == 1 THEN @New(); END;
      IF mnAct == 2 THEN IF @Pg == 1 THEN @Best(); ELSE @Fish(); END; END;
      IF mnAct == 4 THEN @Pg := 3; mnAct := 0; END;
    END;
    IF mnAct == 3 THEN @Pg := IFTE(@Pg == 1, 2, 1); END;
  END;
  // Hand a summary back as the program's value.  Run from the Program
  // Catalog, the calculator shows it in a box of five lines.
  @Vals();
  mnS := "BoneLab: the line at " + @F2(@Cu, 2) + " mm has " + @F2(@Wm + @Mw, 0) + " of 100 wrong and " + @F2(@Un, 0) + " undecided; see BX_VALS";
  RETURN mnS;
END;
'''
import make_slopelab as SL
FRHELP = L.note('@', 'Help: reading the result', ['Nobody can draw a line that gets everybody right, because the two groups overlap. A good line has few wrong ones on both sides.',
    'The number that counts is the one for new people. It tells how often the line will be wrong when it is used on a real case.'], 'Tap the screen for more help, or press Esc to go back.')
def build():
    c = CODE
    com = L.common('@', N, len(HELP), (1, 4, 5), 'From 0 to 9,999; 0 gives new people', 'The seed could not be set on this calculator, so the people will be new ones.', '  @Again();\n').replace('// Sets the random numbers from the seed.', '@@AGAIN@@// Sets the random numbers from the seed.')
    a = c.index('// The lines at the place where they start'); b = c.index('@Menu()\nBEGIN', a); ag = c[a:b]; c = c[:a] + c[b:]; com = com.replace('@@AGAIN@@', ag)
    for k, v in (('COLDECL', L.COLDECL), ('HELPERS', L.helpers(T, ('F2', 'TW', 'Mid', 'Rt', 'Pct'))), ('PAIR', SL.PAIR), ('HELP', L.helpcode('@', N, HELP)), ('FRHELP', FRHELP), ('COMMON', com), ('COLORS', L.COLORS),
                 ('WELCOME', L.welcome('@', N, WELCOME))):
        assert c.count('@@%s@@' % k) == 1, k; c = c.replace('@@%s@@' % k, v)
    assert '@@' not in c, c[c.index('@@') - 50:c.index('@@') + 50]
    return L.header(N, WHAT, MORE) + c.replace('@', T)
if __name__ == '__main__':
    t = build(); io.open(os.path.join(L.REPO, 'candidates', 'BoneLab_beta_ver01.txt'), 'w', encoding='utf-8', newline='\n').write(t); print(len(t), 'characters', t.count('\n'), 'lines')
