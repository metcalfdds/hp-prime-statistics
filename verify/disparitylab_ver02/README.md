# DisparityLab beta ver02: how it was made and checked (25 December 2026)

**Beta ver03 has taken its place** ([`verify/disparitylab_ver03/`](../disparitylab_ver03/README.md)), with ten texts corrected after a check of the sources. `DisparityLab_beta_ver02.txt` and its checked zip moved here from `candidates/`, unchanged. The four-point standard's test now tests beta ver03.

What changed since beta ver01: [the change note](../../docs/changes/DisparityLab_beta_ver02_CHANGES.md). What the program teaches, and its choices: [the note of beta ver01](../../docs/changes/DisparityLab_beta_ver01_CHANGES.md).

| File | What it is |
|---|---|
| `DisparityLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines; the words of Help, the examples and the quiz; and the helpers taken from PhotoGramLab |
| `make_disparitylab.py` | writes `DisparityLab_beta_ver02.txt` from them; `--check` compares. Never edit the program by hand. |
| `approved_wording.json` | ChatGPT's 138 replacements for this program, old and new, by line |
| `only_words.py`, `only_words_output.txt` | shows that beta ver02 differs from beta ver01 in its words only |
| `source_facts.json` | the sources of beta ver01, and what was found about the EEOC's rule since |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate, all five steps, and the name checks |
| `monkey_output.txt` | the monkey test: 1,000 random sessions, no failure |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md` | 14 steps on the Virtual Calculator, and what each one showed |
| `vc/` | the pictures of those steps, nine on a sheet, and the steps themselves; `verify/court_vc/tour.py` plays them |

Run the checks again. They need only Python (each takes about half a minute, and they can run side by side):

```
python3 verify/disparitylab_ver02/make_disparitylab.py --check
python3 verify/disparitylab_ver02/only_words.py
python3 verify/verify_DisparityLab_beta_ver02.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 ppl_gate_v1e.py DisparityLab_beta_ver02.txt
python3 tools/monkey_v1b.py verify/disparitylab_ver02/DisparityLab_beta_ver02.txt "DisparityLab()" --runs 1000 --lists --writes DY_VALS
```
