#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_lrlab_ver02.py -- round 34 (30 Nov 2026): LRLab beta ver02 from beta ver01, by exact replacements (each old text
must stand exactly once, or the build stops).  What changes:
  - an LR is written in full only below 10,000, and with four significant digits and a power of ten from there
    (beta ver01: in full up to 9,999,999,999); odds in full only below 10,000, and with three significant digits and a
    power of ten from there (beta ver01: from 1E10); "1 in N" in full only below 1,000,000 (beta ver01: up to
    9,999,999,999).  A model of the calculator's 12 digits (verify/round33/digits12_lrlab.py) found LRs of 8 to 10
    digits with another last digit than the exact LR's, and verify/round34/digits12_lrlab_limits.py found where the
    first fault comes for an LR within 40 SDs of both curves;
  - a number is written from the number itself where LRLab has it (lrK, lrEV and lrSig take the number, not its
    logarithm), so that a tie is rounded up as ROUND rounds it;
  - a number given by its logarithm (lrEL) is written in full only below 10 to the power of its significant digits, so
    that it never has more whole digits than significant digits (the page of every number wrote an LR with six
    significant digits in full up to 1E12), and with at most five significant digits beyond 1E10 (or below 1E-10) and
    four beyond 1E100, because the model found six digits of such numbers ending in another digit than the exact
    number's; and lrOv writes the odds from 999.5 as a whole number, as lrEL rounds them;
  - far out in both tails the LR keeps its digits: each z is worked out to about 24 digits as a 12-digit part and what
    is left over (lrZ2, with lrR6 and Dekker's exact product), so that z_d - z_p and z_d + z_p, small differences of two
    large z's there, keep their digits (the model found the LR's fourth digit wrong from about 1,000 SDs out);
  - the crossing points (lrCross) take ln(SD_d / SD_p) as ln(1 + u) from its series for a small u (lrLnR), so that two
    SDs that differ only in their last digits keep the points' digits, and an x on the page of every number (lrXd) has
    at most 8 significant digits, with a power of ten from 1E8 (beta ver01: 1E9);
  - the LR where it is largest or smallest (lrTop) never prints as 1 when it is not 1: three significant digits, or as many
    as show how it differs from 1, up to six, and "just above 1" or "just below 1" when six still show 1 (beta ver01 wrote
    "and it is smallest, 1.000" under "The LR is below 1"; the tour of beta ver02 showed it for two SDs that differ only in
    their last digits);
  - the header's title and its "beta ver02" block; the comments that described the old limits; and the serial comma in
    the comments' lists of three (the credit and the disclaimer keep their own words).
It reads candidates/LRLab_beta_ver01.txt (or that file from git, once it is gone) and writes candidates/LRLab_beta_ver02.txt.

    python3 verify/round34/make_lrlab_ver02.py
"""
import io, os, sys, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD = os.path.join(ROOT, 'candidates', 'LRLab_beta_ver01.txt')
NEW = os.path.join(ROOT, 'candidates', 'LRLab_beta_ver02.txt')
if os.path.exists(OLD):
    s = io.open(OLD, encoding='utf-8', newline='').read()
else:
    s = subprocess.run(['git', '-C', ROOT, 'show', '303875e:candidates/LRLab_beta_ver01.txt'], capture_output=True, check=True).stdout.decode('utf-8')
n_rep = [0]


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b); n_rep[0] += 1


rep('// LRLAB - beta ver01\n', '// LRLAB - beta ver02\n', 'title')
rep('''//   - The odds after the evidence, and both chances after it, are
//     worked out from logarithms too, so that odds of a billion to 1
//     still show the small chance that is left.
''', '''//   - The odds after the evidence, and both chances after it, are
//     worked out from logarithms too, so that odds of a billion to 1
//     still show the small chance that is left.
//   - How many digits a number is written with.  A number worked out
//     from logarithms does not keep all of the calculator's 12 digits,
//     so an LR is written in full only below 10,000 ("1,052",
//     "1.947"), and with four significant digits (its first four
//     digits that are not 0) times a power of ten from there
//     ("2.683E7"); odds in full only below 10,000, and with three
//     significant digits from there ("1 to 3.74E5").  "1 in N", which
//     comes from the counts by a few divisions, is written in full
//     below 1,000,000, as ProfileLab writes its numbers.  No number
//     given by its logarithm is written with more whole digits than
//     its significant digits, and it has at most five beyond 1E10 (or
//     below 1E-10) and four beyond 1E100 (lrEL); an x on the page of
//     every number has at most 8 significant digits (lrXd).  Each
//     number is written from the number itself where LRLab has it, so
//     that a tie is rounded up.
//   - Far out in both tails.  When x is far from both means, z_d - z_p
//     (or z_d + z_p) is a small difference of two large numbers, and
//     worked out from z's of 12 digits it would lose most of its
//     digits, so each z is worked out to about 24 digits (lrZ2), as a
//     12-digit part and what is left over.
''', 'how the numbers are made')
rep('''// beta ver01 (29 Nov 2026): first version.  Roger, 29 Nov 2026, of
//   the plan for a second volume of Statisticles, on forensic
//   statistics, which starts with this program: "this is beyond
//   awesome--let's get started!!!!!"
''', '''// beta ver01 (29 Nov 2026): first version.  Roger, 29 Nov 2026, of
//   the plan for a second volume of Statisticles, on forensic
//   statistics, which starts with this program: "this is beyond
//   awesome--let's get started!!!!!"
// beta ver02 (30 Nov 2026): fewer digits written in full, and the LR
//   worked out to all its digits far out in both tails.  Beta ver01
//   wrote an LR, odds and "1 in N" in full up to 9,999,999,999, and in
//   a model of the calculator's 12 digits an LR of 8 to 10 digits came
//   out with another last digit than the exact LR's
//   (verify/round33/digits12_lrlab.py), because an LR worked out from
//   logarithms does not keep all of the 12 digits.  ProfileLab's tour
//   on the Virtual Calculator had shown the same fault first (round
//   33).  Now an LR and odds are written in full only below 10,000,
//   and "1 in N" only below 1,000,000, each from the number itself
//   where LRLab has it (lrK, lrEV, lrSig); a number given by its
//   logarithm never has more whole digits than significant digits,
//   and fewer significant digits beyond 1E10 and 1E100 (lrEL: the page
//   of every number wrote an LR in full up to 1E12, with six); and an
//   x on that page has at most 8 significant digits (lrXd), and the
//   LR where it is largest or smallest never prints as 1 when it is
//   not 1 (lrTop).  The same model found that far out in both tails
//   the LR's fourth digit could be wrong, so each z is now worked out
//   to about 24 digits (lrZ2), and the crossing points of two SDs that
//   differ only in their last digits take ln(SD_d / SD_p) from the
//   series of ln(1 + u) (lrLnR); the model is
//   verify/round34/digits12_lrlab_limits.py.
''', 'what changed')
# ---- the numbers as text: from the number itself
rep('''// A positive number (or 0) with sgD significant digits, written out in
// full from 0.0001 to just below 1E12, and with a power of ten outside.
lrSig(sgV, sgD)
BEGIN
  IF sgV == 0 THEN RETURN "0"; END;
  RETURN lrEL(LOG(sgV), sgD);
END;
''', '''// The power of ten of a positive number: the whole number k with
// 10^k <= kV < 10^(k + 1).  LOG can land a hair on the wrong side of
// a whole number, so the k it gives is checked against kV itself.
lrK(kV)
BEGIN
  LOCAL kK;
  kK := FLOOR(LOG(kV));
  IF 10 ^ kK > kV THEN kK := kK - 1; END;
  IF 10 ^ (kK + 1) <= kV THEN kK := kK + 1; END;
  RETURN kK;
END;

// A positive number as a number times a power of ten, with evN
// significant digits and a plain capital E: "2.683E7", "2.07E-7"
// (with the Prime's minus sign).  The digits are rounded from the
// number itself, because dividing it by a power of ten changes none
// of its digits, and a half is rounded up, as ROUND does.
lrEV(evV, evN)
BEGIN
  LOCAL evK, evM;
  evK := lrK(evV);
  evM := ROUND(evV / 10 ^ evK, evN - 1);
  IF evM >= 10 THEN evM := evM / 10; evK := evK + 1; END;
  RETURN STRING(evM, 2, evN - 1) + "E" + STRING(evK, 2, 0);
END;

// A positive number (or 0) with sgD significant digits, from the
// number itself: written out in full from 0.0001 to just below 1E12,
// and with a power of ten outside.
lrSig(sgV, sgD)
BEGIN
  IF sgV == 0 THEN RETURN "0"; END;
  IF sgV < 0.0001 OR sgV >= 1000000000000 THEN RETURN lrEV(sgV, sgD); END;
  RETURN lrF(sgV, MAX(0, sgD - 1 - lrK(sgV)));
END;
''', 'lrSig')
rep('''// A number of 1 or more, given by its logarithm, for a line of odds:
// three significant digits ("1.05", "51.3"), a whole number with
// commas from 1,000 ("1,052"), and a power of ten from 1E10, where
// the whole number would no longer fit a column of the table of
// starting odds ("1 to 1.22E11").  From 1E1000 it is "> 1E999", as
// for the LR itself: a power of ten with nine digits would not fit
// the column either, and its first digits would mean nothing,
// because the calculator keeps only 12 digits of the logarithm.
lrOv(ovL)
BEGIN
  LOCAL ovV;
  IF ovL >= 1000 THEN RETURN "> 1E999"; END;
  IF ovL >= 10 THEN RETURN lrEF(ovL, 3); END;
  ovV := 10 ^ ovL;
  IF ovV >= 1000 THEN RETURN lrF(ovV, 0); END;
  RETURN lrEL(ovL, 3);
END;
''', '''// A number of 1 or more, given by its logarithm, for a line of odds:
// three significant digits ("1.05", "51.3"), a whole number with
// commas from 1,000 to 9,999 ("1,052"), and three significant digits
// times a power of ten from 10,000 ("1 to 3.74E5"), because odds
// worked out from logarithms do not keep all of the calculator's 12
// digits (beta ver01 wrote whole numbers up to 1E10).  From 1E1000
// it is "> 1E999", as for the LR itself: a power of ten with nine
// digits would not fit the column of the table of starting odds, and
// its first digits would mean nothing, because the calculator keeps
// only 12 digits of the logarithm.
lrOv(ovL)
BEGIN
  LOCAL ovV;
  IF ovL >= 1000 THEN RETURN "> 1E999"; END;
  IF ovL >= 5 THEN RETURN lrEF(ovL, 3); END;
  ovV := 10 ^ ovL;
  IF ovV >= 9999.5 THEN RETURN lrEF(ovL, 3); END;
  // odds that round to 1,000 are a whole number too, not "1.00E3"
  IF ovV >= 999.5 THEN RETURN lrF(ovV, 0); END;
  RETURN lrEL(ovL, 3);
END;
''', 'lrOv')
rep('''// The LR as text, with four significant digits: written out in full
// from 0.0001 up to 9,999,999,999, and from 1E10 with a power of ten,
// so that "LR = " and the number fit the 110 pixels of the big type
// beside the chart (an LR of 9,999,999,999 takes 105 of them).
lrLRs()
BEGIN
  IF lrZero == 1 THEN RETURN "0"; END;
  IF lrLR == 1 THEN RETURN "1"; END;
  IF lrLR >= 9999999999.5 THEN RETURN lrEF(lrL10, 4); END;
  IF lrLR > 0 THEN RETURN lrSig(lrLR, 4); END;
  RETURN lrEL(lrL10, 4);
END;
''', '''// The LR as text, with four significant digits: written out in full
// from 0.0001 to below 10,000 ("1,052", "1.947"), and with a power of
// ten outside that ("2.683E7"), because an LR worked out from
// logarithms does not keep all of the calculator's 12 digits (beta
// ver01 wrote it in full up to 9,999,999,999).  An LR that the calculator
// cannot hold (lrLR = -1) is written from its logarithm.
lrLRs()
BEGIN
  IF lrZero == 1 THEN RETURN "0"; END;
  IF lrLR == 1 THEN RETURN "1"; END;
  IF lrLR >= 9999.5 THEN RETURN lrEV(lrLR, 4); END;
  IF lrLR > 0 THEN RETURN lrSig(lrLR, 4); END;
  RETURN lrEL(lrL10, 4);
END;
''', 'lrLRs')
rep('''// N in "1 in N": a whole number with commas up to 9,999,999,999, and
// from 1E10 a power of ten with three significant digits ("2.45E11"),
// so that "and 1 in N shows both parts." fits its 196 pixels under the
// squares (with N = 9,999,999,999 it takes 195 of them).
lrOneIn(oiV)
BEGIN
  IF oiV >= 9999999999.5 THEN RETURN lrEF(LOG(oiV), 3); END;
  RETURN lrF(oiV, 0);
END;
''', '''// N in "1 in N", from the number itself: a whole number with commas
// below 1,000,000, and from 1,000,000 a power of ten with three
// significant digits ("2.45E11"), as ProfileLab writes its numbers
// (beta ver01 wrote whole numbers up to 9,999,999,999).
lrOneIn(oiV)
BEGIN
  IF oiV >= 999999.5 THEN RETURN lrEV(oiV, 3); END;
  RETURN lrF(oiV, 0);
END;
''', 'lrOneIn')
# ---- the version inside the file: the welcome page and the header's verify script (Lessons Learned rule 13)
rep('''  TEXTOUT_P("beta ver01", G1, 244, 14, 1, lrGRAY, 64);
''', '''  TEXTOUT_P("beta ver02", G1, 244, 14, 1, lrGRAY, 64);
''', 'the welcome page\'s version')
rep('''//   verify_LRLab_beta_ver01.py checks every number against SciPy
//   and against exact fractions.
''', '''//   verify_LRLab_beta_ver02.py checks every number against SciPy
//   and against exact fractions, and in a model of the calculator's
//   12 digits (verify/round34/lr12_model.py).
''', 'the header\'s verify script')
# ---- lrEL: never more whole digits than significant digits
rep('''// A positive number given by its logarithm (base 10), with elN
// significant digits.  From 0.0001 to just below 1E12 it is written
// out in full ("0.05687", "1,052"); outside that, as a number times a
// power of ten, with a plain capital E ("3.16E15", "2.07E-7").  The
// Prime's own small E is not used, because its width has not been
// measured on the screen.  Beyond 1E999 either way the number is too
// long to matter, and the text says so.
lrEL(elL, elN)
BEGIN
  LOCAL elK, elD, elV;
  IF elL >= 1000 THEN RETURN "> 1E999"; END;
  IF elL < -999 THEN RETURN "< 1E" + lrMn + "999"; END;
  IF elL >= -4 AND elL < 12 THEN
    elV := 10 ^ elL;
    elK := FLOOR(elL);
    // LOG can land a hair on the wrong side of a whole number
    IF 10 ^ elK > elV THEN elK := elK - 1; END;
    IF 10 ^ (elK + 1) <= elV THEN elK := elK + 1; END;
    elD := MAX(0, elN - 1 - elK);
    RETURN lrF(elV, elD);
  END;
  RETURN lrEF(elL, elN);
END;
''', '''// A positive number given by its logarithm (base 10), with elN
// significant digits, or fewer when the logarithm is large: at most 5
// from a logarithm of 10 either way (a number beyond 1E10 or below
// 1E-10), and at most 4 from 100, because the error that 12 digits
// leave in a logarithm grows with the logarithm, and so does the
// number's own (in a model of the calculator's 12 digits, six digits
// of numbers beyond 1E10 sometimes ended in another digit than the
// exact number's: verify/round34/digits12_lrlab_limits.py).  From
// 0.0001 to just below 10 to the power of its digits (10,000 for four
// digits, 1,000,000 for six) it is written out in full ("0.05687",
// "1,052"), so that a whole number never has more digits than that;
// outside that, as a number times a power of ten, with a plain capital
// E ("3.16E15", "2.07E-7").  Beta ver01 wrote it in full up to 1E12.
// The Prime's own small E is not used, because its width has not been
// measured on the screen.  Beyond 1E999 either way the number is too
// long to matter, and the text says so.
lrEL(elL, elN)
BEGIN
  LOCAL elK, elD, elV, elM;
  IF elL >= 1000 THEN RETURN "> 1E999"; END;
  IF elL < -999 THEN RETURN "< 1E" + lrMn + "999"; END;
  elM := elN;
  IF ABS(elL) >= 10 THEN elM := MIN(elM, 5); END;
  IF ABS(elL) >= 100 THEN elM := MIN(elM, 4); END;
  IF elL >= -4 AND elL < elM THEN
    elV := 10 ^ elL;
    elK := FLOOR(elL);
    // LOG can land a hair on the wrong side of a whole number
    IF 10 ^ elK > elV THEN elK := elK - 1; END;
    IF 10 ^ (elK + 1) <= elV THEN elK := elK + 1; END;
    elD := MAX(0, elM - 1 - elK);
    // a number that rounds up to 10^elM takes a power of ten too
    IF ROUND(elV, elD) < 10 ^ elM THEN RETURN lrF(elV, elD); END;
  END;
  RETURN lrEF(elL, elM);
END;
''', 'lrEL')
# ---- lrXd: at most 8 significant digits, and a power of ten from 1E8
rep('''// A value of x for a sentence: with the decimals that the chart's
// step allows, and with a power of ten when it is far beyond the
// chart (a crossing point can be).
lrXd(xdV)
BEGIN
  LOCAL xdD;
  xdD := MIN(8, MAX(0, 1 - FLOOR(LOG(lrStp))));
  IF ABS(xdV) < 1000000000 THEN RETURN lrF(xdV, xdD); END;
''', '''// A value of x for a sentence: with the decimals that the chart's
// step allows, but with at most 8 significant digits, because a
// crossing point is worked out over several steps of the calculator's
// 12 digits and keeps fewer than 12 of them, and from 100,000,000 (a
// crossing point can be that far beyond the chart) with four
// significant digits and a power of ten.
lrXd(xdV)
BEGIN
  LOCAL xdD;
  xdD := MIN(8, MAX(0, 1 - FLOOR(LOG(lrStp))));
  IF xdV <> 0 THEN xdD := MIN(xdD, MAX(0, 7 - lrK(ABS(xdV)))); END;
  IF ROUND(ABS(xdV), xdD) < 100000000 THEN RETURN lrF(xdV, xdD); END;
''', 'lrXd')
# ---- lrCalc: each z to about 24 digits
rep('''// ---- lrCalc: the LR of the evidence on the screen ----
lrCalc()
BEGIN
  LOCAL caD;
  lrZero := 0;
  IF lrMode == 1 THEN
    // a measurement: the two heights at x, each as a logarithm
    lrZp := (lrX - lrMuP) / lrSdP;
    lrZd := (lrX - lrMuD) / lrSdD;
    lrLNum := -LOG(lrSdP) - 0.399089934179 - 0.217147240952 * lrZp ^ 2;
    lrLDen := -LOG(lrSdD) - 0.399089934179 - 0.217147240952 * lrZd ^ 2;
    // the LR's logarithm straight from the two z's, so that two
    // heights far out in their tails still give the right ratio
    lrL10 := LOG(lrSdD / lrSdP) + 0.217147240952 * (lrZd - lrZp) * (lrZd + lrZp);
''', '''// ---- a number to six significant digits (0 stays 0), through a power
// of ten, so that ROUND never takes a negative number of places (on
// the Prime a negative number of places means significant digits) ----
lrR6(r6V)
BEGIN
  LOCAL r6K;
  IF r6V == 0 THEN RETURN 0; END;
  r6K := lrK(ABS(r6V)) - 5;
  RETURN ROUND(r6V / 10 ^ r6K, 0) * 10 ^ r6K;
END;

// ---- z = (x - m) / s to about 24 digits, as {q, c} with z = q + c.
// x and m are split at their sixth decimal, so that the difference of
// the two large parts, a, is exact (at most 11 digits), and the small
// parts are kept aside.  q = a / s has the calculator's 12 digits; what
// is left over, a - q s, is worked out exactly: the product q s is
// rounded to p, and its rounding error e = q s - p is found exactly
// from products of six-digit parts of q and s, each of which fits in
// 12 digits (Dekker's product), so a - q s = (a - p) - e.  Then c is
// what is left over, with the small parts, divided by s.  Far out in
// both tails z_d - z_p (or z_d + z_p) is a small difference of two
// large z's, and the parts c keep the digits that 12-digit z's lose ----
lrZ2(zaX, zaM, zaS)
BEGIN
  LOCAL zaXh, zaMh, zaA, zaLo, zaQ, zaP;
  LOCAL zaQh, zaQl, zaSh, zaSl, zaE, zaR;
  zaXh := ROUND(zaX, 6);
  zaMh := ROUND(zaM, 6);
  zaA := zaXh - zaMh;
  zaLo := (zaX - zaXh) - (zaM - zaMh);
  zaQ := zaA / zaS;
  zaP := zaQ * zaS;
  zaQh := lrR6(zaQ); zaQl := zaQ - zaQh;
  zaSh := lrR6(zaS); zaSl := zaS - zaSh;
  zaE := (((zaQh * zaSh - zaP) + zaQh * zaSl) + zaQl * zaSh) + zaQl * zaSl;
  zaR := (zaA - zaP) - zaE;
  RETURN {zaQ, (zaR + zaLo) / zaS};
END;

// ---- ln(a / b) without the loss of digits when a and b differ only in
// their last digits: then a / b = 1 + u with a small u = (a - b) / b,
// and the 12 digits of a / b keep few of u's digits, so for u below
// 0.0001 it is the first terms of the series of ln(1 + u), which then
// agree with the true value to far more than the calculator's 12 digits
// (as ProfileLab's pfL1p does); otherwise LN of a / b itself, because
// for a far below b, 1 + u would lose the digits instead.  lrCross
// takes ln(SD_d / SD_p) from here ----
lrLnR(lqA, lqB)
BEGIN
  LOCAL lqU;
  lqU := (lqA - lqB) / lqB;
  IF ABS(lqU) < 0.0001 THEN RETURN lqU * (1 - lqU * (0.5 - lqU * (1/3 - lqU / 4))); END;
  RETURN LN(lqA / lqB);
END;

// ---- lrCalc: the LR of the evidence on the screen ----
lrCalc()
BEGIN
  LOCAL caD, caZp, caZd, caDm, caDp;
  lrZero := 0;
  IF lrMode == 1 THEN
    // a measurement: each z to about 24 digits, as {q, c} (lrZ2)
    caZp := lrZ2(lrX, lrMuP, lrSdP);
    caZd := lrZ2(lrX, lrMuD, lrSdD);
    lrZp := caZp(1) + caZp(2);
    lrZd := caZd(1) + caZd(2);
    // the two heights at x, each as a logarithm
    lrLNum := -LOG(lrSdP) - 0.399089934179 - 0.217147240952 * lrZp ^ 2;
    lrLDen := -LOG(lrSdD) - 0.399089934179 - 0.217147240952 * lrZd ^ 2;
    // the LR's logarithm straight from the two z's, so that two
    // heights far out in their tails still give the right ratio; z_d -
    // z_p and z_d + z_p from the parts q and c, so that they keep their
    // digits when they are small differences of two large z's
    caDm := (caZd(1) - caZp(1)) + (caZd(2) - caZp(2));
    caDp := (caZd(1) + caZp(1)) + (caZd(2) + caZp(2));
    lrL10 := LOG(lrSdD / lrSdP) + 0.217147240952 * caDm * caDp;
''', 'lrCalc')
# ---- the LR at its largest or smallest on the page of every number: never 1 when it is not 1
rep('''// ------------------------------------------------------------
// SHOW EVERY NUMBER
// ------------------------------------------------------------
lrShow()
''', '''// ------------------------------------------------------------
// SHOW EVERY NUMBER
// ------------------------------------------------------------

// The LR where it is largest or smallest, for the sentence that says
// it is above 1 (or below 1) there, given by its logarithm tpL: three
// significant digits, or as many as show how it differs from 1, up to
// six, so that it never prints as 1 when it is not 1 (as a chance that
// is not 1 never prints as 1); "just above 1" or "just below 1" when
// six digits still show 1.  Two curves of almost the same SD put their
// largest or smallest LR very near 1 (SDs of 5.41 and 5.42 with one
// mean give 1.0018, which three digits write as 1.00).
lrTop(tpL)
BEGIN
  LOCAL tpN, tpV, tpD;
  IF tpL == 0 OR ABS(tpL) >= 1 THEN RETURN lrEL(tpL, 3); END;
  tpV := 10 ^ tpL;
  FOR tpN FROM 3 TO 6 DO
    // the decimals that lrEL gives tpN digits of a number near 1
    tpD := tpN - 1;
    IF tpL < 0 THEN tpD := tpN; END;
    IF ROUND(tpV, tpD) <> 1 THEN RETURN lrEL(tpL, tpN); END;
  END;
  IF tpL > 0 THEN RETURN "just above 1"; END;
  RETURN "just below 1";
END;

lrShow()
''', 'lrTop')
rep('''      lrLn("and it is " + shT + ", " + lrEL(shC(5), 3) + ", at x = " + lrXd(shC(4)) + lrUn() + ".", 183, lrGRAY);
''', '''      lrLn("and it is " + shT + ", " + lrTop(shC(5)) + ", at x = " + lrXd(shC(4)) + lrUn() + ".", 183, lrGRAY);
''', 'the line of the LR at its largest or smallest')
# ---- lrCross: ln(SD_d / SD_p) as ln(1 + u)
rep('''  crL := LN(lrSdD / lrSdP);
''', '''  crL := lrLnR(lrSdD, lrSdP);
''', 'lrCross crL')
# ---- the serial comma in the comments' lists of three
for a, b in [('// The smallest "nice" number (1, 2 or 5 times a power of ten) that', '// The smallest "nice" number (1, 2, or 5 times a power of ten) that'),
             ('// After every INPUT, CHOOSE or MSGBOX: empty the key buffer and', '// After every INPUT, CHOOSE, or MSGBOX: empty the key buffer and'),
             ('// shows its shape), then 3, 6, 12, 24, 48 or 96.', '// shows its shape), then 3, 6, 12, 24, 48, or 96.'),
             ('// The nearest odds of 1, 2 or 5 times a power of ten to the logarithm', '// The nearest odds of 1, 2, or 5 times a power of ten to the logarithm'),
             ('    //      every one, or on every second, third or fifth one ----', '    //      every one, or on every second, third, or fifth one ----'),
             ('// The footer, the blit and the wait; returns the key (-1 for a tap).', '// The footer, the blit, and the wait; returns the key (-1 for a tap).'),
             ('  // ---- the plot box, the strip and the ladder ----', '  // ---- the plot box, the strip, and the ladder ----'),
             ('// largest or smallest.  With u = x - mean_p, D = mean_p - mean_d and\n// V = SD_d^2 - SD_p^2, the logarithm',
              '// largest or smallest.  With u = x - mean_p, D = mean_p - mean_d, and\n// V = SD_d^2 - SD_p^2, the logarithm')]:
    rep(a, b, 'serial comma')
io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
print('wrote %s (%d replacements, %d lines)' % (os.path.relpath(NEW, ROOT), n_rep[0], s.count('\n') + 1))
