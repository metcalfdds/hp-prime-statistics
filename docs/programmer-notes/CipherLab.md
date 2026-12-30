# CipherLab, Parts 1 to 5: notes for programmers

`cipherlab/CipherLab1_Claude.txt` to `CipherLab5_Claude.txt`. Five programs about secret writing, and the one place in the collection where PPL, the CAS, and MicroPython work together inside one program. `cipherlab/README.md` has the full account of how the three hand work to each other, with line numbers. Each part's notes file (`CipherLabN_Claude_notes.txt`) follows one screen's work through all three.

**A fair warning,** which each program shows as its second About page: the techniques here are well-known, existing methods that are taught in many cryptography books. The key of Part 5 is printed in the program. Lock only your own messages, to learn. For a real secret, use tested, up-to-date software.

## What they do

| Part | What it is | Engines |
|---|---|---|
| 1 | Old codes: the shift code, the keyword (Vigenere) code, Enigma, and the homophonic code, and what counting letters does to each; evidence weighed in Turing's bans | PPL alone |
| 2 | RSA, from a small key worked by hand to a key of up to 2,048 bits made on the calculator (1,024 on a G1) | PPL, CAS, MicroPython |
| 3 | The attack: trying every odd number, and Pollard's walk in Brent's form, on Part 2's keys; a fitted line for how the time grows | PPL, CAS, MicroPython |
| 4 | SHA-256 fingerprints, the bell curve of flipped bits, birthday searches, signing | PPL, CAS, MicroPython |
| 5 | A sealed, signed, and locked message drawn as a QR code, with Reed-Solomon repair; a damage experiment | PPL, CAS, MicroPython |

## How they are built

- **Each engine does what the others cannot.** PPL draws, reads keys and has the statistics (`CHISQUARE_CDF`, `BINOMIAL_CDF`, `STUDENT_ICDF`), but a Home number keeps only 12 digits. The CAS keeps whole numbers exact at any length: it finds the primes (`nextprime`), the private number (`iegcd`), and locks and unlocks (`powmod`). MicroPython runs loops faster, has whole numbers of any length of its own, and has `uhashlib` (SHA-256 in machine code).
- **One routine makes every CAS call** (`C2Cas` in Part 2, and so on). It builds the text `CAS("string(...)")`, runs it with `EXPR`, and turns the answer into text. Because `string()` makes the CAS answer in text, a whole number of any size arrives with every digit. `IFERR` turns a failure into the text `"ERR"`.
- **Big numbers stay in the CAS.** An assignment is sent multiplied by 0, such as `(c2zn:=c2zp*c2zq)*0`, so only `"0"` comes back. PPL asks for digits only when it needs them and keeps them as text. The CAS variables have a prefix of their own and are purged on Quit.
- **Numbers going into the CAS are written out digit by digit,** so that no display setting can change them. Part 5 also drops leading zeros, since the CAS may read such a number in base 8.
- **The MicroPython program is inside the PPL file,** between a `#PYTHON` line and `#END`, and `PYTHON(name)` runs it inside `IFERR`. Nothing is passed in the call. PPL leaves the job in an exported Home variable.
- **Python reads from PPL** with `from hpprime import eval as ppl`. `ppl('ASC(C2_N)')` gives the text's character codes, which Python turns back into a string and then into a whole number. The comment in the code calls the codes "the safe way across".
- **Python answers by calling an exported PPL function** (`C2PYGOT` and its kin), with the big number in quotes, as digits. In the long runs of Parts 3, 4, and 5, PPL acts on each answer while Python is still working: it plots a point or moves a progress bar, and then Python goes on.
- **A check at start-up.** Each part asks the CAS for 2^64 + 1 and needs all 20 digits back.
- **When Python does not answer,** the screen says so. In Part 2 the CAS's answer stands; in Parts 4 and 5 PPL does the work itself, on a smaller scale. Python's optional modules are imported inside `try`.
- **Part 5 builds a real QR code:** the data words, the Reed-Solomon check words, the path, the eight masks and their scores. It then damages the code and reads it back, putting wrong words right by the Berlekamp-Massey method.

## Decisions, and why

- **Two programs written apart that agree are good evidence that both are right.** Parts 2, 4, and 5 show a second working-out beside the first and say whether the two agree: digit for digit, bit for bit, or square for square. In Part 2, MicroPython is the second opinion: it locks and unlocks one block with its own square-and-multiply, and checks the key four ways.
- **Every part was built against a Python model on the PC.** A test build of each program carries a self-test that runs the program's own routines on fixed cases on the Virtual Calculator and compares them with the model: 175 comparisons in Part 1, 169 in Part 2, 180 in Part 5. Each web page was checked against the same model (Part 1 on 4,679 comparisons, Part 2 on 1,067, Part 3 on 3,000, Part 4 on 4,230, Part 5 on 1,259).
- **Part 5's codes were compared with an outside generator** (Project Nayuki's QR Code generator, run in a browser): 844 codes, every one the same square for square.
- **The statistics were tested too, by simulation.** For Part 5: is the chi-square test fair? Of 10,000 experiments drawn from the model itself, about 5% gave P below 0.05, as they should. How sharp is it? Damage 5% above the stated amount was caught in 46% of experiments with 100 codes an amount and in 94% with 300.
- **A G1 makes keys of up to 1,024 bits, a G2 up to 2,048.** The program asks the calculator which hardware it is and shortens the menu.
- **The calculator file is copied out of the Virtual Calculator straight after Check, before the program has run,** so it carries no values left over from a run.
- **The CAS and Python do no statistics, and Python draws nothing.** Python never calls the CAS and sets no Home variable itself: every answer goes back through its part's one answering function.

## What we learned

- **A key press outlives the screen it was meant for.** Pollard's walk stopped as soon as it began, because the Enter that started the program was still down. Python now waits for the keys to be let go. And when `PYTHON()` returns, PPL empties the key buffer, so the key that stopped Python is not taken as the next choice. The same lesson came back in the four-point round: the Enter that closed a menu could stop the run that came next.
- **`view` is a reserved word,** and `LOCAL` takes at most 8 names on a line on this firmware. Both were Syntax Errors at the first Check on the Virtual Calculator.
- **A leading zero may change a number's base.** A comment in Part 5 warns that the CAS may read a number with a leading zero in base 8, so Part 5 drops them.
- **The divide key makes a fraction.** Codes typed with it in Part 1 became one. A dot works as well as a slash now.
- **A clock that counts whole milliseconds cannot say "under 0.001 ms".** It says "under 1 ms".
- **A number rounded to its limit lies.** A tiny p-value was shown as 0.000, and 80 people in a birthday room were given a probability of 100.0%.
- **One test's error rate is not two tests'.** A page with two tests said that P under 0.05 comes up in 1 run of 20. With two tests it is about 1 in 11.
- **A rule that always finds something.** Part 1's Length gave 5 for the keyword A, whose length is 1: the rule took the shortest length near the tallest bar, and one bar of twelve is always the tallest.
- **A half-finished change must be undone.** A new key that failed half-way left numbers of two keys in the CAS.
- **Words written for the full case were shown for the stopped one.** A run stopped after 3 amounts was reported as "20 codes at each of 21 amounts".
- **A setting changed before it was checked made a dead end.** In Part 5 a level at which the envelope did not fit could not be lowered again.
- **Random numbers on a freshly started Virtual Calculator.** Two walks of Part 5's experiment, each on a freshly started Virtual Calculator, gave exactly the same counts. A probe showed why: each run of the Python block gives new random numbers, but the sequence of runs starts from the same place each time the Virtual Calculator starts. A class running the same steps on freshly started Virtual Calculators may see the same numbers.
- **Speeds, measured on the Virtual Calculator:** Part 3's PPL runner tried about 2.2 million odd numbers a second, and its Python runner 10 to 25 million. Unlocking a 2,048-bit block took 8 ms in the CAS and 26 ms in Python. PPL scored the eight QR masks in about 350 ms and gave the same 40 numbers as Python.

## How long it took

This is the one set of programs for which a time was worked out, at Roger's request, from the record of the session that built it. The session that built the five programs, their notes, their web pages, and their checks ran from 23:58 on 19 December 2026 to 14:14 on 20 December (Central time): about 14 hours 15 minutes, all but about 20 minutes of it working. The tools that ran on the PC took 3 hours 11 minutes of that by the clock. No processor time was recorded. The commit that brought the five into the repository is stamped 14:17.

That is the first versions. The later rounds (the words "probability" and "proportion", the warning, the four-point standard, the small faults from the Virtual Calculator check, the first-run pages) are in the history below, and nobody recorded their hours.

## Limits, and what is not done

- None of the five has run on a real G1 or G2, so speeds there are unknown, and MicroPython has not been tried on real firmware.
- No phone has yet read a QR code from a real calculator's screen.
- The saved tests on the PC use stand-ins for the CAS and for `hpprime` (`verify/standard/tests/kit_cipher.py`); the MicroPython text inside each program runs there in the PC's Python. What the calculator's own CAS and MicroPython answer is seen only on the Virtual Calculator.
- The notes name a `dev` folder (the builds and the checks against the PC model) and a `screens` folder. Those are not in the repository.

<!-- facts:begin CipherLab1_Claude -->
## CipherLab1_Claude: its history in the repository

- **First there:** 20 December 2026, 14:17 (commit `0710bca`, "CipherLab: the five programs, their notes, web pages and calculator files").
- **Now:** 1.05, 2,896 lines, 104,039 characters, 83 PPL routines.
- **Changed on 4 days** (20 December, 21 December, 22 December, 23 December), in 18 commits that touch a file of its name.
- What was recorded about the time it took is told above.

### Its tests

- **`verify/standard/tests/test_CipherLab1.py`** (124 lines): 57 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.05: passes Check, and every change is seen on the screen, 23 Dec 2026 (1.04: 7 of 7 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end CipherLab1_Claude -->

<!-- facts:begin CipherLab2_Claude -->
## CipherLab2_Claude: its history in the repository

- **First there:** 20 December 2026, 14:17 (commit `0710bca`, "CipherLab: the five programs, their notes, web pages and calculator files").
- **Now:** 1.07, 2,439 lines, 86,422 characters, 80 PPL routines, and 5 Python functions.
- **Changed on 4 days** (20 December, 21 December, 22 December, 23 December), in 20 commits that touch a file of its name.
- What was recorded about the time it took is told above.

### Its tests

- **`verify/standard/tests/test_CipherLab2.py`** (96 lines): 69 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.07: passes Check, and every change is seen on the screen, 23 Dec 2026 (1.06: 8 of 8 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end CipherLab2_Claude -->

<!-- facts:begin CipherLab3_Claude -->
## CipherLab3_Claude: its history in the repository

- **First there:** 20 December 2026, 14:17 (commit `0710bca`, "CipherLab: the five programs, their notes, web pages and calculator files").
- **Now:** 1.04, 3,217 lines, 108,163 characters, 114 PPL routines, and 13 Python functions.
- **Changed on 4 days** (20 December, 21 December, 22 December, 23 December), in 16 commits that touch a file of its name.
- What was recorded about the time it took is told above.

### Its tests

- **`verify/standard/tests/test_CipherLab3.py`** (104 lines): 48 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.04: passes Check, and every change is seen on the screen, 23 Dec 2026 (1.03: 7 of 7 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end CipherLab3_Claude -->

<!-- facts:begin CipherLab4_Claude -->
## CipherLab4_Claude: its history in the repository

- **First there:** 20 December 2026, 14:17 (commit `0710bca`, "CipherLab: the five programs, their notes, web pages and calculator files").
- **Now:** 1.05, 4,127 lines, 141,715 characters, 131 PPL routines, and 19 Python functions.
- **Changed on 4 days** (20 December, 21 December, 22 December, 23 December), in 19 commits that touch a file of its name.
- What was recorded about the time it took is told above.

### Its tests

- **`verify/standard/tests/test_CipherLab4.py`** (136 lines): 67 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.05: passes Check, and every change is seen on the screen, 23 Dec 2026 (1.04: 8 of 8 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end CipherLab4_Claude -->

<!-- facts:begin CipherLab5_Claude -->
## CipherLab5_Claude: its history in the repository

- **First there:** 20 December 2026, 14:17 (commit `0710bca`, "CipherLab: the five programs, their notes, web pages and calculator files").
- **Now:** 1.04, 5,323 lines, 171,300 characters, 162 PPL routines, and 43 Python functions.
- **Changed on 4 days** (20 December, 21 December, 22 December, 23 December), in 15 commits that touch a file of its name.
- What was recorded about the time it took is told above.

### Its tests

- **`verify/standard/tests/test_CipherLab5.py`** (227 lines): 62 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.04: passes Check, and every change is seen on the screen, 23 Dec 2026 (1.03: 5 of 8 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end CipherLab5_Claude -->
