from pk import *
S = Prg('SampDist', 1); r = S.r
S.head('''// beta ver02 (22 Dec 2026): Round 110: the four-point standard (verify/standard/README.md).
//   * Numbers keep the decimals they need: a σ of 0.004 read "0.00", and "0.00/√40 = 0.0006" stood
//     under it (sd_Dec, sd_Num, sd_Se, sd_Bnd).
//   * With μ near 10,000 the bounds that the form itself offered were refused; bounds go to ±20,000 now.
//   * "z = 1.6449 = 5.000%" is "z = 1.6449;  shaded area 5.000%", and a sentence says how many of 100
//     samples have a mean in the shaded part.
//   * After a bound was moved in a one-tail region, Tail could bring back its old value as the second
//     bound; it is made symmetric about μ again.
//   * A bound far outside the curve no longer shrinks the curve to a line: the picture stays and a note
//     says that the bound is outside it.
//   * Watch says that it is working after its drop is skipped (up to 7 s on a G1); the forms name every
//     limit and ask again after a number that is not allowed; Enter on the graph has Help.
//   * An opening page, and a third help page with the words, the limits and the source.
''')
r('''sd_fmtp(pv, dg)
BEGIN''', '''// ---- beta ver02: decimals that fit the number ----
// the fewest decimals from d0 to dx that show sdV exactly; dz when none does
sd_Dec(sdV, d0, dx, dz)
BEGIN
  LOCAL dcK;
  FOR dcK FROM d0 TO MIN(11, dx) DO
    IF ROUND(sdV, dcK) == sdV THEN RETURN dcK; END;
  END;
  RETURN MIN(11, dz);
END;

// the place of the first digit of a number: 2 for 123, -3 for 0.004
sd_Mag(sdV)
BEGIN
  IF sdV == 0 THEN RETURN 0; END;
  RETURN FLOOR(LOG(ABS(sdV)));
END;

// μ or σ as typed: two decimals, or as many more as it takes
sd_Num(sdV)
BEGIN
  LOCAL nmD;
  nmD := MAX(2, 4 - sd_Mag(sdV));
  RETURN sd_Cm(STRING(sdV, 2, sd_Dec(sdV, 2, MAX(6, nmD), nmD)));
END;

// a standard error: four decimals, or four figures when it is small
sd_Se(sdV)
BEGIN
  RETURN sd_Cm(STRING(sdV, 2, MIN(11, MAX(4, 3 - sd_Mag(sdV)))));
END;

// a bound: three decimals, or as many as the standard error asks for;
// up to three more when the bound was typed with them
sd_Bnd(sdV, se)
BEGIN
  LOCAL bnD;
  bnD := MIN(11, MAX(3, 2 - sd_Mag(se)));
  RETURN sd_Cm(STRING(sdV, 2, sd_Dec(sdV, bnD, bnD + 3, bnD)));
END;

// the sentence under a result: how many samples have a mean in the shaded part
sd_Say(pv)
BEGIN
  LOCAL syB;
  IF pv < 0.00005 THEN RETURN "Fewer than 1 of 10,000 samples have a mean in the shaded part."; END;
  IF pv > 0.99995 THEN RETURN "All but a few of 10,000 samples have a mean in the shaded part."; END;
  // of 100 when that is near enough, else of 1,000 or of 10,000
  syB := 100;
  IF pv < 0.095 OR pv > 0.905 THEN
    IF ABS(pv*100 - ROUND(pv*100, 0)) > 0.02 OR pv < 0.0095 OR pv > 0.9905 THEN syB := 1000; END;
  END;
  IF pv < 0.0095 OR pv > 0.9905 THEN syB := 10000; END;
  RETURN "About " + sd_Cm(STRING(ROUND(pv*syB, 0), 2, 0)) + " of " + sd_Cm(STRING(syB, 2, 0)) + " samples have a mean in the shaded part.";
END;

// a probability (pT = 1) or a percent (pT = 100) with dg decimals and its
// relation: " = 0.158655", " < 0.000001", " > 0.999999".  A tail that is too
// small for the calculator comes back as 0, and its complement as 1; no
// region of a normal curve has exactly that area, unless it is empty (exA = 1)
sd_Pr(pv, dg, pT, exA)
BEGIN
  IF exA == 0 THEN
    IF pv < 10^(-dg) THEN RETURN " < " + STRING(10^(-dg), 2, dg); END;
    IF pv > pT - 10^(-dg) THEN RETURN " > " + STRING(pT - 10^(-dg), 2, dg); END;
  END;
  RETURN " = " + STRING(pv, 2, dg);
END;

// a message line on the page that is showing, while the next one is worked out
sd_Busy(msg)
BEGIN
  RECT_P(G0, 5, 201, 314, 215, RGB(255,240,220), RGB(255,240,220));
  TEXTOUT_P(msg, G0, 8, 202, 1, RGB(255,0,0), 305);
END;

sd_fmtp(pv, dg)
BEGIN''')
# numbers on the pages
S.t = S.t.replace('sd_Cm(STRING(sg,2,2))', 'sd_Num(sg)').replace('sd_Cm(STRING(mu,2,2))', 'sd_Num(mu)').replace('sd_Cm(STRING(se,2,4))', 'sd_Se(se)').replace('sd_Cm(STRING(lo,2,3))', 'sd_Bnd(lo,se)').replace('sd_Cm(STRING(hi,2,3))', 'sd_Bnd(hi,se)')
for k in '123': r('sd_Cm(STRING(se%s,2,4))' % k, 'sd_Se(se%s)' % k)
r('sd_Cm(STRING(ses(hl),2,4))', 'sd_Se(ses(hl))'); r('sd_Cm(STRING(mbar,2,3))', 'sd_Bnd(mbar,se)'); r('sd_Cm(STRING(mv,2,3))', 'sd_Bnd(mv,se)'); r('sd_Cm(STRING(sd2,2,3))', 'sd_Se(sd2)')
r('IFTE(FP(sg) == 0, sd_Cm(STRING(sg,2,0)), sd_Num(sg))', 'IFTE(FP(sg) == 0, sd_Cm(STRING(sg,2,0)), sd_Num(sg))')
# the panel
r('  s2 := s2 + "  " + sd_Eq(sd_Cm(sd_fmtp(pv*100,3))) + "%";', '  s2 := s2 + ";  shaded area" + sd_Pr(pv*100, 3, 100, (tailK >= 3 AND lo == hi)) + "%";')
S.t = S.t.replace('sd_Eq(sd_Cm(sd_fmtp(pv,6)))', 'sd_Pr(pv, 6, 1, (tailK >= 3 AND lo == hi))')
r('TEXTOUT_P(sd_Cm(sd_fmtp(pc,4)), G1, 128', 'TEXTOUT_P(MID(sd_Pr(pc, 4, 1, 0), IFTE(pc < 0.0001 OR pc > 0.9999, 2, 4)), G1, 128')
r('''    cpN := "drag or " + CHAR(8646) + " = bound, Ent = more, Esc = menu";
  END;
''', '''    cpN := sd_Say(pv);
  END;
  // where the help is, in the empty corner of the plot, above the curve
  TEXTOUT_P("Enter = more, help", G1, 214, 21, 1, RGB(30,144,255));
''')
r('// the fourth line: a message if there is one, else the key help (the\n  // footer lives here now -- the soft-key strip takes y 218-239)', '// the fourth line: a message if there is one, else what the number means')
# the two routines that sd_Pr replaces
S.cut('// ---- fixed-decimal formatter with a floor ----', '// ---- sd_Cm: commas', '')
S.cut('sd_fmtp(pv, dg)\nBEGIN', '// ---- "nice" number for axis ticks', '')
# window and bounds
r('''      IF lo < xlo THEN xlo := lo - 0.5*se; END;
      IF hi > xhi THEN xhi := hi + 0.5*se; END;
''', '''      // -- but to no more than three times its width: a bound farther out
      // would shrink the curve to a line, so the picture stays and a note
      // says where the bound is (beta ver02)
      tmp := 0;
      IF lo < xlo THEN IF lo > mu - 3*ww THEN xlo := lo - 0.5*se; ELSE tmp := 1; END; END;
      IF hi > xhi THEN IF hi < mu + 3*ww THEN xhi := hi + 0.5*se; ELSE tmp := 1; END; END;
      IF lo > xhi OR hi < xlo THEN tmp := 1; END;
      IF tmp == 1 THEN note := "A bound is outside the picture. The number is right."; END;
''')
r('''    IF rd THEN
      IF crit THEN
        // α is''', '''    IF rd THEN
      // one-tail regions have one bound: the second follows it, so that Tail
      // never brings back an old one (beta ver02)
      IF tailK <= 2 THEN hi := lo; END;
      IF crit THEN
        // α is''')
# more menu with help
r('{"n " + CHAR(215) + " 4", mtx, "Next tail type", "Back to menu"}', '{"n " + CHAR(215) + " 4", mtx, "Next tail type", "Help", "Back to menu"}')
r('      IF ch > 0 THEN op := ch + 2; END;                // 3, 4, 5 or 6', '      IF ch > 0 AND ch < 4 THEN op := ch + 2; END;     // 3, 4 or 5\n      IF ch == 4 THEN sd_showHelp(); END;\n      IF ch == 5 THEN op := 6; END;')
r('''      IF nn2 <> nn THEN
        nn := nn2;
''', '''      IF nn2 <> nn THEN
        sd_Busy("Working: n = " + sd_Cm(STRING(nn2,2,0)) + " ...");
        nn := nn2;
''')
# ---- the forms: one routine that says what is wrong, and forms that ask again
r('''// ---- compose one frame of the result graph in G1''', '''// what is wrong with μ, σ and n, or "" (beta ver02: one place for every form)
sd_Wrong(mu, sg, nn)
BEGIN
  IF sg <= 0 THEN RETURN "σ must be above 0, and at most 1,000."; END;
  IF nn < 1 OR FP(nn) <> 0 THEN RETURN "n must be a whole number from 1 to 10,000."; END;
  RETURN sd_BadMsg(mu, sg, nn);
END;

// ---- compose one frame of the result graph in G1''')
HM, HS, HN = '"Mean, -10,000 to 10,000"', '"SD, above 0, at most 1,000"', '"Sample size, a whole number 1 to 10,000"'
r('"Tail area: from 0.001 to 0.2; 0.05 is usual"', '"Tail area, both tails together: 0.001 to 0.2"', 2)
r('"Boundary on the " + CHAR(57344) + " scale, -10,000 to 10,000"', '"Boundary on the " + CHAR(57344) + " scale, -20,000 to 20,000"', 2)
r('{"Lower bound, -10,000 to 10,000", "Upper bound, -10,000 to 10,000"}', '{"Lower bound, -20,000 to 20,000", "Upper bound, -20,000 to 20,000"}', 2)
S.cut('        bm := sd_BadMsg(mu2, sg2, nn2);\n        CASE\n', '          DEFAULT\n', '''        bm := sd_Wrong(mu2, sg2, nn2);
        CASE
          IF DIM(bm) > 0 THEN MSGBOX(bm + " Nothing changed."); END;
          IF al2 < 0.001 OR al2 > 0.2 THEN MSGBOX("α must be from 0.001 to 0.2 (0.05 is usual). Nothing changed."); END;
''')
r('IF ABS(lo2) > 10000 OR ABS(hi2) > 10000 THEN\n                  MSGBOX("A bound must be from -10,000 to 10,000. The bounds did not change.");', 'IF ABS(lo2) > 20000 OR ABS(hi2) > 20000 THEN\n                  MSGBOX("A bound must be from -20,000 to 20,000. The bounds did not change.");')
r('''  mu := 0; sg := 1; nn := 30;
  iok := INPUT({{mu,[0]}, {sg,[0]}, {nn,[0]}}, "Population Parameters",
               {"μ:", "σ:", "n:"},
               {"Mean, -10,000 to 10,000", "SD, above 0, at most 1,000",
                "Sample size, a whole number 1 to 10,000"});
  IF iok == 0 THEN RETURN; END;
  IF sg <= 0 THEN MSGBOX("σ must be > 0"); RETURN; END;
  IF nn < 1 THEN MSGBOX("n must be ≥ 1"); RETURN; END;
  IF nn - IP(nn) > 0 THEN MSGBOX("n must be a whole number"); RETURN; END;
  // v2.3e: numbers the graph cannot draw (sd_BadMsg)
  bm := sd_BadMsg(mu, sg, nn);
  IF DIM(bm) > 0 THEN MSGBOX(bm); RETURN; END;
''', '''  mu := 0; sg := 1; nn := 30;
  REPEAT
    iok := INPUT({{mu,[0]}, {sg,[0]}, {nn,[0]}}, "Population Parameters",
                 {"μ:", "σ:", "n:"},
                 {"Mean, -10,000 to 10,000", "SD, above 0, at most 1,000",
                  "Sample size, a whole number 1 to 10,000"});
    IF iok == 0 THEN RETURN; END;
    bm := sd_Wrong(mu, sg, nn);
    IF DIM(bm) > 0 THEN MSGBOX(bm); END;
  UNTIL DIM(bm) == 0;
''')
r('''  lo := mu - se; hi := mu + se;
  IF tailK == 1 OR tailK == 2 THEN
    iok := INPUT({{lo,[0]}}, "Enter the boundary", {"a:"},
                 {"Boundary on the " + CHAR(57344) + " scale, -20,000 to 20,000"});
    IF iok == 0 THEN RETURN; END;
    hi := lo;
  ELSE
    iok := INPUT({{lo,[0]}, {hi,[0]}}, "Enter the bounds", {"a:", "b:"},
                 {"Lower bound, -20,000 to 20,000", "Upper bound, -20,000 to 20,000"});
    IF iok == 0 THEN RETURN; END;
    IF hi < lo THEN tmp := lo; lo := hi; hi := tmp; END;
  END;
  IF ABS(lo) > 10000 OR ABS(hi) > 10000 THEN
    MSGBOX("A bound must be from -10,000 to 10,000."); RETURN;
  END;
''', '''  lo := mu - se; hi := mu + se;
  REPEAT
    IF tailK == 1 OR tailK == 2 THEN
      iok := INPUT({{lo,[0]}}, "Enter the boundary", {"a:"},
                   {"Boundary on the " + CHAR(57344) + " scale, -20,000 to 20,000"});
      hi := lo;
    ELSE
      iok := INPUT({{lo,[0]}, {hi,[0]}}, "Enter the bounds", {"a:", "b:"},
                   {"Lower bound, -20,000 to 20,000", "Upper bound, -20,000 to 20,000"});
    END;
    IF iok == 0 THEN RETURN; END;
    tmp := 0;
    IF ABS(lo) > 20000 OR ABS(hi) > 20000 THEN
      tmp := 1; MSGBOX("A bound must be from -20,000 to 20,000.");
    END;
  UNTIL tmp == 0;
  IF hi < lo THEN tmp := lo; lo := hi; hi := tmp; END;
''')
S.cut('  // ONE form rather than two sequential prompts: fewer cancel paths.', '  se := sg / SQRT(nn);\n\n  tailK := 0;\n  CHOOSE(tailK, "Critical value type"', '''  // ONE form rather than two sequential prompts: fewer cancel paths.
  REPEAT
    iok := INPUT({{mu,[0]}, {sg,[0]}, {nn,[0]}, {alp,[0]}}, "Critical Values",
                 {"μ:", "σ:", "n:", "α:"},
                 {"Mean, -10,000 to 10,000", "SD, above 0, at most 1,000",
                  "Sample size, a whole number 1 to 10,000", "Tail area, both tails together: 0.001 to 0.2"});
    IF iok == 0 THEN RETURN; END;
    bm := sd_Wrong(mu, sg, nn);
    IF DIM(bm) == 0 AND (alp < 0.001 OR alp > 0.2) THEN bm := "α must be from 0.001 to 0.2 (0.05 is usual)."; END;
    IF DIM(bm) > 0 THEN MSGBOX(bm); END;
  UNTIL DIM(bm) == 0;

''')
S.cut('  iok := INPUT({{mu,[0]}, {sg,[0]}, {n1,[0]}, {n2,[0]}, {n3,[0]}}, "Compare Sample Sizes",', '  se1 := sg / SQRT(n1);', '''  REPEAT
    iok := INPUT({{mu,[0]}, {sg,[0]}, {n1,[0]}, {n2,[0]}, {n3,[0]}}, "Compare Sample Sizes",
                 {"μ:", "σ:", "n₁:", "n₂:", "n₃:"},
                 {"Mean, -10,000 to 10,000", "SD, above 0, at most 1,000",
                  "Small n, 1 to 10,000", "Medium n, 1 to 10,000", "Large n, 1 to 10,000"});
    IF iok == 0 THEN RETURN; END;
    // the first of the three that cannot be used; the largest n gives the
    // narrowest curve (sd_BadMsg)
    bm := sd_Wrong(mu, sg, n1);
    IF DIM(bm) == 0 THEN bm := sd_Wrong(mu, sg, n2); END;
    IF DIM(bm) == 0 THEN bm := sd_Wrong(mu, sg, n3); END;
    IF DIM(bm) > 0 THEN MSGBOX(bm); END;
  UNTIL DIM(bm) == 0;

''')
S.cut('  iok := INPUT({{mu,[0]}, {sg,[0]}, {nn,[0]}}, "Watch Sample Means",', '  se := sg / SQRT(nn);\n  drct := 0;', '''  REPEAT
    iok := INPUT({{mu,[0]}, {sg,[0]}, {nn,[0]}}, "Watch Sample Means",
                 {"μ:", "σ:", "n:"},
                 {"Mean, -10,000 to 10,000", "SD, above 0, at most 1,000",
                  "Draws per sample, a whole number 1 to 10,000"});
    IF iok == 0 THEN RETURN; END;
    bm := sd_Wrong(mu, sg, nn);
    IF DIM(bm) > 0 THEN MSGBOX(bm); END;
  UNTIL DIM(bm) == 0;

''')
# ---- watch
r('          IF kk > -1 OR SIZE(mm1) > 0 THEN skip := 1; END;\n        END;\n      END;\n    END;\n    // landed', '          IF kk > -1 OR SIZE(mm1) > 0 THEN\n            skip := 1;\n            sd_Busy("Working: drawing the other samples ...");\n          END;\n        END;\n      END;\n    END;\n    // landed')
r('  s4 := "bars one σ" + CHAR(57344) + " wide, total area 1";', '  s4 := "The bars follow the narrow blue curve, not the wide gray one.";')
# ---- compare
r('          dcX := tickx - 3*SIZE(dcLbl);\n', '          dcX := MIN(tickx - 3*SIZE(dcLbl), 318 - 6*SIZE(dcLbl));\n')
r('''      TEXTOUT_P("touch the plot: P(" + CHAR(57344) + " < x) for each n",
                G2, 8, 214, 1''', '''      TEXTOUT_P("The larger n is, the closer " + CHAR(57344) + " stays to μ.  Touch the plot: P(" + CHAR(57344) + " < x).",
                G2, 8, 210, 1''')
r('RECT_P(G1, 6, 213, 313, 224, RGB(255,240,220));', 'RECT_P(G1, 5, 210, 314, 221, RGB(255,240,220));')
r('G1, 8, 214, 1, RGB(0,0,0));', 'G1, 8, 210, 1, RGB(0,0,0));'); r('G1, 128 + 60*(ix - 1), 214, 1, cls(ix));', 'G1, 128 + 60*(ix - 1), 210, 1, cls(ix));')
for k in (1, 3): r('sd_Se(se%d), G2, %d, 192, 1' % (k, 8 if k == 1 else 170), 'sd_Se(se%d), G2, %d, 190, 1' % (k, 8 if k == 1 else 170))
r('sd_Se(se2), G2, 8, 203, 1', 'sd_Se(se2), G2, 8, 200, 1')
r('TEXTOUT_P("4× n halves σ" + CHAR(57344), G2, 170, 203', 'TEXTOUT_P("4 times the n halves σ" + CHAR(57344), G2, 170, 200')
r('''  // ---- the finished curves, cached as rows (one list per curve)
''', '''  sd_Busy("Working: the finished picture ...");
  // ---- the finished curves, cached as rows (one list per curve)
''')
# ---- help
S.t = S.t.replace('SampDist help 1/2:', 'SampDist help 1/3:').replace('SampDist help 2/2:', 'SampDist help 2/3:')
r('"   Enter α; get the " + CHAR(57344) + " cutting off that tail."', '"   Enter α; get the " + CHAR(57344) + " that cuts off that tail (or both tails)."')
r('''  TEXTOUT_P("any key or tap = menu", G1, 6, 226, 1, RGB(30,144,255));
  BLIT_P(G0, 0, 0, G1);
  hK := sd_WaitAny();
END;

// ---- entry point ----''', '''  TEXTOUT_P("any key or tap = next, Esc = leave", G1, 6, 226, 1, RGB(30,144,255));
  BLIT_P(G0, 0, 0, G1);
  hK := sd_WaitAny();
  IF hK == 4 THEN RETURN; END;

  // ---- page 3 (beta ver02): the words, the limits, the source
  DIMGROB_P(G1,320,240);
  RECT_P(G1,0,0,319,239,RGB(255,255,255));
  TEXTOUT_P("SampDist help 3/3: Words, limits and source", G1, 6, 4, 1, hBl);
  LINE_P(G1, 6, 17, 313, 17, RGB(90,90,90));
  TEXTOUT_P("Words", G1, 6, 22, 1, hBl);
  TEXTOUT_P("   " + CHAR(57344) + ": the mean of one sample.  SD: standard deviation.", G1, 6, 33, 1, hBk);
  TEXTOUT_P("   N(100, 15): a normal population with mean 100 and SD 15.", G1, 6, 44, 1, hBk);
  TEXTOUT_P("   " + CHAR(57344) + " ~ Normal(...): the values of " + CHAR(57344) + " follow this curve.", G1, 6, 55, 1, hBk);
  TEXTOUT_P("   z: how many standard errors a bound is from μ.", G1, 6, 66, 1, hBk);
  TEXTOUT_P("   α: the tail area. Two-tailed: half of it in each tail; the", G1, 6, 77, 1, hBk);
  TEXTOUT_P("   shaded part is then the middle, 1 - α.", G1, 6, 88, 1, hBk);
  TEXTOUT_P("Limits", G1, 6, 102, 1, hBl);
  TEXTOUT_P("   The curve is exact when the population is normal. For other", G1, 6, 113, 1, hBk);
  TEXTOUT_P("   populations it is close when n is large (often 30 or more).", G1, 6, 124, 1, hBk);
  TEXTOUT_P("   μ to ±10,000, σ to 1,000, n to 10,000, α 0.001 to 0.2: room", G1, 6, 135, 1, hBk);
  TEXTOUT_P("   for real problems, and the numbers still fit on the screen.", G1, 6, 146, 1, hBk);
  TEXTOUT_P("   Watch, n above 100: each mean comes straight from the blue", G1, 6, 157, 1, hBk);
  TEXTOUT_P("   curve; drawing every value would take too long.", G1, 6, 168, 1, hBk);
  TEXTOUT_P("Source", G1, 6, 182, 1, hBl);
  TEXTOUT_P("   Any introductory statistics text: the sampling distribution", G1, 6, 193, 1, hBk);
  TEXTOUT_P("   of the mean. Written by Roger D. Metcalf with AI help (Claude).", G1, 6, 204, 1, hBk);
  TEXTOUT_P("any key or tap = back     SampDist beta ver02", G1, 6, 226, 1, RGB(30,144,255));
  BLIT_P(G0, 0, 0, G1);
  hK := sd_WaitAny();
END;

// ---- the opening page (beta ver02) ----
sd_Hello()
BEGIN
  LOCAL hlK, hlB;
  hlK := RGB(0,0,0); hlB := RGB(0,60,200);
  DIMGROB_P(G1,320,240);
  RECT_P(G1,0,0,319,239,RGB(255,255,255));
  TEXTOUT_P("SampDist: How Much Do Sample Means Vary?", G1, 6, 6, 2, hlB);
  LINE_P(G1, 6, 26, 313, 26, RGB(90,90,90));
  TEXTOUT_P("Take a sample of n people and work out their mean, " + CHAR(57344) + ".", G1, 10, 36, 1, hlK);
  TEXTOUT_P("Another sample gives another mean. How far do they spread?", G1, 10, 50, 1, hlK);
  TEXTOUT_P("Single values spread by σ. Means spread by less: σ/√n.", G1, 10, 72, 1, hlB);
  TEXTOUT_P("With n = 100, means spread only a tenth as far.", G1, 10, 86, 1, hlB);
  TEXTOUT_P("This program shows both curves, and gives the probability", G1, 10, 108, 1, hlK);
  TEXTOUT_P("that a sample mean falls below, above or between the bounds", G1, 10, 122, 1, hlK);
  TEXTOUT_P("you choose.", G1, 10, 136, 1, hlK);
  TEXTOUT_P("What to do: press any key, pick Watch sample means, and", G1, 10, 160, 1, RGB(200,0,0));
  TEXTOUT_P("press OK. Then try Find probability. On its graph, Enter", G1, 10, 174, 1, RGB(200,0,0));
  TEXTOUT_P("has more choices and Help; Esc goes back to the list.", G1, 10, 188, 1, RGB(200,0,0));
  TEXTOUT_P("any key or tap = start     SampDist beta ver02, December 2026", G1, 6, 226, 1, RGB(30,144,255), 308);
  BLIT_P(G0, 0, 0, G1);
  hlK := sd_WaitAny();
END;

// ---- entry point ----''')
r('''  TEXTOUT_P("any key or tap = next", G1, 6, 226, 1, RGB(30,144,255));
  BLIT_P(G0, 0, 0, G1);
  hK := sd_WaitAny();
''', '''  TEXTOUT_P("any key or tap = next, Esc = leave", G1, 6, 226, 1, RGB(30,144,255));
  BLIT_P(G0, 0, 0, G1);
  hK := sd_WaitAny();
  IF hK == 4 THEN RETURN; END;
''')
r('// ---- Help: two drawn pages', '// ---- Help: three drawn pages')
r("   // Round 18: the book's four Home settings, left on\n", "   // Round 18: the book's four Home settings, left on\n  sd_Hello();\n")
r('''    modeM := 0;
    // No numbers''', '''    modeM := 0;
    // no key or touch left over from the page before opens an item
    REPEAT UNTIL GETKEY == -1;
    sd_Drain();
    // No numbers''')
r('EXPORT EP_SD_SE;\n', '// a routine used above its own place in the file\nsd_showHelp();\n\nEXPORT EP_SD_SE;\n')
S.save()

META = dict(changed=[
 ('Numbers keep the decimals they need.', 'With σ = 0.004 the page read "σ = 0.00,  σx̄ = 0.00/√40 = 0.0006", and the label on the curve "population (σ = 0.00)". μ, σ, the bounds and σ/√n now have as many decimals as it takes, so σ/√n can be worked out by hand from the line: 0.004/√40 = 0.0006325.'),
 ('The bounds that the form offers are taken.', 'With μ = 10,000 the form filled in b = μ + σ/√n and then refused it, because bounds stopped at 10,000. They go from -20,000 to 20,000 now.'),
 ('Words in place of a second equals sign.', '"z = 1.6449 = 5.000%" said that z equals a percentage. It is "z = 1.6449;  shaded area = 5.000%" now, and a sentence says what the number means: "About 72 of 1,000 samples have a mean in the shaded part."'),
 ('Areas near 0 and 1.', 'The area between 500 and 600 on a curve around 0 read "= 0.000000"; it reads "< 0.000001" now, and an area just below 1 "> 0.999999". Only an empty region (a = b) is exactly 0.'),
 ('Tail brings back no old bound.', 'With one bound at 97 moved to 96, pressing Tail twice gave "between 96 and 97": the 97 was the bound from before the move. The pair is symmetric about μ again.'),
 ('A bound far away leaves the picture alone.', 'A bound of 500 on N(0, 1) stretched the axis until the curve was a line. The picture keeps its width now, and a note says that the bound is outside it.'),
 ('The forms say every limit and ask again.', 'A number that is not allowed went back to the menu with everything typed lost. The two-tailed α says that it is both tails together.'),
 ('Messages while it works', 'when Watch or the opening of Compare is skipped (up to 7 s on a G1), and at a new n.'),
 ('An opening page, a third help page (words, limits with their reasons, version), and Help on the graph', 'behind Enter. Esc leaves the help at once.'),
 ('Layout.', 'The last label under the axis of Compare could run off the right edge, and a line of its panel lay on the frame.')],
 fixed=[('A σ of 0.004 was shown as 0.00, in the line that explains σ/√n too', 'A fixed number of decimals'),
  ('With μ = 10,000 the form refused the bound that it had filled in itself', 'The limit of the bounds was that of μ'),
  ('The page said that z equals a percentage', 'Two results on one line, joined by an equals sign'),
  ('An area too small for the calculator read exactly 0', 'The rule for small numbers left out the 0 itself'),
  ('After a bound was moved, Tail could bring back its old value as the second bound', 'The second bound was not moved along'),
  ('A bound far from the curve shrank the curve to a line', 'The axis was stretched to any bound')],
 steps=['The opening page, and help 1 to 3: every line is whole. x̄ and the arrows are drawn, not boxes.', 'Find probability: μ 0.125, σ 0.004, n 40, Left tail, a = 0.124: P = 0.056923; the green line reads "σ = 0.004,  σx̄ = 0.004/√40 = 0.0006325".', 'The same graph: tap n+, drag the bound, press Tail three times, Enter, Help. The sentence in the last line of the panel is whole each time.', 'Find probability: 0, 1, 30, Right tail, a = 500: the curve keeps its width and the note about the bound is there.', 'Compare sample sizes: 100, 15, 10, 40, 160: the three lines of the panel do not touch each other or the frame. Touch the plot.', 'Watch sample means: press a key during the drop: "Working" stands there until the bars come.'],
 choices=[('Watch draws each mean straight from the blue curve when n is above 100', 'drawing every value would take too long'), ('α from 0.001 to 0.2', 'real-world values (Roger, 2 November 2026)'), ('μ to ±10,000, σ to 1,000, n to 10,000', 'reasonable limits (Roger, 5 November 2026)')],
 limits='The way a finger drags a bound was tried by sending positions, not with a finger.',
 book=['A picture of the result graph, of Compare or of help 1 and 2 needs a new capture: the panel has a sentence now, and the help says 1/3 and 2/3.', 'A step that says "a bound from -10,000 to 10,000" must say 20,000.', 'The program opens with a page before the menu: a step list that starts at the menu needs "press any key" first.'],
 same='No probability, critical value or standard error changed.')
