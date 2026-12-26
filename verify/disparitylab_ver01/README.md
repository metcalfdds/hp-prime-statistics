# DisparityLab beta ver01: how it was made and checked (25 December 2026)

What the program does, its sources and what has not been run: [the change note](../../docs/changes/DisparityLab_beta_ver01_CHANGES.md).

| File | What it is |
|---|---|
| `DisparityLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines; the words of Help, the examples and the quiz; and the helpers taken from PhotoGramLab |
| `make_disparitylab.py` | writes `candidates/DisparityLab_beta_ver01.txt` from them; `--check` compares. Never edit the program by hand. |
| `source_facts.json` | what was taken from each source, and how much of it was read |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate and the name checks. Two of the gate's five steps have not been run: they need hp-prime-kit. |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | 14 steps for the Virtual Calculator. **Not done yet.** |

Run the checks again. They need only Python (each takes about half a minute):

```
python3 verify/disparitylab_ver01/make_disparitylab.py --check
python3 verify/standard/tests/test_DisparityLab.py
python3 verify/verify_DisparityLab_beta_ver01.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 ppl_gate_v1e.py DisparityLab_beta_ver01.txt
python3 tools/monkey_v1b.py candidates/DisparityLab_beta_ver01.txt "DisparityLab()" --runs 1000 --lists --writes DY_VALS
```
