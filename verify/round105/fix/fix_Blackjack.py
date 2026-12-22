"""fix_Blackjack.py: builds extras/games/Blackjack_beta_ver02.txt from beta ver01 (round 105)."""
from r105 import B
b = B('extras/games/Blackjack_beta_ver01.txt', 'extras/games/Blackjack_beta_ver02.txt')
b.r('// BLACKJACK - beta ver01', '// BLACKJACK - beta ver02')
b.r('''// Firmware: written for the 2026-09-09 firmware (2.4.2).  This
//   version has run in the PC harness (ppl_run_v3e); see its change
//   note for what has run on the Virtual Calculator and on a G1 or G2.
''', '''// Firmware: written for the 2026-09-09 firmware (2.4.2).  Beta ver01
//   ran in the PC harness (ppl_run_v3e) and on the Virtual Calculator;
//   beta ver02 has run in a runner on a PC only (verify/round105/).
''')
b.r('''//   page 9, Gosset and the brewery, in Roger's words.
''', '''//   page 9, Gosset and the brewery, in Roger's words.
// beta ver02 (22 Dec 2026): Round 105: TWO ACES.  Dealt two aces, Hint
//   said "Basic strategy says: stand." against every dealer's card, and
//   a student who hit was counted as not playing by the book: the
//   tables begin at soft 13, so a soft 12 read item 0 of a list, which
//   on the Prime is the last one (soft 21).  To hit is right against all
//   ten cards (blackjack_model.py), and Hint and the count now say so.
//   Settings in the middle of a hand threw the hand and the game away
//   without a word; now it says "Finish this hand first", as Start a new
//   game does.  No table, no probability and no expected net changed.
''')
b.r('''  IF bsT(1) >= 21 THEN RETURN 2; END;
  bsU :=''', '''  IF bsT(1) >= 21 THEN RETURN 2; END;
  IF bsT(2) == 1 AND bsT(1) == 12 THEN RETURN 1; END;   // two aces: hit against every card (the tables begin at soft 13)
  bsU :=''')
b.r('''  IF muI == 4 THEN bqSet(); END;
''', '''  IF muI == 4 THEN
    IF bqSt == 1 THEN bqNote := "Finish this hand first: Hit, Stand or Double."; RETURN 1; END;
    bqSet();
  END;
''')
b.r('TEXTOUT_P("beta ver01", G1', 'TEXTOUT_P("beta ver02", G1')
b.write()
