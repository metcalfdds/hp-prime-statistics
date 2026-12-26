# DisparityLab beta ver01: how it was made and checked (25 December 2026)

**There is a newer version, [beta ver02](../disparitylab_ver02/README.md), with ChatGPT's wording.** The program of this version is now in this folder, and nothing in it changed. The standard test now runs on beta ver02; `standard_test_output.txt` here is what it said of this version.

What the program does, its sources and what has not been run: [the change note](../../docs/changes/DisparityLab_beta_ver01_CHANGES.md).

| File | What it is |
|---|---|
| `DisparityLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines; the words of Help, the examples and the quiz; and the helpers taken from PhotoGramLab |
| `make_disparitylab.py` | wrote `DisparityLab_beta_ver01.txt` from them; `--check` compares. Never edit the program by hand. |
| `source_facts.json` | what was taken from each source, and how much of it was read |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate and the name checks. Two of the gate's five steps have not been run: they need hp-prime-kit. |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | 14 steps for the Virtual Calculator. **Not done, and not needed now:** the steps for beta ver02 take their place. |

Run the checks again. They need only Python (about half a minute):

```
python3 verify/disparitylab_ver01/make_disparitylab.py --check
python3 verify/verify_DisparityLab_beta_ver01.py
```
