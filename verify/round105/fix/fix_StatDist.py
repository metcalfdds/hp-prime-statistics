"""fix_StatDist.py -- round 105: programs/StatDist_beta_ver02.txt from beta ver01, by exact replacements."""
from r105 import B
b = B('programs/StatDist_beta_ver01.txt', 'programs/StatDist_beta_ver02.txt')
b.r('// STATDIST - beta ver01\n', '// STATDIST - beta ver02\n')
b.r('// beta ver01 (28 Nov 2026): Round 23:', '''// beta ver02 (22 Dec 2026): Round 105: RIGHT ENTRIES REFUSED, AND BETWEEN FOR COUNTS.  A lower or upper tail was refused with
//   "x must be from -10,000 to 10,000 here" when the program's own a and b (for the a<X<b key), which the student never
//   saw, passed 10,000: Normal(10,000, 1) with x = 10,000, LogNormal(9, 1) with x = 8,000.  Only numbers that were
//   typed are tested now.  For a count (Binomial, Poisson, Geometric, Negative binomial, Hypergeometric) the menu
//   and the soft key say a ≤ X ≤ b, because both ends are counted (they said a < X < b).  The first menu calls the
//   value x (k for a count), as the form and the plot do, not a.  A probability just below 1 reads "> 0.999999", not
//   "= 1.000000".  The LogNormal's μ runs from -15 (the form said -100, and refused it).  "Working ..." shows
//   before a curve is worked out; the window is worked out once and not twice, the CDF at every
//   column only when its curve is on the plot, and 0 (refit) with nothing to change draws at once: the Gamma's first
//   plot takes about 7 seconds on a G1 instead of 27.  Home's line at the end names the distribution.  "re-offence" is "re-offense".  verify/round105/test/test_StatDist.py
//   is the check.
// beta ver01 (28 Nov 2026): Round 23:''')
# 1. only typed bounds are tested
b.r('''  // v2.7g: a typed bound of 50 digits or more (or a k past 1E9)
  abM := st_LimX(dId, MAX(ABS(a_val), ABS(b_val)));
  IF DIM(abM) > 0''', '''  // v2.7g: a typed bound of 50 digits or more (or a k past 1E9).  beta ver02:
  // only a bound that was typed; the program's own (st_DefAB) can pass the
  // limit for a value, and the student never saw it
  abM := "";
  IF abTl == 3 AND abFull == 1 THEN
    IF a_val <> abD(1) THEN abM := st_LimX(dId, a_val); END;
    IF DIM(abM) == 0 AND b_val <> abD(2) THEN abM := st_LimX(dId, b_val); END;
  END;
  IF DIM(abM) > 0''')
# 2. time
b.r('''LOCAL stFW;
''', '''LOCAL stFW;
//  stWK  (beta ver02) the last window st_FitWin worked out, {family, p1, p2, p3, lo, hi}
//  stCF  (beta ver02) 1 when stCd and stSv hold the window of a continuous curve
LOCAL stWK, stCF;
''')
b.r('  stCut := {0, 0}; stFW := 1;\n', '  stCut := {0, 0}; stFW := 1; stWK := {}; stCF := 0;\n')
b.r('''// ---- probability / density formatter ----
// v2.2:''', '''// ---- beta ver02: a note on the screen before a curve is worked out ----
st_Busy()
BEGIN
  RECT_P(G0, 90, 96, 230, 126, stORN, stLORN);
  TEXTOUT_P("Working ...", G0, 126, 103, 2, #000000h, 100);
END;

// ---- probability / density formatter ----
// v2.2:''')
b.r('''    RETURN {fwS(1) - 0.05*fwW, fwS(2) + 0.05*fwW};
  END;
''', '''    RETURN {fwS(1) - 0.05*fwW, fwS(2) + 0.05*fwW};
  END;
  // beta ver02: worked out once for each family and set of parameters (the
  // form asks for it, and then the plot)
  IF SIZE(stWK) == 6 THEN
    IF stWK(1) == fwI AND stWK(2) == fwP(1) AND stWK(3) == fwP(2) AND stWK(4) == fwP(3) THEN RETURN {stWK(5), stWK(6)}; END;
  END;
  st_Busy();
''')
b.r('''  RETURN {fwLo, fwHi};
END;''', '''  stWK := {fwI, fwP(1), fwP(2), fwP(3), fwLo, fwHi};
  RETURN {fwLo, fwHi};
END;''')
b.r('''  LOCAL caSd, caLo, caHi, caJ;
''', '''  LOCAL caSd, caLo, caHi, caJ;
  IF stDisc == 0 THEN st_Busy(); END;
''')
b.r('''    FOR caI FROM 1 TO caN DO
      caX := stLo + (caI - 1)*(stHi - stLo)/stW;
      stPd(caI) := st_pdf(stId, stPar, caX);
      stCd(caI) := st_cdf(stId, stPar, caX);
      // v2.7e: the right tail.  Where F(x) is at most 1/2, 1 - F(x) is
      // exact to the last digit (nothing near 1 is subtracted); above
      // 1/2 it is st_sf, the family's own right tail.
      stSv(caI) := 1 - stCd(caI);
      IF stCd(caI) > 0.5 THEN stSv(caI) := st_sf(stId, stPar, caX); END;
    END;
''', '''    // beta ver02: the density alone; F(x) at every column only when its
    // curve is on the plot (st_CdFill)
    stCF := 0;
    FOR caI FROM 1 TO caN DO
      stPd(caI) := st_pdf(stId, stPar, stLo + (caI - 1)*(stHi - stLo)/stW);
    END;
''')
b.r('''// ---- build the caches: once per parameter or window change ----''', '''// ---- beta ver02: F(x) and P(X > x) at every pixel column, for the CDF
// curve of a continuous distribution (until then st_Cache did it for every
// plot, most of a Gamma's 27 seconds).  While the curve is off, a drag asks
// st_cdf or st_sf for the one x under the finger.  v2.7e: where F(x) is at
// most 1/2, 1 - F(x) is exact to the last digit; above 1/2 the right tail is
// st_sf, the family's own, and F(x) is 1 - st_sf (cfU = 1 once F has passed
// 1/2; F never falls), so a column takes one of the two and not both.
st_CdFill()
BEGIN
  LOCAL cfI, cfX, cfU;
  st_Busy();
  cfU := 0;
  FOR cfI FROM 1 TO stW + 1 DO
    cfX := stLo + (cfI - 1)*(stHi - stLo)/stW;
    IF cfU == 0 THEN
      stCd(cfI) := st_cdf(stId, stPar, cfX);
      stSv(cfI) := 1 - stCd(cfI);
      IF stCd(cfI) > 0.5 THEN stSv(cfI) := st_sf(stId, stPar, cfX); cfU := 1; END;
    ELSE
      stSv(cfI) := st_sf(stId, stPar, cfX);
      stCd(cfI) := 1 - stSv(cfI);
    END;
  END;
  stCF := 1;
END;

// ---- build the caches: once per parameter or window change ----''')
b.r('''  IF stOvC == 1 THEN
    dcY := stPB''', '''  IF stOvC == 1 THEN
    IF stCF == 0 THEN st_CdFill(); END;
    dcY := stPB''')
b.r('  IF stDrg == 1 AND cfV >= stLo AND cfV <= stHi THEN RETURN stCd(', '  IF stDrg == 1 AND stCF == 1 AND cfV >= stLo AND cfV <= stHi THEN RETURN stCd(')
b.r('  IF stDrg == 1 AND sfV >= stLo AND sfV <= stHi THEN RETURN stSv(', '  IF stDrg == 1 AND stCF == 1 AND sfV >= stLo AND sfV <= stHi THEN RETURN stSv(')
b.r('''// A red line for x (or a, or b) with its letter;''', '''// ---- beta ver02: refit (0, the Refit key, the options menu) ----
// The caches stay when the window is the one already on the plot.
st_Refit()
BEGIN
  LOCAL rfA, rfB;
  rfA := stLo; rfB := stHi;
  st_Fit(1);
  IF stLo <> rfA OR stHi <> rfB THEN st_Cache(); END;
END;

// A red line for x (or a, or b) with its letter;''')
b.r('    IF opA == 6 THEN st_Fit(1); st_Cache(); END;', '    IF opA == 6 THEN st_Refit(); END;')
b.r('                  DEFAULT st_Fit(1); st_Cache();', '                  DEFAULT st_Refit();')
b.r('        IF plK == 42 THEN st_Fit(1); st_Cache(); END;   // 0: refit', '        IF plK == 42 THEN st_Refit(); END;        // 0: refit')
# 3, 6. the first menu, the soft key, help
b.r('''st_get_tail_type()
BEGIN
  LOCAL idx;
  idx := 0;
  CHOOSE(idx, "Probability Type",
    "Lower tail: P(X ≤ a)", "Upper tail: P(X > a)",
    "Between: P(a < X < b)", "Cancel");''', '''// beta ver02: the value is called what the form and the plot call it, x (k
// for a count), and for a count both ends of a and b are counted
st_get_tail_type(ttD)
BEGIN
  LOCAL idx;
  idx := 0;
  IF st_Disc(ttD) == 1 THEN
    CHOOSE(idx, "Probability Type",
      "Lower tail: P(X ≤ k)", "Upper tail: P(X > k)",
      "Between: P(a ≤ X ≤ b)", "Cancel");
  ELSE
    CHOOSE(idx, "Probability Type",
      "Lower tail: P(X ≤ x)", "Upper tail: P(X > x)",
      "Between: P(a < X < b)", "Cancel");
  END;''')
b.r('  rTl := st_get_tail_type();', '  rTl := st_get_tail_type(dId);')
b.r('DRAWMENU({"P≤k", "P>k", "a<X<b", "Zoom−", "Zoom+", "More"});', 'DRAWMENU({"P≤k", "P>k", "a≤X≤b", "Zoom−", "Zoom+", "More"});')
b.r('''    "  nearer line.",
''', '''    "  nearer line.  For a count (k) the key is a≤X≤b: both",
    "  ends are counted.",
''')
# 4. the LogNormal's mu
b.r('st_Rng(lmA, -100, 100, "For the LogNormal, " + CHAR(956) + " must be from -100 to 100 here.")', 'st_Rng(lmA, -15, 100, "For the LogNormal, " + CHAR(956) + " must be from -15 to 100 here.")')
b.r('{"-100 to 100", "Above 0, at most 10"', '{"-15 to 100", "Above 0, at most 10"', 2)
# 5. a probability just below 1
b.r('''// The x grid: ticks about six to the window, arrow steps about sixty.''', '''// ---- beta ver02: a probability that is not 1 never reads 1.000000 ----
// "> 0.999999" at the top, as st_fmtp writes "< 0.000001" at the bottom.
// Whether it is exactly 1 is read from the support (st_Sup) and not from
// the number, which is 1 in 12 digits long before.  st_CdS: F(csX) = csV.
st_CdS(csV, csX)
BEGIN
  LOCAL csS;
  IF ROUND(csV, 6) < 1 THEN RETURN st_fmtp(csV, 6); END;
  csS := st_Sup(stId, stPar);
  IF csX < csS(2) THEN RETURN "> 0.999999"; END;
  RETURN st_fmtp(csV, 6);
END;

// The probability asked for (st_Prob), the same way.
st_PrS(ppV)
BEGIN
  LOCAL ppS, ppO;
  IF ROUND(ppV, 6) < 1 THEN RETURN st_fmtp(ppV, 6); END;
  ppS := st_Sup(stId, stPar);
  ppO := stXv >= ppS(2);                                   // P(X <= x)
  IF stTl == 2 THEN ppO := stXv + stDisc <= ppS(1); END;   // P(X > x)
  IF stTl == 3 THEN ppO := stAv <= ppS(1) AND stBv >= ppS(2); END;
  IF ppO THEN RETURN st_fmtp(ppV, 6); END;
  RETURN "> 0.999999";
END;

// The x grid: ticks about six to the window, arrow steps about sixty.''')
b.r('st_fmtp(pnP, 6)', 'st_PrS(pnP)', 5)
b.r('st_fmtp(nuP, 6)', 'st_PrS(nuP)', 6)
b.r('st_fmtp(nuF, 6)', 'st_CdS(nuF, stXv)', 2)
b.r('st_fmtp(nuFb, 6)', 'st_CdS(nuFb, stBv)', 2)
b.r('"CDF(a-1) = P(X ≤ " + st_Cm(STRING(stAv - 1, 2, 0)) + ")" + st_Eq(st_Cm(st_fmtp(nuFa, 6)))', '"CDF(a-1) = P(X ≤ " + st_Cm(STRING(stAv - 1, 2, 0)) + ")" + st_Eq(st_Cm(st_CdS(nuFa, stAv - 1)))')
b.r('"CDF(a)" + st_Eq(st_Cm(st_fmtp(nuFa, 6)))', '"CDF(a)" + st_Eq(st_Cm(st_CdS(nuFa, stAv)))')
# 7. Home's line
b.r('  stLast := pnS;                       // returned to Home on exit', '''  // returned to Home on exit; beta ver02: with the distribution, and with
  // its parameters when the box of the Program Catalog (5 lines) holds them
  stLast := st_Name(stId) + ", " + st_ParStr(stId, stPar) + ": " + pnS;
  IF DIM(stLast) > 68 THEN stLast := st_Name(stId) + ": " + pnS; END;''')
# 8. American spelling, as the rest of the program
b.r('time to re-offence', 'time to re-offense', 4)
b.write()
