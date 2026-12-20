# Round 93 (19 December 2026): ErrorRate beta ver03, starter pack v43, Prime Loader v3k

Roger, 19 December 2026, 15:36: "go for it", to the next step named in the BUS (the Statisticles AI Workflow & Handoff Plan): ErrorRate's help page should say that it has run on his G1.

## ErrorRate beta ver03

Help page 10, "Three engines", ended "It has run on the Virtual Calculator." It now ends "It has run on the Virtual Calculator and on an HP Prime G1." Beta 1j went onto Roger's G1 by the Prime Loader's cable on 18 November 2026 (Loader v2g, `prime-loader/usb/logs/PrimeLoader_v2g_G1_Edge_2026-11-18_1659.txt`), and he reported that ErrorRate and TrendTest ran (`prime-loader/usb/README.md`, "What ran afterwards"). Since beta 1j one statement was added (beta 1k: the four Home settings), with the label (ver01) and words on the screen (ver02).

**A correction to the BUS entry of 19 December 2026:** that entry said that beta 1k ran on the G1. It was beta 1j (115,298 characters in the log, beta 1j's length at 98b4b7d less its last newline; beta 1k is dated 22 November, four days later), and beta 1k added the Home-settings line to it.

- `make_errorrate_ver03.py` builds it from beta ver02 by exact replacements: the label, a version note, the header's status sentence, the credit for AI assistance in the house's words, and the help line (272 px of the 296 its `TEXTOUT_P` allows).
- `../verify_ErrorRate_beta_ver03.py`: 21 passed, 0 failed (its output is beside it), with 300 runs of the monkey test (`monkey_ErrorRate_beta_ver03.txt`).
- `gate_ErrorRate_beta_ver03.txt`: PASS, the kit's lint 0 errors.
- The Virtual Calculator (`vc/vc_record.txt`): Check, "No errors in the program"; the checked file, collected before anything ran, is `checked/ErrorRate_beta_ver03_checked.zip`; a tour showed help page 10 with the new line whole (`vc/t05_help10.png`).
- `docs/changes/ErrorRate_beta_ver03_CHANGES.md` has the lines and the device checklist.

## Starter pack v43

Two passes (`pack_v43_pass1_output.txt`, `pack_v43_pass2_output.txt`): every file is v42's but ErrorRate's and `READ_ME_FIRST.txt`. `docs/changes/StarterPack_v43_NOTES.md`. `tools/make_pack_index_v1.py` wrote `starter-pack/index.html` again.

## The Prime Loader v3k, and its test

- `make_v3k.py` made `prime-loader/build_loader_v3k.py` and `loader_template_v3k.html` from v3j's (names and a version note); `build_loader_v3k_output.txt`. The largest Sample, Sample 5 (Volume III), is 1,458,091 characters, under the hard limit of 1,500,000. `tools/make_site_pages_v1.py` wrote `program-index/` and `math-labs/` again from the new page.
- **The Loader's test was behind the page.** Pull request #107 (19 December 2026) gave the page new words, and nobody had brought `tests/test_loader_v3i.js` along, so run on v3k it failed 22 checks (170 PASS; that run's record was overwritten by a second run that stopped at once, because the baseline below held the test's port), and run on main's v3j with pack v42, before any change of this round, it fails the same checks less the cable's counts, 21 of 192 (`test_loader_v3j_baseline_output.txt`). `make_test_v3k.py` makes `tests/test_loader_v3k.js` from it by exact replacements, each new expected text the one the page shows; no check is dropped. `test_loader_v3k_output.txt` is its run on v3k and pack v43: 192 PASS, 0 FAIL. `pages_a11y_output.txt`: the accessibility check of the two pages.
- The cable's own test: `make_usbtest_r93.py` gives A18, F1 and F2 the new counts (6,658,074 characters, 211,457 reports of a G1, 13,052 of a G2): 92 PASS and 3 FAIL before (`usbtest_before_output.txt`), 95 PASS after (`usbtest_after_output.txt`).
- `current_check_output.txt`: `tools/current_check_v3.py`, 0 failed.
