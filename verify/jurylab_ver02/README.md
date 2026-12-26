# JuryLab beta ver02: how it was made and checked (25 December 2026)

What changed and what has not been run: [the change note](../../docs/changes/JuryLab_beta_ver02_CHANGES.md). Beta ver01 is in [`verify/jurylab_ver01/`](../jurylab_ver01/), with its own parts and records. Its program file is unchanged.

**Beta ver03 has taken its place** ([`verify/jurylab_ver03/`](../jurylab_ver03/README.md)), because the Virtual Calculator stopped this version with an error. `JuryLab_beta_ver02.txt` moved here from `candidates/`, unchanged.

| File | What it is |
|---|---|
| `chatgpt_wording.json` | JuryLab's 130 replacements, as ChatGPT released them in the shared log on 25 December 2026 |
| `apply_wording.py` | puts them into beta ver01's two input files, each at the line and string that the list names |
| `JuryLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: beta ver01's with the new words, the new label, and in the template the two repairs of the page of deals |
| `make_jurylab.py` | writes `JuryLab_beta_ver02.txt` from them; `--check` compares. Never edit the program by hand. |
| `only_words.py`, `only_words_output.txt` | holds beta ver02 against beta ver01: the input files, every line of code, and 400 random sessions run in both |
| `source_facts.json` | what was taken from each opinion, and how much of it was read |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate and the name checks. Two of the gate's five steps have not been run: they need hp-prime-kit. |
| `screens_simulation.png` | nine pages, drawn by the simulation and not by a calculator |
| `bars_before_after.png` | the page of deals for 300 people at 0.1% with a count of 300, in beta ver01 (left) and beta ver02 (right), from the same simulation |
| `calculator_check.md` | the 16 steps; the calculator stopped this version before they were played |
| `vc/stopped.png` | the first page after 15 presses of Down, and the error after 16 |

Run the checks again. They need only Python (each takes about a minute, and they can run side by side). The four-point standard's test now tests beta ver03:

```
python3 verify/jurylab_ver02/make_jurylab.py --check
python3 verify/verify_JuryLab_beta_ver02.py
python3 verify/jurylab_ver02/only_words.py
```

`verify_JuryLab_beta_ver02.py` ends with one failure now, D1, as it should: the runner knows since beta ver03 that `ROUND` takes at most 12 decimals.

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 ppl_gate_v1e.py JuryLab_beta_ver02.txt
python3 tools/monkey_v1b.py verify/jurylab_ver02/JuryLab_beta_ver02.txt "JuryLab()" --runs 1000 --lists --writes JB_VALS
```
