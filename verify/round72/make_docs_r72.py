#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r72.py -- round 72 (8 Dec 2026, night): the documents that count the programs, the starter pack and the
Prime Loader, changed for the 28 programs that round 72 took from candidates/ into programs/, by exact replacements
(each old text must stand as often as the script says, or the run stops).  Round 30 changed these documents by hand;
this round does it by a script, so that each change can be read here and made again.

Changes: README.md, START_HERE.md, CLAUDE.md, index.html, candidates/README.md, extras/README.md, extras/showcase/README.md,
docs/test-status.md, prime-loader/README.md, tools/README.md, verify/README.md, the newest change note of each of the
28 (a paragraph at the top), and writes docs/changes/StarterPack_v35_NOTES.md.  It reads the Prime Loader test's last
line (prime-loader/tests/test_loader_v3a_output.txt) and the cable test's, so it runs after both tests.

    python3 verify/round72/make_docs_r72.py
"""
import glob, io, json, os, re, sys, zipfile, hashlib

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)


WRITES = {}                                       # every file is written at the end, so a failed replacement writes nothing


def rd(p):
    return WRITES[p] if p in WRITES else io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    WRITES[p] = s


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        sys.exit('make_docs_r72: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:100]))
    return s.replace(a, b)


def last_line(p, pat):
    m = [l for l in rd(p).splitlines() if re.match(pat, l)]
    if not m:
        sys.exit('make_docs_r72: no result line in ' + p)
    return m[-1]


LOADER_TEST = last_line('prime-loader/tests/test_loader_v3a_output.txt', r'^\d+ PASS, \d+ FAIL$')
CABLE_TEST = last_line('prime-loader/usb/tests/test_usb_core_v3d_output.txt', r'^\d+ PASS, \d+ FAIL$')
assert LOADER_TEST.endswith(' 0 FAIL') and CABLE_TEST.endswith(' 0 FAIL'), (LOADER_TEST, CABLE_TEST)
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip'
PACK_SHA = hashlib.sha256(open(PACK, 'rb').read()).hexdigest()[:12]
PACK_MB = '%.2f' % (os.path.getsize(PACK) / 1e6)

SIX = ['CorrLab', 'DiceLab', 'CoinLab', 'FishLab', 'TippettLab', 'FinanceLab']      # How_to_run_these_six.txt, 8 Dec
SIX_WORDS = 'CorrLab, DiceLab, CoinLab, FishLab, TippettLab and FinanceLab'
SAMPLE = {}                                       # program: (Sample number, its title), from the Loader's catalog
html = rd('prime-loader/PrimeLoader_v3a.html')
m = re.search(r'const CAT = (\{.*?\});\n', html)
cat = json.loads(m.group(1))
for i, g in enumerate(cat['groups']):
    for k in g['programs']:
        SAMPLE.setdefault(k, (i + 1, g['title']))
assert len(cat['groups']) == 12 and len(cat['programs']) == 64

# ---- README.md ----
p = 'README.md'
s = rd(p)
s = rep(s, 'Here is a set of **36 teaching programs for the HP Prime**', 'Here is a set of **64 teaching programs for the HP Prime**', p + ' intro')
s = rep(s, '**No calculator? Try all 36 on HP\'s free Virtual Calculator.** Download the **[starter pack](https://github.com/metcalfdds/hp-prime-statistics/raw/main/starter-pack/HP_Prime_Statistics_Starter_Pack_v34.zip)** (one 1.9 MB zip,',
        '**No calculator? Try all 64 on HP\'s free Virtual Calculator.** Download the **[starter pack](https://github.com/metcalfdds/hp-prime-statistics/raw/main/starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip)** (one 2.7 MB zip,', p + ' pack link')
s = rep(s, 'v2z since 1 December, with starter pack v34, in which FitCheck is beta ver03)',
        'v2z since 1 December, with starter pack v34, in which FitCheck is beta ver03; v3a since 8 December, with starter pack v35, which holds all 64 programs, with Samples 9 to 12 for the book\'s Sections II, III and IV)', p + ' Loader versions')
s = rep(s, '**The Virtual Calculator** takes all 36 programs, added to what is there', '**The Virtual Calculator** takes all 64 programs, added to what is there', p + ' Loader, Virtual Calculator')
s = rep(s, 'by human me. The full device checklists,',
        'by human me (8 December 2026: the 28 programs that joined the main set that day are the exception, because Roger has begun running six of them on his G1, ' + SIX_WORDS + ', and the other 22 have run only on the Virtual Calculator so far). The full device checklists,', p + ' tested')
ROWS = ('| **Forensic statistics, for the book\'s Section II** (29 November to 1 December 2026; in the main set since 8 December) | LRLab (the likelihood ratio), ProfileLab (how rare a DNA profile is), GlassLab (comparing glass), TippettLab (can a method\'s likelihood ratios be trusted?), LineupLab (eyewitness lineups), NetLab (small Bayesian networks), BenfordLab (Benford\'s law), MetaLab (meta-analysis), IDLab (positive identification), FDAES (age from the teeth) |\n'
        '| **Six games that show principles of statistics** (3 to 5 December 2026; in the main set since 8 December) | TankLab (the German tank problem), DiceLab (a fair or a loaded die), CoinLab (real or fake coin flips), MontyLab (the Monty Hall game), FishLab (catch, tag and catch again), CorrLab (guess the correlation) |\n'
        '| **Research methods, for the book\'s Section III** (5 December 2026; in the main set since 8 December) | DesignChooser (from a question to a design), RRLab (randomized response), MeasureLab (reliability and validity), ConfoundLab (a third variable), RTMLab (regression to the mean), SeriesLab (an interrupted time series), RateLab (counts and rates), HotSpotLab (crime hot spots), NetworkLab (a network of people), CheckLab (is a published number right?), GraphLab (honest and misleading graphs) |\n'
        '| **Business and finance, for the book\'s Section IV** (6 to 8 December 2026; in the main set since 8 December) | FinanceLab (the money keys of HP\'s 12C, and nine more pages from HP\'s business calculators, each with plots) |\n')
i = s.find('| **Five new advanced programs** (29 November 2026; not yet run on a G1 or a G2) |')
j = s.find('\n', i) + 1
assert i > 0
s = s[:j] + ROWS + s[j:]
s = rep(s, 'Together, these 36 programs currently run to more than **108,000 lines**: 73,000 of PPL code, 1,160 of MicroPython (in five of them), and 29,500 lines of comments',
        'Together, these 64 programs currently run to more than **154,000 lines**: 105,000 of PPL code, 1,160 of MicroPython (in five of them), and 41,000 lines of comments', p + ' lines')
s = rep(s, 'The largest is EpiStats at about 6,300 lines -- I wrote', 'The largest is now FinanceLab, at about 7,600 lines, and next is EpiStats at about 6,300 lines -- I wrote', p + ' largest')
s = rep(s, 'all 36 programs as ready-made calculator files', 'all 64 programs as ready-made calculator files', p + ' pack paragraph')
s = rep(s, '(since round 45 its current version is the candidate FDAES beta ver01, below,', '(since round 45 its current version is FDAES beta ver01, below, a candidate until round 72,', p + ' FDAES extras')
s = rep(s, '### Candidates for the second volume (29 November to 1 December 2026)\n\n'
           'A program that is written and checked, and has not yet been on a calculator in the author\'s hands, waits in [candidates/](candidates/README.md): it is not in the starter pack or on the Prime Loader page, and the book does not count it. Its checked calculator file is in a zip beside its source, for anyone who wants to try it.',
        '### For the second volume, and six games (29 November to 7 December 2026)\n\n'
        'These programs, and the research methods programs and FinanceLab below, were written and checked one at a time as candidates in [candidates/](candidates/README.md), and on 8 December 2026 [round 72](verify/round72/README.md) took all 28 into [programs/](programs/) at once (Roger: "OH I think I want them all to go in"), so they are in the starter pack (v35) and on the Prime Loader page (v3a), in Samples of their own on a real HP Prime. The book is still a draft, and nothing has gone to students yet. Each one has been Checked and run on the Virtual Calculator, and each has its verify script, its monkey test of 1,000 runs and its change note with a device checklist. Six of them (' + SIX_WORDS + ') have gone onto Roger\'s G1, where he has begun running them; **the other 22 have not yet run on a G1 or a G2.**',
        p + ' second volume heading')
s = rep(s, '### Candidates for the research methods part (5 December 2026)', '### For the research methods part (5 December 2026)', p + ' research heading')
s = rep(s, 'Each one is a candidate: it is in `candidates/`, in no starter pack and in no Sample of the Prime Loader, and it has been Checked and run on the Virtual Calculator and **not yet on a G1 or a G2** ([round 53](verify/round53/README.md)).',
        'Each one was a candidate until round 72 took it into `programs/`; on a real HP Prime they come in Sample 11 of the Prime Loader (Section III), and each has been Checked and run on the Virtual Calculator and **not yet on a G1 or a G2** ([round 53](verify/round53/README.md)).', p + ' research paragraph')
s = rep(s, 'Three more candidates are **optional** in the plan, and whether they are in is Roger\'s decision (',
        'Three more were **optional** in the plan, and Roger took them in with the rest on 8 December (', p + ' optional')
s = rep(s, 'Three things that go with the book but are not among its thirty-six programs', 'Three things that go with the book but are not among its sixty-four programs', p + ' extras')
wr(p, s)

# ---- extras/README.md ----
p = 'extras/README.md'
s = rd(p)
s = rep(s, 'but are not among the thirty-six *Statisticles* the book teaches with', 'but are not among the sixty-four *Statisticles* the book teaches with', p)
wr(p, s)

# ---- START_HERE.md ----
p = 'START_HERE.md'
s = rd(p)
s = rep(s, 'This repository holds **36 teaching programs** for the HP Prime', 'This repository holds **64 teaching programs** for the HP Prime', p + ' intro')
s = rep(s, 'puts all 36 on HP\'s free Virtual Calculator', 'puts all 64 on HP\'s free Virtual Calculator', p + ' pack')
wr(p, s)

# ---- index.html ----
p = 'index.html'
s = rd(p)
s = rep(s, 'All 36 programs as plain text,', 'All 64 programs as plain text,', p)
wr(p, s)

# ---- extras/showcase/README.md ----
p = 'extras/showcase/README.md'
s = rd(p)
s = rep(s, 'they are kept apart from the 36 programs in `programs/` and from the candidates in `candidates/`',
        'they are kept apart from the 64 programs in `programs/` and from any candidates in `candidates/`', p)
wr(p, s)

# ---- candidates/README.md ----
p = 'candidates/README.md'
s = rd(p)
s = rep(s, '*Begun 28 November 2026 (round 24). Roger: "yes lets start working on these extra programs for our advanced section".*\n\n',
        '*Begun 28 November 2026 (round 24). Roger: "yes lets start working on these extra programs for our advanced section".*\n\n'
        '**Round 72 (8 December 2026, night) took all 28 candidates into `programs/`** (Roger: "OH I think I want them all to go in"; and, a minute later: "We still just working on a draft remember, nothings published yet"), so this folder holds no candidate now and waits for the next one. Each file moved unchanged; its checked file\'s zip is in `verify/round72/checked/`; the starter pack (v35) and the Prime Loader (v3a) carry all 28. Six of them (' + SIX_WORDS + ') had gone onto Roger\'s G1 when the round was made, and the other 22 have run only on the Virtual Calculator, so this is the author\'s exception to the rule below, as round 30 was ([round 72](../verify/round72/README.md)). The first table says what each of the 28 was; where it names this folder, the files stood here until round 72.\n\n', p + ' round 72')
s = rep(s, '| Candidate | What it does | Its notes |', '| Candidate (in `programs/` since round 72) | What it does | Its notes |', p + ' table')
wr(p, s)

# ---- docs/test-status.md ----
p = 'docs/test-status.md'
s = rd(p)
ENTRY = ('- **8 December 2026, night: round 72. All 28 candidates into `programs/`, starter pack v35 and the Prime Loader v3a (`verify/round72/README.md`).** '
         'Roger, of the 28 candidates: "OH I think I want them all to go in", and "We still just working on a draft remember, nothings published yet". '
         'Each file moved unchanged, and the 46 scripts that read one of them by its old place now read the new one. The fleet\'s name check over the 64 programs: 0 collisions; `case_scan_v3 --strict` on the 28: nothing found; `screen_text_v1` over the 64: 0 places. '
         'Starter pack v35 holds 63 programs, the app and the bonus, every one a checked file. The Prime Loader v3a puts the six games in the Samples for their chapters, makes Samples 9 to 12 of the book\'s Sections II, III and IV, and sends a program of more than 250,000 characters by itself (EpiStats, FDAES and FinanceLab); its test: '
         + LOADER_TEST + '. The cable\'s own test: ' + CABLE_TEST + '. The newest verify script of each of the 28, run again after the move: 1,049 checks, 1 failed, IDLab\'s S6, because FinanceLab beta ver10 uses IDLab\'s prefix for local variables of its Interest rates page (`idNm` is also a variable of IDLab\'s file); a routine\'s locals cannot clash with another program on the calculator, and the names are for FinanceLab\'s next version to change. Six of the 28 (' + SIX_WORDS + ') have gone onto Roger\'s G1; **the other 22 have run only on the Virtual Calculator.**\n')
s = rep(s, '- **8 December 2026, night: round 71.', ENTRY + '- **8 December 2026, night: round 71.', p)
wr(p, s)

# ---- tools/README.md ----
p = 'tools/README.md'
s = rd(p)
s = rep(s, '`python3 make_starter_pack_v8.py v35 --kit PATH --checked FOLDER` builds every program in `programs/` into `starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip` (the next pack\'s number; v34 is the current one, round 41)',
        '`python3 make_starter_pack_v8.py v36 --kit PATH --checked FOLDER` builds every program in `programs/` into `starter-pack/HP_Prime_Statistics_Starter_Pack_v36.zip` (the next pack\'s number; v35 is the current one, round 72)', p)
wr(p, s)

# ---- verify/README.md ----
p = 'verify/README.md'
s = rd(p)
PARA = ('**Round 72: all 28 candidates into `programs/`** (8 December 2026, night; `verify/round72/README.md`, the round\'s account; Roger: "OH I think I want them all to go in"). '
        '`round72/make_round72.py` moved the 28 sources from `candidates/` into `programs/` and their checked zips into `round72/checked/`, each byte for byte, and pointed the 46 scripts that read one of them at the new places; '
        '`round72/make_v3a.py` made the Prime Loader v3a; `round72/make_usbtest_r72.py` the cable test\'s four counts; `round72/make_docs_r72.py` these documents. '
        'The latest verify script of each of the 28 ran again after the move (`round72/rerun_verify_r72.txt`), after `round72/fix_after_move_r72.py` had mended what their first run found: 17 of them compared the program\'s names with every word of `programs/*.txt`, which now holds the program itself, and of comments and quoted text, where later programs name it; two built a path from a name; and round 44\'s, MontyLab\'s and eleven research methods scripts read a file that round 68 replaced (TippettLab beta ver02, CoinLab beta ver01, FishLab beta ver02), so they could not run since round 68 and read it from git now. Where an older script names `candidates/`, the file stood there until round 72.\n\n')
s = rep(s, '**Round 71: what our Virtual Calculator said about the programs of a new book on the Prime**', PARA + '**Round 71: what our Virtual Calculator said about the programs of a new book on the Prime**', p)
wr(p, s)

# ---- prime-loader/README.md ----
p = 'prime-loader/README.md'
s = rd(p)
s = rep(s, '| Virtual Calculator | **All 36 programs**; there is nothing to choose |', '| Virtual Calculator | **All 64 programs**; there is nothing to choose |', p + ' table VC')
s = rep(s, '| A real HP Prime | **A group of chapters**, one of eight: Chapters 1–3, 4–6, 7–9, 10–12, 13–15, and Advanced 1, 2 and 3 |',
        '| A real HP Prime | **A Sample**, one of twelve: Chapters 1–3, 4–6, 7–9, 10–12, 13–15, Advanced 1, 2 and 3, and (since v3a) Section II, FDAES by itself, Section III and Section IV |', p + ' table real')
s = rep(s, 'Advanced 1 is EpiStats by itself, the longest program of all (Roger: "I wounder if we maybe should handle EpiStats separately from the others?"), and Advanced 2 and 3 hold six and seven.',
        'Advanced 1 is EpiStats by itself, then the longest program of all (Roger: "I wounder if we maybe should handle EpiStats separately from the others?"), and Advanced 2 and 3 hold six and seven. Since v3a the six games are in the Samples for the chapters that use them, the programs of the book\'s Sections II, III and IV are Samples 9 to 12, and every program of more than 250,000 characters is in a Sample by itself: EpiStats, FDAES (Sample 10) and FinanceLab (Sample 12).', p + ' table groups')
s = rep(s, '| Either | *Only the programs I tick* (under "More choices") | The programs ticked in a list of all 36. | Stays. |',
        '| Either | *Only the programs I tick* (under "More choices") | The programs ticked in a list of all 64. | Stays. |', p + ' table either')
sizes = '; '.join('Sample %d, %s, %s' % (i + 1, g['title'], format(g['chars'], ',')) for i, g in enumerate(cat['groups']))
V3A = ('### What v3a changes (8 December 2026): starter pack v35, and 64 programs\n\n'
       'Round 72 took the 28 candidates into `programs/` (Roger: "OH I think I want them all to go in"), so starter pack v35 holds 63 programs and the app, and the Population is 64 ([round 72](../verify/round72/README.md)). The page\'s words and controls are v2z\'s; what changed is in the catalog that the build writes, and one line of the page\'s code:\n\n'
       '- **The six games go where the book uses them** (the book\'s index of the *Statisticles*, 8 December 2026): TankLab and FishLab in Sample 1 (Chapters 1–3), CoinLab and MontyLab in Sample 2 (Chapters 4–6), DiceLab in Sample 4 (Chapters 10–12) and CorrLab in Sample 5 (Chapters 13–15).\n'
       '- **The book\'s later sections are Samples of their own** (`SECTIONS` in the build), after Advanced 3, so that Samples 1 to 8 keep the numbers that Roger gave them on 18 November and the book uses: Sample 9 is Section II (forensic statistics, nine programs), Sample 10 is FDAES by itself (Section II), Sample 11 is Section III (research methods, eleven programs) and Sample 12 is Section IV (FinanceLab by itself).\n'
       '- **A program of more than 250,000 characters goes in a Sample by itself** (`ALONE_AT`): EpiStats, as before, and FDAES (275,392 characters) and FinanceLab (310,124). The number is chosen, not measured: EpiStats is the only long program that a calculator has been seen to refuse with programs sent behind it.\n'
       '- **The tag beside a program in the list to tick** names its section ("Section II") where no chapter names it (`chaptersOf` in the page).\n\n'
       'The Samples, in characters by cable: ' + sizes + '. The largest is still Chapters 7–9, under the hard limit of 1,500,000. The 63 programs that travel by cable are 6,475,260 characters, which would be 205,655 reports of a G1 and 12,696 of a G2, and they can stand on a calculator under 158 names in all, each program\'s own name and its older names.\n\n'
       '`verify/round72/make_v3a.py` made the build, the page\'s source and the test from v2z\'s, each by exact replacements, with the cable\'s numbers counted from pack v35. `loader_core_v3.js` and `usb/prime_usb_v3d.js` did not change. `tests/test_loader_v3a.js`: **' + LOADER_TEST + '** (`tests/test_loader_v3a_output.txt`); the cable\'s own test, with a reference made again from `programs/`: ' + CABLE_TEST + '.\n\n'
       '**Not yet seen on a calculator:** any Sample as v3a makes it, by the cable or by the Kit, and Samples 9 to 12 at all.\n\n')
s = rep(s, '### What v2z changes (1 December 2026): starter pack v34\n', V3A + '### What v2z changes (1 December 2026): starter pack v34\n', p + ' v3a section')
s = rep(s, '| `PrimeLoader_v2z.html` | The page, built: open this one. About 2.8 MB, all 36 programs inside, checked, and the bonus, Sudoku. |',
        '| `PrimeLoader_v3a.html` | The page, built: open this one. About 3.8 MB, all 64 programs inside, checked, and the bonus, Sudoku. |', p + ' files page')
s = rep(s, '| `loader_template_v2z.html` |', '| `loader_template_v3a.html` |', p + ' files template')
s = rep(s, '| `build_loader_v2z.py` | `python3 build_loader_v2z.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v34.zip --kit PATH_TO_hp-prime-kit`. Holds the chapter list (`CHAPTERS`: the column "In this book" of the book\'s table, written by `verify/round31/make_v2x.py`), the 14 advanced programs (`ADVANCED`),',
        '| `build_loader_v3a.py` | `python3 build_loader_v3a.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip --kit PATH_TO_hp-prime-kit`. Holds the chapter list (`CHAPTERS`: the column "In this book" of the book\'s table, written by `verify/round31/make_v2x.py`, with the six games since v3a), the 14 advanced programs (`ADVANCED`), the programs of the book\'s Sections II, III and IV (`SECTIONS`, since v3a), the size above which a program goes alone (`ALONE_AT`, 250,000 characters),', p + ' files build')
s = rep(s, '| `tests/test_loader_v2z.js` | The Chromium test: `node tests/test_loader_v2z.js PrimeLoader_v2z.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v34.zip` (Playwright; about thirteen minutes,',
        '| `tests/test_loader_v3a.js` | The Chromium test: `node tests/test_loader_v3a.js PrimeLoader_v3a.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip` (Playwright; about twenty minutes,', p + ' files test')
wr(p, s)

# ---- CLAUDE.md ----
p = 'CLAUDE.md'
s = rd(p)
s = rep(s, 'Thirty-six teaching programs for the HP Prime calculator in PPL (five carry MicroPython)', 'Sixty-four teaching programs for the HP Prime calculator in PPL (five carry MicroPython)', p + ' intro')
s = rep(s, 'and found it fast enough: "for all the plots use soft key "Plot" for consistency...some use "Curve""). Read `START_HERE.md`',
        'and found it fast enough: "for all the plots use soft key "Plot" for consistency...some use "Curve""). Round 72 (8 Dec 2026, night) took all 28 candidates into `programs/` (Roger: "OH I think I want them all to go in"; "We still just working on a draft remember, nothings published yet"), when six of them had gone onto his G1 (CorrLab, DiceLab, CoinLab, FishLab, TippettLab and FinanceLab) and 22 had run only on the Virtual Calculator, with starter pack v35 and the Prime Loader v3a, so `candidates/` waits for the next one. Say "the main set" for `programs/`, never "published": the book is a draft and nothing has gone to students. Read `START_HERE.md`', p + ' round 72')
s = rep(s, 'its records and a README; round 71\'s (8 Dec 2026, night: no program changed;',
        'its records and a README; round 72\'s (8 Dec 2026, night: all 28 candidates into `programs/` by `verify/round72/make_round72.py`, which moved each file byte for byte and pointed the 46 scripts that read one of them at the new places, with starter pack v35, the Prime Loader v3a by `make_v3a.py`, the cable test\'s four counts by `make_usbtest_r72.py` and the documents by `make_docs_r72.py`) is the newest, round 71\'s (8 Dec 2026, night: no program changed;', p + ' round list')
s = rep(s, 'with Lessons Learned v7zzzj) is the newest, round 70\'s', 'with Lessons Learned v7zzzj) the one before it, round 70\'s', p + ' round 71 no longer newest')
s = rep(s, '(`python3 tools/make_starter_pack_v8.py v35 --kit $HPKIT`)', '(`python3 tools/make_starter_pack_v8.py v36 --kit $HPKIT`)', p + ' next pack')
s = rep(s, 'is not one of the 36 *Statisticles*.', 'is not one of the 64 *Statisticles*.', p + ' bonus count')
s = rep(s, '`BONUS` in `prime-loader/build_loader_v2z.py`', '`BONUS` in `prime-loader/build_loader_v3a.py`', p + ' bonus build')
s = rep(s, '- **The Prime Loader** (`prime-loader/`, v2z since 1 Dec 2026, which is v2y\'s page built from starter pack v34, whose FitCheck is beta ver03; v2y,',
        '- **The Prime Loader** (`prime-loader/`, v3a since 8 Dec 2026, built from starter pack v35, which holds the 28 programs of round 72, so the Population is 64: the six games are in the Samples for their chapters, Samples 9 to 12 are the book\'s Sections II, III and IV, and a program of more than 250,000 characters goes alone; v2z, of 1 Dec 2026, was v2y\'s page built from starter pack v34, whose FitCheck is beta ver03; v2y,', p + ' Loader versions')
s = rep(s, '(`build_loader_v2z.py`: `CHAPTERS`, `ADVANCED`, `CHAPTER_GROUPS`, `ALONE` and `LIMIT`)', '(`build_loader_v3a.py`: `CHAPTERS`, `ADVANCED`, `SECTIONS`, `CHAPTER_GROUPS`, `ALONE`, `ALONE_AT` and `LIMIT`)', p + ' build names')
s = rep(s, 'sent to his G1 with two programs behind it, it would not run and the calculator reset; sent alone, it ran.',
        'sent to his G1 with two programs behind it, it would not run and the calculator reset; sent alone, it ran. **Since v3a a program of more than 250,000 characters goes in a Sample by itself** (`ALONE_AT`; chosen, not measured): EpiStats, FDAES and FinanceLab; **and the programs of the book\'s Sections II, III and IV are Samples 9 to 12** (`SECTIONS`), after Advanced 3, so that Samples 1 to 8 keep their numbers, while the six games go into the Samples for the chapters that use them.', p + ' alone')
s = rep(s, '(79 less the programs sent since v2z, when FitCheck gained a third older name,', '(158 less the programs sent since v3a, when 28 programs came with their older names, 79 less them in v2z, when FitCheck gained a third older name,', p + ' room')
s = rep(s, 'Its test (`tests/test_loader_v2z.js`, about thirteen minutes)', 'Its test (`tests/test_loader_v3a.js`, about twenty minutes)', p + ' test')
s = rep(s, '"The Population: all 36 *Statisticles*" (31 until round 30), "A Sample of *Statisticles*", Sample 1 to Sample 8.',
        '"The Population: all 64 *Statisticles*" (31 until round 30, 36 until round 72), "A Sample of *Statisticles*", Sample 1 to Sample 12 (8 until round 72).', p + ' Population')
s = rep(s, '`PrimeLoader_v2z.html`, which needs nothing beside it', '`PrimeLoader_v3a.html`, which needs nothing beside it', p + ' page name')
s = rep(s, '(Round 30, 29 Nov 2026, was the author\'s exception: he chose to take the first five in with the book\'s Draft 140 before a calculator had run them, "Book and Loader now", and the pack, the Loader and the book say so.',
        '(Round 30, 29 Nov 2026, was the author\'s exception: he chose to take the first five in with the book\'s Draft 140 before a calculator had run them, "Book and Loader now", and the pack, the Loader and the book say so. Round 72, 8 Dec 2026, was the second: he took all 28 in when six had gone onto his G1, "OH I think I want them all to go in", and their checked zips are in `verify/round72/checked/`.', p + ' exception')
wr(p, s)

# ---- the change notes of the 28 ----
for f in sorted(glob.glob('programs/*.txt')):
    name = os.path.basename(f)[:-4]
    k = name.split('_beta_')[0]
    if not os.path.exists('verify/round72/checked/%s_checked.zip' % name):
        continue
    note = 'docs/changes/%s_CHANGES.md' % name
    s = rd(note)
    n, title = SAMPLE[k]
    run = ('It is one of the six that went onto Roger\'s G1 on 8 December 2026 (`How_to_run_these_six.txt`), where he has begun running them; its device checklist below is still to be worked through.'
           if k in SIX else '**It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator.')
    para = ('**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/%s.txt`, and the zip with its checked file is now `verify/round72/checked/%s_checked.zip`. '
            'It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample %d, %s, because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. %s '
            'Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).' % (name, name, n, title, run))
    i = s.find('\n\n')
    assert s.startswith('# ') and i > 0 and 'round 72' not in s[:i + 400], note
    s = s[:i] + '\n\n' + para + s[i:]
    wr(note, s)

# ---- docs/changes/StarterPack_v35_NOTES.md ----
z = zipfile.ZipFile(PACK)
wr('docs/changes/StarterPack_v35_NOTES.md',
   '# Starter pack v35: notes (8 December 2026)\n\n'
   'Built by `tools/make_starter_pack_v8.py v35 --kit KIT`, then again with `--checked FOLDER` (`StarterPack_v6_NOTES.md` has the two passes). SHA-256 of the zip begins `' + PACK_SHA + '`.\n\n'
   '## Why\n\n'
   'Round 72 (8 December 2026, night). Roger, of the 28 candidates: "OH I think I want them all to go in", and a minute later: "We still just working on a draft remember, nothings published yet". `verify/round72/README.md` is the round\'s account.\n\n'
   '## What changed\n\n'
   '- **28 programs more**, the 28 that were candidates: LRLab, ProfileLab, GlassLab, TippettLab, LineupLab, NetLab, BenfordLab, MetaLab, IDLab and FDAES (for the book\'s Section II), the six games TankLab, DiceLab, CoinLab, MontyLab, FishLab and CorrLab, the eleven programs for the research methods part (ConfoundLab, RTMLab, MeasureLab, SeriesLab, DesignChooser, RateLab, HotSpotLab, NetworkLab, RRLab, GraphLab and CheckLab), and FinanceLab (for Section IV). Each one\'s file is the checked file that the Virtual Calculator wrote back after one Check in the program\'s own round, before anything was run (now in `verify/round72/checked/`), so the pack holds 63 programs, the app\'s three files and the bonus.\n'
   '- **Nothing else.** The other 35 programs, the app\'s three files, the bonus and `Sample data (optional)/M1.hpmat` are v34\'s, byte for byte. `READ_ME_FIRST.txt` differs from v34\'s in its first line (v35, 2026-12-08), in the 28 new rows of its table, and in "not one of the 64 Statisticles" for the bonus. The builder is v8, unchanged. The zip is ' + PACK_MB + ' MB.\n\n'
   '## What has been tested\n\n'
   'The second pass of the builder read every checked file\'s source back, found each equal to its file in `programs/`, and found a compiled block in each (`verify/round72/pack_v35_pass2_output.txt`). Each of the 28 was Checked and toured on the Virtual Calculator in its own round. Six of them (' + SIX_WORDS + ') have gone onto Roger\'s G1, where he has begun running them; **the other 22 have not run on a G1 or a G2.**\n\n'
   '## What the version means for someone who copies the pack by hand\n\n'
   'The 28 are new names, so nothing of v34 is replaced. Someone who has put a candidate on a calculator from its zip already has a file of the same name, and copying v35 over it replaces it with the same program. Step 2 of the instructions says to move older copies out first, and why; the Prime Loader (v3a) does it for the person who uses it.\n')
for _p, _s in WRITES.items():
    io.open(_p, 'w', encoding='utf-8', newline='').write(_s)
print('make_docs_r72: wrote %d documents; Loader test' % len(WRITES), LOADER_TEST, '; cable test', CABLE_TEST)
