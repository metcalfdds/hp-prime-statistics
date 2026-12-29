# JuryLab beta ver04: how it was made and checked (26 December 2026)

Beta ver04 is beta ver03 with 15 texts corrected after ChatGPT's source audit. What they are, and what has not been run: [the change note](../../docs/changes/JuryLab_beta_ver04_CHANGES.md).

| File | What it is |
|---|---|
| `source_corrections.json` | the 15 corrections: the words before, the audit's words, the words used, and what each was held against |
| `JuryLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program, with beta ver03's repairs and the corrections in them |
| `make_jurylab.py` | writes `candidates/JuryLab_beta_ver04.txt` from them; `--check` compares. Never edit the program by hand. |
| `only_words.py`, `only_words_output.txt` | holds beta ver04 against beta ver03: every line of code, and 400 random sessions run in both |
| `source_facts.json` | what was taken from each opinion, and how much of it was read |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `screens_simulation.png`, `help_simulation.png` | the changed pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | 9 steps for the Virtual Calculator: the changed pages, and the places where an earlier version stopped. **Done on 28 December 2026 on Roger's PC: 9 of 9 as listed.** The pictures are in `vc/`. |
| `gate_output_with_kit.txt`, `monkey_output.txt` | from 28 December 2026, on Roger's PC: the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions (no failure) |

Run the checks again. They need only Python (each takes about two minutes, and they can run side by side):

```
python3 verify/jurylab_ver04/make_jurylab.py --check
python3 verify/standard/tests/test_JuryLab.py
python3 verify/verify_JuryLab_beta_ver04.py
python3 verify/jurylab_ver04/only_words.py
```

**Run on 28 December 2026, on Roger's PC:** the gate and the monkey test (`gate_output_with_kit.txt`, `monkey_output.txt`). With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"):

```
python3 ppl_gate_v1e.py JuryLab_beta_ver04.txt
python3 tools/monkey_v1b.py candidates/JuryLab_beta_ver04.txt "JuryLab()" --runs 1000 --lists --writes JB_VALS
```
