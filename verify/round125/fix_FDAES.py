"""fix_FDAES.py: builds FDAES beta ver06 from beta ver05 (round 125)"""
from pk import *
S = Prg('FDAES', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 125: THE WARNING CAME LAST AND WAS CUT.  After Exit the calculator shows what the
//   program returns in a box of five lines, and "THE METHODS DISAGREE" stood in the sixth.  The warning now comes
//   first, and the line is short enough for the box: the age and its 95% interval.  Without the warning a high age
//   could push the end of P(age >= 18) into a sixth line, so "95% interval" there is now "95%".  The Pooled Estimate
//   page and the report have the SD and P(age >= 18), as before.  No number changed.
//   With one tooth the tooth chart gives its one SE once, not twice.
''')
r('''  RETURN "FDAES (teaching aid; not for legal use): age " + fdF1(pmu)''', '''  // beta ver06: the warning first, in the five lines that the
  // calculator's box shows
  IF fdCl == 1 THEN
    RETURN "FDAES (teaching aid; not for legal use): THE METHODS DISAGREE; age " + fdF1(pmu) + " yr, 95% [" + fdF1(c95lo) + ", " + fdUpEnd(c95hi) + "]";
  END;
  RETURN "FDAES (teaching aid; not for legal use): age " + fdF1(pmu)''')
r(''' + fdEq(fdPctN(p18)) + "%" + IFTE(fdCl == 1, "; THE METHODS DISAGREE", "");''', ''' + fdEq(fdPctN(p18)) + "%";''')
r(''' + " yr, SD " + fdF2(psd) +
         " yr, 95% interval ["''', ''' + " yr, SD " + fdF2(psd) +
         " yr, 95% ["''')
r('fdPage("FDAES beta ver05", {', 'fdPage("FDAES beta ver06", {'); r('"ABOUT FDAES beta ver05"', '"ABOUT FDAES beta ver06"')
r('//   beta ver05 (round 124, 22 Dec 2026) has run on a PC runner only.\n', '//   beta ver05 (round 124) was Checked and run there on 22 Dec 2026;\n//   beta ver06 (round 125, 22 Dec 2026) has run on a PC runner only.\n')
r("""      odL := "Liversidge " + fdF2(odLr(2)) + " yr, SE " + fdF2(odLr(3)) + " indep, " +
             fdF2(odLr(4)) + " together";
""", """      odL := "Liversidge " + fdF2(odLr(2)) + " yr, SE " + fdF2(odLr(3));
      IF odLr(1) > 1 THEN odL := odL + " indep, " + fdF2(odLr(4)) + " together"; END;     // beta ver06: one tooth has one SE
""")
S.save()
