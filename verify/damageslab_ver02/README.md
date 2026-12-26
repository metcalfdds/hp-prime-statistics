# DamagesLab beta ver02: how it was made and checked (26 December 2026)

**Beta ver03 has taken its place in `candidates/`. `DamagesLab_beta_ver02.txt` and its checked file have moved, unchanged, to this folder, and the scripts look for them here.** `test_DamagesLab.py` now tests beta ver03; `standard_test_output.txt` is how it ended on this version.

What the program does, its sources and what has not been run: [the change note](../../docs/changes/DamagesLab_beta_ver02_CHANGES.md).

| File | What it is |
|---|---|
| `DamagesLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, the words of Help and the quiz, and the helpers taken from PhotoGramLab |
| `make_damageslab.py` | wrote `DamagesLab_beta_ver02.txt` from them; `--check` compares. Never edit the program by hand. |
| `old_and_new.py`, `old_and_new_output.txt` | gives beta ver01 and beta ver02 the same keys and numbers, and compares what they work out, draw, score and keep |
| `source_facts.json` | what was taken from each source, and how much of it was read |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate, all five steps, and the name checks |
| `monkey_output.txt` | the monkey test: 1,000 random sessions, no failure |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | 16 steps on the Virtual Calculator, and what each one showed |
| `vc/` | the pictures of those steps, nine on a sheet, and the steps themselves; `verify/court_vc/tour.py` plays them |

Run the checks again. They need only Python (less than a minute):

```
python3 verify/damageslab_ver02/make_damageslab.py --check
python3 verify/damageslab_ver02/old_and_new.py
python3 verify/verify_DamagesLab_beta_ver02.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 ppl_gate_v1e.py DamagesLab_beta_ver02.txt
python3 tools/monkey_v1b.py verify/damageslab_ver02/DamagesLab_beta_ver02.txt "DamagesLab()" --runs 1000 --lists --writes DMG_VALS
```
