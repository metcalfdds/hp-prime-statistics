# BiNorm3D_beta_ver02: changes (29 November 2026)

Round 29 of 29 November 2026, the message boxes. A message box on the HP Prime wraps its own words, shows five lines, and drops the rest without a mark (Lessons Learned v7zzg §3; `tools/msgbox_fit_v1.py`; fact 12 of `tools/prime_facts_v1.py`). The box that Menu > Frame timing (G1 test) shows needs six lines once the frame from above takes 1,000 ms or more, whatever the other two times, and its last word, "sticky.", would then be lost (counted with the model: `verify/round29/verify_round29_boxes_v1.py`, T6b). This box exists to time a calculator, and no frame time has been measured on a G1 or a G2 yet. On the Virtual Calculator a frame takes a few milliseconds, so it never showed this box cut; the static reading of every box of the fleet found it (`verify/round29/msgbox_static.py`).

## What changed

1. **The timing box: one time a line** (lines 1256 to 1259, with a comment that says why). It reads, in five lines, "3-D frame, slice off:", "4 ms at 15×15", "3 ms at 11×11", "From above, slice on: 2 ms", "A drag feels sticky over 250 ms.", and takes five lines with times of up to 99,999 ms. The old box ran the times into sentences ("3-D frame (slice off): 4 ms at 15×15, 3 ms at 11×11.", "From above with the slice: 2 ms.", "Over about 250 ms a drag feels sticky.").
2. **The header.** The title line (line 4) says `beta ver02`, and a new entry heads the history (lines 31 to 37).

No other line changed. The file has 1,635 lines (ver01 had 1,625).

## For the book

- No menu item moved, and no page changed. `docs/binorm3d-guide.md` describes Frame timing without quoting the box, and stands.
- Draft 129 of the book, the newest draft read in this session, quotes neither the old box nor the new one. The newest draft was not at hand to check.

## Checks

- `verify/round29/verify_round29_boxes_v1.py` (one script for the round's four programs; its output is beside it). For BiNorm3D: T1 (only the box and comments changed, and `make_round29.py` writes the file byte for byte from ver01 on main), T2 (the label), T6 (Menu, Frame timing shows one box of five lines, each of which fits one line with times of 99,999 ms), T6b (the old box, as above), T8 and T9 (the monkey: 300 runs, every one OK, and no box over five lines in the first 100), T10 (a run with nothing but Esc ends with no warning), T11 (the Virtual Calculator, below) and T12 (every box of the fleet at its widest).
- `tools/ppl_gate_v1e.py` against ver01 (`verify/round29/gate_BiNorm3D_beta_ver02.txt`): PASS, with the same tally as ver01.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 29 Nov 2026: Program Catalog, Edit, Check at 09:29 under the name BiNorm3D_beta_ver02: "No errors in the program". That Checked file was collected before anything ran, and starter pack v31 holds it. Then Enter, Enter (the menu), Frame timing (G1 test) (`verify/round29/vc_after.py`; capture in `verify/round29/vc_after/`): the box took five lines, 4, 3 and 2 ms, nothing cut, as the model sets it (`verify/round29/vc_after_check.txt`).
- Two earlier ver02 files, whose code is this file's line for line (a comment of the header changed after each), were toured the same way, with 4, 2 and 3 ms and with 5, 3 and 3 ms (`verify/round29/vc_after_earlier_files/`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes two minutes, and gives the first frame times measured on a calculator:

1. Send it with the Prime Loader (v2v), by the cable, or put `BiNorm3D_beta_ver02.hpprgm` on with the Connectivity Kit. Shift, Program: `BiNorm3D_beta_ver02` is listed, and neither `BiNorm3D_beta_ver01` nor `BiNorm3D`.
2. Run it, press Enter on the opening page, then Enter for the menu, and choose Frame timing (G1 test). The calculator draws 15 frames; wait for the box.
3. The box has five lines, the last "A drag feels sticky over 250 ms.", and nothing is cut. **Write down the three times**: they are the first frame times measured on a calculator, and they say whether a drag of the 3-D view keeps up with a finger.

## Unresolved

- Not yet on a G1 or a G2, and no frame time has been measured on one.
- A box's five lines and its width of 225 pixels were measured on the Virtual Calculator only; whether a G1's or a G2's box wraps its words at the same width has not been seen.
