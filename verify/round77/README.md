# Round 77: ChaosLab beta ver01, the chaos game (9 December 2026, afternoon)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

Roger asked for three more showcase programs on 9 December 2026 ("Sure add them in--we want to show off the HP and your amazing work"). Bloodstains (SpatterLab, rounds 74 and 75) was the first. This round is the second: **ChaosLab beta ver01**, the chaos game. What the program does, and everything that was checked, is in [the change note](../../docs/changes/ChaosLab_beta_ver01_CHANGES.md).

No program of the main set changed, and neither did the starter pack or the Prime Loader. This round waits on its working branch, `claude/round77-chaoslab`, for the next day's pull request, because the rule since this afternoon is one pull request a day at most.

## The files

| File | What it is |
| --- | --- |
| `../../extras/showcase/ChaosLab_beta_ver01.txt` | the program, 1,076 lines and 41,008 characters |
| `ChaosLab_template.txt`, `make_chaoslab.py` | the template, and the script that writes the program from it, with FieldLab's helpers and five help pages set by the measured glyph widths |
| `../../extras/showcase/ChaosLab_beta_ver01_checked.zip`, `make_checked_zip.py`, `make_checked_zip_output.txt` | the file that the Virtual Calculator wrote back after Check, collected before anything ran, and the script that made the zip |
| `../verify_ChaosLab_beta_ver01.py`, `../verify_ChaosLab_beta_ver01_output.txt` | the verify script and its output: 48 checks, 0 failed |
| `gate_ChaosLab_beta_ver01.txt`, `monkey_ChaosLab_beta_ver01.txt` | the gate: PASS; the monkey test: 1,000 runs, 1,000 OK |
| `vc_record_r77.txt`, `vc_check_ver01.png`, `vc_tour.py`, `vc_chaoslab/` | the Check and the tour on the Virtual Calculator: the record, the tour's script, 62 captures and the tour's log |
| `read_tour.py`, `read_tour_output.txt` | the captures read pixel by pixel against the geometry of each rule: 9 checks, 0 failed |
| `mend_s7.py` | mends check S7 of the four other showcase programs' verify scripts, which had read the other programs' comments |

## What was found

- **A long loop is counted in statements before it is kept.** The first build's +1,000 cost 26 PPL statements for each point, about 4.4 seconds on a G1 at 0.17 ms a statement, and 6.3 seconds for the fern. A short loop for the two plain cases costs 6 and 10 statements for each point, about 1.0 and 1.6 seconds, and a dragged corner now follows the finger at about 5 pictures a second by the same count. The verify script compares every pixel of whole runs with a replica in Python, so the short loops are shown to mark the same points as the routines that they replace.
- **A program that draws at random is checked on the calculator against its own rule.** The calculator's random numbers are HP's, so no capture matches the harness's picture. But each point is colored for the corner that came up, and the rule says where such a point can be. `read_tour.py` found every colored pixel of every capture inside the small copy of the figure at its own corner, within 1.5 pixels.
- **A check that nobody runs can fail for weeks.** FieldLab's check S7 had failed since SpatterLab's header first named FieldLab, in round 74. A showcase program's verify script reads the other programs, so it is run again whenever a program is added. All five were run in this round.
- **Three texts were too wide, and the build script stopped at each one**, before any screen showed them (the change note has the list).

## Not yet done

No G1 or G2 has run ChaosLab. The Lorenz attractor is the third program of the three, and it is still to write.
