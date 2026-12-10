# Round 79: FinanceLab beta ver11, starter pack v37 and the Prime Loader v3d (9 December 2026, evening)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

ChatGPT's review of the book's business section found two places where FinanceLab's help says more than is true, and proposed new words (`editorial/integration/FinanceLab_Help_wording_proposals_2026-12-09.md` in the private manuscript repository). The program and its help are Claude's to change. This round makes **FinanceLab beta ver11** with those two corrections, and with new names for the local variables of 16 routines, a piece of work that round 72 left for FinanceLab's next version. What changed, and everything that was checked, is in `docs/changes/FinanceLab_beta_ver11_CHANGES.md`.

A program of the main set changed, so the starter pack (v37) and the Prime Loader (v3d) were built again. This round waits on the working branch, `claude/round77-chaoslab`, with rounds 77 and 78, for the next day's pull request, because the rule is one pull request a day at most.

## The files

| File | What it is |
| --- | --- |
| `../../programs/FinanceLab_beta_ver11.txt` | the program, 7,593 lines; beta ver10 left `programs/` (git keeps it, at `919072e`) |
| `make_financelab_ver11.py` | builds beta ver11 from beta ver10 by 8 exact replacements and new prefixes for the locals of 16 routines (127 names) |
| `gate_FinanceLab_beta_ver11.txt` | the gate: PASS, with the same counts of notes and warnings as beta ver10's |
| `make_verify_ver11.py`, `verify_w_part.py`, `../verify_FinanceLab_beta_ver11.py`, `../verify_FinanceLab_beta_ver11_output.txt` | the verify script, written from beta ver10's with a part W, and its output |
| `monkey_FinanceLab_beta_ver11.txt`, `monkey_ver11_a.jsonl`, `monkey_ver11_b.jsonl`, `monkey_merge.py` | the monkey test: 1,000 runs of 120 random events, 1,000 OK, run in two halves by `tools/monkey_chunks_v1.py`, which writes each run as it ends, because the container was restarted twice while `monkey_v1b.py` ran in one piece; the seeds are `monkey_v1b.py`'s own |
| `vc_record_r79.txt`, `vc_check_ver11.png`, `vc_tour.py`, `vc_financelab_ver11/` | the Check and the tour on the Virtual Calculator: the record, the tour's script, 20 captures and the tour's log |
| `checked/FinanceLab_beta_ver11_checked.zip`, `make_checked_zip.py`, `make_checked_zip_output.txt` | the file that the Virtual Calculator wrote back after Check, collected before anything ran; it is also the checked file of starter pack v37 |
| `../../starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip`, `pack_v37_output.txt`, `pack_v37_sha256.txt` | starter pack v37, built with `--checked` ("checked files: 64 of 64"); v36 left `starter-pack/` |
| `pack_compare.py`, `pack_compare_output.txt` | v37 beside v36: every file but FinanceLab's and the instructions is v36's, byte for byte |
| `make_v3d.py`, `build_loader_v3d_output.txt`, `../../prime-loader/tests/test_loader_v3d_output.txt` | the Prime Loader v3d, v3c's page built from pack v37, and its test |
| `pages_a11y_output.txt` | `tools/pages_a11y_v1.js` on the Prime Loader v3d and the Data Loader: 32 PASS, 0 FAIL |
| `current_check_output.txt` | `tools/current_check_v1.py`: one labeled file for each program, the pack, the Loader and the Data Loader agree |
| `make_docs_r79.py` | writes FinanceLab beta ver11, pack v37 and the Loader v3d into the READMEs, the test status and CLAUDE.md |

## What was found

- **Both of ChatGPT's points were right.** A BASIS below SALV is refused because this model of depreciation cannot describe an asset whose value increases, and not because no asset can be worth more at the end than it cost. And the fitted M of LOG and EXP can be below 0, so the curves can fall. Part W of the verify script checks the new words against the program's own fits and curves.
- **22 local variables were spelled like a routine or a file-level variable of another program.** None of them could clash on the calculator, because a local variable belongs to its routine. All of them are gone now, and part W checks every local of FinanceLab against every other program, and checks that each renamed routine, with its old prefix put back, is beta ver10's character for character.
- **On a form of one field, Enter after the typed digits closes the form as OK does.** The tour's first run tapped OK as well, which closed the box of the refusal before its capture, and every later step of that run was one key off; the second run sends Enter alone (`vc_record_r79.txt`).

## Not yet done

No G1 or G2 has run FinanceLab beta ver11. The change note has a device checklist of five steps.
