#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r23.py -- Round 23 (28 Nov 2026): the repository's standing documents, each from the version before the
round (read from git at BASE) by exact replacements, each found the number of times it says, or the script stops.

  CLAUDE.md, README.md, START_HERE.md, docs/README.md, docs/test-status.md, tools/README.md, verify/README.md,
  prime-loader/README.md, prime-loader/usb/README.md, data-loader/README.md, extras/sudoku/README.md

The numbers of checks are read from the saved outputs of the tests, so a sentence here cannot say another number than
the test printed.  Run it last, after the tests:   python3 verify/round23/make_docs_r23.py
"""
import io, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_round23 as R  # noqa: E402

ROOT = R.ROOT
N = [0]


def old(p):
    r = subprocess.run(['git', 'show', R.BASE + ':' + p], cwd=ROOT, capture_output=True)
    assert r.returncode == 0, p
    return r.stdout.decode('utf-8')


def wr(p, s):
    io.open(os.path.join(ROOT, p), 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, count=1, where=''):
    assert s.count(a) == count, ('found %d times, wanted %d' % (s.count(a), count), where, a[:90])
    N[0] += 1
    return s.replace(a, b)


def last(p, pat):
    m = re.findall(pat, io.open(os.path.join(ROOT, p), encoding='utf-8').read())
    assert m, (p, pat)
    return m[-1]


# ---- the numbers, from the saved outputs ----
LOADER = last('prime-loader/tests/test_loader_v2u_output.txt', r'(\d+) PASS, 0 FAIL')
USB = last('prime-loader/usb/tests/test_usb_core_v3d_output.txt', r'(\d+) PASS, 0 FAIL')
DLPAGE = last('data-loader/tests/page_check_v9_output.txt', r'(\d+) PASS, 0 FAIL')
A11Y = last('verify/round23/pages_a11y_r23_output.txt', r'(\d+) PASS, 0 FAIL')
VER = last('verify/verify_round23_labels_v1_output.txt', r'(\d+) checks, 0 failed')
assert (LOADER, USB, DLPAGE, A11Y) == ('186', '95', '50', '32'), (LOADER, USB, DLPAGE, A11Y)
OLDERDEF = 'the same program under a name without its version label, or with an earlier label'

# =============================================================================================== CLAUDE.md
s = old('CLAUDE.md')
s = rep(s, 'each a plain `.txt` file in `programs/`, and the HP Prime Data Loader',
        'each a plain `.txt` file in `programs/` named `<Name>_beta_verNN.txt` (the label, since 28 Nov 2026), and the HP Prime Data Loader', where='claude what')
s = rep(s, 'then `docs/lessons-learned_v7zza.md` (or the newest letter)', 'then `docs/lessons-learned_v7zzb.md` (or the newest letter)', where='claude ll')
s = rep(s, '`tools/vc_cloud_v1/README.md` has the recipe, the patch and the driver (15 Nov 2026).',
        '`tools/vc_cloud_v2/README.md` has the recipe, the patch and the driver (15 Nov 2026; v2 of 28 Nov 2026 tells two labeled names apart).', where='claude vc')
s = rep(s, 'round 21\'s (28 Nov 2026) is the newest. A round that changes only words has one script for all its programs (`verify_round17_screen_text_v1.py`: only text inside quotation marks changed, every changed text is seen on a screen of the new version, and it fits).',
        'round 23\'s (28 Nov 2026, evening) is the newest. A round that changes only words has one script for all its programs (`verify_round17_screen_text_v1.py`: only text inside quotation marks changed, every changed text is seen on a screen of the new version, and it fits), '
        'and so has a round that changes every program in one way (`verify_round18_settings_v1.py`; `verify_round23_labels_v1.py`, the label). **Since round 23 the scripts of the versions before it name files that are no longer in `programs/`** '
        '(`TTestLab_beta1n.txt`): each program\'s arithmetic and dialog checks are its last own script\'s, which ran on the same lines of code, and that script runs again with its file taken from git (`git show 348f447:programs/<file> > verify/<file>`, which the script looks for first).', where='claude verify')
s = rep(s, '- A changed program gets the next letter (`beta 15d` → `beta 15e`), replaces the old file in `programs/` (git keeps the old one), updates its header and its "What changed" block,',
        '- **The label** (28 Nov 2026, round 23; Roger: "we need to now label our programs as \'_beta\' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they\'ve got, but in the text '
        'make a note that the programs\' names in the book don\'t include the _beta or ver number"). Every program, and the bonus, is `<Name>_beta_verNN`: the name of its file in `programs/`, of its file in the starter pack, of the program in the '
        'calculator\'s Program Catalog and on the cable; its header\'s title line and the line of a page that shows a version (nine programs have one) say `beta verNN`. All 32 began at `ver01` (`verify/round23/make_round23.py`). The book, and the pages\' own '
        'lists, keep the plain names, and a page names a program with its label wherever it sends a student to the Program Catalog. **With the version in the name a new version no longer replaces the old one by itself, and two copies of one program share '
        'one pool of routine names** (Lessons Learned §5), so whatever loads a program takes the older copy away: the Prime Loader\'s catalog gives each program its `calc` name and its `older` names (the plain name, and each earlier label), and the page '
        'moves an older copy into the backup (the Virtual Calculator), sends a delete for it (the cable), or says how to take it out (the Kit; Firefox\'s unpacking); the starter pack\'s instructions begin with moving the older copies out. '
        'A new way of loading programs does the same, and its test seeds an older copy and looks for it afterwards. The entry point a program EXPORTs keeps its plain name (`EXPORT AnovaLab()`), so the name typed in Home has no label. **Three kinds of versions** (Roger, 28 Nov 2026, 19:45: "the alpha versions have no version number at all, then come the beta versions that are still being tested and those have a version number, and then the regular production versions will have just a version number but no beta designation"): an alpha version has a plain name (`AnovaLab`: every copy from before round 23, and the package at hpcalc.org of 19 Oct 2026), a beta version is `<Name>_beta_verNN`, and a production version will be `<Name>_verNN`. No production version exists yet. The pack\'s builder, the two pages\' builds, `kit_reference_v2.py` and the Virtual Calculator\'s driver take only the beta form today, and are widened in the round that makes the first production version, where each program\'s `older` names gain its beta labels; `tools/current_check_v1.py` and the book\'s note on the names (Draft 139) know the production form already.\n'
        '- A changed program gets the next number of its label (`AnovaLab_beta_ver01` → `AnovaLab_beta_ver02`; documents and tools keep their own numbers and letters), replaces the old file in `programs/` (git keeps the old one), updates its header and its "What changed" block,',
        where='claude convention')
s = rep(s, 'build without `--checked` (`python3 tools/make_starter_pack_v6.py v30 --kit $HPKIT`);', 'build without `--checked` (`python3 tools/make_starter_pack_v7.py v31 --kit $HPKIT`);', where='claude pack')
s = rep(s, 'Move the older zip out of `starter-pack/`, and rebuild the Prime Loader from the new pack (the newest `prime-loader/build_loader_v*.py`, then its test).',
        'Move the older zip out of `starter-pack/`, and rebuild the Prime Loader from the new pack (the newest `prime-loader/build_loader_v*.py`, then its test); when DataLoad\'s label changes, rebuild the Data Loader first, '
        'because its steps name DataLoad as the Program Catalog shows it and the Prime Loader\'s build stops when the two disagree. The front README\'s link to the pack names its file: change it with the pack (`verify_round23_labels_v1.py`, part P, reads it). '
        'To Check many programs on the cloud Virtual Calculator: `VC=/tmp/vc python3 tools/vc_cloud_v2/check_all.py <Name>_beta_verNN ...`.', where='claude pack 2')
s = rep(s, '(`BONUS` in `tools/make_starter_pack_v6.py`)', '(`BONUS` in `tools/make_starter_pack_v7.py`)', where='claude bonus 1')
s = rep(s, '(`BONUS` in `prime-loader/build_loader_v2t.py`): in no Sample, not in the Population, and never taken off a calculator.',
        '(`BONUS` in `prime-loader/build_loader_v2u.py`): in no Sample, not in the Population, and never taken off a calculator, but for an older copy of it when the bonus itself is being sent.', where='claude bonus 2')
s = rep(s, 'edit `page_template_v8.html` or `dl_core_v2.js` under a new version number', 'edit `page_template_v9.html` or `dl_core_v2.js` under a new version number', where='claude dl 1')
s = rep(s, 'and `node tests/page_check_v8.js` (the page in Chromium; Playwright).', 'and `node tests/page_check_v9.js` (the page in Chromium; Playwright).', where='claude dl 2')
s = rep(s, 'when the Loader\'s layout changes, the Data Loader\'s two lines change with it.',
        'when the Loader\'s layout changes, the Data Loader\'s two lines change with it. Since v9 (28 Nov 2026) its step 4 and its note in the zip also name DataLoad as the Program Catalog shows it (`DataLoad_beta_ver01`), which `build_page_v9.py` reads from `programs/`.', where='claude dl 3')
s = rep(s, '`tests/test_loader_v2t.js` counts the button\'s whole name wherever the page sends the student to it, and `tests/page_check_v8.js` reads the current Prime Loader',
        '`tests/test_loader_v2u.js` counts the button\'s whole name wherever the page sends the student to it, and `tests/page_check_v9.js` reads the current Prime Loader', where='claude round22')
s = rep(s, '- **The Prime Loader** (`prime-loader/`, v2t since 28 Nov 2026, evening, which is v2s\'s page with',
        '- **The Prime Loader** (`prime-loader/`, v2u since 28 Nov 2026, night, which is v2t\'s page for the labeled names, with the older copies taken away as "The label" above says, built from starter pack v30; v2t, of 28 Nov, evening, was v2s\'s page with', where='claude loader 1')
s = rep(s, '(`build_loader_v2t.py`, `CHAPTER_GROUPS` and `ALONE`;', '(`build_loader_v2u.py`, `CHAPTER_GROUPS` and `ALONE`;', where='claude loader 2')
s = rep(s, 'Its test (`tests/test_loader_v2t.js`, about twelve minutes)', 'Its test (`tests/test_loader_v2u.js`, about thirteen minutes)', where='claude loader 3')
s = rep(s, 'is counted in `test_usb_core_v3d.js` (A18) or `test_loader_v2s.js`.', 'is counted in `test_usb_core_v3d.js` (A18) or `test_loader_v2u.js`.', where='claude loader 4')
s = rep(s, 'By the cable, the book\'s programs that are not in the chosen group are taken off the calculator before the group goes on** (Roger: "Yes, take them off"); a name that is not the book\'s is never sent a delete.',
        'By the cable, the book\'s programs that are not in the chosen group are taken off the calculator before the group goes on** (Roger: "Yes, take them off"), under their names of today and their older names, and so is the older copy of each program sent '
        '(60 less the programs sent, in deletes 0.3 s apart, where it was 30 less them); a name that is not the book\'s is never sent a delete.', where='claude loader 5')
s = rep(s, '(`tools/vc_cloud_v1/vcdrive.py` does)', '(`tools/vc_cloud_v2/vcdrive.py` does)', where='claude keys')
s = rep(s, '(`tools/make_tlg1_v6.py`, whose blocks are in `tools/tlg1_v6_blocks.txt`)', '(`tools/make_tlg1_v7.py`, whose blocks are in `tools/tlg1_v6_blocks.txt`)', where='claude tlg')
assert 'v2t.' not in s.replace('v2t, of 28 Nov', '') and 'vc_cloud_v1' not in s and 'make_starter_pack_v6' not in s and 'v7zza' not in s
s = rep(s, '- **Fleet names**: `python3 tools/fleet_names_v2.py programs/*.txt` (all programs share one pool of routine names on the calculator).\n',
        '- **Fleet names**: `python3 tools/fleet_names_v2.py programs/*.txt` (all programs share one pool of routine names on the calculator).\n'
        '- **What a student gets is the newest version** (since 28 Nov 2026, round 23): `python3 tools/current_check_v1.py`. The book tells its reader that the Prime Loader page "always has the newest version of every *Statisticle*" '
        '(Draft 139; Roger: "Should we say their loader will always pull the most current version from GitHub?"). The page fetches nothing when it runs: the programs are inside it, built from the starter pack, which is built from `programs/`. '
        'So the sentence is true exactly when the three agree, and this one command says whether they do: one labeled file for each program; one pack, linked by the front README, that holds each program under the name of its source file, '
        'with that source inside and Checked; the page that `prime-loader/index.html` opens carrying that pack file for file, with no network request and each program under its label; and the Data Loader page naming DataLoad as the Program Catalog shows it. '
        'It must end 0 failed in any pull request that changes `programs/`, the pack or either page (`verify/round23/current_check_test.py` breaks a copy of the repository in ten ways and looks for each FAIL). '
        'It cannot see whether the pull request was merged: the site shows what is on `main`.\n', where='claude current check')
wr('CLAUDE.md', s)

# =============================================================================================== README.md
s = old('README.md')
s = rep(s, 'starter-pack/HP_Prime_Statistics_Starter_Pack_v28.zip)', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v30.zip)', where='readme pack link')
s = rep(s, 'by its whole name wherever it sends a student to it) it asks which calculator and has one button.',
        'by its whole name wherever it sends a student to it; v2u since 28 November, night, with starter pack v30, in which a program\'s name on the calculator ends in its version label, as in AnovaLab_beta_ver01, '
        'and an older copy of a program is taken away when the new one goes on) it asks which calculator and has one button.', where='readme loader')
s = rep(s, 'docs/lessons-learned_v7zza.md', 'docs/lessons-learned_v7zzb.md', count=3, where='readme ll')
s = rep(s, 'by `tools/make_starter_pack_v6.py`, and read back against their source.)', 'by `tools/make_starter_pack_v7.py`, and read back against their source.)', where='readme pack tool')
s = rep(s, '## The programs\n\n',
        '## The programs\n\n'
        '**One kind of label on every program** (28 November 2026, evening). Every program is now `<Name>_beta_ver01`: that is the name of its file in [programs/](programs/), of its file in the starter pack, and of the program in the calculator\'s '
        'Program Catalog, so that anyone can see which version is on a calculator (Roger: "we need to now label our programs as \'_beta\' with a version number so we can start keeping up with them"). Each one is the version it was the day before, '
        'under the new label, and a program\'s next change makes it `_beta_ver02`. The book, and the list below, keep the plain names. With the version in the name, a new version no longer replaces the old one by itself, so the '
        '[Prime Loader](prime-loader/README.md) takes the older copy away when it puts the new one on, and a file that is put on by hand needs its older copy taken off by hand, because two copies of one program can get in each other\'s way on a calculator.\n\n',
        where='readme programs')
done = 0
for path, folder, name, tag in R.old_files():
    w = R.written(tag)
    if name == 'Sudoku':
        s = rep(s, '**Sudoku** (beta 2a, 26 November 2026), the book\'s bonus,', '**Sudoku** (beta ver01, which was beta 2a, of 26 November 2026, until every program took the fleet\'s label on 28 November), the book\'s bonus,', where='readme sudoku')
        continue
    lab = 'ErrorRate Lab' if name == 'ErrorRate' else name
    s = rep(s, '\n**%s** (%s; ' % (lab, w), '\n**%s** (beta ver01, which was %s until every program took the fleet\'s label on 28 November; ' % (lab, w), where='readme ' + name)
    done += 1
assert done == 31
s = rep(s, 'The full dated record is in [docs/test-status.md](docs/test-status.md).',
        '(28 November 2026, evening: every program was Checked again on the Virtual Calculator under its labeled name, and no labeled name has been on a G1 or a G2 yet.) The full dated record is in [docs/test-status.md](docs/test-status.md).', where='readme status')
assert 'v7zza' not in s and 'Pack_v28' not in s and 'make_starter_pack_v6' not in s
wr('README.md', s)

# =============================================================================================== START_HERE.md, docs/README.md
s = old('START_HERE.md')
s = s.replace('docs/lessons-learned_v7zza.md', 'docs/lessons-learned_v7zzb.md'); assert 'v7zza' not in s and 'v7zzb' in s
wr('START_HERE.md', s)
s = old('docs/README.md')
s = rep(s, '| `lessons-learned_v7zza.md` |', '| `lessons-learned_v7zzb.md` |', where='docs readme')
wr('docs/README.md', s)

# =============================================================================================== docs/test-status.md
s = old('docs/test-status.md')
s = rep(s, '**Test status, 28 November 2026.**\n\n',
        '**Test status, 28 November 2026.**\n\n'
        '- **28 November 2026, night: round 23. One kind of label: all 31 programs and the bonus as `<Name>_beta_ver01`, starter pack v30, the Prime Loader v2u, the Data Loader v9 and Lessons Learned v7zzb (`verify/round23/README.md`).** '
        'Every program is the version it was, under a new name that the Program Catalog shows: `AnovaLab_beta_ver01` is AnovaLab beta 1k, and so on (Roger: "we need to now label our programs as \'_beta\' with a version number so we can start keeping up with them"; '
        '"show the _beta label in the catalog so they know what they\'ve got"). No line of code changed but the line that shows a version on the screen, in nine programs. In the PC harness: `verify/verify_round23_labels_v1.py`, ' + VER + ' checks, 0 failed '
        '(each file is the old one line for line but for its header and that line; the gate on all 32; each start routine ends as before; the monkey, 20 seeds on the old and the new version of each of the nine, gives the same session screen for screen; '
        'each new text is on a screen and inside its width; the general version is still built from the advanced one; the pack holds each source with its compiled block). On the Virtual Calculator 2.4.2: all 32 were Checked under their new names '
        '("No errors in the program") for starter pack v30, after one program had been run and the app started under their labeled names. **What the label costs:** a new version no longer replaces the old one by itself, and two copies of one program share one pool '
        'of routine names, so the Prime Loader v2u takes an older copy away (into the backup on the Virtual Calculator, by a delete on the cable) and says how where it cannot (the Kit; Firefox\'s unpacking). Its test: ' + LOADER + ' PASS, 0 FAIL in Chromium '
        '(`prime-loader/tests/test_loader_v2u_output.txt`), v2t\'s 174 and twelve more, most of them for the older copies; the cable\'s own test under the labeled names, ' + USB + ' PASS; the Data Loader v9, 34 and ' + DLPAGE + ' PASS; '
        '`tools/pages_a11y_v1.js`, ' + A11Y + ' PASS. **Not yet on a G1 or a G2:** a labeled name, by the cable or by the Kit. **Not tried anywhere:** a program run while an older copy of it is still on the calculator.\n',
        where='test status')
wr('docs/test-status.md', s)

# =============================================================================================== tools/README.md
s = old('tools/README.md')
s = rep(s, '| `make_tlg1_v6.py`, `tlg1_v6_blocks.txt` | **A general version from an advanced one** (v6, 28 November 2026, for round 21:',
        '| `make_tlg1_v7.py`, `tlg1_v6_blocks.txt` | **A general version from an advanced one** (v7, 28 November 2026, evening, for round 23: v6 for the pair under its labeled names, `programs/TTestLab_beta_ver01.txt` to `programs/TTestLabG_beta_ver01.txt`, '
        'byte for byte the file that is there, with the same renames and the same blocks, whose file is unchanged and keeps its name; v6, 28 November 2026, for round 21:', where='tools tlg')
s = rep(s, 'builds `programs/TTestLabG_beta1k.txt` from `programs/TTestLab_beta1n.txt`.', 'builds `programs/TTestLabG_beta_ver01.txt` from `programs/TTestLab_beta_ver01.txt` (v6 built `TTestLabG_beta1k.txt` from `TTestLab_beta1n.txt`).', where='tools tlg files')
s = rep(s, '| `make_starter_pack_v6.py` + `CentralLimit_app_base_v1.hpapp` | **The starter pack** (v6 of the tool, 26 November 2026, evening:',
        '| `make_starter_pack_v7.py` + `CentralLimit_app_base_v1.hpapp` | **The starter pack** (v7 of the tool, 28 November 2026, evening, for round 23: a program\'s file is `<Name>_beta_verNN.txt` and its name on the calculator is that whole name, '
        'so the pack holds `AnovaLab_beta_ver01.hpprgm`, `CentralLimit_beta_ver01.hpappdir` and `Bonus (optional)/Sudoku_beta_ver01.hpprgm`; the instructions begin with moving the older copies out of the calculator\'s folder, and the tables say what the Program Catalog shows; '
        'v6, 26 November 2026, evening:', where='tools pack')
s += ('\n**`vc_cloud_v2/`** (28 November 2026, evening, round 23; it was `vc_cloud_v1/`): the Virtual Calculator in a cloud workspace, which is the recipe, the patch, the driver (`vcdrive.py`) and the Check tour (`check_all.py`). '
      'v2 tells two labeled names apart: a name on the screen is compared without its label with every name in the calculator\'s folder, and the best is taken only by a margin (its README says what went wrong with v1 and a labeled name).\n')
s += ('\n**`current_check_v1.py`** (28 November 2026, night, round 23): is what a student gets the newest version of every program? One command, which changes nothing: `programs/`, the starter pack, the Prime Loader page that the site opens '
      'and the Data Loader page must agree (its own first lines say what each of its five checks reads). The book\'s Draft 139 tells its reader that the Prime Loader page always has the newest versions, and this is the check that the sentence rests on. '
      'Its test, `verify/round23/current_check_test.py`, breaks a copy of the repository in ten ways (a letter changed in a program, a new label with nothing rebuilt, two versions of one program, a file with no label, '
      'the README linking another pack, the page missing, the page built from another pack, the page fetching something, the Data Loader naming DataLoad without its label, a production name) and finds each one.\n')
wr('tools/README.md', s)

# =============================================================================================== verify/README.md
s = old('verify/README.md')
s = rep(s, 'so its verify script lives with it, `extras/sudoku/verify_Sudoku_beta2a.py` (161 checks, with its output beside it; run from that folder, it finds this repository\'s `tools/` two folders up).',
        'so its verify script lives with it, `extras/sudoku/verify_Sudoku_beta2a.py` (161 checks, with its output beside it; run from that folder, it finds this repository\'s `tools/` two folders up). '
        'Since round 23 the program\'s file is `Sudoku_beta_ver01.txt`, which is beta 2a under the label, and the script takes it by name: `python3 verify_Sudoku_beta2a.py Sudoku_beta_ver01.txt`.', where='verify bonus')
k = s.index('**Every program sets the book\'s four Home settings** (22 November 2026, round 18):')
N[0] += 1
s = (s[:k] +
     '**One kind of label on every program** (28 November 2026, evening, round 23): `verify_round23_labels_v1.py` and its saved output, ' + VER + ' checks, 0 failures, for all 31 programs and the bonus as `<Name>_beta_ver01`. '
     'B, each new file is what the build makes from the version before; T1, the names; T2, the only lines of code that differ are the ten that show a version on a screen, and those differ only inside quotation marks; T3, the header; '
     'T4, each new text is on a screen of the new version, inside its width by the Virtual Calculator\'s glyph widths, and the old text on none; G, the gate against the version before; S, each start routine ends as before with no more warnings; '
     'M, the monkey, 20 seeds on the old and the new version of each of the nine, the same session; TG, `tools/make_tlg1_v7.py` builds TTestLabG from TTestLab byte for byte; N, fleet names and screen text; '
     'P, the starter pack holds each source with its compiled block, and the front README links to that pack. **The scripts of the versions before this round name files that are gone from `programs/`:** each program\'s own arithmetic and dialog checks '
     'are in its last own script, which ran on the same lines of code; to run one again, put its file beside it first (`git show 348f447:programs/TTestLab_beta1n.txt > verify/TTestLab_beta1n.txt`), which is where each script looks first.\n\n'
     '**`round23/`** holds the builds (`make_round23.py` for the 32 programs; `make_tools_r23.py` with `make_loader_r23.py`, `make_loader_test_r23.py`, `make_dataloader_r23.py`, `make_driver_r23.py`, `make_tlg_r23.py` and `make_usbtest_r23.py` for the tools, '
     'the two pages and their tests; `make_ll_v7zzb.py`; `make_notes_r23.py` for the 32 change notes; `make_docs_r23.py` for the standing documents), the gates, the Virtual Calculator\'s record (`vc_record.txt`, and two captures in `vc/`), '
     'the accessibility check of the two pages (`pages_a11y_r23_output.txt`) and a README.\n\n' + s[k:])
wr('verify/README.md', s)

# =============================================================================================== prime-loader/README.md
s = old('prime-loader/README.md')
s = rep(s, 'The page is one file, `PrimeLoader_v2t.html`, and also works offline', 'The page is one file, `PrimeLoader_v2u.html`, and also works offline', where='pl page')
V2U = ('### What v2u changes (28 November 2026, night): the label, and the older copy\n\n'
       'From round 23 every program is `<Name>_beta_ver01` (Roger, 28 Nov 2026: "we need to now label our programs as \'_beta\' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they\'ve got"). '
       'The pack\'s files carry the label (`AnovaLab_beta_ver01.hpprgm`, `CentralLimit_beta_ver01.hpappdir`, `Sudoku_beta_ver01.hpprgm`), so the page writes those files, sends those names down the cable, and names a program with its label wherever it sends a student to the '
       'Program Catalog; its own lists (the Population, the Samples, the boxes to tick) keep the book\'s names. Wherever the labeled names are listed, one sentence says what the label is: "Each name ends in a version label (_beta_ver01 is the first version), '
       'so that you can always see which version of a program you have, and the book simply leaves the label off."\n\n'
       '**What the label costs, and what the page does about it.** Until now a new version had the old one\'s name and replaced it. Now the new file has another name, the old one stays, and two copies of one program share one pool of routine names on a calculator '
       '(Lessons Learned §5: found on a calculator on 10 October 2026, when a call from one program ran another program\'s routine of the same name). So the catalog gives each program, the app and the bonus two things more, `calc` (its name on the calculator) and `older` '
       '(the names an older copy may have: the plain name, and each earlier label), and the page takes the older copy away whenever it puts the new one on:\n\n'
       '| Route | What becomes of an older copy of a program being loaded |\n| --- | --- |\n'
       '| The Virtual Calculator, the page writing (Edge, Chrome) | Moved into the dated backup with the files that are replaced (`LoaderCore.planAdd` is given its file\'s name too). The report names it and says why it was moved. An older copy of a program that is NOT being loaded stays. |\n'
       '| The cable | A delete is sent for it before the programs go, with the deletes that make room: the other programs of the book under both of their names, and the older copy of each program sent, which is (60 − c) deletes for a Sample of c programs where it was (30 − c), 0.3 s apart. '
       'Programs ticked one by one send a delete only for the older copies of themselves. The bonus\'s older copy goes only when the bonus is sent. A delete has no answer, so the page says that it ASKED the calculator, and tells the student to look in the catalog. |\n'
       '| The Kit, and Firefox\'s unpacking | The page cannot reach the calculator or its folder, so the steps say how to take the older copy out by hand, and why. |\n\n'
       'The reason is given in the same words wherever an older copy is spoken of: "because two copies of one program can get in each other\'s way on a calculator". The help topic for a name typed in Home says that the Home name has no label '
       '(TTestLabG_beta_ver01 in the catalog is TTESTLABG in Home), because a program\'s entry point keeps its plain name.\n\n'
       '`verify/round23/make_loader_r23.py` made the build and the page from v2t\'s, and `make_loader_test_r23.py` the test, each by exact replacements. `loader_core_v3.js` and `usb/prime_usb_v3d.js` did not change. '
       '`tests/test_loader_v2u.js`: **' + LOADER + ' PASS, 0 FAIL** (`tests/test_loader_v2u_output.txt`), v2t\'s 174 and twelve more: every program has its two names in the catalog; an older copy of a program ticked by itself is moved into the backup, named in the report, '
       'and one of a program that is not loaded stays (four checks); the Kit\'s steps and Firefox\'s name the programs as the catalog shows them and say how to take an older copy out; the Home name; what the cable takes off, read name by name from the details; '
       'programs ticked one by one by the cable (two checks). The counted numbers of the cable are new, because each name is 11 characters longer and each program has seven lines more in its header: the 30 programs that travel by cable are 4,112,451 characters, '
       '130,597 reports of a G1 and 8,058 of a G2. The time bound of one check, a pulled cable reported "within seconds", was 12 s and is now written as its parts, the deletes and 4.2 s. `tools/pages_a11y_v1.js`: ' + A11Y + ' PASS, 0 FAIL.\n\n'
       '**Not yet seen on a calculator:** a labeled name on a G1 or a G2, by the cable or by the Kit (on the Virtual Calculator 2.4.2 all 32 were Checked under their labeled names, one was run, and the labeled app was started: `verify/round23/vc_record.txt`); '
       '56 deletes in a row (26 and 27 have been seen, on a G2 and a G1); and what a program does while an older copy of it is still on the calculator, which was not tried.\n\n')
s = rep(s, '### What v2t changes (28 November 2026, evening): the button\'s name\n', V2U + '### What v2t changes (28 November 2026, evening): the button\'s name\n', where='pl v2u')
s = rep(s, '| `PrimeLoader_v2t.html` | The page, built: open this one.', '| `PrimeLoader_v2u.html` | The page, built: open this one.', where='pl files 1')
s = rep(s, '| `loader_template_v2t.html` |', '| `loader_template_v2u.html` |', where='pl files 2')
s = rep(s, '| `build_loader_v2t.py` | `python3 build_loader_v2t.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v29.zip --kit PATH_TO_hp-prime-kit`.',
        '| `build_loader_v2u.py` | `python3 build_loader_v2u.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v30.zip --kit PATH_TO_hp-prime-kit`.', where='pl files 3')
s = rep(s, '| `tests/test_loader_v2t.js` | The Chromium test: `node tests/test_loader_v2t.js PrimeLoader_v2t.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v29.zip` (Playwright; about twelve minutes,',
        '| `tests/test_loader_v2u.js` | The Chromium test: `node tests/test_loader_v2u.js PrimeLoader_v2u.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v30.zip` (Playwright; about thirteen minutes,', where='pl files 4')
wr('prime-loader/README.md', s)

# =============================================================================================== prime-loader/usb/README.md
s = old('prime-loader/usb/README.md')
s = rep(s, '- **Whether deletes can go faster than 0.3 s apart.** Nothing shorter has been tried; 26 of them are 8 s of a load.',
        '- **Whether deletes can go faster than 0.3 s apart.** Nothing shorter has been tried; 26 of them are 8 s of a load, and since the Loader\'s v2u (28 November 2026, the labeled names) a Sample of four begins with 56, which is 17 s: '
        'each program that is not in the Sample goes under its name of today and under its older name, and each program sent loses its older copy. No more than 27 deletes in a row have been seen on a calculator.\n'
        '- **A labeled name on a calculator.** Since 28 November 2026 a program travels as `<Name>_beta_verNN` (`AnovaLab_beta_ver01`: 19 characters where there were 8). The messages are hp-prime-kit\'s for those names, byte for byte (the test below), '
        'and `validName` takes them; no labeled name has been sent to a G1 or a G2 yet.', where='usb deletes')
s = rep(s, '| `tests/kit_reference_v1.py` | Writes hp-prime-kit\'s own message for every program in `programs/`, for the next test to compare with. |',
        '| `tests/kit_reference_v2.py` | Writes hp-prime-kit\'s own message for every program in `programs/`, under the name it has on the cable (`<Name>_beta_verNN` since 28 November 2026; v1 read "AgreeLab_beta" out of `AgreeLab_beta_ver01.txt`), for the next test to compare with. |', where='usb ref')
s = rep(s, 'python3 tests/kit_reference_v1.py REF ', 'python3 tests/kit_reference_v2.py REF ', where='usb run')
wr('prime-loader/usb/README.md', s)

# =============================================================================================== data-loader/README.md
s = old('data-loader/README.md')
s = rep(s, 'the program **DataLoad** (`programs/DataLoad_beta1i.txt`, in the starter pack)', 'the program **DataLoad** (`programs/DataLoad_beta_ver01.txt`, in the starter pack; `DataLoad_beta_ver01` in the calculator\'s Program Catalog)', where='dl program')
s = rep(s, 'Or download `DataLoader_v8.html`', 'Or download `DataLoader_v9.html`', where='dl page')
s = rep(s, '**28 November 2026, evening, v8: the Prime Loader\'s button by its name (round 22).**',
        '**28 November 2026, night, v9: DataLoad by the name the Program Catalog shows (round 23).** From this round the catalog lists DataLoad as `DataLoad_beta_ver01`, because every program\'s name now ends in its version label '
        '(Roger, 28 Nov 2026: "show the _beta label in the catalog so they know what they\'ve got"). Step 4 on the page sent the student to tap **DataLoad** there, and now reads "tap **DataLoad_beta_ver01** (which is DataLoad: the end of its name is its version label)"; '
        'the note that goes into the zip says the same in its step 4 and in its line for a G1 or G2. `build_page_v9.py` reads the name from `programs/`, and the Prime Loader\'s build stops when this page names another version of DataLoad than `programs/` holds, '
        'so the page cannot be left behind at DataLoad\'s next label. Nothing the page computes or writes into the `.hpmat` file has changed: the core is still v2. `tests/test_core_v2.js` 34 PASS, 0 FAIL; `tests/page_check_v9.js` **' + DLPAGE + ' PASS, 0 FAIL** '
        '(`tests/page_check_v9_output.txt`), v8\'s 47 and three more: the step, the note, and the current Prime Loader carrying DataLoad under the same name.\n\n'
        '**28 November 2026, evening, v8: the Prime Loader\'s button by its name (round 22).**', where='dl v9')
s = rep(s, '| `DataLoader_v8.html` | The page, built; open this one. |', '| `DataLoader_v9.html` | The page, built; open this one. |', where='dl f1')
s = rep(s, '| `page_template_v8.html` | The page\'s source, with slots for the encoder, the example and the Prime Loader\'s address. |',
        '| `page_template_v9.html` | The page\'s source, with slots for the encoder, the example, the Prime Loader\'s address and DataLoad\'s name in the Program Catalog. |', where='dl f2')
s = rep(s, '| `build_page_v8.py` | Puts the template, the encoder and `examples/rossi.csv` together into `DataLoader_v8.html`, and writes `index.html`. |',
        '| `build_page_v9.py` | Puts the template, the encoder, `examples/rossi.csv` and DataLoad\'s labeled name (read from `programs/`) together into `DataLoader_v9.html`, and writes `index.html`. |', where='dl f3')
s = rep(s, '| `tests/page_check_v8.js` |', '| `tests/page_check_v9.js` |', where='dl f4')
s = rep(s, 'and (v8) the Prime Loader\'s button named as it reads, on the page, in the zip\'s note and on the current Prime Loader itself. `node tests/page_check_v8.js` |',
        '(v8) the Prime Loader\'s button named as it reads, on the page, in the zip\'s note and on the current Prime Loader itself, and (v9) DataLoad named as the Program Catalog shows it. `node tests/page_check_v9.js` |', where='dl f5')
wr('data-loader/README.md', s)

# =============================================================================================== extras/sudoku/README.md
s = old('extras/sudoku/README.md')
s = rep(s, 'drag `Sudoku.hpprgm` from the starter pack onto the calculator\'s name, or paste `Sudoku_beta2a.txt` into a new program named Sudoku and Check it.',
        'drag `Sudoku_beta_ver01.hpprgm` from the starter pack onto the calculator\'s name, or paste `Sudoku_beta_ver01.txt` into a new program named Sudoku_beta_ver01 and Check it. '
        '(Since 28 November 2026 the program carries the fleet\'s label: `Sudoku_beta_ver01` is beta 2a under a new name, `Sudoku_beta_ver01_CHANGES.md`. If an older copy named Sudoku is on the calculator, take it off first, '
        'because two copies of one program can get in each other\'s way.)', where='sudoku kit')
s = rep(s, '`verify_Sudoku_beta2a.py`, 161 checks, 161 passed (`verify_Sudoku_beta2a_output.txt`);',
        '`verify_Sudoku_beta2a.py`, 161 checks, 161 passed (`verify_Sudoku_beta2a_output.txt`; run again on 28 November 2026 on the labeled file, `python3 verify_Sudoku_beta2a.py Sudoku_beta_ver01.txt`: 161 checks, 161 passed);', where='sudoku verify')
s = rep(s, '| `Sudoku_beta2a.txt` | The program (1,961 lines of PPL) |', '| `Sudoku_beta_ver01.txt` | The program (1,968 lines of PPL): beta 2a under the fleet\'s label, with seven lines more in its header |', where='sudoku f1')
s = rep(s, '| `Sudoku_beta2a_CHANGES.md` | What beta 2a changed', '| `Sudoku_beta_ver01_CHANGES.md` | The label, and nothing else (28 November 2026, round 23) |\n| `Sudoku_beta2a_CHANGES.md` | What beta 2a changed', where='sudoku f2')
wr('extras/sudoku/README.md', s)

print('%d replacements in 11 documents; the numbers: verify %s, loader %s, cable %s, data loader page %s, accessibility %s' % (N[0], VER, LOADER, USB, DLPAGE, A11Y))

# =============================================================================================== the round's README and the pack's note
SUDOKU = '161'
def what_changed(name):
    if name in R.SCREEN:
        new = ['"%s"' % y.strip('{",') for x, y in R.SCREEN[name]]
        return 'the %s that %s the version: %s' % ('lines' if len(new) > 1 else 'line', 'show' if len(new) > 1 else 'shows', ' and '.join(new))
    if name == 'CentralLimit':
        return 'none (the app; the step of its header for saving the app by hand names the copy with its label)'
    return 'none (the bonus)' if name == 'Sudoku' else 'none'


rows = ['| %s | %s | `%s_beta_ver01` | %s |' % (name, R.written(tag), name, what_changed(name)) for path, folder, name, tag in R.old_files()]
assert len(rows) == 32 and sum(1 for r in rows if '| none' in r) == 23, (len(rows), sum(1 for r in rows if '| none' in r))
README = '''# Round 23 (28 November 2026, evening): the label

**What Roger asked.** 17:45: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them ... the '_beta_ver01' name for example doesn't have to go in the manual". 17:50: "I think we should show the _beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the book don't include the _beta or ver number."

**What was done.** Every program of the book, and the bonus, is now `<Name>_beta_ver01`: the name of its source file, the label in its header, the line of a page that shows a version (nine programs have one), the name of its file in the starter pack, the name the cable sends and the name the calculator's Program Catalog shows. Each is the version it was the day before, under the new name, and its next change makes it `_beta_ver02`. The book and the pages' own lists keep the plain names. Starter pack v30, the Prime Loader v2u and the Data Loader v9 carry the labeled names; Lessons Learned is v7zzb.

## The 32, before and after

| Program | Was | Is | What changed in its code |
| --- | --- | --- | --- |
''' + '\n'.join(rows) + '''

For 23 of the 32 no line of code changed. `make_round23.py` built each file from the version before (read from git at the commit before the round), and `make_round23.py --check` shows that with the new entry of the header taken out again, each file is the old one line for line but for its title line and the lines in the table.

## What the label costs

**With the version in the name, a new version no longer replaces the old one by itself.** Until this round a pack or a Loader wrote `AnovaLab.hpprgm` over `AnovaLab.hpprgm`. Now the new file has another name and the old one stays: the Program Catalog lists both (seen on the Virtual Calculator with `Norm3` beside `Norm3_beta_ver01`, and Check had nothing to say about it), and two copies of one program have every routine's name in common, in the one pool that all the programs of a calculator share (Lessons Learned, section 5: found on a calculator on 10 October 2026, when a call from one program ran another program's routine of the same name). **So whatever puts a program on a calculator now takes the older copy away:**

| Route | What becomes of an older copy of a program being loaded |
| --- | --- |
| The Prime Loader, the Virtual Calculator (Edge, Chrome) | Moved into the dated backup, named in the report, with the reason. |
| The Prime Loader, the cable | A delete is sent for it before the programs go. A Sample of c programs now begins with (60 − c) deletes where it began with (30 − c), 0.3 s apart: about 9 s more. |
| The Prime Loader's steps for the Kit, and for Firefox's unpacking | The steps say how to take it out by hand, and why. |
| The starter pack, copied by hand | Its instructions begin with moving the older copies out of the calculator's folder. |

The catalog of the Prime Loader gives each program its `calc` name and its `older` names (the plain name, and each earlier label), so the same code will take `_beta_ver01` away when `_beta_ver02` goes on. **What a program does while its older copy is still on the calculator was not tried.**

## Three kinds of versions, and who has an older copy today

Roger, the same evening, after reading what the label costs:

- 19:38: "of course no students have the old versions yet -- only a few folks that might have downloaded from hpcalc.org or The Calculator Store". **What is at hpcalc.org** (read there on 28 November 2026): "Statistics Package", by Roger Metcalf, entry 9888, `hp-prime-statistics.zip`, added on 19 October 2026, 75 downloads so far. It is this repository as it stood that day: 253 files, with 19 programs as text in `programs/` (`StatDist_v2.7e.txt`, `EpiStats_v1.7d.txt` and so on), and no calculator files. Whoever put one of those on a calculator gave the program its plain name, which is the first of the `older` names that the Prime Loader takes away. One of the 19, Burr3, is not among today's 31, and so the Loader never touches it. His programs were not found on The Calculator Store's site by searching, so nothing can be said here of the names that its copies carry.
- 19:45: "Maybe say that the alpha versions have no version number at all, then come the beta versions that are still being tested and those have a version number, and then the regular production versions will have just a version number but no beta designation -- say they should delete all the programs except those with format 'Program_verN'". So: **alpha** is a plain name (`AnovaLab`), **beta** is `AnovaLab_beta_ver01`, and **production** will be `AnovaLab_ver01`. No production version exists yet. The builds of the pack and of the two pages, `kit_reference_v2.py` and the Virtual Calculator's driver take only the beta form today; they are widened in the round that makes the first production version, where each program's `older` names gain its beta labels.
- 19:48: "Should we say their loader will always pull the most current version from GitHub?" The page fetches nothing when it runs: the programs are inside it. So the book's Draft 139 says that the Prime Loader page "always has the newest version of every *Statisticle*", that the reader opens the page from the book's website each time, and that a saved copy of the page never gets the newer versions. **`tools/current_check_v1.py`** is the check that the sentence rests on: `programs/`, the pack, the page that the site opens and the Data Loader page must agree. What the check cannot see is the merge: the site shows what is on `main`.

## What changed, file by file

- **`programs/` (31) and `extras/sudoku/` (1):** `make_round23.py`. A change note for each, `docs/changes/<Name>_beta_ver01_CHANGES.md` (`make_notes_r23.py`).
- **`tools/make_starter_pack_v7.py`** (from v6, `make_tools_r23.py pack`): a program's name on the calculator is its whole labeled name; the instructions begin with the older copies; the tables say what the Program Catalog shows. **Starter pack v30** was built in the two passes (`docs/changes/StarterPack_v30_NOTES.md`).
- **`tools/make_tlg1_v7.py`** (from v6, `make_tlg_r23.py`): builds `TTestLabG_beta_ver01` from `TTestLab_beta_ver01`, byte for byte the file in `programs/`, so the general version is still built from the advanced one.
- **`tools/vc_cloud_v2/`** (from `vc_cloud_v1`, `make_driver_r23.py`): the Virtual Calculator's driver tells two labeled names apart.
- **`prime-loader/`**: `build_loader_v2u.py`, `loader_template_v2u.html`, `PrimeLoader_v2u.html` and `tests/test_loader_v2u.js` (`make_loader_r23.py`, `make_loader_test_r23.py`); `usb/tests/kit_reference_v2.py` and, in place, `usb/tests/test_usb_core_v3d.js` (`make_usbtest_r23.py`). `loader_core_v3.js` and `usb/prime_usb_v3d.js` did not change.
- **`data-loader/`**: `page_template_v9.html`, `build_page_v9.py`, `DataLoader_v9.html`, `tests/page_check_v9.js` (`make_dataloader_r23.py`): its step 4 and its note in the zip name DataLoad as the Program Catalog shows it.
- **`docs/lessons-learned_v7zzb.md`** (`make_ll_v7zzb.py`), and the standing documents (`make_docs_r23.py`): `CLAUDE.md`, the front README, `START_HERE.md`, `docs/README.md`, `docs/test-status.md`, and the READMEs of `tools/`, `verify/`, `prime-loader/`, `prime-loader/usb/`, `data-loader/` and `extras/sudoku/`.
- **`templates/HelloDice_v1.txt`** and `templates/README.md`: the first program of the book's Appendix F, as the book prints it.
- **`tools/current_check_v1.py`**, new, with its test `verify/round23/current_check_test.py`: one command that says whether what a student gets is the newest version of every program.

## What was checked

- **`verify/verify_round23_labels_v1.py`: @VER@ checks, 0 failed** (its output is beside it). B, the build made again; T1, the names; T2, the only lines of code that differ are the ten that show a version, and those only inside quotation marks; T3, the header; T4, each new text on a screen of the new version, inside its width by the Virtual Calculator's glyph widths, the old text on none; G, the gate, each against the version before (`gates/`); S, each start routine as before; M, the monkey, 20 seeds on the old and the new version of each of the nine, the same session screen for screen; TG, the general version built from the advanced one; N, fleet names and screen text; P, the pack, and the front README's link to it.
- **The bonus's own script** on the labeled file (`python3 extras/sudoku/verify_Sudoku_beta2a.py Sudoku_beta_ver01.txt`): @SUDOKU@ checks, @SUDOKU@ PASS.
- **On the Virtual Calculator 2.4.2** (`vc_record.txt`; captures in `vc/`): all 32 Checked under their labeled names, each with "No errors in the program", for the pack; then the nine programs that show a version were each run from the Program Catalog, started with no Check, and showed the new text whole. Before the pack's Check pass a first copy of the labeled app was started from the Application Library, where its name stands on two lines: it opened on the Numeric view of the app that it is built on until its program had been Checked, and then on its own opening screen.
- **The Prime Loader v2u:** `tests/test_loader_v2u.js`, @LOADER@ PASS, 0 FAIL (v2t's 174 and twelve more); the cable's own test under the labeled names, `usb/tests/test_usb_core_v3d.js`, @USB@ PASS, 0 FAIL.
- **The Data Loader v9:** `tests/test_core_v2.js`, 34 PASS; `tests/page_check_v9.js`, @DLPAGE@ PASS, 0 FAIL.
- **`tools/current_check_v1.py`:** 5 checks, 0 failed, on the tree as it is; and `verify/round23/current_check_test.py`, which breaks a copy of the repository in ten ways (a letter changed in a program, a new label with nothing rebuilt, two versions of one program, a file with no label, the README linking another pack, the page missing, the page built from another pack, the page fetching something, the Data Loader naming DataLoad without its label, a production name): @CCT@ of @CCT@ cases as expected (`current_check_test_output.txt`).
- **The two pages against WCAG 2.1 AA:** `tools/pages_a11y_v1.js`, @A11Y@ PASS, 0 FAIL (`pages_a11y_r23_output.txt`).

## What was found on the way, and fixed

1. **The Virtual Calculator's driver opened the wrong program.** It took the first row that read 0.8 like the name; with the label any two names share their last 11 characters, and `Norm3_beta_ver01` read 0.85 like `BiNorm3D_beta_ver01`. The Check tour read the editor's title and stopped, so nothing wrong was Checked. `tools/vc_cloud_v2` compares names without their labels, against every name in the calculator's folder, and takes the best only by a margin.
2. **The cable test's reference read "AgreeLab_beta" as a program's name** out of `AgreeLab_beta_ver01.txt` (`kit_reference_v1.py`'s pattern). v2 takes the whole labeled name.
3. **The general version's builder named files that were gone** (`make_tlg1_v6.py`). v7 builds the labeled pair.
4. **One time bound of the Loader's test** (a pulled cable reported "within seconds": 12 s) was the old number of deletes and 4 s. It is now written as its parts.
5. **The front README's link to the starter pack pointed to v28**, a file that had not been in the folder since round 21 made v29. It points to v30, and the verify script reads it (part P).
6. **PowerViz's row in the Lessons Learned table said v2.5u**; the file had been v2.5v since round 19, and the row has its entry now.

## Not done, and not tried

- **No labeled name has been on a G1 or a G2**, by the cable or by the Kit. On the cable a name is now @LEN1@ characters where it was @LEN0@, and a Sample begins with 56 deletes or so, where sends with 22, 26 and 27 deletes have been seen on the two calculators (`prime-loader/usb/README.md`).
- **A program was not run while an older copy of it was on the calculator.**
- On the Virtual Calculator, 22 of the 32 were Checked and not started under their labeled names (no line of their code changed); no labeled program was started from Home by its entry point's name; EpiStats' first help page was drawn in the PC harness only.
- The steps that the pages give for Windows (deleting an older file in File Explorer) were not walked on a Windows PC.
- `tools/lint_ppl.py` still takes a file's whole name for its entry point, and so remarks on every program that it has no routine of that name; it did so before the label too, and the gate does not count it.

## For Roger, after the merge

1. **On the PC:** open the Prime Loader in Edge, close the Virtual Calculator, click **Load onto the Virtual Calculator**. The report should name the older copies (the programs without a label) and say that they went into the backup. Start the calculator: Shift, Program lists every name with `_beta_ver01`, and no name of the book's without it.
2. **On the G2, then the G1:** choose a Sample and click **Send to the calculator**. "Making room" now takes about 17 s. Afterwards the Program Catalog should list the Sample's programs with their labels and none of the book's programs without one. Run one.
3. Save the details of each send (the page's button) into `prime-loader/usb/logs/`, as before: a labeled name on a calculator is new, and its log is what makes it "seen".

## For the book (Draft 139)

- **Figure B.2** can be `vc/catalog_x3.png` (960 × 720): the Program Catalog with the labeled names, the app's row first. Its sizes are the ones to quote: DataLoad 103 KB, EpiStats 600 KB.
- The note on the names says that the calculator shows the label; it should name the app's label in the Application Library too (`vc/app_library_label.png`).
- Where the book prints the starter pack's or the Loader's steps, they now begin with the older copies.
- A figure of the opening page of AgreeLab, AnovaLab, BurrLab, FitCheck, RankLab, ResampLab, RiskLab or SurvLab, or of EpiStats' main menu, shows the old label until it is captured again (`vc/<Name>_beta_ver01_1.png` are those screens today, at 320 × 240).

## The round's files

`make_round23.py`; `make_tools_r23.py` with `make_loader_r23.py`, `make_loader_test_r23.py`, `make_dataloader_r23.py`, `make_driver_r23.py`, `make_tlg_r23.py`, `make_usbtest_r23.py`; `make_ll_v7zzb.py`; `make_notes_r23.py`; `make_docs_r23.py` (which wrote this file, with the numbers read from the tests' saved outputs); `vc_r23.py`, `vc_record.txt` and `vc/`; `gates/`; `pages_a11y_r23_output.txt`; `current_check_test.py` and its output.
'''
_cable = [len(name) for path, folder, name, tag in R.old_files() if name != 'CentralLimit']      # the app does not travel by the cable
LEN0, LEN1 = '%d to %d' % (min(_cable), max(_cable)), '%d to %d' % (min(_cable) + 11, max(_cable) + 11)
assert len(_cable) == 31 and len('_beta_ver01') == 11
_cct = io.open(os.path.join(ROOT, 'verify', 'round23', 'current_check_test_output.txt'), encoding='utf-8').read()
assert _cct.rstrip().endswith("0 of the test's cases failed") and 'FAIL  T' not in _cct, 'the current check\'s test has not passed'
CCT = str(sum(1 for l in _cct.split('\n') if l.startswith('PASS  T')))
for k, v in (('@CCT@', CCT), ('@LEN0@', LEN0), ('@LEN1@', LEN1), ('@VER@', VER), ('@SUDOKU@', SUDOKU), ('@LOADER@', LOADER), ('@USB@', USB), ('@DLPAGE@', DLPAGE), ('@A11Y@', A11Y)):
    README = README.replace(k, v)
assert not re.search(r'@[A-Z0-9]+@', README), re.findall(r'@[A-Z0-9]+@', README)
wr('verify/round23/README.md', README)

import hashlib
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v30.zip'
sha = hashlib.sha256(open(os.path.join(ROOT, PACK), 'rb').read()).hexdigest()[:12]
NOTE = '''# Starter pack v30: notes (28 November 2026)

Built by `tools/make_starter_pack_v7.py v30 --kit KIT`, then again with `--checked FOLDER` (`StarterPack_v6_NOTES.md` has the two passes). SHA-256 of the zip begins `%s`.

## Why

Round 23 (28 November 2026, evening), the label: every program is `<Name>_beta_ver01`, in its file's name and on the calculator (Roger: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they've got"). `verify/round23/README.md` is the round's account.

## What changed

- **Every file's name.** `Copy these into Prime` holds `AgreeLab_beta_ver01.hpprgm` to `TTestLab_beta_ver01.hpprgm` (30 programs) and the app's folder, `CentralLimit_beta_ver01.hpappdir`, with its three files under the same name; `Bonus (optional)` holds `Sudoku_beta_ver01.hpprgm`. A file's name is the program's name on the calculator, so the Program Catalog lists each with its label, and the Application Library shows the app's name on two lines.
- **Every file's content**, by the seven lines that each program's header gained and, in nine programs, the line that shows a version on the screen. Nothing else: each source is the version before, line for line (`verify/verify_round23_labels_v1.py`, B and T2).
- **The builder, v7** (`verify/round23/make_tools_r23.py pack` made it from v6 by 19 replacements): it takes a program's name from the whole name of its file; it stops at a file in `programs/` that is not `<Name>_beta_verNN.txt`; the instructions begin with a new step 2, "If the Prime folder already holds these programs from an older pack, move the older copies out of the Prime folder first", with its reason; step 4 says what the label at the end of each name is; and the tables of READ_ME_FIRST.txt and of `starter-pack/README.md` have a column for the name in the Program Catalog beside the name to type in Home, which has no label.
- **`Sample data (optional)/M1.hpmat`**: as before.

## What has been tested

All 32 were Checked on the Virtual Calculator 2.4.2 in the cloud workspace on 28 November 2026 between 18:20 and 18:41, each with "No errors in the program", and collected at 18:42 before anything was run from them (`verify/round23/vc_record.txt`). The builder read each Checked file's source back and found it equal to its file in `programs/` (or `extras/sudoku/`), with a compiled block in each. Afterwards, between 19:19 and 19:24, nine of the pack's Checked programs were each run from the Program Catalog under their labeled names, and every one started with no Check. The pack's own copy of the app was Checked and not started: the labeled app that was started from the Application Library, at 18:09, was an earlier copy of the same source, which opened on its own opening screen once its program had been Checked. The Prime Loader v2u is built from this pack (`prime-loader/README.md`, "What v2u changes").

## What the label means for a student who copies the pack by hand

A file with a new name does not replace the file with the old name. A student who has the programs from an older pack and copies this one in has two copies of each, which share the names of their routines. That is why the instructions now begin with moving the older copies out, and why the same step will be needed at every later label. The Prime Loader does it for the student.
''' % sha
wr('docs/changes/StarterPack_v30_NOTES.md', NOTE)
print('verify/round23/README.md and docs/changes/StarterPack_v30_NOTES.md written; the pack begins', sha)
