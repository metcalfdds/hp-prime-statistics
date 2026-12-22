"""fix_CentralLimit.py: builds programs/CentralLimit_beta_ver06.txt from beta ver05 (round 105)."""
from r105 import B
b = B('programs/CentralLimit_beta_ver05.txt', 'programs/CentralLimit_beta_ver06.txt')
b.r('// CENTRALLIMIT - beta ver05', '// CENTRALLIMIT - beta ver06')
b.r('''// beta ver05 (15 Dec 2026): Round 88:''', '''// beta ver06 (22 Dec 2026): Round 105: ESC STOPS A RUN, AND NO RUN THAT NOBODY ASKED FOR.  The usual run of 200
//   samples takes about 73 s on a G1 (430,000 statements at 0.17 ms), because the dashboard is drawn 55 times while
//   the pile grows, which is what teaches (beta 2, item 10 of its change note), so that stays.  What changed:
//   - Esc stops a run and keeps the samples drawn so far (cltSample).  The dashboard says "Esc = stop" while samples
//     are drawn, and "45 of 200 samples (stopped)" afterwards.  Until now no key was read during a run.
//   - At n = 1, the n- button, the - key and Left left n at 1 but drew 200 new samples, and so did n+, + and Right at
//     n = 100.  Now a box says that n is the smallest, or the largest, and the samples stay (cltStepN).
//   - "My own data, already in D1" shows the page "Building the population ..." while it reads the list (33 s for
//     10,000 numbers), as the other five shapes do.
//   - With no population, Menu, Square-root law drew a whole curve for "No population, sigma = 1.00"; now it asks for
//     a population, as the two plots do.
//   - One mean is "1 sample mean" (it was "1 sample means").
//   - The dashboard waits for the finger to lift before it reads a touch, as every other page does (cltDrain), so a
//     finger still down when a menu or a box closes does not start a run.
//   No sample, mean, SD or curve is worked out in another way.
// beta ver05 (15 Dec 2026): Round 88:''')
b.r('''//   Program Catalog, move the highlight to CentralLimit_beta_ver05
''', '''//   Program Catalog, move the highlight to CentralLimit_beta_ver06
''')
b.r('''//   Esc                 leave the dashboard, and the program
''', '''//   Esc                 leave the dashboard, and the program; while
//                       samples are drawn: stop, keep those drawn
''')
b.r('''LOCAL cltWant := 200;
''', '''LOCAL cltWant := 200, cltStop := 0;
''')
b.r('''//  many are actually drawn (fewer when n is large, to keep it quick)
''', '''//  many are actually drawn (fewer when n is large, to keep it quick,
//  or when Esc stopped the run: then cltStop is 1)
''')
b.r('''  TEXTOUT_P("Esc = quit", G1, 256, 3, 1, #1E90FFh);
''', '''  TEXTOUT_P(IFTE(dsLive, "Esc = stop", "Esc = quit"), G1, 256, 3, 1, #1E90FFh);
''')
b.r('''        // the 60,000-pick cap in cltSample trimmed the run: say so
        TEXTOUT_P(cltCm(STRING(cltMade, 2, 0)) + " of " + cltCm(STRING(cltWant, 2, 0)) + " samples (quick)", G1''', '''        // the 60,000-pick cap in cltSample trimmed the run, or Esc stopped it: say so
        TEXTOUT_P(cltCm(STRING(cltMade, 2, 0)) + " of " + cltCm(STRING(cltWant, 2, 0)) + IFTE(cltStop, " samples (stopped)", " samples (quick)"), G1''')
b.r('''+ " 'means' of 1 member each", G1''', '''+ IFTE(cltMade == 1, " 'mean' of 1 member", " 'means' of 1 member each"), G1''')
b.r('''+ " sample means", G1, cLft, cT2''', '''+ IFTE(cltMade == 1, " sample mean", " sample means"), G1, cLft, cT2''')
b.r('''cltCm(STRING(cltReps, 2, 0)) + " ...", G1, cLft, 206''', '''cltCm(STRING(cltReps, 2, 0)) + " ...  Esc = stop", G1, cLft, 206''')
b.r('''// histogram of means grow.
cltSample()
''', '''// histogram of means grow.  Esc stops the run (beta ver06): the
// samples drawn so far are kept, and the panel says "(stopped)".
cltSample()
''')
b.r('''  smUpd := MAX(1, IP(cltReps/40));
''', '''  smUpd := MAX(1, IP(cltReps/40));
  cltStop := 0;
  REPEAT UNTIL GETKEY == -1;      // a key from before the run does not stop it
''')
b.r('''      cltDash(1);
    END;
  END;
''', '''      cltDash(1);
    END;
    IF smR < cltReps THEN
      IF GETKEY == 4 THEN         // Esc: keep what was drawn
        cltStop := 1; cltReps := smR;
        cltD2 := SUB(cltD2, 1, smR);
        BREAK;
      END;
    END;
  END;
''')
b.r('''    cpM := cltDataMsg();
''', '''    cltBuildPg();                 // beta ver06: a long list takes a while
    cpM := cltDataMsg();
''')
b.r('''  DIMGROB_P(G1, 320, 240, #FFFFFFh);
  TEXTOUT_P("Building the population ...", G1, 40, 110, 2, #003CC8h);
  BLIT_P(G0, 0, 0, G1);
  cltMakePop();
''', '''  cltBuildPg();
  cltMakePop();
''')
b.r('''// Pick a population shape and build it.  Returns 1 if a new
''', '''// The page shown while a population is built or read.
cltBuildPg()
BEGIN
  DIMGROB_P(G1, 320, 240, #FFFFFFh);
  TEXTOUT_P("Building the population ...", G1, 40, 110, 2, #003CC8h);
  BLIT_P(G0, 0, 0, G1);
END;

// Pick a population shape and build it.  Returns 1 if a new
''')
b.r('''cltCm(STRING(cltMade, 2, 0)) + " means, n = "''', '''cltCm(STRING(cltMade, 2, 0)) + IFTE(cltMade == 1, " mean", " means") + ", n = "''')
b.r('''  lwL := 34; lwR := 200; lwT := 30; lwB := 176;   // the plot box
''', '''  // beta ver06: no population, no law to draw (as cltBig)
  IF cltRecover() == 0 THEN
    MSGBOX("Choose a population first: press Enter, and then choose New population.");
    RETURN 0;
  END;
  lwL := 34; lwR := 200; lwT := 30; lwB := 176;   // the plot box
''')
b.r('''// beta 2: what each of the six buttons does (slot 1 = leftmost).
''', '''// beta ver06: a new sqrt n from a button or an arrow key, and samples
// of that size; at the smallest or the largest n a box says so, and
// the samples on show stay.
cltStepN(snK)
BEGIN
  IF cltRecover() == 0 THEN RETURN 0; END;
  IF snK == cltK THEN
    MSGBOX("n = " + STRING(cltK*cltK, 2, 0) + " is the " + IFTE(cltK == 1, "smallest", "largest") + " sample size, so nothing was changed.");
    RETURN 0;
  END;
  cltK := snK;
  RETURN cltSample();
END;

// beta 2: what each of the six buttons does (slot 1 = leftmost).
''')
b.r('IF bnS == 3 THEN cltK := cltKDn(cltK); cltSample(); END;   // n-', 'IF bnS == 3 THEN cltStepN(cltKDn(cltK)); END;              // n-')
b.r('IF bnS == 4 THEN cltK := cltKUp(cltK); cltSample(); END;   // n+', 'IF bnS == 4 THEN cltStepN(cltKUp(cltK)); END;              // n+')
b.r('IF dlK == 50 THEN cltK := cltKUp(cltK); cltSample(); END;         // +', 'IF dlK == 50 THEN cltStepN(cltKUp(cltK)); END;                    // +')
b.r('IF dlK == 45 THEN cltK := cltKDn(cltK); cltSample(); END;         // -', 'IF dlK == 45 THEN cltStepN(cltKDn(cltK)); END;                    // -')
b.r('IF dlK == 8 THEN cltK := MIN(10, cltK + 1); cltSample(); END;     // R', 'IF dlK == 8 THEN cltStepN(MIN(10, cltK + 1)); END;                // R')
b.r('IF dlK == 7 THEN cltK := MAX(1, cltK - 1); cltSample(); END;      // L', 'IF dlK == 7 THEN cltStepN(MAX(1, cltK - 1)); END;                 // L')
b.r('''    REPEAT dlK := GETKEY; UNTIL dlK == -1;      // drain any leftover key
''', '''    REPEAT dlK := GETKEY; UNTIL dlK == -1;      // drain any leftover key
    cltDrain();                                  // beta ver06: and a finger still down from a menu or a box
''')
b.r('''  TEXTOUT_P("Esc (or Menu, Leave) leaves CentralLimit.", G1''', '''  TEXTOUT_P("Esc stops a run of samples; when none runs, it leaves.", G1''')
b.write()
