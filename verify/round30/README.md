# Round 30: the five candidates into `programs/` (29 November 2026, afternoon)

Roger, 29 November 2026, 13:17, asking for the book's Draft 140: "now with the new program additions, do an extremely thorough sweep again". Asked whether the five new advanced programs should go to students now or wait for a calculator, he chose "Book and Loader now (Recommended)": the book counts 36 *Statisticles*, and in the same round the five go into the starter pack and the Prime Loader, each marked as not yet run on a G1 or a G2.

The five are OCLab (operating characteristic curves and power curves, round 24), BayesLab (a prior, the data and the posterior, round 25), RegressLab (multiple and polynomial regression, round 26), SampleLab (random samples, random assignment and made-up data, round 27) and DescribeLab (grouped data, round 28). Each was written, gated, verified, monkey-tested, Checked and run on the Virtual Calculator in its own round, as a candidate in `candidates/`. **None of them has run on a G1 or a G2.**

## What the round made

| File | What it is |
|---|---|
| `make_round30.py` | Moves the five sources from `candidates/` into `programs/` (`git mv`; the script stops if a file is not byte for byte the candidate) and their checked files' zips into `checked/` here, because `programs/` holds sources only; points the five verify scripts, and the builds of rounds 26 to 28 that three of them run, at the new places; and with `--checked FOLDER` writes the checked files for the starter pack's second pass: starter pack v31's own (its 30 programs, the app and the bonus) and the five out of their zips. |
| `checked/` | The five zips, each with the file that the Virtual Calculator wrote back after one Check in the program's own round, collected before anything was run (`OCLab_beta_ver01_checked.zip` and so on). |
| `make_pack_tool_v8.py` | `tools/make_starter_pack_v8.py` from v7, by exact replacements: v7's instructions typed "not one of the 31" for the bonus, and v8 counts the programs; v8's page names the next pack's number in "Building it again", where v7 named v31 whatever it built. |
| `pack_v32_pass2_output.txt` | The second pass of the builder: all 37 files (35 programs, the app and the bonus) read back the same as their sources, and each one a checked file. |
| `make_v2w.py` | The Prime Loader v2w (`prime-loader/build_loader_v2w.py`, `loader_template_v2w.html`, `tests/test_loader_v2w.js`) from v2v's, by exact replacements: the five in the build's table with a line each of what it does, the chapter list's "still to come" emptied for Chapters 1 to 3 (SampleLab and DescribeLab are written now, as advanced programs), and the test's counts for 36 programs. |
| `build_loader_v2w_output.txt` | The build: 36 of 36 files checked, 2,774,282 bytes. |
| `make_usbtest_r30.py` | The cable's own test (`prime-loader/usb/tests/test_usb_core_v3d.js`), in place: four checks that count the whole fleet (A14, A18, F1, F2) count the 36. |
| `make_ll_v7zzi.py` | Lessons Learned v7zzi from v7zzh. |
| `gate/` | The gate's output for each of the five in `programs/`, with the fleet check over the 36. |
| `pages_a11y_r30_output.txt`, `data_loader_page_check_v9_output.txt` | The two pages' checks with the new Prime Loader. |

The documents changed by hand in this round: the front `README.md`, `START_HERE.md`, `CLAUDE.md`, `index.html`, `candidates/README.md`, `docs/README.md`, `docs/test-status.md`, `prime-loader/README.md`, `tools/README.md`, `verify/README.md`, the five change notes (a paragraph at the top of each) and `docs/changes/StarterPack_v32_NOTES.md`.

## The checks

- **The five verify scripts, after the move:** OCLab 94 checks, BayesLab 84, RegressLab 54, SampleLab 88 and DescribeLab 53, 0 failed in each (their saved outputs in `verify/` are these runs).
- **The gate** on each of the five in `programs/`: the kit's lint 0 errors, the hard errors of `ppl_check` none, and the fleet's names over 36 files, 0 collisions; PASS for each (`gate/`). The "PARSE FAIL" on an `EXPORT` line is the kit interpreter's limit with file-level variables after an EXPORT list, as for every program of the fleet. `tools/fleet_names_v2.py` over the 36 and the bonus: 0 collisions; `tools/case_scan_v2.py` on each of the five: nothing found; `tools/screen_text_v1.py` over the 36: 0 places against the rules.
- **Starter pack v32:** every file of v31 is in v32 byte for byte but `READ_ME_FIRST.txt` (its first line, the five new rows of its table, and "not one of the 36 Statisticles"), and the five new files are their zips' checked files byte for byte (`docs/changes/StarterPack_v32_NOTES.md`).
- **The Prime Loader v2w:** `tests/test_loader_v2w.js`, **188 PASS, 0 FAIL**. The first run of the test gave 187 PASS and 1 FAIL: one count of v2v's test, the 30 programs that travel by cable in the check of what the cable takes off before Chapters 1–3, was not among the counts that `make_v2w.py` changed; the script changes it now, and the page itself was the same, byte for byte, in both builds.
- **The cable's own test**, with a reference made again from `programs/` (`kit_reference_v2.py`): 95 PASS, 0 FAIL. Before `make_usbtest_r30.py` it gave 91 PASS and 4 FAIL, the four checks that count the whole fleet; every check of the cable's behaviour passed, the five new programs' messages among them. One of the four counts moved because of round 29, which did not run this test: AgreeLab beta ver02 is 131,397 characters, 257 reports of a G2 without compression, where beta ver01, 130,106 characters, fitted in 255.
- **The two pages:** `tools/pages_a11y_v1.js` 32 PASS, 0 FAIL; the Data Loader's `tests/page_check_v9.js` 50 PASS, 0 FAIL; `tools/current_check_v1.py` 0 failed.

## What the round taught (Lessons Learned v7zzi)

- **A file that moves takes its paths with it** (rule 51). After the first move, three of the five verify scripts stopped: each of them checks that its program is what its round's build writes, and that build reads an earlier candidate's source from `candidates/` (RegressLab's build reads BayesLab's helpers, SampleLab's reads RegressLab's, DescribeLab's reads SampleLab's). Step 3b of `make_round30.py` points the three builds at `programs/`, and all five scripts pass.
- **A test that counts the fleet must run when the fleet changes.** The cable's own test still counted round 23's fleet, because round 29 did not run it.

## Not yet seen on a calculator

Any of the five on a G1 or a G2, by the cable or by the Connectivity Kit. Each change note's device checklist is still to be worked through.

## To do it again

```
python3 verify/round30/make_round30.py --checked /tmp/r30_checked
python3 verify/round30/make_pack_tool_v8.py
python3 tools/make_starter_pack_v8.py v32 --kit $HPKIT --out /tmp/r30_pass1        # the first pass
python3 tools/make_starter_pack_v8.py v32 --kit $HPKIT --checked /tmp/r30_checked   # the second pass
python3 verify/round30/make_v2w.py
python3 prime-loader/build_loader_v2w.py starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip --kit $HPKIT
(cd prime-loader && node tests/test_loader_v2w.js PrimeLoader_v2w.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip)
python3 verify/round30/make_usbtest_r30.py
(cd prime-loader/usb/tests && python3 kit_reference_v2.py /tmp/r30ref && node test_usb_core_v3d.js /tmp/r30ref)
python3 verify/round30/make_ll_v7zzi.py
python3 tools/current_check_v1.py
```

The moves and the replacements are done once: run again, `make_round30.py` finds the files in their new places and changes nothing, and the scripts that make a new version from an old one stop when the old one is gone, as each of them must.
