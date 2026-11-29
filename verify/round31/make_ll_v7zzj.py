#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzj.py -- round 31 (29 Nov 2026, evening): Lessons Learned v7zzj from v7zzi, by exact replacements (each old
text must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzj" block at the top; in
section 14, rules 52 and 53; in section 16, the Samples of the Prime Loader v2x and the limit of 1,500,000 characters.
Then it removes v7zzi (git keeps it).

Run from the repository's root:   python3 verify/round31/make_ll_v7zzj.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'docs/lessons-learned_v7zzi.md', 'docs/lessons-learned_v7zzj.md'
s = io.open(os.path.join(ROOT, OLD), encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


rep('*Roger Metcalf & Claude · v7zzi · 29 November 2026, round 30: the five advanced programs in programs/, 36 in all, and what '
    'moving a file takes with it (v7zzh 29 November 2026',
    '*Roger Metcalf & Claude · v7zzj · 29 November 2026, round 31: the Prime Loader\'s chapter lists read from the book, a '
    'Sample\'s limit of 1,500,000 characters, and what a page shows against what it holds (v7zzi 29 November 2026, round 30: the '
    'five advanced programs in programs/, 36 in all, and what moving a file takes with it; v7zzh 29 November 2026', 'the title')

rep('**What changed in v7zzi** (29 Nov 2026, afternoon; round 30,',
    '**What changed in v7zzj** (29 Nov 2026, evening; round 31, `verify/round31/README.md`: the Prime Loader v2x, whose chapter '
    'lists are the book\'s):\n\n'
    '- **A list that says what the book says is read from the book, and checked against the book** (§14 rule 52). The Prime '
    'Loader\'s build held the chapter plan of the Companion Guide of 31 Oct 2026, typed by hand, and the book\'s chapters changed '
    'many times after that. Nothing compared the two. So on the day the book had 36 *Statisticles*, the Sample for Chapters 1–3 had '
    'no FitCheck, which Chapter 3 describes; the Sample for Chapters 4–6 had neither FitCheck nor the app CentralLimit; and the tag '
    'beside 11 of the programs in the page\'s list named other chapters than the book\'s table does. Now '
    '`verify/round31/read_book_table.py` reads the table and the chapters\' sections from the book\'s manuscript into a record, '
    '`verify/round31/make_v2x.py` writes the build\'s list from that record, and the book\'s own verification compares the '
    'Loader\'s catalog with the table at every draft (its check R10).\n'
    '- **Name every member of a class; "the rest" is not a class** (§14 rule 52). The build took "a program that no chapter names" '
    'for an advanced program. When the chapter list fell behind, TTestLab (Chapters 9 and 11) and StudRange (Chapter 14) became '
    'advanced programs without anyone deciding it, and travelled in Advanced 3. Now the 14 advanced programs are named in the '
    'build (`ADVANCED`, the 14 that the book\'s Appendix A describes one by one), and the build stops at a program that is named '
    'neither by a chapter nor as advanced.\n'
    '- **Say what a page shows only after a browser has shown it** (§14 rule 53). The page\'s catalog held "Chapter 1 ... (no '
    'program yet)", and that was reported to the author as something a student sees. The menu that would show those words, "One '
    'chapter", has been hidden for both calculators since v2g. What a student saw of the old plan was the list of programs in '
    'each Sample and the tags in the list to tick, and both were found by opening the page in Chromium and reading what is '
    'visible (`verify/round31/see_page.js`).\n'
    '- **A Sample may send 1,500,000 characters, a hard limit** (§16; Roger, 29 Nov 2026, 16:26: "Then lets use a hard limit of '
    '1.5 million for safety"). It was 1,300,000 from v2g to v2w, a margin chosen on 18 Nov 2026 and never measured: his G1 held 15 '
    'programs (2,104,376 characters) and kept only the name of the 16th, and his G2 stopped at the 14th, at about 1.9 million '
    'characters, after its answers had slowed from 0.4 s to 22 s. The largest Sample of v2x, Chapters 7–9, is 1,343,428 '
    'characters.\n\n'
    '**What changed in v7zzi** (29 Nov 2026, afternoon; round 30,', 'the block at the top')

rep('Round 30\'s first move broke three of five verify scripts.\n',
    'Round 30\'s first move broke three of five verify scripts.\n'
    '52. **A list that says what the book says is read from the book, and every member of a class is named** (v7zzj). A '
    'list typed from the book (the chapters that use a program, the programs of a group, a count) falls behind the book the day '
    'the book changes, and no test in this repository can see it, because the book\'s source is not here. So such a list is '
    'written by a script from a record that was read from the book\'s manuscript (`verify/round31/read_book_table.py`, '
    '`book_table_draft142.json`), the record names the draft that it was read from, and the book\'s verification compares the '
    'two at every draft. And a class is a list of names, never "whatever is left": the Prime Loader took every program that no '
    'chapter named for an advanced program, so two programs changed class when the chapter list fell behind. The build now '
    'stops at a program that no list names.\n'
    '53. **Say what a page shows only after a browser has shown it** (v7zzj). A page\'s data and its code are not what a '
    'student sees: a control can be hidden, a menu unreached, a sentence folded away. Before a thing is reported as shown, '
    'open the page in the state in question and read what is visible (Playwright\'s `isVisible`, and the text of visible '
    'elements; `verify/round31/see_page.js` is the model). Round 31 began with a report of words that only a hidden menu '
    'held.\n', 'rules 52 and 53')

rep('0.3 s apart: about 21 s for a Sample of four, where it was 8 s before v7zzb.\n',
    '0.3 s apart: about 21 s for a Sample of four, where it was 8 s before v7zzb.\n'
    '- **The Samples of the Prime Loader v2x, and the limit** (v7zzj). A Sample for chapters holds every program that the '
    'book\'s table names for one of its chapters, less the 14 advanced programs, and TestChooser; the 14 advanced programs are '
    'in Samples 6 to 8. Sample 1 (Chapters 1–3): DataLoad, FitCheck, NormExplorer, ScatterLab, TestChooser, 615,365 characters '
    'by cable. Sample 2 (Chapters 4–6): BayesTree, the app CentralLimit, FitCheck, GaltonBoard, Norm3, NormExplorer, StatDist, '
    'TestChooser, 1,007,794. Sample 3 (Chapters 7–9): AnovaLab, the app CentralLimit, CICatcher, FitCheck, GaltonBoard, '
    'PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLab, TTestLabG, 1,343,428. Sample 4 (Chapters 10–12): ChiTable, '
    'FitCheck, PowerViz, RankLab, ResampLab, TestChooser, TTestLab, TTestLabG, 1,201,399. Sample 5 (Chapters 13–15): AnovaLab, '
    'BiNorm3D, RankLab, ResampLab, ScatterLab, StudRange, TestChooser, 933,817. Sample 6 (Advanced 1): EpiStats, 293,172. '
    'Sample 7 (Advanced 2): BurrLab, DescribeLab, ErrorRate, OCLab, RiskLab, TrendTest, 736,327. Sample 8 (Advanced 3): '
    'AgreeLab, BayesLab, DNAMixLR, ExhibitLab, RegressLab, SampleLab, SurvLab, 784,190. No Sample may be over 1,500,000 '
    'characters, a hard limit that the author set on 29 Nov 2026; the build stops at a Sample that is over it. **None of '
    'these eight Samples, as v2x makes them, has been sent to a G1 or a G2.**\n', 'section 16, the Samples and the limit')

io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='').write(s)
os.remove(os.path.join(ROOT, OLD))
print('wrote %s (%d characters) and removed %s' % (NEW, len(s), OLD))
