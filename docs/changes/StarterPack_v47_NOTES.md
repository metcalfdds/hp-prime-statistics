# Starter pack v47: notes (21 December 2026)

Built by `tools/make_starter_pack_v10.py v47 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `15d46392358f`.

## Why

Round 100 (21 December 2026), the usability check of Volumes II, III and IV. A form on the HP Prime shows about 100 pixels of a label and cuts the rest to "...", and three programs had labels too long for that room. EpiStats is beta ver03, DNAMixLR beta ver04 and BurrLab beta ver03, with every label of their forms whole:

- **EpiStats**: Incidence Rate Analysis read "Person-Time ..." twice; its labels are "Cases (exp):", "Cases (unexp):", "Time (exp):" and "Time (unexp):". The Values form of Risk Analysis and three Sample Size forms have shorter labels too (`docs/changes/EpiStats_beta_ver03_CHANGES.md`).
- **DNAMixLR**: the form for a locus read "Alleles in the ..."; it asks "Alleles seen:", and the forms of typed persons and of who contributed ask "Victim?", "Suspect?", "Third person?" and "Unknowns:" (`docs/changes/DNAMixLR_beta_ver04_CHANGES.md`).
- **BurrLab**: the seed form asks "Seed:" and How rare is this? asks "Observation x:" (`docs/changes/BurrLab_beta_ver03_CHANGES.md`).

`verify/round100/README.md` is the round's account.

## What changed

- **The three programs' files**, `EpiStats_beta_ver03.hpprgm`, `DNAMixLR_beta_ver04.hpprgm` and `BurrLab_beta_ver03.hpprgm`, in the places of the older files. Each is the file that the Virtual Calculator wrote back after one Check, collected before anything was run (`verify/round100/checked/`).
- **`READ_ME_FIRST.txt`** names v47, and its table gives the three programs' new labels. Its step 2 is v46's: an older copy of any of them has a lower number in its label, which step 2's rule already covers.
- **Nothing else.** Every other file of the zip is v46's, byte for byte: the other 61 programs, the bonus and the sample data (63 entries compared by SHA-256).

## What has been tested

The first pass built the pack without checked files. The three programs' files from that pass (590,534, 318,962 and 415,060 bytes; the same bytes, by SHA-256, as the files Checked) went onto the Virtual Calculator, one at a time, with the calculator closed, and were Checked there under their labeled names: "No errors in the program" each (`verify/round100/vc/vc_record.txt`). The calculator was closed and each file (617,738, 334,050 and 475,634 bytes) was copied back before anything ran. The second pass, with `--checked`, read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each: 65 checked lines (`verify/round100/pack_v47_pass2_output.txt`).

**Not tried on a G1 or a G2** as this pack.
