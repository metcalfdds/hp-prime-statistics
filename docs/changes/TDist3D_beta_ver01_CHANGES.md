# TDist3D_beta_ver01: changes (28 November 2026)

Round 23 of 28 November 2026, the label. Every program of the book, and the bonus, now carries one kind of label at the end of its name, `_beta_ver01`, so that anyone can see which version is on a calculator (Roger: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the book don't include the _beta or ver number"). **TDist3D_beta_ver01 is TDist3D beta 1c under its new label, and its next change makes it `_beta_ver02`.** The round's own account, with what the label costs, is `verify/round23/README.md`.

## What changed

1. **The name.** The file is `programs/TDist3D_beta_ver01.txt` (it was `TDist3D_beta1c.txt`), the starter pack holds it as `TDist3D_beta_ver01.hpprgm`, and `TDist3D_beta_ver01` is the name the Program Catalog shows. The program's entry point keeps its name, `EXPORT TDist3D`, so the name to type in Home has no label.
2. **The header.** The title line (line 4) says `beta ver01`, and a new entry heads the history (lines 32 to 38): it says that this is TDist3D beta 1c under its new label. The entries below it keep the labels they were written under.
3. **No line of code changed**, and no word on any page. With the new entry taken out, the file is `TDist3D_beta1c.txt` line for line but for the title line.

The file has 1,186 lines (TDist3D_beta1c.txt had 1,179).

## For the book

- The book writes the name without the label, TDist3D, and its note on the names says that the calculator shows the label. No menu item moved, so a step that names an item by its number stands.
- No page of the program shows a version, so no figure of it changes.

## Checks

- `verify/verify_round23_labels_v1.py` (161 checks, 0 failed, for the 32 together; its output is beside it). For TDist3D:
  - `T2 TDist3D OK 7 comment lines put in, 1 comment line and 0 lines of code changed`
  - `T3 TDist3D OK pragma line, title, and the entry "This program is TDist3D beta 1c under its new label"`
  - `G TDist3D OK the gate against beta 1c`
  - `S TDist3D OK TDist3D(): warnings 0 (old 0)`
- `tools/ppl_gate_v1e.py` against beta 1c (`verify/round23/gates/TDist3D_beta_ver01.txt`): PASS.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 28 Nov 2026 (`verify/round23/vc_record.txt`): Program Catalog, Edit, Check at 18:38 under the name TDist3D_beta_ver01: "No errors in the program".
- Starter pack v30 holds that Checked file, which was collected before anything was run from it; the Prime Loader v2u is built from the pack.
- Not made again: the program's own verify script (`verify/`, the newest for TDist3D beta 1c), whose arithmetic and dialog checks ran on these same lines of code, the text-overlap walk and the monkey's 1,000 runs.

## On a G1 or a G2

Not yet on a G1 or a G2 under this name. The check, which takes two minutes:

1. Send it with the Prime Loader (v2u), by the cable, or put `TDist3D_beta_ver01.hpprgm` on with the Connectivity Kit.
2. Shift, Program: `TDist3D_beta_ver01` is listed, and no `TDist3D` without a label. If the older copy is there, take it off (tap its name, More, Delete) before anything is run.
3. Tap it, tap Run: it starts as TDist3D beta 1c did.

## Unresolved

- No name with a label has been on a G1 or a G2 yet, by the cable or by the Kit.
- With the version in the name, a new version no longer replaces the old one by itself, and two copies of one program share one pool of routine names (Lessons Learned, section 5). The Prime Loader takes the older copy away; what this program does while an older copy of it is still on the calculator was not tried.
