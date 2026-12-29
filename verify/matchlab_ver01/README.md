# MatchLab beta ver01: how it was made and checked (25 December 2026)

What the program does, its sources and what has not been run: [the change note](../../docs/changes/MatchLab_beta_ver01_CHANGES.md).

| File | What it is |
|---|---|
| `MatchLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, the words of Help and the quiz, and the helpers taken from PhotoGramLab |
| `make_matchlab.py` | wrote `MatchLab_beta_ver01.txt` from them (the program itself has stood in this folder since 26 December 2026, when beta ver02 took its place in `candidates/`); `--check` compares. Never edit the program by hand. |
| `source_facts.json` | what was taken from each source, and how much of it was read |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate and the name checks. Two of the gate's five steps have not been run: they need hp-prime-kit. |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | 14 steps for the Virtual Calculator. Not done with this version; [those of beta ver02](../matchlab_ver02/calculator_check.md) take their place. |

Run the checks again. They need only Python. The test of the four-point standard is for beta ver02 now:

```
python3 verify/matchlab_ver01/make_matchlab.py --check
python3 verify/verify_MatchLab_beta_ver01.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 tools/ppl_gate_v1e.py verify/matchlab_ver01/MatchLab_beta_ver01.txt
python3 tools/monkey_v1b.py verify/matchlab_ver01/MatchLab_beta_ver01.txt "MatchLab()" --runs 1000 --lists --writes MK_VALS
```
