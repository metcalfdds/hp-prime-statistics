# Round 51 (5 December 2026, evening): FishLab beta ver02

**Why.** The automatic review of pull request #71 (Codex) found that FishLab's help page 4 said the average of the rule's guesses lands close to the truth. That is true for the nets the game starts with and false for small nets. Roger, 5 Dec 2026, 17:47: "please fix the FishLab". This is task T-010 of `docs/statisticles/WORK_QUEUE.md` (on the branch `statisticles-development`).

**What was done.** `make_fishlab_ver02.py` builds `candidates/FishLab_beta_ver02.txt` from beta ver01 by 8 exact replacements: the label, help pages 3 and 4, and one line of the page of many ponds. The change note is `docs/changes/FishLab_beta_ver02_CHANGES.md`.

| File | What it is |
| --- | --- |
| `make_fishlab_ver02.py` | the build. |
| `gate_FishLab_beta_ver02.txt` | the gate, with beta ver01 as the original: PASS. |
| `../verify_FishLab_beta_ver02.py`, `..._output.txt` | 47 checks, 0 failed; A11 is the new one. |
| `../monkey_FishLab_beta_ver02_output.txt` | 1,000 runs, 1,000 OK. |
| `vc/`, `vc_record.txt` | the Check and a tour of the changed pages on the Virtual Calculator. |

Not run on a G1 or a G2.
