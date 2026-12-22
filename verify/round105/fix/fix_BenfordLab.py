"""fix_BenfordLab.py: builds programs/BenfordLab_beta_ver03.txt from beta ver02 (round 105)."""
from r105 import B
b = B('programs/BenfordLab_beta_ver02.txt', 'programs/BenfordLab_beta_ver03.txt')
b.r('// BENFORDLAB - beta ver02', '// BENFORDLAB - beta ver03')
b.r('''// beta ver01 (30 Nov 2026): first version.''', '''// beta ver03 (22 Dec 2026): Round 105: NIGRINI'S WORDS ONLY FOR LARGE SETS.
//   A small set has a large MAD even when it follows the law: of sets of
//   201 values that follow it exactly, 61% were called "nonconformity"
//   (99.9% of sets of 23), and for the first two digits all of them were
//   (R, 4,000 sets of each size).  Below 1,000 values (3,000 for the first
//   two digits) the page now says "too few values for Nigrini's words",
//   and help 4/8 says why.  A z above 1.96 is seen "5% of the time or
//   less" (it was "5% of the time"; for 23 values it is 1% to 4%).
//   The caution "expected counts are below 5" shows at once when a set is
//   chosen (the name of the set, which the title gives, took its place
//   for one frame).  A tap at the right end of the factor's track gives
//   the factor 10 (it stopped at 9.92 to 9.98).  A box says that the
//   program is working while it reads or counts many digits.  Mark
//   Nigrini is an accounting professor (it said "auditor").  No count,
//   chi-square, p-value, MAD or z changed.
//
// beta ver01 (30 Nov 2026): first version.''')
b.r('''// Firmware: written for the 2026-09-09 firmware (2.4.2).  This
//   version has run in the PC harness (ppl_run_v3e) and on the
//   HP Prime Virtual Calculator; not yet on a G1 or a G2.
''', '''// Firmware: written for the 2026-09-09 firmware (2.4.2).  Beta
//   ver01 and ver02 ran in the PC harness (ppl_run_v3e) and on the
//   HP Prime Virtual Calculator; beta ver03 has run in a runner on a
//   PC only (verify/round105/); none yet on a G1 or a G2.
''')
# 0: Nigrini's words
b.r('''// limit the sources give two ways.
bjWords()
BEGIN
''', '''// limit the sources give two ways, and none for a set too small for them:
// below 1,000 values (3,000 for the first two digits) a set that follows
// the law exactly can have a MAD above the last limit (help 4/8).
bjWords()
BEGIN
  IF bjKind == 1 AND bjN < 1000 THEN RETURN ""; END;
  IF bjKind == 3 AND bjN < 3000 THEN RETURN ""; END;
''')
b.r('''  ELSE
    drS := drS + "; no words for the second digit (see Help)";
  END;''', '''  ELSE
    IF bjKind == 2 THEN
      drS := drS + "; no words for the second digit (see Help)";
    ELSE
      drS := drS + ": too few values for Nigrini's words (see Help)";
    END;
  END;''')
b.r('''  bjLn("auditor Mark Nigrini uses the mean absolute deviation (MAD):", 43, bjBLK);
  bjLn("the average, over the digits, of the distance between the", 56, bjBLK);
  bjLn("data's proportion and the law's proportion, which does not", 69, bjBLK);
  bjLn("grow with the number of values.", 82, bjBLK);
  bjLn("Nigrini's words for the first digit (2012): below 0.006 close", 100, bjMAG);
  bjLn("conformity, 0.006 to 0.012 acceptable conformity, 0.012 to", 113, bjMAG);
  bjLn("0.015 marginally acceptable conformity, and above 0.015", 126, bjMAG);
  bjLn("nonconformity.  For the first two digits the limits are", 139, bjMAG);
  bjLn("0.0012, 0.0018, and 0.0022.", 152, bjMAG);
  bjLn("For the second digit, the sources that we could read give the", 170, bjGRAY);
  bjLn("last limit as 0.011 or as 0.012, so BenfordLab shows the", 183, bjGRAY);
  bjLn("second digit's MAD without words.", 196, bjGRAY);
''', '''  bjLn("accounting professor Mark Nigrini uses the mean absolute", 43, bjBLK);
  bjLn("deviation (MAD): the average, over the digits, of the distance", 56, bjBLK);
  bjLn("between the data's proportion and the law's proportion.", 69, bjBLK);
  bjLn("Nigrini's words for the first digit (2012): below 0.006 close", 86, bjMAG);
  bjLn("conformity, 0.006 to 0.012 acceptable conformity, 0.012 to", 99, bjMAG);
  bjLn("0.015 marginally acceptable conformity, and above 0.015", 112, bjMAG);
  bjLn("nonconformity.  For the first two digits the limits are", 125, bjMAG);
  bjLn("0.0012, 0.0018, and 0.0022.", 138, bjMAG);
  bjLn("A small set has a large MAD even when it follows the law, so", 155, bjRED);
  bjLn("no words are shown below 1,000 values (3,000 for two digits).", 168, bjRED);
  bjLn("The second digit's MAD has no words: the sources that we could", 185, bjGRAY);
  bjLn("read give its last limit as 0.011 or as 0.012.", 198, bjGRAY);
''')
# 1, 2: a box while it works
b.r('''  LOCAL grI, grL;
''', '''  LOCAL grI, grL;
  bjBusy("Working out 201 values ...");
''')
b.r('''  mdL := MAKELIST(RANDINT(1000, 9999)''', '''  bjBusy("Making " + bjPl(mdN, "amount") + " ...");
  mdL := MAKELIST(RANDINT(1000, 9999)''')
b.r('''        IF bjKind <> mnAct THEN bjKind := mnAct; bjSel := 1; bjCount(); END;
''', '''        IF bjKind <> mnAct THEN
          IF bjN > 500 THEN bjBusy("Counting the digits of " + bjPl(bjN, "value") + " ..."); END;
          bjKind := mnAct; bjSel := 1; bjCount();
        END;
''')
# 3: how often z passes 1.96
b.r('"Orange: z above 1.96, seen 5% of the time when the law holds."', '"Orange: z above 1.96, 5% of the time or less when the law holds."')
b.r('''  bjLn("digit only 5% of the time.  Every (the soft key) lists every", 139, bjBLUE);
  bjLn("digit, with each z above 1.96 in orange.  When many digits", 152, bjBLUE);
''', '''  bjLn("digit at most about 5% of the time.  Every (the soft key) lists", 139, bjBLUE);
  bjLn("every digit, with each z above 1.96 in orange.  When many digits", 152, bjBLUE);
''')
# 4: the caution is not hidden by the set's name
b.r('''      IF bjOut > 0 THEN bjNote := bjPl(bjOut, "value") + " of 0 or below left out of D1."; END;
    END;
  END;
''', '''      IF bjOut > 0 THEN
        bjNote := bjPl(bjOut, "value") + " of 0 or below left out of D1.";
        IF bjLow > 0 THEN bjNote := bjNote + "  p is only a rough guide."; END;
      END;
    END;
  END;
  // a note that only names the set gives way to the caution about p
  IF muI <= 4 AND bjLow > 0 AND bjOut == 0 AND bjSeed <> -1 THEN bjNote := ""; END;
''')
# 5: the factor 10
b.r('''  IF shS == 0 THEN
''', '''  IF shS == 0 OR shS == 1 THEN
''')
b.r('''read are counted instead, so that the factor 1 shows exactly the
// main page's bars.''', '''read are counted instead, so that the factors 1 and 10 show exactly
// the main page's bars.''')
b.r('''        unS := MAX(0, MIN(0.999, (unM1(1) - 40) / 272));
''', '''        unS := MAX(0, MIN(1, (unM1(1) - 40) / 272));
        IF unM1(1) >= 309 THEN unS := 1; END;       // the end of the track: the factor 10
''')
b.r('TEXTOUT_P("beta ver02", G1, 244', 'TEXTOUT_P("beta ver03", G1, 244')
b.write()
