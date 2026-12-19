# Round 92 (19 December 2026): the current-version check catches up with the site

No program changed.

Pull requests #106 to #108, merged on 19 December 2026, gave the Prime Loader the twelve Math Labs of `math-theory-claude/` (Prime Loader v3j) and rewrote the front README, which now links the starter pack by its fixed address, https://metcalfdds.github.io/hp-prime-statistics/starter-pack/, and not by the zip's name. `tools/current_check_v2.py` then ended "2 failed" on `main`: C2 (the README links no pack) and C4 (12 files of the Loader page are not the pack's: the Math Labs). Both were changes made on purpose, so the check was behind, not the site.

- `tools/current_check_v3.py`: C2 takes the README's link to the fixed address (which C6 checks sends the browser to the one pack), so long as the README names no other pack; C4 lets the Loader page carry the Math Labs when each is its file of `math-theory-claude/MathLabs_hpprgm.zip`, byte for byte, and every file of that zip is in the page. On this branch, merged with `main` at 35d77c4: 0 failed.
- `current_check_test_v3.py`, from round 89's test: the sixteen cases, among them T5b (the README links neither the pack nor its address), T13 (a Math Lab changed after the page was built) and T14 (a Math Lab taken out of the zip): 16 PASS, 0 failed (`current_check_test_v3_output.txt`).
- `CLAUDE.md` and `verify/README.md` name v3.
