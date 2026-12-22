"""fix_Roulette.py: builds extras/games/Roulette_beta_ver02.txt from beta ver01 (round 105)."""
from r105 import B
b = B('extras/games/Roulette_beta_ver01.txt', 'extras/games/Roulette_beta_ver02.txt')
b.r('// ROULETTE - beta ver01', '// ROULETTE - beta ver02')
b.r('''// Firmware: written for the 2026-09-09 firmware (2.4.2).  This
//   version has run in the PC harness (ppl_run_v3e); see its change
//   note for what has run on the Virtual Calculator and on a G1 or G2.
''', '''// Firmware: written for the 2026-09-09 firmware (2.4.2).  Beta ver01
//   ran in the PC harness (ppl_run_v3e) and on the Virtual Calculator;
//   beta ver02 has run in a runner on a PC only (verify/round105/).
''')
b.r('''//   08:11, help page 9, Gosset and the brewery, in Roger's words.
''', '''//   08:11, help page 9, Gosset and the brewery, in Roger's words.
// beta ver02 (22 Dec 2026): Round 105: WHEN THE EDGE WINS.  The page of
//   many players said "More spins: fewer players ahead, as the edge adds
//   up."  On one number the probability of ending ahead is 0.240 after 10
//   spins and 0.509 after 100, so the line now says that the edge wins in
//   the long run, over thousands of spins.  After +100 or +1000 with no
//   spin played, the table showed a ball on 0, though no ball had rolled;
//   now it shows none.  Help 5/9 said that 95 runs in 100 give an interval
//   that holds the expected net; it is 90 to 95, fewest with few players
//   and few spins on one number.  The left end of the histogram was
//   labeled with the edge of a bar (-28 when 10 spins can lose at most
//   10); the label is now the worst net there can be, under its place.
//   Help 5/9 says what a gray bar is; "1 chip" is written so; +1000 shows
//   a box while it works; and a key with no job on the page of many
//   players no longer works the page out again.  No pay, no probability
//   and no expected net changed.
''')
b.r('IF tbBall == 1 AND rwSpins + rwTot > 0 THEN', 'IF tbBall == 1 AND SIZE(rwHist) > 0 THEN')
b.r('"Your net: " + rwSg(rwChips - 100, 0) + " chips", G1', '"Your net: " + rwSg(rwChips - 100, 0) + IFTE(ABS(rwChips - 100) == 1, " chip", " chips"), G1')
b.r('"Your net: " + rwSg(rwChips - 100, 0) + " chips.", 43', '"Your net: " + rwSg(rwChips - 100, 0) + IFTE(ABS(rwChips - 100) == 1, " chip.", " chips."), 43')
b.r('''  rwLn("green bars for players ahead, red for players behind.", 56, rwBLK);
  rwLn("The solid black line is break-even, the dashed magenta line", 74, rwMAG);
  rwLn("the expected net, and the blue line the players' average,", 87, rwMAG);
  rwLn("with its 95% confidence interval (CI) below the chart.", 100, rwMAG);
  rwLn("About 95 runs in 100 give a CI that holds the expected net.", 113, rwMAG);
  rwLn("A player's wins K follow a binomial distribution, so the", 131, rwBLK);
  rwLn("exact probability of ending ahead can be worked out, and it", 144, rwBLK);
  rwLn("sits beside the proportion of players who did.  A bet on one", 157, rwBLK);
  rwLn("number spreads the players much more than a bet on red,", 170, rwBLK);
  rwLn("though the expected net is the same.", 183, rwBLK);
''', '''  rwLn("green bars for players ahead, red for players behind, and", 56, rwBLK);
  rwLn("gray for a bar that holds the players who broke even.", 69, rwBLK);
  rwLn("The solid black line is break-even, the dashed magenta line", 87, rwMAG);
  rwLn("the expected net, and the blue line the players' average,", 100, rwMAG);
  rwLn("with its 95% confidence interval (CI) below the chart.  About", 113, rwMAG);
  rwLn("90 to 95 runs in 100 give a CI that holds the expected net.", 126, rwMAG);
  rwLn("A player's wins K follow a binomial distribution, so the", 144, rwBLK);
  rwLn("exact probability of ending ahead can be worked out, and it", 157, rwBLK);
  rwLn("sits beside the proportion of players who did.  A bet on one", 170, rwBLK);
  rwLn("number spreads the players much more than a bet on red,", 183, rwBLK);
  rwLn("though the expected net is the same.", 196, rwBLK);
''')
b.r('''  FOR asI FROM 1 TO asK DO
''', '''  IF asK > 500 THEN rwBusy("Spinning " + rwF(asK, 0) + " times ..."); END;
  FOR asI FROM 1 TO asK DO
''')
b.r('''  // ---- the ends of the scale ----
  mdS := rwSg(mdVlo, 0);
  TEXTOUT_P(mdS, G1, 34, 154, 1, rwGRAY, 60);
''', '''  // ---- the ends of the scale; the left one is never below the worst
  //      net there can be, every spin lost ----
  mdV := MAX(mdVlo, -rwMS);
  mdS := rwSg(mdV, 0);
  mdX := 34 + IP(276 * (mdV - mdVlo) / (mdVhi - mdVlo) + 0.5);
  TEXTOUT_P(mdS, G1, MAX(34, mdX - IP(rwTW(mdS) / 2)), 154, 1, rwGRAY, 60);
''')
b.r('"More spins: fewer players ahead, as the edge adds up."', '"In the long run, over thousands of spins, the edge wins."')
b.r('''  LOCAL mnGo, mnA;
  rwManyRun();
  mnGo := 1;
  WHILE mnGo == 1 DO
    rwManyDraw();
    mnA := rwAct();
''', '''  LOCAL mnGo, mnA;
  rwManyRun();
  mnGo := 1; mnA := 1;
  WHILE mnGo == 1 DO
    IF mnA > 0 THEN rwManyDraw(); END;   // after a key with no job (0) the page still stands
    mnA := rwAct();
''')
b.r('TEXTOUT_P("beta ver01", G1', 'TEXTOUT_P("beta ver02", G1')
b.write()
