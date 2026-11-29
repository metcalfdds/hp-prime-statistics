# CentralLimit_beta_ver01: changes (28 November 2026)

Round 23 of 28 November 2026, the label. Every program of the book, and the bonus, now carries one kind of label at the end of its name, `_beta_ver01`, so that anyone can see which version is on a calculator (Roger: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the book don't include the _beta or ver number"). **CentralLimit_beta_ver01 is CentralLimit beta 3h under its new label, and its next change makes it `_beta_ver02`.** The round's own account, with what the label costs, is `verify/round23/README.md`.

## What changed

1. **The name.** The file is `programs/CentralLimit_beta_ver01.txt` (it was `CentralLimit_beta3h.txt`). The starter pack holds the app as the folder `CentralLimit_beta_ver01.hpappdir`, and that is the name the Application Library shows, on two lines under the icon, `CentralLimit_` and `beta_ver01` (seen on the Virtual Calculator). The step of the header that tells how to save the app by hand names the copy `CentralLimit_beta_ver01` (line 277).
2. **The header.** The title line (line 4) says `beta ver01`, and a new entry heads the history (lines 41 to 47): it says that this is CentralLimit beta 3h under its new label. The entries below it keep the labels they were written under.
3. **No line of code changed**, and no word on any page. With the new entry taken out, the file is `CentralLimit_beta3h.txt` line for line but for the 2 lines of the header named above.

The file has 2,803 lines (CentralLimit_beta3h.txt had 2,796).

## For the book

- The book writes the name without the label, CentralLimit, and its note on the names says that the calculator shows the label. No menu item moved, so a step that names an item by its number stands.
- No page of the program shows a version, so no figure of it changes.

## Checks

- `verify/verify_round23_labels_v1.py` (161 checks, 0 failed, for the 32 together; its output is beside it). For CentralLimit:
  - `T2 CentralLimit OK 7 comment lines put in, 2 comment lines and 0 lines of code changed`
  - `T3 CentralLimit OK pragma line, title, and the entry "This program is CentralLimit beta 3h under its new label"`
  - `G CentralLimit OK the gate against beta 3h`
  - `S CentralLimit OK START(): warnings 0 (old 0)`
  - `S CentralLimit OK Plot(): warnings 0 (old 0)`
- `tools/ppl_gate_v1e.py` against beta 3h (`verify/round23/gates/CentralLimit_beta_ver01.txt`): PASS.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 28 Nov 2026 (`verify/round23/vc_record.txt`): Program Catalog, Edit, Check at 18:20 under the name CentralLimit_beta_ver01: "No errors in the program".
- Starter pack v30 holds that Checked file, which was collected before anything was run from it; the Prime Loader v2u is built from the pack.
- Not made again: the program's own verify script (`verify/`, the newest for CentralLimit beta 3h), whose arithmetic and dialog checks ran on these same lines of code, the text-overlap walk and the monkey's 1,000 runs.

## On a G1 or a G2

Not yet on a G1 or a G2 under this name. The check, which takes two minutes:

1. Put the app on with the Connectivity Kit (an app does not travel by the cable): drag the folder `CentralLimit_beta_ver01.hpappdir` onto the calculator's name.
2. Press Apps: the app is there as CentralLimit_beta_ver01, its name on two lines, and no CentralLimit without a label beside it. If the older app is there, take it off first.
3. Start it. If it opens on a table of numbers and not on its own opening page, open its program in the Program Catalog, tap Check, and start it again.

## Unresolved

- No name with a label has been on a G1 or a G2 yet, by the cable or by the Kit.
- With the version in the name, a new version no longer replaces the old one by itself, and two copies of one program share one pool of routine names (Lessons Learned, section 5). The Prime Loader takes the older copy away; what this program does while an older copy of it is still on the calculator was not tried.
