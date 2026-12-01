#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r39.py -- round 39 (30 Nov 2026): the documents that name the four programs' versions, the starter pack and
the Prime Loader, by exact replacements (each old text must stand exactly once, or the run stops and writes nothing):

  README.md                  the pack's link (v33), the Loader's history (v2y), and the rows of BayesTree, BurrLab,
                             FitCheck and TrendTest (beta ver02)
  CLAUDE.md                  the rounds, the next pack's number, the Loader v2y and its files, the returned-box rule, and
                             the sentence that said that everything in programs/ "goes to students"
  candidates/README.md       the same sentence
  docs/changes/<candidate>_CHANGES.md   the seven candidates' notes: "the 36 *Statisticles* that students will get"
  docs/test-status.md        a new entry for round 39, and round 29's "four programs that students get"
  verify/README.md           a line for round 39
  README.md, START_HERE.md, CLAUDE.md, docs/README.md   the links to Lessons Learned v7zzr
  prime-loader/README.md     "What v2y changes", and the page's files

Roger, 30 Nov 2026, 17:46: "REMEMBER--student's don't have anything yet--we haven't published yet--the only people who
might see the Statisticles are folks who go to our GitHub site".  The sentences that said that what is merged goes to
students now say that it is on the site, and that nothing has gone to students yet.

Run from the repository's top folder:  python3 verify/round39/make_docs_r39.py
"""
import io, os, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
EDITS = {}


def edit(path, old, new, times=1):
    EDITS.setdefault(path, []).append((old, new, times))


R39 = '([round 39](verify/round39/README.md))'

# ---------------------------------------------------------------- README.md
edit('README.md', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip)**',
     'starter-pack/HP_Prime_Statistics_Starter_Pack_v33.zip)**')
edit('README.md', "v2x since 29 November, evening, whose groups of chapters hold the programs that the book's chapters name)",
     "v2x since 29 November, evening, whose groups of chapters hold the programs that the book's chapters name; v2y since "
     "30 November, evening, with starter pack v33, in which BayesTree, BurrLab, FitCheck and TrendTest are beta ver02)")
edit('README.md', "**BurrLab** (beta ver01, which was beta 1s until every program took the fleet's label on 28 November;",
     "**BurrLab** (beta ver02, 30 November: after a fit, the line it returns names the data set by its short name and gives "
     "C, K, S and the fit's time, because the Program Catalog's box shows five lines and the old line took up to eight "
     + R39 + "; beta ver01 was beta 1s until every program took the fleet's label on 28 November;")
edit('README.md', "**TrendTest** (beta ver01, which was beta 3o until every program took the fleet's label on 28 November;",
     "**TrendTest** (beta ver02, 30 November: with a note about the scores or the counts, the line it returns leaves "
     "Pearson's chi-square to TR_X2 in Home, because the Program Catalog's box shows five lines and the old line took six "
     + R39 + "; beta ver01 was beta 3o until every program took the fleet's label on 28 November;")
edit('README.md', "**BayesTree** (beta ver01, which was beta 8l until every program took the fleet's label on 28 November;",
     "**BayesTree** (beta ver02, 30 November: after two tests, the line it returns gives the PPV and the NPV, the prior "
     "before test 1 and test 2's sensitivity and specificity, without the exact fraction, because the Program Catalog's box "
     "shows five lines and the old line took six " + R39 + "; beta ver01 was beta 8l until every program took the fleet's "
     "label on 28 November;")
edit('README.md', "**FitCheck** (beta ver01, which was beta 1k until every program took the fleet's label on 28 November;",
     "**FitCheck** (beta ver02, 30 November: when a session has run several tests, the line it returns at Quit gives each "
     "test's p-value alone, because the Program Catalog's box shows five lines and the old line took six or seven "
     + R39 + "; beta ver01 was beta 1k until every program took the fleet's label on 28 November;")

# ---------------------------------------------------------------- CLAUDE.md
edit('CLAUDE.md', "and Lessons Learned v7zzq) is the newest, round 37's",
     "and Lessons Learned v7zzq) the one before it, round 37's")
edit('CLAUDE.md', "its records and a README; round 38's (30 Nov 2026, late afternoon:",
     "its records and a README; round 39's (30 Nov 2026, evening: the lines that BayesTree, BurrLab, FitCheck and "
     "TrendTest return, each now beta ver02 and in five lines of the Program Catalog's box, with starter pack v33, the "
     "Prime Loader v2y, a Virtual Calculator tour that showed the four returned boxes whole, and Lessons Learned v7zzr) "
     "is the newest, and the "
     "newest of the fleet's, round 38's (30 Nov 2026, late afternoon:")
edit('CLAUDE.md', "Lessons Learned v7zzj) the newest of the fleet's, round 30's",
     "Lessons Learned v7zzj) the fleet's newest before round 39's, round 30's")
edit('CLAUDE.md', "Everything in `programs/` goes to students the day it is merged: the pack is built from that folder, the "
     "Prime Loader from the pack, the Loader's test and the book count the programs, and `tools/current_check_v1.py` fails "
     "when they disagree.",
     "Everything in `programs/` is on the public site the day it is merged: the pack is built from that folder, the Prime "
     "Loader from the pack, the Loader's test and the book count the programs, and `tools/current_check_v1.py` fails when "
     "they disagree. Nothing has gone to students yet, so never write that students have or get the programs (Roger, 30 Nov "
     "2026: \"REMEMBER--student's don't have anything yet--we haven't published yet--the only people who might see the "
     "Statisticles are folks who go to our GitHub site\").")
edit('CLAUDE.md', "(`BONUS` in `prime-loader/build_loader_v2x.py`)", "(`BONUS` in `prime-loader/build_loader_v2y.py`)")
edit('CLAUDE.md', "(`prime-loader/`, v2x since 29 Nov 2026, evening, which is v2w's page with the chapter lists of the book:",
     "(`prime-loader/`, v2y since 30 Nov 2026, evening, which is v2x's page built from starter pack v33, whose BayesTree, "
     "BurrLab, FitCheck and TrendTest are beta ver02; v2x, of 29 Nov 2026, evening, was v2w's page with the chapter lists "
     "of the book:")
edit('CLAUDE.md', "The build makes the groups (`build_loader_v2x.py`:", "The build makes the groups (`build_loader_v2y.py`:")
edit('CLAUDE.md', "and so is the older copy of each program sent (74 less the programs sent since v2w, when five programs came",
     "and so is the older copy of each program sent (78 less the programs sent since v2y, when four more programs gained a "
     "second older name, 74 less them in v2w and v2x, when five programs came")
edit('CLAUDE.md', "Its test (`tests/test_loader_v2x.js`, about thirteen minutes)", "Its test (`tests/test_loader_v2y.js`, about thirteen minutes)")
edit('CLAUDE.md', "**One file, one name**: `PrimeLoader_v2x.html`, which needs nothing beside it;",
     "**One file, one name**: `PrimeLoader_v2y.html`, which needs nothing beside it;")
edit('CLAUDE.md', "(`python3 tools/make_starter_pack_v8.py v33 --kit $HPKIT`)", "(`python3 tools/make_starter_pack_v8.py v34 --kit $HPKIT`)")
edit('CLAUDE.md', "`verify/round38/returned_sweep.py` sets every line that the fleet returned in the harness: 4 programs of "
     "`programs/` can return a line of more than five lines (BayesTree (6 lines), BurrLab (8 lines), FitCheck (6 lines), "
     "TrendTest (6 lines)).",
     "`verify/round38/returned_sweep.py` sets every line that the fleet returned in the harness: it found 4 programs of "
     "`programs/` that could return a line of more than five lines (BayesTree (6 lines), BurrLab (8 lines), FitCheck (6 "
     "lines), TrendTest (6 lines)), and round 39 made each of them beta ver02 with a shorter line in those cases, set at "
     "its widest values in five lines at most (`verify/verify_round39_returned_v1.py`, T3) and shown whole in the box on "
     "the Virtual Calculator (`verify/round39/vc_record.txt`).")

# ---------------------------------------------------------------- candidates/README.md
edit('candidates/README.md', "**Why they wait here.** Everything in `programs/` goes to students: the starter pack is built "
     "from that folder, the Prime Loader page is built from the pack, and the book counts them (\"31 *Statisticles*\").",
     "**Why they wait here.** Everything in `programs/` is on the public site the day it is merged: the starter pack is "
     "built from that folder, the Prime Loader page is built from the pack, and the book counts them (\"31 "
     "*Statisticles*\"). Nothing has gone to students yet: the book is not published, and the only people who might see "
     "the *Statisticles* now are those who visit the GitHub site (Roger, 30 November 2026).")
edit('candidates/README.md', "A candidate has not run on a G1 or a G2, so it should not ride to a student's calculator yet;",
     "A candidate has not run on a G1 or a G2, so it should not be put into the pack and the Loader, which anyone who "
     "visits the site can use, until it has;")

# ---------------------------------------------------------------- the links to Lessons Learned (v7zzr: make_ll_v7zzr.py)
for path, times in (('README.md', 3), ('START_HERE.md', 2), ('CLAUDE.md', 1), ('docs/README.md', 1)):
    edit(path, 'lessons-learned_v7zzq.md', 'lessons-learned_v7zzr.md', times)

# ---------------------------------------------------------------- the candidates' change notes
for cand in ('GlassLab_beta_ver01', 'LineupLab_beta_ver01', 'LRLab_beta_ver01', 'LRLab_beta_ver02', 'NetLab_beta_ver01',
             'ProfileLab_beta_ver01', 'TippettLab_beta_ver01'):
    edit('docs/changes/%s_CHANGES.md' % cand, "the 36 *Statisticles* that students get:",
         "the 36 *Statisticles* that students will get:")

# ---------------------------------------------------------------- docs/test-status.md
edit('docs/test-status.md', "**Test status, 30 November 2026.**\n\n- **30 November 2026, late afternoon: round 38.",
     "**Test status, 30 November 2026.**\n\n"
     "- **30 November 2026, evening: round 39. The lines that BayesTree, BurrLab, FitCheck and TrendTest return, in five "
     "lines of the Program Catalog's box; starter pack v33, the Prime Loader v2y and Lessons Learned v7zzr "
     "(`verify/round39/README.md`).** Run "
     "from the Program Catalog, the calculator shows the line that a program returns in a box of five lines and drops the "
     "rest, and round 38's sweep found four programs of `programs/` whose line could take more: BayesTree after two tests "
     "(6 lines), BurrLab after a fit (8), FitCheck after several tests (6) and TrendTest with a note about its scores or "
     "its counts (6). Each is beta ver02, with a shorter line in those cases; the numbers that a line leaves out are still "
     "on the program's pages and in Home. In BayesTree and FitCheck, five names that differed from another name of the "
     "same file only in case were renamed, which changes nothing that runs. The round's verify script: 47 checks, 0 "
     "failed (the code that builds each line, run at its widest values, takes five lines at most, where ver01's needed "
     "up to ten; 150 seeds of the same keys on ver01 and ver02 drew the same pages in both). The monkey test: 1,000 runs "
     "of each, @MONKEY@. On the Virtual Calculator each was Checked, and then run from the Program Catalog to the case "
     "that its ver01 could not show: each box showed the whole line, in the lines that the model gives. The Prime Loader "
     "v2y's test: 190 PASS, 0 FAIL; the two pages against WCAG 2.1 AA: 32 PASS, 0 FAIL. **Not yet run on a G1 or a G2.**\n"
     "- **30 November 2026, late afternoon: round 38.")
edit('docs/test-status.md', "and four programs that students get had a box that could need six lines:",
     "and four programs of `programs/` had a box that could need six lines:")

# ---------------------------------------------------------------- verify/README.md
edit('verify/README.md', "\n**LRLab beta ver01, a candidate for the second volume** (29 November 2026, night, round 32;",
     "\n**Round 39, the lines that four programs return** (30 November 2026, evening; `verify/round39/`, whose README is the "
     "round's account): `verify_round39_returned_v1.py` and its saved output, 47 checks, 0 failures, one script for "
     "BayesTree, BurrLab, FitCheck and TrendTest beta ver02: the build from ver01 on main, the renames first (T1); the "
     "checks of the files, `tools/case_scan_v3.py --strict` among them (T2); the code that builds each returned line, run at "
     "its widest values and set as the Program Catalog's box sets it (T3); 150 seeds of the same random keys on ver01 and "
     "ver02, with every page alike and every new line in five lines or fewer (T4); and Esc at the first wait (T5). "
     "`round39/vc_returned.py` ran each program on the Virtual Calculator to the case that its ver01 could not show, and "
     "each box showed the whole line (`round39/vc_record.txt`). The programs' own earlier scripts still hold their "
     "arithmetic and dialog checks: only the returned lines, five names and comments changed.\n"
     "\n**LRLab beta ver01, a candidate for the second volume** (29 November 2026, night, round 32;")

# ---------------------------------------------------------------- prime-loader/README.md
edit('prime-loader/README.md', "The page is one file, `PrimeLoader_v2x.html`,", "The page is one file, `PrimeLoader_v2y.html`,")
edit('prime-loader/README.md', "### What v2x changes (29 November 2026, evening): the book's chapters",
     "### What v2y changes (30 November 2026, evening): starter pack v33\n\n"
     "v2x's page, word for word: its words, its controls and its code did not change "
     "([round 39](../verify/round39/README.md)). It is built from starter pack v33, in which BayesTree, BurrLab, FitCheck "
     "and TrendTest are beta ver02: the line that each returns at its end fits in the five lines of the box in which the "
     "Program Catalog shows it. Each of the four has two older names now, its plain name and its label of beta ver01, and "
     "the page takes both away, as it takes away the older copies of every program: by the cable, a delete for each, and "
     "on the Virtual Calculator, into the backup.\n\n"
     "The Samples hold the same programs as in v2x, and their sizes changed a little with the four new files: Sample 1 "
     "(Chapters 1–3) 618,081 characters by cable, Sample 2 (Chapters 4–6) 1,012,501, Sample 3 (Chapters 7–9) 1,346,144, "
     "the largest, Sample 4 (Chapters 10–12) 1,204,115, Sample 5 (Chapters 13–15) 933,817, Advanced 1 (EpiStats) 293,172, "
     "Advanced 2 739,358 and Advanced 3 784,190. The 35 programs that travel by cable are 4,562,653 characters, which "
     "would be 144,898 reports of a G1 and 8,940 of a G2, and they can stand on a calculator under 78 names in all, each "
     "program's own name and its older names.\n\n"
     "`verify/round39/make_v2y.py` made the build, the page's source and the test from v2x's, each by exact replacements, "
     "with the cable's numbers counted from pack v33. `loader_core_v3.js` and `usb/prime_usb_v3d.js` did not change. "
     "`tests/test_loader_v2y.js`: **190 PASS, 0 FAIL** (`tests/test_loader_v2y_output.txt`). The accessibility check of "
     "both pages (`tools/pages_a11y_v1.js`): 32 PASS, 0 FAIL; the Data Loader's page check against this page: 50 PASS, 0 "
     "FAIL; `tools/current_check_v1.py`: 5 passed, 0 failed.\n\n"
     "**Not yet seen on a calculator:** any Sample as v2y makes it, by the cable or by the Kit.\n\n"
     "### What v2x changes (29 November 2026, evening): the book's chapters")
edit('prime-loader/README.md', "| `PrimeLoader_v2x.html` | The page, built: open this one.", "| `PrimeLoader_v2y.html` | The page, built: open this one.")
edit('prime-loader/README.md', "| `loader_template_v2x.html` |", "| `loader_template_v2y.html` |")
edit('prime-loader/README.md', "| `build_loader_v2x.py` | `python3 build_loader_v2x.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip",
     "| `build_loader_v2y.py` | `python3 build_loader_v2y.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v33.zip")
edit('prime-loader/README.md', "| `tests/test_loader_v2x.js` | The Chromium test: `node tests/test_loader_v2x.js PrimeLoader_v2x.html "
     "../starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip`",
     "| `tests/test_loader_v2y.js` | The Chromium test: `node tests/test_loader_v2y.js PrimeLoader_v2y.html "
     "../starter-pack/HP_Prime_Statistics_Starter_Pack_v33.zip`")

# ---------------------------------------------------------------- the monkey's result, read from its outputs
import re
res = []
for name in ('BayesTree', 'BurrLab', 'FitCheck', 'TrendTest'):
    p = 'verify/monkey_%s_beta_ver02_output.txt' % name
    t = io.open(p, encoding='utf-8').read() if os.path.exists(p) else ''
    m = re.search(r'^\s+OK\s+(\d+)\s*$', t, re.M)
    bad = re.findall(r'^\s+(CRASH|FREEZE|STALL|STATE|GUARD|HARNESS)\s+(\d+)', t, re.M)
    if not m or bad or int(m.group(1)) != 1000:
        sys.exit('make_docs_r39: the monkey of %s has not ended 1,000 OK (%s)' % (name, p))
res = '1,000 OK each'
for path, eds in EDITS.items():
    for i, (old, new, times) in enumerate(eds):
        if '@MONKEY@' in new:
            eds[i] = (old, new.replace('@MONKEY@', res), times)

# ---------------------------------------------------------------- write, after every old text was found once
out = {}
for path, eds in EDITS.items():
    s = io.open(path, encoding='utf-8', newline='').read()
    for old, new, times in eds:
        c = s.count(old)
        if c != times:
            sys.exit('make_docs_r39: %s: the old text stands %d times, not %d: %r' % (path, c, times, old[:100]))
        s = s.replace(old, new)
    out[path] = s
for path, s in out.items():
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
    print('make_docs_r39: %s, %d replacements' % (path, len(EDITS[path])))
