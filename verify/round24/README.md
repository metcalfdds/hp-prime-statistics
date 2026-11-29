# Round 24 (28 November 2026, night): the first candidate, OCLab beta ver01

**What Roger asked.** 18:17: "yes lets start working on these extra programs for our advanced section". 18:20, of the lower tail and the upper tail on a screen: "report both".

**What was done.** `candidates/OCLab_beta_ver01.txt`: operating characteristic (OC) curves and power curves for a test of a mean (z, or t by the noncentral t-distribution) and for a single sampling plan (one lot, or an endless process), one curve for each sample size, a marker to drag, every tail area side by side, the smallest n for a wanted power, and the smallest plan for two risks. [`docs/changes/OCLab_beta_ver01_CHANGES.md`](../../docs/changes/OCLab_beta_ver01_CHANGES.md) says what it is, what was read (HP's own OC programs in the HP-65 Stat Pac 2 and the HP-67/97 Stat Pac 1), how each number is made, and what to look at first on a calculator.

**Why it is in `candidates/` and not in `programs/`.** Everything in `programs/` goes to students the day it is merged: the starter pack is built from that folder, the Prime Loader from the pack, the Loader's test counts the programs, the deletes and the characters, and the book says 31. A candidate has not been on a G1 or a G2. So OCLab waits in `candidates/`, with everything a program of the fleet has and with its checked file beside it for whoever wants to try it, and nothing that a student gets has changed: `tools/current_check_v1.py` ends 0 failed, as before. `candidates/README.md` says how a candidate is taken in. (The first plan, told to Roger at 18:17, was to rebuild the pack and the Loader with each new program. Reading the Loader's test, 1,123 lines with the count of the programs in dozens of places, changed that: five programs are better taken in by one round than by five.)

## The records

| File | What it is |
| --- | --- |
| `../verify_OCLab_beta_ver01.py`, `..._output.txt` | 94 checks, 0 failed: static, arithmetic (SciPy, statsmodels, brute force, and the thirteen values that HP's manuals print), behaviour (every key, form, menu, Cancel and refusal), layout at measured glyph widths. |
| `../verify_OCLab_beta_ver01_sweep_output.txt` | `--sweep`: the noncentral t's three areas at every df from 1 to 9,999, three tail areas and six noncentralities each, against SciPy's `nct` (and QUADPACK where `nct` gives no number). |
| `../monkey_OCLab_beta_ver01_output.txt` | `tools/monkey_v1b.py candidates/OCLab_beta_ver01.txt "OCLab()" --runs 1000 --lists`: 1,000 OK. |
| `monkey_labels_OCLab.py`, `monkey_labels_OCLab_output.txt` | the labels under random use (what `tools/monkey_labels_v1.py` does for `programs/`): 300 runs, 2,177 different screens, 3,830 different texts, nothing overlapping and nothing cut. |
| `gate_OCLab_beta_ver01.txt` | the gate's lines: PASS. |
| `vc_OCLab.py`, `vc/` (45 captures), `vc_record.txt` | the Virtual Calculator: Check, and a tour of every page from the checked file, with a tap and a drag. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every number read from those screens (32 readings) beside SciPy's: 0 differ. |
| `make_checked_zip.py` | puts the checked file into `candidates/OCLab_beta_ver01_checked.zip`; it stops unless the file holds the source and a compiled block. |
| `make_ll_v7zzc.py` | Lessons Learned v7zzc from v7zzb, by exact replacements. |
| `make_docs_r24.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md` and `docs/test-status.md`, by exact replacements. |

## What went wrong on the way, and what it taught (Lessons Learned v7zzc has each)

1. **The first way of working out the t-test's power was wrong by 0.09 at 1 df.** Simpson's rule over S on ∫ Φ(δ − c·s) f(s) ds cannot see a step that falls from 1 to 0 inside one panel (c = 12.7 at 1 df). The program now uses two forms of the integral, each where it is smooth, with Gauss–Legendre nodes that it works out for itself.
2. **The hypergeometric walk stopped too early** and returned a tail of 1.5E−33 as nothing. It now walks on until it has reached c.
3. **A helper was spelled like the program**: `ocLab` beside `OCLab`. `tools/case_scan_v1.py` reports that; the gate does not run it.
4. **The reference failed.** SciPy's `nct` gave nan at a tenth of the grid, and the script's first draft skipped those points in silence. statsmodels' solver gave 6.1 where the answer is 8.
5. **Rows were 10 pixels apart**; the fleet's rule is 12 for font 1, and `text_overlap_v1.py` said so (22 places). The chart's numbers moved to a 24-pixel row of two lines.
6. **Tick labels collided** when the last one was moved in from the chart's edge; a label within 6 pixels of the one before is now left out.

## Not done

- No G1, no G2.
- The book: no section for OCLab yet, and its count stays 31.
- The other four candidates: BayesLab, RegressLab, SampleLab, DescribeLab.
