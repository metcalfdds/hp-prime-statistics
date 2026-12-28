# DamagesLab beta ver03: how it was made and checked (26 December 2026)

What the program does, its sources and what has not been run: [the change note](../../docs/changes/DamagesLab_beta_ver03_CHANGES.md).

| File | What it is |
|---|---|
| `DamagesLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, the words of Help and the quiz, and the helpers taken from PhotoGramLab |
| `make_damageslab.py` | writes `candidates/DamagesLab_beta_ver03.txt` from them; `--check` compares. Never edit the program by hand. |
| `old_and_new.py`, `old_and_new_output.txt` | gives beta ver02 and beta ver03 the same keys and numbers, and compares what they work out, draw, score and keep |
| `source_facts.json` | what was taken from each source, and how much of it was read |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate and the name checks. Two of the gate's five steps have not been run: they need hp-prime-kit. (They were on 28 December 2026: `gate_output_with_kit.txt`.) |
| `screens_simulation.png` | the three changed Help pages and the changed question, drawn by the simulation and not by a calculator |
| `calculator_check.md` | 16 steps for the Virtual Calculator. **Done on 28 December 2026 on Roger's PC: 16 of 16 as listed.** The pictures are in `vc/`. |
| `gate_output_with_kit.txt`, `monkey_output.txt` | from 28 December 2026, on Roger's PC: the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions (no failure) |
| `vc/changed_steps.txt`, `vc/tour_steps.txt` | the changed pages, and all 16 steps, for `verify/court_vc/tour.py` |

Run the checks again. They need only Python (less than a minute):

```
python3 verify/damageslab_ver03/make_damageslab.py --check
python3 verify/damageslab_ver03/old_and_new.py
python3 verify/standard/tests/test_DamagesLab.py
python3 verify/verify_DamagesLab_beta_ver03.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 ppl_gate_v1e.py DamagesLab_beta_ver03.txt
python3 tools/monkey_v1b.py candidates/DamagesLab_beta_ver03.txt "DamagesLab()" --runs 1000 --lists --writes DMG_VALS
```
