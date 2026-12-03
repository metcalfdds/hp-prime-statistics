# Round 48 (3 December 2026, morning): CoinLab beta ver01

**What Roger asked.** The third of six games that show principles of statistics (Roger, 3 Dec 2026, 07:40: "Shoot--lets do them all"), after TankLab (round 46) and DiceLab (round 47).

**What was done.** `candidates/CoinLab_beta_ver01.txt`, written new (the prefix xq), with its verify script, the monkey test, a Check and a tour on the Virtual Calculator, and its change note (`docs/changes/CoinLab_beta_ver01_CHANGES.md`, with the device checklist). Lessons Learned v7zzz (two rules: 101, every number of a help page is worked again from a count of its own, after the verify script found 30.9% where the chance is 54.4%; 102, an Esc read too early is kept, not dropped).

| File | What it is |
| --- | --- |
| `../../candidates/CoinLab_beta_ver01.txt`, `../../candidates/CoinLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran. |
| `source_facts.json` | what was read from Hill (1999) about his homework of 200 flips. |
| `gate_CoinLab_beta_ver01.txt` | the gate: PASS. |
| `../verify_CoinLab_beta_ver01.py`, `..._output.txt` | the verify script and its output, 47 checks, 0 failed. |
| `../monkey_CoinLab_beta_ver01_output.txt` | the monkey test: 1,000 runs, 1,000 OK. |
| `vc/`, `vc_record.txt`, `read_cells.py` | the tour on the cloud Virtual Calculator: 24 captures and the record of each; `read_cells.py` reads the 400 squares off a capture and counts each list's runs and switches, which agree with every page. |

Not run on a G1 or a G2.
