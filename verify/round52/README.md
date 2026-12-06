# Round 52 (5 December 2026, evening): CorrLab beta ver01, the sixth of six games

**Why.** Roger, 3 December 2026, 07:40, of six games that show principles of statistics: "Shoot--lets do them all"; 5 December 2026, 17:47: "please go ahead with the correlation game". This is task T-011 of `docs/statisticles/WORK_QUEUE.md` (on the branch `statisticles-development`).

**What was done.** `candidates/CorrLab_beta_ver01.txt` is a new candidate: a plot of points, a slider for the student's guess of the correlation r, the plot's own r and its line of best fit, a record with a chart, and a page of many plots. The change note is `docs/changes/CorrLab_beta_ver01_CHANGES.md`.

| File | What it is |
| --- | --- |
| `source_facts.json` | what was read in the four sources of the history, and what was not read. |
| `gate_CorrLab_beta_ver01.txt` | the gate: PASS. |
| `../verify_CorrLab_beta_ver01.py`, `..._output.txt` | 48 checks, 0 failed. |
| `../monkey_CorrLab_beta_ver01_output.txt` | 1,000 runs, 1,000 OK. |
| `read_plot.py` | reads a plot's points, and the bars of the page of many plots, off a capture. |
| `vc/`, `vc_record.txt` | the Check and the tour on the Virtual Calculator: 28 captures. |

Not run on a G1 or a G2.
