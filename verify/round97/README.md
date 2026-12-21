# Round 97 (20 December 2026): the Prime Loader v3n, a renamed program's old names in the steps done by hand

Codex reviewed pull request #113 (round 95) and left one finding (P2, on `prime-loader/build_loader_v3l.py`, line 380): `RENAMED` put DrugSampLab's old names, SeizureLab, ExhibitLab and ExhibitLab_beta_ver01, among its older names, so the Virtual Calculator's load and the cable take those copies off; but Firefox's unpacking step (`#manualolder`) and the Connectivity Kit's paragraph on older copies (`#kitroute`) described an older copy only as "the same program under a name without its version label, or with an earlier label" (`OLDERDEF`), which those names are not. A student following those steps could keep `ExhibitLab_beta_ver01` beside `DrugSampLab_beta_ver02`, two programs with the same `sz_` routines. Pull requests #113 and #114 were merged before the finding was taken up, so the gap was on the site in v3l and v3m. Roger to Claude, 20 Dec 2026: "Open it".

## The Prime Loader v3n

- `make_v3n.py` made `prime-loader/build_loader_v3n.py` and `loader_template_v3n.html` from v3m's by exact replacements. The build puts `RENAMED` into the catalog as `renamed` (old names, oldest first). The template's `renamedNote()` turns it into one sentence, which `buildList()` puts into a new span in each of the two places: `renamedfiles` in `#manualolder`, after the example and before "Delete each older copy", and `renamednames` at the end of the Kit's paragraph. The sentences, as the built page shows them:
  - Firefox: "DrugSampLab was called ExhibitLab, and SeizureLab before that, so ExhibitLab_beta_ver01.hpprgm, ExhibitLab.hpprgm and SeizureLab.hpprgm are older copies of it too."
  - the Kit: "DrugSampLab was called ExhibitLab, and SeizureLab before that, so ExhibitLab_beta_ver01, ExhibitLab and SeizureLab are older copies of it too."
  These match what the starter pack's instructions already say (`tools/make_starter_pack_v10.py`, `renamed_sentence`).
- `build_loader_v3n_output.txt`: the same as v3m's but the page's size (4,138,613 bytes). The page's catalog differs from v3m's only in `renamed` and `loader`, and its 78 embedded files are v3m's byte for byte (starter pack v45). `tools/make_site_pages_v1.py` wrote `program-index/` and `math-labs/` again. The v3m page, build and template are gone; its test stays.
- `current_check_output.txt`: `tools/current_check_v3.py`, 0 failed (the site's Prime Loader is v3n and carries pack v45 file for file).
- `jsdom_check.js` and `jsdom_check_output.txt`: the built page run in jsdom (no browser), printing `CAT.renamed`, DrugSampLab's older names and the two paragraphs as the page fills them in, with no script error.

## The Loader's test

`make_test_v3n.py` makes `prime-loader/tests/test_loader_v3n.js` from v3m's: the page's version (v3n); a check that `CAT.renamed` is DrugSampLab's three old names and that they end its older names; the check that reads `#manualolder` word for word now expects the new sentence; and the check of the Kit's paragraph now asks for its sentence too. No program changed, so the cable's counts are v3m's. No check is dropped or loosened.

## Not run in this round

The cloud session that made this round could not download a browser for Playwright, so `test_loader_v3n.js` and `tools/pages_a11y_v1.js` have not run on v3n. Both should end 0 FAIL before this is merged; the a11y run is not expected to change, because the new words are plain text inside paragraphs that were already there.

**Run afterwards, on Windows (20 December 2026, after the merge, on main at a2e4583):** both ended 0 FAIL. `test_loader_v3n_output.txt` is the Loader's test: 194 PASS, 0 FAIL. `pages_a11y_v1_output.txt` is the accessibility check of the Prime Loader v3n and the Data Loader v11: 32 PASS, 0 FAIL. Node.js and Playwright were set up as for rounds 95 and 96.

## Left as it was

The sentences above the steps (`#effect`) for the Kit and Firefox still describe an older copy by `OLDERDEF` alone; each sends the student to the steps below, which now name the old names.
