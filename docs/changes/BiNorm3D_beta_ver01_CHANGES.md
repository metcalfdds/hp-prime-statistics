# BiNorm3D_beta_ver01: changes (28 November 2026)

Round 23 of 28 November 2026, the label. Every program of the book, and the bonus, now carries one kind of label at the end of its name, `_beta_ver01`, so that anyone can see which version is on a calculator (Roger: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the book don't include the _beta or ver number"). **BiNorm3D_beta_ver01 is BiNorm3D beta 1h under its new label, and its next change makes it `_beta_ver02`.** The round's own account, with what the label costs, is `verify/round23/README.md`.

## What changed

1. **The name.** The file is `programs/BiNorm3D_beta_ver01.txt` (it was `BiNorm3D_beta1h.txt`), the starter pack holds it as `BiNorm3D_beta_ver01.hpprgm`, and `BiNorm3D_beta_ver01` is the name the Program Catalog shows. The program's entry point keeps its name, `EXPORT BiNorm3D`, so the name to type in Home has no label.
2. **The header.** The title line (line 4) says `beta ver01`, and a new entry heads the history (lines 31 to 37): it says that this is BiNorm3D beta 1h under its new label. The entries below it keep the labels they were written under.
3. **No line of code changed**, and no word on any page. With the new entry taken out, the file is `BiNorm3D_beta1h.txt` line for line but for the title line.

The file has 1,625 lines (BiNorm3D_beta1h.txt had 1,618).

## For the book

- The book writes the name without the label, BiNorm3D, and its note on the names says that the calculator shows the label. No menu item moved, so a step that names an item by its number stands.
- No page of the program shows a version, so no figure of it changes.

## Checks

- `verify/verify_round23_labels_v1.py` (161 checks, 0 failed, for the 32 together; its output is beside it). For BiNorm3D:
  - `T2 BiNorm3D OK 7 comment lines put in, 1 comment line and 0 lines of code changed`
  - `T3 BiNorm3D OK pragma line, title, and the entry "This program is BiNorm3D beta 1h under its new label"`
  - `G BiNorm3D OK the gate against beta 1h`
  - `S BiNorm3D OK BiNorm3D(): warnings 0 (old 0)`
- `tools/ppl_gate_v1e.py` against beta 1h (`verify/round23/gates/BiNorm3D_beta_ver01.txt`): PASS.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 28 Nov 2026 (`verify/round23/vc_record.txt`): Program Catalog, Edit, Check at 18:28 under the name BiNorm3D_beta_ver01: "No errors in the program".
- Starter pack v30 holds that Checked file, which was collected before anything was run from it; the Prime Loader v2u is built from the pack.
- Not made again: the program's own verify script (`verify/`, the newest for BiNorm3D beta 1h), whose arithmetic and dialog checks ran on these same lines of code, the text-overlap walk and the monkey's 1,000 runs.

## On a G1 or a G2

Not yet on a G1 or a G2 under this name. The check, which takes two minutes:

1. Send it with the Prime Loader (v2u), by the cable, or put `BiNorm3D_beta_ver01.hpprgm` on with the Connectivity Kit.
2. Shift, Program: `BiNorm3D_beta_ver01` is listed, and no `BiNorm3D` without a label. If the older copy is there, take it off (tap its name, More, Delete) before anything is run.
3. Tap it, tap Run: it starts as BiNorm3D beta 1h did.

## Unresolved

- No name with a label has been on a G1 or a G2 yet, by the cable or by the Kit.
- With the version in the name, a new version no longer replaces the old one by itself, and two copies of one program share one pool of routine names (Lessons Learned, section 5). The Prime Loader takes the older copy away; what this program does while an older copy of it is still on the calculator was not tried.
