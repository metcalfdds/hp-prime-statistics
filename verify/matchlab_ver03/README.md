# MatchLab beta ver03: how it was made and checked (26 December 2026)

Beta ver03 is beta ver02 with five paragraphs of Help corrected, from ChatGPT's audit of the sources. What changed, and what has not been run: [the change note](../../docs/changes/MatchLab_beta_ver03_CHANGES.md).

| File | What it is |
|---|---|
| `MatchLab_template.txt`, `words.py`, `helpers_PhotoGramLab_beta_ver02.txt` | the parts of the program: its routines, the words of Help and the quiz, and the helpers taken from PhotoGramLab |
| `corrections_chatgpt.json` | the audit's five corrections: the old words, the audit's, and what this version has |
| `make_matchlab.py` | writes `candidates/MatchLab_beta_ver03.txt` from the parts; `--check` compares. Never edit the program by hand. |
| `only_words.py` | compares the code with that of beta ver02: no line may differ, and outside Help no text but the version |
| `source_facts.json` | what was taken from each source, how much of it was read, and what the model assumes |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt` | the gate and the name checks. Two of the gate's five steps need hp-prime-kit and have not been run on this version. (They were on 28 December 2026: `gate_output_with_kit.txt`.) |
| `help_before_after.png` | Help pages 6, 7 and 9 of beta ver02 (above) and beta ver03 (below), drawn by the simulation and not by a calculator |
| `calculator_check.md`, `vc/tour_steps.txt` | six steps for the Virtual Calculator, for `verify/court_vc/tour.py`. **Done on 28 December 2026 on Roger's PC: 6 of 6 as listed.** The pictures are in `vc/`. |
| `gate_output_with_kit.txt`, `monkey_output.txt` | from 28 December 2026, on Roger's PC: the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions (no failure) |

Run the checks again. They need only Python:

```
python3 verify/matchlab_ver03/make_matchlab.py --check
python3 verify/matchlab_ver03/only_words.py
python3 verify/standard/tests/test_MatchLab.py
python3 verify/verify_MatchLab_beta_ver03.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"), also run the whole gate and the monkey test:

```
python3 tools/ppl_gate_v1e.py candidates/MatchLab_beta_ver03.txt
python3 tools/monkey_v1b.py candidates/MatchLab_beta_ver03.txt "MatchLab()" --runs 1000 --lists --writes MK_VALS
```
