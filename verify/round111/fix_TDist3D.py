from pk import *
S = Prg('TDist3D', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 111: the four-point standard (verify/standard/README.md).
//   * A sentence under each view says what the slice shows: "nu = 3: 13.9% of t-values fall beyond +/-2 (normal
//     curve: 4.6%)".  The two angles stand in words at the top left.
//   * The numbers have a white ground, so the surface no longer runs through them; the axes carry numbers; the
//     name of the normal curve stays on the screen at every angle.  The picture is a sixth smaller to make room.
//   * The Curves view keeps its eleven curves in G2: the first picture takes as long as before, and each one after
//     it a quarter.  A key without a job draws nothing.
//   * The opening page comes at once and says "Working out the curves" while it does.  Frame timing says so too,
//     and puts the surface back as it was.
//   * "nu- and nu+ move the red slice up the ladder" is right for nu+ only: reworded.  "by nu = 10 the curve is
//     nearly normal" stood under numbers that say it is not (7.3% against 4.6%): nu = 30, as in the help.
//   * Keys and the finger are let go before a form or a message.  A page of words, a page of limits and sources.
''')
r('LOCAL tdNS, tdTS, tdFS, tdDg, tdMin, tdInf;', 'LOCAL tdG2, tdNew;\n//  beta ver03: tdG2 is 1 once G2 holds the still part of the curves\n//  view; tdNew is 1 when the next pass of the main loop has to draw\nLOCAL tdNS, tdTS, tdFS, tdDg, tdMin, tdInf;')
r('LOCAL tdPM, tdSq;', 'LOCAL tdPM, tdTimes;')
r(', tdPM plus-or-minus, tdSq a superscript 2 --\n//  built', ', tdPM plus-or-minus, tdTimes a multiplication sign --\n//  built')
r(' tdSq := CHAR(178);', ' tdTimes := CHAR(215);')
# ---- letting go of keys and finger
r('''// Keep theta between 0 and 360 degrees (2 pi) after a turn.
''', '''// beta ver03: let go of keys and finger before a form or a message
tdQuiet()
BEGIN
  tdDrain();
  REPEAT UNTIL GETKEY == -1;
END;

// Keep theta between 0 and 360 degrees (2 pi) after a turn.
''')
# ---- the sentence, labels of the axes
S.cut('// The slice\'s numbers: four lines', '// ------------------------------------------------------------\n// THE 3-D VIEW: floor', '''// The slice's numbers: four lines from x = rdX, at the top.  The 3-D
// view puts them top right; the curves view puts them top left, above
// its plot box.  beta ver03: on a white ground, whatever is behind.
tdReadout(rdX)
BEGIN
  RECT_P(G1, rdX - 3, 0, rdX + 143, 54, #FFFFFFh, #FFFFFFh);
  TEXTOUT_P(tdNS + " = " + tdNuS(tdNu), G1, rdX, 3, 2, tdRED, 110);
  TEXTOUT_P("peak " + tdF(tdSPk, 3), G1, rdX, 18, 1, tdGRAY, 110);
  TEXTOUT_P("t crit " + tdF(tdSCr, 3) + " (z 1.960)", G1, rdX, 30, 1, tdRED, 143);
  TEXTOUT_P("beyond " + tdPM + "2: " + tdF(tdSP2, 3) + " (z 0.046)", G1, rdX, 42, 1, tdRED, 143);
END;

// beta ver03: what the slice shows, in a sentence for both views
tdSay()
BEGIN
  RETURN tdNS + " = " + tdNuS(tdNu) + ": " + tdF(100 * tdSP2, 1) + "% of t-values fall beyond " + tdPM + "2 (normal curve: 4.6%).";
END;

// beta ver03: a small gray label of the 3-D view, drawn only where no
// other words stand (they are at the top and in the two bottom lines)
tdLab(lbS, lbX, lbY, lbW)
BEGIN
  IF lbX < 1 OR lbX + lbW > 319 OR lbY > 178 THEN RETURN 0; END;
  IF lbY < 56 AND lbX + lbW > 172 THEN RETURN 0; END;
  IF lbY < 28 THEN RETURN 0; END;
  TEXTOUT_P(lbS, G1, lbX, lbY, 1, tdGRAY, lbW);
  RETURN 1;
END;


''')
r('''  TEXTOUT_P("t", G1, tdPrjX(7.6, 0) - 3, tdPrjY(7.6, 0, 0) - 6, 1, tdGRAY, 10);
  TEXTOUT_P(tdNS, G1, tdPrjX(-6, 11.8) - 3, tdPrjY(-6, 11.8, 0) - 6, 1, tdGRAY, 10);
''', '''  tdLab("t", tdPrjX(7.8, 0) - 3, tdPrjY(7.8, 0, 0) - 6, 10);
  tdLab(tdNS, tdPrjX(-6, 12.6) - 3, tdPrjY(-6, 12.6, 0) - 6, 10);
  // beta ver03: numbers at t = -4, 0, 4 and nu = 2, 6, 10
  FOR d3M FROM -4 TO 4 STEP 4 DO
    d3V := IFTE(d3M < 0, tdMin + "4", STRING(d3M, 2, 0));
    tdLab(d3V, tdPrjX(d3M, -1.4) - IFTE(d3M < 0, 6, 3), tdPrjY(d3M, -1.4, 0) - 5, 14);
    tdLab(STRING(d3M + 6, 2, 0), tdPrjX(-7.3, d3M + 6) - IFTE(d3M == 4, 6, 3), tdPrjY(-7.3, d3M + 6, 0) - 5, 14);
  END;
''')
r('''  // its name sits to the LEFT of its peak, clear of the readouts top right
  TEXTOUT_P("N(0,1), " + tdNS + " = " + tdInf, G1, tdPrjX(0, 10.8) - 84, tdPrjY(0, 10.8, 0.399) - 11, 1, tdGRAY, 80);
''', '')
r('''  // ---- readouts top right, the angles bottom left, a message bottom
  //      right: the corners the surface leaves clear at the starting
  //      angles (its back edge rises into the top left) ----
''', '''  // the normal curve's name, to the left of its peak; beta ver03: on the
  // screen at every angle, and drawn after the surface
  d3X := MAX(2, MIN(236, tdPrjX(0, 10.8) - 84));
  d3Y := MAX(28, tdPrjY(0, 10.8, 0.399) - 11);
  IF d3X > 91 AND d3Y < 56 THEN d3X := 91; END;
  RECT_P(G1, d3X - 1, d3Y, d3X + 74, d3Y + 11, #FFFFFFh, #FFFFFFh);
  TEXTOUT_P("N(0,1), " + tdNS + " = " + tdInf, G1, d3X, d3Y, 1, tdGRAY, 80);
  // ---- readouts top right, the angles top left, what the slice shows
  //      in two lines at the bottom, all on a white ground (ver03) ----
''')
S.cut('''    IF tdNu > 10 THEN
      TEXTOUT_P(tdNS + " is past the back edge"''', '''  BLIT_P(G0, 0, 0, G1);
  tdMenuBar();
END;


// ------------------------------------------------------------
// THE CURVES VIEW''', '''  ELSE
    RECT_P(G1, 173, 0, 319, 33, #FFFFFFh, #FFFFFFh);
    TEXTOUT_P("Student's t, f(t; " + tdNS + ")", G1, 176, 3, 2, tdBLUE, 143);
    TEXTOUT_P("t across, " + tdNS + " 0.5" + tdMin + "10 away", G1, 176, 21, 1, tdGRAY, 143);
  END;
  RECT_P(G1, 0, 0, 170, 27, #FFFFFFh, #FFFFFFh);
  TEXTOUT_P("Turned " + tdDeg(tdTh) + ", seen from " + tdDeg(tdPh) + " up", G1, 4, 3, 1, tdGRAY, 166);
  IF DIM(tdMsg) > 0 THEN
    TEXTOUT_P(tdMsg, G1, 4, 15, 1, tdRED, 166);
  ELSE
    IF tdDrag == 1 AND tdCrs == 1 THEN
      TEXTOUT_P("13" + tdTimes + "6 while dragging", G1, 4, 15, 1, tdGRAY, 166);
    END;
  END;
  RECT_P(G1, 0, 190, 319, 217, #FFFFFFh, #FFFFFFh);
  IF tdSlc == 1 THEN
    TEXTOUT_P(tdSay(), G1, 4, 191, 1, tdRED, 312);
  ELSE
    TEXTOUT_P("Each line across is one t-curve; " + tdNS + " is its degrees of freedom.", G1, 4, 191, 1, tdBLUE, 312);
  END;
  IF tdSlc == 1 AND tdNu > 10 THEN
    TEXTOUT_P("It lies beyond " + tdNS + " = 10, off the surface. Curves shows it.", G1, 4, 204, 1, tdGRAY, 312);
  ELSE
    TEXTOUT_P("Small " + tdNS + ": low peak, heavy tails. Large " + tdNS + ": close to normal.", G1, 4, 204, 1, tdGRAY, 312);
  END;
''')
# ---- the curves view: the still part once, in G2
r('''tdDrawCv()
BEGIN
  LOCAL dcI, dcJ, dcX, dcY, dcLy, dcC;
  LOCAL dcS, dcV, dcT;
  DIMGROB_P(G1, 320, 240, #FFFFFFh);
''', '''tdDrawCv()
BEGIN
  LOCAL dcI, dcJ, dcX, dcY, dcLy, dcC;
  LOCAL dcS, dcV, dcT;
  DIMGROB_P(G1, 320, 240, #FFFFFFh);
  IF tdG2 == 0 THEN                    // beta ver03: once per run, then kept
''')
r('''  // ---- the slice in red, two pixels thick, with its critical
''', '''  DIMGROB_P(G2, 320, 240, #FFFFFFh);
  BLIT_P(G2, 0, 0, G1);
  tdG2 := 1;
  ELSE
  BLIT_P(G1, 0, 0, G2);
  END;
  // ---- the slice in red, two pixels thick, with its critical
''')
r('''  dcT := "Heavier tails at small " + tdNS + "; by " + tdNS + " = 10 the curve is nearly normal";
  IF DIM(tdMsg) > 0 THEN dcT := tdMsg; END;
  TEXTOUT_P(dcT, G1, 4, 203, 1, tdGRAY, 312);
''', '''  dcT := "Small " + tdNS + ": low peak, heavy tails. By " + tdNS + " = 30, close to normal.";
  IF tdSlc == 1 THEN dcT := tdSay(); END;
  IF DIM(tdMsg) > 0 THEN dcT := tdMsg; END;
  TEXTOUT_P(dcT, G1, 4, 203, 1, IFTE(tdSlc == 1, tdRED, tdGRAY), 312);
''')
# ---- nu by hand, timing, menu
r('''  anV := tdNu;
  anL := tdNS + " =";
''', '''  anV := tdNu;
  anL := tdNS + " =";
  tdQuiet();
''')
r('''    IF anV < 0.5 OR anV > 1000 THEN
      MSGBOX(''', '''    IF anV < 0.5 OR anV > 1000 THEN
      tdQuiet();
      MSGBOX(''')
r('''  LOCAL tmP;
  tmV := tdView; tmK := tdCrs;
''', '''  LOCAL tmP, tmH;
  tmV := tdView; tmK := tdCrs; tmH := tdTh;
  RECT_P(G0, 30, 90, 290, 130, tdORNG, tdLORN);
  TEXTOUT_P("Timing fifteen pictures ...", G0, 60, 103, 2, tdORNG, 224);
  WAIT(1);
''')
r('FOR tmI FROM 1 TO 5 DO tdDrawCv(); END;', 'FOR tmI FROM 1 TO 5 DO tdG2 := 0; tdDrawCv(); END;')
r('''  tdCrs := tmK; tdView := tmV;
  tdNormTh();
''', '''  tdCrs := tmK; tdView := tmV; tdTh := tmH;
  tdQuiet();
''')
# ---- help
for i in (1, 2, 3, 4): r('help %d/4' % i, 'help %d/6' % i)
for i in (1, 2, 3): r('"%d/4, tap' % i, '"%d/6, tap' % i)
r('''"Slice: on or off.  Reset: " + tdTS + " = 35" + tdDg + ", " + tdFS + " = 30" + tdDg + ", " + tdNS + " = 3."''', '''"Slice: on or off.  Reset: turned 35" + tdDg + ", seen from 30" + tdDg + " up, " + tdNS + " = 3."''')
r('''  tdPgEnd("4/4, tap or key = back to the surface");
''', '''  hpK := tdPgEnd("4/6, tap or key = next page, Esc = back");
  IF hpK == 4 THEN RETURN; END;
  // ---- 5: the words (beta ver03) ----
  tdPage("TDist3D help 5/6: The words", tdMAG, tdLMAG);
  tdLn("Degrees of freedom, " + tdNS + ": how much the sample tells you about the", 32, tdMAG);
  tdLn("spread. For the mean of one sample it is (n " + tdMin + " 1).", 45, tdMAG);
  tdLn("Density: the height of a curve. A height is not a probability;", 62, #000000h);
  tdLn("the area under the curve between two values is.", 75, #000000h);
  tdLn("t crit, the critical value: 95 % of t-values lie between", 92, tdRED);
  tdLn(tdMin + "t crit and +t crit.", 105, tdRED);
  tdLn("Tail: the part of the curve far from 0. Heavy tails mean that", 122, #000000h);
  tdLn("values far from 0 come up more often.", 135, #000000h);
  tdLn("N(0,1), the z-curve: the normal curve with mean 0 and SD 1.", 152, tdBLUE);
  tdLn("A t-curve comes closer to it as " + tdNS + " grows.", 165, tdBLUE);
  tdLn("Slice: the one t-curve drawn in red, with its numbers.", 182, tdGRN);
  hpK := tdPgEnd("5/6, tap or key = next page, Esc = back");
  IF hpK == 4 THEN RETURN; END;
  // ---- 6: limits, sources (beta ver03) ----
  tdPage("TDist3D help 6/6: Limits and sources", tdGRAY, tdLGRY);
  tdLn("The surface shows " + tdNS + " from 0.5 to 10 and t from " + tdMin + "6 to 6. The slice", 32, #000000h);
  tdLn("takes any " + tdNS + " from 0.5 to 1,000. At 1,000, t crit is 1.962.", 45, #000000h);
  tdLn("The curves come from the calculator's own STUDENT functions,", 62, #000000h);
  tdLn("compared with the t functions of the software R.", 75, #000000h);
  tdLn("A teaching aid. The curves describe t only when the values", 92, tdRED);
  tdLn("come at random from a normal population.", 105, tdRED);
  tdLn("Sources: Student (W. S. Gosset), The probable error of a mean,", 122, tdBLUE);
  tdLn("Biometrika 6 (1908), 1" + tdMin + "25. R. A. Fisher, Applications of", 135, tdBLUE);
  tdLn("Student's distribution, Metron 5 (1925), 90" + tdMin + "104.", 148, tdBLUE);
  tdLn("TDist3D beta ver03, December 2026. Roger D. Metcalf,", 182, tdGRAY);
  tdLn("written with AI assistance (Anthropic Claude).", 195, tdGRAY);
  tdPgEnd("6/6, tap or key = back to the surface");
''')
r('// HELP: four drawn pages.', '// HELP: six drawn pages.')
# ---- init, opening page, main loop
r('tdST := 14; tdSN := 14; tdK := 250; tdCX3 := 160;', 'tdST := 11.5; tdSN := 11.5; tdK := 205; tdCX3 := 146;   // beta ver03: 14, 14, 250, 160 until now')
r("// half the floor's diagonal, 109 px", "// half the floor's diagonal, 90 px"); r("// the back edge's depth, 70 px", "// the back edge's depth, 58 px"); r("// the top of the height scale, 100 px", "// the top of the height scale, 82 px")
r('tdBT := 3; tdBB := 215;', 'tdBT := 24; tdBB := 181;                         // ver03: two lines of words below')
r('''  tdNu := 3;
  tdCache();
  tdSlice();
  TD_NU := tdNu;
''', '''  tdNu := 3;
  tdG2 := 0; tdNew := 1;
  TD_NU := tdNu;                                   // tdWelcome works out the curves
''')
S.cut('// The opening page: what the picture', '// ------------------------------------------------------------\n// MAIN: the live surface', '''// The opening page: what the program is for and what to do first.
// beta ver03: it is on the screen while the curves are worked out.
tdWelPg(wpS)
BEGIN
  DIMGROB_P(G1, 320, 240, #FFFFFFh);
  RECT_P(G1, 4, 4, 315, 235, tdORNG, tdLORN);
  TEXTOUT_P("Student's t, as a surface", G1, 12, 8, 3, tdBLUE, 296);
  TEXTOUT_P("With a small sample you use a t-curve, not the normal curve.", G1, 12, 34, 1, #000000h, 298);
  TEXTOUT_P("This program shows how much that matters.", G1, 12, 47, 1, #000000h, 298);
  TEXTOUT_P("Each line across is one t-curve. Its shape depends on the", G1, 12, 65, 1, tdMAG, 298);
  TEXTOUT_P("degrees of freedom " + tdNS + ", which is (n " + tdMin + " 1) for one sample. Small " + tdNS, G1, 12, 78, 1, tdMAG, 298);
  TEXTOUT_P("in front: heavy tails, so large t-values come up more often.", G1, 12, 91, 1, tdMAG, 298);
  TEXTOUT_P("The red curve is the one whose numbers you see: its peak, the", G1, 12, 109, 1, tdBLUE, 298);
  TEXTOUT_P("critical value t crit, and how often t is beyond " + tdPM + "2.", G1, 12, 122, 1, tdBLUE, 298);
  TEXTOUT_P("What to do: press " + tdNS + "+ a few times and watch t crit fall toward", G1, 12, 140, 1, tdRED, 298);
  TEXTOUT_P("1.960. Then press Curves to see all the curves flat.", G1, 12, 153, 1, tdRED, 298);
  TEXTOUT_P("Drag a finger to turn the surface; the arrows work too.", G1, 12, 171, 1, tdGRN, 298);
  TEXTOUT_P("Menu (or Enter) has six pages of help.", G1, 12, 184, 1, tdGRN, 298);
  TEXTOUT_P(wpS, G1, 12, 206, 1, tdFOOT, 296);
  TEXTOUT_P("TDist3D beta ver03, December 2026", G1, 12, 220, 1, tdGRAY, 296);
  BLIT_P(G0, 0, 0, G1);
END;

tdWelcome()
BEGIN
  tdWelPg("Working out the curves ...");
  tdCache();
  tdSlice();
  tdWelPg("Any key or tap = start");
  tdWaitAny();
END;


''')
r('''    tdDrain();
    tdShow();
    tdMsg := "";                       // a message lasts one frame
''', '''    tdDrain();
    // beta ver03: only after a change; a key without a job draws nothing
    IF tdNew == 1 THEN tdShow(); END;
    tdNew := 0;
    tdMsg := "";                       // a message lasts one frame
''')
r('IF tdView == 1 THEN tdDrag3D(mnX, mnY); ELSE tdTapCv(mnX, mnY); tdDrain(); END;', 'IF tdView == 1 THEN tdNew := tdDrag3D(mnX, mnY); ELSE tdNew := tdTapCv(mnX, mnY); tdDrain(); END;')
r('''        // arrows turn (theta)''', '''        IF mnK == 7 OR mnK == 8 OR mnK == 2 OR mnK == 12 THEN tdNew := 1; END;
        // arrows turn (theta)''')
r('''    IF mnAct == 1 THEN tdSlc''', '''    IF mnAct > 0 THEN tdNew := 1; END;
    IF mnAct == 1 THEN tdSlc''')
S.save()
META = dict(changed=[
 ('A sentence under each view.', '"ν = 3: 13.9% of t-values fall beyond ±2 (normal curve: 4.6%)." The first screen had only numbers in a corner.'),
 ('The numbers can be read at every angle.', 'They stand on a white ground; before, after two or three presses of an arrow the surface ran through them.'),
 ('Numbers on the axes,', 'the name of the normal curve on the screen at every angle, and the two angles in words: "Turned 35°, seen from 30° up".'),
 ('"By ν = 30, close to normal"', 'replaces "by ν = 10 the curve is nearly normal", which stood under 7.3% against 4.6% beyond ±2.'),
 ('The Curves view answers faster.', 'Its eleven curves are drawn once and kept: the first picture takes about 1.3 s on a G1, each one after it a quarter of that. A key without a job draws nothing.'),
 ('The opening page appears at once,', 'says what the program is for and what to do first, and shows "Working out the curves ..." while it works.'),
 ('Frame timing puts the surface back.', 'It left it turned by 20°, and said nothing while it ran.'),
 ('Six help pages:', 'the words, and the limits and sources, are new. "ν− and ν+ move the red slice up the ladder" was right for ν+ only and is gone.')],
 fixed=[('The surface ran through the numbers after a few turns', 'They were placed for the opening angle only'),
  ('"By ν = 10 the curve is nearly normal"', 'A sentence that nobody had held against the numbers above it'),
  ('Frame timing left the surface turned by 20°', 'The angle was not put back'),
  ('The name of the normal curve ran off the left edge at some angles', 'Placed for the opening angle only')],
 steps=['The opening page shows "Working out the curves ..." first and "Any key or tap = start" after it. Every line is whole.', 'The surface: two lines of words under it, "Turned 35°, seen from 30° up" at the top left, numbers −4, 0, 4 and 2, 6, 10 on the axes.', 'Turn it with Right all the way round and tilt it with Up and Down: the four numbers at the top right can be read at every angle.', 'Curves: the first picture takes about a second, then ν+ answers at once. Press a key without a job: nothing happens.', 'Menu, Frame timing: a box says so while it runs; note the three times. The surface stands as before.', 'Menu, Set ν exactly: 0.4 and 1,001 are refused in words; 7.126 gives ν = 7.13.', 'Help 1 to 6: every line is whole.'],
 choices=[('The surface stops at ν = 10', 'beyond it the curves lie within a pixel of each other; the Curves view shows any ν up to 1,000')],
 limits='The times are worked out from the number of statements, not measured on a calculator.',
 book=['A picture of the 3-D view, of the Curves view or of the opening page needs a new capture.', '`docs/tdist3d-guide.md` is brought up to date with this version.'],
 same='No height, peak, t crit or probability changed.')
