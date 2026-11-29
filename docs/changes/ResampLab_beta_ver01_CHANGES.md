# ResampLab_beta_ver01: changes (28 November 2026)

Round 23 of 28 November 2026, the label. Every program of the book, and the bonus, now carries one kind of label at the end of its name, `_beta_ver01`, so that anyone can see which version is on a calculator (Roger: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the book don't include the _beta or ver number"). **ResampLab_beta_ver01 is ResampLab beta 1k under its new label, and its next change makes it `_beta_ver02`.** The round's own account, with what the label costs, is `verify/round23/README.md`.

## What changed

1. **The name.** The file is `programs/ResampLab_beta_ver01.txt` (it was `ResampLab_beta1k.txt`), the starter pack holds it as `ResampLab_beta_ver01.hpprgm`, and `ResampLab_beta_ver01` is the name the Program Catalog shows. The program's entry point keeps its name, `EXPORT ResampLab`, so the name to type in Home has no label.
2. **The header.** The title line (line 17) says `beta ver01` and 28 Nov 2026, and a new entry heads the history (lines 47 to 53): it says that this is ResampLab beta 1k under its new label. The entries below it keep the labels they were written under.
3. **The line that shows the version on the screen** (line 2,994): "(C) 2026 Roger D. Metcalf; beta 1k 22 Nov 2026" became "(C) 2026 Roger D. Metcalf; beta ver01 28 Nov 2026". It is drawn as the last line of the opening page, where it is 234 px wide in font 1 and has 296 (62 to spare), by the Virtual Calculator's own glyph widths.
4. **Nothing else.** With the new entry taken out, the file is `ResampLab_beta1k.txt` line for line but for the lines named above; no other statement, number or word changed.

The file has 3,074 lines (ResampLab_beta1k.txt had 3,067).

## For the book

- The book writes the name without the label, ResampLab, and its note on the names says that the calculator shows the label. No menu item moved, so a step that names an item by its number stands.
- A figure of the opening page in the book shows the old label until it is captured again.

## Checks

- `verify/verify_round23_labels_v1.py` (161 checks, 0 failed, for the 32 together; its output is beside it). For ResampLab:
  - `T2 ResampLab OK 7 comment lines put in, 1 comment line and 1 line of code changed (only inside quotation marks: line 2994)`
  - `T3 ResampLab OK pragma line, title, and the entry "This program is ResampLab beta 1k under its new label"`
  - `G ResampLab OK the gate against beta 1k`
  - `S ResampLab OK ResampLab(): warnings 0 (old 0)`
  - `T4 ResampLab OK "(C) 2026 Roger D. Metcalf; beta ver01 28 Nov 2026": on 1 screen of the new version; font 1, 234 px of 296, 62 to spare`
  - `M ResampLab OK 20 seeds, 367 screens: the old version and the new one give the same session; the new text was shown 20 times; OK 20`
- `tools/ppl_gate_v1e.py` against beta 1k (`verify/round23/gates/ResampLab_beta_ver01.txt`): PASS.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 28 Nov 2026 (`verify/round23/vc_record.txt`): Program Catalog, Edit, Check at 18:34 under the name ResampLab_beta_ver01: "No errors in the program". Run from the Program Catalog at 19:23: its opening page, whole; its last line but one reads "(C) 2026 Roger D. Metcalf; beta ver01 28 Nov 2026" (read from the capture; the gray line was too faint for the tour's own reading).
- Starter pack v30 holds that Checked file, which was collected before anything was run from it; the Prime Loader v2u is built from the pack.
- Not made again: the program's own verify script (`verify/`, the newest for ResampLab beta 1k), whose arithmetic and dialog checks ran on these same lines of code, the text-overlap walk and the monkey's 1,000 runs.

## On a G1 or a G2

Not yet on a G1 or a G2 under this name. The check, which takes two minutes:

1. Send it with the Prime Loader (v2u), by the cable, or put `ResampLab_beta_ver01.hpprgm` on with the Connectivity Kit.
2. Shift, Program: `ResampLab_beta_ver01` is listed, and no `ResampLab` without a label. If the older copy is there, take it off (tap its name, More, Delete) before anything is run.
3. Tap it, tap Run: it starts as ResampLab beta 1k did, and its opening page reads "beta ver01".

## Unresolved

- No name with a label has been on a G1 or a G2 yet, by the cable or by the Kit.
- With the version in the name, a new version no longer replaces the old one by itself, and two copies of one program share one pool of routine names (Lessons Learned, section 5). The Prime Loader takes the older copy away; what this program does while an older copy of it is still on the calculator was not tried.
