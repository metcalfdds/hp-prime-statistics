# Round 45 (1 December 2026, night): FDAES beta ver01

**What Roger asked.** The plan for the second volume of the Statisticles books, on forensic statistics, names FDAES for its Chapter 12 (estimating age and the time since death). At 21:41 Roger answered the question whether FDAES should join the *Statisticles*: "yes please add FDAES". FDAES is a tenth program for that volume, after IDLab (round 43), and the first that was not written new for it: Roger's Forensic Dental Age Estimation System reached v3.9d on 4 November 2026 (`extras/fdaes/`).

**What was done.** `candidates/FDAES_beta_ver01.txt`, built from FDAES v3.9d by `make_fdaes.py` with exact replacements and nothing else: the label (round 23) in the title line and on three screens, the book's four Home settings as the first statement of `FDAES()` (round 18), three local names that differed from other names of the file only in case (round 35: `lsT`, `lpl` and `pok` are `lsTb`, `lpTx` and `postOk`), commas in nine counts on the help pages (round 5), the house's AI-assistance credit and a history entry. With it: its verify script, the monkey test, its labels under random use beside v3.9d's, a Check and a tour on the Virtual Calculator, its change note (`docs/changes/FDAES_beta_ver01_CHANGES.md`, with the device checklist), `extras/fdaes/README.md` (the current version is the candidate), and Lessons Learned v7zzx.

**What the checks and the Virtual Calculator showed.** The candidate does what v3.9d did, key for key (60 seeds of random keys on both files drew the same screens and returned the same line), and its changed lines are drawn and fit. The Virtual Calculator Checked it ("No errors in the program"), and the tour showed the example of the program's own comment, a white male's tooth with a root 15 mm high, periodontosis of 3 mm and translucency of 6 mm, as 46.82 years by Prince and Ubelaker's equation and 45.93 years by Lamendin's, a second tooth by Bang and Ramm's method and the pool of the two, a tap on the posterior's curve that moved its red line, the third molar's chances by stage, Table 4's misprint, and the returned line, whole in five lines; every number on the captures was worked again in Python and agrees. The checks found no fault to fix. The generic walk's 34 tight rows (and the 52 of the labels run) are v3.9d's own, rows 14 pixels apart at font 2 with no ink overlapping, and the opening page shows them readable.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/FDAES_beta_ver01.txt`, `../../candidates/FDAES_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran (made by `verify/round25/make_checked_zip.py`). |
| `make_fdaes.py` | the build: FDAES v3.9d (`extras/fdaes/FDAES_v3.9d.txt`) with exact replacements, each of which must match as often as it says (`--check` says whether the candidate is exactly what it writes). |
| `gate_FDAES_beta_ver01.txt` | the gate's lines: PASS (the kit's lint 0 errors; its parser stops at line 1083, its known limit). |
| `../verify_FDAES_beta_ver01.py`, `..._output.txt` | the verify script and its output, 54 checks, 0 failed (T1, the build read back to v3.9d; T2, the file's checks; T3, the changed screen lines and the walks of both files; T4, the same keys on both files; T5, the monkey; Z, the checked file). It reads the two walks of `tools/text_overlap_v1.py` from `/tmp/r45/` (`--walk ... --runs 200 --depth 4 --json`, about 30 s each), which are not kept. |
| `../monkey_FDAES_beta_ver01_output.txt` | the monkey test: 1,000 runs, 1,000 OK (`tools/monkey_v1b.py --lists`). |
| `monkey_labels_FDAES.py`, `monkey_labels_FDAES_output.txt` | the labels under random use on the candidate and on v3.9d, seeds 3000 to 3299: PASS, 300 OK on each, 376 screens and 1,319 texts, no overlap, straddle, overrun or number cut short, no text too wide, and the same 52 tight rows in both. |
| `vc/`, `vc_record.txt` | the two tours on the cloud Virtual Calculator: 37 captures and the Check's box, and the record of what each showed, with each number worked again. |

## What it taught (Lessons Learned v7zzx has each)

- **Before Shift and Esc on the Virtual Calculator, read the title** (§16, rule 97). During this round, before FDAES went onto the calculator (about 21:50), Shift and Esc were pressed to clear Home while the Program Catalog was open, and the calculator deleted every program, with its file, at once. The 45 files were put back from starter pack v34, the bonus and the nine candidates' checked files, with the calculator closed.
- **An older program joins the fleet by exact replacements, checked beside its last version** (§14, rule 98). FDAES had none of the rules that came after v3.9d; the build gives it each of them and nothing else, and the verify script reads every replacement back, then runs the same keys on both files.
- **Rows 14 pixels apart at font 2 read clearly** (§16). The tight rows that `text_overlap_v1` reports for FDAES are 1 pixel under its clearance, with no ink overlapping; the opening page on the Virtual Calculator shows them readable.

Not run on a G1 or a G2.
