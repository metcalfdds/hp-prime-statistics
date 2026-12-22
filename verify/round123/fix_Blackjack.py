"""fix_Blackjack.py: builds Blackjack beta ver04 from beta ver03 (round 123)"""
from pk import *
S = Prg('Blackjack', 3, d='extras/games'); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 123: 100 PLAYERS AT FIRST.  Roger, 22 Dec 2026, of the eleven changes that the testing
//   had brought up: "Make all 11".  Many players started with 200 players of 50 hands, about 16 seconds on a G1; it
//   starts with 100 now, as Keno does, which halves the wait.  The form still takes 20 to 500.
''')
r('{"From 20 to 500; 200 is usual",', '{"From 20 to 500; 100 is usual",')
r('  bqMP := 200; bqMH := 50;', '  bqMP := 100; bqMH := 50;')
r('"Many players: a histogram of how hundreds of players end."', '"Many players: a histogram of how 100 or more players end."')
r('"Many players lets hundreds of players play many hands each,"', '"Many players lets 100 or more players play many hands each,"')
r('"beta ver03", G1', '"beta ver04", G1'); r('//   beta ver03 has run in a runner on a PC only (verify/round107/).', '//   beta ver04 has run in a runner on a PC only (verify/round123/).')
S.save()
META = dict(changed=[('Many players starts with 100.', 'The page started with 200 players of 50 hands, about 16 seconds on a G1. It now starts with 100, as Keno does, which halves the wait. The form still takes 20 to 500 players.')],
  same='The hands, the hint, the strategies and their exact numbers are as they were.',
  book=['A sentence that says that Many players starts with 200 players now needs 100.'],
  choice={'Many players: 200 players of 50 hands at first': ('Many players: 100 players of 50 hands at first', 'From 20 to 500; 100 is usual')},
  limits='True speed was not measured.',
  steps=['Menu, Many players at once: "Player 1 of 100 is playing"; write down the seconds. Then Set: the form says "100 is usual".'])
