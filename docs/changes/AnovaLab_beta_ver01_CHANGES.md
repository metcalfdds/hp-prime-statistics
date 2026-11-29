# AnovaLab_beta_ver01: changes (28 November 2026)

Round 23 of 28 November 2026, the label. Every program of the book, and the bonus, now carries one kind of label at the end of its name, `_beta_ver01`, so that anyone can see which version is on a calculator (Roger: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the book don't include the _beta or ver number"). **AnovaLab_beta_ver01 is AnovaLab beta 1k under its new label, and its next change makes it `_beta_ver02`.** The round's own account, with what the label costs, is `verify/round23/README.md`.

## What changed

1. **The name.** The file is `programs/AnovaLab_beta_ver01.txt` (it was `AnovaLab_beta1k.txt`), the starter pack holds it as `AnovaLab_beta_ver01.hpprgm`, and `AnovaLab_beta_ver01` is the name the Program Catalog shows. The program's entry point keeps its name, `EXPORT AnovaLab`, so the name to type in Home has no label.
2. **The header.** The title line (line 17) says `beta ver01` and 28 Nov 2026, and a new entry heads the history (lines 54 to 60): it says that this is AnovaLab beta 1k under its new label. The entries below it keep the labels they were written under.
3. **The line that shows the version on the screen** (line 4,704): "AnovaLab - beta 1k" became "AnovaLab - beta ver01". It is drawn in the orange band at the top of the opening page, where it is 122 px wide in font 2 and has 312 (190 to spare), by the Virtual Calculator's own glyph widths.
4. **Nothing else.** With the new entry taken out, the file is `AnovaLab_beta1k.txt` line for line but for the lines named above; no other statement, number or word changed.

The file has 4,763 lines (AnovaLab_beta1k.txt had 4,756).

## For the book

- The book writes the name without the label, AnovaLab, and its note on the names says that the calculator shows the label. No menu item moved, so a step that names an item by its number stands.
- A figure of the opening page in the book shows the old label until it is captured again.

## Checks

- `verify/verify_round23_labels_v1.py` (161 checks, 0 failed, for the 32 together; its output is beside it). For AnovaLab:
  - `T2 AnovaLab OK 7 comment lines put in, 1 comment line and 1 line of code changed (only inside quotation marks: line 4704)`
  - `T3 AnovaLab OK pragma line, title, and the entry "This program is AnovaLab beta 1k under its new label"`
  - `G AnovaLab OK the gate against beta 1k`
  - `S AnovaLab OK AnovaLab(): warnings 0 (old 0)`
  - `T4 AnovaLab OK "AnovaLab - beta ver01": on 1 screen of the new version; font 2, 122 px of 312, 190 to spare`
  - `M AnovaLab OK 20 seeds, 1110 screens: the old version and the new one give the same session; the new text was shown 20 times; OK 20`
- `tools/ppl_gate_v1e.py` against beta 1k (`verify/round23/gates/AnovaLab_beta_ver01.txt`): PASS.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 28 Nov 2026 (`verify/round23/vc_record.txt`): Program Catalog, Edit, Check at 18:20 under the name AnovaLab_beta_ver01: "No errors in the program". Run from the Program Catalog at 19:20: its opening page, whole; the orange band at the top reads "AnovaLab - beta ver01".
- Starter pack v30 holds that Checked file, which was collected before anything was run from it; the Prime Loader v2u is built from the pack.
- Not made again: the program's own verify script (`verify/`, the newest for AnovaLab beta 1k), whose arithmetic and dialog checks ran on these same lines of code, the text-overlap walk and the monkey's 1,000 runs.

## On a G1 or a G2

Not yet on a G1 or a G2 under this name. The check, which takes two minutes:

1. Send it with the Prime Loader (v2u), by the cable, or put `AnovaLab_beta_ver01.hpprgm` on with the Connectivity Kit.
2. Shift, Program: `AnovaLab_beta_ver01` is listed, and no `AnovaLab` without a label. If the older copy is there, take it off (tap its name, More, Delete) before anything is run.
3. Tap it, tap Run: it starts as AnovaLab beta 1k did, and its opening page reads "beta ver01".

## Unresolved

- No name with a label has been on a G1 or a G2 yet, by the cable or by the Kit.
- With the version in the name, a new version no longer replaces the old one by itself, and two copies of one program share one pool of routine names (Lessons Learned, section 5). The Prime Loader takes the older copy away; what this program does while an older copy of it is still on the calculator was not tried.
