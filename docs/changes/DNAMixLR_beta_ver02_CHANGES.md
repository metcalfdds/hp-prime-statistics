# DNAMixLR_beta_ver02: changes (29 November 2026)

Round 29 of 29 November 2026, the message boxes. A message box on the HP Prime wraps its own words, shows five lines, and drops the rest without a mark (Lessons Learned v7zzg §3; `tools/msgbox_fit_v1.py`; fact 12 of `tools/prime_facts_v1.py`). With a small coancestry coefficient typed (θ = 0.000000025), the note that Load the worked example shows took six lines, and the Virtual Calculator showed it without its last words, "the plots." (`verify/round29/vc_before/dnamixlr_example_box.png`); the monkey's sweep of the old file found the same box (`verify/round29/msgbox_sweep_three_225px.txt`, seed 3041).

## What changed

1. **The worked example's note ends in a clause** (line 3200). Its last sentence, "Now see Results and the plots.", is now "..., as Results shows.", so that the note reads "Loaded: victim + suspect vs victim + 1 unknown, 3 loci, θ = 0.000000025.  Locus 1: victim 12/13, suspect 14/15, mixture 12,13,14,15, as Results shows." It takes five lines at most with every θ the program can show, the longest of which have ten decimals (0.0000000099).
2. **The note on how θ is shown** (`dmThS`, lines 661 to 664). Its comment said that a typed θ below 0.0001 gets two significant digits. That holds down to 0.000000001: a θ less than 0.000000001 from a whole thousandth shows as that thousandth (the routine's first test), so a θ below 0.000000001 shows as 0.000. The Virtual Calculator's tour of the first ver02 file found this, when 0.00000000003 was typed for the longest θ and the menu showed "Coancestry θ = 0.000" (`verify/round29/vc_after_earlier_files/dnamixlr_th2_menu.png`). The comment now says so; the code did not change.
3. **The header.** The title line (line 4) says `beta ver02`, and a new entry heads the history (lines 38 to 44).

No other line changed. The file has 3,496 lines (ver01 had 3,485).

## For the book

- No menu item moved, and no page changed. Only the last words of the worked example's note changed.
- Draft 129 of the book, the newest draft read in this session, quotes neither the old note nor the new one. The newest draft was not at hand to check.

## Checks

- `verify/round29/verify_round29_boxes_v1.py` (one script for the round's four programs; its output is beside it). For DNAMixLR: T1 (only the note, the comment on `dmThS` and the header changed, and `make_round29.py` writes the file byte for byte from ver01 on main), T2 (the label), T4 (the note shows θ as `dmThS` gives it, ends ", as Results shows." and takes five lines at most, for θ = 0, 0.01, 0.03, 0.4999, 0.000000025, the longest forms 0.0000000010, 0.0000000099 and 0.0000000100, 0.00000000003, which shows as 0.000, and 0.000123456789), T4b (the comment on `dmThS`, counted over 2,202 values of θ: the form its comments describe for each, 0.000 below 0.000000001, and ten decimals at most), T7 (the model gives the Virtual Calculator's count of lines for the old note), T8 and T9 (the monkey: 300 runs, every one OK, and no box over five lines in the first 100), T10 (a run with nothing but Esc ends with no warning), T11 (the Virtual Calculator, below) and T12 (every box of the fleet at its widest).
- `tools/ppl_gate_v1e.py` against ver01 (`verify/round29/gate_DNAMixLR_beta_ver02.txt`): PASS, with the same tally as ver01.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 29 Nov 2026: Program Catalog, Edit, Check at 09:07 under the name DNAMixLR_beta_ver02: "No errors in the program". That Checked file was collected before anything ran, and starter pack v31 holds it. Then Coancestry θ = 0.000000025 and Load the worked example, and Coancestry θ = 0.0000000099 and Load the worked example (`verify/round29/vc_after.py`; captures in `verify/round29/vc_after/`): each note took five lines and ended "as Results shows.", and the lines are the ones the model gives the harness's text for the same keys (`verify/round29/vc_after_check.txt`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes two minutes:

1. Send it with the Prime Loader (v2v), by the cable, or put `DNAMixLR_beta_ver02.hpprgm` on with the Connectivity Kit. Shift, Program: `DNAMixLR_beta_ver02` is listed, and neither `DNAMixLR_beta_ver01` nor `DNAMixLR`.
2. Run it, choose Coancestry θ, type 0.000000025, Enter.
3. Choose Load the worked example: the note's last line ends "as Results shows.", and nothing is cut.

## Unresolved

- Not yet on a G1 or a G2.
- A box's five lines and its width of 225 pixels were measured on the Virtual Calculator only; whether a G1's or a G2's box wraps its words at the same width has not been seen.
