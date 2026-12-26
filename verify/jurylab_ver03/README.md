# JuryLab beta ver03: how it was made and checked (25 and 26 December 2026)

**Beta ver04 has taken its place** ([`../jurylab_ver04/`](../jurylab_ver04/README.md)). `JuryLab_beta_ver03.txt` and its checked calculator file moved here from `candidates/`, unchanged.

Beta ver03 is beta ver02 with one repair and a few words. What they are, and what has not been run: [the change note](../../docs/changes/JuryLab_beta_ver03_CHANGES.md). The parts of the program, ChatGPT's wording and the sources are in [`../jurylab_ver02/`](../jurylab_ver02/README.md).

| File | What it is |
|---|---|
| `make_jurylab_ver03.py` | writes `JuryLab_beta_ver03.txt`: it builds beta ver02 and changes eleven places in it; `--check` compares. Never edit the program by hand. |
| `standard_test_output.txt`, `verify_output.txt` | the two saved tests as they ended on this version |
| `gate_output.txt`, `monkey_output.txt` | the gate, all five steps, with the name checks; and 1,000 random sessions |
| `calculator_check.md` | the Virtual Calculator: 16 steps and one more, and what each one showed |
| `vc/` | the pictures of those steps, nine on a sheet, and the steps themselves; `verify/court_vc/tour.py` plays them |

Run the checks again. They need only Python. The four-point standard's test now tests beta ver04:

```
python3 verify/jurylab_ver03/make_jurylab_ver03.py --check
python3 verify/verify_JuryLab_beta_ver03.py
```

With hp-prime-kit in place (`CLAUDE.md`, "Setting up a fresh session"):

```
python3 ppl_gate_v1e.py JuryLab_beta_ver03.txt
python3 tools/monkey_v1b.py verify/jurylab_ver03/JuryLab_beta_ver03.txt "JuryLab()" --runs 1000 --lists --writes JB_VALS
```
