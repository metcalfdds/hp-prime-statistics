#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r31.py -- round 31 (29 Nov 2026, evening): the documents that name the Prime Loader's version, its Samples
and the limit for a Sample, brought to v2x by exact replacements (each old text must stand the stated number of times,
or the run stops).  The numbers come from the round's own records: the build's output, the test's output, and the
outputs of the other three checks, all in this folder or beside the test.

Changes README.md, START_HERE.md, CLAUDE.md, docs/README.md, docs/test-status.md, verify/README.md and
prime-loader/README.md.  Run from the repository's root, after the checks:   python3 verify/round31/make_docs_r31.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round31/'


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def edit(path, pairs):
    s = rd(path)
    for a, b, n in pairs:
        c = s.count(a)
        if c != n:
            sys.exit('STOPPED: %s: %d matches (wanted %d): %r' % (path, c, n, a[:90]))
        s = s.replace(a, b)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
    print('%s: %d replacements' % (path, len(pairs)))


# ---- the numbers, from the records ----
t = rd('prime-loader/tests/test_loader_v2x_output.txt')
m = re.search(r'(\d+) PASS, (\d+) FAIL', t)
PASS, FAIL = int(m.group(1)), int(m.group(2))
assert FAIL == 0, 'the Loader\'s test has failures'
b = rd(R + 'build_loader_v2x_output.txt')
S = re.findall(r'^Sample (\d), ([^:]+): (\d+) programs?, ([\d,]+) characters by cable: (.*)$', b, re.M)
assert len(S) == 8, len(S)
size = {int(x[0]): x[3] for x in S}
progs = {int(x[0]): x[4].strip() for x in S}
big = max(int(v.replace(',', '')) for v in size.values())
assert format(big, ',') == size[3] == '1,343,428', size
a11y = re.search(r'(\d+) PASS, (\d+) FAIL', rd(R + 'pages_a11y_r31_output.txt'))
dl = re.search(r'(\d+) PASS, (\d+) FAIL', rd(R + 'data_loader_page_check_v9_output.txt'))
cc = rd(R + 'current_check_output.txt')
CC = str(len(re.findall(r'^\w+ +OK ', cc, re.M)))                   # its lines are "C5  OK    ..." and its last line is "0 failed"
assert a11y and dl and a11y.group(2) == dl.group(2) == '0' and cc.rstrip().endswith('\n0 failed') and ' FAIL ' not in cc and int(CC) == 5, (a11y, dl, CC)
A11Y, DL = a11y.group(1), dl.group(1)
print('test %d PASS; a11y %s PASS; Data Loader page check %s PASS; current_check %s passed; the largest Sample %s' % (PASS, A11Y, DL, CC, size[3]))

LIST = ('**Sample 1 (Chapters 1–3)**: %s, %s characters by cable. **Sample 2 (Chapters 4–6)**: %s, %s. **Sample 3 (Chapters 7–9)**: %s, %s. '
        '**Sample 4 (Chapters 10–12)**: %s, %s. **Sample 5 (Chapters 13–15)**: %s, %s. **Sample 6 (Advanced 1)**: %s, %s. '
        '**Sample 7 (Advanced 2)**: %s, %s. **Sample 8 (Advanced 3)**: %s, %s.'
        % tuple(x for i in range(1, 9) for x in (progs[i], size[i])))

# ---- the Lessons Learned links ----
for p, n in (('README.md', 3), ('START_HERE.md', 2), ('docs/README.md', 1)):
    edit(p, [('lessons-learned_v7zzi.md', 'lessons-learned_v7zzj.md', n)])

# ---- the front README ----
edit('README.md', [
    ('v2w since 29 November, afternoon, with starter pack v32 and its five new advanced programs) it asks which calculator and has one button.',
     'v2w since 29 November, afternoon, with starter pack v32 and its five new advanced programs; v2x since 29 November, evening, whose groups of chapters '
     'hold the programs that the book\'s chapters name) it asks which calculator and has one button.', 1),
    ('joined the others; each was Checked and run on the Virtual Calculator, and none has been on a G1 or a G2 yet.) The full dated record is in '
     '[docs/test-status.md](docs/test-status.md).',
     'joined the others; each was Checked and run on the Virtual Calculator, and none has been on a G1 or a G2 yet. 29 November, evening: the Prime Loader\'s '
     'groups of chapters hold the programs that the book\'s chapters name (v2x), and none of the eight groups, as they now are, has been sent to a G1 or a G2 '
     'yet.) The full dated record is in [docs/test-status.md](docs/test-status.md).', 1),
])

# ---- the working notes ----
edit('CLAUDE.md', [
    ('Read `START_HERE.md`, then `docs/lessons-learned_v7zzi.md` (or the newest letter)', 'Read `START_HERE.md`, then `docs/lessons-learned_v7zzj.md` (or the newest letter)', 1),
    ("round 30's (29 Nov 2026, afternoon: the five candidates into `programs/`, starter pack v32, the Prime Loader v2w, the cable's test counting 36 programs, "
     "Lessons Learned v7zzi) is the newest of the fleet's, round 29's (29 Nov 2026, late morning: the message boxes of AgreeLab, BiNorm3D, DNAMixLR and PowerViz, "
     "now beta ver02) the one before it, round 23's (28 Nov 2026, evening) the one before that,",
     "round 31's (29 Nov 2026, evening: the Prime Loader v2x, whose chapter lists are read from the book's table, a Sample's hard limit of 1,500,000 characters, "
     "Lessons Learned v7zzj) is the newest of the fleet's, round 30's (29 Nov 2026, afternoon: the five candidates into `programs/`, starter pack v32, the Prime "
     "Loader v2w, the cable's test counting 36 programs, Lessons Learned v7zzi) the one before it, round 29's (29 Nov 2026, late morning: the message boxes of "
     "AgreeLab, BiNorm3D, DNAMixLR and PowerViz, now beta ver02) the one before round 30's, round 23's (28 Nov 2026, evening) the one before round 29's,", 1),
    ('(`BONUS` in `prime-loader/build_loader_v2w.py`)', '(`BONUS` in `prime-loader/build_loader_v2x.py`)', 1),
    ("- **The Prime Loader** (`prime-loader/`, v2w since 29 Nov 2026, afternoon, which is v2v's page built from starter pack v32, whose five new advanced programs, "
     "OCLab, BayesLab, RegressLab, SampleLab and DescribeLab, make the Population 36 and Advanced 2 and 3 seven and eight programs; v2v, of 29 Nov 2026,",
     "- **The Prime Loader** (`prime-loader/`, v2x since 29 Nov 2026, evening, which is v2w's page with the chapter lists of the book: each Sample for chapters "
     "holds the programs that the book's table names for its chapters, less the 14 advanced programs of the book's Appendix A, which are in Samples 6 to 8, six "
     "in Advanced 2 and seven in Advanced 3; v2w, of 29 Nov 2026, afternoon, was v2v's page built from starter pack v32, whose five new advanced programs, "
     "OCLab, BayesLab, RegressLab, SampleLab and DescribeLab, make the Population 36; v2v, of 29 Nov 2026,", 1),
    ("The build makes the groups (`build_loader_v2w.py`, `CHAPTER_GROUPS` and `ALONE`; no group over 1,300,000 characters, or the build stops), so a new program "
     "or a changed chapter plan changes them there and nowhere else.",
     "The build makes the groups (`build_loader_v2x.py`: `CHAPTERS`, `ADVANCED`, `CHAPTER_GROUPS`, `ALONE` and `LIMIT`), so a new program or a changed chapter "
     "changes them there and nowhere else. **The chapter lists are the book's** (round 31, 29 Nov 2026: the author asked for the Loader's chapter plan to be fixed): `CHAPTERS` is the column "
     "\"In this book\" of the book's table of the *Statisticles*, written by `verify/round31/make_v2x.py` from a record that `verify/round31/read_book_table.py` "
     "read from the book's manuscript (`book_table_draft142.json`), and `ADVANCED` is the 14 programs that the book's Appendix A describes one by one. A "
     "Sample for chapters holds what its chapters name, less the advanced programs, and TestChooser. The build stops at a program that is named neither by a "
     "chapter nor as advanced (until v2x a program that no chapter named was taken for an advanced one, and TTestLab and StudRange travelled in Advanced 3). "
     "When a chapter of the book gains or loses a program, read the table again, make the build again, and run the book's verification, whose check R10 "
     "compares the Loader's catalog with the table. **No Sample is over 1,500,000 characters, a hard limit** (Roger, 29 Nov 2026, 16:26: \"Then lets use a hard "
     "limit of 1.5 million for safety\"; 1,300,000 from v2g to v2w), or the build stops; it is a margin and not a measured limit of the calculator, and the "
     "largest Sample, Chapters 7–9, is 1,343,428 characters.", 1),
    ('Its test (`tests/test_loader_v2w.js`, about thirteen minutes)', 'Its test (`tests/test_loader_v2x.js`, about thirteen minutes)', 1),
])
edit('CLAUDE.md', [
    ("- Nothing is reported as device-tested unless it ran on the Virtual Calculator, a G1 or a G2; the harness is a PC model",
     "- **Say what a page shows only after a browser has shown it** (29 Nov 2026, round 31). A page's data and its code are not what a student sees: the "
     "Loader's catalog held \"Chapter 1 ... (no program yet)\", and that was reported to the author as something a student sees, though the menu that would "
     "show it has been hidden since v2g. Open the page in the state in question and read what is visible (`verify/round31/see_page.js`), then report.\n"
     "- Nothing is reported as device-tested unless it ran on the Virtual Calculator, a G1 or a G2; the harness is a PC model", 1),
])

# ---- the test status ----
edit('docs/test-status.md', [
    ('**Test status, 29 November 2026.**\n\n',
     '**Test status, 29 November 2026.**\n\n'
     '- **29 November 2026, evening: round 31. The Prime Loader v2x, whose chapter lists are the book\'s, and a hard limit of 1,500,000 characters for a Sample '
     '(`verify/round31/README.md`).** The Loader\'s build held the chapter plan of 31 October, and the book\'s chapters had changed since, so a real HP Prime\'s '
     'Sample for Chapters 1–3 had no FitCheck, which Chapter 3 describes; the Sample for Chapters 4–6 had neither FitCheck nor the app CentralLimit; TTestLab '
     'and StudRange, which Chapters 9, 11 and 14 name, were in Advanced 3; and the tag beside 11 programs in the list to tick named other chapters than the '
     'book\'s table does. v2x takes its chapter lists from the book\'s table (Draft 142) and its advanced programs from the book\'s Appendix A, and the limit '
     'for a Sample is 1,500,000 characters (Roger: "Then lets use a hard limit of 1.5 million for safety"). ' + LIST + ' The page\'s words, controls and code '
     'are v2w\'s; the pack is v32, and no program changed. `tests/test_loader_v2x.js`: **%d PASS, 0 FAIL**, with two new checks (each Sample against the '
     'catalog\'s chapters; the tags); the accessibility check of both pages %s PASS, 0 FAIL; the Data Loader\'s page check against this page %s PASS, 0 FAIL; '
     '`tools/current_check_v1.py` %s passed, 0 failed. **None of the eight Samples, as v2x makes them, has been sent to a G1 or a G2.** Lessons Learned '
     'v7zzj.\n' % (PASS, A11Y, DL, CC), 1),
])

# ---- verify/README ----
edit('verify/README.md', [
    ('**`round17/`** holds the build (`make_round17.py`)',
     '**Round 31, the Prime Loader\'s chapter lists from the book** (29 November 2026, evening; `verify/round31/`, whose README is the round\'s account): '
     '`round31/read_book_table.py` read the book\'s table of the *Statisticles* and its chapters\' sections from the manuscript of Draft 142 into '
     '`round31/book_table_draft142.json`; `round31/make_v2x.py` made the Prime Loader v2x from v2w by exact replacements, with the chapter lists written '
     'from that record, the 14 advanced programs named, and the limit for a Sample at 1,500,000 characters; `round31/check_plan_v2x.py` compares the built '
     'page\'s catalog with the record (%s checks, 0 failed); `round31/see_page.js` reads what a student can see of the Samples and the tags; and '
     '`round31/make_ll_v7zzj.py` and `round31/make_docs_r31.py` wrote Lessons Learned v7zzj and the documents. The Loader\'s test: %d PASS, 0 FAIL. '
     '**None of the eight Samples, as v2x makes them, has been sent to a G1 or a G2.**\n\n'
     '**`round17/`** holds the build (`make_round17.py`)' % ('@@PLAN@@', PASS), 1),
])
plan = re.search(r'(\d+) checks, (\d+) failed', rd(R + 'check_plan_v2x_output.txt'))
assert plan and plan.group(2) == '0', plan
edit('verify/README.md', [('@@PLAN@@', plan.group(1), 1)])

# ---- the Loader's README ----
edit('prime-loader/README.md', [
    ('The page is one file, `PrimeLoader_v2w.html`, and also works offline', 'The page is one file, `PrimeLoader_v2x.html`, and also works offline', 1),
    ('A chapter group is the programs of its chapters and TestChooser, the which-test flowchart. Of the 16 programs no chapter uses, Advanced 1 is EpiStats by '
     'itself, the longest program of all (Roger: "I wounder if we maybe should handle EpiStats separately from the others?"), and Advanced 2 and 3 hold seven and '
     'eight (five each until v2w). The largest, Chapters 7–9, is 10 programs and the app: 1,230,764 characters by cable.',
     'A chapter group is the programs that the book\'s table names for its chapters, less the advanced ones, and TestChooser, the which-test flowchart (since '
     'v2x; until then the list was the chapter plan of 31 October). Of the 14 advanced programs, which are the ones that the book\'s Appendix A describes one '
     'by one, Advanced 1 is EpiStats by itself, the longest program of all (Roger: "I wounder if we maybe should handle EpiStats separately from the others?"), '
     'and Advanced 2 and 3 hold six and seven. The largest, Chapters 7–9, is 11 programs and the app: 1,343,428 characters by cable, under the hard limit of '
     '1,500,000.', 1),
    ('So no group is over about 1.2 million characters. The build makes the groups (`build_loader_v2k.py`, `CHAPTER_GROUPS` and `ALONE`): the five chapter groups '
     'from the chapter plan, EpiStats alone, and the other ten programs of no chapter dealt into two groups of about equal size.',
     'So no group was over about 1.2 million characters, and from v2g to v2w the build stopped at 1,300,000. Since v2x it stops at 1,500,000, a hard limit that '
     'the author set on 29 November ("Then lets use a hard limit of 1.5 million for safety"). Neither number was measured: nobody has yet found where between '
     '1.3 and 1.9 million characters a calculator begins to have trouble. The build makes the groups (`build_loader_v2x.py`: `CHAPTERS`, `ADVANCED`, '
     '`CHAPTER_GROUPS`, `ALONE` and `LIMIT`): the five chapter groups from the book\'s chapters, EpiStats alone, and the other 13 advanced programs dealt into '
     'two groups of about equal size.', 1),
    ('### What v2w changes (29 November 2026, afternoon): starter pack v32, and five more *Statisticles*\n',
     '### What v2x changes (29 November 2026, evening): the book\'s chapters, and a hard limit of 1,500,000 characters\n\n'
     'v2w\'s page, word for word: its words, its controls and its code did not change, and the pack is still v32. What changed is the catalog that the build '
     'writes into the page ([round 31](../verify/round31/README.md)).\n\n'
     '**What was wrong.** The build held the chapter plan of the Companion Guide of 31 October, typed by hand, and the book\'s chapters have changed since. A '
     'real HP Prime takes one Sample at a time, and a Sample for chapters was made from that old list. So Sample 1 (Chapters 1–3) had no FitCheck, which '
     'Chapter 3 describes; Sample 2 (Chapters 4–6) had neither FitCheck, which Chapters 5 and 6 describe, nor the app CentralLimit, which Chapter 4 describes; '
     'TTestLab (Chapters 9 and 11) and StudRange (Chapter 14) were named by no chapter, and the build\'s rule "a program of no chapter is advanced" put them '
     'into Advanced 3; Samples 4 and 5 held DataLoad, and Sample 4 held TDist3D, for chapters that do not name them; and the tag beside a program in the list '
     'to tick ("Ch. 9, 12") differed from the book\'s table for 11 programs. (The hidden menu "One chapter" also read the list, and held "Chapter 1 ... (no '
     'program yet)"; no student saw it, because the page has not shown that menu since v2g.)\n\n'
     '**What v2x does.** `CHAPTERS` is the column "In this book" of the book\'s table of the *Statisticles* (Draft 142), written by '
     '`verify/round31/make_v2x.py` from the record `verify/round31/book_table_draft142.json`; `ADVANCED` is the 14 programs that the book\'s Appendix A '
     'describes one by one. A Sample for chapters holds every program that the table names for one of its chapters, less the advanced ones, and TestChooser; '
     'the advanced programs stay in Samples 6 to 8, whatever chapter points to them. The build stops at a program that is named neither by a chapter nor as '
     'advanced. ' + LIST + '\n\n'
     '**The limit is 1,500,000 characters, a hard limit** (Roger, 29 November, 16:26: "Then lets use a hard limit of 1.5 million for safety"); it was '
     '1,300,000. With it Sample 3 can hold TTestLab, which the book\'s table names for Chapter 9, and is 1,343,428 characters. The build stops at a Sample '
     'that is over the limit.\n\n'
     '**What a student sees.** On a real HP Prime, the menu of Samples lists the new contents. Under "More choices", the tag beside each program in the list '
     'to tick names the book\'s chapters for that program (FitCheck: Ch. 3, 5, 6, 9, 12; TTestLab: Ch. 9, 11), and the nine advanced programs that chapters '
     'point to have a tag now (SampleLab: Ch. 1, 7). When DataLoad is not in the Sample, the page still adds DataLoad whenever a data file is chosen, as '
     'before.\n\n'
     '`tests/test_loader_v2x.js`: **%d PASS, 0 FAIL** (`tests/test_loader_v2x_output.txt`): v2w\'s checks with the Samples as they now are, and two new '
     'checks (each Sample for chapters against the catalog\'s chapters; the tags). The accessibility check of both pages (`tools/pages_a11y_v1.js`): %s PASS, '
     '0 FAIL; the Data Loader\'s page check against this page: %s PASS, 0 FAIL; `tools/current_check_v1.py`: %s passed, 0 failed.\n\n'
     '**Not yet seen on a calculator:** any of the eight Samples as v2x makes them, by the cable or by the Kit.\n\n'
     '### What v2w changes (29 November 2026, afternoon): starter pack v32, and five more *Statisticles*\n' % (PASS, A11Y, DL, CC), 1),
    ('| `PrimeLoader_v2w.html` | The page, built: open this one.', '| `PrimeLoader_v2x.html` | The page, built: open this one.', 1),
    ('| `loader_template_v2w.html` | The page\'s source,', '| `loader_template_v2x.html` | The page\'s source,', 1),
    ('| `build_loader_v2w.py` | `python3 build_loader_v2w.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip --kit PATH_TO_hp-prime-kit`. Holds the '
     'chapter list (from the companion guide\'s Chapter Plan), the groups for a real HP Prime (`CHAPTER_GROUPS`; the advanced programs are dealt into three by '
     'size), each program\'s one line, and the name to type in Home.',
     '| `build_loader_v2x.py` | `python3 build_loader_v2x.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip --kit PATH_TO_hp-prime-kit`. Holds the '
     'chapter list (`CHAPTERS`: the column "In this book" of the book\'s table, written by `verify/round31/make_v2x.py`), the 14 advanced programs '
     '(`ADVANCED`), the groups for a real HP Prime (`CHAPTER_GROUPS`; the advanced programs are dealt into three by size), the limit for a group (`LIMIT`, '
     '1,500,000 characters), each program\'s one line, and the name to type in Home.', 1),
    ('| `tests/test_loader_v2w.js` | The Chromium test: `node tests/test_loader_v2w.js PrimeLoader_v2w.html ../starter-pack/',
     '| `tests/test_loader_v2x.js` | The Chromium test: `node tests/test_loader_v2x.js PrimeLoader_v2x.html ../starter-pack/', 1),
])

# ---- the round's README ----
OLDS = [
    ('1 (Chapters 1–3)', 'DataLoad, NormExplorer, ScatterLab, TestChooser', '435,649', 'FitCheck comes in (Chapters 3, 5, 6, 9 and 12 describe it).'),
    ('2 (Chapters 4–6)', 'BayesTree, GaltonBoard, Norm3, NormExplorer, StatDist, TestChooser', '828,078', 'FitCheck and the app CentralLimit come in (Chapter 4 describes CentralLimit). The app does not travel by the cable, so the page names it and points to the Connectivity Kit\'s steps, as it does for Sample 3.'),
    ('3 (Chapters 7–9)', 'AnovaLab, CentralLimit, CICatcher, FitCheck, GaltonBoard, PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLabG', '1,230,764', 'TTestLab comes in (the book\'s table names it for Chapter 9, whose Figure 9.2 shows its screens). This is the largest Sample, and it is over the old limit of 1,300,000 and under the new one.'),
    ('4 (Chapters 10–12)', 'ChiTable, DataLoad, FitCheck, PowerViz, ResampLab, TDist3D, TestChooser, TTestLabG', '968,261', 'TTestLab and RankLab come in (Chapter 11 describes TTestLab and names RankLab). DataLoad and TDist3D go out: Chapters 10 to 12 do not name them. The page still adds DataLoad whenever a data file is chosen.'),
    ('5 (Chapters 13–15)', 'AnovaLab, BiNorm3D, DataLoad, RankLab, ResampLab, ScatterLab, TestChooser', '867,595', 'StudRange comes in (Chapter 14 describes it). DataLoad goes out: Chapters 13 to 15 do not name it.'),
    ('6 (Advanced 1)', 'EpiStats', '293,172', 'No change.'),
    ('7 (Advanced 2)', 'BurrLab, DescribeLab, ErrorRate, OCLab, RiskLab, SurvLab, TrendTest', '850,583', 'SurvLab goes to Advanced 3. The build deals the advanced programs other than EpiStats into two Samples of about the same size, largest first, and with 13 programs to deal where there were 15, SurvLab falls on the other side.'),
    ('8 (Advanced 3)', 'AgreeLab, BayesLab, DNAMixLR, ExhibitLab, RegressLab, SampleLab, StudRange, TTestLab', '897,755', 'StudRange and TTestLab go to the Samples of their chapters, and SurvLab comes in from Advanced 2.'),
]
rows = ''.join('| %s | %s | %s | %s | %s | %s |\n' % (o[0], o[1], o[2], progs[i + 1], size[i + 1], o[3]) for i, o in enumerate(OLDS))
README = """# Round 31: the Prime Loader's chapter lists from the book, and a hard limit of 1,500,000 characters (29 November 2026, evening)

Roger, 29 November 2026, 16:24: "And why is ther a 1.3 million character limit for Samples?", and in the same message he asked for the Loader's chapter plan to be fixed without waiting. 16:26: "Then lets use a hard limit of 1.5 million for safety".

"The plan" is the Prime Loader's chapter plan. The Loader's build held the chapter plan of the Companion Guide of 31 October 2026, typed by hand (`CHAPTERS` in `prime-loader/build_loader_v2w.py`), and the book's chapters have changed many times since. The check of the book's Draft 141 (every count of the *Statisticles*, and every reference from one part of the book to another) found that the two no longer agreed.

**What a student saw of the old plan.** A real HP Prime takes one Sample of programs at a time, and a Sample for chapters was made from the old list. So a student on Chapter 3, with Sample 1 on the calculator, had no FitCheck, which Chapter 3 describes; a student on Chapters 4 to 6 had neither FitCheck nor the app CentralLimit; and TTestLab and StudRange, which Chapters 9, 11 and 14 name, were in Advanced 3, because the build took every program that no chapter named for an advanced program. Under "More choices", the tag beside a program in the list to tick ("Ch. 9, 12") named other chapters than the book's table does for 11 programs.

**What a student did not see.** The Draft 141 notes said that the page's menu "One chapter" shows "Chapter 1 ... (no program yet)". The page's catalog held those words, and the page has kept that menu hidden for both calculators since v2g (18 November). `see_page.js` opens a page in Chromium and prints what is visible; its output for v2w is `see_page_v2w_output.txt`, and for v2x `see_page_v2x_output.txt`.

## What v2x does

1. **The chapter lists are the book's.** `read_book_table.py` read the book's table of the *Statisticles* (its column "In this book") and the sections of each chapter from the manuscript of Draft 142, the text that the book's Word file is made of, and wrote `book_table_draft142.json`. `make_v2x.py` writes the build's `CHAPTERS` from that record: for each chapter, every program that the table names for the chapter, the ones with a section of their own in the chapter first.
2. **The advanced programs are named.** `ADVANCED` is the 14 programs that the book's Appendix A describes one by one. A Sample for chapters holds what its chapters name, less the advanced programs, and TestChooser. The advanced programs are in Samples 6 to 8 and in no other, whatever chapter points to them. The build stops at a program that is named neither by a chapter nor as advanced.
3. **The limit is 1,500,000 characters, a hard limit.** It was 1,300,000 from v2g to v2w. It is not a limit of the calculator: on 18 November the author's G1 held 15 programs (2,104,376 characters) and kept only the name of the 16th, and his G2 stopped at the 14th, at about 1.9 million characters, after its answers had slowed from 0.4 s to 22 s. The build stops at a Sample that is over the limit.
4. **The page is v2w's, word for word.** Its words, its controls and its code did not change; it reads the lists from its catalog. The pack is starter pack v32, and no program changed.

## The eight Samples, before and after

| Sample | In v2w | Characters | In v2x | Characters | What changed, and why |
|---|---|---|---|---|---|
""" + rows + """
The book's table names a chapter for a program in three places where the chapter gives the program no section of its own: TTestLab in Chapter 9 (a figure), RankLab in Chapter 11 (a preset that RankLab shares with ResampLab), and EpiStats in Chapter 8 (one sentence). The lists follow the table in all three, so the tags are the table's.

## What the round made

| File | What it is |
|---|---|
| `read_book_table.py`, `book_table_draft142.json`, `read_book_table_output.txt` | The reader of the book's manuscript, the record that it wrote, and what it printed: the table's 36 rows, Appendix A's 14 advanced programs, and each chapter's programs. The book's source is not in this repository, so the record is what the build is made from. |
| `make_v2x.py` | Makes `prime-loader/build_loader_v2x.py`, `loader_template_v2x.html` and `tests/test_loader_v2x.js` from v2w's by exact replacements, each one counted, and removes the v2w files (git keeps them). |
| `build_loader_v2x_output.txt` | What the build printed: the eight Samples with their sizes, the limit, and 36 of 36 files checked. |
| `check_plan_v2x.py`, `check_plan_v2x_output.txt` | The built page's catalog against the record: the 36 programs and their labels, each chapter's list, the 14 advanced programs, each Sample, the limit, and each Sample's size counted again from `programs/`. %s checks, 0 failed. |
| `see_page.js`, `see_page_v2w_output.txt`, `see_page_v2x_output.txt` | What a student can see of the chapters and the Samples: which choices are visible for each calculator, the menu of Samples, and the tag beside each program in the list to tick, read in Chromium before and after. |
| `pages_a11y_r31_output.txt`, `data_loader_page_check_v9_output.txt`, `current_check_output.txt` | The other three checks of a change to the page, run against v2x. |
| `make_ll_v7zzj.py` | Lessons Learned v7zzj from v7zzi. |
| `make_docs_r31.py` | Wrote this README's table and numbers, and brought the READMEs, the working notes and the test status to v2x, from the round's records. |

## The checks

- `prime-loader/tests/test_loader_v2x.js`: **%d PASS, 0 FAIL** (`prime-loader/tests/test_loader_v2x_output.txt`). v2w's checks with the Samples as they now are, and two new checks: each Sample for chapters against the catalog's chapters and the advanced programs, and the tags of the list to tick. The whole Population still goes onto the Virtual Calculator file for file, and each of the eight Samples goes down the cable to the pretend calculator character for character; the largest, Chapters 7–9, is 11 programs by cable.
- `check_plan_v2x.py`: %s checks, 0 failed.
- `tools/pages_a11y_v1.js` (both pages, WCAG 2.1 A and AA): %s PASS, 0 FAIL.
- `data-loader/tests/page_check_v9.js` against this Prime Loader: %s PASS, 0 FAIL.
- `tools/current_check_v1.py`: %s passed, 0 failed (one labeled file for each program, one pack, the page carrying that pack file for file).
- The book's own verification of Draft 142 has a new check, R10, which compares this page's catalog with the book's table and Appendix A at every draft.

## What the round taught (Lessons Learned v7zzj)

- A list that says what the book says is read from the book by a script, and checked against the book at every draft (rule 52).
- Every member of a class is named; "whatever no list names" is not a class (rule 52).
- Say what a page shows only after a browser has shown it (rule 53).

## Not yet seen on a calculator

None of the eight Samples, as v2x makes them, has been sent to a G1 or a G2, by the cable or by the Connectivity Kit. Sample 3 is 1,343,428 characters, 112,664 more than the largest Sample of v2w. The limit of 1,500,000 is the author's choice of a margin; where a calculator begins to have trouble between 1.3 and 1.9 million characters has not been measured.

## To do it again

```
python3 verify/round31/read_book_table.py PATH_TO_THE_BOOK/manuscript.md verify/round31/book_table_draft142.json
python3 verify/round31/make_v2x.py          # from the v2w files; git has them
python3 prime-loader/build_loader_v2x.py starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip --kit $HPKIT
python3 verify/round31/check_plan_v2x.py
node prime-loader/tests/test_loader_v2x.js prime-loader/PrimeLoader_v2x.html starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip
node tools/pages_a11y_v1.js && node data-loader/tests/page_check_v9.js && python3 tools/current_check_v1.py
```
""" % (plan.group(1), PASS, plan.group(1), A11Y, DL, CC)
assert int(size[3].replace(',', '')) - 1230764 == 112664
io.open(R + 'README.md', 'w', encoding='utf-8', newline='').write(README)
print('%sREADME.md written' % R)
print('done')
