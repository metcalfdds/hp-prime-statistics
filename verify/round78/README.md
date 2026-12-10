# Round 78: LorenzLab beta ver01, the Lorenz attractor (9 December 2026, afternoon)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

Roger asked for three more showcase programs on 9 December 2026 ("Sure add them in--we want to show off the HP and your amazing work"). Bloodstains (SpatterLab, rounds 74 and 75) was the first and the chaos game (ChaosLab, round 77) the second. This round is the third and the last: **LorenzLab beta ver01**, the Lorenz attractor. What the program does, and everything that was checked, is in `docs/changes/LorenzLab_beta_ver01_CHANGES.md`.

No program of the main set changed, and neither did the starter pack or the Prime Loader. This round waits on its working branch, `claude/round77-chaoslab`, with round 77, for the next day's pull request, because the rule is one pull request a day at most.

## The files

| File | What it is |
| --- | --- |
| `../../extras/showcase/LorenzLab_beta_ver01.txt` | the program, 782 lines and 30,940 characters |
| `../../diagnostics/ListMath_beta1.txt`, `vc_listmath.png`, `vc_listmath_returned.png` | the probe that showed, on the Virtual Calculator, that arithmetic on lists is element by element, and its two captures |
| `../../tools/prime_facts_v1.py` | fact 16: the harness does arithmetic on lists as the calculator does |
| `LorenzLab_template.txt`, `make_lorenzlab.py` | the template, and the script that writes the program from it, with FieldLab's helpers and five help pages set by the measured glyph widths |
| `../../extras/showcase/LorenzLab_beta_ver01_checked.zip`, `make_checked_zip.py`, `make_checked_zip_output.txt` | the file that the Virtual Calculator wrote back after Check, collected before anything ran, and the script that made the zip |
| `../verify_LorenzLab_beta_ver01.py`, `../verify_LorenzLab_beta_ver01_output.txt` | the verify script and its output: 43 checks, 0 failed |
| `gate_LorenzLab_beta_ver01.txt`, `monkey_LorenzLab_beta_ver01.txt` | the gate: PASS; the monkey test: 1,000 runs, 1,000 OK |
| `vc_record_r78.txt`, `vc_check_ver01.png`, `vc_tour.py`, `vc_lorenzlab/` | the Check and the tour on the Virtual Calculator: the record, the tour's script, 46 captures and the tour's log |
| `read_tour.py`, `read_tour_output.txt` | the captures read against a model of the calculator's 12 digits: 11 checks, 0 failed |
| `make_docs_r78.py` | wrote LorenzLab into the READMEs and CLAUDE.md, and Lessons Learned v7zzzn with rules 145 to 147 |

## What was found

- **Arithmetic on lists is element by element.** One statement moves every path, so a step costs 24 statements for 1 path or for 20. The probe was run on the Virtual Calculator before the program was written, and the harness now does the same (fact 16).
- **A chaotic path checks the arithmetic to a known number of digits, and no further.** The calculator's rings stood where the model of 12 digits has the paths at t = 10 and at t = 20, to the pixel. At t = 44.2 they stood somewhere else, whichever way the model rounds a half. A difference grows about 10 times in every 2.5 units of time, so the agreement at t = 20 shows about 9 digits, and the later difference is the program's own lesson.
- **A help page's number was counted, and it changed.** The first draft said that the calculator's 12 digits leave the path of more digits "after about 30 units of time". Over 30 starts the median was 21, and the page says "about 20".
- **A returned line ended a line of the box with "="**, and now reads "at time 10.0" in place of "t = 10.0".
- **The five other showcase scripts were run again** with LorenzLab in the folder, as round 77's rule says, and all pass.

## Not yet done

No G1 or G2 has run LorenzLab, and its speed on a G1 is not known. The three showcase programs that Roger asked for on 9 December are all written.
