# MatchLab beta ver03 on the Virtual Calculator

**Done on 28 December 2026: 6 of 6 steps as listed.** It ran on HP's Virtual Calculator 2.4.2 on Roger's PC, played by another Claude session with the PC's own player, which presses the calculator's keys, taps and drags in its window and keeps a picture after each step ([what the day showed](../court_vc/README.md)). `vc/tour_steps.txt` was turned into that player's steps. The pictures are `vc/check.png`, `vc/pc_steps_1.png` and `vc/pc_steps_2.png` (these six steps) and `vc/pc_values.png`. Beta ver02 had all 14 of its steps on the Virtual Calculator on 25 and 26 December 2026 ([its list](../matchlab_ver02/calculator_check.md)). The code of beta ver03 is the same, line for line, and only Help pages 6, 7 and 9 and the version have other words. So these steps are the new pages, and what ChatGPT's audit asks to see again. The command below is for the cloud workspace of `tools/vc_cloud_v2/README.md`.

```
python3 verify/court_vc/tour.py candidates/MatchLab_beta_ver03.txt verify/matchlab_ver03/vc/tour_steps.txt OUTDIR
```

Before step 1, with hp-prime-kit: the whole gate and the monkey test (`README.md`). **Done on 28 December 2026:** the whole gate with hp-prime-kit, RESULT PASS (`gate_output_with_kit.txt`), and 1,000 random sessions with no failure (`monkey_output.txt`, made on Windows with `verify/round95/monkey_win.py`).

| Step | Do | It should show | It showed |
|---|---|---|---|
| 1 | Put `candidates/MatchLab_beta_ver03.txt` into a program of that name. Edit, **Check**. Collect the file before anything is run. | "No errors in the program" | "No errors in the program". The file was collected before anything ran and holds the source (`candidates/MatchLab_beta_ver03_checked.zip`, made by `verify/court_vc/make_checked_zip.py`, which stops otherwise). `vc/check.png` is a second Check of the same program later that day, because the player had removed the first picture after it was looked at. |
| 2 | Run it from the Program Catalog. | The opening page, whole, with "beta ver03" and the warning. | The opening page, whole, with "beta ver03" and the warning. |
| 3 | Any key. | 1,000,000 other people, 1 in 100,000, 10 other matches. | 1,000,000 other people, 1 in 100,000, 10 other matches. |
| 4 | **Help**, and the right arrow to pages 6, 7 and 9. | Page 6: "Anyone else matches with a probability of 1 in 100,000. Multiply the starting odds by 100,000." Page 7: the fourth paragraph has four lines and ends "someone else left the sample." Page 9: "pp. 17 to 18. LRLab adapts the labels." Every line is inside its page, above the line at the foot. | As listed, on all three pages. All 9 pages were looked at: every line is inside its page and above the line at the foot. Page 9 also says "MatchLab beta ver03, December 2026". |
| 5 | **Other**. None, Weak, Moderate, Strong, Points away. Then **Type** 1. | The match alone: 1 to 10, 9.1%. With both: 1 to 10, 9.1%; 1 to 1, 50%; 10 to 1, 90.9%; 1,000 to 1, 99.9%; 1 to 1,000, 0.1%. With 1: 1 to 10 again. | As listed. The match alone: 1 to 10, 9.1%. Then 1 to 10, 9.1%; 1 to 1, 50%; 10 to 1, 90.9%; 1,000 to 1, 99.9%; 1 to 1,000, 0.1%. With 1 typed: 1 to 10 again. |
| 6 | Back, Menu, **Quit MatchLab**. `MK_VALS` in Home. | Eight numbers: 1,000,000, 100,000, 10, 1/11, 1, 1/11, 0, 0. | Returned: "MatchLab. 10 other matches to expect. See MK_VALS". `SUB(MK_VALS,1,4)` is {1,000,000, 100,000, 10, 9.09090909091E−2}, `SUB(MK_VALS,5,8)` is {1, 9.09090909091E−2, 0, 0}, and `SIZE(MK_VALS)` is 8. |

**More than the list, the same day:** the whole tour of beta ver02 (its 14 steps, from `../matchlab_ver02/vc/tour_steps.txt`), 99 pictures in `vc/pc_tour_01.png` to `vc/pc_tour_11.png`, every one looked at.

- The people stop at 10,000,000 and at 10,000 ("Use 10,000 to 10,000,000 other people."), and the match rate at 1 in 1,000,000 and at 1 in 100 ("Use a match rate from 1 in 100 to 1 in 1,000,000.").
- **Start over**: "Original city restored. The quiz starts over."
- Claims: 10 ÷ 11 = 90.9% and 1 ÷ 11 = 9.1%, with **Lab**, **Prosec.** and **Defend** whole.
- **Type**: 0 is refused ("Enter a multiplier from 0.0001 to 1,000,000. Values below 1 reduce the odds. Settings unchanged."). A longer number is taken with "Rounded to 12.35 (four significant digits).", 1.235 to 1 and 55.3%. 0.0001 gives 1 to 100,000 and 0.001%; 1,000,000 gives 100,000 to 1 and 99.999%.
- 9,999,999 people at 1 in 999,999: "about 10 other matches". 1,000,000 at 1 in 1,000,000: "1 other match", and 1 ÷ 2 = 50%. 10000.5 people is refused ("Enter a whole number from 10,000 to 10,000,000 for Others. Settings unchanged.").
- 10,000 people at 1 in 1,000,000: 0.01 other matches, "Expect fewer than 1 other match on average.", 0.01 ÷ 1.01 = 0.99% and 1 ÷ 1.01 = 99.01%.
- The quiz was answered twice with a fixed pattern of keys, not by reading: 0 of 6, and in another order 1 of 6. Each of the twelve verdicts agrees with the key in the source (`mkQG`). The lines returned: "MatchLab. 1 other match to expect, quiz 0 of 6 right. See MK_VALS" and "MatchLab. 10 other matches to expect, quiz 1 of 6 right. See MK_VALS".

A G1, a G2, an iPhone and an iPad have not run any version.
