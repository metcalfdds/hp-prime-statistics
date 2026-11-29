# EpiStats_beta_ver01: changes (28 November 2026)

Round 23 of 28 November 2026, the label. Every program of the book, and the bonus, now carries one kind of label at the end of its name, `_beta_ver01`, so that anyone can see which version is on a calculator (Roger: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the book don't include the _beta or ver number"). **EpiStats_beta_ver01 is EpiStats v1.7o under its new label, and its next change makes it `_beta_ver02`.** The round's own account, with what the label costs, is `verify/round23/README.md`.

## What changed

1. **The name.** The file is `programs/EpiStats_beta_ver01.txt` (it was `EpiStats_v1.7o.txt`), the starter pack holds it as `EpiStats_beta_ver01.hpprgm`, and `EpiStats_beta_ver01` is the name the Program Catalog shows. The program's entry point keeps its name, `EXPORT EpiStats`, so the name to type in Home has no label.
2. **The header.** The title line (line 3) says `beta ver01`, and a new entry heads the history (lines 31 to 37): it says that this is EpiStats v1.7o under its new label. The entries below it keep the labels they were written under.
3. **The title of the main menu** (line 774): "EpiStats v1.7o ══════════" became "EpiStats beta ver01 ═════", the same 25 characters long (a menu's title shows 31).
4. **The first line of the first help page**, "About EpiStats" (line 5,974): "EpiStats v1.7o" became "EpiStats beta ver01", which is 86 px wide in font 1 where the line has 306.
5. **Nothing else.** With the new entry taken out, the file is `EpiStats_v1.7o.txt` line for line but for the lines named above; no other statement, number or word changed.

The file has 6,319 lines (EpiStats_v1.7o.txt had 6,312).

## For the book

- The book writes the name without the label, EpiStats, and its note on the names says that the calculator shows the label. No menu item moved, so a step that names an item by its number stands.
- A figure of the main menu or of the first help page in the book shows the old label until it is captured again.

## Checks

- `verify/verify_round23_labels_v1.py` (161 checks, 0 failed, for the 32 together; its output is beside it). For EpiStats:
  - `T2 EpiStats OK 7 comment lines put in, 1 comment line and 2 lines of code changed (only inside quotation marks: lines 774, 5974)`
  - `T3 EpiStats OK pragma line, title, and the entry "This program is EpiStats v1.7o under its new label"`
  - `G EpiStats OK the gate against v1.7o`
  - `S EpiStats OK EpiStats(): warnings 0 (old 0)`
  - `S EpiStats OK EpiStats2x2(10,20,30,40): warnings 0 (old 0)`
  - `T4 EpiStats OK the main menu's title "EpiStats beta ver01 ═════": 25 characters, as before (a title shows 31), and the menu opened under it 1 time`
  - `T4 EpiStats OK "EpiStats beta ver01": on 1 screen of the new version; font 1, 86 px of 306, 220 to spare`
  - `M EpiStats OK 20 seeds, 619 screens: the old version and the new one give the same session; the new text was shown 72 times; OK 20`
- `tools/ppl_gate_v1e.py` against v1.7o (`verify/round23/gates/EpiStats_beta_ver01.txt`): PASS.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 28 Nov 2026 (`verify/round23/vc_record.txt`): Program Catalog, Edit, Check at 18:30 under the name EpiStats_beta_ver01: "No errors in the program". Run from the Program Catalog at 19:21: the box "Choose Prog Function" with its two entry points, EpiStats and EpiStats2x2; Enter on the first opened the main menu, whose title reads "EpiStats beta ver01" with its line after it.
- Starter pack v30 holds that Checked file, which was collected before anything was run from it; the Prime Loader v2u is built from the pack.
- Not made again: the program's own verify script (`verify/`, the newest for EpiStats v1.7o), whose arithmetic and dialog checks ran on these same lines of code, the text-overlap walk and the monkey's 1,000 runs.

## On a G1 or a G2

Not yet on a G1 or a G2 under this name. The check, which takes two minutes:

1. Send it with the Prime Loader (v2u), by the cable, or put `EpiStats_beta_ver01.hpprgm` on with the Connectivity Kit.
2. Shift, Program: `EpiStats_beta_ver01` is listed, and no `EpiStats` without a label. If the older copy is there, take it off (tap its name, More, Delete) before anything is run.
3. Tap it, tap Run: it starts as EpiStats v1.7o did, and its main menu's title reads "beta ver01".

## Unresolved

- No name with a label has been on a G1 or a G2 yet, by the cable or by the Kit.
- With the version in the name, a new version no longer replaces the old one by itself, and two copies of one program share one pool of routine names (Lessons Learned, section 5). The Prime Loader takes the older copy away; what this program does while an older copy of it is still on the calculator was not tried.
