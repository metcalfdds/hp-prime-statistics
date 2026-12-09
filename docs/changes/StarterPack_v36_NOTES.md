# Starter pack v36: notes (9 December 2026)

Built by `tools/make_starter_pack_v9.py v36 --kit KIT --checked FOLDER`, with the 64 checked files of v35 as the folder. SHA-256 of the zip begins `9db715a3c388`.

## Why

Round 76 (9 December 2026, afternoon). The pack's instructions said "In the Program Catalog, tap the program, then tap Run", and a tap on a program's name opens the program's text in the editor instead of running the program. Roger saw it on his iPad ("in the Programs list if i select the program with up/down arrows and click Run it runs. If I just tap on the screen it goes to Check"), and the Virtual Calculator did the same. `verify/round76/README.md` is the round's account.

## What changed

- **Two sentences of `READ_ME_FIRST.txt`, and of the pack's page, `starter-pack/README.md`.** "In the Program Catalog, move the highlight to the program with the up and down arrow keys, then tap Run. Do not tap the program's name, because a tap opens the program's text instead of running the program; if that happens, press Esc, then tap Run." And, for a program that ever says Syntax Error: "move the highlight to it, tap Edit, tap Check, tap OK, press Esc, then tap Run."
- **The first line of `READ_ME_FIRST.txt`**: v36, 2026-12-09.
- **Nothing else.** The other 68 files of the zip (the 63 programs, the app's three files, the bonus and `Sample data (optional)/M1.hpmat`) are v35's, byte for byte (`verify/round76/pack_compare.py`, whose output is beside it). The builder is v9, which is v8 with those two sentences.

## What has been tested

The builder read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each: "checked files: 64 of 64" (`verify/round76/pack_v36_output.txt`). No program was Checked again, because no program changed: each file is the one that the Virtual Calculator wrote back in the program's own round. On the Virtual Calculator a tap on a name opened the program's text, Esc went back with the program highlighted, and Run ran it (`verify/round76/vc_record_r76.txt`). **Not tried on a G1 or a G2:** whether a tap on a name opens the text there too.

## What the version means for someone who copies the pack by hand

Nothing on the calculator changes: every program file of v36 is the file of v35. Only the instructions are different, so a person who has v35 on a calculator needs nothing from v36 but the new way to start a program.
