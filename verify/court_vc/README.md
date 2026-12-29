# The five court programs on the Virtual Calculator (25, 26 and 28 December 2026)

MatchLab, EyewitnessLab, DisparityLab, DamagesLab and JuryLab are five candidates for Volume III. They were written and checked on a PC on 25 December 2026, and got ChatGPT's wording the same evening (beta ver02). Another Claude session ran them on HP's Virtual Calculator 2.4.2 in a cloud workspace ([`tools/vc_cloud_v2/README.md`](../../tools/vc_cloud_v2/README.md)). It did not need Roger's PC.

| Program | Check | The steps | Random sessions | What each step showed |
|---|---|---|---|---|
| MatchLab beta ver02 | No errors | 14 of 14 as expected | 1,000, no failure | [list](../matchlab_ver02/calculator_check.md) |
| EyewitnessLab beta ver02 | No errors | 15 of 15 as expected | 1,000, no failure | [list](../eyewitnesslab_ver02/calculator_check.md) |
| DisparityLab beta ver02 | No errors | 14 of 14 as expected | 1,000, no failure | [list](../disparitylab_ver02/calculator_check.md) |
| DamagesLab beta ver02 | No errors | 16 of 16 as expected, one of them in FinanceLab beta ver18 | 1,000, no failure | [list](../damageslab_ver02/calculator_check.md) |
| JuryLab beta ver02 | No errors | **stopped after 16 presses of Down on its first page** | | [list](../jurylab_ver02/calculator_check.md) |
| JuryLab beta ver03 | No errors | 16 of 16 as expected, and one more | 1,000, no failure | [list](../jurylab_ver03/calculator_check.md) |

None of the five has run on a G1, a G2, an iPhone or an iPad.

**JuryLab beta ver03** repairs the stop and a few words with typed numbers. [Its change note](../../docs/changes/JuryLab_beta_ver03_CHANGES.md) has both. The other four programs were not changed. All five were also played as beta ver01 earlier that evening, and JuryLab stopped then in the same way.

## 28 December 2026: the newer versions, on Roger's PC

After those runs the five got other words (beta ver03, and JuryLab beta ver04) on computers that had no Virtual Calculator. Another Claude session ran them on 28 December 2026 on Roger's PC, on HP's Virtual Calculator 2.4.2 (r15751), and BloodLab beta ver03 after them. Each program had a clean calculator that held nothing else. Roger's own Virtual Calculator was not touched.

| Program | Check | The steps | The gate, with hp-prime-kit | Random sessions | What each step showed |
|---|---|---|---|---|---|
| MatchLab beta ver03 | No errors | 6 of 6 as listed, and the 14 steps of beta ver02 once more | PASS | 1,000, no failure | [list](../matchlab_ver03/calculator_check.md) |
| EyewitnessLab beta ver03 | No errors | 9 of 9 as listed, and the tour of beta ver02 once more | PASS | 1,000, no failure | [list](../eyewitnesslab_ver03/calculator_check.md) |
| DisparityLab beta ver03 | No errors | 10 of 10 as listed | PASS | 1,000, no failure | [list](../disparitylab_ver03/calculator_check.md) |
| DamagesLab beta ver03 | No errors | 16 of 16 as listed, one of them in FinanceLab beta ver18 | PASS | 1,000, no failure | [list](../damageslab_ver03/calculator_check.md) |
| JuryLab beta ver04 | No errors | 9 of 9 as listed | PASS | 1,000, no failure | [list](../jurylab_ver04/calculator_check.md) |
| BloodLab beta ver03 | No errors | 16 of 16 as listed | PASS | 1,000, no failure | [list](../bloodlab_ver03/calculator_check.md) |

None of the six has run on a G1, a G2, an iPhone or an iPad.

**How it was played.** The PC has a player of its own, which is not in this repository. It presses the calculator's keys, taps and drags in its window, waits until the screen stands still, and keeps a picture after each step. Each program's `vc/tour_steps.txt` was turned into that player's steps. A quiz was answered with a fixed pattern of keys, not by reading each statement as `tour.py` does. So a count of right answers is another one than in the list, and each count and each verdict was compared with the key in the program's source. Every picture was looked at. The pictures are in each program's `vc/` folder, nine to a sheet, with 256 colors.

**The gate and the random sessions.** The gate ran whole, from a copy of the repository that has hp-prime-kit: `gate_output_with_kit.txt` in each folder, RESULT PASS for all six. Its step 4 prints "PARSE FAIL ... expected a name after EXPORT" for each, as it did for the versions of 25 December, and the gate does not count that line. The random sessions are `monkey_output.txt`, made with `verify/round95/monkey_win.py`, the monkey test for Windows.

**The checked files.** Each was collected after Check and before anything ran, and holds its source character for character. `make_checked_zip.py` put the six into `candidates/`. The player's own script removed the first pictures of Check of the five court programs after they had been looked at, so each `vc/check.png` is a second Check later that day, with "No errors in the program" again.

**What went wrong on the way. None of it was shown to be a program's fault.**

- The first plays of four long lists went astray through the player's lists: a press came too soon after a form or a menu. They were played again with a wait after every press, and with a stop where a menu is expected and is not there.
- Now and then a press of the player's did not reach the calculator. The player gives a key again when the screen does not change. It does not do so for a digit, so one part of BloodLab's step 8 was played again.
- **The Virtual Calculator's own program stopped twice** (Windows' Application log: HPPrime.exe 2.4.2.15751, exception 0xc0000005, the same fault offset 0x75c2e both times). At 13:08:33 it was DisparityLab's calculator and at 13:33:24 BloodLab's. Each time the program's menu was in use to quit, and each time a list of the player's had gone astray shortly before. The same presses on the restarted calculator went through, once for DisparityLab and twice for BloodLab. So it is written down as seen twice and not repeated, and nothing shows whether it has to do with the programs.

**What the day taught:**

- **Enter on Home's empty line runs the last program again.** After a program that was run from Home has quit, type the next command and do not press Enter first. After a run from the Program Catalog, Enter closes the box with the returned line.
- **Home shows a returned line in one row.** A longer line is cut, with an arrow, and Show cuts it too. Copy it to the entry line and enter it; then `MID(Ans,27)` shows the rest. Run from the Program Catalog, the same line stands in a box of up to five lines.

## What is in this folder

- `tour.py` plays a list of steps on the calculator and keeps its screens. Each program's list is `vc/tour_steps.txt` in its own folder. Its first lines explain the steps, among them a finger that drags, a quiz that reads its own questions, and text typed in Home.
- `make_checked_zip.py` puts a checked file into `candidates/`, with a note. It stops if the file does not hold the source or was not Checked.

```
. /tmp/vc/env.sh                 # the workspace's calculator
python3 verify/court_vc/tour.py verify/jurylab_ver03/JuryLab_beta_ver03.txt verify/jurylab_ver03/vc/tour_steps.txt OUTDIR
```

A list takes 8 to 20 minutes. The calculator stands ready, with its Program Catalog in front.

## What the evening taught

- **`ROUND` takes at most 12 decimals.** 13 is "Invalid input". No PC test had known that. See `diagnostics/RoundLimit_beta1.txt`, and facts 24 and 25 in `tools/prime_facts_v1.py`.
- **A list of steps finds what random keys miss.** One step asked for one large pool. With the limit in the harness, 3 of 1,000 random sessions of JuryLab beta ver01 meet the fault, and before that none did.
- **In a form with one field, Enter is OK.** A second OK closes the message that follows.
- **Letters typed on the PC's keyboard leave the calculator in its letter mode**, and then Shift, 1 types a letter instead of opening the Program Catalog. Esc and Alpha end it.
