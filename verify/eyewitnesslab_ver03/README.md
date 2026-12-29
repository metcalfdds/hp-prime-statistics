# EyewitnessLab beta ver03: how it was made and checked (26 December 2026)

Beta ver03 is beta ver02 with ChatGPT's source corrections. What changed, and what has not been run: [its change note](../../docs/changes/EyewitnessLab_beta_ver03_CHANGES.md). What the program does: [the note of beta ver01](../../docs/changes/EyewitnessLab_beta_ver01_CHANGES.md).

| File | What it is |
|---|---|
| `EyewitnessLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, the words of Help and the quiz, and the helpers taken from PhotoGramLab |
| `studies.json` | the counts of the three studies, the range of each study's lowest group, and where each was read |
| `make_eyewitnesslab.py` | writes `candidates/EyewitnessLab_beta_ver03.txt` from them, with 11 small routines taken from MatchLab's template; `--check` compares. Never edit the program by hand. |
| `source_facts.json` | what was taken from each source, and how much of it was read |
| `only_label.py`, `only_label_output.txt` | compares beta ver03 with beta ver02: the code without its texts, and the same 30 random students on both |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate and the name checks. Two of the gate's five steps have not been run on this version: they need hp-prime-kit. (They were on 28 December 2026: `gate_output_with_kit.txt`.) |
| `screens_simulation.png` | nine changed pages, drawn by the simulation and not by a calculator |
| `calculator_check.md`, `vc/tour_steps.txt` | the Virtual Calculator steps for what changed. **Done on 28 December 2026 on Roger's PC: 9 of 9 as listed.** The pictures are in `vc/`. |
| `gate_output_with_kit.txt`, `monkey_output.txt` | from 28 December 2026, on Roger's PC: the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions (no failure) |

Run the checks again. They need only Python (about 40 seconds):

```
python3 verify/eyewitnesslab_ver03/make_eyewitnesslab.py --check
python3 verify/eyewitnesslab_ver03/only_label.py
python3 verify/standard/tests/test_EyewitnessLab.py
python3 verify/verify_EyewitnessLab_beta_ver03.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 tools/ppl_gate_v1e.py EyewitnessLab_beta_ver03.txt
python3 tools/monkey_v1b.py candidates/EyewitnessLab_beta_ver03.txt "EyewitnessLab()" --runs 1000 --lists --writes EY_VALS
```
