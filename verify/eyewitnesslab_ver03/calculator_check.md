# EyewitnessLab beta ver03 on the Virtual Calculator

**Done on 28 December 2026: 9 of 9 steps as listed.** It ran on HP's Virtual Calculator 2.4.2 on Roger's PC, played by another Claude session with the PC's own player, which presses the calculator's keys, taps and drags in its window and keeps a picture after each step ([what the day showed](../court_vc/README.md)). `vc/tour_steps.txt` was turned into that player's steps. The pictures are `vc/check.png`, `vc/pc_steps_1.png` to `vc/pc_steps_3.png` and `vc/pc_values.png`. The session that wrote beta ver03 had no Virtual Calculator: its workspace holds neither HP's installer nor hp-prime-kit. Beta ver02 passed all 15 of its steps ([its list](../eyewitnesslab_ver02/calculator_check.md)). These steps are for what changed since. `vc/tour_steps.txt` has steps 2 to 8 in the form that `verify/court_vc/tour.py` plays.

**Before step 1:** run the whole gate and the monkey test with hp-prime-kit (the end of `README.md` in this folder). **Done on 28 December 2026:** the whole gate with hp-prime-kit, RESULT PASS (`gate_output_with_kit.txt`), and 1,000 random sessions with no failure (`monkey_output.txt`, made on Windows with `verify/round95/monkey_win.py`).

| Step | Do | It should show | It showed |
|---|---|---|---|
| 1 | Put `candidates/EyewitnessLab_beta_ver03.txt` into a new program of that name. Edit, **Check**. Close, and collect the `.hpprgm` before anything is run. | "No errors in the program" | "No errors in the program". The file was collected before anything ran and holds the source (`candidates/EyewitnessLab_beta_ver03_checked.zip`, made by `verify/court_vc/make_checked_zip.py`, which stops otherwise). `vc/check.png` is a second Check of the same program later that day, because the player had removed the first picture after it was looked at. |
| 2 | Run it from the Program Catalog. | The opening page with "beta ver03". | The opening page, whole, with "beta ver03". Run from Home by its name, the same page. |
| 3 | Any key. Left twice. | 50%, "Not sure (0 to 60)", 4.03, 80.1%. | 50%, "Not sure (0 to 60)", 4.03, 80.1%. |
| 4 | **Study**, **2012**, Back. Then Menu, **Where the number comes from**. | "Not sure (10 to 60)", 1.04, 51%. The counts page says "at 10 to 60 out of 100", 9.63 ÷ 9.22 = 1.04, interval 0.503 to 2.17. | "Not sure (10 to 60)", 1.04, 51%. The counts page: "at 10 to 60 out of 100", 9.63 ÷ 9.22 = 1.04, interval 0.503 to 2.17. |
| 5 | Any key. Right once, then Left once. | "Fairly sure (70 to 80)", then "Not sure (10 to 60)" again. | "Fairly sure (70 to 80)", then "Not sure (10 to 60)" again. |
| 6 | **Study**, **2016**, Back. Then Menu, **Where the number comes from**. | "Not sure (0 to 60)", 3.22. The counts page says "at 0 to 60 out of 100". | "Not sure (0 to 60)", 3.22. The counts page: "at 0 to 60 out of 100". |
| 7 | Any key. **Study**, **2025**, Back. Right twice. | "Sure (90 to 100)", 47.5, 97.9%. | "Sure (90 to 100)", 47.5, 97.9%. |
| 8 | **Help**: all 12 pages with the right arrow. | Every line is inside its page. Pages 3, 4, 5, 9, 11 and 12 are the changed ones, and page 12 says beta ver03. | All 12 pages: every line is inside its page. Page 12 says "beta ver03". |
| 9 | Esc twice. Type `EY_VALS` in Home. | Nine numbers: 50, 1, 1, 47.5, 97.938..., 100, 90.512..., 0, 0. | Returned: "EyewitnessLab. Before 50%, after 97.9%. See EY_VALS". `SUB(EY_VALS,1,4)` is {50, 1, 1, 47.5}, `SUB(EY_VALS,5,9)` is {97.9381443299, 100, 90.5123339658, 0, 0}, and `SIZE(EY_VALS)` is 9. |

**More than the list, the same day:** the whole tour of beta ver02 (from `../eyewitnesslab_ver02/vc/tour_steps.txt`), 97 pictures in `vc/pc_tour_01.png` to `vc/pc_tour_11.png`, every one looked at. The first play of this long list went astray through the player's own list, not the program, and it was played again with a wait after every press.

- Where the number comes from, for all three studies and levels: 47.5 from 29.78 ÷ 0.6267, and 4.03, 3.22, 9.46, 2.87 and 1.04.
- A starting chance of 0, and one with a half, are refused: "Enter a whole percent from 1 to 99. No changes made."
- The chart follows a dragging finger and the keys.
- The page for a court: for 2025, ×47.5 gives 97.9% and ×9.54 gives 90.5%; for 2016, ×9.46 gives 90.4% and ×4.23 gives 80.9%; for 2012, ×2.87 gives 74.2% and ×1.89 gives 65.4%.
- The quiz was answered twice with a fixed pattern of keys, not by reading: "You got 2 of 6 right.", and in another order "You got 3 of 6 right." Every verdict agrees with the key in the source (`eyQG`). The lines returned say "Before 50%, after 74.2%, quiz 2 of 6 right" and "Before 50%, after 97.9%, quiz 3 of 6 right".

**Still open for any version:** a G1, a G2, an iPhone and an iPad.
