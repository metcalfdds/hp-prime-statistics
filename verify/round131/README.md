# Round 131 (23 December 2026): PhotoGramLab beta ver01, a candidate for Volume III

**What Roger asked.** "The answer is yes, build it now, for Volume III. ChatGPT's PhotoGramLab note in the BUS has the description. Treat it as the starting point, and where it leaves something open, use your own rulebook and the four-point testing standard. ... The yes covers building and testing the program; it doesn't mention putting it on the website or in the student downloads."

**What was done.** `candidates/PhotoGramLab_beta_ver01.txt`, written new, with the letters hj in front of its names. It asks how tall the person in a photo is, works the height out from something of known size, corrects for the angle of the camera, gives the margin of error, and says that a height does not say who a person is. Its change note tells what each page shows: `docs/changes/PhotoGramLab_beta_ver01_CHANGES.md`. No other program changed, and nothing on the website or in the downloads changed.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/PhotoGramLab_beta_ver01.txt`, `../../candidates/PhotoGramLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `source_facts.json` | what was read in the sources, with the pages. The verify script checks the help pages against it. |
| `gate_output.txt` | the gate (PASS), the case scan, and the name check over all programs |
| `../verify_PhotoGramLab_beta_ver01.py`, `..._output.txt` | 72 checks, 0 failed |
| `../standard/tests/test_PhotoGramLab.py` | the four-point standard in the second runner: 146 checks, 0 failed. `python3 verify/standard/run_all.py PhotoGramLab` runs it. |
| `../monkey_PhotoGramLab_beta_ver01_output.txt` | 1,000 runs, 1,000 OK |
| `calculator_check.md`, `vc/` | what the Virtual Calculator showed, with the pictures |

The table of the four-point standard (`verify/standard/RESULTS.md`) lists the 91 finished programs. PhotoGramLab gets its row there when it goes into `programs/`.

## What the round taught

- **A rounded number and the page that uses it must come from the same place.** Three of the faults were of this kind: a typed 178.25 shown as 178.3, a bias and an estimate that did not add up as printed, and an interval that ended at 0.0 and was still called a bias. The second runner found them, because its test works out each page again from the numbers on that page.
- **`RANDOM` alone gives every new calculator the same sample.** Mix in `TICKS` with `RANDSEED` when the student set no seed, and test with two factory-clean calculators.
- **An SD can round to 0.** A program that divides by an SD tests the SD that it shows.
- **A list can hold a word.** `TYPE` is asked first, and only then is the value compared with a number.
- **`BLIT_P` with ten arguments enlarges a piece of the screen.** The magnifier uses it, and it works on the Virtual Calculator 2.4.2. It has not been tried on a G1 or a G2.

Not run on a G1, a G2, an iPhone or an iPad.
