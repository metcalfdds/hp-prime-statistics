# Round 70: FinanceLab beta ver10, every plot from the soft key Plot (8 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Roger ran FinanceLab beta ver09 on his G1 on the morning of 8 December 2026 and wrote at 09:52: "Ok I tried FinanceLab on our G1 and it runs acceptably fast enough--one small suggestion--for all the plots use soft key "Plot" for consistency...some use "Curve"". In beta ver10, every page with a plot opens it from soft key 6, Plot. Bonds' Curve and Break-even's Chart became Plot. On Cash flows, NPV and Flows became Plot, which opens the NPV curve, and Flows is soft key 5 of that plot. On Interest rates, Curve and Grow became Plot, which opens the plot of EFF% against P, and Grow is soft key 5 of that plot. This is the way Order size's plot already opened its second plot, Stock. What changed, and why, is in [the change note](../../docs/changes/FinanceLab_beta_ver10_CHANGES.md).

## The files

| File | What it is |
| --- | --- |
| `../../candidates/FinanceLab_beta_ver10.txt` | the program, built from beta ver09 by `make_financelab_ver10.py` |
| `make_financelab_ver10.py` | the build: 26 exact replacements and two moves of a block of code, each matching once, applied to beta ver09 (from `candidates/` while it is there, else from git at e340ccf) |
| `../../candidates/FinanceLab_beta_ver10_checked.zip` | the file that the Virtual Calculator wrote back after Check (12:24 Central), collected before anything ran |
| `make_verify_ver10.py`, `verify_p_part.py` | write `../verify_FinanceLab_beta_ver10.py` from beta ver09's script: the names, the keys of four tours, R3 and part P |
| `../verify_FinanceLab_beta_ver10.py`, `../verify_FinanceLab_beta_ver10_output.txt` | the verify script and its output: 189 checks, 0 failed |
| `gate_FinanceLab_beta_ver10.txt` | the gate's record: PASS |
| `monkey_FinanceLab_beta_ver10.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK |
| `monkey_directed_ver10.txt` | 300 runs started on the flows' arrows and on the growth of 100, each reached from its first plot: 300 OK, each with its page on the screen |
| `vc_record_FinanceLab_ver10.txt`, `vc_financelab_ver10/` | the Check and the tour on the Virtual Calculator (2.4.2, build 2026-09-09): `tour_plot_keys.py`, `t.py`, the tour's log and 27 captures |

## What was found

- **The verify script's check S9** (every routine is defined before its first call) found the first build of this change: `fyCfDiag` and `fyIcGrow`, now called from the first plots, were defined after them. The build now moves the two blocks of code, unchanged, above the plots that call them.
- **The Virtual Calculator had Checked that first build** with "No errors in the program", and Flows and Grow opened from the first plots on it. So the Virtual Calculator took a call to a routine that is defined later in the file. The fleet's rule was kept, because one run on the Virtual Calculator does not show what a G1 or a G2 does; that first file was not kept.

## Not yet done

- **A G1 and a G2.** Beta ver10 has not run on either; beta ver09 has, on Roger's G1. The device checklist is in the change note.
- **Section IV of the book** names the old soft keys (Curve, NPV, Flows, Grow, Chart); a note for its next draft is in the change note, under "For the book".
