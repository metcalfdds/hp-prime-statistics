# RiskLab_beta_ver01: changes (28 November 2026)

Round 23 of 28 November 2026, the label. Every program of the book, and the bonus, now carries one kind of label at the end of its name, `_beta_ver01`, so that anyone can see which version is on a calculator (Roger: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the book don't include the _beta or ver number"). **RiskLab_beta_ver01 is RiskLab beta 1i under its new label, and its next change makes it `_beta_ver02`.** The round's own account, with what the label costs, is `verify/round23/README.md`.

## What changed

1. **The name.** The file is `programs/RiskLab_beta_ver01.txt` (it was `RiskLab_beta1i.txt`), the starter pack holds it as `RiskLab_beta_ver01.hpprgm`, and `RiskLab_beta_ver01` is the name the Program Catalog shows. The program's entry point keeps its name, `EXPORT RiskLab`, so the name to type in Home has no label.
2. **The header.** The title line (line 17) says `beta ver01` and 28 Nov 2026, and a new entry heads the history (lines 45 to 51): it says that this is RiskLab beta 1i under its new label. The entries below it keep the labels they were written under.
3. **The line that shows the version on the screen** (line 3,091): "beta 1i, 22 Nov 2026.  Help is in the menu." became "beta ver01, 28 Nov 2026.  Help is in the menu.". It is drawn at the foot of the opening page, where it is 216 px wide in font 1 and has 310 (94 to spare), by the Virtual Calculator's own glyph widths.
4. **Nothing else.** With the new entry taken out, the file is `RiskLab_beta1i.txt` line for line but for the lines named above; no other statement, number or word changed.

The file has 3,183 lines (RiskLab_beta1i.txt had 3,176).

## For the book

- The book writes the name without the label, RiskLab, and its note on the names says that the calculator shows the label. No menu item moved, so a step that names an item by its number stands.
- A figure of the opening page in the book shows the old label until it is captured again.

## Checks

- `verify/verify_round23_labels_v1.py` (161 checks, 0 failed, for the 32 together; its output is beside it). For RiskLab:
  - `T2 RiskLab OK 7 comment lines put in, 1 comment line and 1 line of code changed (only inside quotation marks: line 3091)`
  - `T3 RiskLab OK pragma line, title, and the entry "This program is RiskLab beta 1i under its new label"`
  - `G RiskLab OK the gate against beta 1i`
  - `S RiskLab OK RiskLab(): warnings 0 (old 0)`
  - `T4 RiskLab OK "beta ver01, 28 Nov 2026. Help is in the menu.": on 1 screen of the new version; font 1, 216 px of 310, 94 to spare`
  - `M RiskLab OK 20 seeds, 907 screens: the old version and the new one give the same session; the new text was shown 20 times; OK 20`
- `tools/ppl_gate_v1e.py` against beta 1i (`verify/round23/gates/RiskLab_beta_ver01.txt`): PASS.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 28 Nov 2026 (`verify/round23/vc_record.txt`): Program Catalog, Edit, Check at 18:35 under the name RiskLab_beta_ver01: "No errors in the program". Run from the Program Catalog at 19:24: its opening page, whole; the line at its foot reads "beta ver01, 28 Nov 2026.  Help is in the menu."
- Starter pack v30 holds that Checked file, which was collected before anything was run from it; the Prime Loader v2u is built from the pack.
- Not made again: the program's own verify script (`verify/`, the newest for RiskLab beta 1i), whose arithmetic and dialog checks ran on these same lines of code, the text-overlap walk and the monkey's 1,000 runs.

## On a G1 or a G2

Not yet on a G1 or a G2 under this name. The check, which takes two minutes:

1. Send it with the Prime Loader (v2u), by the cable, or put `RiskLab_beta_ver01.hpprgm` on with the Connectivity Kit.
2. Shift, Program: `RiskLab_beta_ver01` is listed, and no `RiskLab` without a label. If the older copy is there, take it off (tap its name, More, Delete) before anything is run.
3. Tap it, tap Run: it starts as RiskLab beta 1i did, and its opening page reads "beta ver01".

## Unresolved

- No name with a label has been on a G1 or a G2 yet, by the cable or by the Kit.
- With the version in the name, a new version no longer replaces the old one by itself, and two copies of one program share one pool of routine names (Lessons Learned, section 5). The Prime Loader takes the older copy away; what this program does while an older copy of it is still on the calculator was not tried.
