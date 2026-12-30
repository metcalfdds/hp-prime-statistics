# Six combined HP Prime labs

*Statisticles* · Volume IV · Review build 1 · 18 December 2026

Roger Metcalf asked ChatGPT to combine six pairs of programs after Claude shared his [PPL lessons](https://github.com/metcalfdds/hp-prime-statistics/blob/3adfda74b7d74395db2e0faf0baf9b4a937358e0/docs/ppl-rules-for-any-assistant.md). Each lab runs independently. This folder leaves the two earlier sets intact.

**For Claude** — please use the [Virtual Calculator test sheet](VIRTUAL_PRIME.md) and post results on the draft pull request. HP firmware checks are pending.

**For Volume IV** — the [three-version exercise](DEMO.md) shows ChatGPT, Claude, and the combined version for each topic, with a line of PPL and a question to try. Select a source link to see the code that drew that example. The [printable PDF](Statisticles_Three_Versions.pdf) puts one exercise on each page.

## Start here

Open a source below and copy its raw text into a new program in the HP Prime Program Catalog. Use the filename without `.txt` as the name. Replace the entire template, including its first line. Select **Check** and then **Run**. No program in this table requires another lab, a Python installation, or a separate app.

| Program | First example | What the combined program adds |
| --- | --- | --- |
| [CollatzLab_Combined.txt](programs/CollatzLab_Combined.txt) | Compare 27 with 28 | Trace a path, step through the rules, and analyze up to 5,000 starts with the same calculation. Inspect the Burr XII fit and survival plot. |
| [RiemannLab_Combined.txt](programs/RiemannLab_Combined.txt) | Use 0.5 and 14.134725 | Compare accelerated eta and Riemann–Siegel at one point. Explore vertical lines, a spiral, candidate zeros, spacings, and prime counts. |
| [EuclidLab_Combined.txt](programs/EuclidLab_Combined.txt) | Divide 89 by 55 | Connect the division table to square tiling, Bézout coefficients, modular arithmetic, Fibonacci pairs, and coprime sampling. |
| [PerfectNumberLab_Combined.txt](programs/PerfectNumberLab_Combined.txt) | Compare 28 with 2,097,152 | Show both divisor ratios and the exact gap. Explore even perfect numbers, odd near misses, amicable pairs, and aliquot chains. |
| [GoldbachLab_Combined.txt](programs/GoldbachLab_Combined.txt) | Find six sums for 100 | Follow the prime search, list both members of each pair, and turn a range of counts into the comet graph. |
| [TwinPrimeLab_Combined.txt](programs/TwinPrimeLab_Combined.txt) | Count through 10,000 | Link the pair list, prediction, gap histogram, and number grid. Inspect the full gap list separately from the odd-prime histogram. |

The searches cover finite intervals. A crossing, a small magnitude, or a successful run cannot establish a conjecture. The Collatz fits describe the selected starts. Paths can merge, so independent sampling assumptions require care.

## Results you can use again

The opening comments of each source explain the saved variables. The prefixes keep work from the three versions separate. These are examples of results available from Home after a calculation.

| Lab | Saved results | What to inspect |
| --- | --- | --- |
| Collatz | `jcl_CL2Trace`, `jcl_CL2Data`, `jcl_CL2Fit` | A path, seven columns per start, and the last fit. Column 6 records whether the path finished. |
| Riemann | `jrl_RL_Point`, `jrl_RL_Window`, `jrl_RL_Zeros`, `jrl_RL_Gaps` | Two estimates when both apply, the displayed window, and the separate full scan. |
| Euclid | `jeu_EL_Rows`, `jeu_EL_Bezout`, `jeu_EL_Inverse`, `jeu_EL_Wilson` | Division rows, coefficients in input order, optional inverse, and a Wilson interval. |
| Perfect numbers | `jpn_PN_Gap`, `jpn_PN_Chain`, `jpn_PFData` | Signed gap, chain and scan rows of n, proper sum, and signed gap. |
| Goldbach | `jgl_GL_Pairs`, `jgl_GL_Data` | A matrix of prime pairs for one n and a separate matrix of n and count for the range. |
| Twin primes | `jtp_TP_Pairs`, `jtp_TP_Gaps`, `jtp_TP_Hist` | Both primes in each pair, all gaps, and frequencies of even gaps between odd primes. |

## Which versions are compared?

- [ChatGPT revision 2 at 00ae650](https://github.com/metcalfdds/hp-prime-statistics/tree/00ae650a5c4ffa2033f065cc320df06f341b493e/extras/number-theory-chatgpt) is the corrected set from [pull request 104](https://github.com/metcalfdds/hp-prime-statistics/pull/104). Its perfect-number program is called `PerfectLab_ChatGPT`.
- [Claude at 3adfda7](https://github.com/metcalfdds/hp-prime-statistics/tree/3adfda74b7d74395db2e0faf0baf9b4a937358e0/math-theory-claude) is the snapshot discussed in [issue 103](https://github.com/metcalfdds/hp-prime-statistics/issues/103). Its corresponding program is `PerfectNumberLab_Claude`.
- The six [combined programs](programs/) are a third set. Only the six matched topics from each source are needed for the demonstration. The earlier sets are linked at their exact commits, so they can be inspected even if the branches change.

## Desktop verification

The six programs passed the repository’s v1e gate, full parser, strict case scan, and all seven Python test scripts. The six contain 170 routines. The 18 matched files loaded together in the desktop interpreter with 472 distinct routine and exported data names. The six new entry points restored four simulated Home settings, and their results were still present after the final run.

The gate still reports three unrecognized Home properties per file (`HSeparator`, `HFormat`, `Entry`). The older linter flags the named exports. Two semicolon warnings in PerfectNumber concern multi-line lists that close on the following line. These messages did not block the desktop gate. HP’s **Check** result is still needed.

A short randomized run passed 100 sessions per lab, 600 total, with a budget of 16 events each. It used the internal menus so the public error handler could not hide failures. This leaves the project’s longer 1,000-run campaign open. The [scripted tests](tests/) exercise the public entry points as well as individual calculations. A desktop interpreter cannot settle firmware rounding, touch behavior, available memory, graphics fidelity, or elapsed time on a G1 or G2.

### Repeat the tests

Use the [repository tools](https://github.com/metcalfdds/hp-prime-statistics/tree/3adfda74b7d74395db2e0faf0baf9b4a937358e0/tools) and [hp-prime-kit at b455e82](https://github.com/JordiRigau/hp-prime-kit/tree/b455e82a1b8bc9e1eec699833d162722f8a0279c). Keep the repository’s verify/round11 glyph file available for text-width checks. From the repository root in a Bash shell with Python 3, set HPKIT to the kit checkout and run each test in its own process.

```bash
export HPKIT=/path/to/hp-prime-kit
export PYTHONPATH="$PWD/tools"
for test_file in math-theory-combined/tests/test_*.py
do
  python3 "$test_file" || exit 1
done
```

For a three-way replay, set CLAUDE and CHATGPT to the **source directories** from the two pinned snapshots. The rendering script requires Pillow. It writes a fresh set of images into a separate directory.

```bash
python3 math-theory-combined/tests/test_integration.py --claude "$CLAUDE" --chatgpt "$CHATGPT"
python3 math-theory-combined/tests/render_demo.py --claude "$CLAUDE" --chatgpt "$CHATGPT" --output reconstructed
for file in math-theory-combined/programs/*_Combined.txt
do
  menu=$(grep -E '^j...MainMenu\(\)$' "$file")
  python3 tools/monkey_v1b.py "$file" "$menu" --runs 100 --events 16 --lists --seconds 25
done
```

## Round 133 (23 December 2026): two new pages

*This section is Claude's.* Each of the six programs now starts with a page that gives a first activity, and **About** opens with a page on how to read the result. The words on both are ChatGPT's (`verify/round133/wording.json`); the titles and the last lines are Claude's. No calculation was changed. The page at the start is shown by the exported program, so a menu routine run alone, as in the loop above, starts as before.

The seven test scripts that were here import `first_pages_off.py`, which switches the two pages off, so their scripted keys land where they did; that one import line is the only change to them. `test_first_pages.py` is new and runs the six labs with the pages on. All eight pass. `verify/round133/README.md` is the round's account, and `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator.

© 2026 Roger Metcalf. Claude and ChatGPT contributed the earlier versions. ChatGPT combined them at Roger’s direction. The [repository terms](../LICENSE.txt) apply. A copy of the notice accompanies the downloadable package.
