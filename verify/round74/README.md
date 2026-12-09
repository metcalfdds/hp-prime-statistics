# Round 74: SpatterLab beta ver01, a fourth showcase program, and a picture inside a program (9 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

At 10:57 on 9 December 2026 Roger asked: "are there any new plots you would add to the Gallery/Showcase?" Three programs were offered, and at 11:00 he said: "Sure add them in--we want to show off the HP and your amazing work". This round is the first of the three, **SpatterLab beta ver01**, bloodstains on a floor, in `extras/showcase/`. What it is, and why, is in [the change note](../../docs/changes/SpatterLab_beta_ver01_CHANGES.md). The chaos game and the Lorenz attractor are to follow.

At 11:40, while SpatterLab was written, Roger asked: "CAn our programs use photos?", and at 11:49: "OK let's try that --small photos". **`diagnostics/IconProbe_beta1.txt`** answered on the Virtual Calculator: a program can carry a picture in an `ICON` line, and the Prime draws it only where the picture's alpha is 0, the other way round from the PNG standard. At 12:24, with SpatterLab's drawn pages and the probe's pictures in front of him, Roger kept the drawings: "These disgrams you drew would be better". So no program carries a photograph, and the way to do it is written down (Lessons Learned v7zzzk, rule 139; `CLAUDE.md`, "A picture in a program").

No program of the main set changed, and neither did the starter pack or the Prime Loader.

## The files

| File | What it is |
| --- | --- |
| `../../extras/showcase/SpatterLab_beta_ver01.txt` | the program, 1,080 lines, written new |
| `SpatterLab_template.txt`, `make_spatterlab.py` | the template and the script that writes the program from it: FieldLab's helpers with the prefix `sx`, and the help pages set by the measured glyph widths (`--check` says whether the program's file is what the script writes) |
| `../../extras/showcase/SpatterLab_beta_ver01_checked.zip` | the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `../verify_SpatterLab_beta_ver01.py`, `../verify_SpatterLab_beta_ver01_output.txt` | the verify script and its output: 51 checks, 0 failed |
| `gate_SpatterLab_beta_ver01.txt` | the gate's record: PASS |
| `monkey_SpatterLab_beta_ver01.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK |
| `vc_record_r74.txt`, `vc_spatterlab/`, `vc_iconprobe/` | the Check and the tour of SpatterLab (42 captures and the tour's log), and the probes of pictures (4 captures) |
| `read_tour.py`, `read_tour_output.txt` | 16 of the tour's pages read and compared with their own pixels: 16 agree |
| `../../diagnostics/IconProbe_beta1.txt`, `make_iconprobe.py`, `iconprobe_test_picture_x4.png` | the probe of pictures in a program, the script that writes it, and its made-up test picture, 4 times its size |
| `make_docs_r74.py` | Lessons Learned v7zzzk and the round's edits of the READMEs and `CLAUDE.md` |

## What was found

- **The Prime draws a PNG only where its alpha is 0.** Six ordinary PNG files passed Check, answered `GROBW_P`, and were not drawn. A picture of another author's program (IMC2, from `D:\HP-Prime`) drew, and so did that picture saved again by our tools with its tRNS chunk kept; without the chunk it did not. The chunk holds zeros. The filed probe shows the rule picture by picture (`vc_iconprobe/ip1_page1.png`). The record has the seven steps with their times.
- **What a picture costs**: 5,740 characters for 72 by 54 pixels with 64 colours, 2,990 with 16 colours, 35,686 for 160 by 120, and 119,948 for the whole screen, in one line that Check took.
- **A worksheet about blood spots was in Roger's library**, found after the search for programs: "Blood Spots" (MORAVIA Education, 2014), a regression of a stain's diameter on the height of the fall. It has no program. The change note names it, and the search rule is Lessons Learned rule 140.
- **SpatterLab's own findings** are in its change note: six variable names changed, the stains made bigger, the one case in which a string is cut off at the top, and a key press that the Virtual Calculator lost in the tour.

## Not yet done

- **A G1 and a G2.** Neither SpatterLab nor IconProbe has run on either.
- **The chaos game and the Lorenz attractor.**
- **The header of SpatterLab** is to name the worksheet at its next version.
