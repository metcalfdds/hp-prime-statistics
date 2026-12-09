# Round 75: SpatterLab beta ver02, with six pictures inside the program (9 December 2026, afternoon)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

Round 74 found how a program carries a picture. Roger first kept SpatterLab's drawings, and then, at 12:29: "well, let's do version 2 so we can demo how to do that". This round is that version: **SpatterLab beta ver02**, whose page of one stain shows a painted stain beside the drawn one, and whose new help page 5 tells a programmer how the picture got there. What changed is in [the change note](../../docs/changes/SpatterLab_beta_ver02_CHANGES.md).

No program of the main set changed, and neither did the starter pack or the Prime Loader.

## The files

| File | What it is |
| --- | --- |
| `../../extras/showcase/SpatterLab_beta_ver02.txt` | the program, 1,146 lines and 85,871 characters, of which 39,224 are the six pictures; it replaces beta ver01, which git keeps (commit 686747e) |
| `make_pictures.py`, `pictures/`, `pictures_x3.png` | the script that paints the six stains with numpy, the six PNG files, and a sheet of them at 3 times their size |
| `make_spatterlab_ver02.py` | writes the program from round 74's template by 12 counted replacements, with the `ICON` lines and five help pages |
| `../../extras/showcase/SpatterLab_beta_ver02_checked.zip` | the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `make_verify_ver02.py`, `../verify_SpatterLab_beta_ver02.py`, `../verify_SpatterLab_beta_ver02_output.txt` | the verify script, written from beta ver01's, and its output: 55 checks, 0 failed |
| `gate_SpatterLab_beta_ver02.txt`, `monkey_SpatterLab_beta_ver02.txt` | the gate: PASS; the monkey test: 1,000 runs, 1,000 OK |
| `vc_record_r75.txt`, `vc_check_ver02.png`, `vc_spatterlab/` | the Check and the tour on the Virtual Calculator, 18 captures and the tour's log |
| `read_pictures.py`, `read_pictures_output.txt` | each picture on the screen compared with its PNG file: every pixel the same, in 7 captures |
| `make_docs_r75.py` | the round's edits of the READMEs, `CLAUDE.md` and Lessons Learned v7zzzk |
| `../../tools/prime_facts_v1.py` | fact 15, new: the harness reads past `ICON` lines and records a `BLIT_P` from a picture's name |

## What was found

- **The screen shows a picture exactly.** All 6,480 pixels of each picture on the Virtual Calculator's screen were the PNG file's own.
- **Several pictures share one palette.** With a palette for each picture, the round stain of 90 degrees came out pale: few of its pixels are red, so its palette gave the reds one colour. One palette of 32 colours, taken from all six pictures laid side by side, serves them all.
- **The harness stopped at an `ICON` line** ("expected a name at the top level"). Fact 15 of `tools/prime_facts_v1.py` mends that, and gives a verify script the name, the place and the size of every picture that a page draws, and the share of its pixels that the Prime draws.
- **Help page 5 ran three lines past its last line** in the first build, and the build script stopped; its paragraphs were shortened.

## Not yet done

- **A G1 and a G2.** No picture of ours has been drawn on either.
- **The chaos game and the Lorenz attractor.**
