# Starter pack v56: notes (28 December 2026)

Built by `tools/make_starter_pack_v10.py v56 --kit KIT --checked FOLDER`. SHA-256 of the zip begins `f996f484a820`.

## Why

Round 143 took seven more programs into `programs/`, the seven that were candidates until then (Roger, 28 December 2026, 19:54, to the Claude chat that wrote BetaDistLab: "Put them all in please"). `verify/round143/README.md` is the account of the round and of the tests.

## What changed

- **Seven more program files**, in the table below. The pack holds 72 programs and the bonus, Sudoku.
- **The other 65 programs' files and Sudoku's** are v55's, byte for byte.
- **`READ_ME_FIRST.txt`** names v56, counts 72 programs, and its table lists the seven.
- **The sample data** (`M1.hpmat`) is v55's, byte for byte.

| Program | Version | SHA-256 of its file begins |
|---|---|---|
| BetaDistLab | beta ver02 | `adeae36d721a` |
| BloodLab | beta ver03 | `8f5e2c37bee2` |
| DamagesLab | beta ver03 | `f24f25b8df8c` |
| DisparityLab | beta ver03 | `43aa349d4daa` |
| EyewitnessLab | beta ver03 | `18d3e2ea5e6d` |
| JuryLab | beta ver04 | `3ea75119066a` |
| MatchLab | beta ver03 | `152d5929bcd0` |

## What has been tested

- No program text changed in this round, so no file had to be Checked again. Each of the seven new files is the file that a Virtual Calculator wrote back after Check while the program was a candidate, collected before anything was run on it. Those files are in the zips of `verify/round143/checked/`.
- The build, with `--checked`, read every one of the 73 checked files' source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round143/pack_v56_output.txt`). The checked files of the other 65 programs and of Sudoku were taken from pack v55.
- `verify/round143/compare_downloads.py` opened the finished zip and compared it with the repository again, 73 of 73, with the seven checked zips, and with pack v55: seven programs are new, and the other 65 and Sudoku did not change.
- The seven new files were taken out of the finished zip and put on a factory-clean Virtual Calculator. Each ran from the Program Catalog with no Check, and showed its opening page and, after one key, its first working page (`verify/round143/vc/`, 14 pictures).

**Not tried on a G1 or a G2** as this pack. None of the seven new programs has run on a real HP Prime, an iPhone or an iPad.
