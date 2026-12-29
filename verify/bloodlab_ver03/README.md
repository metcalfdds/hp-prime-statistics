# BloodLab beta ver03: how it was made and checked (25 December 2026)

Beta ver03 is beta ver02 with four Help pages and the source notes changed. What changed, and what has not been run: [the change note](../../docs/changes/BloodLab_beta_ver03_CHANGES.md).

| File | What it is |
|---|---|
| `BloodLab_template.txt`, `help_text.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, its help pages, and the helpers taken from PhotoGramLab |
| `make_bloodlab.py` | writes `candidates/BloodLab_beta_ver03.txt` from them; `--check` compares. Never edit the program by hand. |
| `only_words.py` | compares the code of ver03 with that of ver01 and ver02, with every text taken out: nothing but words may differ |
| `source_facts.json` | the facts taken from each source, and how much of it was read; and what ChatGPT's check of 25 December 2026 said about each |
| `check.R`, `check_R_output.txt`, `ref_BloodLab.csv` | the math in R: 416 marks, and simulations of the margin (as in ver01, run again) |
| `gate_output.txt` | the gate and the name checks |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | the 16 steps for the Virtual Calculator with the new words. **Done on 28 December 2026 on Roger's PC: 16 of 16 as listed.** The pictures are in `vc/`. |
| `gate_output_with_kit.txt`, `monkey_output.txt` | from 28 December 2026, on Roger's PC: the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions (no failure) |

Run the checks again:

```
python3 verify/bloodlab_ver03/make_bloodlab.py --check
python3 verify/bloodlab_ver03/only_words.py
python3 verify/verify_BloodLab_beta_ver03.py
python3 verify/standard/tests/test_BloodLab.py
python3 tools/monkey_v1b.py candidates/BloodLab_beta_ver03.txt "BloodLab()" --runs 1000 --lists --writes BL_VALS
```
