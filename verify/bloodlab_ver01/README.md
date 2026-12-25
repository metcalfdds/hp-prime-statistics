# BloodLab beta ver01: how it was made and checked (24 December 2026)

What the program does, its sources and what has not been run: [the change note](../../docs/changes/BloodLab_beta_ver01_CHANGES.md). The folder has no round number, because two rounds were open in other sessions on the same day.

| File | What it is |
|---|---|
| `BloodLab_template.txt`, `help_text.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, its help pages, and the helpers taken from PhotoGramLab |
| `make_bloodlab.py` | wrote `BloodLab_beta_ver01.txt` from them (the program itself has stood in this folder since 25 December 2026, when beta ver02 took its place in `candidates/`); `--check` compares. Never edit the program by hand. |
| `source_facts.json` | the facts taken from each source, and how much of it was read |
| `check.R`, `check_R_output.txt`, `ref_BloodLab.csv` | the math in R: 416 marks, and simulations of the margin |
| `gate_output.txt` | the gate and the name checks |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | the 16 steps on the Virtual Calculator, and what each one showed (24 December 2026) |

Run the checks again:

```
python3 verify/bloodlab_ver01/make_bloodlab.py --check
python3 verify/verify_BloodLab_beta_ver01.py
python3 tools/monkey_v1b.py verify/bloodlab_ver01/BloodLab_beta_ver01.txt "BloodLab()" --runs 1000 --lists --writes BL_VALS
```
