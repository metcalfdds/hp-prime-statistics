"""fix_GaltonBoard.py: builds GaltonBoard beta ver03 from beta ver02 (round 113)"""
from pk import *
S = Prg('GaltonBoard', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 113: THE FOUR-POINT STANDARD.  A sentence at the top of the board says what the
//   pile means: "Right bounces per ball: 3.86 on average; theory says 4.00."  The opening page says what to do
//   first.  Help has six pages, explains every letter, and opens at the page of the screen that asks for it; a
//   bar's numbers and the Poisson page have soft keys with Help on them.  An arrow key at the end of its range
//   says so and keeps the balls.  A wrong number in a form is refused with the limits, and the form comes back.
//   A p that is no simple ratio is no longer said to have no limit.  The 0 key pours (47; until now the 1 key
//   did).  A count inside a bar stands clear of the overlays.  MicroPython rounds what it reads from PPL.
''')
r('LOCAL gbCasOK, gbInf, gbXKey, gbXTxt;', 'LOCAL gbLbY, gbLbW;\n//  beta ver03: where the count inside each bar stands (its y, -1 = none, and\n//  half its width), so that a dotted line leaves it out\nLOCAL gbCasOK, gbInf, gbXKey, gbXTxt;')
r('gbKfmt(kfV)\nBEGIN', '''// p with the decimals it needs, four at most: 0.5, 0.37, 0.3333.
gbPT()
BEGIN
  LOCAL ptD;
  ptD := 1;
  WHILE ptD < 4 AND ABS(gbP * 10^ptD - ROUND(gbP * 10^ptD, 0)) > 0.000001 DO ptD := ptD + 1; END;
  RETURN gbF(gbP, ptD);
END;

// "1 ball", "1,000 balls"
gbBalls(baN)
BEGIN
  IF baN == 1 THEN RETURN "1 ball"; END;
  RETURN gbCm(STRING(baN, 2, 0)) + " balls";
END;

// One line of a page of text on G1.
gbLn(lnS, lnY, lnC)
BEGIN
  TEXTOUT_P(lnS, G1, 12, lnY, 1, lnC, 300);
END;

gbKfmt(kfV)
BEGIN''')
r('''// The soft keys.  DRAWMENU paints''', '''// beta ver03: after a form, a menu or a message, let go of the finger and
// of every key, so that nothing left over acts on the board.
gbQuiet()
BEGIN
  gbDrain();
  REPEAT UNTIL GETKEY == -1;
END;

// The soft keys.  DRAWMENU paints''')
# ---- the overlays: the lowest pixel too, and the label inside a bar
r('''gbLblTop(ltK, ltW)
BEGIN''', '''// beta ver03: gbLblLow gives the lowest pixel (largest y) in the same way, for
// a count that has to stand inside its bar.
gbLblLow(llK, llW)
BEGIN
  LOCAL llY, llPX, llI;
  llY := 0;
  IF gbOvl >= 1 THEN
    llY := gbEy(llK + 1) + 2;
    IF llK > 0 THEN llY := MAX(llY, gbEy(llK + 1) + (gbEy(llK) - gbEy(llK + 1)) * MIN(1, llW / gbBw)); END;
    IF llK < gbR THEN llY := MAX(llY, gbEy(llK + 1) + (gbEy(llK + 2) - gbEy(llK + 1)) * MIN(1, llW / gbBw)); END;
  END;
  IF gbOvl >= 2 THEN
    FOR llPX FROM gbPx(llK) - llW TO gbPx(llK) + llW DO
      llI := llPX - gbX0 + 1;
      IF llI >= 1 AND llI <= (gbR + 1) * gbBw + 1 THEN llY := MAX(llY, gbNy(llI)); END;
    END;
  END;
  RETURN CEILING(llY);
END;

gbLblTop(ltK, ltW)
BEGIN''')
r('''  LOCAL bkY;
  bkX := gbX0 + bkK * gbBw;''', '''  LOCAL bkY, bkL;
  gbLbY(bkK + 1) := -1;
  bkX := gbX0 + bkK * gbBw;''')
r('''          TEXTOUT_P(gbCm(bkS), G3, bkX + IP(gbBw / 2) - 3 * DIM(bkS), bkTop + 2, 1, bkC);''', '''          // beta ver03: under the overlays where the bar has the room, and
          // the dotted lines leave the place out (gbDotV)
          bkY := bkTop + 2;
          bkL := gbLblLow(bkK, 3 * DIM(bkS) + 1);
          IF bkL >= bkY AND bkL + 1 <= gbHB - 12 THEN bkY := bkL + 1; END;
          gbLbY(bkK + 1) := bkY;
          gbLbW(bkK + 1) := 3 * DIM(bkS) + 1;
          TEXTOUT_P(gbCm(bkS), G3, bkX + IP(gbBw / 2) - 3 * DIM(bkS), bkY, 1, bkC);''')
r('''  LOCAL dvY;
  FOR dvY FROM dvY1 TO dvY2 STEP 3 DO PIXON_P(G3, dvX, dvY, dvCol); END;''', '''  LOCAL dvY, dvB, dvT;
  // beta ver03: not through the count that stands inside this bar
  dvB := MAX(0, MIN(gbR, IP((dvX - gbX0) / gbBw)));
  dvT := gbLbY(dvB + 1);
  IF ABS(dvX - gbPx(dvB)) > gbLbW(dvB + 1) THEN dvT := -1; END;
  FOR dvY FROM dvY1 TO dvY2 STEP 3 DO
    IF dvT < 0 OR dvY < dvT OR dvY > dvT + 11 THEN PIXON_P(G3, dvX, dvY, dvCol); END;
  END;''')
r('''  gbCnt := MAKELIST(0, K, 1, gbR + 1, 1);
  // pass''', '''  gbCnt := MAKELIST(0, K, 1, gbR + 1, 1);
  gbLbY := MAKELIST(-1, K, 1, gbR + 1, 1);
  gbLbW := MAKELIST(0, K, 1, gbR + 1, 1);
  // pass''')
# ---- the sentence at the top
S.cut('  // ---- the title, or the warning that the normal', '  // ---- the pegs: row r has', '')
r('''gbReadL(rlClr)
BEGIN''', '''// beta ver03: the sentence at the top of the board: what the pile means so
// far, or, with the normal curve on, how far to trust that curve.
gbSay(syClr)
BEGIN
  LOCAL syS, syN;
  syN := gbN;
  IF gbPrev == 1 THEN syN := 0; END;
  IF syClr == 1 THEN RECT_P(G3, 0, 0, 319, 11, gbWHT, gbWHT); END;
  IF syN == 0 THEN
    syS := "A ball's bin is the number of times it bounces right.";
  ELSE
    syS := "Right bounces per ball: " + gbF(gbSum / gbN, 2) + " on average; theory says " + gbF(gbMu, 2) + ".";
  END;
  IF gbOvl >= 2 AND gbPoor == 1 THEN
    syS := "The usual rule calls the normal curve rough here: ";
    IF gbMu < 5 THEN
      syS := syS + "Rp = " + gbF(gbMu, 2) + " < 5.";
    ELSE
      syS := syS + "R(1-p) = " + gbF(gbR * (1 - gbP), 2) + " < 5.";
    END;
    IF syN > 0 THEN syS := "Average " + gbF(gbSum / gbN, 2) + ", theory " + gbF(gbMu, 2) + ". The normal curve may be a rough fit."; END;
  END;
  TEXTOUT_P(syS, G3, 4, 1, 1, #000000h, 314);
END;

gbReadL(rlClr)
BEGIN''')
r('''  rlN := gbN;
  IF gbPrev == 1 THEN rlN := 0; END;
  IF rlClr''', '''  rlN := gbN;
  IF gbPrev == 1 THEN rlN := 0; END;
  gbSay(rlClr);
  IF rlClr''')
r('gbF(gbP, 2)', 'gbPT()', 5)
# ---- pouring and dropping
r('''    poN := gbCm(STRING(gbN, 2, 0));
''', '''    poN := gbCm(STRING(gbN, 2, 0));
''')
r('IF poK == 42 THEN poOn := 0; END;', 'IF poK == 47 THEN poOn := 0; END;')
r('IF mlK == 42 THEN gbPour(2, 0); END;', 'IF mlK == 47 THEN gbPour(2, 0); mlNew := 1; END;')
r('gbMsg := "poured " + gbCm(STRING(poNew, 2, 0)) + " balls: n = "', 'gbMsg := "poured " + gbBalls(poNew) + ": n = "')
r('TEXTOUT_P("Dropping " + gbCm(STRING(dfN, 2, 0)) + " balls ...", G0, 76, 112, 2, gbORNG);', 'TEXTOUT_P("Dropping " + gbBalls(dfN) + " ...", G0, 76, 112, 2, gbORNG);')
r('TEXTOUT_P("Dropping " + gbCm(STRING(bgN, 2, 0)) + " balls in MicroPython", G0, 26, 98, 2, gbORNG);', 'TEXTOUT_P("Dropping " + gbBalls(bgN) + " in MicroPython", G0, 26, 98, 2, gbORNG);')
r('gbMsg := gbEng + ", " + gbCm(STRING(bgM, 2, 0)) + " balls in "', 'gbMsg := gbEng + ", " + gbBalls(bgM) + " in "')
r('R = int(float(ppl("GB_R")))', 'R = int(float(ppl("GB_R")) + 0.5)')
r('n = int(float(ppl("GB_PYN")))', 'n = int(float(ppl("GB_PYN")) + 0.5)')
# ---- the forms
S.cut('  LOCAL srR;\n', '// Change p, the chance', '''  LOCAL srR;
  srR := gbR;
  // beta ver03: a wrong number is refused with the limits, and the form
  // comes back with it; the same R again keeps the balls
  WHILE INPUT({{srR,[0]}}, "Rows of pegs", {"R:"},
    {"3 to 12 rows; the bins are 0 .. R right bounces"}) == 1 DO
    gbQuiet();
    IF srR >= 3 AND srR <= 12 AND IP(srR) == srR THEN
      IF srR <> gbR THEN
        gbR := srR;
        gbLayout();
        gbClear();
      END;
      RETURN 1;
    END;
    MSGBOX("R must be a whole number from 3 to 12.");
    gbQuiet();
  END;
  gbQuiet();
  RETURN 0;
END;

''')
S.cut('  LOCAL spP;\n', '// Animation speed: frames', '''  LOCAL spP;
  spP := gbP;
  WHILE INPUT({{spP,[0]}}, "Probability of a right bounce", {"p:"},
    {"From 0.05 to 0.95; 0.5 is Galton's board"}) == 1 DO
    gbQuiet();
    IF spP >= 0.05 AND spP <= 0.95 THEN
      IF spP <> gbP THEN
        gbP := spP;
        gbClear();
      END;
      RETURN 1;
    END;
    MSGBOX("p must be from 0.05 to 0.95. Closer to 0 or 1, nearly every ball would fall into one bin.");
    gbQuiet();
  END;
  gbQuiet();
  RETURN 0;
END;

''')
r('  IF ssI > 0 THEN gbSpd := ssI; END;\n', '  gbQuiet();\n  IF ssI > 0 THEN gbSpd := ssI; END;\n')
r('then try again.");\n  END;\n', 'then try again.");\n  END;\n  gbQuiet();\n')
# ---- the paths
r('    gbMsg := "too many paths to draw (" + ltT + "), any key = back";', '    gbMsg := "Paths are drawn for up to 8 rows; here " + ltT + ".";')
r('''  ltN := 0;
  FOR ltM''', '''  ltP := " paths";
  IF ltC == 1 THEN ltP := " path"; END;
  ltN := 0;
  FOR ltM''')
r('LOCAL ltM, ltR, ltS, ltN, ltC, ltT;', 'LOCAL ltM, ltR, ltS, ltN, ltC, ltT;\n  LOCAL ltP;')
r('TEXTOUT_P(ltT + " paths", G1', 'TEXTOUT_P(ltT + ltP, G1')
r('gbMsg := ltT + " paths lead to bin " + gbCm(STRING(ltK, 2, 0)) + ", any key = back";', '''IF ltC == 1 THEN ltP := " path leads to bin "; ELSE ltP := " paths lead to bin "; END;
  gbMsg := ltT + ltP + STRING(ltK, 2, 0) + ", any key = back";''')
# ---- the bar panel
r('  LOCAL biX, biS, biF, biE, biT, biQ;\n', '  LOCAL biX, biS, biF, biE, biT, biQ;\n  LOCAL biH;\n')
r('''" to " + gbCm(gbF(biK + 0.5, 1)) + " = " + gbCm(gbF(biA, 4)), G1, 14, 88, 1, gbNCol);''', '''" to " + gbCm(gbF(biK + 0.5, 1)) + " = " + gbCm(gbF(biA, 4)) + biT, G1, 14, 88, 1, gbNCol, 300);''')
r('    TEXTOUT_P("normal area " +', '''    biT := "";
    IF gbPoor == 1 THEN biT := " (rough: Rp or R(1-p) < 5)"; END;
    TEXTOUT_P("normal area " +''')
S.cut('    IF gbPoor == 1 THEN\n      TEXTOUT_P("(continuity', '    TEXTOUT_P("C(" + gbCm(STRING(gbR, 2, 0)) + "," + gbCm(STRING(biK, 2, 0)) + ") = "', '''    // beta ver03: the probability in one sentence
    biH := ROUND(100 * biP, 0);
    biT := "So about " + STRING(biH, 2, 0) + " of every 100 balls should land in this bin.";
    IF biH < 1 THEN biT := "So fewer than 1 of every 100 balls should land in this bin."; END;
    TEXTOUT_P(biT, G1, 14, 101, 1, #000000h, 300);
    biS := " paths lead to this bin";
    IF biC == 1 THEN biS := " path leads to this bin"; END;
''')
r('gbCm(STRING(biC, 2, 0)) + " paths lead to this bin"', 'gbCm(STRING(biC, 2, 0)) + biS')
S.cut('    gbMsg := "tap this bar again = its paths, any key = back";', '      IF gbTapY >= gbHT - 4', '''    gbMsg := "tap this bar again = its paths, another bar = its numbers";
    gbMsgC := gbFOOT;
    gbFoot(G1);
    BLIT_P(G0, 0, 0, G1);
    DRAWMENU({"Paths", "", "", "", "Help", "Back"});
    biW := gbWaitAny();
    biGo := 0;
    IF biW == -1 AND gbTapY >= 218 THEN
      IF gbTapX < 53 THEN gbLattice(biK); biGo := 1; END;
      IF gbTapX >= 214 AND gbTapX < 267 THEN gbHelp(4); biGo := 1; END;
    END;
    IF biW == -1 AND gbTapY < 218 THEN
''')
r('          gbLattice(biK);\n        ELSE', '          gbLattice(biK);\n          biGo := 1;\n        ELSE')
# ---- the Poisson page
r('  RETURN STRING(msV, 2, 3);', '  IF ABS(msV * 1000 - ROUND(msV * 1000, 0)) < 0.000001 THEN RETURN STRING(msV, 2, 3); END;\n  RETURN gbF(msV, 4);')
r(' (p not a simple ratio)', ' (p has over 3 decimals)')
r('TEXTOUT_P(CHAR(956) + " = Rp = " + pwMu + " fixed: more rows R, smaller p = " + CHAR(956) + "/R", G1, 6, 20, 1, #000000h, 308);', 'TEXTOUT_P(CHAR(956) + " = Rp stays " + pwMu + ". More rows R and a smaller p = " + CHAR(956) + "/R:", G1, 6, 20, 1, #000000h, 308);')
r('''      TEXTOUT_P(pwT + ": p is not a simple ratio, so", G1, 6, 180, 1, gbGRAY, 308);
      TEXTOUT_P("there is no exact limit (decimals only)", G1, 6, 193, 1, gbGRAY, 308);''', '''      TEXTOUT_P(pwT + ": p has too many decimals for the CAS;", G1, 6, 180, 1, gbGRAY, 308);
      TEXTOUT_P("the limit is the Poisson formula all the same:", G1, 6, 193, 1, gbGRAY, 308);''')
r('''  // ---- the Poisson formula with this k, and its decimal (PPL) ----
''', '''  // beta ver03: how close the bars have come, where the line is free
  IF pwWait == 0 AND gbPsMD > 0 AND DIM(pwT) + 3 + DIM(gbShow(gbPsTx)) <= 46 THEN
    pwV := ABS(gbPsB(4 * gbPsK + 3) - gbPsB(4 * gbPsK + 4));
    pwS := "differ by " + gbF(pwV, 4);
    IF pwV < 0.00005 THEN pwS := "agree to 4 decimals"; END;
    TEXTOUT_P("With " + gbCm(STRING(gbPsR(3), 2, 0)) + " rows the binomial and the Poisson " + pwS + ".", G1, 6, 193, 1, #000000h, 308);
  END;
  // ---- the Poisson formula with this k, and its decimal (PPL) ----
''')
r('''  TEXTOUT_P(CHAR(8646) + " or tap a bar = k, Esc or tap outside = back", G1, 6, 224, 1, gbFOOT, 308);
  BLIT_P(G0, 0, 0, G1);
''', '''  BLIT_P(G0, 0, 0, G1);
  // beta ver03: soft keys, with this page's help
  DRAWMENU({"k-1", "k+1", "", "", "Help", "Back"});
''')
S.cut('    IF pnK == -1 THEN\n      // a tap on the bars', '    ELSE\n      IF pnK == 7', '''    IF pnK == -1 THEN
      // a tap on the bars (or their k labels) picks that k
      IF gbTapX >= 34 AND gbTapX < 312 AND gbTapY >= 40 AND gbTapY <= 152 THEN
        pnW := (312 - 34) / (gbPsKm + 1);
        gbPsK := MIN(gbPsKm, MAX(0, IP((gbTapX - 34) / pnW)));
      END;
      IF gbTapY >= 218 THEN
        pnW := MIN(6, IP(gbTapX / 53.4) + 1);
        IF pnW == 1 THEN pnK := 7; END;
        IF pnW == 2 THEN pnK := 8; END;
        IF pnW == 5 THEN gbHelp(5); END;
        IF pnW == 6 THEN pnK := 4; END;
      END;
    END;
    IF pnK > -1 THEN
''')
r('''    ELSE
      IF pnK == 7''', '''      IF pnK == 7''')
# ---- help
H = [
 ('Reading the board', 'gbBLUE', 'gbLBLU', '''#At each of the R rows of pegs a ball bounces right with
#probability p, or else left. Its bin is the number of right
#bounces, 0 to R. A blue bar counts the balls in that bin.

@n: how many balls have fallen, 5,000 at most.
@%: their average number of right bounces, the red dotted line.
@s: their standard deviation, a typical distance from the average.

!Rp: the average that theory expects, the magenta dotted line.
!~(Rp(1-p)): the standard deviation that theory expects.
!Magenta squares: the count expected in each bin, n times P(k).
!P(k): the probability of exactly k right bounces.

&More balls bring % close to Rp, s close to ~(Rp(1-p)), and the
&bars close to the squares.'''),
 ('Where the bell comes from', 'gbGRN', 'gbLGRN', '''#The bins follow the binomial distribution, Binomial(R, p):
!P(k) = C(R,k) p^k (1-p)^(R-k)

&The bell comes from the ROWS. Each bin is a sum of R small
&steps, and a sum of many steps is nearly normal. More BALLS do
&not make a bell: they only fill in the shape that R and p give.

#Menu, Overlay: once more adds the normal curve, in green.
#The usual rule trusts it when Rp and R(1-p) are both 5 or more.
#Below 5 it is drawn in gray, and the top line calls it rough.
#With p = 0.5 it can still come close: the rule is a cautious one.

@Try it: Up for 12 rows; then Left a few times, and watch the
@shape lean to one side.'''),
 ('Keys and touch', 'gbORNG', 'gbLORN', '''#Drop: one ball, and you watch it fall. The - key does the same.
#×10: ten balls. ×100: a hundred at once; so does the + key.
#Pour: a stream until you tap again. The 0 key does the same.
#Rows: how many rows. Menu: everything else; so does Enter.

@Hold a finger on the funnel: pour until you lift it.
@Drag sideways over the pegs: p follows your finger.
@Tap a bar: its numbers. Tap it again: the paths that lead there.

!^ change p by 0.05, _ change the rows by 1. A new p or R
!starts an empty board, because the old bars no longer fit it.

&Pascal's triangle (menu): how many balls passed each peg, or
&how many paths lead to it. It needs 9 rows or fewer.
&Color by SDs (menu): green within 1 SD of Rp, orange within 2.'''),
 ("A bar's numbers", 'gbMAG', 'gbLGRY', '''#Observed: the part of your balls that fell into this bin.

!P(k) = C(R,k) p^k (1-p)^(R-k)
!C(R,k): how many paths lead to the bin. Every path to bin k has
!k rights and R-k lefts, so all of them have the same probability.
!Expected count: n times P(k).

@Exact (CAS): the calculator's algebra system gives P(k) as a
@fraction. For 8 rows and p = 0.5, P(4) = 70/256 = 35/128.
@Decimal: the fraction did not fit or could not be had.

&Normal area: a bar is 1 wide, so bin 4 is compared with the area
&under the normal curve from 3.5 to 4.5. That half on each side
&is called the continuity correction.'''),
 ('Where Poisson comes from', 'gbGRN', 'gbLGRN', '''#Keep the average | = Rp as it is, and add rows. Then p = |/R gets
#smaller: many chances to bounce right, each one unlikely.

!The binomial bars (R, 4R and 16R rows) come closer and closer
!to the green Poisson bars: P(k) = |^k e^(-|) / k!
!e is 2.71828..., and k! is 1 times 2 times 3 ... up to k.

@Tap a bar, or press ^, to pick another k. The four numbers
@under the chart belong to that k.
@The CAS takes the limit for R without end, and gets the
@Poisson formula itself.

&So counts of rare events with many chances, such as wrong
&numbers dialed in a day, often follow a Poisson distribution.'''),
 ('Limits and sources', 'gbGRAY', 'gbLGRY', '''#R: 3 to 12 rows. p: 0.05 to 0.95. Balls: 5,000 at most.
#Fill to 5,000 uses MicroPython; if that fails, the program
#drops the balls itself, which takes half a minute or so.

@The balls fall by the calculator's random numbers, so no two
@boards are alike. A real board has pegs that are not perfect.

!When you leave, Home keeps GB_CNT (the counts, bin 0 first),
!GB_N, GB_R, GB_P, and GB_PEG (the balls that passed each peg).

&The board: Francis Galton, 1873, who called it the quincunx.
&The bell as the limit of the binomial: de Moivre and Laplace.
&An older computer version came with Epi Info 6.

#GaltonBoard beta ver03, December 2026. Roger D. Metcalf.'''),
]
C = {'#': '#000000h', '@': 'gbBLUE', '!': 'gbMAG', '&': 'gbGRN'}
def q(s): return s.replace('%', '\x01').replace('~', '√').replace('|', 'μ').replace('^k', '\x02').replace('^(', '\x03').replace('^', '⇆').replace('_', '⇅' if 'GB_' not in s else '_').replace('\x02', '^k').replace('\x03', '^(')
out = '''// beta ver03: six pages; hpS is the page to open at.  Any key or tap turns the
// page, Esc leaves.
gbHelp(hpS)
BEGIN
'''
for i, (t, c, b, body) in enumerate(H, 1):
    out += '  IF hpS <= %d THEN\n    DIMGROB_P(G1, 320, 240, #FFFFFFh);\n    RECT_P(G1, 4, 4, 315, 235, %s, gbWHT);\n    TEXTOUT_P("GaltonBoard help %d/6: %s", G1, 12, 8, 2, %s, 300);\n' % (i, c, i, t, c)
    y = 28
    for l in body.split('\n'):
        if not l: y += 5; continue
        s = '"' + q(l[1:]) + '"'
        s = s.replace('\x01', '" + CHAR(57344) + "').replace('"" + ', '').replace(' + ""', '')
        out += '    gbLn(%s, %d, %s);\n' % (s, y, C[l[0]]); y += 13
    if y > 222: print('help', i, 'ends at', y)
    out += '    gbLn("%s", 221, gbFOOT);\n    BLIT_P(G0, 0, 0, G1);\n    IF gbWaitAny() == 4 THEN RETURN; END;\n  END;\n' % ('any key = page %d, Esc = back' % (i + 1) if i < 6 else 'any key = back')
out += 'END;\n\n'
S.cut('// Three pages of explanation (beta 3', '// The Enter-key menu', '')
r('// Every lattice path from the funnel', out + '// Every lattice path from the funnel')
r('IF mnI == 15 THEN gbHelp(); END;', 'IF mnI == 15 THEN gbHelp(1); END;')
r('  IF mnI == 0 THEN RETURN 1; END;\n', '  gbQuiet();                                   // beta ver03\n  IF mnI == 0 THEN RETURN 1; END;\n')
# ---- the opening page
S.cut('  TEXTOUT_P("Galton Board", G1, 14, 10, 4, gbBLUE);', '  BLIT_P(G0, 0, 0, G1);', '''  TEXTOUT_P("Galton Board", G1, 14, 10, 4, gbBLUE);
  gbLn("Balls fall through rows of pegs. At every peg a ball bounces", 42, #000000h);
  gbLn("right with probability p, or else left. The bars at the bottom", 55, #000000h);
  gbLn("count how many times each ball bounced right.", 68, #000000h);
  gbLn("No one can say where the next ball will go. But a thousand", 88, gbMAG);
  gbLn("balls make nearly the same shape every time: the binomial", 101, gbMAG);
  gbLn("distribution, and with many rows a bell.", 114, gbMAG);
  gbLn("What to do: press Drop and follow one ball. Then press " + CHAR(215) + "100", 134, gbGRN);
  gbLn("a few times and read the sentence at the top. Then tap a bar.", 147, gbGRN);
  gbLn("Menu, Help has six pages.", 167, gbGRAY);
  TEXTOUT_P("Any key or tap = start", G1, 12, 188, 2, gbFOOT, 292);
  gbLn("GaltonBoard beta ver03", 214, gbGRAY);
''')
# ---- the main loop
r('LOCAL mlSl, mlBin, mlBl;', 'LOCAL mlSl, mlBin, mlBl, mlNew;')
r('''  mlGo := 1;
  WHILE mlGo == 1 DO
    gbScene();
    gbFrame();
    gbMsg := "";                     // a status line is shown once
    REPEAT mlK''', '''  mlGo := 1; mlNew := 1;
  WHILE mlGo == 1 DO
    // beta ver03: a key or a tap without a job draws nothing
    IF mlNew == 1 THEN gbScene(); END;
    IF mlNew > 0 THEN gbFrame(); END;
    IF mlNew > 0 AND DIM(gbMsg) > 0 THEN gbMsg := ""; END;   // a status line is shown once
    mlNew := 0;
    REPEAT mlK''')
r('''        gbDrain();
        mlSl := MIN(6''', '''        gbDrain(); mlNew := 1;
        mlSl := MIN(6''')
r('          gbPress(mlX, mlY);\n', '          gbPress(mlX, mlY); mlNew := 1;\n')
r('            gbBinInfo(mlBin);\n', '            gbBinInfo(mlBin); mlNew := 1;\n')
r('IF mlK == 50 THEN gbDropFast(100); END; ', 'IF mlK == 50 THEN gbDropFast(100); mlNew := 1; END; ')
r('IF mlK == 45 THEN gbDropAnim(); END; ', 'IF mlK == 45 THEN gbDropAnim(); mlNew := 1; END; ')
S.cut('      IF mlK == 7 OR mlK == 8 THEN ', '      IF mlK == 30 THEN mlGo', '''      IF mlK == 7 OR mlK == 8 OR mlK == 2 OR mlK == 12 THEN gbStep(mlK); mlNew := 1; END;   // arrows
''')
r('IF mlK == 30 THEN mlGo := gbMenu(); END; ', 'IF mlK == 30 THEN mlGo := gbMenu(); mlNew := 1; END; ')
r('''gbInit()
BEGIN''', '''// beta ver03: an arrow key.  Left and Right change p by 0.05, Up and Down
// the rows by 1.  At the end of the range it says so and keeps the balls.
gbStep(stK)
BEGIN
  LOCAL stP, stR;
  stP := gbP; stR := gbR;
  gbMsgC := gbMAG;
  IF stK == 7 THEN stP := MAX(0.05, gbP - 0.05); gbMsg := "p = 0.05 is the smallest here: nothing changed"; END;
  IF stK == 8 THEN stP := MIN(0.95, gbP + 0.05); gbMsg := "p = 0.95 is the largest here: nothing changed"; END;
  IF stK == 2 THEN stR := MIN(12, gbR + 1); gbMsg := "12 rows is the most: nothing changed"; END;
  IF stK == 12 THEN stR := MAX(3, gbR - 1); gbMsg := "3 rows is the fewest: nothing changed"; END;
  IF stP <> gbP THEN
    gbP := stP;
    gbClear();
    gbMsg := "p = " + gbPT() + ": the counts were cleared (new board)";
  END;
  IF stR <> gbR THEN
    gbR := stR;
    gbLayout();
    gbClear();
    gbMsg := STRING(gbR, 2, 0) + " rows: the counts were cleared (new board)";
  END;
END;

gbInit()
BEGIN''')
S.save()
META = dict(changed=[
 ('A sentence at the top of the board', 'says what the pile means: "Right bounces per ball: 3.86 on average; theory says 4.00." Until now the main page had letters and numbers only.'),
 ('An arrow key at the end of its range keeps the balls.', 'Up at 12 rows, Down at 3, Left at p = 0.05 and Right at 0.95 changed nothing but cleared up to 5,000 balls. They now say "12 rows is the most: nothing changed".'),
 ('The Poisson page no longer says that a limit does not exist.', 'With p = 0.3333 it said "there is no exact limit", and printed the limit one line lower. Now: "p has too many decimals for the CAS; the limit is the Poisson formula all the same".'),
 ('The 0 key pours.', 'The program looked for key 42, which is the 1 key; the 0 key is 47.'),
 ('A finger left over from a menu, a form or a message', 'no longer drops a ball or opens a bar.'),
 ('A wrong R or p is refused with the limits, and the form comes back with it.', '4.5 rows was taken as 4 without a word. The same R or p again keeps the balls.'),
 ('A bar\'s numbers and the Poisson page have soft keys,', 'Help among them, which opens at the page that explains them. A bar\'s probability is said in words: "So about 27 of every 100 balls should land in this bin."'),
 ('The count inside a tall bar stands clear', 'of the magenta square and of the dotted lines.'),
 ('Help has six pages, not three,', 'with every letter of the board, the continuity correction, the limits and the sources. The opening page says what to do first.'),
 ('p is shown with the decimals it has,', 'where 0.3333 was shown as 0.33. "1 path leads", not "1 paths lead". MicroPython rounds the numbers it reads from PPL. A key without a job draws nothing.')],
 fixed=[('An arrow key at the end of its range cleared all the balls', 'The board was cleared whether or not the number had changed'),
  ('"There is no exact limit" over the limit itself', 'A p that the program cannot write as a fraction was taken for one without a limit'),
  ('"Too many paths to draw" for one path', 'The rule looks at the number of rows, and the message spoke of the paths'),
  ('The 0 key did nothing and the 1 key poured', 'The wrong key number'),
  ('A finger still down after a menu dropped a ball', 'Only the keys were emptied, not the touch screen'),
  ('The tallest bar\'s count was crossed by two dotted lines and a square', 'Inside a bar nothing kept its place free')],
 steps=['The opening page: every line is whole.', '×100: the sentence at the top is whole, and the funnel does not touch it. The count in the tallest bar can be read.', 'The 0 key starts a stream of balls and stops it. The 1 key does nothing.', 'Rows: 4.5 is refused, and the form comes back with 4.5. Then 12.', '×100, then Up: "12 rows is the most: nothing changed", and the balls are still there.', 'Menu, Right-bounce probability p: 0.3333. Tap the bar over 4: "(p has over 3 decimals)". Soft key Help: page 4 of 6. Back.', 'Menu, Where Poisson comes from: "stays 3.9996", and the two gray lines about the CAS are whole. k+1, k-1, Help, Back.', 'p = 0.5 again, 8 rows, the same page: the CAS gives the limit, and under it stands "With 128 rows the binomial and the Poisson differ by 0.0031."', 'Tap bar 4, then Paths: 70 paths are drawn, and a key goes back to the bar\'s numbers.', 'Menu, Fill to 5,000: MicroPython, and the time it took.', 'Menu, Reset the counts, with the finger held a moment longer: no ball drops.', 'Help 1 to 6: every line is whole.'],
 choices=[('The board holds 5,000 balls at most', 'the footer and help page 6 say so'), ('The usual rule (Rp and R(1-p) both 5 or more) calls the normal curve rough at the start, where it lies within 0.0035 of every bar', 'help page 2 says that the rule is a cautious one')],
 limits='The CAS lines and the MicroPython part were not run: the simulation has neither, and showed the decimals and the slower way. They did not change, apart from the rounding of two numbers.',
 book=['The title "Galton Board" at the top of the board made room for a sentence.', 'Help has six pages, not three.', 'A picture of the board, of a bar\'s numbers, of the Poisson page or of the help needs a new capture.'],
 same='No probability, area, limit or count changed.')
