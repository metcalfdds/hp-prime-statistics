#!/usr/bin/env python3
"""make_centrallimit_ver04.py -- round 86 (14 December 2026): CentralLimit beta ver04 from beta ver03.

Round 85's random use (the PC harness's monkey, 300 runs) found that a very small or very large number typed into a
population's form stops the app: an exponential mean of 1E-300 made the dashboard ask STRING for 300 decimals ("Invalid
input" on the Prime), and a mean of 1E300 has a square beyond the calculator's range.  Beta ver02 does the same.  The
app never had the limits that round 10 gave every other program on 5 November 2026 (Roger: "cap everything at
reasonable values"), because the harness could not run an app then.  A sweep of the forms at the ends of their new
ranges (verify/round86/clt_sweep.py) then found three places where a long number does not fit its room, and they are
mended here too: the dashboard's axis labels, the box that a held bar opens, and the left margin of the square-root
law page.

Every change is an exact replacement that must match as often as this script says.  Run from the repository's root;
it writes programs/CentralLimit_beta_ver04.txt and leaves beta ver03 for `git mv` to replace.
"""
import io
import os
import sys

OLD, NEW = 'programs/CentralLimit_beta_ver03.txt', 'programs/CentralLimit_beta_ver04.txt'
src = io.open(OLD, encoding='utf-8').read()
COUNT = [0]


def sub(a, b, n=1):
    global src
    assert src.count(a) == n, (a[:80], src.count(a))
    src = src.replace(a, b)
    COUNT[0] += 1


# 1. the header's title line
sub('// CENTRALLIMIT - beta ver03\n', '// CENTRALLIMIT - beta ver04\n')

# 2. the header's entry for this version
sub('// beta ver03 (14 Dec 2026): Round 85:', '''// beta ver04 (14 Dec 2026): Round 86: LIMITS ON WHAT A STUDENT TYPES, AND ROOM FOR LONG NUMBERS.  The PC harness's
//   random use found that beta ver03, like beta ver02, stops when a very small or very large number is typed into a
//   population's form: an exponential mean of 1E-300 asked STRING for 300 decimals ("Invalid input"; the Prime takes
//   at most 12), and a mean of 1E300 has a square beyond the calculator's range.  The app had never had the limits
//   that every other program got on 5 Nov 2026 (round 10; Roger: "cap everything at reasonable values"), because the
//   harness could not run an app then.  Now each form's help line gives its range, and a number outside it is refused
//   with a sentence that gives the range again, and the population does not change: a center (Lowest, Highest, mu,
//   Hump 1, Hump 2) from -10,000 to 10,000; sigma and the exponential mean from 0.01 to 1,000; Highest at least 0.01
//   larger than Lowest; p from 0.001 to 0.999 (cltChoosePop).  The student's own data in D1 are refused, with a
//   sentence that says what to do, when the app cannot draw them: a number outside -100,000 to 100,000, or numbers
//   whose SD is above 0 and under 0.001 (cltDataMsg, called by cltChoosePop and cltRecover).  And three places now
//   make room for a long number, such as -10,000.002, at the ends of those ranges: the dashboard leaves out an axis
//   label that would touch the one before it (cltDash); the box that a held bar opens is as wide as its first line
//   needs, and stays on the screen (cltTipDraw); and the square-root law page widens its left margin when a label of
//   the y-axis needs it (cltLaw).  With ordinary numbers every screen is as it was.
// beta ver03 (14 Dec 2026): Round 85:''')

# 3. the header's steps for installing the app: the simplest way first (Roger, 14 Dec 2026, 16:25: "we need a very
#    simple way to load this app, students won't do anything too hard"), then the way by hand
sub('''// THIS IS AN APP, NOT AN ORDINARY PROGRAM.  To install it:
//   1. Press Apps.  Highlight Statistics 1Var (do not open it),
//      tap Save, check that the box says "Base App: Statistics 1Var",
//      name the copy  CentralLimit_beta_ver03 , and tap OK twice.
''', '''// THIS IS AN APP, NOT AN ORDINARY PROGRAM.  The simplest way to put
//   it on a calculator: on the Virtual Calculator, the Prime Loader
//   page's one button; on a G1 or a G2, drag the folder
//   CentralLimit_beta_ver04.hpappdir (in the app's zip, or in the
//   starter pack) onto the calculator's name in the Connectivity Kit.
//   The calculator then has the app in its Application Library, with
//   no copy to make, nothing to paste and nothing to Check.
// To install it by hand instead:
//   1. Press Apps.  Highlight Statistics 1Var (do not open it),
//      tap Save, check that the box says "Base App: Statistics 1Var",
//      name the copy  CentralLimit_beta_ver04 , and tap OK twice.
''')

# 4. a new routine before cltRecover: what the app cannot draw in the student's own data in D1
sub('''// Make sure there is a population, and that it is the one in D1.
// Returns 1 when there is one to sample from, 0 when there is none.
''', '''// beta ver04: the student's own data in D1, before the app takes them
// as its population.  Returns "" when the app can draw them, or the
// sentence that says why it cannot and what to do.  Two rules:
//   - every number from -100,000 to 100,000.  The app's own
//     populations stay well inside that (a normal population with
//     mu = 10,000 and sigma = 1,000 reaches about 15,000), and beyond
//     it the square-root law page's table has no room for sigma; it
//     is also checked first, so no larger number is ever squared;
//   - every number the same (which the app shows), or an SD of at
//     least 0.001.  Below that the axis labels and the readouts would
//     need more decimals than they show.  "The same" is read from the
//     smallest and the largest number, not from the SD: the SD of
//     numbers near 1E-300 comes out as 0, because their squares are
//     below the smallest number that the calculator holds.
// sigma is worked out as cltPopStats does, from the deviations.
cltDataMsg()
BEGIN
  LOCAL dmN, dmJ, dmS, dmQ, dmM;
  LOCAL dmLo, dmHi;
  dmN := SIZE(D1);
  dmS := 0;
  dmLo := D1(1); dmHi := D1(1);
  FOR dmJ FROM 1 TO dmN DO
    IF ABS(D1(dmJ)) > 100000 THEN
      RETURN "D1 holds a number outside the range -100,000 to 100,000, which the app cannot draw. Divide every number in D1 by 1,000 (a larger unit), and try again.";
    END;
    dmS := dmS + D1(dmJ);
    dmLo := MIN(dmLo, D1(dmJ)); dmHi := MAX(dmHi, D1(dmJ));
  END;
  dmM := dmS/dmN;
  dmQ := 0;
  FOR dmJ FROM 1 TO dmN DO dmQ := dmQ + (D1(dmJ) - dmM)^2; END;
  dmQ := (dmQ/dmN)^0.5;
  IF dmHi > dmLo AND dmQ < 0.001 THEN
    RETURN "The numbers in D1 are too close together for the app to draw: their SD is under 0.001. Multiply every number in D1 by 1,000 (a smaller unit), and try again.";
  END;
  RETURN "";
END;

// Make sure there is a population, and that it is the one in D1.
// Returns 1 when there is one to sample from, 0 when there is none.
''')

# 5. cltRecover: refuse what the app cannot draw before it adopts D1
sub('''cltRecover()
BEGIN
  LOCAL rcN;
''', '''cltRecover()
BEGIN
  LOCAL rcN, rcM;
''')
sub('''  IF rcN < 2 THEN cltPop := 0; RETURN 0; END;
  // otherwise adopt whatever is in D1 now as the population
  cltPop := 6;
''', '''  IF rcN < 2 THEN cltPop := 0; RETURN 0; END;
  // beta ver04: numbers the app cannot draw are not adopted; the box
  // says why, and there is no population until D1 changes or a new
  // population is chosen (every action asks again)
  rcM := cltDataMsg();
  IF DIM(rcM) > 0 THEN MSGBOX(rcM); cltPop := 0; RETURN 0; END;
  // otherwise adopt whatever is in D1 now as the population
  cltPop := 6;
''')

# 6. cltChoosePop: the same check for "My own data, already in D1"
sub('''  LOCAL cpT, cpA, cpB, cpN, cpOk, cpD;
  cpT := 0;                       // house rule: index to 0, then test the index
''', '''  LOCAL cpT, cpA, cpB, cpN, cpOk, cpD;
  LOCAL cpM;
  cpT := 0;                       // house rule: index to 0, then test the index
''')
sub('''      MSGBOX("Put at least two numbers in column D1 first (Num view).");
      RETURN 0;
    END;
    cltPop := 6;
''', '''      MSGBOX("Put at least two numbers in column D1 first (Num view).");
      RETURN 0;
    END;
    // beta ver04: numbers the app cannot draw (cltDataMsg).  D1 is then
    // no longer the population the app built, so there is none, and the
    // sample means of the old one go with it, as in cltRecover.
    cpM := cltDataMsg();
    IF DIM(cpM) > 0 THEN
      MSGBOX(cpM);
      IF cltPop > 0 THEN cltMade := 0; D2 := {}; END;
      cltPop := 0;
      RETURN 0;
    END;
    cltPop := 6;
''')

# 7. the five forms: each help line gives its field's range, and each refusal names the one rule broken
sub('''    IF INPUT({{cpA,[0]}, {cpB,[0]}, {cpN,[0]}}, "Uniform population",
      {"Lowest:", "Highest:", "Size N:"},
      {"Smallest possible value", "Largest possible value", "How many members, 20 to 3,000"}) == 1 THEN
      IF cpB > cpA THEN cpOk := 1; ELSE MSGBOX("Highest must be larger than lowest."); END;
    END;''', '''    IF INPUT({{cpA,[0]}, {cpB,[0]}, {cpN,[0]}}, "Uniform population",
      {"Lowest:", "Highest:", "Size N:"},
      {"Smallest possible value, -10,000 to 10,000", "Largest possible value, -10,000 to 10,000", "How many members, 20 to 3,000"}) == 1 THEN
      // beta ver04: the fleet's limits (round 10), one sentence for the first rule broken
      CASE
        IF cpA < -10000 OR cpA > 10000 THEN MSGBOX("Lowest must be from -10,000 to 10,000, so the population did not change."); END;
        IF cpB < -10000 OR cpB > 10000 THEN MSGBOX("Highest must be from -10,000 to 10,000, so the population did not change."); END;
        IF cpB - cpA < 0.01 THEN MSGBOX("Highest must be at least 0.01 larger than lowest, so the population did not change."); END;
        DEFAULT cpOk := 1;
      END;
    END;''')
sub('''      {"Mean μ:", "SD σ:", "Size N:"},
      {"Center of the bell", "Spread; must be positive", "How many members, 20 to 3,000"}) == 1 THEN
      IF cpB > 0 THEN cpOk := 1; ELSE MSGBOX("σ must be positive."); END;
    END;''', '''      {"Mean μ:", "SD σ:", "Size N:"},
      {"Center of the bell, -10,000 to 10,000", "Spread, from 0.01 to 1,000", "How many members, 20 to 3,000"}) == 1 THEN
      CASE
        IF cpA < -10000 OR cpA > 10000 THEN MSGBOX("μ must be from -10,000 to 10,000, so the population did not change."); END;
        IF cpB < 0.01 OR cpB > 1000 THEN MSGBOX("σ must be from 0.01 to 1,000, so the population did not change."); END;
        DEFAULT cpOk := 1;
      END;
    END;''')
sub('''      {"Mean:", "Size N:"},
      {"Average value; must be positive", "How many members, 20 to 3,000"}) == 1 THEN
      IF cpA > 0 THEN cpOk := 1; ELSE MSGBOX("The mean must be positive."); END;
    END;''', '''      {"Mean:", "Size N:"},
      {"Average value, from 0.01 to 1,000", "How many members, 20 to 3,000"}) == 1 THEN
      IF cpA >= 0.01 AND cpA <= 1000 THEN cpOk := 1; ELSE MSGBOX("The mean must be from 0.01 to 1,000, so the population did not change."); END;
    END;''')
sub('''      {"Probability of success per try, between 0 and 1", "How many members, 20 to 3,000"}) == 1 THEN
      IF cpA > 0 AND cpA < 1 THEN cpOk := 1; ELSE MSGBOX("p must be between 0 and 1."); END;
    END;''', '''      {"Probability of success per try, 0.001 to 0.999", "How many members, 20 to 3,000"}) == 1 THEN
      IF cpA >= 0.001 AND cpA <= 0.999 THEN cpOk := 1; ELSE MSGBOX("p must be from 0.001 to 0.999, so the population did not change."); END;
    END;''')
sub('''      {"Center of the left hump (each hump has SD 1)", "Center of the right hump", "How many members, 20 to 3,000"}) == 1 THEN
      cpOk := 1;
    END;''', '''      {"Center of hump 1 (SD 1), -10,000 to 10,000", "Center of hump 2 (SD 1), -10,000 to 10,000", "How many members, 20 to 3,000"}) == 1 THEN
      CASE
        IF cpA < -10000 OR cpA > 10000 THEN MSGBOX("Hump 1 must be from -10,000 to 10,000, so the population did not change."); END;
        IF cpB < -10000 OR cpB > 10000 THEN MSGBOX("Hump 2 must be from -10,000 to 10,000, so the population did not change."); END;
        DEFAULT cpOk := 1;
      END;
    END;''')

# 8. the dashboard's shared axis: a label that would touch the one before it is left out (its tick stays)
sub('''  dsV := CEILING(cltPLo/dsStp)*dsStp;
  dsI := 0;
  WHILE dsV <= dsHi + dsStp/1000 AND dsI < 20 DO
    dsX0 := cltPx(dsV);
    LINE_P(G1, dsX0, cB1+2, dsX0, cB1+4, #5A5A5Ah);
    LINE_P(G1, dsX0, cB2+2, dsX0, cB2+4, #5A5A5Ah);
    dsStr := cltCm(cltF(dsV, dsDec));           // beta 3b: rounded first (cltF)
    TEXTOUT_P(cltCm(dsStr), G1, MAX(0, MIN(319 - 6*SIZE(dsStr), dsX0 - 3*SIZE(dsStr))), cB2+4, 1, #5A5A5Ah);
    dsV := dsV + dsStp;''', '''  dsV := CEILING(cltPLo/dsStp)*dsStp;
  dsI := 0;
  dsXs := -10;                                    // beta ver04: where the last label drawn ends
  WHILE dsV <= dsHi + dsStp/1000 AND dsI < 20 DO
    dsX0 := cltPx(dsV);
    LINE_P(G1, dsX0, cB1+2, dsX0, cB1+4, #5A5A5Ah);
    LINE_P(G1, dsX0, cB2+2, dsX0, cB2+4, #5A5A5Ah);
    dsStr := cltCm(cltF(dsV, dsDec));           // beta 3b: rounded first (cltF)
    dsX1 := MAX(0, MIN(319 - 6*SIZE(dsStr), dsX0 - 3*SIZE(dsStr)));
    // beta ver04: a long label (-10,000.002) that would touch the one
    // before it is left out; 6 px a character is at least its width
    IF dsX1 >= dsXs + 4 THEN
      TEXTOUT_P(cltCm(dsStr), G1, dsX1, cB2+4, 1, #5A5A5Ah);
      dsXs := dsX1 + 6*SIZE(dsStr);
    END;
    dsV := dsV + dsStp;''')

# 9. the box that a held bar opens: as wide as its first line needs, and on the screen
sub('''  LOCAL tdH, tdCol, tdTop, tdHt, tdBox;
''', '''  LOCAL tdH, tdCol, tdTop, tdHt, tdBox, tdBw;
''')
sub('''  // the box goes beside the bar, on the side with more room
  tdX := cltTipX + 12;
  IF cltTipX > 160 THEN tdX := cltTipX - 162; END;
  tdX := MAX(4, MIN(166, tdX));
  tdBox := cT1 + 13;
  IF cltTip == 2 THEN tdBox := cT2 + 13; END;
  RECT_P(G1, tdX, tdBox, tdX + 150, tdBox + 40, #FF4500h, #FFF0DCh);''', '''  // the box goes beside the bar, on the side with more room.  beta ver04:
  // it is 150 px wide, or wider when its first line needs it (6 px a
  // character is at least the width of each), and it stays on the screen
  tdBw := MAX(150, 8 + 6*SIZE(tdS1));
  tdX := cltTipX + 12;
  IF cltTipX > 160 THEN tdX := cltTipX - 12 - tdBw; END;
  tdX := MAX(4, MIN(316 - tdBw, tdX));
  tdBox := cT1 + 13;
  IF cltTip == 2 THEN tdBox := cT2 + 13; END;
  RECT_P(G1, tdX, tdBox, tdX + tdBw, tdBox + 40, #FF4500h, #FFF0DCh);''')

# 10. the square-root law page: a wider left margin when the top label of the y-axis needs it
sub('''  lwStp := cltNice(lwYm/5, 1);
  lwDec := MAX(0, -FLOOR(LOG(lwStp)));
  lwV := 0;
  lwI := 0;''', '''  lwStp := cltNice(lwYm/5, 1);
  lwDec := MAX(0, -FLOOR(LOG(lwStp)));
  // beta ver04: the labels are right-aligned at lwL - 3; when the widest
  // of them (the top one) needs more than the 31 px left of the box, the
  // box starts further right, so no label reaches the y-axis
  lwStr := cltCm(STRING(FLOOR(lwYm/lwStp + 0.001)*lwStp, 2, lwDec));
  lwL := MAX(34, 6*SIZE(lwStr) + 4);
  lwV := 0;
  lwI := 0;''')

assert src.startswith('\n//'), 'beta ver03 began with an empty line (no pragma line), and so must this file'
io.open(NEW, 'w', encoding='utf-8', newline='\n').write(src)
print('%s written: %d replacements, %d lines, %d characters' % (NEW, COUNT[0], src.count('\n') + 1, len(src)))
