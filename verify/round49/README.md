# Round 49 (3 December 2026, evening): MontyLab beta ver01

**What Roger asked.** The fourth of six games that show principles of statistics (Roger, 3 Dec 2026, 07:40: "Shoot--lets do them all"), after TankLab, DiceLab and CoinLab.

**What was done.** `candidates/MontyLab_beta_ver01.txt`, written new (the prefix mh), with its verify script, the monkey test, two Checks and two tours on the Virtual Calculator, and its change note (`docs/changes/MontyLab_beta_ver01_CHANGES.md`, with the device checklist). The first tour found the door's knob standing on the numbers of narrow doors; the file was corrected, Checked again and collected. No new version of Lessons Learned: v7zzz stands.

| File | What it is |
| --- | --- |
| `../../candidates/MontyLab_beta_ver01.txt`, `../../candidates/MontyLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after its second Check, collected before anything ran. |
| `source_facts.json` | what was read from Selvin's second letter (1975) and from Tierney (1991) in The New York Times. |
| `gate_MontyLab_beta_ver01.txt` | the gate: PASS. |
| `../verify_MontyLab_beta_ver01.py`, `..._output.txt` | the verify script and its output, 46 checks, 0 failed. |
| `../monkey_MontyLab_beta_ver01_output.txt` | the monkey test: 1,000 runs, 1,000 OK. |
| `vc/`, `vc_record.txt`, `read_doors.py` | the two tours on the cloud Virtual Calculator: 35 captures and the record of each; `read_doors.py` reads each door's state off a capture. |

Not run on a G1 or a G2.
