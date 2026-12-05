# Round 50 (5 December 2026): FishLab beta ver01

**What Roger asked.** The fifth of six games that show principles of statistics (Roger, 3 Dec 2026, 07:40: "Shoot--lets do them all"; 5 Dec 2026: "Continue on"), after TankLab, DiceLab, CoinLab and MontyLab.

**What was done.** `candidates/FishLab_beta_ver01.txt`, written new (the prefix fj), with its verify script, the monkey test, a Check and a tour on the Virtual Calculator, and its change note (`docs/changes/FishLab_beta_ver01_CHANGES.md`, with the device checklist). No new version of Lessons Learned: v7zzz stands.

| File | What it is |
| --- | --- |
| `../../candidates/FishLab_beta_ver01.txt`, `../../candidates/FishLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran. |
| `source_facts.json` | what was read from Lincoln (1930), from chapter 2 of Krebs's *Ecological Methodology* (web edition), and from Ball and others (2002). |
| `gate_FishLab_beta_ver01.txt` | the gate: PASS. |
| `../verify_FishLab_beta_ver01.py`, `..._output.txt` | the verify script and its output, 46 checks, 0 failed. |
| `../monkey_FishLab_beta_ver01_output.txt` | the monkey test: 1,000 runs, 1,000 OK. |
| `vc/`, `vc_record.txt`, `read_fish.py` | the tour on the cloud Virtual Calculator: 24 captures and the record of each; `read_fish.py` reads the fish of the net off a capture. |

Not run on a G1 or a G2.
