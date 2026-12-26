# DamagesLab beta ver01: how it was made and checked (25 December 2026)

**Beta ver02 has taken its place in `candidates/`. `DamagesLab_beta_ver01.txt` has moved, unchanged, to this folder, and the scripts look for it here.** `test_DamagesLab.py` now tests beta ver02; `standard_test_output.txt` is how it ended on this version.

What the program does, its sources and what has not been run: [the change note](../../docs/changes/DamagesLab_beta_ver01_CHANGES.md).

| File | What it is |
|---|---|
| `DamagesLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, the words of Help and the quiz, and the helpers taken from PhotoGramLab |
| `make_damageslab.py` | wrote `DamagesLab_beta_ver01.txt` from them; `--check` compares. Never edit the program by hand. |
| `source_facts.json` | what was taken from each source, and how much of it was read |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate and the name checks. Two of the gate's five steps have not been run: they need hp-prime-kit. |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | 15 steps for the Virtual Calculator. **Not done, and no longer needed: use the steps of beta ver02.** |

Run the checks again. They need only Python (less than a minute):

```
python3 verify/damageslab_ver01/make_damageslab.py --check
python3 verify/verify_DamagesLab_beta_ver01.py
```
