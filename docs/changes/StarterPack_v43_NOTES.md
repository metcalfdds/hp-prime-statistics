# Starter pack v43: notes (19 December 2026)

Built by `tools/make_starter_pack_v9.py v43 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `c6c08c962578`.

## Why

Round 93 (19 December 2026). ErrorRate has a new version, beta ver03, whose help page 10 says that it has run on an HP Prime G1 as well as on the Virtual Calculator (`docs/changes/ErrorRate_beta_ver03_CHANGES.md`). `verify/round93/README.md` is the round's account.

## What changed

- **ErrorRate's file is beta ver03's**, `ErrorRate_beta_ver03.hpprgm`, in the place of `ErrorRate_beta_ver02.hpprgm`. It is the file that the Virtual Calculator wrote back after one Check, collected before anything was run (`verify/round93/checked/`).
- **`READ_ME_FIRST.txt`** names v43 and ErrorRate's new label.
- **Nothing else.** Every other file of the zip is v42's, byte for byte: the other 63 programs, the bonus and the sample data.

## What has been tested

The first pass built the pack without checked files; ErrorRate's file went onto the Virtual Calculator, with the calculator closed, and was Checked there under its labeled name: "No errors in the program" (`verify/round93/vc/vc_record.txt`). The calculator was closed and the file was copied back before anything ran. The second pass, with `--checked`, read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each (`verify/round93/pack_v43_pass2_output.txt`). The checked files of the 63 programs that did not change, and of the bonus, are the files of pack v42.

**Not tried on a G1 or a G2** as this pack; ErrorRate's beta 1j ran on Roger's G1 on 18 November 2026.

## What the version means for someone who copies the pack by hand

ErrorRate has a new name, because the version is part of the name. The pack's instructions begin with moving the older copies out of the calculator's folder (here `ErrorRate_beta_ver02.hpprgm`); the Prime Loader takes them off by itself.
