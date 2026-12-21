# Starter pack v46: notes (20 December 2026)

Built by `tools/make_starter_pack_v10.py v46 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `ef25b6246a85`.

## Why

Round 99 (20 December 2026), the usability check of Volume I's programs. Norm3, TTestLab and TTestLabG are beta ver02:

- **Norm3**, Run from the Program Catalog, shows its three-number form at 0, 0, 0; OK there now draws N(0, 1) with x0 = 1, where beta ver01 said only "σ must be > 0" (`docs/changes/Norm3_beta_ver02_CHANGES.md`).
- **TTestLab** and **TTestLabG**: Esc in "Which test?", in the flowchart, in a form or in a tails menu now comes back to the main menu, where beta ver01 ended the program. TTestLab is the advanced version; TTestLabG is built from it (`docs/changes/TTestLab_beta_ver02_CHANGES.md`, `docs/changes/TTestLabG_beta_ver02_CHANGES.md`).

`verify/round99/README.md` is the round's account.

## What changed

- **The three programs' files**, `Norm3_beta_ver02.hpprgm`, `TTestLab_beta_ver02.hpprgm` and `TTestLabG_beta_ver02.hpprgm`, in the places of the beta ver01 files. Each is the file that the Virtual Calculator wrote back after one Check, collected before anything was run (`verify/round99/checked/`).
- **`READ_ME_FIRST.txt`** names v46, and its table gives the three programs as beta ver02. Its step 2 is v45's: an older copy of any of them has a lower number in its label, which step 2's rule already covers.
- **Nothing else.** Every other file of the zip is v45's, byte for byte: the other 61 programs, the bonus and the sample data (63 entries compared by SHA-256).

## What has been tested

The first pass built the pack without checked files. The three programs' files from that pass (112,780, 228,276 and 225,452 bytes; the same bytes, by SHA-256, as the files Checked) went onto the Virtual Calculator, one at a time, with the calculator closed, and were Checked there under their labeled names: "No errors in the program" each (`verify/round99/vc/vc_record.txt`). The calculator was closed and each file (114,436, 242,527 and 239,309 bytes) was copied back before anything ran. The second pass, with `--checked`, read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each: 65 checked lines (`verify/round99/pack_v46_pass2_output.txt`).

**Not tried on a G1 or a G2** as this pack.