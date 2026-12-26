# DamagesLab beta ver03 on the Virtual Calculator

**Not done yet for beta ver03.** All 16 steps passed with beta ver02 on 25 and 26 December 2026, in a cloud workspace (`verify/damageslab_ver02/calculator_check.md`). Beta ver03 changes three Help pages, one question of the quiz and the line above it, and the version. Everything else is the same code and the same words (`old_and_new.py`).

**So steps 1, 2, 14, 15 and 16 have to be played, and the others can be.** `vc/changed_steps.txt` has the changed pages for `verify/court_vc/tour.py`, and `vc/tour_steps.txt` has all of it. HP's installer for the Virtual Calculator was not in the workspace that made beta ver03. It is on Rogers-HP, and `tools/vc_cloud_v2/README.md` says how to use it in a cloud workspace.

**Before step 1:** run the whole gate and the monkey test (the two commands at the end of `README.md` in this folder), because steps 1 and 4 of the gate need hp-prime-kit. Close the calculator after Check and collect the checked file before anything is run, and write what each step showed in the last column.

| Step | Do | It should show | It showed |
|---|---|---|---|
| 1 | Paste `candidates/DamagesLab_beta_ver03.txt` into a new program named `DamagesLab_beta_ver03`. Edit, **Check**. Close, and collect the `.hpprgm` before anything is run. | "No errors in the program" | |
| 2 | Run it from the Program Catalog. Then Esc twice, and run it by typing `DamagesLab` in Home, without parentheses. | The opening page both times, no line cut, with "Teaching aid only. Not validated for clinical, forensic or legal use. Not financial or legal advice." | |
| 3 | Any key. | 3% and 5%. "Total lost pay = $1,383,824". "Lump sum today = $822,186". 20 bars. "Year 20: the pay is $90,306. It is worth $34,035 today." | |
| 4 | Tap the first bar, then the tenth. | "Year 1: the pay is $51,500. It is worth $49,048 today." Then year 10. | |
| 5 | Up 15 times, Down 31 times, Left 11 times, Right 31 times. Then each of the four boxes with a minus or a plus once. | Pay growth stops at 10% and at −5%, the discount rate at 0% and at 15%, each with an orange note. The minus sign before 5 is whole. | |
| 6 | Menu, **Start over**. **Experts**. | $1,000,000, $863,334, $861,536 and $748,931. "The estimates are $251,069 apart." "A with B's discount" and "A with B's growth" are inside their boxes. The soft key **Experts** is whole: it is 1 pixel wider than "Chance". | |
| 7 | **Set A**: 3 and 3. **Set B**: 6 and 6. Then **Set B**: −1.23456 and 20; then −1.23456 and 4. | "The estimates agree", with $1,000,000 twice. 20 is refused with the range. The last one is taken, with "The lab rounded the pay growth to −1.235% (up to 3 decimal places)." | |
| 8 | Back, **Rates**. Tap the graph at three places. Up, Down, Left, Right. | A smooth curve, a green mark on it, magenta dashes at $1,000,000. The labels up the side and along the bottom are whole. Before the taps: "Discount rate +1 percentage point = $749,919, down 8.8%." | |
| 9 | **Case**: 500000, 50, 10, 0. Look at every page. | $640,149,691 and no line cut. On Rates the labels say "million". | |
| 10 | **Start over**. Menu, **Check it in FinanceLab**. Then type the five numbers in FinanceLab as the page says. | i = 1.941747573. FinanceLab gives −822,186.35. | |
| 11 | Menu, **When each payment falls**: tap each line. After **Middle** and after **Start** open **Check it in FinanceLab** and **Bank**. | $822,186, $830,130, $838,151. | |
| 12 | **Case**: 50000, 1, 3, 5. Menu, **When each payment falls**, **Start**, Back, **Rates**. Then Menu, **Start over**. | "= $50,000, no change." on both blue lines. Then "Original case restored. Quiz reset." | |
| 13 | **Bank**: Next, Last, First, a tap on a bar. | Year 1: $822,186 + $41,110 − $51,500 = $811,796 (with payments at the end of the year). Year 20 ends with $0. | |
| 14 | Menu, **Quiz**. Answer all six, two of them wrong on purpose. Leave, run the program again, open the quiz. | Each answer has its reason. **Changed:** above "In one case both rates are 3%. In another both are 5%. Does the lump sum change?" stands "Year-end pay. Compare two pairs of equal rates.", before and after the answer. Above the other five stands "Year-end pay. Default rates are 3% growth and 5% discount." "You got 4 of 6 right." Another order the second time. | |
| 15 | **Help** from the first page: all 10 pages with the right arrow, one step back with the left arrow, then Esc. | Every line is inside its page. **Changed:** pages 5, 7 and 8. Page 7 is the fullest: its last line, "Rules change. Look up the rule for your court.", is clear of the footer. Page 10 says beta ver03. | |
| 16 | Menu, **Quit DamagesLab**. Type `DMG_VALS` in Home. | The returned line, "DamagesLab. The lump sum is $822,186...", in a box of at most five lines. Twelve numbers in `DMG_VALS`. | |

**On a G1 and a G2, later:** is a change of page quick? By a count of its statements the slowest page takes about 0.4 seconds on a G1. Can a finger pick one bar of 50? They are 6 pixels apart.
