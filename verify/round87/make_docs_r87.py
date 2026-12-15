#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r87.py : the documents of round 87 (14 December 2026, night): TestChooser beta ver02, starter pack v41,
the Prime Loader v3h, whose Samples follow the book's four volumes, the cable's own test counted again, and Lessons
Learned v7zzzu.  Every replacement is exact and counted.  Run once, from the repository's root, after
make_testchooser_ver02.py, the pack's two passes, make_v3h.py, the Loader's test, make_usbtest_r87.py, the cable's test
and the pages' accessibility check.  It reads the three totals from their saved outputs and stops unless each has 0 FAIL.
Then run tools/current_check_v1.py, which reads the front README's link to the pack that this script sets.
"""
import os
import re
import subprocess

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def sub(path, a, b, n=1):
    s = open(path, encoding='utf-8').read()
    assert s.count(a) == n, (path, a[:70], s.count(a))
    open(path, 'w', encoding='utf-8').write(s.replace(a, b))


def total(path):
    last = [l for l in open(path, encoding='utf-8').read().splitlines() if l.strip()][-1]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last.strip())
    assert m and m.group(2) == '0', (path, last)
    return int(m.group(1))


LT = total('prime-loader/tests/test_loader_v3h_output.txt')          # the Loader's test
UT = total('prime-loader/usb/tests/test_usb_core_v3d_output.txt')    # the cable's own test
A11 = open('verify/round87/pages_a11y_output.txt', encoding='utf-8').read()
m = re.search(r'(\d+) PASS, (\d+) FAIL', A11)
assert m and m.group(2) == '0', 'the pages\' accessibility check'
AT = int(m.group(1))

OLD, NEW = 'v7zzzt', 'v7zzzu'
src, dst = 'docs/lessons-learned_%s.md' % OLD, 'docs/lessons-learned_%s.md' % NEW
assert os.path.exists(src) and not os.path.exists(dst)
subprocess.run(['git', 'mv', src, dst], check=True)

# ---------------------------------------------------------------- Lessons Learned v7zzzu
sub(dst, "*Roger Metcalf & Claude · v7zzzt · 14 December 2026, evening, round 86: an app that the harness could not run, "
    "brought up to the fleet's rules (",
    "*Roger Metcalf & Claude · v7zzzu · 14 December 2026, night, round 87: the book's volumes, a program that names "
    "another, and a test that two rounds did not run (v7zzzt · 14 December 2026, evening, round 86: an app that the "
    "harness could not run, brought up to the fleet's rules (")
BLOCK = '''**What changed in v7zzzu** (14 Dec 2026, night; round 87, `verify/round87/README.md`). TestChooser beta ver02, starter pack v41, and the Prime Loader v3h, whose Samples follow the book's four volumes.

- **When the book moves a program to another volume, read every program for the names it puts on the screen** (§14 rule 165). The book's Volume I became the A-to-Z edition (Draft 201) on 14 Dec 2026, and TTestLab went to Volume III (Roger, 20:00: "2) to volume 3"). TestChooser, in Volume I, sent the student to TTestLab on two pages, and the Prime Loader v3h puts Volume I on a G1 or a G2 in three Samples that do not carry TTestLab. TTestLabG, in Volume I, does what those two pages ask (the pooled and the separate-variances *t*, and pairs in D1 and D2), so TestChooser beta ver02 names it there. `verify/round87/xvol_scan.py` reads every quoted text of the code of the 27 programs of Volume I for the names of the 37 programs of the later volumes: it found 15 texts in four programs (TestChooser's EpiStats and TrendTest, AnovaLab's credit to StudRange's engine, BayesTree's EpiStats, and DataLoad's help, which serves every volume). One more page of TestChooser had a program of Volume I to name: test 10 (the relative risk, the odds ratio and chi-square) named only EpiStats and the Prime's Inference app, and ChiTable, in Volume I, gives the relative risk and the odds ratio with their 95% intervals, so beta ver02 names ChiTable there first. The rest are the author's to decide.
- **The cable's own test counts every file of `programs/`, the app's program too, so every round that changes `programs/` runs it** (§14 rule 166). Rounds 85 and 86 made CentralLimit beta ver03 and ver04 and did not run `prime-loader/usb/tests/test_usb_core_v3d.js`, because CentralLimit, the app, does not travel by the cable. The test reads the program all the same: run in round 87 with the counts of round 81, it failed four checks, A14 (CentralLimit beta ver04, 262 reports of a G2, is the sixteenth program that does not fit 255 without compression), A18, F1 and F2 (`verify/round87/usbtest_before_output.txt`). `verify/round87/make_usbtest_r87.py` set the counts, each printed first by the test from the sources.
- **A page that names the programs of a short choice gives only their number for a long one, and its test must ask for the sentence that the page writes for that size.** The Prime Loader names the programs in its next steps for a choice of 8 or fewer and in its account of what happened for 12 or fewer (since v2u). Sample 1 of v3h is 13 programs, where Chapters 1–3 were fewer than 9, so the check that read the names failed on a page that was right; the check now reads the sentence for the Sample's size, and the two programs ticked further on keep the named forms tested.

'''
sub(dst, "**What changed in v7zzzt** (14 Dec 2026, evening; round 86,", BLOCK + "**What changed in v7zzzt** (14 Dec 2026, evening; round 86,")
s = open(dst, encoding='utf-8').read()
i = s.index('\n164. **Test "all the same" with the smallest and the largest number, not with the SD**')
j = s.index('\n', i + 1)
R = ('\n165. **When a program moves to another volume of the book, a program of the reader\'s volume that names it names one '
     'of its own volume where one does the job** (v7zzzu; TestChooser beta ver02): read every quoted text of the code '
     'for the names of the other volumes\' programs (`verify/round87/xvol_scan.py`), because a student with one '
     'volume\'s Samples on a calculator does not have the others\'.'
     '\n166. **Every round that changes `programs/` runs the cable\'s own test** (v7zzzu; rounds 85 to 87): it counts '
     'every file there, the app\'s program too, so a change to a program that does not travel by the cable still '
     'changes its numbers.')
s = s[:j] + R + s[j:]
open(dst, 'w', encoding='utf-8').write(s)
sub(dst, "**Round 86, 14 December 2026, evening (v7zzzt): CentralLimit beta ver04**",
    "**Round 87, 14 December 2026, night (v7zzzu): TestChooser beta ver02, and the Samples of the book's four volumes** "
    "(`verify/round87/README.md`; starter pack v41, the Prime Loader v3h): TestChooser's two *t*-test pages name "
    "TTestLabG, the *t*-test program of Volume I, where they named TTestLab, which went to Volume III, and its page of "
    "test 10 names ChiTable before EpiStats; a real HP Prime "
    "takes Volume I in three Samples in the order of a typical course, each with TestChooser, and each later volume in "
    "one, with FDAES, FinanceLab and EpiStats each by itself.\n\n"
    "**Round 86, 14 December 2026, evening (v7zzzt): CentralLimit beta ver04**")

# ---------------------------------------------------------------- the links to it
sub('README.md', 'docs/lessons-learned_v7zzzt.md', 'docs/lessons-learned_v7zzzu.md', 3)
sub('docs/README.md', '`lessons-learned_v7zzzt.md`', '`lessons-learned_v7zzzu.md`')
sub('START_HERE.md', 'docs/lessons-learned_v7zzzt.md', 'docs/lessons-learned_v7zzzu.md', 2)
sub('CLAUDE.md', 'then `docs/lessons-learned_v7zzzt.md` (or the newest letter)', 'then `docs/lessons-learned_v7zzzu.md` (or the newest letter)')

# ---------------------------------------------------------------- CLAUDE.md
C = 'CLAUDE.md'
sub(C, 'with starter pack v38 and the Prime Loader v3e. Say "the main set"',
    'with starter pack v38 and the Prime Loader v3e. Round 87 (14 Dec 2026, night) made TestChooser beta ver02, whose two '
    '*t*-test pages name TTestLabG, because the book\'s Volume I, now the A-to-Z edition (Draft 201), has TTestLabG and not '
    'TTestLab, and whose page of test 10 names ChiTable before EpiStats, and the Prime Loader v3h, whose Samples follow the book\'s four volumes, with starter pack v41. Say "the main set"')
sub(C, "README; round 86's (14 Dec 2026, evening: CentralLimit beta ver04",
    "README; round 87's (14 Dec 2026, night: TestChooser beta ver02, built from beta ver01 by "
    "`verify/round87/make_testchooser_ver02.py`: its two *t*-test pages name TTestLabG, the *t*-test program of the book's "
    "Volume I, where they named TTestLab, which went to Volume III, and its page of test 10 names ChiTable, of Volume I, "
    "before EpiStats; its verify script, "
    "`verify/verify_TestChooser_beta_ver02.py`, a Check and a tour on the Virtual Calculator, starter pack v41, the Prime "
    "Loader v3h by `verify/round87/make_v3h.py`, whose nine Samples follow the book's four volumes, the cable's own test "
    "counted again by `verify/round87/make_usbtest_r87.py` after rounds 85 and 86 had not run it, "
    "`verify/round87/xvol_scan.py`, which lists the programs of the later volumes that a program of Volume I names, and "
    "Lessons Learned v7zzzu with rules 165 and 166) is the newest, round 86's (14 Dec 2026, evening: CentralLimit beta ver04")
sub(C, "Lessons Learned v7zzzt with rules 162 to 164) is the newest, round 85's",
    "Lessons Learned v7zzzt with rules 162 to 164) the one before it, round 85's")
sub(C, "(`python3 tools/make_starter_pack_v9.py v41 --kit $HPKIT`)", "(`python3 tools/make_starter_pack_v9.py v42 --kit $HPKIT`)")
sub(C, "(`BONUS` in `prime-loader/build_loader_v3g.py`)", "(`BONUS` in `prime-loader/build_loader_v3h.py`)")
sub(C, "**The Prime Loader** (`prime-loader/`, v3g since 14 Dec 2026, evening, which is v3f's page built from starter pack "
    "v40, whose CentralLimit is beta ver04 (round 86); v3f, of 14 Dec 2026,",
    "**The Prime Loader** (`prime-loader/`, v3h since 14 Dec 2026, night, which is v3g's page built from starter pack v41, "
    "whose TestChooser is beta ver02, with the Samples of the book's four volumes in the place of the old draft's chapters "
    "(round 87); v3g, of 14 Dec 2026, evening, was v3f's page built from starter pack v40, whose CentralLimit is beta ver04 "
    "(round 86); v3f, of 14 Dec 2026,")
sub(C, "a real HP Prime takes one group of chapters at a time** (Roger, 18 Nov 2026:",
    "a real HP Prime takes one Sample at a time** (Roger, 18 Nov 2026, when the Samples were groups of chapters:")
sub(C, "The build makes the groups (`build_loader_v3g.py`: `CHAPTERS`, `ADVANCED`, `SECTIONS`, `CHAPTER_GROUPS`, `ALONE`, "
    "`ALONE_AT` and `LIMIT`), so a new program or a changed chapter changes them there and nowhere else. "
    "**The chapter lists are the book's** (round 31, 29 Nov 2026: the author asked for the Loader's chapter plan to be fixed): ",
    "The build makes the Samples (`build_loader_v3h.py`: `VOLUMES`, `VOLUME_I_SAMPLES`, `ALWAYS_OFFERED`, `ALONE_AT` and "
    "`LIMIT`), so a new program or a program that moves to another volume changes them there and nowhere else. "
    "**The Samples follow the book's volumes** (round 87, 14 Dec 2026; Roger, 19:34: \"Ok I want to only use the "
    "Statisticles that work for the undergraduate statistics class.  We can put the more advanced ones and the forensics "
    "and business in later volumes\"): `VOLUMES` lists the programs of the book's four volumes (Volume I, the A-to-Z "
    "edition's 26 *Statisticles* and DataLoad; Volume II, research methods; Volume III, applied statistics, with the "
    "forensic and business programs; Volume IV, advanced statistics), and a real HP Prime takes Volume I in the three "
    "Samples of `VOLUME_I_SAMPLES`, in the order of a typical course, each with TestChooser (`ALWAYS_OFFERED`), and each "
    "later volume in one (Roger, about 22:00, chose \"By topic, course order\" and \"By volume\"): Sample 1, data, "
    "probability, and distributions; Sample 2, sampling, estimates, and tests for means; Sample 3, counts, relationships, "
    "and groups; Sample 4, Volume II; Sample 5, Volume III; Sample 6, FDAES by itself; Sample 7, FinanceLab by itself; "
    "Sample 8, Volume IV; Sample 9, EpiStats by itself. The build stops unless every program is in exactly one volume and "
    "Volume I's Samples hold Volume I, each program once. When a program moves to another volume, change `VOLUMES`, make "
    "the build again, and run `verify/round87/xvol_scan.py` (Lessons Learned v7zzzu rule 165). From round 31 to round 86 "
    "(v2x to v3g) the Samples were the old draft's chapters (round 31, 29 Nov 2026: the author asked for the Loader's "
    "chapter plan to be fixed): ")
sub(C, "`CHAPTERS` is the column \"In this book\" of the book's table of the *Statisticles*, written by "
    "`verify/round31/make_v2x.py` from a record that `verify/round31/read_book_table.py` read from the book's manuscript "
    "(`book_table_draft142.json`), and `ADVANCED` is the 14 programs that the book's Appendix A describes one by one. A "
    "Sample for chapters holds what its chapters name, less the advanced programs, and TestChooser. The build stops at a "
    "program that is named neither by a chapter nor as advanced (until v2x",
    "`CHAPTERS` was the column \"In this book\" of the old draft's table of the *Statisticles*, written by "
    "`verify/round31/make_v2x.py` from a record that `verify/round31/read_book_table.py` read from the book's manuscript "
    "(`book_table_draft142.json`), and `ADVANCED` was the 14 programs that that draft's Appendix A described one by one. A "
    "Sample for chapters held what its chapters named, less the advanced programs, and TestChooser. The build stopped at a "
    "program that was named neither by a chapter nor as advanced (until v2x")
sub(C, "When a chapter of the book gains or loses a program, read the table again, make the build again, and run the book's "
    "verification, whose check R10 compares the Loader's catalog with the table. ",
    "The book's check R10 compared the Loader's catalog with that table, and it is to be written again for the volumes. ")
sub(C, "it is a margin and not a measured limit of the calculator, and the largest Sample, Chapters 7–9, is 1,374,622 characters.",
    "it is a margin and not a measured limit of the calculator, and the largest Sample, Sample 5 (Volume III), is 1,457,021 "
    "characters.")
sub(C, "**Advanced 1 is EpiStats alone** (Roger, 18 Nov 2026:",
    "**EpiStats goes alone** (Sample 9 since v3h, Advanced 1 until then; Roger, 18 Nov 2026:")
sub(C, "EpiStats, FDAES and FinanceLab; **and the programs of the book's Sections II, III and IV are Samples 9 to 12** "
    "(`SECTIONS`), after Advanced 3, so that Samples 1 to 8 keep their numbers, while the six games go into the Samples for "
    "the chapters that use them.",
    "EpiStats, FDAES and FinanceLab, each in a Sample after its volume's (from v3a to v3g the programs of the book's "
    "Sections II, III and IV were Samples 9 to 12, after the eight Samples of chapters).")
sub(C, "(206 less the programs sent since v3e, when 47 programs",
    "(207 less the programs sent since v3h, when TestChooser gained an older name, 206 less them since v3e, when 47 programs")
sub(C, "Its test (`tests/test_loader_v3g.js`, about twenty-five minutes)", "Its test (`tests/test_loader_v3h.js`, about twenty-five minutes)")
sub(C, "**One file, one name**: `PrimeLoader_v3g.html`,", "**One file, one name**: `PrimeLoader_v3h.html`,")
sub(C, "Sample 1 to Sample 12 (8 until round 72).", "Sample 1 to Sample 9 (12 from round 72 to round 86, 8 until round 72).")

# ---------------------------------------------------------------- README.md
RD = 'README.md'
sub(RD, 'starter-pack/HP_Prime_Statistics_Starter_Pack_v40.zip', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v41.zip')
sub(RD, "instead of running the program) it asks which calculator and has one button",
    "instead of running the program; v3d to v3g with the newer starter packs; v3h since 14 December, night, with starter "
    "pack v41, whose Samples follow the book's four volumes: Volume I in three Samples in the order of a typical course, "
    "each with TestChooser, and each later volume in one, with FDAES, FinanceLab and EpiStats each by itself) it asks which "
    "calculator and has one button")
sub(RD, "takes one group of chapters at a time, because neither of the author's calculators held all 30 programs at once: in "
    "Chrome or Edge the page sends the group **straight down the USB cable",
    "takes one Sample (a group of programs) at a time, because neither of the author's calculators held all 30 programs at "
    "once: in Chrome or Edge the page sends the Sample **straight down the USB cable")
sub(RD, "each new version was Checked on the Virtual Calculator, and none of them has been on a G1 or a G2 yet.) The full "
    "dated record is in [docs/test-status.md](docs/test-status.md).",
    "each new version was Checked on the Virtual Calculator, and none of them has been on a G1 or a G2 yet. 14 December "
    "2026, night: TestChooser beta ver02 was Checked and run on the Virtual Calculator, and it has not been on a G1 or a "
    "G2 yet; the Prime Loader's Samples now follow the book's four volumes (v3h), and none of the nine Samples, as they "
    "now are, has been sent to a G1 or a G2 yet.) The full dated record is in [docs/test-status.md](docs/test-status.md).")
sub(RD, "**TestChooser** (beta ver01, which was beta 2i until every program took the fleet's label on 28 November; ",
    "**TestChooser** (beta ver02, 14 December 2026, night: its two t-test pages name TTestLabG, the t-test program of the "
    "book's Volume I, where they named TTestLab, which goes to Volume III, and its page of test 10 (relative risk, odds "
    "ratio, chi-square) names ChiTable, of Volume I, before EpiStats ([round 87](verify/round87/README.md); "
    "[notes](docs/changes/TestChooser_beta_ver02_CHANGES.md)); beta ver01, which was beta 2i until every program took the "
    "fleet's label on 28 November; ")
sub(RD, "After Glantz's *Primer of Biostatistics*. Its t-test pages point to TTestLab.",
    "After Glantz's *Primer of Biostatistics*. Its t-test pages point to TTestLabG.")

# ---------------------------------------------------------------- prime-loader/README.md
PL = 'prime-loader/README.md'
sub(PL, "The page is one file, `PrimeLoader_v2z.html`, and also works offline",
    "The page is one file, `PrimeLoader_v3h.html`, and also works offline")
t = open(PL, encoding='utf-8').read()
a = t.index('| A real HP Prime | **A Sample**, one of twelve:')
b = t.index(' | **By the cable, the book\'s programs that are not in the group are taken off the calculator first', a)
t = (t[:a] + "| A real HP Prime | **A Sample**, one of nine (since v3h; twelve from v3a to v3g, made from the old draft's chapters): "
     "Volume I in three, Volume II, Volume III, FDAES by itself, FinanceLab by itself, Volume IV, and EpiStats by itself | "
     "Volume I, the book's A-to-Z edition, goes in three Samples in the order of a typical course, so that the programs that "
     "a class uses at the same time travel together, and TestChooser, the which-test flowchart, goes with each of them "
     "(Roger, 14 December 2026: \"By topic, course order\"): Sample 1, data, probability, and distributions (13 programs); "
     "Sample 2, sampling, estimates, and tests for means (7 programs and the app); Sample 3, counts, relationships, and "
     "groups (8 programs). Each later volume is one Sample (\"By volume\"): Sample 4, Volume II, research methods (12); "
     "Sample 5, Volume III, applied statistics (15); Sample 8, Volume IV, advanced statistics (7). A program of more than "
     "250,000 characters goes in a Sample by itself, after its volume's: FDAES (Sample 6), FinanceLab (Sample 7) and "
     "EpiStats (Sample 9), which went alone first because the author's G1 would not run it with two programs sent behind it "
     "(Roger: \"I wounder if we maybe should handle EpiStats separately from the others?\"). The largest, Sample 5, is "
     "1,457,021 characters by cable, under the hard limit of 1,500,000." + t[b:])
open(PL, 'w', encoding='utf-8').write(t)
sub(PL, '### What v3g changes (14 December 2026, evening): CentralLimit beta ver04\n',
    "### What v3h changes (14 December 2026, night): the book's four volumes, and TestChooser beta ver02\n\n"
    "The book's Volume I is now the A-to-Z edition (Draft 201): 26 *Statisticles* in alphabetical order and DataLoad, with "
    "no chapters, and the other 37 programs go to three later volumes (Roger, 14 December 2026, 19:34: \"Ok I want to only "
    "use the Statisticles that work for the undergraduate statistics class.  We can put the more advanced ones and the "
    "forensics and business in later volumes\"). v2x to v3g made the Samples for a real HP Prime from the old draft's "
    "chapters. Asked how a real HP Prime should get Volume I, Roger chose \"By topic, course order\" over the alphabet, and "
    "for the later volumes \"By volume\". So v3h's nine Samples are:\n\n"
    "| Sample | What it holds | Programs | Characters by cable |\n"
    "|---|---|---|---|\n"
    "| 1 | Volume I (data, probability, and distributions) | BayesTree, CoinLab, DataLoad, DescribeLab, FishLab, GaltonBoard, "
    "MontyLab, Norm3, NormExplorer, SampleLab, StatDist, TankLab, TestChooser | 1,261,293 |\n"
    "| 2 | Volume I (sampling, estimates, and tests for means) | CentralLimit (the app, by the Kit), CICatcher, PowerViz, "
    "ResampLab, SampDist, TDist3D, TestChooser, TTestLabG | 748,461 |\n"
    "| 3 | Volume I (counts, relationships, and groups) | AnovaLab, ChiTable, CorrLab, DiceLab, FitCheck, RankLab, ScatterLab, "
    "TestChooser | 1,101,142 |\n"
    "| 4 | Volume II (research methods) | AgreeLab, CheckLab, ConfoundLab, DesignChooser, GraphLab, HotSpotLab, MeasureLab, "
    "NetworkLab, RateLab, RRLab, RTMLab, SeriesLab | 496,572 |\n"
    "| 5 | Volume III (applied statistics) | BenfordLab, DNAMixLR, ErrorRate, ExhibitLab, GlassLab, IDLab, LineupLab, LRLab, "
    "MetaLab, NetLab, ProfileLab, RiskLab, SurvLab, TippettLab, TTestLab | 1,457,021 |\n"
    "| 6 | Volume III (FDAES by itself) | FDAES | 275,392 |\n"
    "| 7 | Volume III (FinanceLab by itself) | FinanceLab | 311,291 |\n"
    "| 8 | Volume IV (advanced statistics) | BayesLab, BiNorm3D, BurrLab, OCLab, RegressLab, StudRange, TrendTest | 737,906 |\n"
    "| 9 | Volume IV (EpiStats by itself) | EpiStats | 293,972 |\n\n"
    "The largest, Sample 5, is under the hard limit of 1,500,000 characters. The tag beside a program in the list to tick "
    "names its volume (TestChooser's: \"Volume I, every Sample\"), a Sample's zip for the Connectivity Kit is "
    "`HP_Prime_Sample_N.zip`, and five programs' descriptions take the book's words (\"rotate\" for \"turn\", no \"with a "
    "finger\", no \"chance\", \"z-scores\" and \"t-curve\"). The build holds the volumes (`VOLUMES`) and Volume I's three Samples (`VOLUME_I_SAMPLES`), "
    "and it stops unless every program is in exactly one volume and Volume I's Samples hold Volume I, each program once.\n\n"
    "Starter pack v41 carries TestChooser beta ver02 (round 87, `verify/round87/README.md`), whose two *t*-test pages name "
    "TTestLabG, the *t*-test program of Volume I, where they named TTestLab, which went to Volume III, and whose page of "
    "test 10 names ChiTable before EpiStats. Every other file of "
    "the pack is v40's, byte for byte (`verify/round87/pack_compare_output.txt`). TestChooser gains one older name, "
    "TestChooser_beta_ver01, so the programs that travel by cable can stand on a calculator under 207 names, where they were "
    "206; they are 6,514,888 characters, which would be 206,910 reports of a G1 and 12,772 of a G2. `verify/round87/make_v3h.py` "
    "made the build, the page's source and the test from v3g's, each by exact replacements. The test, "
    "`tests/test_loader_v3h.js`: %d PASS, 0 FAIL; the cable's own test, with a reference made again from `programs/`: %d PASS, "
    "0 FAIL; `tools/pages_a11y_v1.js` on the Prime Loader v3h and the Data Loader: %d PASS, 0 FAIL. **No Sample of v3h has "
    "been sent to a G1 or a G2 yet.**\n\n"
    "### What v3g changes (14 December 2026, evening): CentralLimit beta ver04\n" % (LT, UT, AT))
sub(PL, '| `PrimeLoader_v3g.html` |', '| `PrimeLoader_v3h.html` |')
sub(PL, '| `loader_template_v3g.html` |', '| `loader_template_v3h.html` |')
sub(PL, "| `build_loader_v3g.py` | `python3 build_loader_v3g.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v40.zip "
    "--kit PATH_TO_hp-prime-kit`. Holds the chapter list (`CHAPTERS`: the column \"In this book\" of the book's table, written "
    "by `verify/round31/make_v2x.py`, with the six games since v3a), the 14 advanced programs (`ADVANCED`), the programs of "
    "the book's Sections II, III and IV (`SECTIONS`, since v3a), the size above which a program goes alone (`ALONE_AT`, "
    "250,000 characters), the groups for a real HP Prime (`CHAPTER_GROUPS`; the advanced programs are dealt into three by "
    "size), the limit for a group (`LIMIT`, 1,500,000 characters),",
    "| `build_loader_v3h.py` | `python3 build_loader_v3h.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v41.zip "
    "--kit PATH_TO_hp-prime-kit`. Holds the book's four volumes (`VOLUMES`, since v3h), Volume I's three Samples "
    "(`VOLUME_I_SAMPLES`), the program that goes with each of them (`ALWAYS_OFFERED`, TestChooser), the size above which a "
    "program goes alone (`ALONE_AT`, 250,000 characters), the limit for a Sample (`LIMIT`, 1,500,000 characters),")
sub(PL, "| `tests/test_loader_v3g.js` | The Chromium test: `node tests/test_loader_v3g.js PrimeLoader_v3g.html "
    "../starter-pack/HP_Prime_Statistics_Starter_Pack_v40.zip`",
    "| `tests/test_loader_v3h.js` | The Chromium test: `node tests/test_loader_v3h.js PrimeLoader_v3h.html "
    "../starter-pack/HP_Prime_Statistics_Starter_Pack_v41.zip`")

# ---------------------------------------------------------------- verify/README.md
VR = 'verify/README.md'
sub(VR, "**CentralLimit beta ver04** (14 December 2026, evening, round 86;",
    "**TestChooser beta ver02** (14 December 2026, night, round 87; `verify/round87/`, whose README is the round's account): "
    "its two *t*-test pages name TTestLabG, the *t*-test program of the book's Volume I, where they named TTestLab, which "
    "went to Volume III, and its page of test 10 names ChiTable, of Volume I, before EpiStats. "
    "`verify_TestChooser_beta_ver02.py` and its saved output, 32 PASS, 0 FAIL: the build, the three new "
    "lines as drawn and every other line as beta ver01 drew it, every line of the 24 details pages inside its 296 pixels "
    "with the glyph widths of the Virtual Calculator, nothing else changed, the words, TTestLabG's two forms of the *t* and "
    "its pairs, ChiTable's relative risk and odds ratio with their intervals, the layout, the monkey (300 runs), the gate, the name scans and the checked file. The round also holds the "
    "Prime Loader v3h's build (`round87/make_v3h.py`), whose Samples follow the book's four volumes, the cable's own test "
    "counted again (`round87/make_usbtest_r87.py`), and `round87/xvol_scan.py`, which lists the programs of the later "
    "volumes that a program of Volume I names on its screens.\n\n"
    "**CentralLimit beta ver04** (14 December 2026, evening, round 86;")

# ---------------------------------------------------------------- docs/test-status.md
TS = 'docs/test-status.md'
sub(TS, "- **13 December 2026: round 81. New words on the screens of 48 programs,",
    "- **14 December 2026, night: round 87. TestChooser beta ver02, starter pack v41 and the Prime Loader v3h, whose "
    "Samples follow the book's four volumes (`verify/round87/README.md`).** The book's Volume I is now the A-to-Z edition "
    "(Draft 201), and TTestLab goes to Volume III, so TestChooser's two *t*-test pages name TTestLabG, the *t*-test program "
    "of Volume I, and its page of test 10 names ChiTable before EpiStats. Its verify script: 32 PASS, 0 FAIL; Checked and toured on the Virtual Calculator. A real HP Prime takes "
    "Volume I in three Samples in the order of a typical course, each with TestChooser, and each later volume in one, with "
    "FDAES, FinanceLab and EpiStats each by itself (Roger: \"By topic, course order\" and \"By volume\"). The Loader's test: "
    "%d PASS, 0 FAIL; the cable's own test, not run in rounds 85 and 86, counted again: %d PASS, 0 FAIL. Not yet on a G1 "
    "or a G2.\n"
    "- **14 December 2026, evening: round 86. CentralLimit beta ver04, starter pack v40 and the Prime Loader v3g "
    "(`verify/round86/README.md`).** Round 10's limits on the app's five population forms, which it had missed because "
    "the harness could not run it then; a D1 that it cannot draw refused with a sentence; room for long numbers on three "
    "of its pages. Its verify script: 32 PASS, 0 FAIL; Checked and toured on the Virtual Calculator. Not yet on a G1 or a "
    "G2.\n"
    "- **14 December 2026: round 85. CentralLimit beta ver03, starter pack v39 and the Prime Loader v3f "
    "(`verify/round85/README.md`).** Tested by Roger, 14 December 2026: with its first line, the pragma line, the app "
    "started on its Symbolic view, and without it on its opening page (\"that first line pragma needs to go!!!!!\"), and "
    "the plots of the dashboard's own menu had no way back. Beta ver03 has no pragma line, and those plots carry Pop, Means "
    "and Back buttons; its six forms take numbers only.\n"
    "- **14 December 2026: round 84. CentralLimit by hand, and a copy of the wrong app (`verify/round84/README.md`).** No "
    "program changed. Roger's copy of the app failed Check at line 1963 (`Hwidth := cltMW;`), and he thought that he had "
    "saved it from Solve; on the Virtual Calculator the same text passed Check in a copy of Statistics 1Var and failed in "
    "copies of Solve, Statistics 2Var and Inference. The README's steps for the app were written again.\n"
    "- **13 December 2026: round 83. ChaosLab beta ver03 (`verify/round83/README.md`).** A showcase program: on its page "
    "of bars, a bar's percent stands above the black line of its corner's probability when the bar ends a little under "
    "the line. Its verify script: 52 checks, 0 failed.\n"
    "- **13 December 2026: round 82. The book's words on the screens of two showcase programs, ChaosLab and LorenzLab "
    "beta ver02 (`verify/round82/README.md`).** \"Probability\" and \"proportion\" where they said \"chance\" and "
    "\"share\", as round 81 did for the main set; Checked and toured on the Virtual Calculator.\n"
    "- **13 December 2026: round 81. New words on the screens of 48 programs," % (LT, UT))
print('done: the Loader\'s test %d PASS, the cable\'s %d PASS, the pages %d PASS' % (LT, UT, AT))
