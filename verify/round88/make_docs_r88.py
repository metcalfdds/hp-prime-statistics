#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r88.py : the documents of round 88 (15 December 2026): CentralLimit beta ver05, an ordinary program and no
longer an app, starter pack v42, the Prime Loader v3i, whose cable carries CentralLimit like the other 63 programs, the
cable's own test counted again, and Lessons Learned v7zzzv.  Every replacement is exact and counted, and every file is
written only after all of them have matched, so a run that stops changes nothing.  Run once, from the repository's
root, after make_centrallimit_ver05.py, the verify script, the pack's two passes, make_v3i.py, the Loader's test,
make_usbtest_r88.py, the cable's test, the pages' accessibility check and the Data Loader's page check: it reads the
five totals from their saved outputs and stops unless each has 0 FAIL.  Then run tools/current_check_v1.py, which reads
the front README's link to the pack that this script sets.
"""
import os
import re
import subprocess

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
TEXT = {}


def get(path):
    if path not in TEXT:
        TEXT[path] = open(path, encoding='utf-8').read()
    return TEXT[path]


def sub(path, a, b, n=1):
    s = get(path)
    assert s.count(a) == n, (path, a[:80], s.count(a))
    TEXT[path] = s.replace(a, b)


def total(path):
    last = [l for l in open(path, encoding='utf-8').read().splitlines() if l.strip() and not l.startswith('exit ')][-1]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last.strip())
    assert m and m.group(2) == '0', (path, last)
    return int(m.group(1))


VT = total('verify/verify_CentralLimit_beta_ver05_output.txt')      # CentralLimit's verify script
LT = total('prime-loader/tests/test_loader_v3i_output.txt')         # the Loader's test
UT = total('prime-loader/usb/tests/test_usb_core_v3d_output.txt')   # the cable's own test
AT = total('verify/round88/pages_a11y_output.txt')                  # the two pages against WCAG 2.1 AA
DT = total('verify/round88/data_loader_page_check_output.txt')      # the Data Loader's own page check

ROGER = ('"I have the Central Limit app running on Virtual Calculator and it seems to run ok.  But when I open the '
         'connectivity kit and just drag a copy of the app over to the G1 or G2, the app starts on the Symb page '
         'again,....then if I go back on Connectivity Kit, if I delete Central Limit and then go to the Program tab and '
         'paste the program in again, then it seems to work ok....anyway, we need a simple way to load this app because '
         'students just won\'t do this--"')
STEPS = ('press **Apps**, move the highlight to CentralLimit with the arrow keys, and press the **Del** key. If a short menu '
         'of Reset and Delete opens, which it does when CentralLimit was the last app you opened, choose **Delete**, and '
         'then tap **OK** when the calculator asks "Are you sure you want to delete this app?"')

# ---------------------------------------------------------------- Lessons Learned v7zzzv
OLD, NEW = 'v7zzzu', 'v7zzzv'
src, dst = 'docs/lessons-learned_%s.md' % OLD, 'docs/lessons-learned_%s.md' % NEW
assert os.path.exists(src) and not os.path.exists(dst)
LL = src
sub(LL, "*Roger Metcalf & Claude · v7zzzu · 14 December 2026, night, round 87: the book's volumes, a program that names "
    "another, and a test that two rounds did not run (",
    "*Roger Metcalf & Claude · v7zzzv · 15 December 2026, round 88: an app made an ordinary program, because an app that "
    "arrives as files is not compiled (v7zzzu · 14 December 2026, night, round 87: the book's volumes, a program that "
    "names another, and a test that two rounds did not run (")
BLOCK = '''**What changed in v7zzzv** (15 Dec 2026; round 88, `verify/round88/README.md`). CentralLimit beta ver05, an ordinary program and no longer an app; starter pack v42; the Prime Loader v3i, whose cable carries CentralLimit like the other 63 programs.

- **An app that arrives as files is not compiled, so a program that students must load simply is an ordinary program** (§14 rule 167). Tested by Roger, 15 Dec 2026, 09:18: %s. An app dragged by the Connectivity Kit, or copied into the Virtual Calculator's folder as a folder, brings its program as text that has not been compiled. The app's `START` is in that program, so it does not run, and the calculator opens the app on a view of its own: the Symbolic view on his G1 and G2, the Numeric view on the Virtual Calculator (round 85). Pasting the program in again compiles it, which is why that worked. An ordinary program is compiled the first time it runs, and the book's other programs load by the cable and by the Kit with no extra step. So CentralLimit beta ver05 is an ordinary program: it draws its two histograms itself, because a program cannot set the Statistics 1Var app's plot settings (§10), keeps its population and its sample means in lists of its own, and travels by the cable like the other 63.
- **The steps that take an app off differ for the current app** (§14 rule 168; the Virtual Calculator, 15 Dec 2026, `verify/round88/vc/vc_record.txt`, parts D and E). Apps, the highlight on the app, the Del key: for the current app, the one last opened, a menu named after the app opens, "1 Reset" and "2 Delete", and Delete leads to "Are you sure you want to delete this app?"; for another saved app the Del key asks that at once. In the Application Library the second soft key reads Reset for the current app and for a built-in app, and Delete for a saved app that is not current, which asks the same question. OK takes the app off, and its folder with it. So the page and the program's header say to choose Delete only if a menu of Reset and Delete opens.
- **An app and an ordinary program whose routines have the same names each ran their own** (§14 rule 169; the Virtual Calculator, 15 Dec 2026, part C). With the old app CentralLimit_beta_ver04 still on the calculator, the new program showed its own opening page, the app, started afterwards, showed its own (in beta ver04's words), and the program, run again, showed its own. An old app left on a calculator does no harm, then, but the steps still take it off, so that a student sees one CentralLimit.
- **With a copy of Statistics 1Var as the current app, a program's D1 is that copy's D1** (§10; §14 rule 170; part B). The old app was the current app, and the program's D1 held the 500 numbers that round 86's tour had left in the app. So CentralLimit beta ver05 reads D1 only when the student chooses "My own data, already in D1", copies it, and writes neither D1 nor D2: a program that wrote them would write over the lists in which a student keeps data (DataLoad's, for one).

''' % ROGER
sub(LL, "**What changed in v7zzzu** (14 Dec 2026, night; round 87,", BLOCK + "**What changed in v7zzzu** (14 Dec 2026, night; round 87,")
sub(LL, "**Data columns are global and reachable.** `D1` (Statistics 1Var) and `C1`, `C2` (Statistics 2Var) can be read and "
    "written from a standalone program. Wrap the first read in `IFERR` — the variable does not exist until the app has "
    "been opened once. Writing works too: `D2 := MAKELIST(...)` puts results where every other app can reach them. "
    "`STARTAPP(\"Statistics 1Var\")` then launches the app with the data in place.\n\n",
    "**Data columns are global and reachable.** `D1` (Statistics 1Var) and `C1`, `C2` (Statistics 2Var) can be read and "
    "written from a standalone program. Wrap the first read in `IFERR` — the variable does not exist until the app has "
    "been opened once. Writing works too: `D2 := MAKELIST(...)` puts results where every other app can reach them. "
    "`STARTAPP(\"Statistics 1Var\")` then launches the app with the data in place.\n\n"
    "**Which D1** (v7zzzv; the Virtual Calculator, 15 Dec 2026, `verify/round88/vc/vc_record.txt`, part B): with a copy of "
    "Statistics 1Var as the current app (the old CentralLimit app), a program's `D1` was that copy's D1, which held the "
    "500 numbers that round 86's tour had left there. Which D1 a program reads when the current app is not a copy of "
    "Statistics 1Var was not tried. A program that keeps lists of its own leaves D1 and D2 alone (rule 170).\n\n")
sub(LL, "**So: data is reachable, configuration is not.** Instruct the user for the rest, or write your program *as* a "
    "customised app.",
    "**So: data is reachable, configuration is not.** Instruct the user for the rest, or write your program *as* a "
    "customised app. (v7zzzv: an app has a cost of its own, rule 167. One that arrives as files is not compiled, and it "
    "opens on a view of its own until its program is pasted in again; CentralLimit, the fleet's one app, became an "
    "ordinary program that draws its own histograms.)")
s = get(LL)
i = s.index("\n166. **Every round that changes `programs/` runs the cable's own test**")
j = s.index('\n', i + 1)
R = ("\n167. **A program that students load is an ordinary program, not an app** (v7zzzv; CentralLimit beta ver05): an app "
     "that arrives as files (the Connectivity Kit's drag, or a folder copied into the Virtual Calculator's folder) brings "
     "its program uncompiled, so its `START` does not run and the app opens on a view of its own until the program is "
     "pasted in again (Roger's G1 and G2, 15 Dec 2026). What only an app's settings could do (the Statistics 1Var app's "
     "histograms), the program draws itself."
     "\n168. **Steps that take an app off fit the current app and every other** (v7zzzv; the Virtual Calculator): Apps, "
     "the highlight on it, the Del key, Delete if a menu of Reset and Delete opens (it does for the current app, the one "
     "last opened; for another app the Del key asks \"Are you sure you want to delete this app?\" at once), and OK."
     "\n169. **An old app beside a new program with the same routine names is no fault, but the steps still take it off** "
     "(v7zzzv): on the Virtual Calculator each ran its own routines, in both orders, and a student should see one "
     "CentralLimit."
     "\n170. **A program reads D1 only where the student asks, and copies it** (v7zzzv; CentralLimit beta ver05): with a "
     "copy of Statistics 1Var as the current app, a program's D1 is that copy's; lists that a program keeps for itself go "
     "in file-level variables, which keep their values from one run to the next, and its results go out in exported "
     "variables (`CLT_POP`, `CLT_MEANS`).")
TEXT[LL] = s[:j] + R + s[j:]
sub(LL, "**Round 87, 14 December 2026, night (v7zzzu):",
    "**Round 88, 15 December 2026 (v7zzzv): CentralLimit beta ver05, an ordinary program** (`verify/round88/README.md`; "
    "starter pack v42, the Prime Loader v3i): no longer an app, because an app that arrives as files starts on a view of "
    "its own until its program is compiled (Roger's G1 and G2); it runs from the Program Catalog, keeps its population "
    "and its sample means in lists of its own and leaves them in `CLT_POP` and `CLT_MEANS`, draws its two full-screen "
    "plots itself on one x-axis, and travels by the cable like the other 63.\n\n"
    "**Round 87, 14 December 2026, night (v7zzzu):")
sub(LL, "| **CentralLimit** (app) |", "| **CentralLimit** (an app until beta ver04; an ordinary program since beta ver05, round 88) |")
sub(LL, "because the deleted program's routines stay in memory.",
    "because the deleted program's routines stay in memory. (v7zzzv: CentralLimit is an ordinary program since beta ver05, "
    "and an old copy of the app beside it does no harm, rule 169.)")

# ---------------------------------------------------------------- the links to it
sub('README.md', 'docs/lessons-learned_v7zzzu.md', 'docs/lessons-learned_v7zzzv.md', 3)
sub('docs/README.md', '`lessons-learned_v7zzzu.md`', '`lessons-learned_v7zzzv.md`')
sub('START_HERE.md', 'docs/lessons-learned_v7zzzu.md', 'docs/lessons-learned_v7zzzv.md', 2)
sub('CLAUDE.md', 'then `docs/lessons-learned_v7zzzu.md` (or the newest letter)', 'then `docs/lessons-learned_v7zzzv.md` (or the newest letter)')

# ---------------------------------------------------------------- CLAUDE.md
C = 'CLAUDE.md'
sub(C, 'whose Samples follow the book\'s four volumes, with starter pack v41. Say "the main set"',
    'whose Samples follow the book\'s four volumes, with starter pack v41. Round 88 (15 Dec 2026) made CentralLimit beta '
    'ver05 an ordinary program and no longer an app, because an app that arrives as files starts on a view of its own '
    'until its program is compiled (Roger, of his G1 and G2: "we need a simple way to load this app because students just '
    'won\'t do this--"), with starter pack v42 and the Prime Loader v3i, whose cable carries it like the other 63. Say '
    '"the main set"')
sub(C, "and Lessons Learned v7zzzu with rules 165 and 166) is the newest, round 86's",
    "and Lessons Learned v7zzzu with rules 165 and 166) the one before it, round 86's")
sub(C, "README; round 87's (14 Dec 2026, night: TestChooser beta ver02",
    "README; round 88's (15 Dec 2026: CentralLimit beta ver05, an ordinary program and no longer an app, built from beta "
    "ver04 by `verify/round88/make_centrallimit_ver05.py`: no `START`, `Plot` or View entries, its population and sample "
    "means in lists of its own (`cltD1`, `cltD2`) that it leaves in `CLT_POP` and `CLT_MEANS`, D1 only read, and its two "
    "full-screen plots drawn by itself; its verify script, `verify/verify_CentralLimit_beta_ver05.py`, the sweep "
    "`verify/round88/clt_sweep88.py`, a Check and a tour on the Virtual Calculator with the old app beside it, and the old "
    "app taken off as the current app and as another app, starter pack v42, the Prime Loader v3i by "
    "`verify/round88/make_v3i.py`, whose cable carries CentralLimit, the cable's test counted by "
    "`verify/round88/make_usbtest_r88.py`, and Lessons Learned v7zzzv with rules 167 to 170) is the newest, round 87's "
    "(14 Dec 2026, night: TestChooser beta ver02")
sub(C, "(`python3 tools/make_starter_pack_v9.py v42 --kit $HPKIT`)", "(`python3 tools/make_starter_pack_v9.py v43 --kit $HPKIT`)")
sub(C, "(`BONUS` in `prime-loader/build_loader_v3h.py`)", "(`BONUS` in `prime-loader/build_loader_v3i.py`)")
sub(C, "**The Prime Loader** (`prime-loader/`, v3h since 14 Dec 2026, night, which is v3g's page built from starter pack v41, "
    "whose TestChooser is beta ver02, with the Samples of the book's four volumes in the place of the old draft's chapters "
    "(round 87); v3g, of 14 Dec 2026, evening,",
    "**The Prime Loader** (`prime-loader/`, v3i since 15 Dec 2026, which is v3h's page built from starter pack v42, whose "
    "CentralLimit is beta ver05, an ordinary program that the cable carries like the others, without the page's sentences "
    "on starting an app and dragging its folder, and with a note on taking the old app off by hand (round 88); v3h, of 14 "
    "Dec 2026, night, was v3g's page built from starter pack v41, whose TestChooser is beta ver02, with the Samples of the "
    "book's four volumes in the place of the old draft's chapters (round 87); v3g, of 14 Dec 2026, evening,")
sub(C, "The build makes the Samples (`build_loader_v3h.py`: `VOLUMES`", "The build makes the Samples (`build_loader_v3i.py`: `VOLUMES`")
sub(C, "(207 less the programs sent since v3h, when TestChooser gained an older name,",
    "(208 less the programs sent since v3i, when CentralLimit came onto the cable with no older name for it to take off, "
    "because its older copies are the app's folders, 207 less them since v3h, when TestChooser gained an older name,")
sub(C, "Its test (`tests/test_loader_v3h.js`, about twenty-five minutes)", "Its test (`tests/test_loader_v3i.js`, about twenty-five minutes)")
sub(C, "**One file, one name**: `PrimeLoader_v3h.html`,", "**One file, one name**: `PrimeLoader_v3i.html`,")
sub(C, "the Kit is way 2) for programs and still the only tried way for CentralLimit and for data files.",
    "the Kit is way 2) for programs and still the only tried way for data files.")
sub(C, "Every program's first line is `#pragma mode( separator(.,;) integer(h32) )`, but for CentralLimit, the app: since its "
    "beta ver03 (round 85) its program has no pragma line, because with the line first the app that Roger pasted in by "
    "the Connectivity Kit started on the Symbolic view, and without it on its own opening page (Roger, 14 Dec 2026: \"that "
    "first line pragma needs to go!!!!!\"; Lessons Learned v7zzzs rule 160). A new program gets both",
    "Every program's first line is `#pragma mode( separator(.,;) integer(h32) )`. (CentralLimit, while it was an app, had "
    "no pragma line in its beta ver03 and ver04, because with the line first the app that Roger pasted in by the "
    "Connectivity Kit started on the Symbolic view, and without it on its own opening page (Roger, 14 Dec 2026: \"that "
    "first line pragma needs to go!!!!!\"; Lessons Learned v7zzzs rule 160); beta ver05, an ordinary program, has it "
    "again (round 88).) A new program gets both")
sub(C, "CentralLimit, the app, which the harness could not run in rounds 4 and 10,",
    "CentralLimit, then an app, which the harness could not run in rounds 4 and 10,")
sub(C, "the harness models the app's setting as `Harness.app_angle` (`tools/prime_facts_v1.py`, fact 7).\n",
    "the harness models the app's setting as `Harness.app_angle` (`tools/prime_facts_v1.py`, fact 7).\n"
    "- **A program is an ordinary program, not an app** (15 Dec 2026, round 88; Roger, 09:18, of the CentralLimit app on "
    "his G1 and G2: \"we need a simple way to load this app because students just won't do this--\"). An app that arrives "
    "as files, dragged by the Connectivity Kit or copied into the Virtual Calculator's folder as a folder, brings its "
    "program as text that has not been compiled, so its `START` does not run and the calculator opens the app on a view "
    "of its own (the Symbolic view on his G1 and G2, the Numeric view on the Virtual Calculator) until the program is "
    "pasted in again; an ordinary program is compiled the first time it runs. CentralLimit was the fleet's one app until "
    "beta ver04; beta ver05 draws its own histograms, keeps its population and its sample means in file-level lists "
    "(`cltD1`, `cltD2`) that it leaves in `CLT_POP` and `CLT_MEANS`, and reads D1 only where the student asks (with a "
    "copy of Statistics 1Var as the current app, a program's D1 is that copy's). To take an old app off: Apps, the "
    "highlight on it, the Del key, Delete if a menu of Reset and Delete opens (it does for the current app, the one last "
    "opened), and OK (the Virtual Calculator, 15 Dec 2026; Lessons Learned v7zzzv rules 167 to 170).\n")

# ---------------------------------------------------------------- README.md
RD = 'README.md'
sub(RD, 'starter-pack/HP_Prime_Statistics_Starter_Pack_v41.zip', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v42.zip')
sub(RD, 'the programs are in its Program Catalog, CentralLimit already made into its app.',
    'the programs are in its Program Catalog, CentralLimit among them, which since v42 is an ordinary program like the '
    'others.')
sub(RD, "with FDAES, FinanceLab and EpiStats each by itself) it asks which calculator",
    "with FDAES, FinanceLab and EpiStats each by itself; v3i since 15 December, with starter pack v42, in which "
    "CentralLimit is an ordinary program that the cable carries like the others) it asks which calculator")
sub(RD, '| CentralLimit (an app), SampDist', '| CentralLimit, SampDist')
sub(RD, "and none of the nine Samples, as they now are, has been sent to a G1 or a G2 yet.) The full dated record",
    "and none of the nine Samples, as they now are, has been sent to a G1 or a G2 yet. 15 December 2026: CentralLimit "
    "beta ver05, an ordinary program now and no longer an app, was Checked and run on the Virtual Calculator, and it has "
    "not been on a G1 or a G2 yet.) The full dated record")
sub(RD, '## Installing (note in particular the instructions for CentralLimit because it is an App, not a Program)', '## Installing')
sub(RD, 'all 64 programs as ready-made calculator files, CentralLimit already made into its app, copied into the '
    'calculator\'s folder while it is closed.',
    'all 64 programs as ready-made calculator files, copied into the calculator\'s folder while it is closed.')
sub(RD, 'does the copying, chapter by chapter.', 'does the copying, all 64 at once.')
s = get(RD)
a = s.index('> ⚠️ **CentralLimit: read this before installing it.**')
b = s.index('**MicroPython.** BurrLab, StudRange')
assert s.count('> ⚠️ **CentralLimit: read this before installing it.**') == 1 and a < b
assert s[a:b].count('**CentralLimit is an app, not a plain program.**') == 1
TEXT[RD] = (s[:a] +
            "> ⚠️ **CentralLimit is an ordinary program since beta ver05 (15 December 2026); until beta ver04 it was an "
            "app.** It installs like every other program here, and it runs from the Program Catalog. Roger found that the "
            "app, dragged onto his G1 and G2 by the Connectivity Kit, started on its Symbolic view and ran only after its "
            "program was pasted in again (\"we need a simple way to load this app because students just won't do "
            "this--\"), because an app that arrives as files brings its program as text that has not been compiled "
            "([round 88](verify/round88/README.md)).\n>\n"
            "> **If your calculator still has the old app, delete it**, so that only one CentralLimit is there: " + STEPS +
            " The old app does no harm in the meantime: on the Virtual Calculator the app and the new program each ran "
            "their own routines (15 December 2026).\n\n" + s[b:])
sub(RD, "**CentralLimit** (beta ver04, 14 December 2026, evening:",
    "**CentralLimit** (beta ver05, 15 December 2026: an ordinary program and no longer an app, so it loads by the cable "
    "and the Kit like the others and runs from the Program Catalog; it keeps its population and its sample means in lists "
    "of its own, leaves them in CLT_POP and CLT_MEANS, and draws its two plots itself, on one x-axis, with **Pop**, "
    "**Means** and **Back** buttons ([round 88](verify/round88/README.md); "
    "[notes](docs/changes/CentralLimit_beta_ver05_CHANGES.md)); beta ver04, 14 December 2026, evening:")
sub(RD, '"CentralLimit help n/N: Topic", an app; **see the install warning under [Installing](#installing-note-in-particular-'
    'the-instructions-for-centrallimit-because-it-is-an-app-not-a-program)**): watch',
    '"CentralLimit help n/N: Topic"; **if an old copy of the app is on your calculator, see [Installing](#installing)**): watch')
sub(RD, 'CentralLimit (written as an app)', 'CentralLimit (an app until beta ver04, then an ordinary program that draws its own plots)')

# ---------------------------------------------------------------- prime-loader/README.md
PL = 'prime-loader/README.md'
sub(PL, "The page is one file, `PrimeLoader_v3h.html`,", "The page is one file, `PrimeLoader_v3i.html`,")
sub(PL, "| Every program of the book, and the CentralLimit app. |", "| Every program of the book. |")
sub(PL, "Sample 2, sampling, estimates, and tests for means (7 programs and the app);",
    "Sample 2, sampling, estimates, and tests for means (8 programs);")
sub(PL, "please be sure to let us know on our GitHub page, github.com/metcalfdds/hp-prime-statistics/issues.) CentralLimit "
    "and data files go only by 2).",
    "please be sure to let us know on our GitHub page, github.com/metcalfdds/hp-prime-statistics/issues.) Data files go "
    "only by 2).\n\nUntil v3h the last sentence was \"CentralLimit and data files go only by 2).\"; since v3i CentralLimit "
    "is an ordinary program and goes by 1) too.")
sub(PL, "CentralLimit, which is an app of three files, and data files do not travel this way; the page says so and opens "
    "the Kit's steps for them.",
    "Data files do not travel this way; the page says so and opens the Kit's steps for them. (Until v3h CentralLimit, an "
    "app of three files, did not travel this way either; since v3i it is an ordinary program, and the cable carries it.)")
sub(PL, "### What v3h changes (14 December 2026, night): the book's four volumes, and TestChooser beta ver02\n",
    "### What v3i changes (15 December 2026): CentralLimit beta ver05, an ordinary program\n\n"
    "v3i is v3h's page built from starter pack v42, whose CentralLimit is beta ver05, an ordinary program and no longer an "
    "app (round 88, `verify/round88/README.md`). Roger had found that the app, dragged onto his G1 and G2 by the "
    "Connectivity Kit, started on its Symbolic view until its program was pasted in again (15 December 2026: \"we need a "
    "simple way to load this app because students just won't do this--\"). So the cable now carries all 64 programs, "
    "CentralLimit among them, and the page's sentences on starting an app with the Apps key and on dragging the app's "
    "folder in the Kit are gone; the sentence under the two ways ends \"Data files go only by 2).\". CentralLimit's older "
    "copies are the app's folders (`CentralLimit.hpappdir`, and `CentralLimit_beta_ver01.hpappdir` to "
    "`CentralLimit_beta_ver04.hpappdir`): the Virtual Calculator's route moves them into the backup, as it does any older "
    "copy, and the cable sends no delete for them, because what a calculator does with a program's delete for the name of "
    "an app has not been tried. So for a real HP Prime, when the choice holds CentralLimit, the page says how to take the "
    "old app off by hand: press Apps, move the highlight to CentralLimit with the arrow keys, and press the Del key; if a "
    "short menu of Reset and Delete opens, which it does when CentralLimit was the last app opened, choose Delete, and "
    "then tap OK (tried on the Virtual Calculator on 15 December 2026, with the app as the current app and as another "
    "app). Sample 2 is now 8 programs, all by cable, 890,577 characters; the other Samples are v3h's. The 64 programs that "
    "travel by cable are 6,657,004 characters, which would be 211,423 reports of a G1 and 13,050 of a G2, and they can "
    "stand on a calculator under 208 names, where 63 programs stood under 207. Every other file of the pack is v41's, "
    "byte for byte, but for the instructions (`verify/round88/pack_compare_output.txt`). `verify/round88/make_v3i.py` made "
    "the build, the page's source and the test from v3h's, each by exact replacements. The test, `tests/test_loader_v3i.js`: "
    "%d PASS, 0 FAIL; the cable's own test, with a reference made again from `programs/`: %d PASS, 0 FAIL; "
    "`tools/pages_a11y_v1.js` on the Prime Loader v3i and the Data Loader: %d PASS, 0 FAIL. **CentralLimit has not gone "
    "down the cable to a G1 or a G2 yet.**\n\n"
    "### What v3h changes (14 December 2026, night): the book's four volumes, and TestChooser beta ver02\n" % (LT, UT, AT))
sub(PL, '| `PrimeLoader_v3h.html` |', '| `PrimeLoader_v3i.html` |')
sub(PL, '| `loader_template_v3h.html` |', '| `loader_template_v3i.html` |')
sub(PL, "| `build_loader_v3h.py` | `python3 build_loader_v3h.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v41.zip",
    "| `build_loader_v3i.py` | `python3 build_loader_v3i.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v42.zip")
sub(PL, "| `tests/test_loader_v3h.js` | The Chromium test: `node tests/test_loader_v3h.js PrimeLoader_v3h.html "
    "../starter-pack/HP_Prime_Statistics_Starter_Pack_v41.zip`",
    "| `tests/test_loader_v3i.js` | The Chromium test: `node tests/test_loader_v3i.js PrimeLoader_v3i.html "
    "../starter-pack/HP_Prime_Statistics_Starter_Pack_v42.zip`")

# ---------------------------------------------------------------- prime-loader/usb/README.md
UR = 'prime-loader/usb/README.md'
sub(UR, "- **An app and a data file.** CentralLimit is three files in a folder, and a matrix is not a program; nobody "
    "reports sending either this way. They stay with the Kit.\n",
    "- **A data file.** A matrix is not a program, and nobody reports sending one this way, so it stays with the Kit. "
    "(CentralLimit, three files in a folder while it was an app, stayed with the Kit too; since its beta ver05, round 88, "
    "it is an ordinary program, which the cable carries.)\n")
sub(UR, "- CentralLimit and data files are named as not travelling this way, and the Kit's steps open for them.\n",
    "- Data files are named as not travelling this way, and the Kit's steps open for them (CentralLimit, the app, too, "
    "until the Loader's v3h).\n")

# ---------------------------------------------------------------- verify/README.md
VR = 'verify/README.md'
sub(VR, "**TestChooser beta ver02** (14 December 2026, night, round 87;",
    "**CentralLimit beta ver05** (15 December 2026, round 88; `verify/round88/`, whose README is the round's account): an "
    "ordinary program and no longer an app, because an app that arrives as files starts on a view of its own until its "
    "program is compiled (Roger, 15 December 2026, on his G1 and G2). `verify_CentralLimit_beta_ver05.py` and its saved "
    "output, %d PASS, 0 FAIL: the build; the pragma line, and no `START`, `Plot`, `RESET`, View entry or plot setting of "
    "the Statistics 1Var app; D2 never named and D1 only read; every code line that left or came; the words, the boxes "
    "and the returned line in their room; each form's refusals and limits as in beta ver04; the student's D1 and D2 "
    "untouched; `CLT_POP` and `CLT_MEANS`; the two full-screen plots against their counts; every other page as beta ver04 "
    "drew it; the sweep of 51 populations at the ends of the ranges (`round88/clt_sweep88.py`); the monkey (300 runs, and "
    "200 with odd lists) and directed runs on each plot; and the checked file. The round also holds the Prime Loader "
    "v3i's build (`round88/make_v3i.py`), whose cable carries CentralLimit, and the cable's own test counted again "
    "(`round88/make_usbtest_r88.py`).\n\n"
    "**TestChooser beta ver02** (14 December 2026, night, round 87;" % VT)

# ---------------------------------------------------------------- docs/test-status.md
TS = 'docs/test-status.md'
sub(TS, "- **14 December 2026, night: round 87. TestChooser beta ver02,",
    "- **15 December 2026: round 88. CentralLimit beta ver05, an ordinary program, starter pack v42 and the Prime Loader "
    "v3i (`verify/round88/README.md`).** Tested by Roger, 15 December 2026: the app, dragged onto his G1 and G2 by the "
    "Connectivity Kit, started on its Symbolic view, and it worked after its program was pasted in again (\"we need a "
    "simple way to load this app because students just won't do this--\"). Beta ver05 is an ordinary program that draws "
    "its own plots, keeps its lists to itself and travels by the cable like the others. Its verify script: %d PASS, 0 "
    "FAIL; Checked and toured on the Virtual Calculator, beside the old app and after the old app was taken off. The "
    "Loader's test: %d PASS, 0 FAIL; the cable's own test: %d PASS, 0 FAIL. Not yet on a G1 or a G2.\n"
    "- **14 December 2026, night: round 87. TestChooser beta ver02," % (VT, LT, UT))

# ---------------------------------------------------------------- write everything, then move Lessons Learned
for path, text in TEXT.items():
    open(path, 'w', encoding='utf-8').write(text)
subprocess.run(['git', 'mv', src, dst], check=True)
print('done: CentralLimit\'s verify script %d PASS, the Loader\'s test %d PASS, the cable\'s %d PASS, the pages %d PASS, '
      'the Data Loader\'s page check %d PASS' % (VT, LT, UT, AT, DT))
