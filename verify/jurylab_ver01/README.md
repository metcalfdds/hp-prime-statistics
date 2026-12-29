# JuryLab beta ver01: how it was made and checked (25 December 2026)

`verify_JuryLab_beta_ver01.py` ends with one failure now, D1, as it should: this version has the same fault that stopped beta ver02 on the Virtual Calculator ([beta ver03's note](../../docs/changes/JuryLab_beta_ver03_CHANGES.md)).

**Beta ver02 has taken its place** ([`verify/jurylab_ver02/`](../jurylab_ver02/)). `JuryLab_beta_ver01.txt` moved here from `candidates/`, unchanged. The steps for the Virtual Calculator are now beta ver02's.

What the program does, its sources and what has not been run: [the change note](../../docs/changes/JuryLab_beta_ver01_CHANGES.md).

| File | What it is |
|---|---|
| `JuryLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, the words of Help, the cases and the quiz, and the helpers taken from PhotoGramLab |
| `make_jurylab.py` | writes `JuryLab_beta_ver01.txt` from them; `--check` compares. Never edit the program by hand. |
| `source_facts.json` | what was taken from each opinion, and how much of it was read |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate and the name checks. Two of the gate's five steps have not been run: they need hp-prime-kit. |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | 15 steps for the Virtual Calculator. **Not done yet.** |

Run the checks again. They need only Python (about a minute). The four-point standard's test now tests beta ver02:

```
python3 verify/jurylab_ver01/make_jurylab.py --check
python3 verify/verify_JuryLab_beta_ver01.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 ppl_gate_v1e.py JuryLab_beta_ver01.txt
python3 tools/monkey_v1b.py verify/jurylab_ver01/JuryLab_beta_ver01.txt "JuryLab()" --runs 1000 --lists --writes JB_VALS
```
