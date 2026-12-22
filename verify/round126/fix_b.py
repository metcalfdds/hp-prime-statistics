"""fix_b.py: StatDist ver05, NormExplorer ver03, EpiStats ver07, BurrLab ver07, Keno ver04, FinanceLab ver14, FitCheck ver07, ErrorRate ver05, GaltonBoard ver04 (round 126)"""
from pk import *
# ---------------- StatDist
S = Prg('StatDist', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 126: Found on the Virtual Calculator.
//   - STUDENT'S t WITH FEWER THAN 1 DEGREE OF FREEDOM stopped the program ("Error: Invalid input"): the calculator's
//     STUDENT_CDF takes 1 or more.  Below 1 the program's own incomplete beta gives F(x) and P(X > x).
//   - A VALUE FAR FROM THE CURVE (x = -10,000 for a standard normal) left an empty plot, because the window was
//     stretched to show it.  The plot now stays on the curve and says "x is off the plot"; the arrows and the zoom do
//     not follow x out there.  The probability was right and is unchanged.
''')
r('LOCAL stFW;\n', '''LOCAL stFW;
//  stFA, stFB  (beta ver05) the window before it is stretched to show x, a or b
LOCAL stFA, stFB;
''')
r('stFW := 1; stWK := {};', 'stFW := 1; stFA := 0; stFB := 1; stWK := {};')
r('    IF dId == 7 THEN RETURN STUDENT_CDF(pr1, dX); END;', '    IF dId == 7 THEN RETURN st_tLow(pr1, dX); END;')
r('    IF dId == 7 THEN RETURN STUDENT_CDF(pr1, -dX); END;', '    IF dId == 7 THEN RETURN st_tLow(pr1, -dX); END;')
r('''// ---- hypergeometric probability by COMB ----
''', '''// ---- beta ver05: Student's t, P(T <= tlX) ----
// The calculator's own function takes 1 degree of freedom or more.  For
// any df, P(T > |x|) is half of I_z(df/2, 1/2) with z = df/(df + x^2).
st_tLow(tlD, tlX)
BEGIN
  LOCAL tlH;
  IF tlD >= 1 THEN RETURN STUDENT_CDF(tlD, tlX); END;
  tlH := 0.5*st_betaI(tlD/2, 0.5, tlD/(tlD + tlX^2));
  IF tlX > 0 THEN RETURN 1 - tlH; END;
  RETURN tlH;
END;

// ---- hypergeometric probability by COMB ----
''')
r('''st_Fit(fiStr)
BEGIN
''', '''// beta ver05: a value more than 5 of these windows away is not followed:
// the curve would be a few pixels wide, or gone.  st_Far says so (1).
st_Far(faV)
BEGIN
  IF stDisc == 1 THEN RETURN 0; END;
  IF faV < stFA - 5*(stFB - stFA) OR faV > stFB + 5*(stFB - stFA) THEN RETURN 1; END;
  RETURN 0;
END;

st_Fit(fiStr)
BEGIN
''')
r('''    fiLo := fiW(1); fiHi := fiW(2);
    IF fiStr == 1 THEN
''', '''    fiLo := fiW(1); fiHi := fiW(2);
    stFA := fiLo; stFB := IFTE(fiHi > fiLo, fiHi, fiLo + 1);
    IF fiStr == 1 THEN
''')
r('        IF stAv < fiLo THEN fiLo :=', '        IF stAv < fiLo AND st_Far(stAv) == 0 THEN fiLo :=')
r('        IF stBv > fiHi THEN fiHi :=', '        IF stBv > fiHi AND st_Far(stBv) == 0 THEN fiHi :=')
r('        IF stXv < fiLo THEN fiLo :=', '        IF stXv < fiLo AND st_Far(stXv) == 0 THEN fiLo :=')
r('        IF stXv > fiHi THEN fiHi :=', '        IF stXv > fiHi AND st_Far(stXv) == 0 THEN fiHi :=')
r('''  IF paV >= stLo AND paV <= stHi THEN RETURN 0; END;
''', '''  IF paV >= stLo AND paV <= stHi THEN RETURN 0; END;
  IF st_Far(paV) == 1 THEN RETURN 0; END;      // beta ver05: the plot stays on the curve
''')
r('''  IF stTl == 3 THEN zmC := (stAv + stBv)/2; ELSE zmC := stXv; END;
''', '''  IF stTl == 3 THEN zmC := (stAv + stBv)/2; ELSE zmC := stXv; END;
  IF st_Far(zmC) == 1 THEN zmC := (stLo + stHi)/2; END;      // beta ver05
''')
r('''  mkPx := st_Px(mkV);
  IF mkPx < stPL OR mkPx > stPR THEN RETURN 0; END;
''', '''  mkPx := st_Px(mkV);
  // beta ver05: a value outside the window is named at that edge
  IF mkPx < stPL THEN TEXTOUT_P("<< " + st_Cm(mkL) + " is off the plot", G1, stPL + 3, stPT + IFTE(mkL == "b", 25, 14), 1, stRED, 110); RETURN 0; END;
  IF mkPx > stPR THEN TEXTOUT_P(st_Cm(mkL) + " is off the plot >>", G1, stPR - 106, stPT + IFTE(mkL == "b", 25, 14), 1, stRED, 110); RETURN 0; END;
''')
S.save()
# ---------------- NormExplorer
N = Prg('NormExplorer', 2); r = N.r
N.head('''// beta ver03 (22 Dec 2026): Round 126: Found on the Virtual Calculator.
//   - THE POWER PICTURE: the red line ran through the first digit of x\u2080 (124.67 read 24.67) and three lines of numbers
//     lay on the second curve.  They stand above the plot now.  Every number beside the curves has a white ground.
//   - NORMAL PROBABILITY PLOT: the program stayed open over the Statistics app and its menu took the keys.  It ends
//     now when it opens the app, and the message says so.
//   - SAMPLES: the first sample after the calculator was started was always the same (x-bar 99.91, s 15.16), because
//     its MicroPython starts with the same random numbers.  They start from the clock now.
''')
r('''try:
    from urandom import random as _rand
except ImportError:
''', '''# beta ver03: urandom starts with the same numbers each time the
# calculator is started, so it is given the clock (milliseconds) first.
try:
    from urandom import random as _rand
    try:
        from urandom import seed
        seed(1 + int(round(float(ppl("TICKS")))) % 1000000007)
    except Exception:
        pass
except ImportError:
''')
r('# float in [0, 1), no seeding needed, no bridge crossing.', '# float in [0, 1).')
r('''  TEXTOUT_P(rtS, G1, MIN(186, 314 - 6 * DIM(rtS)), rtY, 1, rtC);
''', '''  // ver03: on a white ground, so no curve or line runs through a number
  RECT_P(G1, MIN(186, 314 - 6 * DIM(rtS)) - 2, rtY, MIN(316, MIN(186, 314 - 6 * DIM(rtS)) + 6 * DIM(rtS)), rtY + 11, #FFFFFFh, #FFFFFFh);
  TEXTOUT_P(rtS, G1, MIN(186, 314 - 6 * DIM(rtS)), rtY, 1, rtC);
''')
r('''    ne_RTxt("x\u2080 = " + ne_V(ndLoB, ndSG) + "  z = "
      + ne_Cm(ne_Fx((ndLoB-ndMU)/ndSG, 2)), ndRY, NRED);
    ndRY := ndRY + 13;
    IF NE_KH == 1 THEN
''', '''    // ver03: the power picture's numbers stand above the plot, clear of
    // both curves and of the cut (in the Explorer the hint line is there)
    IF ndC2 == 1 AND ndMode == 2 AND NE_KH <> 1 THEN
      TEXTOUT_P("x\u2080 = " + ne_V(ndLoB, ndSG) + ",  z = " + ne_Cm(ne_Fx((ndLoB-ndMU)/ndSG, 2))
        + ",  P(X > x\u2080)" + ne_Eq(ne_Pr(ndPV)), G1, 42, 17, 1, NRED, 276);
      ndQ := NORMALD_CDF(ndMU2, ndSG, 2*ndMU2 - ndLoB);
      TEXTOUT_P("power" + ne_Eq(ne_Pr(ndQ)) + ": the area of curve 2 right of x\u2080", G1, 42, 28, 1, NGRN, 276);
    ELSE
    ne_RTxt("x\u2080 = " + ne_V(ndLoB, ndSG) + "  z = "
      + ne_Cm(ne_Fx((ndLoB-ndMU)/ndSG, 2)), ndRY, NRED);
    ndRY := ndRY + 13;
    IF NE_KH == 1 THEN
''')
r('''        ndLbl := "P(X > x\u2080)";
      END;
      ne_RTxt(ndLbl + ne_Eq(ne_Pr(ndPV)), ndRY, NRED);
      ndRY := ndRY + 13;
    END;
  END;
''', '''        ndLbl := "P(X > x\u2080)";
      END;
      ne_RTxt(ndLbl + ne_Eq(ne_Pr(ndPV)), ndRY, NRED);
      ndRY := ndRY + 13;
    END;
    END;
  END;
''')
r('  IF ndC2 == 1 AND ndMode == 2 THEN\n    // beta 42a (D-NE-2): curve 2', '  IF ndC2 == 1 AND ndMode == 2 AND NE_KH == 1 THEN\n    // beta 42a (D-NE-2): curve 2')
r('  MSGBOX("Opening Statistics 1Var. In Symbolic view set Plot1 to Normal Probability, then press Plot and choose Autoscale.");\n  STARTAPP("Statistics 1Var");\n',
  '  MSGBOX("NormExplorer ends now, and Statistics 1Var opens. Press Symb and set Plot1 to Normal Probability. Then press Plot, View, and pick Autoscale.");\n  neLeave := 1;                      // ver03: the menu loop ends, so the app has the keys\n  STARTAPP("Statistics 1Var");\n')
r('ne_NormPlot();\n', 'ne_NormPlot();\nLOCAL neLeave;                  // ver03: 1 = leave the program (the Statistics app is open)\n', 1) if N.t.count('\nne_NormPlot();\n') == 1 and N.t.count('ne_NormPlot();\n') == 1 else sys.exit('NormPlot declaration')
r('''  mnRun := 1;
  WHILE mnRun == 1 DO
    mnPick := 0;
''', '''  mnRun := 1; neLeave := 0;
  WHILE mnRun == 1 DO
    mnPick := 0;
''')
r('''      IF mnPick == 10 THEN ne_HelpPages(1); END;               // Help (A)
    END;
''', '''      IF mnPick == 10 THEN ne_HelpPages(1); END;               // Help (A)
    END;
    IF neLeave == 1 THEN mnRun := 0; END;                      // ver03
''')
r('NormExplorer beta ver02, Dec 2026', 'NormExplorer beta ver03, Dec 2026'); r('NormExplorer beta ver02, December 2026', 'NormExplorer beta ver03, December 2026')
N.save()
# ---------------- EpiStats
E = Prg('EpiStats', 6); r = E.r
E.head('''// beta ver07 (22 Dec 2026): Round 126: Three pictures, two found on the Virtual Calculator.  No number changed.
//   - FOREST PLOT: the name of the axis and "M-H OR = ..." lay on each other; they stand 12 pixels apart now.
//   - FISHER'S TEST: the box with the picked table covered the student's own red bar; it goes to the side where it
//     covers least, and never over the red bar.
//   - THE WORKED ARITHMETIC of an odds ratio: with large counts its last line touched "any key or tap = close".
''')
r('TEXTOUT_P(fdS, G1, fdX - 6, 162, 1, esGRAY, 36);', 'TEXTOUT_P(fdS, G1, fdX - 6, 160, 1, esGRAY, 36);')
r('TEXTOUT_P(fdNm + ", log scale", G1, 4, 162, 1, esGRAY, 92);', 'TEXTOUT_P(fdNm + ", log scale", G1, 4, 160, 1, esGRAY, 92);')
r('TEXTOUT_P(fdS, G1, 6, 170, 1, esMAG, 308);', 'TEXTOUT_P(fdS, G1, 6, 172, 1, esMAG, 308);')
r('es_SumTxt(fdM(4), fdM(5), fdM(6))), G1, 6, 182, 1,', 'es_SumTxt(fdM(4), fdM(5), fdM(6))), G1, 6, 183, 1,')
r('''        hgPx := esPR - 112;
        IF esPL + (hgMd - 0.5) * hgPt > (esPL + esPR) / 2 THEN hgPx := esPL + 4; END;
''', '''        // beta ver07: count what the box would cover on each side: a bar
        // that reaches into it is 1, the picked one 1,000, yours 100,000
        hgPx := esPR - 112; hgV := 0;
        FOR hgI FROM 1 TO esQN DO
            IF IP(esQP(hgI) / hgTop * 104 + 0.5) > 32 THEN
                hgX1 := esPL + IP((hgI - 1) * hgPt); hgX2 := esPL + IP(hgI * hgPt) - 1;
                hgH := IFTE(hgI == hgOb, 100000, IFTE(hgI == esQSel, 1000, 1));
                IF hgX2 >= esPR - 112 THEN hgV := hgV + hgH; END;
                IF hgX1 <= esPL + 112 THEN hgV := hgV - hgH; END;
            END;
        END;
        IF hgV > 0 THEN hgPx := esPL + 4; END;
''')
r('''    RECT_P(G1, 7, 29, 312, 213, esORNG, esLORN);
    apY := 40;
''', '''    RECT_P(G1, 7, 29, 312, 213, esORNG, esLORN);
    apY := 32;                          // beta ver07: 8 pixels higher, so a long step keeps clear of the last line
''')
E.t = E.t.replace('"EpiStats beta ver06', '"EpiStats beta ver07'); E.save()
# ---------------- BurrLab
B = Prg('BurrLab', 6); r = B.r
B.head('''// beta ver07 (22 Dec 2026): Round 126: HELP PAGES 4 AND 5: their last words lay half under the line at the bottom
//   ("Right/tap = next page"); the texts are shorter.  Found on the Virtual Calculator.  Nothing else changed.
''')
r('5 to 1,000 values (more would be slow) from 0.000001 to 1,000,000,000. The search climbs from the best of 18 starts; in a small sample a curve cut off at the smallest value can have a higher ln L.', '5 to 1,000 values from 0.000001 to 1,000,000,000. The search climbs from the best of 18 starts; in a small sample it can miss a higher ln L, of a curve cut off at the smallest value.')
r(' Q-Q and survival place the i-th of n values at p = (i - 0.5)/n, a usual rule.', ' Q-Q and survival place the i-th of n values at p = (i - 0.5)/n.')
r('Pictures: histogram, Q-Q (tap a point), survival on log-log axes (a heavy tail is a straight line), hazard, Anderson-Darling (the statistic only, with no p-value).', 'Pictures: histogram, Q-Q (tap a point), survival on log-log axes (a heavy tail is a straight line), hazard, Anderson-Darling (no p-value).')
r("How rare is this?: a value's percentile and '1 in N' under the fitted model beside its empirical percentile: 'how unusual is a sentence this long?' N is rounded to two figures.", "How rare is this?: a value's percentile and '1 in N' under the fitted model, beside its percentile in the data. N is rounded to two figures.")
r("through the CAS (badged 'exact (CAS)' only when its number agrees with the decimal).", "through the CAS (marked 'exact (CAS)' when it agrees with the decimal).")
r('"BurrLab beta ver06: the long right tail"', '"BurrLab beta ver07: the long right tail"'); B.save()
# ---------------- Keno
G = Prg('Keno', 3, d='extras/games'); r = G.r
G.head('''// beta ver04 (22 Dec 2026): Round 126: THE GRAY BARS of Many players.  A bar holds several nets, and the gray one was
//   called "0", though with 2 spots nobody can end at 0: it held players who were 2 chips behind.  A bar is green
//   now when all its players are ahead, red when all are behind, and gray when it holds both or a net of 0; help
//   page 6 says so.  Found on the Virtual Calculator.
''')
r('''  LOCAL mdMed, mdCap, mdOut, mdMax;
  DIMGROB_P(G1, 320, 240, keWHT);
  TEXTOUT_P("Many players: "''', '''  LOCAL mdMed, mdCap, mdOut, mdMax, mdAh, mdBh;
  DIMGROB_P(G1, 320, 240, keWHT);
  TEXTOUT_P("Many players: "''')
r('''  mdBin := keZeros(mdNb);
''', '''  mdBin := keZeros(mdNb); mdAh := mdBin; mdBh := mdBin;      // beta ver04: how many in each bar are ahead, and behind
''')
r('''      mdBin(mdK) := mdBin(mdK) + 1;
''', '''      mdBin(mdK) := mdBin(mdK) + 1;
      IF keMD(mdI) > 0 THEN mdAh(mdK) := mdAh(mdK) + 1; END;
      IF keMD(mdI) < 0 THEN mdBh(mdK) := mdBh(mdK) + 1; END;
''')
r('''      IF mdV > 0 THEN mdC := keGRN; END;
      IF mdV + mdJ - 1 < 0 THEN mdC := keRED; END;
''', '''      IF mdAh(mdI) == mdBin(mdI) THEN mdC := keGRN; END;
      IF mdBh(mdI) == mdBin(mdI) THEN mdC := keRED; END;
''')
r('''  keLn("players ahead, red for players behind, gray for 0.  Black is", 56, keBLK);
  keLn("break-even, the dashed line the expected net, and blue the", 69, keBLK);
  keLn("players' average (at the chart's end if it is past it).", 82, keBLK);
''', '''  keLn("players ahead, red for players behind, gray for a net of 0 or", 56, keBLK);
  keLn("a mix.  The black line is break-even, the dashed one the", 69, keBLK);
  keLn("expected net, and the blue one the players' average.", 82, keBLK);
''')
r('TEXTOUT_P("beta ver03", G1,', 'TEXTOUT_P("beta ver04", G1,'); G.t = G.t.replace('//   beta ver03 has run in a runner on a PC only (verify/round107/).', '//   beta ver04 has run in a runner on a PC only (verify/round126/).'); G.save()
# ---------------- FinanceLab
F = Prg('FinanceLab', 13); r = F.r
F.head('''// beta ver14 (22 Dec 2026): Round 126: THE BREAK-EVEN CHART refused a UNITS, PRICE, COST or FIXED that came out below 0,
//   but drew it after another key had been pressed for the answer.  It refuses it in both cases now.  No number
//   changed.  Found on the Virtual Calculator.
//   - WHY A MODEL IS GRAY: with x values too close together for 12 digits the menu of the forecast stopped the program
//     ("Error: Invalid input"): the calculator's INSTRING refuses an empty first text.  It is asked for first now.
''')
r('''  IF INSTRING(fsS, "x above") > 0 THEN RETURN "needs every x above 0"; END;
''', '''  IF DIM(fsS) == 0 THEN RETURN "x too close for 12 digits"; END;      // beta ver14: first, because INSTRING refuses ""
  IF INSTRING(fsS, "x above") > 0 THEN RETURN "needs every x above 0"; END;
''')
r('''  IF INSTRING(fsS, "ln x") > 0 THEN RETURN "every ln x is the same"; END;
  IF DIM(fsS) == 0 THEN RETURN "x too close for 12 digits"; END;
''', '''  IF INSTRING(fsS, "ln x") > 0 THEN RETURN "every ln x is the same"; END;
''')
r('''  bsD := fyBeV(2) - fyBeV(3);
  bsX := 1.25 * MAX(0, fyBeV(1));
''', '''  // beta ver14: also a value below 0 that is not the one worked out now
  FOR bsI FROM 1 TO 4 DO
    IF fyBeV(bsI) < 0 THEN
      fyMsg("The chart needs values that a business can have, and " + fyBeNm(bsI) + " is below 0, so no chart was drawn.");
      RETURN 0;
    END;
  END;
  bsD := fyBeV(2) - fyBeV(3);
  bsX := 1.25 * MAX(0, fyBeV(1));
''')
r('  LOCAL bsD, bsX, bsY;\n', '  LOCAL bsD, bsX, bsY, bsI;\n'); r('TEXTOUT_P("beta ver13", G1,', 'TEXTOUT_P("beta ver14", G1,'); F.save()
# ---------------- FitCheck
C = Prg('FitCheck', 6); r = C.r
C.head('''// beta ver07 (22 Dec 2026): Round 126: Found on the Virtual Calculator.  No number changed.
//   - MERGED BINS of a normal fit read "62.5-67.5", as if these were the limits; they are the middles of the first
//     and the last bin, and the label says so: "middles 62.5 to 67.5".
//   - THE WHY PAGES no longer part a sum or a sentence of up to five lines at the turn of a page.
''')
r('  RETURN fcLab(glS) + "-" + fcLab(glE);\n', '  IF fcKind == 6 THEN RETURN "middles " + fcLab(glS) + " to " + fcLab(glE); END;      // beta ver07\n  RETURN fcLab(glS) + "-" + fcLab(glE);\n')
r('  tlW := fc_Wrap(tlS, 46);\n', '  tlW := fc_Wrap(tlS, 46);\n  // beta ver07: what would be parted by the page turn starts on the next page\n  IF SIZE(tlW) <= 5 AND SIZE(fcTL) MOD 14 + SIZE(tlW) > 14 THEN\n    WHILE SIZE(fcTL) MOD 14 <> 0 DO fc_TLb(); END;\n  END;\n')
r('fc_Frame("FitCheck - beta ver06");', 'fc_Frame("FitCheck - beta ver07");'); C.save()
# ---------------- ErrorRate, GaltonBoard
R_ = Prg('ErrorRate', 4); r = R_.r
R_.head('''// beta ver05 (22 Dec 2026): Round 126: THE SIMULATION starts from the clock.  The calculator's MicroPython starts with the
//   same random numbers each time the calculator is started, so a class that had just switched on could all get the
//   same examiners.  And the word "density" is left out where it lay under the label of the bound.  No formula changed.
''')
r('def mark(s):\n', '''# beta ver05: start from the clock (milliseconds), see the change note
try:
    from urandom import seed
    seed(1 + int(round(float(ppl("TICKS")))) % 1000000007)
except Exception:
    pass

def mark(s):
'''); r('  TEXTOUT_P("density", G1, erlPL + 3, erlPT + 2, 1, erlGRAY, 50);\n', '  // beta ver05: left out where the label of the upper bound stands\n  IF erlBX(erlBUp) > erlPL + 80 THEN TEXTOUT_P("density", G1, erlPL + 3, erlPT + 2, 1, erlGRAY, 50); END;\n')
r('ErrorRate beta ver04, December 2026','ErrorRate beta ver05, December 2026',2); R_.save()
W = Prg('GaltonBoard', 3); r = W.r
W.head('''// beta ver04 (22 Dec 2026): Round 126: "DROP 100,000" starts from the clock.  The calculator's MicroPython starts with the
//   same random numbers each time the calculator is started, so a class that had just switched on could all get the
//   same board.  No formula changed.
''')
r('from urandom import random, getrandbits\n', '''from urandom import random, getrandbits

# beta ver04: start from the clock (milliseconds), see the change note
try:
    from urandom import seed
    seed(1 + int(round(float(ppl("TICKS")))) % 1000000007)
except Exception:
    pass
'''); r('"GaltonBoard beta ver03','"GaltonBoard beta ver04',2); W.save()
# ---------------- SampDist
D = Prg('SampDist', 2); r = D.r
D.head('''// beta ver03 (22 Dec 2026): Round 126: the label "population (\u03c3 = 1,000)" could lie on the words "Enter = more, help" in
//   the corner of the plot; it stands under them there.  Found by looking for texts that touch in every program.
''')
r('''  IF cuY > BOT - 12 THEN cuY := BOT - 12; END;
  TEXTOUT_P(cuL, cuG, cuI, cuY, 1, cPop);
''', '''  IF cuY < 33 AND cuI + 6*SIZE(cuL) > 210 THEN cuY := 33; END;      // beta ver03: clear of "Enter = more, help"
  IF cuY > BOT - 12 THEN cuY := BOT - 12; END;
  TEXTOUT_P(cuL, cuG, cuI, cuY, 1, cPop);
'''); r('SampDist beta ver02','SampDist beta ver03',2); D.save()
# ---------------- ResampLab
Z = Prg('ResampLab', 5); r = Z.r
Z.head('''// beta ver06 (22 Dec 2026): Round 126: THE PAGE "BCa details" stopped the program every time ("Error: Invalid input"),
//   and the run was lost: the calculator's INSTRING refuses an empty first text, and rsJkW is "" whenever the jackknife
//   was not stopped.  Its length is asked for first now.  No number changed.  Found on the Virtual Calculator.
''')
r('''  LOCAL bpZa, bpS, bpLo, bpHi, bpI, bpY;
''', '''  LOCAL bpZa, bpS, bpLo, bpHi, bpI, bpY;
  LOCAL bpSt;
''')
r('''  IF INSTRING(rsJkW, "stopped") > 0 THEN
''', '''  bpSt := 0;                          // beta ver06: 1 = the jackknife was stopped
  IF DIM(rsJkW) > 0 THEN bpSt := INSTRING(rsJkW, "stopped") > 0; END;
  IF bpSt == 1 THEN
''')
r('''    IF INSTRING(rsJkW, "stopped") == 0 THEN bpY''', '''    IF bpSt == 0 THEN bpY''')
r('Roger D. Metcalf; beta ver05 22 Dec 2026"', 'Roger D. Metcalf; beta ver06 22 Dec 2026"'); Z.save()
