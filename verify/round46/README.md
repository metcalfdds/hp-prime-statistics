# Round 46 (3 December 2026, morning): TankLab beta ver01

**What Roger asked.** At 07:34 Roger asked for games that show principles of statistics, "Nothing too complicated but something to keep student's interest". Of six ideas (the serial numbers of tanks, a detective's dice, real or fake coin flips, Monty Hall, fish in a pond, guessing a correlation), he answered at 07:40: "Shoot--lets do them all-a bit of history of the serial number game would help--is that from WW II and estimating the number of tanks?" At 07:46 he asked for the history's table in the order: the Allied guess, the estimate from the serial numbers, then what the German records said; at 07:57 he sent the paper itself.

**What was done.** `candidates/TankLab_beta_ver01.txt`, written new (1,165 lines, the prefix kq, which no other program uses), with its verify script, the monkey test, a Check and a tour on the Virtual Calculator, its change note (`docs/changes/TankLab_beta_ver01_CHANGES.md`, with the device checklist) and Lessons Learned v7zzy (`make_ll_v7zzy.py`).

**What it taught (Lessons Learned v7zzy).**
- **A history is read from the paper's own page** (rule 100). A scan's text layer read 1560 for June 1941 and could not read August 1942; the paper's page prints 1550 for both. The first draft of the history also said things that the paper does not say ("destroyed" tanks; parts "numbered in order"), and the page now says what the paper says.
- **A formula on the screen keeps "letter minus number" inside parentheses of its own** (rule 99): the screens write the rule as m + (m − k)/k.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/TankLab_beta_ver01.txt`, `../../candidates/TankLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after its second Check, collected before anything ran. |
| `source_facts.json` | what was read from Ruggles and Brodie (1947), with the pages, and from Texas Instruments' activity; the verify script checks help pages 2 and 3 against it. |
| `gate_TankLab_beta_ver01.txt` | the gate: PASS. |
| `../verify_TankLab_beta_ver01.py`, `..._output.txt` | the verify script and its output, 44 checks, 0 failed. |
| `../monkey_TankLab_beta_ver01_output.txt` | the monkey test: 1,000 runs, 1,000 OK. |
| `vc/`, `vc_record.txt` | the tour on the cloud Virtual Calculator: 21 captures and the record of what each showed, with each number worked again. |
| `make_ll_v7zzy.py` | Lessons Learned v7zzy from v7zzx, by exact replacements. |

Not run on a G1 or a G2.
