"""fix_ScatterLab.py: builds ScatterLab beta ver05 from beta ver04 (round 123)"""
from pk import *
S = Prg('ScatterLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 123: ESC ASKS BEFORE IT DROPS YOUR POINTS.  Roger, 22 Dec 2026, of the eleven changes
//   that the testing had brought up: "Make all 11".  Esc while adding points ended the program and lost the points.
//   When the points are the student's own (tapped or typed, or a data set that was changed) and were not saved to C1
//   and C2 as they stand, Esc now asks first: stay, or quit and lose them.  Esc or Cancel in that menu stays.  With no
//   points, an unchanged data set or saved points, Esc quits as before, and so does Quit in the menu.
''')
r('LOCAL slMode, slRes, slLbl, slLblC, slTX, slTY;\n', 'LOCAL slMode, slRes, slLbl, slLblC, slTX, slTY;\nLOCAL slSvX, slSvY;                               // beta ver05: the points as last saved to C1 and C2\n')
r('''// A key.  Returns 0 to quit, 1 to go on.
slKey(kyK)
BEGIN
  IF kyK == 4 THEN                               // Esc
    IF slMode <> 1 THEN slMode := 1; RETURN 1; END;
    RETURN 0;
  END;
''', '''// beta ver05: 1 when leaving would lose points that are the student's own
// (tapped, typed or changed) and are not in C1 and C2 as they stand.
slOwn()
BEGIN
  LOCAL owI;
  IF slN == 0 THEN RETURN 0; END;
  IF slLbl <> "Your points" AND INSTRING(slLbl, ", changed") == 0 THEN RETURN 0; END;
  IF SIZE(slSvX) <> slN THEN RETURN 1; END;
  FOR owI FROM 1 TO slN DO
    IF slX(owI) <> slSvX(owI) OR slY(owI) <> slSvY(owI) THEN RETURN 1; END;
  END;
  RETURN 0;
END;

// beta ver05: Esc in Add.  Returns 0 to quit, 1 to stay.
slLeave()
BEGIN
  LOCAL lvC;
  IF slOwn() == 0 THEN RETURN 0; END;
  lvC := 0;                                      // Cancel stays
  CHOOSE(lvC, "Quit ScatterLab?", {
    "Stay: keep my " + IFTE(slN == 1, "point", slCm(STRING(slN, 2, 0)) + " points"),
    "Quit: lose " + IFTE(slN == 1, "it", "them")});
  IF lvC == 2 THEN RETURN 0; END;
  slMsg1 := "Data > Save keeps your points in C1 and C2.";
  slMc1 := slGRN;
  RETURN 1;
END;

// A key.  Returns 0 to quit, 1 to go on.
slKey(kyK)
BEGIN
  IF kyK == 4 THEN                               // Esc
    IF slMode <> 1 THEN slMode := 1; RETURN 1; END;
    RETURN slLeave();
  END;
''')
r('''  IF scOK == 1 THEN
    MSGBOX("Saved "''', '''  IF scOK == 1 THEN
    slSvX := scA; slSvY := scB;                  // beta ver05
    MSGBOX("Saved "''')
r('  slLbl := "Your points"; slLblC := slGRAY;\n  // beta 2: least squares', '  slLbl := "Your points"; slLblC := slGRAY;\n  slSvX := {}; slSvY := {};\n  // beta 2: least squares')
r('//   Esc          leave Del or Guess; in Add mode, quit\n', '//   Esc          leave Del or Guess; in Add mode, quit (it asks first\n//                when your own points would be lost)\n')
r('    slHT("0 = fit window, Ent = menu, Esc = quit.", 103, slFOOT);\n', '    slHT("0 = fit window, Ent = menu, Esc = quit (it asks before it", 103, slFOOT);\n    slHT("drops points of yours that are not saved).", 115, slFOOT);\n')
r('    slHT("Data > Save puts x in C1 and y in C2.  Then", 118, slGRN);\n    slHT("open Statistics 2Var yourself (Apps key).", 130, slGRN);\n    slHT("Loading needs C1 and C2 to exist: they appear", 142, slGRN);\n    slHT("once Statistics 2Var has been opened.", 154, slGRN);\n',
  '    slHT("Data > Save puts x in C1 and y in C2.  Then open", 130, slGRN);\n    slHT("Statistics 2Var yourself (Apps key).  Loading needs C1", 142, slGRN);\n    slHT("and C2, which exist once 2Var has been opened.", 154, slGRN);\n')
S.save()
META = dict(changed=[('Esc asks before it drops your points.', 'Esc while adding points used to end the program and lose the points. When the points are your own (tapped, typed or changed) and are not saved, it now asks: stay, or quit and lose them. Esc in that menu stays, and a line then says that Data > Save keeps the points. With no points, an unchanged example or saved points, Esc quits as before. So does Quit in the menu.')],
  same='The line, the residuals, the bands and every number are as they were.',
  book=['A sentence that says that Esc quits ScatterLab needs: it asks first when you have points of your own that are not saved.'],
  choice={'Esc while adding points ends the program and drops them': ('Esc while adding points asks before it drops your own points', 'The menu "Quit ScatterLab?", and help page 6')},
  limits='Drags were tried with scripted finger positions, not with a finger.',
  steps=['Tap three points, press Esc: the menu "Quit ScatterLab?" opens. Esc again: the points are still there, with a green line about Data > Save.', 'Data, Save; then Esc: the program ends without asking.', 'Start again, Data, the poverty example, Esc: it ends without asking. The same after dragging one point: it asks.', 'Help page 6: every line is whole.'])
