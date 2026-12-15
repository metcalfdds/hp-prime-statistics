#!/usr/bin/env python3
"""make_centrallimit_ver05.py -- round 88 (15 December 2026): CentralLimit beta ver05 from beta ver04.

Roger, 15 Dec 2026, 09:18, after he had loaded the app on his calculators: "I have the Central Limit app running on
Virtual Calculator and it seems to run ok.  But when I open the connectivity kit and just drag a copy of the app over
to the G1 or G2, the app starts on the Symb page again,....then if I go back on Connectivity Kit, if I delete Central
Limit and then go to the Program tab and paste the program in again, then it seems to work ok....anyway, we need a
simple way to load this app because students just won't do this--".  Asked how to go on, he chose "Make it an
ordinary program".

So beta ver05 is an ordinary program, which loads like the book's other 63: by the Prime Loader (the cable, or the
Virtual Calculator) or by the Connectivity Kit, and runs from the Program Catalog.  What changes with that:
  - the "#pragma mode" line comes back as the first line, as in every other program;
  - the population and the sample means are the program's own lists, cltD1 and cltD2, so it no longer writes over
    the lists D1 and D2 of the Statistics 1Var app; D1 is read only for "My own data, already in D1", checked as
    before and then copied; on leaving, the two lists are copied to CLT_POP and CLT_MEANS for Home;
  - the dashboard's menu items 6 and 7 draw the two histograms on the whole screen itself (cltBig), where the app
    showed the Prime's own Statistics 1Var histograms, whose settings a program cannot set;
  - CentralLimit() runs it (the opening page, the shape menu when there is no population, the dashboard), and START,
    Plot, RESET, the nine VIEW entries and every STARTVIEW call are gone;
  - the words on the screen that named the app, its View menu, its Plot key, D1 or D2 say what the program does.

Every change is an exact replacement that must match as often as this script says.  Run from the repository's root;
it writes programs/CentralLimit_beta_ver05.txt and leaves beta ver04 for `git rm` to take away.
"""
import io

OLD, NEW = 'programs/CentralLimit_beta_ver04.txt', 'programs/CentralLimit_beta_ver05.txt'
src = io.open(OLD, encoding='utf-8').read()
COUNT = [0]


def sub(a, b, n=1):
    global src
    assert src.count(a) == n, (a[:90], src.count(a))
    src = src.replace(a, b)
    COUNT[0] += 1


# ---------------------------------------------------------------------------------------------------------------------
# 1. the first line: the "#pragma mode" line of every other program (beta ver03 had taken it out for the app)
assert src.startswith('\n// ===='), 'beta ver04 begins with an empty line'
src = '#pragma mode( separator(.,;) integer(h32) )' + src
COUNT[0] += 1

# 2. the header's title lines
sub('''// CENTRALLIMIT - beta ver04
// Central Limit Theorem explorer -- an HP Prime APP built on
// the Statistics 1Var app
''', '''// CENTRALLIMIT - beta ver05
// Central Limit Theorem explorer -- an HP Prime program (it was an
// app built on the Statistics 1Var app until beta ver04)
''')

# 3. the header's entry for this version
sub('// beta ver04 (14 Dec 2026): Round 86:', '''// beta ver05 (15 Dec 2026): Round 88: AN ORDINARY PROGRAM, NOT AN APP.  Roger, 15 Dec 2026, after he had put the
//   app on his calculators: "I have the Central Limit app running on Virtual Calculator and it seems to run ok.  But
//   when I open the connectivity kit and just drag a copy of the app over to the G1 or G2, the app starts on the Symb
//   page again,....then if I go back on Connectivity Kit, if I delete Central Limit and then go to the Program tab
//   and paste the program in again, then it seems to work ok....anyway, we need a simple way to load this app
//   because students just won't do this--".  An app that arrives as files (dragged by the Kit, or copied as a
//   folder) brings its program as text that has not been compiled, so its START routine does not run, and the
//   calculator opens the app on a view of its own: the Symbolic view on his G1 and G2, the Numeric view on the
//   Virtual Calculator (round 85).  Pasting the program in again compiles it, which is why that worked.  An
//   ordinary program is compiled the first time it runs, and the book's other 63 programs load by the cable and by
//   the Connectivity Kit with no such step, so CentralLimit is now an ordinary program, CentralLimit_beta_ver05 in
//   the Program Catalog, and it loads and runs like the others.  What changed with that:
//   - The first line is the "#pragma mode" line again, as in every other program.  Beta ver03 had taken it out,
//     because the app, pasted in with it, started on its Symbolic view; a program needs it.
//   - The population and the sample means are the program's own lists, cltD1 and cltD2, so the program no longer
//     writes over the lists D1 and D2 of the Statistics 1Var app, which may hold a student's own data (from
//     DataLoad, for example).  D1 is read only when the student chooses "My own data, already in D1": it is checked
//     as before (cltDataMsg) and then copied, so a later change to D1 does not touch the population, and a D1 that
//     is refused leaves the population on show as it was.  When the student leaves, the population and the means
//     are copied to CLT_POP and CLT_MEANS, which Home can read.
//   - Items 6 and 7 of the dashboard's menu, "Plot population" and "Plot sample means", draw the histogram on the
//     whole screen themselves, with a y-axis of counts, on the dashboard's one x-axis (cltBig, cltBx), with the
//     Pop, Means and Back buttons and the keys of beta ver03.  The app showed the Prime's own Statistics 1Var
//     histogram there, whose settings (H1, Hwidth, CHECK ...) a program cannot set.
//   - CentralLimit() runs it: the opening page, then the shape menu when there is no population yet, then the
//     dashboard.  Esc there (or Menu, Leave) ends the program, and the Program Catalog shows the line it returns
//     (cltSummary).  START, Plot, RESET and the nine entries of the app's View menu are gone, with every STARTVIEW.
//   - The words on the screen that named the app, its View menu, its Plot key, D1 or D2 now say what the program
//     does: the opening page, help page 2, the shape menu's box for an empty D1 and the two boxes of cltDataMsg.
//   The populations, the samples, the dashboard, the square-root law page and the CAS pages are drawn as before.
// beta ver04 (14 Dec 2026): Round 86:''')

# 4. the header's block on installing: a program now
sub('''// THIS IS AN APP, NOT AN ORDINARY PROGRAM.  The simplest way to put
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
//      (In a copy of another app, Check fails: in a copy of Solve or
//      of Statistics 2Var it stops at "Hwidth := cltMW;".)
//   2. Open CentralLimit's own program.  On the calculator it is
//      the FIRST entry in the Program Catalog while the app is
//      active; in the Connectivity Kit it sits with the app in
//      the Application Library.
//   3. Replace whatever is there with this whole file, then Check.
//   4. Start the app from the Application Library.
//   (On the Virtual Calculator, 17 Oct 2026, pasting the file into the
//   Connectivity Kit's app editor, Program tab, also worked.)
//   NO "#pragma mode" LINE (beta ver03).  Pasted into the Connectivity
//   Kit's app editor with that line first, the app started on the
//   Symbolic view; without it, on its own opening page (Roger, 14 Dec
//   2026).  Every other program of the book keeps the line.
//
// WHY AN APP?  A standalone program can fill the data columns D1
//   and D2, but it cannot set the Statistics 1Var plot settings
//   (H1, Hwidth, CHECK ...).  Code that lives INSIDE a copy of
//   the Statistics 1Var app can.  That is how HP's own
//   DiceSimulation and Sicherman examples work, and it is how
//   the Plot key here shows a correctly scaled histogram.
//
// WHAT IT DOES
//   D1 holds the POPULATION (the whole group we sample from).
//   D2 holds the SAMPLE MEANS (one mean per sample drawn).
//   The CLT dashboard draws both histograms on the SAME x-axis,
''', '''// AN ORDINARY PROGRAM (beta ver05; it was an app until beta ver04).
//   It goes onto a calculator like the book's other programs: the
//   Prime Loader page (onto the Virtual Calculator, or by the cable
//   onto a G1 or a G2), or the Connectivity Kit.  To run it, open the
//   Program Catalog, move the highlight to CentralLimit_beta_ver05
//   with the up and down arrow keys, and tap Run.  An older copy of
//   the app (CentralLimit_beta_ver01 to ver04, in the Application
//   Library) does no harm: on the Virtual Calculator the app and this
//   program each ran their own routines (15 Dec 2026).  Delete it even
//   so, to keep one CentralLimit on the calculator: press Apps, move
//   the highlight to it with the arrow keys, and press the Del key; if
//   a menu of Reset and Delete opens (it does for the last app opened),
//   choose Delete; then tap OK (the Virtual Calculator, 15 Dec 2026).
//
// WHY NOT AN APP ANY MORE?  Until beta ver04 CentralLimit lived inside
//   a copy of the Statistics 1Var app, so that its two plots could be
//   that app's own histograms: a program cannot set the app's plot
//   settings (H1, Hwidth, CHECK ...).  But an app that arrives as
//   files has a program that is not compiled yet, and the calculator
//   then opens the app on a view of its own instead of running START
//   (Roger, 15 Dec 2026, on his G1 and G2).  A program has no such
//   step, so CentralLimit is one now, and it draws its plots itself.
//
// WHAT IT DOES
//   cltD1 holds the POPULATION (the whole group we sample from).
//   cltD2 holds the SAMPLE MEANS (one mean per sample drawn).
//   Both are the program's own lists (the app used the columns D1 and
//   D2); when you leave, they are copied to CLT_POP and CLT_MEANS.
//   The CLT dashboard draws both histograms on the SAME x-axis,
''')

# 5. the header's list of the app's views becomes the dashboard's menu
sub('''// THE VIEWS MENU (press the View key while the app is active)
//   CLT dashboard ......... the colour picture; live controls
//   Choose population ..... pick a shape and its size
//   Draw samples .......... choose n, then draw the samples
//   Plot population ....... the app's own histogram of D1
//   Plot sample means ..... the app's own histogram of D2
//   Square-root law ....... SD of the means against n (beta 2)
//   Exact curve (uniform) . the CAS's exact polynomial (beta 3)
//   Why the bell? (MGF) ... coin flips and e^(t^2/2) (beta 3)
//   Help .................. three pages of explanation
//   The Plot key shows the app's own histogram too, and the Num
//   key shows the numbers themselves in columns D1 and D2.
''', '''// THE DASHBOARD'S MENU (Enter, or the Menu button).  The Prime numbers
// the items 1 to 9, then A, B and C.
//   1 Draw new samples ...... the same n and number of samples again
//   2 Change sample size n .. n = 1, 4, 9 ... 100, then draw samples
//   3 Number of samples ..... from 10 to 2,000, then draw samples
//   4 New population ........ pick a shape and its size
//   5 Curves on / off ....... the normal curve (and the exact one)
//   6 Plot population ....... its histogram on the whole screen
//   7 Plot sample means ..... their histogram on the whole screen
//   8 Square-root law ....... SD of the means against n (beta 2)
//   9 Exact curve (uniform) . the CAS's exact polynomial (beta 3)
//   A Why the bell? (MGF) ... coin flips and e^(t^2/2) (beta 3)
//   B Help .................. three pages of explanation
//   C Leave ................. end the program
''')
sub('''//   Esc                 leave the dashboard
// ============================================================
''', '''//   Esc                 leave the dashboard, and the program
// ============================================================
''')

# 6. the results left for Home, and the file-level variables
sub('''// ------------------------------------------------------------
// SETTINGS SHARED BY EVERY ROUTINE IN THIS APP
''', '''// ------------------------------------------------------------
// RESULTS VISIBLE FROM HOME (beta ver05): when you leave, the
// population and the sample means are copied here, so that Home can
// read them (type CLT_POP or CLT_MEANS).
// ------------------------------------------------------------
EXPORT CLT_POP, CLT_MEANS;

// ------------------------------------------------------------
// SETTINGS SHARED BY EVERY ROUTINE IN THIS PROGRAM
''')
sub('''//  cltPop  population shape: 0 none yet, 1 uniform, 2 normal,
//          3 exponential, 4 geometric, 5 bimodal, 6 data in D1
''', '''//  cltPop  population shape: 0 none yet, 1 uniform, 2 normal,
//          3 exponential, 4 geometric, 5 bimodal, 6 data from D1
''')
sub('''LOCAL cltK := 1, cltReps := 200, cltOver := 1, cltPlot := 1;
''', '''LOCAL cltK := 1, cltReps := 200, cltOver := 1;
''')
sub('''//  cltOver normal curve on (1) or off (0)
//  cltPlot which built-in histogram the Plot key shows: 1 D1, 2 D2
''', '''//  cltOver normal curve on (1) or off (0)
LOCAL cltD1 := {}, cltD2 := {}, cltDenEx := {};
//  beta ver05: the program's own lists.  cltD1 the population (it
//  was the column D1 of the app), cltD2 the sample means (the column
//  D2).  cltDenEx the expected count in a bar at each of the 301
//  pixel columns of the dashboard's axis (cltDenCache), which the
//  full-screen plot reads (cltBig).
''')
sub('''LOCAL cltTX := -1, cltTY := -1;
LOCAL cltPlSn := 0;
//  beta ver03: 1 once a plot of the dashboard's menu has shown the
//  Prime's Plot view (cltPlotPg), so that leaving the dashboard draws
//  the Numeric view and not a picture of the dashboard left there
//  where the last tap''', '''LOCAL cltTX := -1, cltTY := -1;
//  where the last tap''')

# 7. comments that described the app
sub('''// time limit a stuck or phantom touch would hold the app here for
''', '''// time limit a stuck or phantom touch would hold the program here for
''')
sub('''//   * cltCas is the ONE place this app calls the CAS;
''', '''//   * cltCas is the ONE place this program calls the CAS;
''')
sub('''// "My own data in D1" has no formula, so nothing is drawn for it.
''', '''// "My own data in D1" has no formula, so nothing is drawn for it.
// beta ver05: the expected counts are kept as well (cltDenEx), so
// that the full-screen plot can draw the same line at its own size.
''')
sub('''  cltPTop := MAX(cltPTop, dcMx);
''', '''  cltPTop := MAX(cltPTop, dcMx);
  cltDenEx := dcEx;                        // beta ver05: for cltBig
''')

# 8. the population: the program's own list cltD1
sub('''// Summarise the population in D1: its mean, its standard
// deviation, and the histogram layout that every picture shares.
//
// sigma here divides by N, not N - 1.  D1 IS the whole population,
''', '''// Summarise the population in cltD1: its mean, its standard
// deviation, and the histogram layout that every picture shares.
//
// sigma here divides by N, not N - 1.  cltD1 IS the whole population,
''')
sub('''  psN := SIZE(D1);
''', '''  psN := SIZE(cltD1);
''')
sub('''  FOR psJ FROM 1 TO psN DO psS := psS + D1(psJ); END;
''', '''  FOR psJ FROM 1 TO psN DO psS := psS + cltD1(psJ); END;
''')
sub('''  FOR psJ FROM 1 TO psN DO psQ := psQ + (D1(psJ) - cltMu)^2; END;
''', '''  FOR psJ FROM 1 TO psN DO psQ := psQ + (cltD1(psJ) - cltMu)^2; END;
''')
sub('''  cltMin := cltLMin(D1);                // beta 2: a loop, not MIN(D1)
  cltMax := cltLMax(D1);
''', '''  cltMin := cltLMin(cltD1);             // beta 2: a loop, not MIN(D1)
  cltMax := cltLMax(cltD1);
''')
sub('''  cltPCnt := cltCount(D1, cltPLo, cltPW, cltPNb);
''', '''  cltPCnt := cltCount(cltD1, cltPLo, cltPW, cltPNb);
''')
sub('''// Build a fresh population of cltNpop members in D1.
cltMakePop()
BEGIN
  LOCAL mpI;
  D1 := MAKELIST(0, K, 1, cltNpop, 1);
  FOR mpI FROM 1 TO cltNpop DO
    D1(mpI) := cltDraw1();
''', '''// Build a fresh population of cltNpop members in cltD1.
cltMakePop()
BEGIN
  LOCAL mpI;
  cltD1 := MAKELIST(0, K, 1, cltNpop, 1);
  FOR mpI FROM 1 TO cltNpop DO
    cltD1(mpI) := cltDraw1();
''')

# 9. cltDataMsg: the student's D1, before the program copies it (its code reads D1 as before)
sub('''// beta ver04: the student's own data in D1, before the app takes them
// as its population.  Returns "" when the app can draw them, or the
// sentence that says why it cannot and what to do.  Two rules:
//   - every number from -100,000 to 100,000.  The app's own
''', '''// beta ver04: the student's own data in D1, before the program copies
// them as its population (beta ver05: into cltD1).  Returns "" when
// the program can draw them, or the sentence that says why it cannot
// and what to do.  Two rules:
//   - every number from -100,000 to 100,000.  The program's own
''')
sub('''//   - every number the same (which the app shows), or an SD of at
''', '''//   - every number the same (which the program shows), or an SD of at
''')
sub('''which the app cannot draw. Divide every number in D1''', '''which CentralLimit cannot draw. Divide every number in D1''')
sub('''too close together for the app to draw: their SD''', '''too close together for CentralLimit to draw: their SD''')

# 10. cltRecover: the population is the program's own list now, which no one else can change
sub('''// Make sure there is a population, and that it is the one in D1.
// Returns 1 when there is one to sample from, 0 when there is none.
// If the program's settings were reset (the app was reopened, or
// this file was edited) but D1 still holds data, adopt that data
// as the population so the pictures keep working.
// beta 3c (fleet review C1): D1 belongs to the student, who can clear
// it or delete rows in the Num view at any time.  Beta 3b trusted a
// population once it had built one, and the sampler then read D1(i)
// past the end of the shorter list: a run-time error.  So D1 is
// counted EVERY time (SIZE is cheap, and this runs once per action,
// never per frame) and compared with the size it was built with.
cltRecover()
BEGIN
  LOCAL rcN, rcM;
  // how many values D1 holds now (0 if it does not exist yet)
  IFERR rcN := SIZE(D1); THEN rcN := 0; END;
  // the population this program built is still there, row for row
  IF cltPop > 0 AND rcN == cltNpop THEN RETURN 1; END;
  // beta 3c: D1 is no longer the population that was built.  Its sample
  // means (D2) belong to that population, so they are dropped with it.
  // (When cltPop is 0 nothing was built in this run, and D2 is left
  // alone, as in beta 3b.)
  IF cltPop > 0 THEN cltMade := 0; D2 := {}; END;
  // fewer than 2 values: no population at all.  The dashboard then says
  // "No population yet. Press Enter or tap Menu."  Every caller checks
  // for this 0 before it samples.
  IF rcN < 2 THEN cltPop := 0; RETURN 0; END;
  // beta ver04: numbers the app cannot draw are not adopted; the box
  // says why, and there is no population until D1 changes or a new
  // population is chosen (every action asks again)
  rcM := cltDataMsg();
  IF DIM(rcM) > 0 THEN MSGBOX(rcM); cltPop := 0; RETURN 0; END;
  // otherwise adopt whatever is in D1 now as the population
  cltPop := 6;
  cltPopStats();                        // sets cltNpop := SIZE(D1), mu, sigma, bars
  cltMade := 0;
  cltNewPop();                          // beta 2: n = 1 first, a fresh record
  RETURN 1;
END;
''', '''// Make sure there is a population to sample from.  Returns 1 when
// there is one, 0 when there is none; every caller checks for this 0
// before it samples, and the dashboard then says "No population yet.
// Press Enter or tap Menu."
// beta 3c (fleet review C1) counted the population's rows every time,
// because it lived in the column D1, which the student could clear or
// shorten in the Num view.  beta ver05: it lives in cltD1, the
// program's own list, which nothing else changes.  The rows are still
// counted (SIZE is cheap, and this runs once per action, never per
// frame), so that a population and its count can never disagree.
// File-level variables keep their values from one run of the program
// to the next, so a population made in an earlier run is still here;
// they start afresh when the program is edited or sent again.
cltRecover()
BEGIN
  IF cltPop > 0 AND cltNpop >= 2 AND SIZE(cltD1) == cltNpop THEN RETURN 1; END;
  // no population: the sample means of an old one go with it
  IF cltPop > 0 THEN cltMade := 0; cltD2 := {}; END;
  cltPop := 0;
  RETURN 0;
END;
''')

# 11. the sample means: the program's own list cltD2
sub('''// Mean and standard deviation of the collected sample means, from
// the list D2.''', '''// Mean and standard deviation of the collected sample means, from
// the list cltD2.''')
sub('''  FOR msI FROM 1 TO cltMade DO msS := msS + D2(msI); END;
''', '''  FOR msI FROM 1 TO cltMade DO msS := msS + cltD2(msI); END;
''')
sub('''    msQ := msQ + (D2(msI) - cltMM)^2;
    msD := ABS(D2(msI) - cltMu);
''', '''    msQ := msQ + (cltD2(msI) - cltMM)^2;
    msD := ABS(cltD2(msI) - cltMu);
''')
sub('''// Draw cltReps samples of size n from D1 and store their means in
// D2.''', '''// Draw cltReps samples of size n from cltD1 and store their means
// in cltD2.''')
sub('''  D2 := MAKELIST(0, K, 1, cltReps, 1);
''', '''  cltD2 := MAKELIST(0, K, 1, cltReps, 1);
''')
sub('''      smT := smT + D1(MIN(cltNpop, 1 + IP(RANDOM*cltNpop)));
''', '''      smT := smT + cltD1(MIN(cltNpop, 1 + IP(RANDOM*cltNpop)));
''')
sub('''    D2(smR) := smM;
''', '''    cltD2(smR) := smM;
''')
sub('''  cltMeanStats();                 // final numbers, computed carefully from D2
  cltLawPut();                    // beta 2: one more point for the square-root law
  cltPlot := 2;                   // the Plot key now shows the means
  RETURN 1;
''', '''  cltMeanStats();                 // final numbers, computed carefully from cltD2
  cltLawPut();                    // beta 2: one more point for the square-root law
  RETURN 1;
''')
sub('''  LOCAL osC, osSk, osY0, osY1, osF, osH;
''', '''  LOCAL osSk, osY0, osY1, osF, osH;
''')
sub('''  // a pile to add to: start a new one if there is none, or if D2 no
  // longer matches it (someone edited D2 in the Num view)
  IFERR osC := SIZE(D2); THEN osC := -1; END;
  IF cltMade == 0 OR osC <> cltMade THEN
    cltMeanBins();
    D2 := {};
''', '''  // a pile to add to: start a new one if there is none, or if cltD2
  // and the count of means disagree
  IF cltMade == 0 OR SIZE(cltD2) <> cltMade THEN
    cltMeanBins();
    cltD2 := {};
''')
sub('''    osV := D1(MIN(cltNpop, 1 + IP(RANDOM*cltNpop)));
''', '''    osV := cltD1(MIN(cltNpop, 1 + IP(RANDOM*cltNpop)));
''')
sub('''  // 4. into the pile: its bar, D2, the running totals, the readouts
  cltMCnt(osB) := cltMCnt(osB) + 1;
  D2 := CONCAT(D2, {osM});
''', '''  // 4. into the pile: its bar, cltD2, the running totals, the readouts
  cltMCnt(osB) := cltMCnt(osB) + 1;
  cltD2 := CONCAT(cltD2, {osM});
''')
sub('''  cltLawPut();
  cltPlot := 2;
  cltOne := 2;                    // +1: just mark where it landed
''', '''  cltLawPut();
  cltOne := 2;                    // +1: just mark where it landed
''')

# 12. the shape menu: D1 is read for "My own data", and copied
sub('''  // use what is already in D1 (class data, for example)
  IF cpT == 6 THEN
    IFERR cpD := SIZE(D1); THEN cpD := 0; END;
    IF cpD < 2 THEN
      MSGBOX("Put at least two numbers in column D1 first (Num view).");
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
    cltPopStats();
    cltMade := 0; D2 := {};
''', '''  // use what is already in the list D1 (class data, for example, or
  // a data set that DataLoad put there)
  IF cpT == 6 THEN
    IFERR cpD := SIZE(D1); THEN cpD := 0; END;
    IF cpD < 2 THEN
      MSGBOX("Put at least two numbers in the list D1 first: in the Statistics 1Var app's Num view, or with DataLoad.");
      RETURN 0;
    END;
    // beta ver04: numbers the program cannot draw (cltDataMsg).  beta
    // ver05: the population on show, in cltD1, is left as it was.
    cpM := cltDataMsg();
    IF DIM(cpM) > 0 THEN
      MSGBOX(cpM);
      RETURN 0;
    END;
    cltD1 := D1;                  // beta ver05: a copy, which a later change to D1 does not touch
    cltPop := 6;
    cltPopStats();
    cltMade := 0; cltD2 := {};
''')
sub('''  cltMakePop();
  cltMade := 0; D2 := {};        // old sample means belong to the old population
  cltPlot := 1;
  cltNewPop();''', '''  cltMakePop();
  cltMade := 0; cltD2 := {};     // old sample means belong to the old population
  cltNewPop();''')

# 13. the Prime's own histogram gives way to CentralLimit's own full-screen plot
sub('''// ------------------------------------------------------------
// THE APP'S OWN STATISTICS 1VAR PLOT
// ------------------------------------------------------------

// Set up the built-in histogram and show it.  This is the part a
// standalone program cannot do: H1, H2, CHECK and Hwidth belong to
// the Statistics 1Var app, and this code runs inside a copy of it.
// Both histograms use the SAME x-range, so switching between them
// shows how much narrower the means are than the population.
cltBuiltin()
BEGIN
  LOCAL biY, biHi;
  IF cltRecover() == 0 THEN
    MSGBOX("Choose a population first (View menu).");
    RETURN 0;
  END;
  biHi := cltPLo + cltPNb*cltPW;
  // H1 = population in D1 (blue), H2 = sample means in D2 (magenta).
  // Each entry: data column, frequency column, plot type
  // (1 = histogram), option, colour.
  H1 := {"D1", "", 1, 0, #003CC8:24h};
  H2 := {"D2", "", 1, 0, #C800C8:24h};
  Xmin := cltPLo;
  Xmax := biHi;
  Xtick := cltNice((biHi - cltPLo)/6, 1);
  IF cltPlot == 2 AND cltMade > 0 THEN
    UNCHECK(1); CHECK(2);               // show only the means
    Hmin := cltMLo;
    Hmax := cltMLo + cltMNb*cltMW;
    Hwidth := cltMW;
    biY := cltLMax(cltMCnt);            // beta 2: a loop, not MAX(list)
  ELSE
    CHECK(1); UNCHECK(2);               // show only the population
    Hmin := cltPLo;
    Hmax := biHi;
    Hwidth := cltPW;
    biY := cltLMax(cltPCnt);
  END;
  Ymin := -biY/10;
  Ymax := biY*1.15;
  Ytick := cltNice(biY/5, 1);
  STARTVIEW(1, 1);                      // 1 = Plot view, drawn now
  RETURN 1;
END;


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
  FOR pbI FROM 1 TO 3 DO''', '''// ------------------------------------------------------------
// THE TWO FULL-SCREEN PLOTS (beta ver05)
// ------------------------------------------------------------

// beta ver03: the two plots of the dashboard's menu got a way back.
// Roger, 14 Dec 2026: "on the plots there's not a way to go
// back...we need a soft key to exit the plot or go back"; "I mean the
// plots the app does from its own menu--can't get out of them".
// Three buttons run along the bottom of each plot: Pop and Means
// switch between the two histograms on their one axis, and Back (or
// Esc) returns to the dashboard.  Slot i of the bottom row covers x
// from 53.4(i-1) to 53.4 i, as on the dashboard; Pop is slot 1, Means
// slot 2 and Back slot 6.  beta ver05: drawn on G1 with the rest of
// the page (cltBig), which then shows it all at once.
cltPgBtns(pbW)
BEGIN
  LOCAL pbI, pbX0, pbX1, pbL, pbE, pbF;
  FOR pbI FROM 1 TO 3 DO''')
sub('''    pbX1 := pbX0 + 50;
    RECT_P(G0, pbX0, 220, pbX1, 239, pbE, pbF);
    TEXTOUT_P(pbL, G0, pbX0 + IP((50 - 6*SIZE(pbL))/2), 224, 1, pbE);
  END;
  TEXTOUT_P("Esc = back", G0, 160, 224, 1, #1E90FFh);
END;
''', '''    pbX1 := pbX0 + 50;
    RECT_P(G1, pbX0, 220, pbX1, 239, pbE, pbF);
    TEXTOUT_P(pbL, G1, pbX0 + IP((50 - 6*SIZE(pbL))/2), 224, 1, pbE);
  END;
  TEXTOUT_P("Esc = back", G1, 160, 224, 1, #1E90FFh);
END;

// beta ver05: x value -> pixel column on a full-screen plot whose axis
// runs from bxL to bxL + bxW.  It is the dashboard's one x-axis (see
// cltPx), drawn wider.
cltBx(bxV, bxL, bxW)
BEGIN
  LOCAL bxR;
  bxR := bxL + IP((bxV - cltPLo)/(cltPNb*cltPW)*bxW);
  RETURN MAX(bxL, MIN(bxL + bxW, bxR));
END;

// beta ver05: the population (bgW = 1) or the sample means (bgW = 2)
// as a histogram on the whole screen, with a y-axis of counts, the
// green dotted line at mu, and the Pop, Means and Back buttons.  While
// CentralLimit was an app, these were the Prime's own Statistics 1Var
// histograms; a program cannot set that app's plot settings, so it
// draws its own.  Both plots use the dashboard's x-axis, the whole
// range of the population, so switching between them shows how much
// narrower the means are than the population.  The population carries
// the black line of the shape it was drawn from; the means carry the
// blue curve N(mu, sigma/sqrt n) when the curves are on, and their bars
// are colored by distance from mu in standard errors, as on the
// dashboard.  Everything is drawn on G1 and shown at once.  Returns 0
// when there is no population (a box says so), 1 when it drew.
cltBig(bgW)
BEGIN
  LOCAL bgL, bgR, bgT, bgB, bgHt, bgSpan;
  LOCAL bgI, bgC, bgTop, bgX0, bgX1, bgH;
  LOCAL bgStp, bgDec, bgV, bgY, bgStr, bgXs;
  LOCAL bgE, bgF, bgD, bgZs, bgSc, bgPrev;
  LOCAL bgHi, bgLo, bgWd, bgNb, bgCnt, bgDP;
  IF cltRecover() == 0 THEN
    MSGBOX("Choose a population first: press Enter, and then choose New population.");
    RETURN 0;
  END;
  cltPhiInit();                                   // the normal density table, made once
  bgHi := cltPLo + cltPNb*cltPW;                  // the right end of the shared axis
  bgT := 30; bgB := 172; bgR := 312;              // the plot box, but for its left edge
  bgHt := bgB - bgT - 12;                         // the tallest bar: 12 px are left for a legend
  bgZs := 0;
  IF cltSg > 0 THEN bgZs := cltK/cltSg; END;      // 1/SE: turns a distance into SEs
  bgDP := cltDecFor(cltSg);                       // decimals for population values
  // the histogram on show, and the count that fills its height
  IF bgW == 1 THEN
    bgLo := cltPLo; bgWd := cltPW; bgNb := cltPNb; bgCnt := cltPCnt;
    bgTop := MAX(1, cltPTop);                     // the bars and the black line share it
  ELSE
    bgLo := cltMLo; bgWd := cltMW; bgNb := cltMNb; bgCnt := cltMCnt;
    bgTop := cltMScale(cltK);                     // the tallest bar, or the curve's peak
  END;
  // the y-axis counts at a step of 1, 2 or 5 times a power of ten; its
  // widest label is the top one, and the box starts to the right of it
  bgStp := MAX(1, cltNice(bgTop/5, 1));
  bgStr := cltCm(STRING(FLOOR(bgTop/bgStp)*bgStp, 2, 0));
  bgL := MAX(30, 6*SIZE(bgStr) + 8);
  bgSpan := bgR - bgL;
  DIMGROB_P(G1, 320, 240, #FFFFFFh);              // a clean white page
  // ---- the title, what the plot holds, and what the y-axis counts ----
  IF bgW == 1 THEN
    TEXTOUT_P("The population", G1, 6, 4, 2, #003CC8h);
    bgStr := cltName(cltPop) + ", N = " + cltCm(STRING(cltNpop, 2, 0));
    TEXTOUT_P(bgStr, G1, 314 - 6*SIZE(bgStr), 7, 1, #003CC8h);
    TEXTOUT_P("count of members", G1, 2, bgT - 12, 1, #5A5A5Ah);
  ELSE
    TEXTOUT_P("The sample means", G1, 6, 4, 2, #C800C8h);
    bgStr := cltCm(STRING(cltMade, 2, 0)) + " means, n = " + cltCm(STRING(cltK*cltK, 2, 0));
    TEXTOUT_P(bgStr, G1, 314 - 6*SIZE(bgStr), 7, 1, #C800C8h);
    TEXTOUT_P("count of means", G1, 2, bgT - 12, 1, #5A5A5Ah);
  END;
  // ---- the grid and the y-axis labels, right-aligned left of the box ----
  bgV := 0;
  bgI := 0;
  WHILE bgV <= bgTop + bgStp/1000 AND bgI < 12 DO
    bgY := bgB - IP(bgV/bgTop*bgHt + 0.5);
    LINE_P(G1, bgL, bgY, bgR, bgY, #E1E4EBh);
    bgStr := cltCm(STRING(bgV, 2, 0));
    TEXTOUT_P(bgStr, G1, MAX(0, bgL - 4 - 6*SIZE(bgStr)), bgY - 5, 1, #5A5A5Ah);
    bgV := bgV + bgStp;
    bgI := bgI + 1;
  END;
  // ---- the bars ----
  FOR bgI FROM 1 TO bgNb DO
    bgC := bgCnt(bgI);
    IF bgC > 0 THEN
      bgX0 := cltBx(bgLo + (bgI - 1)*bgWd, bgL, bgSpan);
      bgX1 := MAX(bgX0, cltBx(bgLo + bgI*bgWd, bgL, bgSpan) - 1);   // a 1-pixel gap between bars
      bgH := MAX(1, IP(bgC/bgTop*bgHt + 0.5));
      IF bgW == 1 THEN
        bgE := #003CC8h; bgF := #AACDFFh;          // the population: blue, as on the dashboard
      ELSE
        // the means: green within 1 SE of mu, orange within 2, red
        // beyond, as on the dashboard (the 68-95 rule for the means)
        bgD := ABS(bgLo + (bgI - 0.5)*bgWd - cltMu)*bgZs;
        bgE := #008C3Ch; bgF := #A0DCB0h;
        IF bgD > 1 THEN bgE := #FF4500h; bgF := #FFC08Ch; END;
        IF bgD > 2 THEN bgE := #FF0000h; bgF := #F5A0A0h; END;
      END;
      RECT_P(G1, bgX0, bgB - bgH, bgX1, bgB, bgE, bgF);
    END;
  END;
  // ---- the shape the population was drawn from (black), read from the
  // expected counts that cltDenCache keeps for the dashboard's 301
  // columns: the column of the same x value, so nothing is evaluated ----
  IF bgW == 1 AND cltDenOn > 0 AND SIZE(cltDenEx) == cWid + 1 THEN
    bgPrev := -1;
    FOR bgI FROM 0 TO bgSpan DO
      bgC := cltDenEx(1 + IP(bgI/bgSpan*cWid + 0.5));
      bgY := bgB - IP(MIN(bgC, bgTop)/bgTop*bgHt + 0.5);
      bgX0 := bgL + bgI;
      IF cltDenOn == 2 THEN
        LINE_P(G1, bgX0, bgY - 1, bgX0, bgY, #000000h);   // a pmf: flat, not joined
      ELSE
        IF bgPrev >= 0 THEN LINE_P(G1, bgX0 - 1, bgPrev, bgX0, bgY, #000000h); END;
        bgPrev := bgY;
      END;
    END;
  END;
  // ---- the curve the CLT predicts for the means, N(mu, sigma/sqrt n),
  // as expected counts per bar, within 4.5 SEs of mu (the table cltPhi
  // gives phi(z)) ----
  IF bgW == 2 AND cltOver AND cltSg > 0 AND cltMade > 0 THEN
    bgSc := cltMade*cltMW;                        // means x bar width
    bgPrev := -1;
    FOR bgI FROM 0 TO bgSpan DO
      bgV := cltPLo + bgI/bgSpan*(cltPNb*cltPW);  // the x value at this column
      bgD := ABS(bgV - cltMu)*bgZs;               // its distance from mu, in SEs
      IF bgD < 4.5 THEN
        bgC := cltPhi(IP(bgD*50 + 0.5) + 1)*bgZs*bgSc;
        bgY := bgB - IP(MIN(bgC, bgTop)/bgTop*bgHt + 0.5);
        IF bgPrev >= 0 THEN LINE_P(G1, bgL + bgI - 1, bgPrev, bgL + bgI, bgY, #003CC8h); END;
        bgPrev := bgY;
      ELSE
        bgPrev := -1;
      END;
    END;
  END;
  // ---- the population mean, dotted green, and the two axes ----
  bgX0 := cltBx(cltMu, bgL, bgSpan);
  FOR bgI FROM bgT + 12 TO bgB STEP 3 DO PIXON_P(G1, bgX0, bgI, #008C3Ch); END;
  LINE_P(G1, bgL, bgT, bgL, bgB, #000000h);
  LINE_P(G1, bgL, bgB, bgR, bgB, #000000h);
  // ---- the legend in the box's top row, which no bar reaches ----
  IF bgW == 1 THEN
    bgStr := "μ = " + cltCm(cltF(cltMu, bgDP)) + "  σ = " + cltCm(cltF(cltSg, bgDP));
    TEXTOUT_P(bgStr, G1, bgR - 6*SIZE(bgStr), bgT + 1, 1, #003CC8h);
  ELSE
    IF cltOver AND cltSg > 0 THEN
      bgStr := "curve = N(μ, σ/√n)";
      TEXTOUT_P(bgStr, G1, bgR - 6*SIZE(bgStr), bgT + 1, 1, #003CC8h);
    END;
  END;
  // ---- the x-axis: the dashboard's ticks and labels, wider apart; a
  // label that would touch the one before it is left out ----
  bgStp := cltNice((bgHi - cltPLo)/6, 1);
  bgDec := MAX(0, -FLOOR(LOG(bgStp)));
  bgV := CEILING(cltPLo/bgStp)*bgStp;
  bgI := 0;
  bgXs := -10;                                    // where the last label drawn ends
  WHILE bgV <= bgHi + bgStp/1000 AND bgI < 20 DO
    bgX0 := cltBx(bgV, bgL, bgSpan);
    LINE_P(G1, bgX0, bgB + 1, bgX0, bgB + 3, #5A5A5Ah);
    bgStr := cltCm(cltF(bgV, bgDec));
    bgX1 := MAX(0, MIN(319 - 6*SIZE(bgStr), bgX0 - 3*SIZE(bgStr)));
    IF bgX1 >= bgXs + 4 THEN
      TEXTOUT_P(bgStr, G1, bgX1, bgB + 5, 1, #5A5A5Ah);
      bgXs := bgX1 + 6*SIZE(bgStr);
    END;
    bgV := bgV + bgStp;
    bgI := bgI + 1;
  END;
  // ---- two lines under the plot: what a bar counts, and a number ----
  IF bgW == 1 THEN
    IF cltDenOn > 0 THEN
      TEXTOUT_P("Each bar counts members; black line: the shape.", G1, 6, 190, 1, #003CC8h);
    ELSE
      TEXTOUT_P("Each bar counts the members in its range of x.", G1, 6, 190, 1, #003CC8h);
    END;
    TEXTOUT_P("Pop and Means use the same x-axis: compare widths.", G1, 6, 202, 1, #5A5A5Ah);
  ELSE
    TEXTOUT_P("Each bar counts sample means, not members.", G1, 6, 190, 1, #C800C8h);
    IF cltMade >= 2 THEN
      bgStr := "SD of " + CHAR(57344) + "'s = " + cltCm(cltF(cltMS, cltDecFor(cltSg/cltK))) + "; σ/√n = " + cltCm(cltF(cltSg/cltK, cltDecFor(cltSg/cltK))) + " (standard error)";
      TEXTOUT_P(bgStr, G1, 6, 202, 1, #000000h);
    ELSE
      TEXTOUT_P("Only one mean so far: draw more samples.", G1, 6, 202, 1, #000000h);
    END;
  END;
  cltPgBtns(bgW);                                 // Pop, Means, Esc = back, Back
  BLIT_P(G0, 0, 0, G1);                           // show the finished page
  RETURN 1;
END;
''')

# 14. the plots' loop: CentralLimit's own plot, no Plot view to remember
sub('''    IF pgW == 2 AND cltMade == 0 THEN pgW := 1; END;
    cltPlot := pgW;
    IF cltBuiltin() == 0 THEN RETURN 1; END;     // no population: it said so
    cltPlSn := 1;                                // the Prime's Plot view is now the app's view
    cltPgBtns(pgW);
''', '''    IF pgW == 2 AND cltMade == 0 THEN pgW := 1; END;
    IF cltBig(pgW) == 0 THEN RETURN 1; END;      // no population: it said so
''')

# 15. the opening page and help page 2
sub('''  TEXTOUT_P("Build a population of any shape (D1).", G1, 14, 40, 2, #000000h);
  TEXTOUT_P("Draw many samples of size n from it", G1, 14, 56, 2, #000000h);
  TEXTOUT_P("and keep each sample's MEAN (in D2).", G1, 14, 72, 2, #000000h);
''', '''  TEXTOUT_P("Build a population of any shape.", G1, 14, 40, 2, #000000h);
  TEXTOUT_P("Draw many samples of size n from it", G1, 14, 56, 2, #000000h);
  TEXTOUT_P("and keep each sample's MEAN.", G1, 14, 72, 2, #000000h);
''')
sub('''  TEXTOUT_P("View menu: dashboard and settings.", G1, 14, 150, 2, #008000h);
  TEXTOUT_P("Plot key: the app's own histogram.", G1, 14, 166, 2, #008000h);
''', '''  TEXTOUT_P("Dashboard: Menu (or Enter) for settings,", G1, 14, 150, 2, #008000h);
  TEXTOUT_P("plots and Help; Esc to leave the program.", G1, 14, 166, 2, #008000h);
''')
sub('''  TEXTOUT_P("Esc (or Menu, Leave) leaves the dashboard.", G1, 8, 206, 1, #000000h);
''', '''  TEXTOUT_P("Esc (or Menu, Leave) leaves CentralLimit.", G1, 8, 206, 1, #000000h);
''')

# 16. the dashboard's menu: items 6 and 7 are CentralLimit's own plots
sub('''    "Plot population (built-in)", "Plot sample means (built-in)",
''', '''    "Plot population", "Plot sample means",
''')
sub('''  // beta ver03: the Prime's own histogram, with buttons to switch and to come
  // back; the dashboard goes on afterwards (it used to be left here)
''', '''  // beta ver03: a histogram with buttons to switch and to come back; the
  // dashboard goes on afterwards.  beta ver05: drawn by CentralLimit (cltBig)
''')

# 17. the dashboard's loop: no Plot view to draw over when it ends
sub('''      IF dlK == 30 THEN dlGo := cltMenu(); END;                         // Enter
    END;
  END;
  // beta ver03: after a plot of the menu, the Prime's Plot view is the
  // app's view, and the calculator showed it under a picture of the
  // dashboard when the program ended.  Draw the Numeric view (D1, D2).
  IF cltPlSn THEN cltPlSn := 0; STARTVIEW(2, 1); END;
END;
''', '''      IF dlK == 30 THEN dlGo := cltMenu(); END;                         // Enter
    END;
  END;
END;
''')

# 18. the app's routines give way to the program's entry point
i = src.index('''// ------------------------------------------------------------
// THE APP ITSELF
// ------------------------------------------------------------
''')
assert src.endswith('''VIEW "Help", cltVHelp()
BEGIN
  cltHelp();
END;
''')
assert src.count('VIEW "') == 9 and src.count('STARTVIEW') == 4, (src.count('VIEW "'), src.count('STARTVIEW'))
src = src[:i] + '''// ------------------------------------------------------------
// THE PROGRAM ITSELF (beta ver05: an ordinary program, not an app)
// ------------------------------------------------------------

// beta ver05: the line that the Program Catalog shows when CentralLimit
// ends: where the population and the sample means were left, and what
// they are.  The catalog shows it in a box of five lines; the verify
// script sets the longest line this can make, and it takes five.
cltSummary()
BEGIN
  LOCAL suS;
  IF cltPop == 0 THEN RETURN "No population was chosen."; END;
  suS := "Population in CLT_POP (" + cltName(cltPop) + ", N = " + cltCm(STRING(cltNpop, 2, 0)) + "); ";
  IF cltMade == 0 THEN RETURN suS + "no sample means yet"; END;
  IF cltMade == 1 THEN RETURN suS + "1 mean of n = " + cltCm(STRING(cltK*cltK, 2, 0)) + " in CLT_MEANS"; END;
  RETURN suS + cltCm(STRING(cltMade, 2, 0)) + " means of n = " + cltCm(STRING(cltK*cltK, 2, 0)) + " in CLT_MEANS";
END;

// Run CentralLimit: the opening page; then, when there is no
// population yet, the shape menu; then the dashboard, until Esc (or
// Menu, Leave).  A population that is refused, or a shape menu left
// with Esc, still leads to the dashboard, which says "No population
// yet" and offers the menu.  On the way out the population and the
// means are copied to CLT_POP and CLT_MEANS for Home.
EXPORT CentralLimit()
BEGIN
  HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;   // Round 18: the book's four Home settings, left on
  IF cltMade == 0 THEN cltK := 1; END;   // beta 2: a fresh start begins at n = 1
  cltFirst1 := 1;                        // the first single sample gets its caption
  cltWelcome();
  IF cltRecover() == 0 THEN cltChoosePop(); END;
  cltDashLoop();
  CLT_POP := cltD1;                      // the population, for Home ...
  CLT_MEANS := cltD2;                    // ... and the sample means
  IF cltPop == 0 THEN CLT_POP := {}; CLT_MEANS := {}; END;
  RETURN cltSummary();
END;
'''
COUNT[0] += 1

# ---------------------------------------------------------------------------------------------------------------------
import re  # noqa: E402


def code_only(text):
    """the code of each line: no comment line, no comment at a line's end, and every string emptied"""
    out = []
    for line in text.split('\n'):
        s = line.strip()
        if not s or s.startswith('//'):
            continue
        out.append(re.sub(r'"[^"\n]*"', '""', line).split('//')[0])
    return out


CODE = code_only(src)
for gone in (r'\bSTARTVIEW\b', r'\bcltPlSn\b', r'\bcltPlot\b', r'\bcltBuiltin\b', r'^VIEW\b', r'^START\(\)',
             r'^RESET\(\)', r'^Plot\(\)', r'\bH1\b', r'\bH2\b', r'\bHwidth\b', r'\bCHECK\(', r'\bUNCHECK\('):
    hits = [l for l in CODE if re.search(gone, l.strip())]
    assert not hits, (gone, hits)
TOK = r'(?<![A-Za-z0-9_])D%d(?![A-Za-z0-9_])'
assert not [l for l in CODE if re.search(TOK % 2, l)], 'D2 is neither read nor written'
d1 = [l.strip() for l in CODE if re.search(TOK % 1, l)]
# D1 is read by cltDataMsg (six lines) and by item 6 of the shape menu (its size, and the copy); nothing writes it
assert len(d1) == 8 and not [l for l in d1 if re.search(r'(?<![A-Za-z0-9_])D1\s*(\(\s*\w+\s*\))?\s*:=', l)], d1
assert src.startswith('#pragma mode( separator(.,;) integer(h32) )\n// ====')
io.open(NEW, 'w', encoding='utf-8', newline='\n').write(src)
print('%s written: %d replacements, %d lines, %d characters' % (NEW, COUNT[0], src.count('\n') + 1, len(src)))
