"""fix_NormExplorer.py: builds NormExplorer beta ver03 from beta ver02 (round 126)"""
from pk import *
S = Prg('NormExplorer', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 126: THREE FAULTS SEEN ON THE VIRTUAL CALCULATOR (22 Dec 2026).
//   * THE POWER PICTURE.  The red cut line ran through the first digit of "x0 = 124.67", so it read 24.67, and the three
//     lines of numbers lay on the second curve.  In a result picture with two curves the numbers stand in two rows
//     between the title and the box now, clear of every line.  So they do with the S-curve on, which ran through the
//     first of them, also in the Explorer; a hint stands in the place of the title there.  Without the S-curve the
//     first line of the column, in the Explorer the first three, has a white ground, for the cut line.
//   * THE NORMAL PROBABILITY PLOT.  The box said what to press in Statistics 1Var, but this program's menu came back over
//     the app and no key reached it.  The program now ends when it opens the app, and the box says so.
//   * THE FIRST SAMPLE WAS THE SAME AFTER EVERY START.  MicroPython's urandom begins at the same place each time the
//     calculator is switched on (N(100, 15), n = 5,000: 99.91 and 15.16 three times out of three).  It is now started
//     from PPL's RANDOM, which differs.
''')
# ---- the corner ----
r('''// character in the small font).
ne_RTxt(rtS, rtY, rtC)
BEGIN
  TEXTOUT_P(rtS, G1, MIN(186, 314 - 6 * DIM(rtS)), rtY, 1, rtC);
END;
''', '''// character in the small font).
// ver03: rtY below 0 stands for a place above the box, where a result
// picture with two curves, and every picture with the S-curve, has its
// numbers: -52, -39, -26, -13 are the
// left and right halves of the two rows at y = 17 and y = 28.
// In the column the first line, and in the Explorer the first three,
// stand on a white ground, because the cut line crosses them.  Not
// with the S-curve on (neHalo = 1), when only the three lines of the
// bands stand there: the ground would wipe the top of the curve out.
// They stand 4 px lower, below its flat top, and the letters have a
// white edge of 1 px.
ne_RTxt(rtS, rtY, rtC)
BEGIN
  LOCAL rtX, rtK;
  rtX := MIN(186, 314 - 6 * DIM(rtS));
  IF rtY < 0 THEN
    rtK := 4 + ROUND(rtY / 13, 0);
    IF rtK == 0 OR rtK == 2 THEN rtX := 4; END;
    TEXTOUT_P(rtS, G1, rtX, 17 + 11 * IP(rtK / 2), 1, rtC);
    RETURN;
  END;
  IF neHalo == 1 THEN
    rtY := rtY + 4;
    TEXTOUT_P(rtS, G1, rtX - 1, rtY, 1, NWHITE);
    TEXTOUT_P(rtS, G1, rtX + 1, rtY, 1, NWHITE);
    TEXTOUT_P(rtS, G1, rtX, rtY - 1, 1, NWHITE);
    TEXTOUT_P(rtS, G1, rtX, rtY + 1, 1, NWHITE);
    TEXTOUT_P(rtS, G1, rtX, rtY, 1, rtC);
    RETURN;
  END;
  IF rtY == 44 OR (NE_KH == 1 AND rtY <= 70) THEN
    RECT_P(G1, rtX - 2, rtY, 309, rtY + 11, NWHITE, NWHITE);
  END;
  TEXTOUT_P(rtS, G1, rtX, rtY, 1, rtC);
END;
''')
r('''  ndRY := 86;
  IF ndFlag == 0 AND (NE_KH == 1 OR ndC2 == 0) THEN ndRY := 44; END;
''', '''  // ver03: a result picture with two curves, and every picture with
  // the S-curve, has them above the box
  ndRY := 86;
  IF ndFlag == 0 THEN ndRY := IFTE(neHalo == 1 OR (NE_KH <> 1 AND ndC2 == 1), -52, 44); END;
''')
# ---- the normal probability plot ----
r('''//  This LEAVES the program: control passes to the Statistics app.
''', '''//  This LEAVES the program: control passes to the Statistics app.
//  ver03: and the program ends, or its menu would lie over the app
//  and no key would reach it: neEnd = 1 ends the menu loop.
''')
r('''  MSGBOX("Opening Statistics 1Var. In Symbolic view set Plot1 to Normal Probability, then press Plot and choose Autoscale.");
  STARTAPP("Statistics 1Var");
END;
''', '''  MSGBOX("NormExplorer ends and Statistics 1Var opens. There: press Symb, set Plot1 to Normal Probability, press Plot, then View and choose Autoscale.");
  STARTAPP("Statistics 1Var");
  neEnd := 1;
END;
''')
r('LOCAL neGrab, neHint, neSweep;', 'LOCAL neGrab, neHint, neSweep, neEnd, neHalo;')
r('''  TEXTOUT_P("Normal PDF Explorer", G1, 90, 4, 2, NBLUE);
''', '''  // ver03: with the S-curve on, the numbers of a shaded area stand
  // under the title, and a hint takes the place of the title
  neHalo := IFTE(ndRef == 2, 1, 0);
  IF neHalo == 0 OR ndMode == 0 OR DIM(neHint) == 0 THEN
    TEXTOUT_P("Normal PDF Explorer", G1, 90, 4, 2, NBLUE);
  END;
''')
r('''    TEXTOUT_P(neHint, G1, 6, 24, 1, neZG);
''', '''    TEXTOUT_P(neHint, G1, 6, IFTE(neHalo == 1 AND ndMode > 0, 4, 24), 1, neZG);
''')
r('''        ne_RTxt("height " + ne_PStr(ndYW, ndHD) + " (density,", ndRY, NBLUE);
        ndRY := ndRY + 13;
        ne_RTxt("not a probability)", ndRY, NBLUE);
        ndRY := ndRY + 13;
''', '''        IF neHalo == 1 THEN                      // ver03: one place above the box
          ne_RTxt("height " + ne_PStr(ndYW, ndHD) + ", not a probability", ndRY, NBLUE);
        ELSE
          ne_RTxt("height " + ne_PStr(ndYW, ndHD) + " (density,", ndRY, NBLUE);
          ndRY := ndRY + 13;
          ne_RTxt("not a probability)", ndRY, NBLUE);
        END;
        ndRY := ndRY + 13;
''')
r('''//   neSweep ............ 1 = animate the shading on the next view
''', '''//   neSweep ............ 1 = animate the shading on the next view
//   neEnd .............. 1 = Statistics 1Var was opened: leave (ver03)
//   neHalo ............. 1 = the S-curve is on: see ne_RTxt (ver03)
''')
r('''  mnRun := 1;
  WHILE mnRun == 1 DO
''', '''  mnRun := 1; neEnd := 0;
  WHILE mnRun == 1 DO
''')
r('''      IF mnPick == 10 THEN ne_HelpPages(1); END;               // Help (A)
    END;
''', '''      IF mnPick == 10 THEN ne_HelpPages(1); END;               // Help (A)
    END;
    IF neEnd == 1 THEN mnRun := 0; END;        // ver03: the app is open
''')
r('''  IF NE_Z == 0 AND NE_X == 0 AND NE_P == 0 THEN RETURN "NormExp: no result this time"; END;
''', '''  // ver03: this box lies over the app that was opened: it says what to do there
  IF neEnd == 1 THEN RETURN "Close this box. Press Symb, Plot1 = Normal Probability, Plot, View, Autoscale."; END;
  IF NE_Z == 0 AND NE_X == 0 AND NE_P == 0 THEN RETURN "NormExp: no result this time"; END;
''')
# ---- the sampler ----
S.cut('# the only generator that ever ran', '# The xorshift32 fallback stays', '''# the only generator that ever ran — three bridge crossings to seed
# it, every histogram.  urandom's random() is the real thing: a
# float in [0, 1).  ver03: it does need a seed, one bridge crossing:
# without one it gives the same numbers after every start of the
# calculator (seen on the Virtual Calculator, 22 Dec 2026).
''')
r('''    from urandom import random as _rand
''', '''    from urandom import random as _rand, seed as _start
    _start(int(float(ppl("RANDOM")) * 1000000000))
''')
r('NormExplorer beta ver02, Dec 2026', 'NormExplorer beta ver03, Dec 2026'); r('NormExplorer beta ver02, December 2026', 'NormExplorer beta ver03, December 2026')
S.save()
