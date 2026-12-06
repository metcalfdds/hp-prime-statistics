# Round 54 (5 December 2026, late night): RRLab and GraphLab, two candidates that the plan lists as optional

**Why.** Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs". After the eight planned programs of round 53, the plan for the research methods part (the plan *Statisticles III*, Draft 4) lists three optional programs. This round wrote two of them. **Whether they are in the book is Roger's decision** (the plan's question 2). This is part of task T-014 of the work queue.

**What was done.** Two new candidates, each `candidates/<Name>_beta_ver01.txt` with its checked file beside it, a change note in `docs/changes/`, a verify script and its saved output in `verify/`, the saved output of its monkey test, and in this folder its gate's output, the record of what was read in its sources, a reader of its captures, the captures, and the record of its Check and its tour on the Virtual Calculator.

| Program | Its verify script | What the script checks beside the fleet's static and layout checks | Sources read | Captures and their reader | The record |
| --- | --- | --- | --- | --- | --- |
| RRLab | 40 checks, 0 failed | who says yes for 35 settings; the estimate and its margin, exactly; 200,000 surveys by NumPy for each of nine settings (the estimate is right on average, and the margin holds about 95 of 100) | `source_facts_RRLab.json` | `vc_rrlab/` (19 captures), `read_survey.py` | `vc_record_RRLab.txt` |
| GraphLab | 35 checks, 0 failed | the three sliders for every pixel; the lie factor of the bars and of the pictures, exactly, for every setting; each bar's height and each house's size as drawn | `source_facts_GraphLab.json` | `vc_graphlab/` (18 captures), `read_graph.py` | `vc_record_GraphLab.txt` |

Each program's gate is PASS, and each monkey test is 1,000 runs, 1,000 OK.

**A tool was changed.** `tools/vc_cloud_v2/check_all.py` compares an editor's title with the names of the calculator's programs. The editor cuts the start of a long name, so the tool compares only the ends of longer names. RRLab's title, read whole, was then level with the last five letters of BurrLab and of CorrLab, and the tool stopped before the Check. The tool now takes a title that shows the whole name as that program.

**An interruption.** The session's display server reached its time limit in the middle of RRLab's first tour, and the Virtual Calculator ended without Calculator > Exit. The checked file had been collected before the tour. The display server and the calculator were started again, and the tour was run whole.

**Not done, and for Roger.** Neither program has run on a G1 or a G2. **CheckLab, the plan's third optional program, is not written.** It needs the misprints of a real book of tables as its examples, from the material of *Crisis in Calculations?*, and it is the largest of the three. The sources of both programs were read in summaries and lists of references, and not in the books and the paper themselves; each change note says so.
