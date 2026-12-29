# BloodLab beta ver02: how it was made and checked (25 December 2026)

Beta ver02 is beta ver01 with other words. What changed, and what has not been run: [the change note](../../docs/changes/BloodLab_beta_ver02_CHANGES.md).

| File | What it is |
|---|---|
| `BloodLab_template.txt`, `help_text.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, its help pages, and the helpers taken from PhotoGramLab |
| `make_bloodlab.py` | wrote `BloodLab_beta_ver02.txt` from them (the program itself has stood in this folder since beta ver03 took its place in `candidates/`, on 25 December 2026); `--check` compares. Never edit the program by hand. |
| `only_words.py` | compares the code of ver01 and ver02 with every text taken out: nothing but words may differ |
| `source_facts.json` | the facts taken from each source, and how much of it was read (as in ver01) |
| `check.R`, `check_R_output.txt`, `ref_BloodLab.csv` | the math in R: 416 marks, and simulations of the margin (as in ver01, run again) |
| `gate_output.txt` | the gate and the name checks |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | the 16 steps for the Virtual Calculator with the new words. Not done with this version; [those of beta ver03](../bloodlab_ver03/calculator_check.md) take their place. |

Run the checks again:

```
python3 verify/bloodlab_ver02/make_bloodlab.py --check
python3 verify/bloodlab_ver02/only_words.py
python3 verify/verify_BloodLab_beta_ver02.py
python3 tools/monkey_v1b.py verify/bloodlab_ver02/BloodLab_beta_ver02.txt "BloodLab()" --runs 1000 --lists --writes BL_VALS
```
