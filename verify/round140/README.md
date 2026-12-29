# Round 140 (24 December 2026): BetaDistLab beta ver01, a candidate for Volume IV

**What Roger asked.** Claude asked: "Do you want me to build BetaDistLab for Volume IV from ChatGPT's note in the BUS, starting with the overlap review of the existing programs?" Roger: "Yes". The yes covers building and testing the program as a candidate. It does not cover the website, the student downloads or the books.

**What was done.** `candidates/BetaDistLab_beta_ver01.txt`, written new, with the letters bd in front of its names. It fits a beta curve to the mean and SD of test scores, draws it beside the normal curve on the scale of the test, and shows how the choice of model changes the proportion at or below a cutoff. It also has pages for number-correct scores (binomial and beta-binomial), for a test's floor and ceiling (censoring and truncation), and for a student's own scores. Its change note tells what each page shows and where the program departs from the note in the BUS: `docs/changes/BetaDistLab_beta_ver01_CHANGES.md`. Its page for programmers is `docs/programmer-notes/BetaDistLab.md`.

The overlap review came first, as the note asked. None of the 65 programs fits a curve to a bounded scale or compares two models' tails, and nothing in the collection of 936 programs by others does. StatDist has a beta distribution among its tables, with a and b typed in; BetaDistLab's log-gamma and incomplete beta are StatDist's, as AnovaLab carries them.

## The records

| File | What it is |
| --- | --- |
| `BetaDistLab_beta_ver01.txt`, `BetaDistLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran. Both stood in `candidates/` until beta ver02 (25 December 2026, `../betadistlab_ver02/`) took their place there. |
| `source_facts.json` | what was read in the sources, and the benchmarks of the note in the BUS. The verify script checks the program against it. |
| `gate_output.txt` | the gate (PASS), the case scan, the name check over all programs, and the scan of screen texts |
| `../verify_BetaDistLab_beta_ver01.py`, `..._output.txt` | 79 checks, 0 failed |
| `../standard/tests/test_BetaDistLab.py` | the four-point standard in the second runner: 178 checks, 0 failed. `python3 verify/standard/run_all.py BetaDistLab` runs it. Since 25 December 2026 it tests beta ver02. |
| `../monkey_BetaDistLab_beta_ver01_output.txt` | 1,000 runs, 1,000 OK |
| `prototype_12_digits.py`, `..._output.txt` | the incomplete beta in a model of the calculator's 12 digits, against SciPy, run before the PPL was written: worst error 6.8E-08 in 4,000 cases |
| `digits12.py`, `..._output.txt` | the decimals of the page Math over 20,005 scales, in 12 digits and in 16: the page's arithmetic comes out every time |
| `widest_lines.py`, `..._output.txt` | the longest numbers that the forms take, on every page: 592 texts on 109 screens, none over another, none off the screen |
| `make_wording.py`, `screen_wording.md` | every text of every page, menu, form and message box as one file, for ChatGPT's copyediting. The pages are listed as the PC runner drew them, with the numbers of the examples. |
| `calculator_check.md`, `vc/` | what the Virtual Calculator showed, with the pictures, the keys that were pressed (`vc/tour_steps.txt`) and the small program that filled the lists (`vc/ZData.txt`) |

The table of the four-point standard (`verify/standard/RESULTS.md`) lists the finished programs. BetaDistLab gets its row there when it goes into `programs/`.

## What the round taught

- **Two numbers that each end on a half do not add up to 1 after rounding.** 0.5658 and 0.4343 stood in one row. A row that shows both parts of one whole now rounds the first and writes the second as 1 minus the first as written. The second runner found it, because its test adds up what a row shows.
- **A fixed count of decimals can write a small number as 0.** "Beta(0.020, 0.000)" was on the Virtual Calculator's screen, and no test had asked for a number that small. Ask every form for the smallest and the largest value of each number that it can produce, not only of each number that is typed.
- **A mend to a number can break a line's width.** The longer number made a line of 316 pixels where 310 fit. Run the widest-lines script again after every change to a text.
- **1 − x is not free.** Near an end of the scale it has lost the digits that a curve with a small a or b needs. The routine now takes x and 1 − x from its caller, which knows both distances exactly.
- **A page that shows its own arithmetic must choose its decimals by doing that arithmetic.** The page Math shows t, a and b with the fewest decimals with which its lines come out as shown.
- **The checked file ran at the first tap on a factory-clean calculator. A file that had never been checked did not:** the first tap on Run did not start it, and the second did.

## Also in this round: 14 open steps of earlier calculator checks

Roger asked on 24 December for the 14 Virtual Calculator steps that rounds 107, 118 and 124 had left open (DataLoad 2, FishLab 6, Norm3 4, TankLab 2), with the result posted in the BUS. All 14 were played on a second factory-clean calculator with today's files from `programs/`, and all 14 showed what the step asks for. The account is in the BUS, Section 5, under 24 December 2026. No file of those programs was changed.

Not run on a G1, a G2, an iPhone or an iPad.
