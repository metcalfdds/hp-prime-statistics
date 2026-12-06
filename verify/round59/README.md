# Round 59: TrussLab beta ver01, the second showcase program (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

The second of the three showcase programs that Roger asked for on 6 December 2026: for engineering, a bridge truss. TrussLab is in `extras/showcase/` beside FieldLab (round 58), and it is not one of the *Statisticles*. What it is, and why, is in [the change note](../../docs/changes/TrussLab_beta_ver01_CHANGES.md).

## The files

| File | What it is |
| --- | --- |
| `../../extras/showcase/TrussLab_beta_ver01.txt` | the program, 950 lines, written new |
| `../../extras/showcase/TrussLab_beta_ver01_checked.zip` | the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `../verify_TrussLab_beta_ver01.py`, `../verify_TrussLab_beta_ver01_output.txt` | the verify script and its output: 41 checks, 0 failed |
| `gate_TrussLab_beta_ver01.txt` | the gate's record: PASS |
| `monkey_TrussLab_beta_ver01.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK |
| `vc_record_TrussLab.txt`, `vc_trusslab/` | the Check and the tour on the Virtual Calculator (2.4.2, build 2026-09-09), with 20 captures |

## What was found

- **The plot's top label** stood too close to the plot's title. It now stands inside the plot's frame (text_overlap_v1).
- **A menu item of 32 characters**, "Pick the bar with the most force", is longer than the 30 that a menu shows. It now reads "The bar with the most force".
- **A key pressed during Roll stops the roll and is used up by it**, so it does not also act on the page. The verify script's menu run showed this, when the Enter meant for the next menu stopped a roll. That is how a stop by a key should work, and the run was changed to press a key for it.
- **On the 12 digits of a calculator**, the same elimination gives the same text for every force that the page can show. A model in Python's decimal module, step for step, found no difference in 156,650 texts.

## Not yet done

- **A G1 and a G2.** TrussLab has not run on either.
- **The Mandelbrot set**, the third showcase program.
