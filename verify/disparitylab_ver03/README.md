# DisparityLab beta ver03: how it was made and checked (26 December 2026)

What changed since beta ver02: [the change note](../../docs/changes/DisparityLab_beta_ver03_CHANGES.md). What the program teaches, and its choices: [the note of beta ver01](../../docs/changes/DisparityLab_beta_ver01_CHANGES.md).

| File | What it is |
|---|---|
| `DisparityLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines; the words of Help, the examples and the quiz; and the helpers taken from PhotoGramLab |
| `make_disparitylab.py` | writes `candidates/DisparityLab_beta_ver03.txt` from them; `--check` compares. Never edit the program by hand. |
| `source_corrections.json` | the ten corrected texts, old and new |
| `only_words.py`, `only_words_output.txt` | shows that beta ver03 differs from beta ver02 in those texts only |
| `source_facts.json` | the sources, with the corrections and what was found about the EEOC's rule |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate and the name checks. Two of the gate's five steps have not been run on this version: they need hp-prime-kit. (They were on 28 December 2026: `gate_output_with_kit.txt`.) |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `calculator_check.md`, `vc/tour_steps.txt` | the steps for the Virtual Calculator. **Done on 28 December 2026 on Roger's PC: 10 of 10 as listed.** The pictures are in `vc/`. |
| `gate_output_with_kit.txt`, `monkey_output.txt` | from 28 December 2026, on Roger's PC: the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions (no failure) |

Run the checks again. They need only Python (each takes about half a minute, and they can run side by side):

```
python3 verify/disparitylab_ver03/make_disparitylab.py --check
python3 verify/disparitylab_ver03/only_words.py
python3 verify/standard/tests/test_DisparityLab.py
python3 verify/verify_DisparityLab_beta_ver03.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 ppl_gate_v1e.py DisparityLab_beta_ver03.txt
python3 tools/monkey_v1b.py candidates/DisparityLab_beta_ver03.txt "DisparityLab()" --runs 1000 --lists --writes DY_VALS
```
