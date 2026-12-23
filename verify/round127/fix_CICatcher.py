"""fix_CICatcher.py: builds CICatcher beta ver04 from beta ver03 (round 127)"""
from pk import *
S = Prg('CICatcher', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: for a proportion the line under the
//   chart says what each of the three intervals does with the level (Wald often catches fewer, Exact never fewer, Wilson
//   about so many on average); with a large n the tiles for yes and no can be told apart; a line that just misses has as
//   many decimals as it takes to see it; and help page 4 no longer tears "87.6 %" apart.
''')
r('''    TEXTOUT_P("Promise: in the long run about " + pnTxt + " lines " + pnD + " (blue).", G1, 2, cqPY, 1, #000000h, 316);
''', '''    // beta ver04: a proportion's three intervals keep the promise each in its own way
    pnS := "Promise: in the long run about " + pnTxt + " lines " + pnD + " (blue).";
    IF cqTol == 0 AND cqType == 3 THEN pnS := "Promise: about " + pnTxt + " lines " + pnD + "; Wald often catches fewer."; END;
    IF cqTol == 0 AND cqType == 4 THEN pnS := "Promise: about " + pnTxt + " lines " + pnD + ", on average over p."; END;
    IF cqTol == 0 AND cqType == 5 THEN pnS := "Promise: " + pnTxt + " lines " + pnD + ", or more (Exact)."; END;
    TEXTOUT_P(pnS, G1, 2, cqPY, 1, #000000h, 316);
''')
r('''          RECT_P(G1, pnX, cqPY + 2, pnX + pnTW - 1, cqPY + 7, cqGRAY, #FFFFFFh);
''', '''          // beta ver04: a tile of 1 or 2 pixels has no room for an edge, so it is light all over
          IF pnTW < 3 THEN RECT_P(G1, pnX, cqPY + 2, pnX + pnTW - 1, cqPY + 7, #D0D0D0h, #D0D0D0h); ELSE RECT_P(G1, pnX, cqPY + 2, pnX + pnTW - 1, cqPY + 7, cqGRAY, #FFFFFFh); END;
''')
r('''  pnTxt := pnTxt + ": " + cqCm(cqF(pnLim(1), cqVDec)) + " to " + cqCm(cqF(pnLim(2), cqVDec));
''', '''  // beta ver04: a miss that the rounded ends would hide shows its ends with the decimals of the miss
  pnDD := cqVDec;
  IF pnGrw == 0 AND cqTol == 0 AND cqVDec <= 3 AND cqCat(pnS) > cqL THEN
    pnD := MAX(pnLim(1) - cqTruth(), cqTruth() - pnLim(2));
    WHILE ROUND(pnLim(1), pnDD) <= ROUND(cqTruth(), pnDD) AND ROUND(pnLim(2), pnDD) >= ROUND(cqTruth(), pnDD) AND pnDD < cqVDec + 2 DO pnDD := pnDD + 1; END;
  END;
  pnTxt := pnTxt + ": " + cqCm(cqF(pnLim(1), pnDD)) + " to " + cqCm(cqF(pnLim(2), pnDD));
''')
r('''    "At p = 0.10, n = 20 it catches 98.9 % (Wilson 95.7 %, Wald 87.6",
    "%); at 80 % or 90 % it still catches 95.7 %. The cost: longer lines",
    "(wider intervals).",
''', '''    "At p = 0.10, n = 20 it catches 98.9 % (Wilson 95.7 %, and",
    "Wald 87.6 %); at 80 % or 90 % it still catches 95.7 %.",
    "The cost: longer lines (wider intervals).",
''')
S.save()
