# Round 98 (20 December 2026): the Math Lab BenfordLab_Claude becomes FirstDigitLab_Claude, and the Prime Loader v3o

Volume III has a Statisticle called BenfordLab, about fraud in money amounts. The Math Labs had BenfordLab_Claude, about the leading digits of powers, Fibonacci numbers, factorials and a student's own list. Those are two different programs with names a student could mix up. When Roger answered the volume lists on 20 December 2026 he said "rename one" (recorded in the BUS, the Statisticles AI Workflow & Handoff Plan). The Math Lab is the one renamed, because the book and the website use the Volume III program's name. Its new name says what it counts: the first digit.

## FirstDigitLab_Claude 1.01

- `make_firstdigit.py` makes `math-theory-claude/FirstDigitLab_Claude.txt`, `_notes.txt` and `_web.html` from BenfordLab_Claude's three files (from git, now that they are gone) by exact replacements, each counted. The changes:
  - the name, in 15 places in the program, 4 in the notes and 6 in the web page;
  - the menu's title, "FirstDigitLab: Benford's Law";
  - the five Home variables it leaves, `BL_N`, `BL_Counts`, `BL_Chi2`, `BL_P` and `BL_MAD`, which are now `FDG_N`, `FDG_Counts`, `FDG_Chi2`, `FDG_P` and `FDG_MAD`;
  - a version note at the head of the program and of the notes.

  Nothing else changed. The new variable names mean an old copy left on a calculator cannot clash with the new one: two programs may not export the same name. `FD_` was taken (FieldLab's `FD_VALS`); no program of the repository uses `FDG_`. The routines inside keep their `BL` prefix, because they are local to the program.
- `lint_FirstDigitLab_Claude_output.txt`: hp-prime-kit's lint, 0 errors. Its 47 warnings are the same ones BenfordLab_Claude 1.0 had (40 textout-width, 7 local-limit), three lines further down.
- The Virtual Calculator (`vc/vc_record.txt`):
  - Check gave "No errors in the program".
  - The checked file, collected before anything ran, is `checked/FirstDigitLab_Claude_checked.zip` (48,986 bytes).
  - A short run showed the menu (`vc/t04_menu.png`) and Powers of 2 to 2^1,000 (`vc/t07_powers_result.png`): n = 1,000 and chi-square 0.16, the check value of the notes.
  - Leaving the lab returned 0.158500578294 (`FDG_Chi2`).
  - The longest new title, "FirstDigitLab_Claude: Simulated Amounts", ends near x = 214 of the 320-pixel screen.
  - Then the file was taken out of the calculator's folder again, which holds the 27 programs it held before.
- `make_mathlabs_zip.py` writes `math-theory-claude/MathLabs_hpprgm.zip` with FirstDigitLab_Claude.hpprgm (the checked file) in BenfordLab_Claude.hpprgm's place. The other eleven files are unchanged, byte for byte.
- `math-theory-claude/README.md` has the new name in its table and a paragraph on the rename.

## The Prime Loader v3o

- `make_v3o.py` made `prime-loader/build_loader_v3o.py` and `loader_template_v3o.html` from v3n's by exact replacements.
  - **The Math Labs list.** The build's `LABS` has FirstDigitLab_Claude (version 1.01) in BenfordLab_Claude's place.
  - **Older names.** A Math Lab had no older names (v3j), because the Math Labs carry no version label. A new `LAB_RENAMED` gives FirstDigitLab_Claude one, BenfordLab_Claude, in all three lists: `older`, `olderfiles` (`BenfordLab_Claude.hpprgm`) and `oldercable`. That is how v3l handled DrugSampLab's old names. The page's `olderFiles()` and `olderNames()` already read every program it sends, the Math Labs among them. So when the Math Labs go on, the Virtual Calculator's load moves an old copy into the backup, and the cable takes it off.
  - **The steps done by hand.** `LAB_RENAMED` also goes into the catalog's `renamed`. So Firefox's unpacking step and the Connectivity Kit's paragraph add, after DrugSampLab's sentence: "FirstDigitLab_Claude was called BenfordLab_Claude, so BenfordLab_Claude.hpprgm is an older copy of it too."
  - The template's only other changes are two comments. v3n's build, template and page are gone, as v3m's went in round 97.
- `build_loader_v3o_output.txt`: the same as v3n's, except:
  - the Math Labs are 415,556 characters by the cable (329 more);
  - the page is 4,139,451 bytes.
- `catalog_diff_v3o.py` and its output compare the two built pages:
  - **The catalog** differs only in `labs` and `labs_checked` (BenfordLab_Claude out, FirstDigitLab_Claude in), `renamed` and `loader`. The other eleven labs are as before.
  - **The embedded files** are v3n's 78, but that FirstDigitLab_Claude.hpprgm takes BenfordLab_Claude.hpprgm's place. Each embedded Math Lab is the Math Labs zip's, byte for byte.
  - **The rest of the page** differs in the two comments only.
- `tools/make_site_pages_v1.py` wrote `math-labs/` and `program-index/` again. The Math Labs page lists FirstDigitLab_Claude, with links to its program and its web page, and both pages name v3o as their source.
- `current_check_output.txt`: `tools/current_check_v3.py`, 0 failed. Among its checks: the site's Prime Loader is v3o, and it carries pack v45 file for file and the Math Labs as their zip has them.
- `pages_a11y_v1_output.txt`: the accessibility check of the Prime Loader v3o and the Data Loader v11, 32 PASS, 0 FAIL.

## The Loader's test

`make_test_v3o.py` makes `prime-loader/tests/test_loader_v3o.js` from v3n's. No check is dropped. What changes:

- **Its own checks:**
  - the page's version is v3o;
  - its `RENAMED` has the lab;
  - the check that a renamed program's older names end with its old names reads a lab's from `CAT.labs`;
  - the two sentences of the steps done by hand end with the lab's sentence.
- **A new part 15** tests the Math Labs:
  - the catalog has FirstDigitLab_Claude 1.01 and no BenfordLab_Claude, and only FirstDigitLab_Claude has an older name;
  - on the Virtual Calculator, the Math Labs alone go on, each byte for byte as the zip has it. An old `BenfordLab_Claude.hpprgm` goes into a new backup folder, alone and byte for byte, and the report names it;
  - by the cable, the twelve go on, each source the zip's, character for character, and an old BenfordLab_Claude is taken off.

`test_loader_v3o_output.txt`: 199 PASS, 0 FAIL (v3n's 194 and the five of part 15).

## Left as it was

- **Volume III's BenfordLab** keeps its name and its file, `BenfordLab_beta_ver02`. Its older names (BenfordLab, BenfordLab_beta_ver01) are not the Math Lab's, so the Loader never confuses the two.
- **History.** The earlier rounds' records, and the Loader's older pages in git history, still name BenfordLab_Claude.
- **The book and the website.** The volume lists of 20 December 2026 (in the BUS) already say FirstDigitLab_Claude. Any line in the book or on the website that names BenfordLab_Claude belongs to the book's writer; this round's BUS entry says so.
