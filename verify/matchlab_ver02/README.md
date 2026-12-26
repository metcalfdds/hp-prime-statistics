# MatchLab beta ver02: how it was made and checked (26 December 2026)

Beta ver02 is beta ver01 with ChatGPT's wording. What changed, what was left out, and what has not been run: [the change note](../../docs/changes/MatchLab_beta_ver02_CHANGES.md).

| File | What it is |
|---|---|
| `MatchLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, the words of Help and the quiz, and the helpers taken from PhotoGramLab |
| `wording_chatgpt.json` | ChatGPT's 103 replacements, old and new, by line of beta ver01's parts, and whether this version has each |
| `make_matchlab.py` | wrote `MatchLab_beta_ver02.txt` from the parts (the program and its checked file have stood in this folder since 26 December 2026, when beta ver03 took their place in `candidates/`); `--check` compares. Never edit the program by hand. |
| `only_words.py` | compares the code of both versions with every text taken out: one line may differ, and it is named there |
| `source_facts.json` | what was taken from each source, and how much of it was read |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate, all five steps, and the name checks |
| `monkey_output.txt` | the monkey test: 1,000 random sessions, no failure |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator. The same nine of beta ver01 are in its folder. |
| `calculator_check.md` | 14 steps on the Virtual Calculator, and what each one showed |
| `vc/` | the pictures of those steps, nine on a sheet, and the steps themselves; `verify/court_vc/tour.py` plays them |

Run the checks again. They need only Python. The test of the four-point standard is for beta ver03 now:

```
python3 verify/matchlab_ver02/make_matchlab.py --check
python3 verify/matchlab_ver02/only_words.py
python3 verify/verify_MatchLab_beta_ver02.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 tools/ppl_gate_v1e.py verify/matchlab_ver02/MatchLab_beta_ver02.txt
python3 tools/monkey_v1b.py verify/matchlab_ver02/MatchLab_beta_ver02.txt "MatchLab()" --runs 1000 --lists --writes MK_VALS
```
