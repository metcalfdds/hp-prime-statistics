# The testing tools: notes for programmers

The programs that test the programs. They are in `tools/`, `verify/standard/`, `diagnostics/` and `prime-loader/tests/`. `tools/README.md` describes each tool with its command line; `verify/standard/README.md` is the standard that a program must pass. This page says how the pieces fit, why they were built as they were, and what building them taught.

## What they do

There are four layers. Each one finds what the layer before it cannot.

| Layer | What it asks | The tools |
|---|---|---|
| 1. Read the text | Will the calculator's Check accept it? Do two names clash? | `tools/ppl_gate_v1e.py` (the gate) runs hp-prime-kit's linter and interpreter, `ppl_check_v5.py`, `lint_ppl.py` and `fleet_names_v2.py`; beside it stand `case_scan_v3.py` and `screen_text_v1.py` |
| 2. Run it on a PC | Does every screen show the right numbers? | Two runners: `tools/ppl_run_v3e.py`, and the small one in `verify/round105/test/ppl.py` and `ppl2.py` that the saved tests use. The test kits are `verify/standard/tests/kit_*.py` |
| 3. Use it at random | Does anything stop it? Does any text fall off the screen or onto other text? | `tools/monkey_v1b.py` and its kin; the walking student of `ppl2.py`; `text_overlap_v1.py`, `label_fit_v1.py`, `msgbox_fit_v1.py` |
| 4. Ask the calculator | What does the firmware really do? | The probes in `diagnostics/`; Check and a walk on the Virtual Calculator (`tools/vc_cloud_v2/` in a cloud workspace); a real G1 and G2 |

Beside these stand the tests of what a student downloads: the Prime Loader in Chromium against a mock Virtual Calculator folder (`prime-loader/tests/test_loader_v4f.js`), the cable's code against a pretend calculator that does what two real ones did, the downloads compared with the repository's text, the pages' accessibility (`tools/pages_a11y_v1.js`), and one command that asks whether every place holds the newest version of every program (`tools/current_check_v3.py`).

## How they are built

- **The program's own text is what runs.** Every test reads the `.txt` file that goes onto the calculator. There is no copy made for testing.
- **The first runner, `ppl_run_v3e.py`,** is built on the interpreter of hp-prime-kit (by Jordi Rigau). A script supplies keys, taps, drags, menu picks, and form answers, and the runner records every text with its place, font, and color, every screen, every message box. Its statistics commands are SciPy's, and `CAS("...")` is answered by desktop Giac, the engine inside the Prime's CAS.
- **The second runner, `ppl.py` with `ppl2.py`,** is small and independent: about 1,000 lines. It translates the part of PPL that the programs use into Python, counts statements (so "time" is a count of steps), and paints the screen. `ppl2.py` adds a student who walks every menu, form, soft key, and arrow key on their own.
- **A kit for each family of programs.** `kit_lab.py` loads a program once and runs it many times, each run as from the Program Catalog. `kit_number.py` works out number theory apart from the Math Labs. `kit_dist.py` has the tails of t, F, chi-square, and z from the incomplete beta and gamma functions. `kit_python.py` runs a program's own `#PYTHON` block with stand-ins for the calculator's two modules. `kit_cipher.py` adds a stand-in for the few CAS commands that CipherLab sends. `kit_touch.py` finds texts that lie on each other, and `kit_box.py` an answer too long for the five-line box that the calculator shows after a program ends.
- **Every test compares with a second working-out:** R, Python written apart from the program, exact fractions, or a published value.
- **One file holds every result** (`verify/standard/results.json`), and the table and the web page are made from it, so they cannot differ.
- **A probe is a small PPL program with one question,** run on the calculator. FProbe: are the calculator's own F commands right? CASProbe: how does a PPL program talk to the CAS? GfxProbe: what can it draw, and what does touch say? MenuTapProbe: what does `WAIT(-1)` return for a tap on the soft keys? KeyProbe: does a loop that polls keys and touch together lose key presses? What a probe finds becomes a rule in a tool.

## Decisions, and why

- **The four-point standard** (`verify/standard/README.md`) was written on 21 December 2026, at Roger's request, after a reading of every program by hand found faults that the earlier rounds of testing had missed. Those rounds had mostly checked that a program runs, that its screens fit, and that ordinary examples agree with R. The standard also asks about the entries nobody types in a demonstration: 0, 1, an empty list, a list in a number field, Cancel everywhere.
- **Every fault found gets a saved test,** run with the entries that showed it. All of them run with one command (`python3 verify/standard/run_all.py`): 132 tests and 12,263 checks in the saved run of 30 December 2026 (round 150).
- **A fault that the calculator showed in one program is then looked for in all.** `test_VCCheck.py` holds the faults that only the Virtual Calculator showed, and `test_AllPrograms.py` walks every program at random looking for four of them: a stop, a form's help line past the edge, two texts on top of each other, and an answer of more than five lines.
- **"Not checked" stands wherever nothing was run.** A score from another check, or a result of an earlier round, never counts as a pass. A new version starts again at "not checked".
- **When the calculator disagrees with a tool, the calculator wins,** and the tool's rule is fixed. `tools/prime_facts_v1.py` is the list of what the Prime does that a runner did not model, each fact with where and when it was seen.
- **A test of the test.** `current_check`'s own test breaks a copy of the repository in ten ways and asks that each be caught.
- **The monkey's runs can be repeated.** Each run has a seed, and any one can be played again from it.

## What we learned

- **A test can share the program's mistake.** StudRange asked for key 42 where the 0 key is 47, and the runner on the PC had the same wrong number, so every test passed. A number that both sides take from the same wrong belief proves nothing.
- **A stand-in proves the formula, not the command.** The runner's F commands are SciPy's own. A check against SciPy on the PC shows that a program's formulas are right; only a probe on the calculator shows that the Prime's commands are.
- **The calculator ignores case in names; the first runner does not.** OCLab's first draft had a helper `ocLab`, which the Prime reads as the program's own `OCLab`. `case_scan_v3.py` looks for names that are equal apart from case.
- **All programs on a calculator share one pool of routine names.** Two programs that both define a routine of one name run each other's. `fleet_names_v2.py` reads all of them together.
- **Twelve decimal digits are not sixteen binary ones.** The Prime gives ROUND(162.45/10, 2) = 16.25, and binary floats gave another answer. The kits now work in 12-digit arithmetic, as the calculator does.
- **Things a PC cannot know:** how wide a text really is (a soft key lost its last letter; the letter widths in `msgbox_fit_v1.py` were measured on the Virtual Calculator), that a one-color `RECT_P` fills (a map was a solid gray box on a G1), that `INSTRING("", "a")` is an error and not 0, that `POS` works on a list, that a picture drawn before `DIMGROB_P` never comes on a freshly started calculator, and that a finger still on a key is read as the next key.
- **A long job must write as it goes.** The monkey wrote its report only at the end, and 1,000 runs of one program outlived a two-hour limit and left nothing. `monkey_chunks_v1.py` writes a line for each run and resumes.
- **A recorder can run out of memory.** The runner kept every shape ever drawn, and one picture of MandelLab is 61,440 of them.
- **Random numbers repeat on a fresh start.** The calculator's `urandom` starts with the same numbers each time the calculator starts. The stand-in in `kit_python.py` does the same.
- **Windows is not Linux.** There is no alarm signal, so a timer stops a test that runs too long; and `Rscript -e` takes no expression of several lines, so it goes through a file.
- **Running is not reading.** The standard came from a reading of every program by hand, which found faults that the earlier rounds of testing had missed.

## How long they took, and how long they run

- Nobody recorded the hours of work on any tool. The repository shows when each arrived: a first runner was there on 17 October 2026 (`ppl_run_v3e.py` on 19 October), `text_overlap_v1.py` on 28 October, the monkey on 2 November, the gate in its present form on 7 November, `screen_text_v1.py` on 17 November, `case_scan_v3.py` on 30 November, and the small runner, the kits, and the standard on 22 December.
- Running times that were written down: the Prime Loader's test in Chromium took 57 minutes on 23 December 2026 (`verify/round136/README.md`). The 125 saved tests took about 5 minutes, eight at a time (round 138).

## Limits, and what is not done

- Both runners are simulations. Text widths are estimates, and times are counts of steps. Nothing here is evidence of what a real calculator does; the Virtual Calculator and a real HP Prime have their own columns in the results, filled in only from a run there.
- The small runner does not run the CAS or MicroPython. CipherLab's tests use stand-ins for both.
- One fault of the first runner was found by the programs and mended in round 138: `POS` on a list, which it treated as a string (it answered 17 for `POS({2,4,7,8,12,30,45,50},5)`, where the calculator answers 0). The mend began with a probe program on the Virtual Calculator: 18 calls of `POS`, each answer written to a note (`verify/round138/probe/`). `POS` takes a list only; a string, a vector, or a matrix is an error there, and a string never equals a number. A saved test holds the runner to the 18 answers (`verify/standard/tests/test_RunnerPOS.py`).
- Two faults of the gate were found the same day, by running it twelve at a time. Every run wrote the same small file in the temp folder, and a checker that read it while another run was writing it stopped with an error; the gate found no error code in what the checker had printed and said "tally: clean". And on Windows the checker stopped by itself in three programs, at the first finding that quotes a character the console cannot print (a √ or a ₀), with the same result: the gate counted what came before. Neither hid a hard error in any program of today, but either could have. Each run now has a file of its own, a tool that stops is "DID NOT RUN" and fails the gate, and the tools print UTF-8 (`verify/round138/gate_race.py` and `verify/round138/gate_fleet_output.txt`). The lesson is the one of the first runner: a tool that says nothing must not count as a tool that found nothing.
- The scripts that press the keys of the Virtual Calculator on Roger's PC and film its screen are in the author's working folder, not in this repository. `tools/vc_cloud_v2/` is the one for a cloud workspace.
- The reading and the testing were done by an AI assistant. A person has not checked the results line by line.
