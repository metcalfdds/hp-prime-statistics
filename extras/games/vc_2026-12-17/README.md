# The casino games on the Virtual Calculator, 17 December 2026

HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), under Wine in the cloud workspace (`tools/vc_cloud_v2/`). Each program was copied in with the calculator closed, Checked (Program Catalog, Edit, Check: "No errors in the program", 3 s each), and the files the calculator wrote back were collected before anything was run (`../<Name>_beta_ver01_checked.zip`). Then `../build/vc_tour.py` ran each game from the Program Catalog and captured these screens. Every tap was a click of the mouse.

## Roulette (`r…`)

`r01_welcome`, `r02_table`, `r03_spin1` (the ball in its pocket, the number in the hub, the strip of last numbers), `r04_bet_dozen`, `r05_stake5`, `r06_after_4_spins`, `r07_spin10` (Menu, ten spins at once), `r08_landed`, `r09_landed_1000`, `r10_landed_3000` (the histogram of 37 bars beside n/37, chi-square with 36 df), `r11_many` (200 players of 100 spins on a dozen: the histogram, the CI, the exact probability of coming out ahead), `r12_why`, `r_help1` to `r_help9` (each within its frame), `r13_american` (the wheel of 38 pockets, "The house keeps 5.26%"), `r14_american_spin`, `r15_landed_american` (38 bars, the 0 and 00 together at the left), `r16_return` (the Program Catalog's box, three lines, whole).

## Blackjack (`b…`)

`b01_welcome`, `b02_table`, `b03_deal1` to `b03_deal6`, `b04_hint1` to `b04_hint6` and `b05_stand1` to `b05_stand6`: six hands with Hint and Stand. Hint said hit for 5 against a 2, stand for 19 against a 6 and against a jack, double for 11 against an 8, stand for 15 against a 5, and hit for 14 against an 8, each as the table of basic strategy says. One deal was a blackjack, paid 3 to 2 (99.5 chips). `b06_bet5`, `b07_double1` to `b07_double3` (three doubles with a bet of 5, each a loss of 10), `b08_hands` (the histogram of the nine hands beside basic strategy's probabilities; 3 of 8 decisions by the book), `b09_many` (basic strategy, 200 players of 50 hands), `b10_many_copy` (copying the dealer), `b11_why`, `b_help1` to `b_help9`, `b12_return` (the box, four lines, whole). After the change for Esc in a hand (Checked again at 09:23): `b13_in_hand`, `b14_esc_once` ("Esc again to leave; this hand will not count.") and `b15_esc_twice` (the box: 0 hands, chips 100).

## Keno (`k…`)

`k01_welcome`, `k02_board`, `k03_five_spots` (five numbers tapped), `k04_draw1`, `k05_draw5` (catches green, other numbers drawn yellow), `k06_paytable5` (the pay table for 5 spots as an expected value: 0.7080 for each chip, 29.20% kept), `k07_caught` (the histogram of catches beside the hypergeometric probabilities), `k08_many5` (100 players of 50 games of 5 spots: the skewed histogram, stopped at the outer fence, with the players past it counted, the average, its CI and the median), `k09_ten_spots`, `k09b_eleventh_refused` (an eleventh spot refused with its note), `k10_draw_ten`, `k11_paytable10`, `k12_many10`, `k13_why`, `k_help1` to `k_help9`, `k14_return` (the box, three lines, whole).

## Not seen here

A G1 or a G2, a finger, and the speed of a real calculator.
