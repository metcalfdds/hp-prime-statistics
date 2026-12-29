# BetaDistLab beta ver02: how it was made and checked (25 December 2026)

Beta ver02 is beta ver01 with other words. What changed, and what has not been run: [the change note](../../docs/changes/BetaDistLab_beta_ver02_CHANGES.md).

| File | What it is |
|---|---|
| `approved_wording.txt` | ChatGPT's wording from the shared log, as a table: the line of beta ver01, a tab, and the text |
| `make_betadistlab_ver02.py` | writes `candidates/BetaDistLab_beta_ver02.txt` from beta ver01 and that table; `--check` compares. Never edit the program by hand. |
| `only_words.py` | compares the code of ver01 and ver02 with every text taken out: nothing but words may differ |
| `gate_output.txt` | the gate, the case scan, the names of all programs, and the scan of screen texts |
| `widest_lines.py`, `widest_lines_output.txt` | round 140's script on the new words: the longest numbers that the forms take, on every page |
| `make_wording.py`, `screen_wording.md` | every text of every page, menu, form and message box as one file |
| `make_checked_zip.py` | packs the file that the Virtual Calculator wrote back after Check |
| `vc_tour.py`, `vc/tour_steps.txt`, `vc/ZData.txt` | the tour of the Virtual Calculator: the script that plays the steps, the steps, and the small program that fills the lists |
| `calculator_check.md`, `vc/` | what the Virtual Calculator showed, with the pictures |

The verify script is `../verify_BetaDistLab_beta_ver02.py`, with its saved output beside it; the monkey test's output is `../monkey_BetaDistLab_beta_ver02_output.txt`; the four-point standard's test is `../standard/tests/test_BetaDistLab.py`. The facts from the sources, the prototype in 12 digits and the test of the decimals on the page Math belong to the math, which did not change: they are in [round 140](../round140/README.md).

Run the checks again:

```
python3 verify/betadistlab_ver02/make_betadistlab_ver02.py --check
python3 verify/betadistlab_ver02/only_words.py
python3 verify/verify_BetaDistLab_beta_ver02.py
python3 verify/standard/tests/test_BetaDistLab.py
python3 verify/betadistlab_ver02/widest_lines.py
python3 tools/monkey_v1b.py candidates/BetaDistLab_beta_ver02.txt "BetaDistLab()" --runs 1000 --lists --writes BD_VALS
```

## What this version taught

- **A page with a new number of lines needs new places.** Two more lines on the opening page moved nine others. The words were approved without the warning, so the page was measured again with it.
- **A sentence that names the evidence has to follow it.** Help 11 said what beta ver01 had been through. A reader of beta ver02 wants to know about beta ver02.
- **The tour's player belongs in the repository.** Round 140 kept its steps and not the script that played them, so it was written again here, with steps that anyone can read.
