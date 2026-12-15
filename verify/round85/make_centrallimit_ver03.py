#!/usr/bin/env python3
"""make_centrallimit_ver03.py -- round 85 (14 December 2026): CentralLimit beta ver03 from beta ver02.

Roger, 14 Dec 2026, after he put the app on a calculator by hand:
  15:07 "that first line pragma needs to go!!!!!"
  15:10 "CentralLimit is an app, and it kept going to Symb view when started, I took out that first line and now it
        starts on the right Splash screen"
  15:14 "In Central Limit I notice on the plots there's not a way to go back...we need a soft key to exit the plot or
        go back"
  15:18 "No, no I mean the plots the app does from its own menu--can't get out of them"

Every change is an exact replacement that must match as often as this script says.  Run from the repository's root;
it writes programs/CentralLimit_beta_ver03.txt and leaves beta ver02 for `git mv` to replace.
"""
import io, os, sys

OLD, NEW = 'programs/CentralLimit_beta_ver02.txt', 'programs/CentralLimit_beta_ver03.txt'
src = io.open(OLD, encoding='utf-8').read()
COUNT = [0]


def sub(a, b, n=1):
    global src
    assert src.count(a) == n, (a[:70], src.count(a))
    src = src.replace(a, b)
    COUNT[0] += 1


# 1. no pragma line: the file begins with the empty line that followed it
PRAGMA = '#pragma mode( separator(.,;) integer(h32) )\n'
assert src.startswith(PRAGMA)
src = src[len(PRAGMA):]
COUNT[0] += 1

# 2. the header's title line
sub('// CENTRALLIMIT - beta ver02\n', '// CENTRALLIMIT - beta ver03\n')

# 3. the header's entry for this version
sub('// beta ver02 (13 Dec 2026): Round 81:', '''// beta ver03 (14 Dec 2026): Round 85: NO PRAGMA LINE, AND A WAY BACK FROM THE MENU'S TWO PLOTS.  Roger, 14 Dec
//   2026, after he put the app on a calculator by hand: "that first line pragma needs to go!!!!!", and "CentralLimit
//   is an app, and it kept going to Symb view when started, I took out that first line and now it starts on the right
//   Splash screen".  So this file has no "#pragma mode" line; every other program of the book keeps it.  And: "In
//   Central Limit I notice on the plots there's not a way to go back...we need a soft key to exit the plot or go
//   back", "I mean the plots the app does from its own menu--can't get out of them".  Items 6 and 7 of the
//   dashboard's menu, "Plot population (built-in)" and "Plot sample means (built-in)", left the dashboard for the
//   Prime's own Plot view, where Esc went to Home.  Now each shows the Prime's own histogram with three buttons
//   along the bottom: Pop and Means switch between the two histograms on their one axis (Left and Right do the
//   same), and Back (or Esc) returns to the dashboard (cltPlotPg, cltPgBtns).  Leaving the dashboard after such a
//   plot draws the Numeric view, D1 and D2, because the Prime's Plot view was left as the app's view under a
//   picture of the dashboard (Virtual Calculator, 14 Dec 2026).  The View menu's two plots and the Plot key are as
//   they were: the Prime's own Plot view, with its Menu, Trace and Zoom.  And every number field of the app's six
//   forms now takes a number only, {name,[0]}, the fleet's rule since round 4 (1 Nov 2026), which this app had
//   missed: a list typed into "Samples:" was taken, and the program cannot use a list there (found by the PC
//   harness's random use, 14 Dec 2026).
// beta ver02 (13 Dec 2026): Round 81:''')

# 4. the header's steps for installing the app
sub('''//   1. Press Apps.  Highlight Statistics 1Var (do not open it),
//      tap Save, name the copy  CentralLimit_beta_ver01 , and tap OK twice.
''', '''//   1. Press Apps.  Highlight Statistics 1Var (do not open it),
//      tap Save, check that the box says "Base App: Statistics 1Var",
//      name the copy  CentralLimit_beta_ver03 , and tap OK twice.
//      (In a copy of another app, Check fails: in a copy of Solve or
//      of Statistics 2Var it stops at "Hwidth := cltMW;".)
''')
sub('''//   (On the Virtual Calculator, 17 Oct 2026, pasting the file into the
//   Connectivity Kit's app editor, Program tab, also worked.)
''', '''//   (On the Virtual Calculator, 17 Oct 2026, pasting the file into the
//   Connectivity Kit's app editor, Program tab, also worked.)
//   NO "#pragma mode" LINE (beta ver03).  Pasted into the Connectivity
//   Kit's app editor with that line first, the app started on the
//   Symbolic view; without it, on its own opening page (Roger, 14 Dec
//   2026).  Every other program of the book keeps the line.
''')

# 5. the header's list of the dashboard's controls
sub('''//   Menu      (Enter)   settings, the square-root law, the exact
//                       curve, why the bell, Help
''', '''//   Menu      (Enter)   settings, the two plots (each with Pop,
//                       Means and Back buttons), the square-root
//                       law, the exact curve, why the bell, Help
''')

# 5b. every number field of the forms takes a number only, {name,[0]} (the fleet's rule since round 4, 1 Nov 2026,
#     which this app missed because the harness could not run it then; the monkey's directed runs found it here)
sub('    IF INPUT({cpA, cpB, cpN}, "', '    IF INPUT({{cpA,[0]}, {cpB,[0]}, {cpN,[0]}}, "', 3)
sub('    IF INPUT({cpA, cpN}, "', '    IF INPUT({{cpA,[0]}, {cpN,[0]}}, "', 2)
sub('  IF INPUT({arR}, "Number of samples"', '  IF INPUT({{arR,[0]}}, "Number of samples"')

# 6. one file-level variable
sub('LOCAL cltTX := -1, cltTY := -1;\n', '''LOCAL cltTX := -1, cltTY := -1;
LOCAL cltPlSn := 0;
//  beta ver03: 1 once a plot of the dashboard's menu has shown the
//  Prime's Plot view (cltPlotPg), so that leaving the dashboard draws
//  the Numeric view and not a picture of the dashboard left there
''')

# 7. the two new routines, after cltBuiltin
NEWR = '''

// beta ver03: the two plots of the dashboard's menu, with a way back.
// Roger, 14 Dec 2026: "on the plots there's not a way to go
// back...we need a soft key to exit the plot or go back"; "I mean the
// plots the app does from its own menu--can't get out of them".
// The Prime draws its own histogram (cltBuiltin, above: STARTVIEW
// draws the Plot view and the program goes on); this routine then
// draws three buttons over the bottom row of that picture and waits.
// Pop and Means switch between the two histograms on their one axis,
// and Back (or Esc) returns to the dashboard.  While the buttons wait,
// the Prime's own Menu, Trace and Zoom are not there: the Plot key,
// outside the dashboard, shows the Prime's own plot with them.
// Slot i of the bottom row covers x from 53.4(i-1) to 53.4 i, as on
// the dashboard; Pop is slot 1, Means slot 2 and Back slot 6.
cltPgBtns(pbW)
BEGIN
  LOCAL pbI, pbX0, pbX1, pbL, pbE, pbF;
  RECT_P(G0, 0, 218, 319, 239, #FFFFFFh, #FFFFFFh);   // over the Prime's own bottom row
  FOR pbI FROM 1 TO 3 DO
    IF pbI == 1 THEN
      pbX0 := 1; pbL := "Pop"; pbE := #003CC8h; pbF := #FFFFFFh;
      IF pbW == 1 THEN pbF := #EBF2FFh; END;            // tinted: the histogram on show
    END;
    IF pbI == 2 THEN
      pbX0 := 54; pbL := "Means"; pbE := #C800C8h; pbF := #FFFFFFh;
      IF pbW == 2 THEN pbF := #FAEBFAh; END;
      IF cltMade == 0 THEN pbE := #A0A0A0h; END;        // grey: no means yet
    END;
    IF pbI == 3 THEN pbX0 := 268; pbL := "Back"; pbE := #FF4500h; pbF := #FFF0DCh; END;
    pbX1 := pbX0 + 50;
    RECT_P(G0, pbX0, 220, pbX1, 239, pbE, pbF);
    TEXTOUT_P(pbL, G0, pbX0 + IP((50 - 6*SIZE(pbL))/2), 224, 1, pbE);
  END;
  TEXTOUT_P("Esc = back", G0, 160, 224, 1, #1E90FFh);
END;

// Show the population (pgW = 1) or the sample means (pgW = 2) with
// the buttons, until Back or Esc.  Returns 1: stay in the dashboard.
cltPlotPg(pgW)
BEGIN
  LOCAL pgK, pgM, pgM1, pgGo, pgX, pgY;
  LOCAL pgS;
  pgGo := 1;
  WHILE pgGo DO
    IF pgW == 2 AND cltMade == 0 THEN pgW := 1; END;
    cltPlot := pgW;
    IF cltBuiltin() == 0 THEN RETURN 1; END;     // no population: it said so
    cltPlSn := 1;                                // the Prime's Plot view is now the app's view
    cltPgBtns(pgW);
    REPEAT pgK := GETKEY; UNTIL pgK == -1;       // drain any leftover key
    cltDrain();
    REPEAT
      pgK := GETKEY;
      pgM := MOUSE;
      pgM1 := pgM(1);                            // the first finger, if any
    UNTIL pgK > -1 OR SIZE(pgM1) > 0;
    IF SIZE(pgM1) > 0 THEN
      pgX := pgM1(1); pgY := pgM1(2);
      cltDrain();                                // act once the finger has lifted
      IF pgY >= 218 THEN
        pgS := MIN(6, IP(pgX/53.4) + 1);         // the slot, as on the dashboard
        IF pgS == 1 THEN pgW := 1; END;
        IF pgS == 2 AND cltMade > 0 THEN pgW := 2; END;
        IF pgS == 6 THEN pgGo := 0; END;
      END;
    ELSE
      IF pgK == 4 THEN pgGo := 0; END;                       // Esc
      IF pgK == 7 THEN pgW := 1; END;                        // Left: the population
      IF pgK == 8 AND cltMade > 0 THEN pgW := 2; END;        // Right: the means
    END;
  END;
  RETURN 1;
END;
'''
sub('  STARTVIEW(1, 1);                      // 1 = Plot view, drawn now\n  RETURN 1;\nEND;\n',
    '  STARTVIEW(1, 1);                      // 1 = Plot view, drawn now\n  RETURN 1;\nEND;\n' + NEWR)

# 8. the menu's two items
sub('''  // the built-in plot takes over the screen, so leave the dashboard
  IF mnI == 6 THEN cltPlot := 1; cltBuiltin(); RETURN 0; END;
  IF mnI == 7 THEN cltPlot := 2; cltBuiltin(); RETURN 0; END;
''', '''  // beta ver03: the Prime's own histogram, with buttons to switch and to come
  // back; the dashboard goes on afterwards (it used to be left here)
  IF mnI == 6 THEN cltPlotPg(1); END;
  IF mnI == 7 THEN cltPlotPg(2); END;
''')

# 9. leaving the dashboard after a plot of the menu
sub('''      IF dlK == 30 THEN dlGo := cltMenu(); END;                         // Enter
    END;
  END;
END;
''', '''      IF dlK == 30 THEN dlGo := cltMenu(); END;                         // Enter
    END;
  END;
  // beta ver03: after a plot of the menu, the Prime's Plot view is the
  // app's view, and the calculator showed it under a picture of the
  // dashboard when the program ended.  Draw the Numeric view (D1, D2).
  IF cltPlSn THEN cltPlSn := 0; STARTVIEW(2, 1); END;
END;
''')

io.open(NEW, 'w', encoding='utf-8', newline='\n').write(src)
print('%s written: %d replacements, %d lines, %d characters' % (NEW, COUNT[0], src.count('\n'), len(src)))
