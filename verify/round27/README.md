# Round 27 (29 November 2026, before dawn): the fourth candidate, SampleLab beta ver01

**What Roger asked.** 28 Nov, 18:17: "yes lets start working on these extra programs for our advanced section"; 18:20, of the lower tail and the upper tail on a screen: "report both". 22:06: "Remember we haven't published this for students yet, so you can set things up however you need to right now without worrying about students yet" (so the candidates stay in `candidates/`, and one round at the end takes all five into the pack, the Loader and the book). 22:20: "Be sure to check all those Prime programs we uploaded to D:\HP-Prime too for anything helpful".

**What was done.** `candidates/SampleLab_beta_ver01.txt`: random samples, random assignment and synthetic data, in four labs: a simple random sample drawn with `RANDINT` and the repeats skipped, as the book's Chapter 1 does in Home, with every unit's chance over 100 samples at a time; subjects dealt at random to two to four treatments, and the Rossi experiment's random assignment re-run up to 1,000 times, with both tails; a made-up town of 400 homes sampled in six ways side by side, so that bias and spread can be seen together; and synthetic data from six models under the model's curve, stored in D1 to D9 for the other *Statisticles*; and a seed that makes the numbers repeat. [`docs/changes/SampleLab_beta_ver01_CHANGES.md`](../../docs/changes/SampleLab_beta_ver01_CHANGES.md) says what it is, what was read, how each number is made, and what to look at first on a calculator. Nothing that a student gets has changed: `tools/current_check_v1.py` ends 0 failed, as before. One tool changed, `tools/prime_facts_v1.py` (below).

**What was read** (the change note has the details): Urroz (2000), Part II, SIMUL, SIMH and SIMUC, for the idea of lab 4; HP's Technology Corner 10 (2013, `68-10-srs.pdf` in D:\HP-Prime), a simple random sample of 10 from 1,750 with `RANDINT`, `RANDSEED` and `randperm`; the book's Chapter 1 (Draft 139); the fleet's `rossi.csv`; and the Prime itself, whose random numbers were measured first (below).

## The records

| File | What it is |
| --- | --- |
| `SampleLab_template_part1.txt` to `_part4.txt`, `make_samplelab.py` | the program's source in four parts, and the build that joins them, takes RegressLab's small helpers word for word (renamed from `rg` to `smp`), writes the Rossi data from `data-loader/examples/rossi.csv`, and makes the town (`town()`: four parts of five streets, a street's shift and a home's, from `random.Random(20261129)`). `python3 verify/round27/make_samplelab.py` writes `candidates/SampleLab_beta_ver01.txt`; check S8 builds it again and compares. |
| `../verify_SampleLab_beta_ver01.py`, `..._output.txt` | 88 checks, 0 failed: static (13, the checked file among them), arithmetic and chances (37: every sampler value for value against a replica that draws the harness's own numbers, and every chance against its exact answer), behaviour (30: every key, soft key, page, form, menu, Cancel and refusal), layout at measured glyph widths (8). About two minutes. |
| `../monkey_SampleLab_beta_ver01_output.txt` | `tools/monkey_v1b.py candidates/SampleLab_beta_ver01.txt "SampleLab()" --runs 1000 --lists --writes D`: 1,000 OK, on the final file. |
| `monkey_labels_SampleLab.py`, `monkey_labels_SampleLab_output.txt` | the labels under random use: 300 runs, all OK, 4,413 different screens, 3,818 different texts, nothing overlapping and nothing cut at the measured glyph widths. |
| `gate_SampleLab_beta_ver01.txt` | the gate's lines: PASS (the kit's lint 0 errors; its parser stops at the `EXPORT` list of three names, its known limit; `lint_ppl`'s line about `nlT` reads a text as a number). |
| `../../diagnostics/RandProbe_beta1.txt`, `RandProbe_beta1a.txt`, `vc/randprobe_beta1*_vc.png` | the Prime's random numbers and a list's limit, measured on the Virtual Calculator before SampleLab was written (Lessons Learned v7zzf §2 and §3; `tools/prime_facts_v1.py` facts 9 and 10). |
| `../../diagnostics/SmpSeed_beta1.txt` | a diagnostic that fills C1 and C2 with a die and D1, D2 and D5 for the store, so that the tour takes the same paths as the verify script. |
| `vc_SampleLab.py`, `vc/` (88 captures and the two probes'), `vc_record.txt` | the Virtual Calculator: the final file (Checked 04:12) from its checked file, toured 04:13 to 04:24 with seed 7: seed, start, seedform, lab1, lab2, lab3, lab4, refuse, help, quit. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every page's numbers against its own picture, read pixel by pixel, and against the exact answers, and the two tours' least and greatest values against each other: 54 lines, 0 differ. |
| `vc_same_screens.py`, `vc_same_screens.txt` | the final tour's captures beside the first tour's, pixel for pixel: 64 the same, 18 that differ only in the clock or the catalog's column of sizes behind a dialog, 5 only in lab 4's least and greatest values (the change), the returned box, whose first capture the extra stage replaced, and the extra stage's 5 captures, which the final tour did not repeat. |
| `vc_first_file/` | the first file's tour (Checked 03:47, toured 03:51 to 04:02), with its extra stage (04:06 to 04:11, seed 0: 2,000 values from each continuous model) and `extra_uniform_2000.png`, where four digits showed the greatest of 2,000 values from Uniform(0, 10) as "max 10", and the log of its stages (`vc_tour_log_first.txt`). |
| `make_ll_v7zzf.py` | Lessons Learned v7zzf from v7zze, by exact replacements. |
| `make_docs_r27.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md`, `docs/test-status.md` and `candidates/README.md`, by exact replacements. |

## What went wrong on the way, and what it taught (Lessons Learned v7zzf has each)

1. **With a seed, kept re-runs would have counted the same numbers twice.** Lab 2 kept its re-runs and lab 3 its means across visits; with a seed, the same keys draw the same numbers again on the next visit, so 100 re-runs kept beside the same 100 drawn again would have been one set twice. Found by reading the code against help page 8's promise; a lab now starts afresh when it opens (B13, B18, B26).
2. **A note that the page set took the place of the note the student asked for.** "Each dot stands for 4 re-runs." was set while the page was drawn, after the limit's note and a tap's, so "1,000 re-runs is the most." was never seen. Check A8 had read the variable; part B reads the page (B12, B17; rule 47).
3. **The harness's ROUND gave −0**, which `STRING` writes "-0.00"; the Prime gives 0 (Lessons Learned §3 since round 2). `tools/prime_facts_v1.py` fact 8 does what the Prime does now, and the three earlier candidates' verify scripts give the same results with it. On the Virtual Calculator the page reads "real study: 0.00".
4. **"max 10" for 9.9997** (the first tour, `vc_first_file/extra_uniform_2000.png`): the least and greatest values now print to six digits, rounded toward the inside of the data (A20).
5. **The band's labels named the wrong units**: "1" and "1,750" stood under its bottom row, which runs from 1,663 to 1,750, and under the bars of the tally, which are counts. The band reads "1 to 1,750, row by row", the bars have their scale, and a tap on a row names its units (B6).
6. **Layout**: a line of numbers left no room for its comma (153 pixels of 152); 0.0000006674 ran past lab 4's column; "Simple random" was wider than its 62 pixels; the histogram's count printed "1" twice for one value; and three forms' help lines were longer than the 47 characters a form shows. Part D found the first three, a look at the painted pages the fourth (D7 now), and the fifth the rule in Lessons Learned §4.
7. **Rule 5 again**: a routine cut out of the template at its first `END;` left half of itself behind; the gate stopped the build.
8. **The tour's checks read what tesseract gives**: `vcdrive.norm` keeps letters and digits only, a menu's white title and its highlighted item are not read, and a message box's lines come mixed with the catalog's behind it. The screens were right each time (each stopped stage was looked at), and the checks now look for what is read.

## Not done

- No G1, no G2.
- The book: no section for SampleLab yet, and its count stays 31.
- The last candidate: DescribeLab.
