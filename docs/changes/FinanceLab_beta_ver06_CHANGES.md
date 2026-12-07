# FinanceLab beta ver06 (6 December 2026, round 64)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FinanceLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Beta ver01 to ver05 are described in their change notes ([ver01](FinanceLab_beta_ver01_CHANGES.md), [ver02](FinanceLab_beta_ver02_CHANGES.md), [ver03](FinanceLab_beta_ver03_CHANGES.md), [ver04](FinanceLab_beta_ver04_CHANGES.md), [ver05](FinanceLab_beta_ver05_CHANGES.md)); Roger merged beta ver05 (pull request #86) on 6 December 2026, in the evening. Beta ver06 adds three pages, and it has run in the PC harness and **on the Virtual Calculator, and not yet on a G1 or a G2.**

## Why

Roger, 6 December 2026, 13:58: "Please add in things from the 17, 18, and 19 that you can find, especially ones that could have very cool plots". Round 61 (beta ver03) added Bonds, Cash flows and Amortization from the menus of HP's 17BII and 19BII business calculators, and round 63 (beta ver05) added Interest rates and Depreciation. This round adds the last three things of that plan, each with plots: the curve fit and forecasting of the 17BII and 19BII, the economic order quantity (a Solver example of the 19BII), and break-even, which the HP 10bII+ has on its keyboard.

## What changed

Beta ver06 is built from beta ver05 by `verify/round64/make_financelab_ver06.py`: 21 exact replacements, each matching once (`financelab_ver06_replacements.json`, written by `make_replacements_v1.py`), one of which puts in the three new pages whole (`financelab_ver06_block.txt`, before the section HELP FROM FINANCELAB'S MENU). The verify script reads the build back (R1). Line numbers are beta ver06's. Nothing of the six earlier pages changed but the grid of their plots, which keeps their look (below).

### FinanceLab's menu and the opening page

- **FinanceLab's menu** (`EXPORT FinanceLab()`, line 6463) keeps eight items, all in sight, because a ninth would be cut off at the bottom of the screen: the six pages as before, then **"Forecast, EOQ, break-even" (item 7)**, which asks for one of the three new pages (`fyMore`, line 6337), and **Help (item 8; it was item 7)**. **Quit, which was item 8, has gone**: Cancel or Esc on the menu ends the program, and the menu's title says so, "FinanceLab: Cancel or Esc quits" (31 characters, the most a menu's title shows). For the book's next draft: Help moved from item 7 to item 8, and Quit is no longer an item.
- **Help** (`fyHelpAll`, line 6352) offers seven items: the six pages, and "Forecast, EOQ, break-even", which asks which of the three new pages' help.
- **The opening page** (`fyWelcome`, line 6435) names the nine pages, two lines for the three new ones, and says that Esc on FinanceLab's list ends FinanceLab.
- **What the program returns** is "FinanceLab: last answer, ...; see the nine FIN_ lists in Home". The lists are FIN_VALS, FIN_BOND, FIN_CFLO, FIN_AMRT, FIN_ICNV, FIN_DEPR, FIN_FCST, FIN_EOQ and FIN_BKEV.

### A number on the three new pages (`fyV4`, line 4666; `fyChk4`, line 4697)

- Every value on the three pages is shown with up to four decimals (at least two), each decimal shown only when a bound on how far the value may be from the exact one decides it; below 1, with four significant digits; where no decimal is decided, with a power of ten and the significant digits that are; and as "?" when not even the first digit is, which happens only with pairs crowded together next to their size.
- The books print two decimals. Where the exact answer falls on half a cent, as the 17BII's sales for 7 minutes of radio ads do (3,357.375 exactly), FinanceLab shows the third decimal, 3,357.375, and the book's 3,357.38 is its rounding.
- Every typed value has at most four decimals, and a range that its field names; a value outside it, or with more decimals, is refused with a sentence, and nothing changes.

### Forecasting (the curve fit of the 17BII and 19BII, their FRCST menu; `fyFcst`, line 5473)

- **The page**: up to 50 pairs (x, y) in rows, six in sight; a tap chooses a pair and a second tap types it; Up and Down choose; Insert and Delete add and take away pairs (the last pair stays). Under the rows: M, B and CORR of the model chosen. The panel shows the forecast, y for the x typed or x for the y typed (the soft keys x and y), and the CORR of all four models.
- **The models** (`fyFcFit`, line 4802, by the 17BII manual's equations, Appendix B, page 240): LIN y = B + M x, LOG y = B + M ln x, EXP y = B e^(M x), PWR y = B x^M, each fitted by least squares as a straight line through x or ln x and y or ln y, from the deviations from the means (a second pass). LOG needs every x above 0, EXP every y above 0, PWR both; the page says why when a model cannot be fitted. **Model** lists the four with their CORR, and the **best fit**, as the HP 10bII+ has it (page 125): the model whose CORR is farthest from 0.
- **The forecast** (`fyFcGo`, line 4885): w = mean(w) + M (u - mean(u)), and u = mean(u) + (w - mean(w)) / M, so that a large b is never added to a large M u. A forecast beyond the Prime's numbers, or x when M is 0, is refused with its reason on the page.
- **Digits**: each value has a bound, 1E-10 (twenty times the rounding of one step in 12 digits) times what it is made from: the sizes of the values, the spread of the pairs, and the rounding of each ln, which counts for little when the pairs are spread far apart and for much when they are crowded close together next to their size. A fit whose x (or ln x) are spread over less than a millionth of their largest size is refused ("The x's are too close together for 12 digits"), because there the rounding of each x would change the sums more than the bound allows; and two x's whose ln is the same in 12 digits cannot be fitted by LOG or PWR (they would divide by 0).
- **Plot** (`fyFcPlDraw`, line 5303), as the 19BII's PLOT key: the pairs as black dots and the model's curve in magenta, the forecast as a red point with dashed lines to the axes; a finger dragged across moves x, and y is forecast at each step; Left and Right step x. The soft keys LIN, LOG, EXP and PWR change the model, and **All** draws the four curves at once (blue LIN, green LOG, orange EXP, magenta PWR).
- **Examples** (`fyFcEx`, line 5216): the 17BII's radio ads (page 126), y for 7 minutes and x for sales of 3,000; the 12C's sales and hours (page 97), the sales for a 48-hour week; the 10bII+'s cold drinks (page 117), the temperature for 800 drinks and the drinks at 43 degrees, by PWR; its five days by the best fit (page 118), which is LIN; and its sales by year (page 138), year 6.
- **FIN_FCST** in Home: {model (1 LIN, 2 LOG, 3 EXP, 4 PWR), M, B, CORR, x, y}.

### Order size (the economic order quantity, the 19BII's Solver, page 261; `fyEoq`, line 5896)

- **The page**: FIXCO (the cost of placing and receiving one order), SALES (units sold in a year), CARY% (the cost of carrying stock for a year, as a per cent of its value), PRICE (of each unit) and EOQ (units in each order), with EOQ = SQRT(2 x FIXCO x SALES / (CARY%/100 x PRICE)). A tap on a row types it; a soft key makes that one the orange row, worked out from the other four by the equation turned around (`fyEqCalc`, line 5545), as the 19BII's Solver works out any one of its variables. The orange row is not typed: a tap on it says so.
- Under the rows: how many orders come in a year and how many days apart; the year's cost of ordering and of carrying the stock, which are equal at the EOQ, and their total, the least.
- **Plot** (`fyEqPlDraw`, line 5669): a year's cost of ordering (blue), which falls as orders grow, of carrying (orange), which rises, and both (magenta), against the units in each order; the EOQ, the lowest point, in green; a finger or Left and Right try another order size (red), with its costs and how much more it costs a year. **Stock** (`fyEqStDraw`, line 5749): the units in stock over a year for the size tried, falling from a whole order to 0 and jumping back as each order arrives, with the average, half an order, as a green line.
- **FIN_EOQ** in Home: {FIXCO, SALES, CARY%, PRICE, EOQ}.

### Break-even (the HP 10bII+'s break-even keys, chapter 11; `fyBrkev`, line 6298)

- **The page**: UNITS, PRICE, COST (of making each unit), FIXED (the cost to develop and sell) and PROFIT, with PROFIT = UNITS x (PRICE - COST) - FIXED (the 10bII+ guide's equation, page 135). As on the order-size page, a tap types a row and a soft key works that one out (`fyBeCalc`, line 5955). With PRICE equal to COST no UNITS can be worked out, and with UNITS 0 no PRICE or COST: the orange row shows "?" and the panel says why. A value worked out below 0 (a FIXED cost below 0, say) is shown in red with why it cannot be.
- Under the rows: the break-even point, FIXED / (PRICE - COST) units, what each unit earns toward FIXED, and the revenue.
- **Chart** (`fyBeChDraw`, line 6145): the revenue (blue) and the cost (magenta) against the units sold, FIXED dashed gray, the loss shaded light orange and the profit light green, the break-even point in green, UNITS in red; a finger or Left and Right change UNITS, and PROFIT becomes the orange row, worked out at each step.
- **Examples** (`fyBeEx`): the 10bII+'s item at 300 (page 110: UNITS 3,200.00 for a profit of 10,000) and its water filters (page 111: FIXED 220,000.00).
- **FIN_BKEV** in Home: {UNITS, PRICE, COST, FIXED, PROFIT}.

### The plots' grid (`fyGridP`, line 1688)

- The grid takes fewer ticks across while its widest label is too wide for the room between two ticks, because the forecasting plot's x can run from -999,999,999 to 999,999,999, where six labels overlapped. Every earlier plot, whose labels fit, is drawn as before.

### Reasonable numbers

- Pairs and the value to forecast from: from -999,999,999 to 999,999,999. FIXCO, SALES, PRICE and EOQ: from 0.01 to 999,999,999; CARY%: from 0.01 to 1,000. UNITS, PRICE, COST and FIXED: from 0 to 999,999,999; PROFIT: from -999,999,999 to 999,999,999. Each with at most four decimals.
- The plots of the order size and the break-even chart draw values below 100,000,000,000, so that the axes' labels keep their commas and 12 digits; larger values are refused with a sentence.

## Verification

`verify/verify_FinanceLab_beta_ver06.py`: **152 checks, 0 failed** (`verify/verify_FinanceLab_beta_ver06_output.txt`). It is beta ver05's script with FinanceLab's new menu (B12, B13), the build of round 64 read back (R1: 21 replacements, each matching once, turn beta ver05 as merged into this file), and a part N6 for the three new pages:

- **The books** (NF0, NF1, NF2, NF10, NQ1, NE1, NE2): `verify/round64/fcst_eoq_brev_reference_v1.py` reproduces at 50 digits the 26 answers that the 17BII manual (page 126), the 19BII manual (pages 170 and 261), the 12c guide (pages 97 and 98) and the 10bII+ guide (pages 110, 111, 117, 118, 123, 124 and 138) print for the three pages, the 10bII+'s best fit among its six models included; through the program, every forecast shows the exact value's digits and rounds to the book's number (3,357.375 for 3,357.38, 6.1608 for 6.16, 28,818.926 for 28,818.93, 39.4915 for 39.49, 1,053.488 for 1,053.49, 1,128.115 for 1,128.12, 22,000.50), EOQ 860.2079 (860.21), UNITS 3,200.00 and FIXED 220,000.00.
- **The 12 digits** (NF3, NF4, NF5, NQ2; `verify/round64/fcst12_model_v1.py`): 3,164 values of random pairs worked out by the program in the harness are within their bounds of mpmath (the largest error 1.6E-6 of its bound); in a model of the Prime's 12 digits, each step in the program's order, 18,796 values (M, B and forecasts) and 4,664 CORRs of 1,500 random sets of pairs, from near 0 to near 1,000,000,000, spread wide or crowded together, are within their bounds (the largest error 0.045 of it), and each text has the exact value's digits or is "?" where no digit is known; 14,966 values of the order size and break-even, likewise (0.11). A longer sweep of the model, 4,000 sets of pairs: 50,167 values, the largest error 0.071 of its bound, 0 texts wrong (`fcst12_model_output.txt`). For 400 sets of ordinary pairs, every LIN slope and LIN forecast of 1 or more shows two decimals or more; a LOG, EXP or PWR value sometimes shows fewer, because each ln is rounded to 12 digits and that counts in its bound.
- **Each page through its keys** (NF6 to NF12, NQ3 to NQ5, NE2 to NE4): every row, soft key and menu item, Cancel, every refusal with its sentence, the plots with a finger and the arrows, the examples, the help pages and the lists in Home.
- **The widest numbers** (NW7, NW8) and part D: no overlap, no text past its width or off the screen, every message box in five lines or fewer, every menu item and title within its limit, the returned line within the Program Catalog's box, and commas in every number of 1,000 or more.

The first runs of the verify script and of the model found these, each mended before the Check:

- In the model, two x whose ln is the same in 12 digits (100,000,000 and 100,000,000.001) made a LOG fit divide by 0; `fyFcNo` now refuses such pairs for LOG and PWR.
- The fit's first bound counted only the rounding of its sums, and the model found errors up to 3.5E10 times it where the ln of crowded x were rounded by more than their spread; a bound that counted the rounding of every x then hid two decimals of ordinary LIN forecasts. The bound now counts each rounding where it happens (a ln is rounded; a typed value is exact), and a fit of LOG or PWR whose ln x are spread over less than a millionth of their size is refused.
- Pairs crowded close together far from 0 (sales of 39,363,395 give or take 0.3) lost the fit's CORR in the 12 digits, because their mean is rounded by more than their spread; the fit now works from the differences from the first pair.
- The forecasting plot's x labels overlapped at x from -999,999,999 to 999,999,999 (`fyGridP` now takes fewer ticks across when needed); four texts at their widest values ran past their width (the order-size page's line of a year's costs and the stock plot's top line now have shorter forms), and four form titles were longer than 31 characters.
- The PC harness cannot hold e^b above 1.8E308, where the Prime holds it up to 1E499; the harness part leaves such random sets out (8 of 250) and the model tests them.

The monkey test: 1,000 runs of 120 events, 999 OK and 1 stopped by the PC harness, whose numbers stop at 1.8E308, at e^966 (about 1E419, which the Prime holds): a forecast of x by LOG for y = 999,999 (`verify/round64/monkey_FinanceLab_beta_ver06.txt`).

**On the Virtual Calculator** (2.4.2, build 2026-09-09; `verify/round64/vc_record_FinanceLab_ver06.txt`): Checked, "No errors in the program"; `candidates/FinanceLab_beta_ver06_checked.zip` is that Check, collected before anything ran. Its tour went through the three pages, their menus, examples, plots and a refusal, and `verify/round64/read_tour.py` read every number on its 25 captures against the references: **35 readings, 0 failed** (`read_tour_output.txt`). The first tour showed the order-size plot's red point, the size tried, drawn over the EOQ's green point, which the line above the plot calls green (at first the two are the same point); the green point is now drawn last, and the tour was taken again on that file.

## Gate

`tools/ppl_gate_v1e.py`: PASS (`verify/round64/gate_FinanceLab_beta_ver06.txt`). `tools/screen_text_v1.py` finds no place against the rules. hp-prime-kit lint 0 errors; ppl_check no hard errors; the full parse stops at the file-level LOCAL after an EXPORT list, which is the kit's limit, as for every earlier version; fleet_names_v2 finds no clash. `tools/case_scan_v3.py --strict` passes (its first run found `ftEB` beside `ftEb` in `fyFcFit`, now `ftEBB`).

## Device checklist (for Roger, on a G1 or a G2)

1. Run FinanceLab, pick item 7 and then Forecasting: the 17BII's radio ads, "Forecast: y = 3,357.375". Tap Model and its last item, the best fit: EXP. Tap Plot and drag a finger across the plot: the red point follows it.
2. On the plot, tap All: four curves in four colours. Is the plot drawn quickly enough on a G1?
3. Item 7, Order size: EOQ 860.2079. Tap Plot, drag across, then Stock.
4. Item 7, Break-even: UNITS 3,200.00. Tap Chart and drag across: the profit or loss follows the finger.
5. On the main menu, Cancel or Esc ends the program: is that clear without a Quit item?
6. Type a pair with five decimals: refused with a sentence.

## Unresolved

- **A G1 and a G2.** FinanceLab has not run on either.
- The 10bII+ has two more models (b m^x, the same fit as EXP, and m / x + b); FinanceLab has the four of the 17BII and 19BII.
- The best fit compares the CORRs as the program works them out; where two models' CORRs agree to their last known digit, the choice between them is not decided by the 12 digits (none of the books' examples comes near).
