# The five court programs on the Virtual Calculator (25 and 26 December 2026)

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
