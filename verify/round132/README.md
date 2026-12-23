# Round 132 (23 December 2026): PhotoGramLab beta ver02, the scene map

**What Roger asked.** Claude asked whether to add the scene-mapping page to PhotoGramLab as its next version. Roger, 23 December 2026: "yes, add the scene-mapping page to PhotoGramLab".

**What was done.** `candidates/PhotoGramLab_beta_ver02.txt`: the first version with one new page, the scene map, and its own small pages. A scene is drawn to scale from a baseline or from two fixed points, with the margin of each place. The change note tells what each page shows: `docs/changes/PhotoGramLab_beta_ver02_CHANGES.md`. The photo pages did not change. It is still a candidate: no other program changed, and nothing on the website or in the downloads changed.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/PhotoGramLab_beta_ver02.txt`, `../../candidates/PhotoGramLab_beta_ver02_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `source_facts.json` | what was read in the sources, with the pages. The verify script checks the program against it. |
| `gate_output.txt` | the gate (PASS), the case scan, the name check over all programs, and the scan of the screens' texts |
| `../verify_PhotoGramLab_beta_ver02.py`, `..._output.txt` | 108 checks, 0 failed |
| `../standard/tests/test_PhotoGramLab.py` | the four-point standard in the second runner: 232 checks, 0 failed. `python3 verify/standard/run_all.py PhotoGramLab` runs it. |
| `../monkey_PhotoGramLab_beta_ver02_output.txt` | 1,000 runs, 1,000 OK |
| `calculator_check.md`, `vc/` | what the Virtual Calculator showed, with the pictures |

The first version's file and its checked zip are in the history of `candidates/`. Its verify script and its records stay in `verify/` and `verify/round131/`.

## What the round taught

- **Test a margin where it is hardest, not only where it is likely.** The first check of the ellipse took 400 random markers and passed. All of them were within two lengths of the baseline. A film of a dragged marker showed a margin 20 lengths away, and a check out there found the ellipse 10 to 18 points short of its 95%, and 26 in the worst case.
- **Judge the straight-line formula by the ellipse's own thin side.** Comparing the bend with the SD along each axis misses a long ellipse that lies at a slant.
- **A distance bends too.** The error at a right angle to the line between two things adds to the distance only in the second order, so a formula of first derivatives does not see it.
- **`POS` on a list** works on the calculator and not in `tools/ppl_run_v3e.py`, which treats the list as a string. The program compares key numbers instead.

Not run on a G1, a G2, an iPhone or an iPad.
