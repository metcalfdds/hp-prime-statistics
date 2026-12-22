"""fix_Keno.py: builds extras/games/Keno_beta_ver02.txt from beta ver01 (round 105)."""
from r105 import B
b = B('extras/games/Keno_beta_ver01.txt', 'extras/games/Keno_beta_ver02.txt')
b.r('// KENO - beta ver01', '// KENO - beta ver02')
b.r('''// Firmware: written for the 2026-09-09 firmware (2.4.2).  This
//   version has run in the PC harness (ppl_run_v3e); see its change
//   note for what has run on the Virtual Calculator and on a G1 or G2.
''', '''// Firmware: written for the 2026-09-09 firmware (2.4.2).  Beta ver01
//   ran in the PC harness (ppl_run_v3e) and on the Virtual Calculator;
//   beta ver02 has run in a runner on a PC only (verify/round105/).
''')
b.r('''//   9, Gosset and the brewery, in Roger's words.
''', '''//   9, Gosset and the brewery, in Roger's words.
// beta ver02 (22 Dec 2026): Round 105: WHAT THE MEDIAN SAYS, AND A ROUGH
//   INTERVAL.  The page of many players said "Median net ...: half the
//   players did worse."  With 2 spots and 10 games most players lose
//   every game, so the median is the worst net there is and no one does
//   worse; the line now says "the middle of the players' nets".  The 95%
//   interval of so skewed a net holds the expected net less often than
//   95% (86% of the time for 5 spots, 74% for 10 and 57% for 8, with 100
//   players of 50 games), so the page calls it a rough 95% CI, and says
//   why it misses.  With no chips left, Draw sent the student to
//   Settings, which allows no bet of 0; now it says to start a new game.
//   "1 spot" is written so, and the heading Adds stands over its numbers.
//   No pay, no probability and no expected net changed.
''')
b.r('''  IF keChips < keBet THEN keNote''', '''  IF keChips < 1 THEN keNote := "No chips left: Menu, then Start a new game."; RETURN 0; END;
  IF keChips < keBet THEN keNote''')
b.r('kePage("The pay table for " + STRING(ppK, 2, 0) + " spots", keBLUE', 'kePage("The pay table for " + kePl(ppK, "spot"), keBLUE')
b.r('''  keLn("Catch       Pays        Probability          Adds", 30, keGRAY);
''', '''  keLn("Catch       Pays        Probability", 30, keGRAY);
  TEXTOUT_P("Adds", G1, 300 - keTW("Adds"), 30, 1, keGRAY, 60);
''')
b.r('"Your catches with " + STRING(rdK, 2, 0) + " spots: "', '"Your catches with " + kePl(rdK, "spot") + ": "')
b.r('"No games with " + STRING(rdK, 2, 0) + " spots yet: ', '"No games with " + kePl(rdK, "spot") + " yet: ')
b.r('" of " + STRING(keMS, 2, 0) + " spots, 1 chip a game."', '" of " + kePl(keMS, "spot") + ", 1 chip a game."')
b.r('"; 95% CI "', '"; rough 95% CI "')
b.r('": half the players did worse."', '": the middle of the players\' nets."')
b.r('''THEN mdS := "; the CI misses it."; END;
''', '''THEN mdS := "; the CI misses it."; END;
  IF mdE > mdM + mdHw THEN mdS := "; the CI misses it: few big prizes."; END;
''')
b.r('TEXTOUT_P("beta ver01", G1', 'TEXTOUT_P("beta ver02", G1')
b.write()
