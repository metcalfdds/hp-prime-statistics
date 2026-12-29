# EyewitnessLab beta ver02: how it was made and checked (25 December 2026)

Beta ver02 is beta ver01 with the wording that ChatGPT edited. What changed: [its change note](../../docs/changes/EyewitnessLab_beta_ver02_CHANGES.md). What the program does, and its sources: [the note of beta ver01](../../docs/changes/EyewitnessLab_beta_ver01_CHANGES.md).

**Beta ver03 has taken its place** ([`verify/eyewitnesslab_ver03/`](../eyewitnesslab_ver03/README.md)). `EyewitnessLab_beta_ver02.txt` and its checked file have moved, unchanged, from `candidates/` to this folder.

| File | What it is |
|---|---|
| `EyewitnessLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, the words of Help and the quiz, and the helpers taken from PhotoGramLab |
| `studies.json` | the counts of the three studies, with where each was read |
| `make_eyewitnesslab.py` | writes `candidates/EyewitnessLab_beta_ver02.txt` from them, with 11 small routines taken from MatchLab's template; `--check` compares. Never edit the program by hand. |
| `source_facts.json` | what was taken from each source, and how much of it was read |
| `only_words.py`, `only_words_output.txt` | compares beta ver02 with beta ver01: the code without its texts, and the same 30 random students on both |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate, all five steps, and the name checks |
| `monkey_output.txt` | the monkey test: 1,000 random sessions, no failure |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | 15 steps on the Virtual Calculator, and what each one showed |
| `vc/` | the pictures of those steps, nine on a sheet, and the steps themselves; `verify/court_vc/tour.py` plays them |

Run the checks again. They need only Python (about 40 seconds):

```
python3 verify/eyewitnesslab_ver02/make_eyewitnesslab.py --check
python3 verify/eyewitnesslab_ver02/only_words.py
python3 verify/standard/tests/test_EyewitnessLab.py
python3 verify/verify_EyewitnessLab_beta_ver02.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 ppl_gate_v1e.py EyewitnessLab_beta_ver02.txt
python3 tools/monkey_v1b.py candidates/EyewitnessLab_beta_ver02.txt "EyewitnessLab()" --runs 1000 --lists --writes EY_VALS
```
